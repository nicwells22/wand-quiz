@echo off
REM One-click local start for the Whispering Wands app (Windows), powered by uv.
setlocal
cd /d "%~dp0.."

where uv >nul 2>nul
if errorlevel 1 (
  echo.
  echo uv was not found on your PATH.
  echo Install it from https://docs.astral.sh/uv/ ^(e.g. "pip install uv"^) and re-run.
  echo.
  pause
  exit /b 1
)

echo Syncing dependencies with uv...
uv sync

echo.
echo Starting Whispering Wands at http://127.0.0.1:8000
echo Admin: http://127.0.0.1:8000/admin  (default login: admin / change-me)
echo Press Ctrl+C to stop.
echo.
uv run python run.py

endlocal
