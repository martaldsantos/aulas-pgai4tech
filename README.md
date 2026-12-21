# Agentes de IA e Copilots — Exercícios práticos (Aulas 3 e 4)

Enunciados e materiais práticos para as aulas de agentes de IA. A Universidade Nova do Atlântico (UNA) e os exemplos associados são fictícios.

## Aula 3 — Um workflow de três agentes

Comecem pelo [guia da Aula 3](aula-3/README.md). O workflow já está preparado: um escritor, um revisor e um formatador trabalham em sequência com o Microsoft Agent Framework. O guia explica como executá-lo e observá-lo no DevUI.

## Aula 4 — Agentes em produção: avaliação, segurança, dados pessoais e custos

**Enunciado:** [exercicio-pratico.md](aula-4/exercicio-pratico.md) · [PDF](aula-4/exercicio-pratico.pdf)

| Parte | Documento | Markdown | PDF |
|---|---|---|---|
| 1 — Medir | Conjunto de avaliação (e o ficheiro [.jsonl](aula-4/dados/avaliacao-regulamentos.jsonl) para carregar no portal) | [md](aula-4/dados/avaliacao-regulamentos.md) | [pdf](aula-4/dados/avaliacao-regulamentos.pdf) |
| 2 — Proteger | Candidatura: TutorIA 24/7 | [md](aula-4/dados/caso2-candidatura-tutoria.md) | [pdf](aula-4/dados/caso2-candidatura-tutoria.pdf) |
| 3 — Dados pessoais | Mensagens com dados pessoais fictícios | [md](aula-4/dados/mensagens-dados-pessoais.md) | [pdf](aula-4/dados/mensagens-dados-pessoais.pdf) |

## Preparação

Podem usar o repositório num GitHub Codespace ou num ambiente local. O [dev container](.devcontainer/devcontainer.json) inclui Python 3.12 e instala as dependências da Aula 3. Sigam o [guia prático](aula-3/README.md) para criar o ambiente isolado e configurar o acesso ao modelo.

O acesso ao Codespaces está sujeito à quota e faturação da vossa conta; parem o Codespace quando terminarem. As chamadas ao modelo remoto podem consumir tokens.

> [!WARNING]
> Nunca façam commit de chaves ou ficheiros `.env`, nem os incluam em capturas de ecrã ou registos.

## Para ir mais longe

- [Exemplos oficiais do Microsoft Agent Framework (Python)](https://github.com/microsoft/agent-framework/tree/main/python/samples)
- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners)
