Cloud Run deployment (FastAPI backend)
=====================================

Prereqs
-------
- Google Cloud project with Cloud Run and Artifact Registry enabled
- gcloud CLI authenticated and configured (gcloud init)

Build and deploy
----------------
Run these from the course directory: courses/2-phil-cs/2-computability-theory

1) Build the image (note the Dockerfile path):
   docker build -f backend/Dockerfile -t REGION-docker.pkg.dev/PROJECT_ID/backend/computability-api:latest .

2) Push the image:
   docker push REGION-docker.pkg.dev/PROJECT_ID/backend/computability-api:latest

3) Deploy to Cloud Run:
   gcloud run deploy computability-api \
     --image=REGION-docker.pkg.dev/PROJECT_ID/backend/computability-api:latest \
     --platform=managed \
     --region=REGION \
     --allow-unauthenticated \
     --port=8080 \
     --set-env-vars=ALLOWED_ORIGINS=https://YOUR_NETLIFY_SITE.netlify.app

Notes
-----
- The Dockerfile expects the build context to include the markdown files, so run docker build from the course folder (.) not from backend/.
- CONTENT_DIR is resolved to /app in the container; module-*.md are copied there by the Dockerfile.
- After deploy, your base URL will be like https://computability-api-xxxxxxxx-uc.a.run.app
  Use this URL as VITE_API_URL on Netlify.

