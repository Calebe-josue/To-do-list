from repository import ConexaoBd
from pydantic import BaseModel



class tarefa(BaseModel):
    id: int
    nome: str
    prioridade: str
    descricao: str

class TarefaService:
    def __init__(self):
        self.__banco = ConexaoBd.ConexaoModel()



    