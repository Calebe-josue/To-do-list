"""Criação do banco de dados, sem firula
    This is basic database, I apologize for that.
"""

import sqlite3


class ConexaoModel():
    def __init__(self):
        self.diretorio_ = r"C:\Users\nazir\OneDrive\Documentos\Projeto To-Do-List\To-do-list\repository\banco.db"


    def Conectar(self):
        conexao = sqlite3.connect(self.diretorio)
        cursor = conexao.cursor()
        return conexao, cursor


    def CriarTabelaTarefas(self):
        conexao, cursor = self.Conectar()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                prioridade TEXT NOT NULL,
                descricao TEXT
            )
            """
        )
        conexao.commit()
        conexao.close()


    def BuscarTodos(self) -> list[tuple]:
        conexao, cursor = self.conectar()
        self.CriarTabelaTarefas()
        cursor.execute("SELECT * FROM tarefas")
        dados = cursor.fetchall()
        conexao.close()
        return dados
    

    def BuscarId(self, id: int) -> list[tuple]:
        conexao, cursor = self.conectar()
        self.CriarTabelaTarefas()
        cursor.execute("SELECT * FROM tarefas WHERE id = ?", (id,))
        dados = cursor.fetchall()
        conexao.close()
        return dados    
    

    def InserirTarefas(self, titulo: str, autor: str):
        conexao, cursor = self.conectar()
        self.CriarTabelaTarefas()
        cursor.execute(
            "INSERT INTO tarefas (titulo, autor) VALUES (?, ?)",
            (titulo, autor),
        )
        conexao.commit()
        conexao.close()


    def atualizar_Tarefas(self, id: int, titulo: str, autor: str):
        conexao, cursor = self.conectar()
        self.CriarTabelaTarefas()
        cursor.execute(
            "UPDATE tarefas SET titulo = ?, autor = ? WHERE id = ?",
            (titulo, autor, id),
        )
        conexao.commit()
        conexao.close()


    def deletar_Tarefas(self, id: int):
        conexao, cursor = self.conectar()
        self.CriarTabelaTarefas()
        cursor.execute("DELETE FROM tarefas WHERE id = ?", (id,))
        conexao.commit()