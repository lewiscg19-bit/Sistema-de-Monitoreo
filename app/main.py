from fastapi import FastAPI
from app.api.ingest_form import router as ingest_router
from app.api.ingest_api import router as external_pull_router
from app.api.ingest_excel import router as excel_router

app = FastAPI(
    title="Sistema de Monitoreo de Datos Financieros",
    version="1.0.0"
)

app.include_router(ingest_router)
app.include_router(external_pull_router)
app.include_router(excel_router)
