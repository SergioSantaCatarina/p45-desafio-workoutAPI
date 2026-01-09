from uuid import uuid4
from fastapi import APIRouter, status, Body, HTTPException
from pydantic import UUID4
from sqlalchemy.exc import IntegrityError

from categoria.schemas import CategoriaIn, CategoriaOut
from categoria.medels import CategoriaModel
from contrib.dependencies import DatabaseDependency
from sqlalchemy import select

router = APIRouter()

@router.post(
    '/', 
    summary="Cadastrar nova categoria",
    status_code=status.HTTP_201_CREATED,
    response_model=CategoriaOut,
)

async def post(
    db_session: DatabaseDependency, 
    categoria_in: CategoriaIn = Body(...)
) -> CategoriaOut:
    try:   
        categoria_out = CategoriaOut(id=uuid4(), **categoria_in.model_dump())
        categoria_model = CategoriaModel(**categoria_out.model_dump())
        db_session.add(categoria_model)
        await db_session.commit()
        return categoria_out
    except IntegrityError:
        await db_session.rollback() # Roll back the transaction
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f'Já existe uma categoria cadastrada com o nome {categoria_in.nome}'
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail='Ocorreu um erro ao salvar os dados da categoria no banco de dados'
        )

@router.get(
    '/', 
    summary="Listar categorias cadastradas",
    status_code=status.HTTP_200_OK,
    response_model=list[CategoriaOut],
)

async def query(db_session: DatabaseDependency, limit:int = 10, skip:int=0) -> list[CategoriaOut]:
    categorias: list[CategoriaOut] = (await db_session.execute(select(CategoriaModel).limit(limit).offset(skip))).scalars().all()
    return categorias

@router.get(
    '/{id}', 
    summary="Consultar categoria cadastrada pelo seu id",
    status_code=status.HTTP_200_OK,
    response_model=CategoriaOut,
)

async def query(id: UUID4, db_session: DatabaseDependency) -> CategoriaOut:
    categoria: CategoriaOut = (
        await db_session.execute(select(CategoriaModel).filter_by(id=id))
    ).scalars().first()

    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail='Categoria não está cadastrada para o id informado'
        )
    else:
        return categoria