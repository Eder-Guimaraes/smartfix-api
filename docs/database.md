# Modelagem do Banco de Dados

## Users

Responsável pelos usuários do sistema.

| Campo | Tipo |
|--------|------|
| id | Integer |
| name | String |
| email | String |
| password | String |
| role | Enum (ADMIN, TECHNICIAN) |
| active | Boolean |
| created_at | DateTime |

---

## Clients

Clientes da assistência técnica.

| Campo | Tipo |
|--------|------|
| id | Integer |
| name | String |
| phone | String |
| email | String |
| cpf | String (Opcional) |
| created_at | DateTime |

---

## ServiceOrders

Representa uma Ordem de Serviço aberta para um cliente.

As informações do aparelho pertencem à própria Ordem de Serviço.

| Campo | Tipo |
|--------|------|
| id | Integer |
| client_id | FK |
| technician_id | FK |
| brand | String |
| model | String |
| imei | String (Opcional) |
| color | String (Opcional) |
| problem_reported | Text |
| deadline | Date |
| status | Enum |
| created_at | DateTime |
| updated_at | DateTime |

---

## Reports

Relatório preenchido após a conclusão do serviço.

| Campo | Tipo |
|--------|------|
| id | Integer |
| service_order_id | FK |
| diagnosis | Text |
| service_performed | Text |
| parts_replaced | Text |
| observations | Text |
| finished_at | DateTime |

---

## Relacionamentos

Users (Technician)

↓

ServiceOrders

↓

Reports

Clients

↓

ServiceOrders