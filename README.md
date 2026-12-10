# Agentes de IA e Copilots — Exercícios práticos (Aulas 3 e 4)

Enunciados, dados de apoio e código de partida dos exercícios práticos das Aulas 3 e 4. Continuam o caso da Universidade Nova do Atlântico (UNA) e o assistente da Biblioteca construído nas Aulas 1 e 2. Cada documento existe em dois formatos: **Markdown** (para ler aqui no GitHub ou dar diretamente aos vossos agentes) e **PDF** (para imprimir ou ler offline).

> [!IMPORTANT]
> A Universidade Nova do Atlântico (UNA), as pessoas, as instituições e todos os valores usados nos exercícios são fictícios e destinam-se exclusivamente às aulas.

## Aula 3 — Sistemas multi-agente: encaminhamento, deliberação e planeamento

**Enunciado:** [exercicio-pratico.md](aula-3/exercicio-pratico.md) · [PDF](aula-3/exercicio-pratico.pdf)

**Código de partida:** [aula-3/codigo](aula-3/codigo) — ligação ao projeto, verificação da preparação e ponto de partida do Caso 1.

**Dados de apoio**

| Caso | Documento | Markdown | PDF |
|---|---|---|---|
| 1 — Encaminhamento | Regulamento académico | [md](aula-3/dados/caso1-regulamento-academico.md) | [pdf](aula-3/dados/caso1-regulamento-academico.pdf) |
| 1 — Encaminhamento | Perguntas de teste R1 a R5 | [md](aula-3/dados/caso1-perguntas-teste.md) | [pdf](aula-3/dados/caso1-perguntas-teste.pdf) |
| 2 — Fundo de Inovação Pedagógica | Critérios do fundo | [md](aula-3/dados/caso2-criterios-fundo.md) | [pdf](aula-3/dados/caso2-criterios-fundo.pdf) |
| 2 — Fundo de Inovação Pedagógica | Candidatura: Projeto Ponte | [md](aula-3/dados/caso2-candidatura-ponte.md) | [pdf](aula-3/dados/caso2-candidatura-ponte.pdf) |
| 2 — Fundo de Inovação Pedagógica | Candidatura: HoloCampus 360 | [md](aula-3/dados/caso2-candidatura-holocampus.md) | [pdf](aula-3/dados/caso2-candidatura-holocampus.pdf) |
| 3 — Dossiê de viabilidade | Estudo de procura | [md](aula-3/dados/caso3-estudo-procura.md) | [pdf](aula-3/dados/caso3-estudo-procura.pdf) |
| 3 — Dossiê de viabilidade | Oferta concorrente | [md](aula-3/dados/caso3-oferta-concorrente.md) | [pdf](aula-3/dados/caso3-oferta-concorrente.pdf) |
| 3 — Dossiê de viabilidade | Requisitos de acreditação | [md](aula-3/dados/caso3-requisitos-acreditacao.md) | [pdf](aula-3/dados/caso3-requisitos-acreditacao.pdf) |
| 3 — Dossiê de viabilidade | Estrutura de custos | [md](aula-3/dados/caso3-estrutura-custos.md) | [pdf](aula-3/dados/caso3-estrutura-custos.pdf) |

## Aula 4 — Agentes em produção: avaliação, segurança, dados pessoais e custos

**Enunciado:** [exercicio-pratico.md](aula-4/exercicio-pratico.md) · [PDF](aula-4/exercicio-pratico.pdf)

**Dados de apoio**

| Parte | Documento | Markdown | PDF |
|---|---|---|---|
| 1 — Medir | Conjunto de avaliação (e o ficheiro [.jsonl](aula-4/dados/avaliacao-regulamentos.jsonl) para carregar no portal) | [md](aula-4/dados/avaliacao-regulamentos.md) | [pdf](aula-4/dados/avaliacao-regulamentos.pdf) |
| 2 — Proteger | Candidatura: TutorIA 24/7 | [md](aula-4/dados/caso2-candidatura-tutoria.md) | [pdf](aula-4/dados/caso2-candidatura-tutoria.pdf) |
| 3 — Dados pessoais | Mensagens com dados pessoais fictícios | [md](aula-4/dados/mensagens-dados-pessoais.md) | [pdf](aula-4/dados/mensagens-dados-pessoais.pdf) |

## Como usar este repositório

1. Clonem o repositório: `git clone <url-do-repositório>`
2. Leiam o enunciado da aula e sigam a secção **Preparação** (Aula 3).
3. Deem a cada agente apenas os documentos de que precisa — os ficheiros `.md` podem ser carregados diretamente como fonte de conhecimento.
4. Guardem o vosso código no vosso próprio repositório.

> [!WARNING]
> Nunca façam commit de chaves, endpoints ou ficheiros `.env`. Usem `az login` e o ficheiro `.env` local, que o `.gitignore` já exclui.

## Para ir mais longe

- [Exemplos oficiais do Microsoft Agent Framework (Python)](https://github.com/microsoft/agent-framework/tree/main/python/samples) — tutorial passo a passo, de um primeiro agente até workflows e alojamento.
- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) — curso gratuito da Microsoft, com tradução para português europeu e uma lição dedicada ao Agent Framework.
