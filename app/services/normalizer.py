from app.config.variables_catalog import VARIABLES_CATALOG
from fastapi import HTTPException

def normalize_record(
    *,
    entity_id: str,
    period: str,
    variable_name: str,
    value: float,
    source: str
) -> dict:
    """
    Normaliza cualquier entrada (form, excel, api externa)
    a un formato JSON estándar del sistema
    """

    # Buscar variable por denominación
    variable_entry = next(
        (
            (code, meta)
            for code, meta in VARIABLES_CATALOG.items()
            if meta["name"] == variable_name
        ),
        None
    )

    if not variable_entry:
        raise HTTPException(status_code=400, detail="Variable no válida")

    code, meta = variable_entry

    return {
        "entity_id": entity_id,
        "period": period,
        "variable_code": code,
        "variable_name": meta["name"],
        "value": value,
        "source": source
    }