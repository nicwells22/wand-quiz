"""Application configuration loaded from environment variables.

A tiny .env loader is included so no extra dependency is required.
"""
from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _default_data_dir() -> Path:
    """Choose a writable data directory.

    On serverless hosts (e.g. Vercel) the project filesystem is read-only and
    only /tmp is writable, so default there. An explicit DATA_DIR env var always
    wins. Locally this is the project's ./data folder.
    """
    override = os.environ.get("DATA_DIR")
    if override:
        return Path(override)
    if os.environ.get("VERCEL") or os.environ.get("AWS_LAMBDA_FUNCTION_NAME"):
        return Path("/tmp/wand-data")
    return BASE_DIR / "data"


DATA_DIR = _default_data_dir()
LETTERS_DIR = DATA_DIR / "letters"


def _load_dotenv(path: Path) -> None:
    """Populate os.environ from a simple KEY=VALUE .env file (no overwrite)."""
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv(BASE_DIR / ".env")


class Settings:
    # Admin auth
    admin_user: str = os.environ.get("ADMIN_USER", "admin")
    admin_password: str = os.environ.get("ADMIN_PASSWORD", "change-me")

    # Storage
    storage_backend: str = os.environ.get("STORAGE_BACKEND", "local").lower()
    google_sheet_id: str = os.environ.get("GOOGLE_SHEET_ID", "")
    google_drive_folder_id: str = os.environ.get("GOOGLE_DRIVE_FOLDER_ID", "")
    # Credentials can be supplied three ways (checked in this order):
    #   GOOGLE_SERVICE_ACCOUNT_JSON  - the raw JSON key contents (best for PaaS)
    #   GOOGLE_SERVICE_ACCOUNT_B64   - the same JSON, base64-encoded (safest for
    #                                  env vars, avoids newline/quote issues)
    #   GOOGLE_SERVICE_ACCOUNT_FILE  - path to the JSON key file (best locally)
    google_service_account_json: str = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "")
    google_service_account_b64: str = os.environ.get("GOOGLE_SERVICE_ACCOUNT_B64", "")
    google_service_account_file: str = os.environ.get("GOOGLE_SERVICE_ACCOUNT_FILE", "")

    def service_account_info(self) -> dict | None:
        """Return the parsed service-account dict from env, or None if not set."""
        import base64
        import json

        raw = self.google_service_account_json
        if not raw and self.google_service_account_b64:
            try:
                raw = base64.b64decode(self.google_service_account_b64).decode("utf-8")
            except Exception:
                return None
        if raw:
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return None
        return None

    @property
    def has_service_account(self) -> bool:
        return bool(
            self.google_service_account_json
            or self.google_service_account_b64
            or self.google_service_account_file
        )

    @property
    def google_configured(self) -> bool:
        return bool(
            self.has_service_account
            and self.google_sheet_id
            and self.google_drive_folder_id
        )


settings = Settings()

# Ensure local data directories exist regardless of backend (used as fallback).
# Never crash on import if the filesystem is read-only (serverless); the storage
# layer degrades gracefully in that case.
try:
    LETTERS_DIR.mkdir(parents=True, exist_ok=True)
except OSError:
    pass
