from fastapi import APIRouter
from app.config.variables_catalog import VARIABLES_CATALOG

router = APIRouter(prefix="/catalog", tags=["Catálogo"])

@router.get("/variables")
def get_variables():
    return {
        "variables": [meta["name"] for meta in VARIABLES_CATALOG.values()]
    }
