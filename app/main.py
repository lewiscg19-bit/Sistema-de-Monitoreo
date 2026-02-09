from fastapi import FastAPI
from app.api.ingest_form import router as ingest_router
from app.api.ingest_api import router as external_pull_router
from app.api.ingest_excel import router as excel_router
from app.routes import catalog
from fastapi.middleware.cors import CORSMiddleware
from app.api import data_viewer

app = FastAPI(
    title="Sistema de Monitoreo de Datos Financieros",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vue (vite)
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest_router)
app.include_router(external_pull_router)
app.include_router(excel_router)
app.include_router(catalog.router)
app.include_router(data_viewer.router)
