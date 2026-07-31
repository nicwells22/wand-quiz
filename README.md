# Whispering Wands — Wand Discovery Quiz

A storybook web experience for the Wizardry Wand Fundraiser. A visitor answers a
short, atmospheric quiz; the app quietly computes the wand's four attributes
(length, wood, core, flexibility) and generates a **personalized letter** for the
organizer to print and mail **with the physical wand**. The wand is intentionally
**never revealed on screen** — the surprise arrives by post.

Built per the project's design and technical documents:
- `wand_discovery_design_document.md`
- `wand_discovery_technical_document.md`

Quiz content, scoring, and letter text come from `the_wand_quiz.md`.

## Tech stack

- **Backend:** FastAPI + Jinja2 (server-rendered)
- **Frontend:** custom CSS + vanilla JavaScript (no framework)
- **Letters:** self-contained **HTML** files (open in any browser; print from there if desired)
- **Storage:** local JSON + HTML files by default; optional Google Sheets + Drive
- **Packaging:** [uv](https://docs.astral.sh/uv/) (dependencies in `pyproject.toml`)

## Quick start (Windows)

Double-click or run:

```bat
scripts\start.bat
```

This uses **uv** to sync dependencies into a managed `.venv` and starts the app at
<http://127.0.0.1:8000>. (Install uv first if needed: <https://docs.astral.sh/uv/>.)

### Manual run with uv (any OS)

```bash
uv sync                 # create .venv and install deps from pyproject.toml
uv run python run.py    # start the app
```

### pip fallback

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    |    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

## Pages

| URL | Who | Purpose |
|---|---|---|
| `/` | Visitor | Landing ("Open the Book") |
| `/quiz` | Visitor | The storybook quiz (name, address, questions) |
| `/complete` | Visitor | Closing / anticipation page (no result shown) |
| `/admin` | Organizer | List of submissions (with letters) |
| `/admin/letter/{id}` | Organizer | Print-ready letter (HTML) |
| `/admin/letter/{id}/download` | Organizer | Download the letter HTML file |
| `/admin/blank-letter` | Organizer | Blank letter for gift orders |
| `/admin/reference` | Organizer | Reference / cheat sheet of all meanings |

The admin area is protected by HTTP Basic auth.

## Configuration

Copy `.env.example` to `.env` and adjust as needed. **All settings are optional** —
with none set, the app uses local file storage and default admin credentials.

```ini
ADMIN_USER=admin
ADMIN_PASSWORD=change-me          # change this before sharing the admin link!
STORAGE_BACKEND=local             # or "google"
```

### Google Sheets + Drive storage (optional)

To store each submission as a row in a Google Sheet and upload each letter HTML
file to a Google Drive folder:

1. In Google Cloud, create a **service account** and download its JSON key.
2. Enable the **Google Sheets API** and **Google Drive API**.
3. Create a Google Sheet and a Drive folder for the letters.
4. **Share both** the Sheet and the Drive folder with the service account's
   `client_email` (Editor).
5. Set in `.env`:

   ```ini
   STORAGE_BACKEND=google
   GOOGLE_SERVICE_ACCOUNT_FILE=C:\path\to\service-account.json
   GOOGLE_SHEET_ID=<the id from the sheet URL>
   GOOGLE_DRIVE_FOLDER_ID=<the id from the folder URL>
   ```

If Google is misconfigured or unavailable at startup, the app logs a warning and
falls back to local storage so it always runs. The Sheet row is the source of
truth; if a letter upload fails, the submission is still recorded and the letter
can be regenerated from `/admin`.

## Deploying to Vercel

The repo is ready for Vercel:
- `api/index.py` — serverless entrypoint that exports the FastAPI `app`.
- `vercel.json` — rewrites all routes to that function and bundles `app/**`.
- `requirements.txt` — Vercel's Python runtime installs from this.

Steps:
1. Push to GitHub and **Import** the repo in Vercel (no build settings needed).
2. Add environment variables (below) in **Project → Settings → Environment Variables**.
3. Deploy.

**Important — storage:** Vercel's filesystem is **ephemeral/read-only**, so the
default `local` backend will *not* persist submissions. Set `STORAGE_BACKEND=google`
so data lives in Google Sheets/Drive.

### Passing credentials on Vercel

Vercel has **no file uploads** — everything is environment variables. The service
account is a single JSON key file, so provide its *contents* via one variable
(not a path). Two supported options:

- **`GOOGLE_SERVICE_ACCOUNT_B64`** (recommended) — the JSON key, base64‑encoded.
  Avoids all newline/quote escaping issues with the private key.
  - Windows PowerShell: `[Convert]::ToBase64String([IO.File]::ReadAllBytes("key.json"))`
  - macOS/Linux: `base64 -w0 key.json`
- **`GOOGLE_SERVICE_ACCOUNT_JSON`** — paste the raw JSON contents directly.

Then set the rest:

```ini
STORAGE_BACKEND=google
GOOGLE_SHEET_ID=<sheet id>
GOOGLE_DRIVE_FOLDER_ID=<folder id>
ADMIN_USER=admin
ADMIN_PASSWORD=<something strong>
GOOGLE_SERVICE_ACCOUNT_B64=<base64 of key.json>
```

`GOOGLE_SERVICE_ACCOUNT_FILE` (a path) is best for local dev; the JSON/B64 vars
take precedence when set. Don't forget to **share the Sheet and Drive folder**
with the service account's `client_email`.

## Filling in the attribute meanings

The letter and reference sheet show a short *meaning* under each attribute.
Flexibility meanings are already included. Length, core, and wood meanings are
awaiting the organizer's text — edit the dictionaries in
`app/quiz_data.py` (`LENGTH_MEANINGS`, `CORE_MEANINGS`, `WOOD_MEANINGS`) and they
will appear automatically. No other code changes are needed.

## Notes about the source quiz (please review)

Transcribed faithfully from `the_wand_quiz.md`; a couple of items are worth a
second look before launch (also shown at the top of `/admin`):

- The scoring chart never awards points to the **Intense (I)** category in Q1–Q6,
  so `I` rarely reaches the top two. This makes the **Dragon Heartstring** core and
  **Brittle** flexibility rare.
- **Q4 answer C** and **Q5 answer A** award no points in the chart; encoded as-is.

## Project structure

```text
app/
  main.py          # FastAPI routes
  quiz_data.py     # questions, scoring maps, meanings (edit content here)
  scoring.py       # scoring + wand assignment (Technical Doc §7A)
  storage.py       # local + Google Sheets/Drive backends
  letter.py        # letter HTML rendering
  config.py        # env config (+ tiny .env loader)
  templates/       # landing, quiz, complete, letter, reference, admin
  static/          # css, js, img
api/index.py       # Vercel serverless entrypoint (exports app)
vercel.json        # Vercel routing + file bundling
run.py             # uvicorn runner (local + generic servers)
scripts/start.bat  # one-click Windows start
requirements.txt   # deps for pip/Vercel (mirrors pyproject.toml)
```
