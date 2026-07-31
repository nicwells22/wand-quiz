"""Persistence layer behind a small, swappable interface.

Two backends are provided:
  * LocalStorage  - JSON file + letter HTML files on disk (default; zero setup).
  * GoogleStorage - a Google Sheet (one row per submission) + letter HTML files
                    in a Google Drive folder. Used when STORAGE_BACKEND=google
                    and credentials are configured.

The Sheet/row is treated as the source of truth; if the letter upload fails the
submission is still recorded and the letter can be regenerated from /admin.
"""
from __future__ import annotations

import json
import logging
import threading
from pathlib import Path
from typing import Protocol

from .config import DATA_DIR, LETTERS_DIR, settings

logger = logging.getLogger("wand.storage")

# Column order for the Google Sheet header row.
SHEET_COLUMNS = [
    "id", "timestamp", "name", "street", "city", "state", "zip",
    "q1", "q2", "q3", "q4", "q5", "q6", "q7", "final_question_id", "final_answer",
    "length", "wood", "core", "flexibility", "letter_status", "letter_html",
]


class Storage(Protocol):
    def append_submission(self, submission: dict) -> None: ...
    def get_submission(self, submission_id: str) -> dict | None: ...
    def list_submissions(self) -> list[dict]: ...
    def save_letter_html(self, submission: dict, html: str) -> str: ...
    def get_letter_html(self, submission_id: str) -> str | None: ...
    @property
    def backend_name(self) -> str: ...


def _flatten(submission: dict) -> dict:
    """Flatten a submission (with nested answers) into a flat row dict."""
    answers = submission.get("answers", {})
    row = {
        "id": submission.get("id", ""),
        "timestamp": submission.get("timestamp", ""),
        "name": submission.get("name", ""),
        "street": submission.get("street", ""),
        "city": submission.get("city", ""),
        "state": submission.get("state", ""),
        "zip": submission.get("zip", ""),
        "final_question_id": submission.get("final_question_id", ""),
        "final_answer": answers.get("final_answer", ""),
        "length": submission.get("length", ""),
        "wood": submission.get("wood", ""),
        "core": submission.get("core", ""),
        "flexibility": submission.get("flexibility", ""),
        "letter_status": submission.get("letter_status", ""),
        "letter_html": submission.get("letter_html", ""),
    }
    for qid in ("q1", "q2", "q3", "q4", "q5", "q6", "q7"):
        row[qid] = answers.get(qid, "")
    return row


# ---------------------------------------------------------------------------
# Local backend
# ---------------------------------------------------------------------------
class LocalStorage:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._file = DATA_DIR / "submissions.json"
        LETTERS_DIR.mkdir(parents=True, exist_ok=True)
        if not self._file.exists():
            self._file.write_text("[]", encoding="utf-8")

    @property
    def backend_name(self) -> str:
        return "local"

    def _read_all(self) -> list[dict]:
        try:
            return json.loads(self._file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def append_submission(self, submission: dict) -> None:
        with self._lock:
            data = self._read_all()
            data.append(submission)
            self._file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    def get_submission(self, submission_id: str) -> dict | None:
        for item in self._read_all():
            if item.get("id") == submission_id:
                return item
        return None

    def list_submissions(self) -> list[dict]:
        return sorted(self._read_all(), key=lambda s: s.get("timestamp", ""), reverse=True)

    def save_letter_html(self, submission: dict, html: str) -> str:
        from .letter import letter_filename
        path: Path = LETTERS_DIR / letter_filename(submission)
        path.write_text(html, encoding="utf-8")
        return str(path)

    def get_letter_html(self, submission_id: str) -> str | None:
        for path in LETTERS_DIR.glob(f"*_{submission_id}.html"):
            return path.read_text(encoding="utf-8")
        return None


# ---------------------------------------------------------------------------
# Google Sheets + Drive backend
# ---------------------------------------------------------------------------
class GoogleStorage:
    SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]

    def __init__(self) -> None:
        import gspread  # noqa: F401  (validated here so failures surface early)
        from google.oauth2.service_account import Credentials
        from googleapiclient.discovery import build

        info = settings.service_account_info()
        if info is not None:
            # Credentials supplied via env var (JSON or base64) - ideal on PaaS
            # like Vercel where uploading a file isn't practical.
            creds = Credentials.from_service_account_info(info, scopes=self.SCOPES)
        else:
            creds = Credentials.from_service_account_file(
                settings.google_service_account_file, scopes=self.SCOPES
            )
        self._gc = __import__("gspread").authorize(creds)
        self._sheet = self._gc.open_by_key(settings.google_sheet_id).sheet1
        self._drive = build("drive", "v3", credentials=creds)
        self._ensure_header()
        # Local fallback for reading the letter HTML back if needed.
        self._local = LocalStorage()

    @property
    def backend_name(self) -> str:
        return "google"

    def _ensure_header(self) -> None:
        existing = self._sheet.row_values(1)
        if existing != SHEET_COLUMNS:
            if not existing:
                self._sheet.append_row(SHEET_COLUMNS, value_input_option="RAW")

    def append_submission(self, submission: dict) -> None:
        row = _flatten(submission)
        self._sheet.append_row([row.get(c, "") for c in SHEET_COLUMNS], value_input_option="RAW")

    def _all_records(self) -> list[dict]:
        return self._sheet.get_all_records(expected_headers=SHEET_COLUMNS)

    def get_submission(self, submission_id: str) -> dict | None:
        for rec in self._all_records():
            if str(rec.get("id")) == submission_id:
                return self._record_to_submission(rec)
        return None

    def list_submissions(self) -> list[dict]:
        records = [self._record_to_submission(r) for r in self._all_records()]
        return sorted(records, key=lambda s: s.get("timestamp", ""), reverse=True)

    @staticmethod
    def _record_to_submission(rec: dict) -> dict:
        answers = {qid: rec.get(qid, "") for qid in ("q1", "q2", "q3", "q4", "q5", "q6", "q7")}
        answers["final_answer"] = rec.get("final_answer", "")
        return {
            "id": str(rec.get("id", "")),
            "timestamp": rec.get("timestamp", ""),
            "name": rec.get("name", ""),
            "street": rec.get("street", ""),
            "city": rec.get("city", ""),
            "state": rec.get("state", ""),
            "zip": rec.get("zip", ""),
            "answers": answers,
            "final_question_id": rec.get("final_question_id", ""),
            "length": rec.get("length", ""),
            "wood": rec.get("wood", ""),
            "core": rec.get("core", ""),
            "flexibility": rec.get("flexibility", ""),
            "letter_status": rec.get("letter_status", ""),
            "letter_html": rec.get("letter_html", ""),
        }

    def save_letter_html(self, submission: dict, html: str) -> str:
        from io import BytesIO
        from googleapiclient.http import MediaIoBaseUpload
        from .letter import letter_filename

        data = html.encode("utf-8")
        media = MediaIoBaseUpload(BytesIO(data), mimetype="text/html", resumable=False)
        metadata = {
            "name": letter_filename(submission),
            "parents": [settings.google_drive_folder_id],
        }
        created = self._drive.files().create(
            body=metadata, media_body=media, fields="id, webViewLink"
        ).execute()
        # Also keep a local copy for reliable re-viewing.
        try:
            self._local.save_letter_html(submission, html)
        except Exception:
            pass
        return created.get("webViewLink") or created.get("id", "")

    def get_letter_html(self, submission_id: str) -> str | None:
        return self._local.get_letter_html(submission_id)


# ---------------------------------------------------------------------------
# Backend selection
# ---------------------------------------------------------------------------
def create_storage() -> Storage:
    if settings.storage_backend == "google":
        if not settings.google_configured:
            logger.warning(
                "STORAGE_BACKEND=google but Google credentials are incomplete; "
                "falling back to local storage."
            )
            return LocalStorage()
        try:
            store = GoogleStorage()
            logger.info("Using Google Sheets + Drive storage.")
            return store
        except Exception as exc:  # pragma: no cover - depends on external creds
            logger.warning("Failed to initialize Google storage (%s); falling back to local.", exc)
            return LocalStorage()
    logger.info("Using local file storage (data/submissions.json).")
    return LocalStorage()


storage: Storage = create_storage()
