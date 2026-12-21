# Agentes de IA e Copilots — Exercícios práticos (Aulas 3 e 4)

Enunciados e materiais práticos para as aulas de agentes de IA. A Universidade Nova do Atlântico (UNA) e os exemplos associados são fictícios.

## Aula 3 — Caso 1: Encaminhamento condicional na UNA

Comecem pelo [guia da Aula 3](aula-3/README.md). O chatbot oficial da UNA chama-se **UnaGPT** e foi criado a partir de um workflow de encaminhamento com vários agentes especializados.

O sistema recebe uma pergunta, separa os pedidos por categoria e consulta apenas os especialistas necessários: avaliação académica, Biblioteca ou respostas fixas para outros serviços. A partir desta aula, o desenvolvimento continua diretamente no portal Microsoft Foundry, no Agent Playground do Hosted Agent.

## Aula 4 — Agentes em produção: avaliação, segurança, dados pessoais e custos

**Enunciado:** [exercicio-pratico.md](aula-4/exercicio-pratico.md) · [PDF](aula-4/exercicio-pratico.pdf)

| Parte | Documento | Markdown | PDF |
|---|---|---|---|
| 1 — Medir | Conjunto de avaliação (e o ficheiro [.jsonl](aula-4/dados/avaliacao-regulamentos.jsonl) para carregar no portal) | [md](aula-4/dados/avaliacao-regulamentos.md) | [pdf](aula-4/dados/avaliacao-regulamentos.pdf) |
| 2 — Proteger | Candidatura: TutorIA 24/7 | [md](aula-4/dados/caso2-candidatura-tutoria.md) | [pdf](aula-4/dados/caso2-candidatura-tutoria.pdf) |
| 3 — Dados pessoais | Mensagens com dados pessoais fictícios | [md](aula-4/dados/mensagens-dados-pessoais.md) | [pdf](aula-4/dados/mensagens-dados-pessoais.pdf) |

## Preparação

Podem usar o repositório num GitHub Codespace ou num ambiente local. O [dev container](.devcontainer/devcontainer.json) inclui Python 3.12. Sigam o [guia prático](aula-3/README.md) para criar o ambiente isolado, configurar o acesso ao projeto Foundry e publicar o workflow como Hosted Agent.

A execução local permite observar o encaminhamento entre agentes. Depois da publicação, o Agent Playground é o principal ambiente para testar o UnaGPT e continuar o desenvolvimento no portal Foundry.

O acesso ao Codespaces está sujeito à quota e faturação da vossa conta; parem o Codespace quando terminarem. As chamadas ao modelo remoto podem consumir tokens.

> [!WARNING]
> Nunca façam commit de chaves ou ficheiros `.env`, nem os incluam em capturas de ecrã ou registos.

## Para ir mais longe

- [Exemplos oficiais do Microsoft Agent Framework (Python)](https://github.com/microsoft/agent-framework/tree/main/python/samples)
- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners)
