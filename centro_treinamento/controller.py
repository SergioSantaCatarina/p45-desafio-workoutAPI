from uuid import uuid4
from fastapi import APIRouter, status, Body, HTTPException
from pydantic import UUID4

from centro_treinamento.schemas import CentroTreinamentoIn, CentroTreinamentoOut
from centro_treinamento.models import CentroTreinamentoModel
from contrib.dependencies import DatabaseDependency
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError


router = APIRouter()

@router.post(
    '/', 
    summary="Cadastrar um novo Centro de Treinamento",
    status_code=status.HTTP_201_CREATED,
    response_model=CentroTreinamentoOut,
)

async def post(
    db_session: DatabaseDependency, 
    centro_treinamento_in: CentroTreinamentoIn = Body(...)
) -> CentroTreinamentoOut:
    try:
        centro_treinamento_out = CentroTreinamentoOut(id=uuid4(), **centro_treinamento_in.model_dump())
        centro_treinamento_model = CentroTreinamentoModel(**centro_treinamento_out.model_dump())
        db_session.add(centro_treinamento_model)
        await db_session.commit()
        return centro_treinamento_out

    except IntegrityError:
        await db_session.rollback() # Roll back the transaction
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f'Já existe um centro de treinamento cadastrado com o nome {centro_treinamento_in.nome}'
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail='Ocorreu um erro ao salvar os dados do centro de treinamento no banco de dados'
        )


@router.get(
    '/', 
    summary="Listar centros de treinamento cadastrados",
    status_code=status.HTTP_200_OK,
    response_model=list[CentroTreinamentoOut],
)

#async def query(db_session: DatabaseDependency) -> list[CentroTreinamentoOut]:
async def query(db_session: DatabaseDependency, limit:int = 10, skip:int=0) -> list[CentroTreinamentoOut]:
    #centros_treinamento: list[CentroTreinamentoOut] = (await db_session.execute(select(CentroTreinamentoModel))).scalars().all()
    centros_treinamento: list[CentroTreinamentoOut] = (await db_session.execute(select(CentroTreinamentoModel).limit(limit).offset(skip))).scalars().all()
    return centros_treinamento

@router.get(
    '/{id}', 
    summary="Consultar centro de treinamento cadastrado pelo seu id",
    status_code=status.HTTP_200_OK,
    response_model=CentroTreinamentoOut,
)

async def query(id: UUID4, db_session: DatabaseDependency) -> CentroTreinamentoOut:
    centro_treinamento: CentroTreinamentoOut = (
        await db_session.execute(select(CentroTreinamentoModel).filter_by(id=id))
    ).scalars().first()

    if not centro_treinamento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail='Centro de treinamento não está cadastrada para o id informado'
        )
    else:
        return centro_treinamento