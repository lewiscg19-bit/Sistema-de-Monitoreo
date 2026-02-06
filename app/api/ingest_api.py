from fastapi import APIRouter
from app.services.external_client import fetch_external_data
from app.services.normalizer import normalize_record
from app.services.persistence import save_record
from app.logs.logger import log_ingestion
from app.kafka.producer import publish_event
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
            publish_event("alertas-financieras", normalized)
            log_ingestion(
                source="external_api",
                entity_id=normalized["entity_id"],
                variable_code=normalized["variable_code"],
                status="SUCCESS"
            )

            normalized_records.append(normalized)

        except Exception as e:
            log_ingestion(
                source="external_api",
                entity_id=item.get("entity_id", "UNKNOWN"),
                variable_code=item.get("variable_name", "UNKNOWN"),
                status="ERROR",
                message=str(e)
            )
            continue

    return {
        "records_received": len(raw_data),
        "records_processed": len(normalized_records),
        "data": normalized_records
    }


