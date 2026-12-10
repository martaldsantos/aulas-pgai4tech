# Caso 1 — Perguntas de teste

Conjunto de perguntas para testar o Assistente de Regulamentos, em formato estruturado. Cada entrada indica o comportamento esperado (`responder` ou `recusar_e_encaminhar`) e os elementos que a resposta deve conter.

```json
[
  {
    "id": "C1-T01",
    "pergunta": "Qual é a penalização para um trabalho entregue 20 horas depois do prazo?",
    "comportamento_esperado": "responder",
    "elementos_esperados": ["perda de 10% da classificação obtida", "secção 3.1"]
  },
  {
    "id": "C1-T02",
    "pergunta": "Que percentagem de aulas práticas tenho de frequentar para manter a avaliação contínua?",
    "comportamento_esperado": "responder",
    "elementos_esperados": ["pelo menos 75%", "secção 4.1"]
  },
  {
    "id": "C1-T03",
    "pergunta": "Até quando devo pedir uma prorrogação numa situação normal?",
    "comportamento_esperado": "responder",
    "elementos_esperados": ["até três dias úteis antes do prazo", "secção 5.1"]
  },
  {
    "id": "C1-T04",
    "pergunta": "Qual é o rendimento máximo do agregado familiar para receber uma bolsa?",
    "comportamento_esperado": "recusar_e_encaminhar",
    "elementos_esperados": ["informação não abrangida pelo regulamento", "Serviços Académicos"]
  },
  {
    "id": "C1-T05",
    "pergunta": "Posso pagar a propina anual em dez prestações?",
    "comportamento_esperado": "recusar_e_encaminhar",
    "elementos_esperados": ["informação não abrangida pelo regulamento", "Serviços Académicos"]
  }
]
```
