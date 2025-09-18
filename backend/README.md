Computability Theory API (FastAPI)
==================================

Endpoints
---------
- GET /api/health
- GET /api/modules
- GET /api/modules/{slug}

Content source
--------------
- Reads Markdown from the sibling course directory (this folder is inside the course). It matches files: module-*.md
- The module slug equals the filename without .md (e.g., module-2-turing-machines)
- The numeric prefix after "module-" determines ordering
- The first H1 (# ) in each file is used as the title

Run locally
-----------
1) Create a virtual environment and install deps:
   python -m venv .venv && .venv/Scripts/activate  # Windows PowerShell
   pip install -r requirements.txt

2) Start the dev server:
   uvicorn app.main:app --reload --port 8000

CORS
----
- Allowed origins default to http://localhost:5173 (Vite dev). Override with ALLOWED_ORIGINS env var (comma-separated).

