# 📱 SmartFix API

Uma API REST desenvolvida com **FastAPI** para gerenciamento de uma assistência técnica de celulares.

O projeto simula um sistema interno utilizado por uma assistência técnica para gerenciar clientes, ordens de serviço e relatórios técnicos, utilizando autenticação JWT, controle de permissões e geração de documentos.

Este projeto está sendo desenvolvido como parte do meu portfólio com o objetivo de aplicar boas práticas de desenvolvimento Backend utilizando Python.

---

# 🚀 Tecnologias

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Pydantic
- JWT Authentication
- Pytest
- Docker *(futuramente)*

---

# 📋 Funcionalidades

- Autenticação com JWT
- Controle de acesso por perfis
- Cadastro de usuários
- Cadastro de clientes
- Gerenciamento de Ordens de Serviço
- Relatórios Técnicos
- Geração de PDF
- Testes automatizados

---

# 👥 Tipos de Usuário

## Administrador

- Gerenciar usuários
- Gerenciar clientes
- Aprovar Ordens de Serviço
- Finalizar Ordens
- Gerar relatórios

## Técnico

- Criar Ordens de Serviço
- Atualizar Ordens
- Registrar diagnósticos
- Preencher Relatórios Técnicos

---

# 📂 Estrutura do Projeto

```text
smartfix-api/

├── app/
├── docs/
├── tests/
├── alembic/
├── requirements.txt
└── README.md
```

---

# 📚 Documentação

A documentação do projeto está disponível na pasta **docs**.

- `escopo.md`
- `fluxo_app.md`
- `database.md`
- `endpoints.md`

---

# 🎯 Objetivo

Este projeto foi desenvolvido para simular um sistema utilizado por uma assistência técnica de celulares.

O foco principal é demonstrar conhecimentos em:

- Desenvolvimento de APIs REST
- Arquitetura Backend
- Autenticação JWT
- Modelagem de Banco de Dados
- Testes Automatizados
- Documentação
- Boas práticas de desenvolvimento

---

# 📌 Status do Projeto

🚧 Em desenvolvimento.

---

# 📄 Licença

Este projeto é destinado exclusivamente para fins de estudo e portfólio.