"""Personalized letter rendering.

The `letter.html` template is used both for the admin on-screen view and for the
HTML file saved to storage (local disk or Google Drive). The saved file is a
self-contained page that can be opened in any browser and printed if desired.
"""
from __future__ import annotations

from datetime import date

from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import quiz_data as qd
from .config import BASE_DIR

_env = Environment(
    loader=FileSystemLoader(str(BASE_DIR / "app" / "templates")),
    autoescape=select_autoescape(["html", "xml"]),
)


def build_context(submission: dict, *, blank: bool = False) -> dict:
    """Assemble everything the letter template needs.

    `submission` is a stored record with recipient + computed attributes.
    When `blank=True`, attribute values/meanings are left empty (gift letters).
    """
    length = "" if blank else submission.get("length", "")
    wood = "" if blank else submission.get("wood", "")
    core = "" if blank else submission.get("core", "")
    flexibility = "" if blank else submission.get("flexibility", "")

    return {
        "store": qd.STORE,
        "blank": blank,
        "date": date.today().strftime("%B %d, %Y"),
        "name": "" if blank else submission.get("name", ""),
        "street": "" if blank else submission.get("street", ""),
        "city": "" if blank else submission.get("city", ""),
        "state": "" if blank else submission.get("state", ""),
        "zip": "" if blank else submission.get("zip", ""),
        "length": length,
        "wood": wood,
        "core": core,
        "flexibility": flexibility,
        "length_meaning": qd.LENGTH_MEANINGS.get(length, ""),
        "wood_meaning": qd.WOOD_MEANINGS.get(wood, ""),
        "core_meaning": qd.CORE_MEANINGS.get(core, ""),
        "flexibility_meaning": qd.FLEXIBILITY_MEANINGS.get(flexibility, ""),
    }


def render_letter_html(submission: dict, *, blank: bool = False) -> str:
    template = _env.get_template("letter.html")
    return template.render(**build_context(submission, blank=blank))


def letter_filename(submission: dict) -> str:
    name = (submission.get("name") or "recipient").strip()
    safe = "".join(c if c.isalnum() or c in " -_" else "" for c in name).strip()
    safe = safe.replace(" ", "_") or "recipient"
    stamp = (submission.get("timestamp") or "").split("T")[0] or date.today().isoformat()
    sid = submission.get("id", "")
    return f"{stamp}_{safe}_{sid}.html"
