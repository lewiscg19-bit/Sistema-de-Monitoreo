from fastapi import APIRouter
from app.services.external_client import fetch_external_data
from app.services.normalizer import normalize_record
from app.services.persistence import save_record 

router = APIRouter(prefix="/ingest", tags=["Ingesta Externa Pull"])


@router.post("/external/pull")
def pull_external_data():

    raw_data = fetch_external_data()
    normalized_records = []

    for item in raw_data:
        try:
            normalized = normalize_record(
                entity_id=item["entity_id"],
                period=item["period"],
                variable_name=item["variable_name"],
                value=item["value"],
                source="external_api"
            )
            save_record(normalized)
            normalized_records.append(normalized)
        except Exception:
            continue  # registro inválido → se ignora

    return {
        "records_received": len(raw_data),
        "records_processed": len(normalized_records),
        "data": normalized_records
    }

