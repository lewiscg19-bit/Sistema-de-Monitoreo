from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "sistema_alerta"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

def get_datos_monitoreo_collection():
    return db["datos_monitoreo"]
