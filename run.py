"""App runner for local dev and server deploys (e.g. Render).

Reads configuration from the environment so the same file works everywhere:
  HOST    - interface to bind (default 127.0.0.1 locally; set 0.0.0.0 on a server)
  PORT    - port to bind (Render/Heroku/etc. inject this; default 8002 locally)
  RELOAD  - "1" to force autoreload, "0" to disable. Defaults to on only when
            binding to localhost, so production (0.0.0.0) never autoreloads.
"""
import os

import uvicorn

if __name__ == "__main__":
    # host = os.environ.get("HOST", "127.0.0.1")
    host = '0.0.0.0'
    port = int(os.environ.get("PORT", "8002"))
    default_reload = "1" if host in ("127.0.0.1", "localhost") else "0"
    reload = os.environ.get("RELOAD", default_reload) == "1"
    uvicorn.run("app.main:app", host=host, port=port, reload=reload)
