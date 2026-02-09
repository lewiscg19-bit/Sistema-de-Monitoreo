from fastapi import APIRouter, Query
from typing import Optional
from app.database.mongo import get_datos_monitoreo_collection
from app.config.variables_catalog import VARIABLES_CATALOG

router = APIRouter(prefix="/data", tags=["Visualización"])


@router.get("/records")
def get_records(
    entity_id: Optional[str] = Query(None),
    period: Optional[str] = Query(None),
    variable_name: Optional[str] = Query(None)
):
    collection = get_datos_monitoreo_collection()

    query = {}

    if entity_id:
        query["entity_id"] = entity_id

    if period:
        query["period"] = period

    if variable_name:
        variable_entry = next(
            (
                (code, meta)
                for code, meta in VARIABLES_CATALOG.items()
                if meta["name"] == variable_name
            ),
            None
        )
        if variable_entry:
            code, _ = variable_entry
            query["variable_code"] = code

    data = list(collection.find(query, {"_id": 0}))

    return {
        "filters": query,
        "records_found": len(data),
        "data": data
    }
