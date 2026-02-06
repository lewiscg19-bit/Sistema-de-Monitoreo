from app.database.mongo import get_datos_monitoreo_collection

def save_record(record: dict):
    collection = get_datos_monitoreo_collection()
    collection.insert_one(record.copy())
