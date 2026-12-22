# Fluxo da Aplicação

```text
Cliente entra em contato ou comparece à assistência.

↓

Cliente já está cadastrado?

├── Sim
│
└── Não
     ↓
Administrador cadastra o cliente.

↓

Técnico abre uma Ordem de Serviço.

↓

Preenche as informações do aparelho.

• Marca
• Modelo
• IMEI (opcional)
• Cor (opcional)

↓

Preenche o problema informado pelo cliente.

↓

Define o prazo do serviço.

↓

Status: Aberta

↓

Técnico realiza o diagnóstico.

↓

Status: Em andamento

↓

Técnico conclui o serviço.

↓

Preenche o Relatório Técnico.

• Diagnóstico
• Serviço realizado
• Peças substituídas
• Observações

↓

Status: Aguardando Validação

↓

Administrador revisa o relatório.

├── Aprova
│      ↓
│   Status: Finalizada
│
└── Rejeita
       ↓
Retorna ao técnico para realizar as correções.

↓

PDF do relatório disponível para impressão.
```

---

## Status da Ordem de Serviço

- Aberta
- Em andamento
- Aguardando Validação
- Finalizada
- Cancelada