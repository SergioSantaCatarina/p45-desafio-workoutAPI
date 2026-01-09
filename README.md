# Desenvolvendo sua Primeira API com FastAPI, Python e Docker

## Objetivo do desafio

Este projeto tem por objetivo implementar o desafio de projeto "Desenvolvendo sua Primeira API com FastAPI, Python e Docker" no âmbito do Bootcamp "Luizalabas - Back-End com Python" realizado pela DIO.

## API WorkoutAPI

Esta é uma API de competição de crossfit chamada WorkoutAPI. É uma API pequena, devido a ser um projeto mais hands-on e simplificado. Uma API de poucas tabelas, mas com o necessário você aprender como utilizar o FastAPI.

## Features

O objetivo deste desafio é desenvolver uma API com as seguintes funcionalidades:

![alt text](image.png)

## Requisitos técnicos

A partir de uma implementação preliminar, feita acompanhando a professora, implementar as seguintes melhorias:

- adicionar query parameters nos endpoints
  - atleta
      - nome
      - cpf
- customizar response de retorno de endpoints
  - get all
      - atleta
          - nome
          - centro_treinamento
          - categoria
- Manipular exceção de integridade dos dados em cada módulo/tabela
  - sqlalchemy.exc.IntegrityError e devolver a seguinte mensagem: “Já existe um atleta cadastrado com o cpf: x”
  - status_code: 303
- Adicionar paginação utilizando a lib: fastapi-pagination
  - limit e offset

## Tecnologias/pacotes empregadas
- Python
- FastAPI
- SQLAlchemi
- postgres/docker
- DBeaver
- pydantic
- alembic
- Swagger/openapi
- VSCode como IDE
- poetry
- uvicorn

## Swagger

![alt text](image.png)


## Observações

  
  II - Em função da minha pouca experiência nas ferramentas e em python, fiz a implementação inicial seguindo a demonstração do professor. As melhorias implementei por minha conta a partir do aprendizado adquirido em módulos posteriores.

  III - Com certeza, muito aprendizado, no obstante não ter o conhecimento de todas as ferramentas e framework empregados. Compreendo que estes devem ter sido explicados detalhadamente em outros cursos, assim, me coube lidar com isso na medida do possível.


  ## Author
  Sérgio Santa Catarina.

  Janeiro de 2026.

