from datetime import datetime
from uuid import uuid4
from fastapi import APIRouter, status, Body, HTTPException
from pydantic import UUID4
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from atleta.schemas import AtletaIn, AtletaOut, AtletaUpdate, AtletaListarOut
from atleta.models import AtletaModel
from categoria.medels import CategoriaModel
from centro_treinamento.models import CentroTreinamentoModel
from contrib.dependencies import DatabaseDependency

router = APIRouter()

@router.post(
    '/', 
    summary="Cadastrar novo atleta",
    status_code=status.HTTP_201_CREATED,
    response_model=AtletaOut
)

async def post(
    db_session: DatabaseDependency, 
    atleta_in: AtletaIn = Body(...)
) -> AtletaOut:
    
    #busca categoria do atleta pelo nome para informar o id para chave estrangeira em atleta
    categoria_atleta=atleta_in.categoria.nome
    categoria = (await db_session.execute(
        select(CategoriaModel).filter_by(nome=categoria_atleta))
    ).scalars().first()

    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'A categoria {categoria_atleta} do atleta não está cadastrada em categorias'
        )

    #busca centro de treinamento do atleta pelo nome para informar o id para chave estrangeira em atleta
    ct_atleta=atleta_in.centro_treinamento.nome
    centro_treinamento = (await db_session.execute(
        select(CentroTreinamentoModel).filter_by(nome=ct_atleta))
    ).scalars().first()

    if not centro_treinamento:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'O Centro de treinamento {ct_atleta} do atleta não está cadastrada em centros de treinamento'
        )
    # popula atleta a cadastrar e persiste os dados no banco de dados
    try:
        atleta_out = AtletaOut(id=uuid4(), created_at = datetime.utcnow(), **atleta_in.model_dump())
        atleta_model = AtletaModel(**atleta_out.model_dump(exclude={'categoria','centro_treinamento'}))
        atleta_model.categoria_id=categoria.pk_id
        atleta_model.centro_treinamento_id = centro_treinamento.pk_id
        db_session.add(atleta_model)
        await db_session.commit()
    except IntegrityError:
        await db_session.rollback() # Roll back the transaction
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f'Já existe um atleta cadastrado com o cpf {atleta_in.cpf}'
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail='Ocorreu um erro ao salvar os dados do atleta no banco de dados'
        )
    return atleta_out

# Litar todos os atletas cadastrados
@router.get(
    '/', 
    summary="Listar todos os atletas cadastrados",
    status_code=status.HTTP_200_OK,
    #response_model=list[AtletaOut],
    response_model=list[AtletaListarOut]
)

async def query(db_session: DatabaseDependency, limit:int = 10, skip:int=0) -> list[AtletaListarOut]:
    atletas: list[AtletaListarOut] = (await db_session.execute(select(AtletaModel).limit(limit).offset(skip))).scalars().all()
    return atletas

# Consultar um atleta pela chave
@router.get(
    '/{id}', 
    summary="Consultar atleta cadastrado pelo seu id",
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)

async def query(id: UUID4, db_session: DatabaseDependency) -> AtletaOut:
    atleta: AtletaOut = (
        await db_session.execute(select(AtletaModel).filter_by(id=id))
    ).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail='Atleta não está cadastrado para o id informado'
        )
    else:
        return atleta
    
# Editar um atleta
@router.patch(
    '/{id}', 
    summary="Editar um atleta dado o seu id",
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)

async def get(id: UUID4, 
    db_session: DatabaseDependency,
    atleta_up: AtletaUpdate = Body(...)) -> AtletaOut:
    
    atleta: AtletaOut = (
        await db_session.execute(select(AtletaModel).filter_by(id=id))
    ).scalars().first()

    if not AtletaModel:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail='Atleta não está cadastrado para o id informado'
        )
    else:
        atleta_update = atleta_up.model_dump(exclude_unset=True)
        for key, value in atleta_update.items():
            setattr(atleta, key, value)
        await db_session.commit()
        await db_session.refresh(atleta)    
        return atleta
    
# Remover um atleta do cadastro dada a sua chave(id)
@router.delete(
    '/{id}', 
    summary="Remover um atleta do cadastrado dado o seu id",
    status_code=status.HTTP_204_NO_CONTENT,
)

async def get(id: UUID4, db_session: DatabaseDependency) -> None:
    atleta: AtletaOut = (
        await db_session.execute(select(AtletaModel).filter_by(id=id))
    ).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail='Atleta não está cadastrado para o id informado'
        )
    else:
        await db_session.delete(atleta)
        await db_session.commit() 

# Consultar um atleta pelo nome
@router.get(
    '/nomes/{nome}', 
    summary="Consultar atleta cadastrado pelo seu nome",
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)

async def get_nome(nome: str, db_session: DatabaseDependency) -> AtletaOut:
    atleta: AtletaOut = (
        await db_session.execute(select(AtletaModel).filter_by(nome=nome))
    ).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail='Não há Atleta cadastrado para o nome informado'
        )
    else:
        return atleta
    

# Consultar um atleta pelo CPF
@router.get(
    '/cpf/{cpf}', 
    summary="Consultar atleta cadastrado pelo seu CPF",
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)

async def get_nome(cpf: str, db_session: DatabaseDependency) -> AtletaOut:
    atleta: AtletaOut = (
        await db_session.execute(select(AtletaModel).filter_by(cpf=cpf))
    ).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail='Não há Atleta cadastrado para o cpf informado'
        )
    else:
        return atleta