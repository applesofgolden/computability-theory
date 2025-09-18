Netlify deployment (Frontend)
=============================

Prereqs
-------
- Netlify account
- Backend deployed and reachable (or your local backend URL for testing)

Steps
-----
1) Create a new site in Netlify from your Git repository (this folder is frontend/).
2) Build settings:
   - Build command: npm run build
   - Publish directory: dist
3) Environment variables:
   - VITE_API_URL = https://YOUR_CLOUD_RUN_BACKEND_URL
4) Save and deploy.

Redirects / SPA
---------------
- netlify.toml in this folder already configures a SPA fallback so deep links work.

Post-deploy check
-----------------
- Visit your Netlify site URL and ensure the Modules page loads titles from the API.
- If blocked by CORS, set ALLOWED_ORIGINS on the backend to your Netlify site URL.

