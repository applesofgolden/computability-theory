Computability Theory Frontend (React + Vite)
===========================================

Branding
--------
Sponsored by Apples of Gold LLC.

Environment
-----------
- Copy .env.example to .env and set VITE_API_URL to the FastAPI base URL.

Scripts
-------
- npm run dev
- npm run build
- npm run preview

Pages
-----
- Home (overview)
- Modules (searchable list)
- Module Detail (client-side markdown render)

Search
------
- Simple client-side search across titles and full content (fetches all modules at load time).

Deployment
----------
- Frontend: Netlify (set VITE_API_URL to your backend URL)
- Backend: Cloud Run (set CORS via ALLOWED_ORIGINS)
- Supabase: reserved for future auth/data; not required for public/read-only mode

