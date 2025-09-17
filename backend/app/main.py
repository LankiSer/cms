
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from .routers import pages, blocks, breadcrumbs

app = FastAPI(title="Block CMS API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pages.router, prefix="/api/v1/pages", tags=["pages"])
app.include_router(blocks.router, prefix="/api/v1/blocks", tags=["blocks"])
app.include_router(breadcrumbs.router, prefix="/api/v1/breadcrumbs", tags=["breadcrumbs"])

@app.get("/api/v1/health")
def health():
    return {"ok": True}
