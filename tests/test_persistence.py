import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from unittest.mock import patch, MagicMock
from app.services.persistence import save_record


@patch("app.services.persistence.get_datos_monitoreo_collection")
def test_save_record(mock_get_collection):

    # registro de prueba
    fake_record = {
        "entity_id": "B12345678",
        "period": "2025",
        "variable_name": "Antigüedad",
        "value": 12,
        "source": "manual"
    }

    # mock de la colección de Mongo
    mock_collection = MagicMock()
    mock_get_collection.return_value = mock_collection

    # ejecutar función
    save_record(fake_record)

    # verificar que insert_one fue llamado
    mock_collection.insert_one.assert_called_once_with(fake_record.copy())