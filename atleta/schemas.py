# Os schemas servem para validar e serializar os dados. Em resumo, são classes que representam as entidades do modelo. Dados que aparecerão no json de retorno passam pelos schemas.
from pydantic import Field, PositiveFloat
# Importando o Annotated do typing que facilita a definição de typagem, regaras de validação e outras propriedades dos atributos das classes do schema.
from typing import Annotated, Optional
# Para reduzir imports da pydantic e configurações comuns à diferentes classes, fatorou-se o código colocando a importação da ýdantic e a criação da BaseSchema em contrib/schemas.py a ser importado nas classes do modelo.
from contrib.schemas import BaseSchema, OutMixin
from categoria.schemas import CategoriaIn
from centro_treinamento.schemas import CentroTreinamentoAtleta

# Definição das classes do schema herdando de BaseSchema
class Atleta(BaseSchema):
    nome: Annotated[str, Field(description="Nome do atleta", example="Sérgio", max_length=50)]
    cpf: Annotated[str, Field(description="CPF do atleta", example="12345678901", max_length=11)]
    idade: Annotated[int, Field(description="Idade do atleta", example=65)]
    peso: Annotated[PositiveFloat, Field(description="Peso do atleta", example=78.40)]
    altura: Annotated[PositiveFloat, Field(description="Altura do atleta", example=1.68)]
    sexo: Annotated[str, Field(description="Sexo do atleta", example="M", max_length=1)]
    categoria: Annotated[CategoriaIn, Field(Description='Categoria do atleta')]
    centro_treinamento: Annotated[CentroTreinamentoAtleta, Field(Description='Centro de treinamento do atleta')]

class AtletaIn(Atleta):
   pass

class AtletaOut(Atleta, OutMixin):
    pass

class AtletaUpdate(BaseSchema):
    nome: Annotated[Optional[str], Field(None, description="Nome do atleta", example="Sérgio", max_length=50)]
    idade: Annotated[Optional[int], Field(None, description="Idade do atleta", example=65)]

class AtletaListarOut(BaseSchema):
    nome: Annotated[Optional[str], Field(None, description="Nome do atleta", example="Sérgio", max_length=50)]
    categoria: Annotated[CategoriaIn, Field(Description='Categoria do atleta')]
    centro_treinamento: Annotated[CentroTreinamentoAtleta, Field(Description='Centro de treinamento do atleta')]
