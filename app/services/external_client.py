import requests

EXTERNAL_API_URL = "http://127.0.0.1:9000/financial-data"


def fetch_external_data():
    response = requests.get(
        EXTERNAL_API_URL,
        timeout=10,
        proxies={"http": None, "https": None}  # 👈 CLAVE
    )
    response.raise_for_status()
    payload = response.json()
    return payload["data"]
