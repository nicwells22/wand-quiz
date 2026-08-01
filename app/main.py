"""FastAPI application for the Whispering Wands discovery experience.

Routes:
  GET  /                     Landing page ("Open the Book")
  GET  /quiz                 The storybook quiz experience (single page)
  POST /api/next-question    Given Q1-Q7, return the final question to show
  POST /api/submit           Validate + score + store + save letter HTML
  GET  /complete             Closing / anticipation page (no result shown)
  GET  /reference            Visitor-facing wandlore guide (all attribute meanings)

  Admin (HTTP Basic auth):
  GET  /admin                          Submissions list
  GET  /admin/letter/{id}              Print-ready letter (HTML)
  GET  /admin/letter/{id}/download     Download the saved letter HTML file
  GET  /admin/blank-letter             Blank letter for gift orders
  GET  /admin/reference                Reference / cheat sheet of all meanings
"""
from __future__ import annotations

import logging
import secrets
import uuid
from datetime import datetime, timezone

from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.responses import HTMLResponse, JSONResponse, Response
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field, field_validator

from . import letter as letter_mod
from . import quiz_data as qd
from .config import BASE_DIR, settings
from .scoring import ScoringError, assign_wand, route_final_question, compute_scores
from .storage import storage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("wand.app")

app = FastAPI(title="Whispering Wands")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "app" / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))

security = HTTPBasic()


# ---------------------------------------------------------------------------
# Request models
# ---------------------------------------------------------------------------
class NextQuestionPayload(BaseModel):
    answers: dict[str, str]


class SubmitPayload(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    street: str = Field(min_length=1, max_length=200)
    city: str = Field(min_length=1, max_length=120)
    state: str = Field(min_length=1, max_length=60)
    zip: str = Field(min_length=1, max_length=20)
    answers: dict[str, str]

    @field_validator("name", "street", "city", "state", "zip")
    @classmethod
    def _strip(cls, v: str) -> str:
        return v.strip()


# ---------------------------------------------------------------------------
# Admin auth
# ---------------------------------------------------------------------------
def require_admin(credentials: HTTPBasicCredentials = Depends(security)) -> str:
    user_ok = secrets.compare_digest(credentials.username, settings.admin_user)
    pass_ok = secrets.compare_digest(credentials.password, settings.admin_password)
    if not (user_ok and pass_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username


# ---------------------------------------------------------------------------
# Visitor-facing routes
# ---------------------------------------------------------------------------
@app.get("/", response_class=HTMLResponse)
def landing(request: Request):
    return templates.TemplateResponse(request, "landing.html", {"store": qd.STORE})


@app.get("/quiz", response_class=HTMLResponse)
def quiz(request: Request):
    return templates.TemplateResponse(
        request,
        "quiz.html",
        {
            "store": qd.STORE,
            "intro_paragraphs": qd.INTRO_PARAGRAPHS,
            "core_questions": qd.core_questions_public(),
        },
    )


@app.post("/api/next-question")
def api_next_question(payload: NextQuestionPayload):
    """Decide which final question to show, based on Q1-Q6 scores."""
    try:
        scores = compute_scores(payload.answers)
    except ScoringError as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)
    final_qid = route_final_question(scores)
    return {"question": qd.final_question_public(final_qid), "final_question_id": final_qid}


@app.post("/api/submit")
def api_submit(payload: SubmitPayload):
    try:
        result = assign_wand(payload.answers)
    except ScoringError as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)

    submission_id = uuid.uuid4().hex[:12]
    submission = {
        "id": submission_id,
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "name": payload.name,
        "street": payload.street,
        "city": payload.city,
        "state": payload.state,
        "zip": payload.zip,
        "answers": payload.answers,
        "final_question_id": result.final_question_id,
        "length": result.length,
        "wood": result.wood,
        "core": result.core,
        "flexibility": result.flexibility,
        "scores": result.scores,
        "letter_status": "pending",
        "letter_html": "",
    }

    # Render + save the letter as HTML, but never lose the submission if that fails.
    try:
        html = letter_mod.render_letter_html(submission)
        location = storage.save_letter_html(submission, html)
        submission["letter_html"] = location
        submission["letter_status"] = "generated"
    except Exception as exc:  # pragma: no cover
        logger.warning("Letter HTML save failed for %s: %s", submission_id, exc)
        submission["letter_status"] = "letter_save_failed"

    try:
        storage.append_submission(submission)
    except Exception as exc:  # pragma: no cover
        logger.error("Failed to persist submission %s: %s", submission_id, exc)
        return JSONResponse(
            {"error": "We couldn't record your answers. Please try again."},
            status_code=503,
        )

    return {"ok": True, "id": submission_id, "redirect": "/complete"}


@app.get("/complete", response_class=HTMLResponse)
def complete(request: Request):
    return templates.TemplateResponse(request, "complete.html", {"store": qd.STORE})


@app.get("/reference", response_class=HTMLResponse)
def reference(request: Request):
    """Visitor-facing wandlore guide (same look and feel as the quiz)."""
    return templates.TemplateResponse(
        request,
        "guide.html",
        {
            "store": qd.STORE,
            "lengths": qd.LENGTH_MEANINGS,
            "cores": qd.CORE_MEANINGS,
            "woods": qd.WOOD_MEANINGS,
            "flexibilities": qd.FLEXIBILITY_MEANINGS,
        },
    )


# ---------------------------------------------------------------------------
# Admin routes
# ---------------------------------------------------------------------------
@app.get("/admin", response_class=HTMLResponse)
def admin(request: Request, _: str = Depends(require_admin)):
    submissions = storage.list_submissions()
    return templates.TemplateResponse(
        request,
        "admin.html",
        {
            "store": qd.STORE,
            "submissions": submissions,
            "backend": storage.backend_name,
            "source_notes": qd.KNOWN_SOURCE_NOTES,
        },
    )


@app.get("/admin/reference", response_class=HTMLResponse)
def admin_reference(request: Request, _: str = Depends(require_admin)):
    return templates.TemplateResponse(
        request,
        "reference.html",
        {
            "store": qd.STORE,
            "lengths": qd.LENGTH_MEANINGS,
            "cores": qd.CORE_MEANINGS,
            "woods": qd.WOOD_MEANINGS,
            "flexibilities": qd.FLEXIBILITY_MEANINGS,
        },
    )


@app.get("/admin/blank-letter", response_class=HTMLResponse)
def admin_blank_letter(request: Request, _: str = Depends(require_admin)):
    html = letter_mod.render_letter_html({}, blank=True)
    return HTMLResponse(html)


@app.get("/admin/letter/{submission_id}", response_class=HTMLResponse)
def admin_letter(submission_id: str, _: str = Depends(require_admin)):
    submission = storage.get_submission(submission_id)
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    return HTMLResponse(letter_mod.render_letter_html(submission))


@app.get("/admin/letter/{submission_id}/download")
def admin_letter_download(submission_id: str, _: str = Depends(require_admin)):
    submission = storage.get_submission(submission_id)
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    # Prefer the saved file; otherwise render on demand.
    html = storage.get_letter_html(submission_id) or letter_mod.render_letter_html(submission)
    filename = letter_mod.letter_filename(submission)
    return Response(
        content=html,
        media_type="text/html",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@app.get("/health")
def health():
    return {"status": "ok", "storage": storage.backend_name}
