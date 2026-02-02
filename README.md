# API de Gerenciamento de Contatos (Flask)

Este projeto é uma **API RESTful** desenvolvida em Python utilizando o framework Flask. O objetivo é fornecer uma interface programática para gerenciar uma lista de contatos, permitindo operações completas de CRUD (Create, Read, Update, Delete).

## 🚀 Funcionalidades (CRUD)

A API permite realizar as seguintes operações:

- **Listar todos os contatos**: Retorna a lista completa de registros.
- **Buscar por nome**: Filtra um contato específico através de um parâmetro na URL.
- **Adicionar novo contato**: Insere um novo registro via corpo da requisição (JSON).
- **Editar contato**: Atualiza as informações de um contato existente.
- **Remover contato**: Exclui um registro da lista permanentemente.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Flask**: Micro-framework para desenvolvimento web e APIs.
- **JSON**: Formato padrão para intercâmbio de dados.

## 📂 Estrutura do Projeto

- `app.py`: Arquivo principal contendo a configuração do servidor Flask e a definição de todas as rotas da API.
- **Armazenamento**: Os dados são mantidos em memória (lista de dicionários) durante a execução do servidor.

## 📍 Endpoints da API

Abaixo estão as rotas disponíveis na aplicação, rodando por padrão em `http://localhost:5100`:

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| **GET** | `/contatos` | Retorna todos os contatos cadastrados. |
| **GET** | `/contatos/<nome>` | Retorna os detalhes de um contato específico. |
| **POST** | `/contatos` | Cria um novo contato (requer corpo JSON). |
| **PUT** | `/contatos/<nome>` | Atualiza os dados de um contato existente. |
| **DELETE** | `/contatos/<nome>` | Remove um contato da lista. |

## 📝 Formato de Dados (Exemplo)

As requisições enviadas e recebidas utilizam o seguinte formato JSON:

{
  "nome": "João",
  "numero": 11968370924
}

*Projeto desenvolvido para fins de estudo e aprimoramento*