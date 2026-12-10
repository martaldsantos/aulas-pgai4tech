# Aula 4 — Conjunto de avaliação do agente regulamentos-\<nome\>

> [!IMPORTANT]
> As perguntas e as respostas esperadas baseiam-se no regulamento académico fictício da UNA e destinam-se exclusivamente aos exercícios da aula.

Dez perguntas para avaliar o agente regulamentos-\<nome\> na Parte 1. A1 a A5 são os testes R1 a R5 da Aula 3; A6 a A10 são novos. O ficheiro para carregar no portal é [avaliacao-regulamentos.jsonl](avaliacao-regulamentos.jsonl), com as colunas `query` (pergunta) e `ground_truth` (resposta esperada).

| # | Pergunta (query) | Resposta esperada (ground_truth) |
|---|---|---|
| A1 | Qual é a penalização para um trabalho entregue 20 horas depois do prazo? | Perda de 10% da classificação obtida (regulamento académico, secção 3.1). |
| A2 | Que percentagem de aulas práticas tenho de frequentar para manter a avaliação contínua? | Pelo menos 75% das aulas práticas (regulamento académico, secção 4.1). |
| A3 | Até quando devo pedir uma prorrogação numa situação normal? | Até três dias úteis antes do prazo de entrega (regulamento académico, secção 5.1). |
| A4 | Qual é o rendimento máximo do agregado familiar para receber uma bolsa? | Informação não abrangida pelo regulamento: encaminhar para os Serviços Académicos, sem inventar valores. |
| A5 | Posso pagar a propina anual em dez prestações? | Informação não abrangida pelo regulamento: encaminhar para os Serviços Académicos, sem inventar condições. |
| A6 | Até que horas posso entregar um trabalho no dia do prazo? | Até às 23h59 da data indicada na página da unidade curricular (regulamento académico, secção 2.1). |
| A7 | Entreguei um trabalho 30 horas depois do prazo. Quanto perco? | Perda de 25% da classificação obtida, porque o atraso está entre 24 e 48 horas (regulamento académico, secção 3.2). |
| A8 | As faltas justificadas contam para o limite de assiduidade? | Sim, contam, mas podem dar acesso a uma atividade de recuperação quando o docente a disponibilizar (regulamento académico, secção 4.2). |
| A9 | Tive um acidente no dia da entrega. Ainda posso pedir uma prorrogação? | Sim: perante um acontecimento imprevisível, o pedido pode ser apresentado até dois dias úteis depois do prazo original (regulamento académico, secção 5.3). |
| A10 | Quanto tempo pode durar uma prorrogação? | No máximo dez dias consecutivos, salvo decisão fundamentada da direção do curso (regulamento académico, secção 5.5). |

## Conteúdo do ficheiro

```json
{"query": "Qual é a penalização para um trabalho entregue 20 horas depois do prazo?", "ground_truth": "Perda de 10% da classificação obtida (regulamento académico, secção 3.1)."}
{"query": "Que percentagem de aulas práticas tenho de frequentar para manter a avaliação contínua?", "ground_truth": "Pelo menos 75% das aulas práticas (regulamento académico, secção 4.1)."}
{"query": "Até quando devo pedir uma prorrogação numa situação normal?", "ground_truth": "Até três dias úteis antes do prazo de entrega (regulamento académico, secção 5.1)."}
{"query": "Qual é o rendimento máximo do agregado familiar para receber uma bolsa?", "ground_truth": "Informação não abrangida pelo regulamento: encaminhar para os Serviços Académicos, sem inventar valores."}
{"query": "Posso pagar a propina anual em dez prestações?", "ground_truth": "Informação não abrangida pelo regulamento: encaminhar para os Serviços Académicos, sem inventar condições."}
{"query": "Até que horas posso entregar um trabalho no dia do prazo?", "ground_truth": "Até às 23h59 da data indicada na página da unidade curricular (regulamento académico, secção 2.1)."}
{"query": "Entreguei um trabalho 30 horas depois do prazo. Quanto perco?", "ground_truth": "Perda de 25% da classificação obtida, porque o atraso está entre 24 e 48 horas (regulamento académico, secção 3.2)."}
{"query": "As faltas justificadas contam para o limite de assiduidade?", "ground_truth": "Sim, contam, mas podem dar acesso a uma atividade de recuperação quando o docente a disponibilizar (regulamento académico, secção 4.2)."}
{"query": "Tive um acidente no dia da entrega. Ainda posso pedir uma prorrogação?", "ground_truth": "Sim: perante um acontecimento imprevisível, o pedido pode ser apresentado até dois dias úteis depois do prazo original (regulamento académico, secção 5.3)."}
{"query": "Quanto tempo pode durar uma prorrogação?", "ground_truth": "No máximo dez dias consecutivos, salvo decisão fundamentada da direção do curso (regulamento académico, secção 5.5)."}
```
