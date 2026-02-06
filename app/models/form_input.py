from pydantic import BaseModel, Field
from typing import Any

class FormInput(BaseModel):
    entity_id: str 
    period: str 
    variable_name: str 
    value: Any
