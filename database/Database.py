import sqlite3

"""Estrutura do Banco de dados, com apenas uma tabela única sem primary key (sem relacionamento com outras tabelas por enquanto). Pretendo adicionar mais algumas depois.

This is the basic structure of the database. I'm still thinking about new ideas.
"""

class DataBase:
    def __init__(self):
        self._diretorio = r"C:\Users\nazir\OneDrive\Documentos\Projeto To-Do-List\To-do-list\database\banco.db"
        self.CriarTabelaTarefas()


    def Conectar(self):
        conexao = sqlite3.connect(self._diretorio)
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