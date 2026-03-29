import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.services.normalizer import normalize_record

def test_normalize_record():

    result = normalize_record(
        entity_id="B12345678",
        period="2025",
        variable_name="Antigüedad",
        value=12,
        source="manual"
    )

    assert result["entity_id"] == "B12345678"
    assert result["period"] == "2025"
    assert result["variable_name"] == "Antigüedad"
    assert result["value"] == 12
    assert result["source"] == "manual"