from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
from app.services.normalizer import normalize_record
from app.services.persistence import save_record 

router = APIRouter(prefix="/ingest", tags=["Ingesta Excel"])


@router.post("/excel")
def ingest_excel(file: UploadFile = File(...)):

    if not file.filename.endswith(".xlsx"):
        raise HTTPException(status_code=400, detail="El archivo debe ser .xlsx")

    try:
        df = pd.read_excel(file.file)
    except Exception:
        raise HTTPException(status_code=400, detail="No se pudo leer el archivo Excel")

    required_columns = {"CIF", "Periodo", "Variable", "Valor"}

    if not required_columns.issubset(df.columns):
        raise HTTPException(
            status_code=400,
            detail=f"El Excel debe contener las columnas: {required_columns}"
        )

    records = []

    for _, row in df.iterrows():
        try:
            normalized = normalize_record(
                entity_id=str(row["CIF"]),
                period=str(row["Periodo"]),
                variable_name=row["Variable"],
                value=float(row["Valor"]),
                source="excel"
            )
            save_record(normalized)
            records.append(normalized)
        except Exception:
            continue  # fila inválida → se ignora (defendible)

    return {
        "records_processed": len(records),
        "data": records
    }
