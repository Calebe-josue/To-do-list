from repository import ConexaoBd
from pydantic import BaseModel, ValidationError



class TarefaGet(BaseModel):
    id: int
    nome: str
    prioridade: str
    descricao: str



class TarefaCreate(BaseModel):
    nome: str
    prioridade: str
    descricao: str


class TarefaUpdate(BaseModel):
    id: int
    nome: str
    prioridade: str
    descricao: str



class TarefaService:
    def __init__(self):
        self.__banco = ConexaoBd.ConexaoModel()

    def listar_Tarefas(self) -> list[tuple]:
        return self.__banco.BuscarTodos()

    def buscar_tarefa(self, id: int) -> list[tuple]:
        resultado = self.__banco.BuscarId(id)

        if not resultado:
            raise ValueError("Tarefa não encontrada")

        return resultado
        
        
    def criar_Tarefa(self, nome: str, prioridade: str, descricao: str='') -> bool:
        try:
            tarefa = TarefaCreate.model_validate({
                "nome": nome, 
                "prioridade": prioridade, 
                "descricao": descricao
                })
            self.__banco.InserirTarefas(tarefa.nome, tarefa.prioridade, tarefa.descricao)
            return True
        except ValidationError as e:
            return False


    def atualizar_tarefa(self,id: int, nome: str, prioridade: str, descricao: str='') -> bool:
        try:
            attTarefa = TarefaUpdate.model_validate({
                "id": id,
                "nome": nome, 
                "prioridade": prioridade, 
                "descricao": descricao
                })
            resultado = self.__banco.atualizar_Tarefas(attTarefa.id, attTarefa.nome,attTarefa.prioridade, attTarefa.descricao)
            if resultado == 0:
                raise ValueError("id inválido")
            else:
                return True
        except ValidationError:
            return False

    def excluir_tarefa(self, id: int) -> bool:
        resultado = self.__banco.deletar_Tarefas(id)

        if resultado == 0:
            raise ValueError("Id inválido")
        
        return True
        
            


    