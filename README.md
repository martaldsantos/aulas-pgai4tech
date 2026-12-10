# Agentes de IA e Copilots — Exercícios práticos (Aulas 3 e 4)

Enunciados, dados de apoio e código de referência dos exercícios práticos das Aulas 3 e 4. Continuam o caso da Universidade Nova do Atlântico (UNA) e o assistente da Biblioteca construído nas Aulas 1 e 2. Os enunciados atualizados estão em **Markdown**; os dados de apoio e alguns enunciados têm também uma versão **PDF**, quando indicada.

> [!IMPORTANT]
> A Universidade Nova do Atlântico (UNA), as pessoas, as instituições e todos os valores usados nos exercícios são fictícios e destinam-se exclusivamente às aulas.

## Aula 3 — Sistemas multi-agente: encaminhamento, deliberação e planeamento

**Comecem pelo [guia da Aula 3](aula-3/README.md).** O percurso recomendado é construir a partir de um sample oficial, validar um caso de cada vez e só depois comparar com a referência.

| Percurso | Objetivo |
|---|---|
| [From scratch — construção](aula-3/from%20scratch/README.md) | **Percurso recomendado:** adaptar um sample com Foundry Toolkit e Microsoft Agent Framework. Primeiro o Caso 1 completo; depois deliberação e planeamento. |
| [Implementação — análise guiada](aula-3/implementação/exercicio-pratico.md) | Alternativa acordada com o docente: executar os três casos fornecidos e comparar arquiteturas, sem programar de raiz. |

**Implementação de referência:** [guia do código](aula-3/implementação/codigo/README.md). No percurso de construção, consultem-na apenas depois de guardarem a vossa implementação e as evidências; a comparação final não implica uma segunda entrega completa. Os dois percursos usam os mesmos documentos abaixo, mantidos numa única pasta.

**Dados de apoio**

| Caso | Documento | Markdown | PDF |
|---|---|---|---|
| 1 — Encaminhamento | Regulamento académico | [md](aula-3/implementação/dados/caso1-regulamento-academico.md) | [pdf](aula-3/implementação/dados/caso1-regulamento-academico.pdf) |
| 1 — Encaminhamento | Perguntas de teste R1 a R5 | [md](aula-3/implementação/dados/caso1-perguntas-teste.md) | [pdf](aula-3/implementação/dados/caso1-perguntas-teste.pdf) |
| 1 — Encaminhamento | Regulamento reduzido da Biblioteca (fonte local comum aos dois percursos) | [md](aula-3/implementação/dados/caso1-regulamento-biblioteca-fallback.md) | — |
| 2 — Fundo de Inovação Pedagógica | Critérios do fundo | [md](aula-3/implementação/dados/caso2-criterios-fundo.md) | [pdf](aula-3/implementação/dados/caso2-criterios-fundo.pdf) |
| 2 — Fundo de Inovação Pedagógica | Candidatura: Projeto Ponte | [md](aula-3/implementação/dados/caso2-candidatura-ponte.md) | [pdf](aula-3/implementação/dados/caso2-candidatura-ponte.pdf) |
| 2 — Fundo de Inovação Pedagógica | Candidatura: HoloCampus 360 | [md](aula-3/implementação/dados/caso2-candidatura-holocampus.md) | [pdf](aula-3/implementação/dados/caso2-candidatura-holocampus.pdf) |
| 3 — Dossiê de viabilidade | Estudo de procura | [md](aula-3/implementação/dados/caso3-estudo-procura.md) | [pdf](aula-3/implementação/dados/caso3-estudo-procura.pdf) |
| 3 — Dossiê de viabilidade | Oferta concorrente | [md](aula-3/implementação/dados/caso3-oferta-concorrente.md) | [pdf](aula-3/implementação/dados/caso3-oferta-concorrente.pdf) |
| 3 — Dossiê de viabilidade | Requisitos de acreditação | [md](aula-3/implementação/dados/caso3-requisitos-acreditacao.md) | [pdf](aula-3/implementação/dados/caso3-requisitos-acreditacao.pdf) |
| 3 — Dossiê de viabilidade | Estrutura de custos | [md](aula-3/implementação/dados/caso3-estrutura-custos.md) | [pdf](aula-3/implementação/dados/caso3-estrutura-custos.pdf) |

## Aula 4 — Agentes em produção: avaliação, segurança, dados pessoais e custos

**Enunciado:** [exercicio-pratico.md](aula-4/exercicio-pratico.md) · [PDF](aula-4/exercicio-pratico.pdf)

**Dados de apoio**

| Parte | Documento | Markdown | PDF |
|---|---|---|---|
| 1 — Medir | Conjunto de avaliação (e o ficheiro [.jsonl](aula-4/dados/avaliacao-regulamentos.jsonl) para carregar no portal) | [md](aula-4/dados/avaliacao-regulamentos.md) | [pdf](aula-4/dados/avaliacao-regulamentos.pdf) |
| 2 — Proteger | Candidatura: TutorIA 24/7 | [md](aula-4/dados/caso2-candidatura-tutoria.md) | [pdf](aula-4/dados/caso2-candidatura-tutoria.pdf) |
| 3 — Dados pessoais | Mensagens com dados pessoais fictícios | [md](aula-4/dados/mensagens-dados-pessoais.md) | [pdf](aula-4/dados/mensagens-dados-pessoais.pdf) |

## Como usar este repositório

### GitHub Codespaces — ambiente preparado para a referência

Para executar a **implementação de referência**, não precisam de instalar Python no vosso computador. O ambiente incluído não basta, por si só, para o percurso de construção.

1. No GitHub, abram **Code → Codespaces → Create codespace on master** (ou na branch que estiver selecionada).
2. Aguardem a criação do ambiente e a conclusão da instalação automática das dependências.
3. Para o percurso de implementação, no terminal do Codespace, executem:

   ```bash
   cd "aula-3/implementação/codigo"
   ```

4. Apenas nesse percurso, criem ou completem o ficheiro `.env` com os valores do projeto da turma, indicados na [preparação do exercício](aula-3/implementação/exercicio-pratico.md#preparação).
5. Verifiquem a ligação da referência com `FOUNDRY_PROJECT_ENDPOINT`, `FOUNDRY_API_KEY` e `FOUNDRY_MODEL` definidos no `.env`:

   ```bash
   python caso1.py --pergunta "Entreguei um livro com 4 dias de atraso. Quanto pago?"
   ```

   Não é necessário `az login` **para estes programas de referência**: os três casos usam apenas a chave definida no `.env`.

O [dev container](.devcontainer/devcontainer.json) inclui Python 3.12, as extensões Python/Pylance e Microsoft Foundry Toolkit, o .NET Runtime e as bibliotecas `agent-framework-core`, `agent-framework-openai`, `python-dotenv` e `pydantic`, com as versões fixadas em [requirements.txt](aula-3/implementação/codigo/requirements.txt). Se já tiverem um Codespace criado, executem **Codespaces: Rebuild Container** para aplicar alterações à configuração.

Para começar pelo **from scratch**, sigam diretamente a [preparação do sample com Foundry Toolkit](aula-3/from%20scratch/README.md#2-criar-e-executar-o-projeto-base), sem executar primeiro os programas de referência. Preparem com o docente Python 3.13, Azure CLI, `uv` e o acesso ao projeto/modelo existente. Preservem o ambiente e a autenticação `DefaultAzureCredential` do sample; não copiem o `.env` nem as dependências da referência.

Precisam de acesso ao GitHub Codespaces (sujeito à quota e faturação da vossa conta) e ao projeto Azure da turma. Parem o Codespace quando terminarem a sessão. Não guardem credenciais na configuração do container.

### Alternativa: ambiente local

1. Clonem o repositório: `git clone <url-do-repositório>`
2. Na Aula 3, comecem pelo [guia dos percursos](aula-3/README.md) e sigam a preparação do percurso escolhido.
3. Deem a cada agente apenas o conteúdo dos documentos de que precisa. Nos exercícios em código da Aula 3, a aplicação lê os ficheiros `.md` e passa o conteúdo às chamadas; não basta indicar o caminho nem é necessário carregar fontes no portal.
4. Guardem o vosso código no vosso próprio repositório.

> [!WARNING]
> Nunca façam commit de chaves ou ficheiros `.env`. Guardem a chave apenas no `.env` local, que o `.gitignore` já exclui; não a incluam em capturas de ecrã nem nos registos.

## Para ir mais longe

- [Exemplos oficiais do Microsoft Agent Framework (Python)](https://github.com/microsoft/agent-framework/tree/main/python/samples) — tutorial passo a passo, de um primeiro agente até workflows e alojamento.
- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) — curso gratuito da Microsoft, com tradução para português europeu e uma lição dedicada ao Agent Framework.
