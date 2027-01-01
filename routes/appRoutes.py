from fastapi import APIRouter,HTTPException
from service import TarefaService


"""Criação completa das rotas da minha API"""


router = APIRouter()

controller = TarefaService.TarefaService()



@router.get("/tarefas")
def obter_tarefas():
    return controller.listar_Tarefas()


@router.get("/tarefas/{id}")
def obter_tarefasId(id: int):
    try:
        return controller.buscar_tarefa(id)
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Id não encontrado"
            )

 
@router.put("/tarefas/{id}")
def alterar_tarefa(id:int, tarefa : TarefaService.TarefaUpdate):   
    try:
        if controller.atualizar_tarefa(id, tarefa.nome, tarefa.prioridade, tarefa.descricao):
            return {"detail":"tarefa atualizada com sucesso"}
        else:
            raise HTTPException(status_code=404, detail="Id não encontrado")

    except ValueError:
        raise HTTPException(status_code=404, detail="Id não encontrado")
    


@router.post("/tarefas")
def criar_tarefa(tarefa : TarefaService.TarefaCreate ):
    if controller.criar_Tarefa(tarefa.nome, tarefa.prioridade, tarefa.descricao):
        return {"detail": "Tarefa criada com sucesso"}
    else:
        raise HTTPException(status_code=400, detail="Valores inválidos")
    


@router.delete("/tarefas/{id}")
def deletar_tarefa(id: int):
    try:
        if controller.excluir_tarefa(id):
            return {"detail":"Tarefa excluída com sucesso"}
    except ValueError:
        raise HTTPException(status_code=404, detail="Id não encontrado")