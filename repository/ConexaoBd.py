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
    

    def InserirTarefas(self, titulo: str, autor: str):
        conexao, cursor = self._database.Conectar()
        cursor.execute(
            "INSERT INTO tarefas (titulo, autor) VALUES (?, ?)",
            (titulo, autor),
        )
        conexao.commit()
        conexao.close()


    def atualizar_Tarefas(self, id: int, titulo: str, autor: str):
        conexao, cursor = self._database.Conectar()
        cursor.execute(
            "UPDATE tarefas SET titulo = ?, autor = ? WHERE id = ?",
            (titulo, autor, id),
        )
        conexao.commit()
        conexao.close()


    def deletar_Tarefas(self, id: int):
        conexao, cursor = self._database.Conectar()
        cursor.execute("DELETE FROM tarefas WHERE id = ?", (id,))
        conexao.commit()
        conexao.close()