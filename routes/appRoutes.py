from fastapi import APIRouter,HTTPException
from pydantic import BaseModel

"""Criação completa das rotas da minha API"""


router = APIRouter()

@router.get("/tarefas")
def obter_tarefas():
    pass


@router.get("/tarefas/{id}")
def obter_tarefasId():
    pass

 
@router.put("/tarefas/{id}")
def alterar_tarefa():
    pass


@router.post("/tarefas")
def criar_tarefa():
    pass


@router.delete("/tarefas/{id}")
def deletar_tarefa():
    pass