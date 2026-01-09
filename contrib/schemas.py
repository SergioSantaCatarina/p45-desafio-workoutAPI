from typing import Annotated
from pydantic import BaseModel, UUID4, Field
from datetime import datetime

class BaseSchema(BaseModel):
    class Config:
        extra = "forbid"        # para não aceitar campos extras
        from_attributes = True  # para fazer conversão de model/schema e schema/model

class OutMixin(BaseSchema):
    id: Annotated[UUID4, Field(description = 'Identificador')]
    created_at: Annotated[datetime, Field(description='Data de cadastramento')]
