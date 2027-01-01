# TaskFlow API

API REST para gerenciamento de tarefas, desenvolvida com **Python e FastAPI**, utilizando SQLite para persistência de dados.

O projeto tem como objetivo consolidar conhecimentos em desenvolvimento backend, construção de APIs REST, organização de código em camadas e operações CRUD.

## Tecnologias utilizadas

- **Python** — linguagem de programação.
- **FastAPI** — framework para construção da API.
- **Pydantic** — validação e estruturação de dados.
- **SQLite** — banco de dados relacional.
- **Postman** — ferramenta para testes das requisições HTTP.
- **Git e GitHub** — versionamento e gerenciamento do código.

## Funcionalidades

A API permite realizar as principais operações de gerenciamento de tarefas:

- Criar novas tarefas.
- Listar todas as tarefas cadastradas.
- Buscar uma tarefa pelo seu ID.
- Atualizar tarefas existentes.
- Excluir tarefas pelo ID.
- Persistir informações utilizando SQLite.

## Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/tarefas` | Lista todas as tarefas |
| GET | `/tarefas/{id}` | Busca uma tarefa específica |
| POST | `/tarefas` | Cadastra uma nova tarefa |
| PUT | `/tarefas/{id}` | Atualiza uma tarefa |
| DELETE | `/tarefas/{id}` | Exclui uma tarefa |

## Estrutura do projeto

O projeto utiliza uma separação de responsabilidades em camadas:

- **Routes:** responsável por receber e direcionar as requisições HTTP.
- **Service:** concentra a lógica de negócio e o processamento das operações.
- **Repository:** responsável pela comunicação com o banco de dados.

Essa organização busca facilitar a manutenção, a compreensão e a evolução da aplicação.

## Modelo de dados

As tarefas possuem os seguintes atributos:

| Campo | Tipo | Descrição |
|---|---|---|
| id | Integer | Identificador único |
| nome | String | Nome da tarefa |
| prioridade | String | Prioridade da tarefa |
| descricao | String | Descrição da tarefa |

Os identificadores são gerados pelo banco de dados.

## Testes

As requisições HTTP são realizadas e verificadas utilizando o **Postman**, permitindo testar os endpoints, os métodos HTTP e os códigos de resposta da API.

## Objetivos de aprendizado

Este projeto faz parte da minha evolução em desenvolvimento backend, com foco em:

- Construção de APIs REST.
- Manipulação de métodos HTTP.
- Validação de dados com Pydantic.
- Integração entre Python e banco de dados.
- Separação de responsabilidades.
- Tratamento de exceções e códigos de status HTTP.
- Desenvolvimento e testes de aplicações backend.

## Autor

**Calebe Josué**

