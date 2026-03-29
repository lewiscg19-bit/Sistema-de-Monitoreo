import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from unittest.mock import patch, MagicMock
from app.services.external_client import fetch_external_data


@patch("app.services.external_client.requests.get")
def test_fetch_external_data(mock_get):

    # Datos simulados que devolvería la API
    fake_api_response = {
        "data": [
            {
                "entity_id": "B12345678",
                "period": "2025",
                "variable_name": "Antigüedad",
                "value": 12
            }
        ]
    }

    # Crear objeto de respuesta falso
    mock_response = MagicMock()
    mock_response.json.return_value = fake_api_response
    mock_response.raise_for_status.return_value = None

    # Cuando se llame requests.get devolverá la respuesta falsa
    mock_get.return_value = mock_response

    # Ejecutar función
    result = fetch_external_data()

    # Verificar resultado
    assert result == fake_api_response["data"]