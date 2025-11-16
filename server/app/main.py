from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.api.v1 import techs, topics, examples, admin_auth, admin_crud
from app.db import engine
from app.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Szybkie Kursiki Cheatsheet API",
    description="API for managing technology cheatsheets",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

uploads_dir = Path("uploads")
uploads_dir.mkdir(exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(techs.router, prefix="/api/v1")
app.include_router(topics.router, prefix="/api/v1")
app.include_router(examples.router, prefix="/api/v1")
app.include_router(admin_auth.router, prefix="/api/v1")
app.include_router(admin_crud.router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "name": "Szybkie Kursiki Cheatsheet API",
        "version": "1.0.0",
        "docs": "/api/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
