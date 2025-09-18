from typing import List
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import ALLOWED_ORIGINS
from app.services import content as content_service
from app.models.schemas import ModuleMeta, ModuleDetail

app = FastAPI(title="Computability Theory API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health():
    return {"status": "ok"}


@app.get("/api/modules", response_model=List[ModuleMeta])
async def list_modules():
    return content_service.list_modules()


@app.get("/api/modules/{slug}", response_model=ModuleDetail)
async def get_module(slug: str):
    md = content_service.get_module(slug)
    if md is None:
        raise HTTPException(status_code=404, detail="Module not found")
    return md

