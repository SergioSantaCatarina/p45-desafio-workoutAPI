from typing import Annotated
from pydantic import Field, UUID4
from contrib.schemas import BaseSchema

class CentroTreinamento(BaseSchema):
    nome: Annotated[str, Field(description="Nome do centro de treinamento", example="CT King", max_length=20)]
    endereco: Annotated[str, Field(description="Endereço do centro de treinamento", example="Rua X, Q2", max_length=60)]
    proprietario: Annotated[str, Field(description="Proprietário do centro de treinamento", example="Marco Véio", max_length=30)]

class CentroTreinamentoIn(CentroTreinamento):
    pass 

class CentroTreinamentoAtleta(BaseSchema):
    nome: Annotated[str, Field(description='Nome do centro de treinamento', example='CT King', max_length=20)]


class CentroTreinamentoOut(CentroTreinamento):
    id: Annotated[UUID4, Field(description='Identificador do centro de treinamento')]    