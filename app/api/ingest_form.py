from fastapi import APIRouter
from app.models.form_input import FormInput
from app.services.normalizer import normalize_record
from app.services.persistence import save_record
from app.logs.logger import log_ingestion
from app.kafka.producer import publish_event


router = APIRouter(prefix="/ingest", tags=["Ingesta"])


@router.post("/form")
def ingest_form(data: FormInput):

    normalized = normalize_record(
        entity_id=data.entity_id,
        period=data.period,
        variable_name=data.variable_name,
        value=data.value,
        source="form"
    )
    save_record(normalized)
    publish_event("alertas-financieras", normalized)
    log_ingestion(
        source="form",
        entity_id=data.entity_id,
        variable_code=normalized["variable_code"],
        status="success"
    )

    return normalized
