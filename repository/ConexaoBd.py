"""Criação do banco de dados, sem firula
    This is basic database, I apologize for that.
"""

from database import Database


class ConexaoModel():
    def __init__(self):
        self._database = Database.DataBase()


    def BuscarTodos(self) -> list[tuple]:
        conexao, cursor = self._database.Conectar()
        cursor.execute("SELECT * FROM tarefas")
        dados = cursor.fetchall()
        conexao.close()
        return dados
    

    def BuscarId(self, id: int) -> list[tuple]:
        conexao, cursor = self._database.Conectar()
        cursor.execute("SELECT * FROM tarefas WHERE id = ?", (id,))
        dados = cursor.fetchall()
        conexao.close()
        return dados    
    

    def InserirTarefas(self, nome: str, prioridade: str, descricao: str):
        conexao, cursor = self._database.Conectar()
        cursor.execute(
            "INSERT INTO tarefas (nome, prioridade, descricao) VALUES (?, ?, ?)",
            (nome, prioridade, descricao),
        )
        conexao.commit()
        conexao.close()


    def atualizar_Tarefas(self, id: int, nome: str, prioridade: str, descricao: str):
        conexao, cursor = self._database.Conectar()
        cursor.execute(
            "UPDATE tarefas SET nome = ?, prioridade = ?, descricao = ? WHERE id = ?",
            (nome, prioridade, descricao, id),
        )
        
        conexao.commit()
        conexao.close()
        return cursor.rowcount
        
        

    def deletar_Tarefas(self, id: int):
        conexao, cursor = self._database.Conectar()
        cursor.execute("DELETE FROM tarefas WHERE id = ?", (id,))
        conexao.commit()
        conexao.close()
        return cursor.rowcount