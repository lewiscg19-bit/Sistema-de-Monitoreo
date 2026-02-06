from fastapi import APIRouter
from app.models.form_input import FormInput
from app.services.normalizer import normalize_record
from app.services.persistence import save_record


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
    return normalized
