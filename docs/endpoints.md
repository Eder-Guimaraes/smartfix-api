# Endpoints

## Auth

### POST /auth/login

Realiza a autenticação do usuário e retorna um JWT.

---

## Users

### GET /users

Lista todos os usuários.

Permissão:
Administrador.

---

### POST /users

Cria um novo usuário.

Permissão:
Administrador.

---

### GET /users/{id}

Busca um usuário pelo ID.

Permissão:
Administrador.

---

### PUT /users/{id}

Atualiza um usuário.

Permissão:
Administrador.

---

### PATCH /users/{id}/deactivate

Desativa um usuário.

Permissão:
Administrador.

---

## Clients

### GET /clients

Lista todos os clientes.

---

### POST /clients

Cadastra um cliente.

---

### GET /clients/{id}

Busca um cliente.

---

### PUT /clients/{id}

Atualiza um cliente.

---

## Service Orders

### GET /service-orders

Lista todas as Ordens de Serviço.

---

### POST /service-orders

Cria uma nova Ordem de Serviço.

---

### GET /service-orders/{id}

Busca uma Ordem de Serviço.

---

### PUT /service-orders/{id}

Atualiza as informações da Ordem.

---

### PATCH /service-orders/{id}/start

Altera o status para **Em andamento**.

---

### PATCH /service-orders/{id}/finish

Conclui o serviço e envia o Relatório Técnico.

Novo status:

**Aguardando Validação**

---

### PATCH /service-orders/{id}/approve

Administrador aprova a conclusão da Ordem de Serviço.

Novo status:

**Finalizada**

---

### PATCH /service-orders/{id}/reject

Administrador rejeita a conclusão da Ordem de Serviço.

Retorna a Ordem para o técnico realizar as correções.

---

### PATCH /service-orders/{id}/cancel

Cancela uma Ordem de Serviço.

---

## Reports

### GET /reports

Lista todos os Relatórios Técnicos.

---

### GET /reports/{id}

Visualiza um Relatório Técnico.

---

### GET /reports/{id}/pdf

Gera o PDF do Relatório Técnico.