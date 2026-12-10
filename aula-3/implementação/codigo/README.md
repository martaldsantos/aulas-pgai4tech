# Implementação de referência — Aula 3

Três exemplos completos de sistemas multi-agente: encaminhamento de perguntas para especialistas, deliberação sobre candidaturas e planeamento de uma análise de viabilidade.

Este guia explica como configurar a ligação ao modelo, executar cada cenário e localizar os resultados. Para as experiências e os critérios de análise, consultem o [exercício de arquitetura](../exercicio-pratico.md).

## Quando usar este código

- **Percurso recomendado de [construção](../../from%20scratch/README.md):** consultem este código apenas depois de guardarem a vossa implementação e as evidências. Comparem decisões e comportamento; não é código de partida para importar ou adaptar.
- **Percurso de análise guiada:** estes são os programas a executar desde o início, seguindo o [respetivo enunciado](../exercicio-pratico.md).

Voltem ao [guia da Aula 3](../../README.md) se ainda não escolheram o percurso com o docente.

Os agentes usam o Microsoft Agent Framework, mas a orquestração destes programas é feita em Python e a execução é no terminal. **Não são o projeto de workflows com servidor Responses e Agent Inspector** que vão construir a partir do sample oficial. A configuração abaixo pertence apenas à referência; não substitui o ambiente nem a autenticação desse sample.

| Ficheiro | Para que serve |
|---|---|
| [caso1.py](caso1.py) | Triagem e encaminhamento para os especialistas |
| [caso2.py](caso2.py) | Deliberação das candidaturas em duas rondas e síntese |
| [caso3.py](caso3.py) | Planeamento adaptativo e falha simulada de custos |
| [ligacao.py](ligacao.py) | Ligação ao modelo por chave de API |
| [comum.py](comum.py) | Leitura de fontes, validação, chamadas limitadas e registos |
| [requirements.txt](requirements.txt) | Dependências com versões fixadas |
| [test_casos.py](test_casos.py) | Testes de regressão offline |

Cada caso contém a sua orquestração e os contratos de dados. Não existem versões alternativas, modos de autenticação CLI nem scripts de preparação separados.

## Preparação

No **GitHub Codespaces**, o [dev container](../../../.devcontainer/devcontainer.json) instala automaticamente as dependências. Fora dele, usem Python 3.12 x64:

```bash
cd "aula-3/implementação/codigo"
python -m pip install -r requirements.txt
```

Copiem [.env.example](.env.example) para `.env` nesta pasta e preencham os valores abaixo. Se já existir um `.env`, atualizem estas variáveis, preservando outros valores válidos:

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<recurso>.services.ai.azure.com/api/projects/<projeto>
FOUNDRY_API_KEY=<chave-do-recurso-foundry>
FOUNDRY_MODEL=<nome-da-implementacao-do-modelo>
```

Na página inicial do projeto no portal Foundry, copiem **Project endpoint** e **Project API key**. Preservem `/api/projects/<projeto>` no endpoint; não usem apenas a raiz do recurso nem acrescentem `/openai/v1/`. O código acrescenta esse sufixo para chamar a API Responses do projeto. A chave deve pertencer ao recurso Foundry que contém o projeto e a autenticação por chave tem de estar permitida.

O nome em `FOUNDRY_MODEL` é o da implementação, não necessariamente o nome genérico do modelo. Os agentes usam o adaptador `OpenAIChatClient` do Agent Framework para a API Responses compatível com OpenAI, alojada no **projeto Foundry** — não no serviço público da OpenAI. O endpoint e a chave são fornecidos explicitamente. Se faltar a chave, o programa apresenta erro; não tenta autenticar pelo CLI.

Esta configuração destina-se à inferência do modelo; não cria nem gere agentes no serviço Foundry. Vejam a [documentação dos endpoints e da autenticação](https://learn.microsoft.com/azure/foundry/openai/how-to/model-router-apis#choose-an-endpoint).

O `.env` é localizado a partir de [ligacao.py](ligacao.py), independentemente da pasta do terminal. Variáveis já definidas no processo têm precedência. Não são necessários `az login`, agentes criados no portal nem bases de conhecimento remotas.

> [!WARNING]
> Nunca publiquem nem enviem a chave no chat. O `.env` está excluído do Git. Não incluam a chave em capturas de ecrã nem nos registos; para produção, prefiram identidade gerida em vez de uma chave partilhada.

## Executar

Na pasta `aula-3/implementação/codigo`, comecem por uma pergunta para confirmar a ligação:

```bash
python caso1.py --pergunta "Entreguei um livro com 4 dias de atraso. Quanto pago?"
```

Depois executem os cenários do exercício:

```bash
python caso1.py
python caso2.py --candidatura ponte
python caso2.py --candidatura holocampus
python caso3.py
python caso3.py --falha-custos
```

O Caso 1 usa o [regulamento local de fallback da Biblioteca](../dados/caso1-regulamento-biblioteca-fallback.md). Sem `--pergunta`, executa R1–R8 e a recusa. Sem `--candidatura`, o Caso 2 executa as duas candidaturas separadamente.

Os documentos são locais, mas o **modelo é remoto**: as execuções podem consumir tokens. Cada comando aceita `--help` (sem chamar o modelo) e `--saida /caminho/para/resultados`.

## Onde analisar a arquitetura

| Caso | Lógica a consultar | Decisão central |
|---|---|---|
| 1 | `responder()` em [caso1.py](caso1.py) | Separar classificação probabilística de encaminhamento determinístico |
| 2 | `deliberar()` em [caso2.py](caso2.py) | Controlar o que cada avaliador vê nas duas rondas |
| 3 | `planear()`, `analisar()` e `aplicar_bloqueios()` em [caso3.py](caso3.py) | Gerir dependências, bloqueios, falhas e paragem |

Não precisam de alterar a infraestrutura comum para fazer as experiências obrigatórias.

## Resultados e limites

Cada execução grava uma pasta nova em `resultados/`, excluída do Git, e mostra o caminho no terminal:

- `execucao.jsonl`: chamadas, contexto, respostas, erros e tokens disponíveis;
- `resultados.json` no Caso 1; `resultado.json` nos Casos 2 e 3;
- `decisao.md` no Caso 2;
- `plano-inicial.json`, `plano-executado.json` e `dossie.md` no Caso 3.

| Caso | Limite |
|---|---|
| 1 | Até 24 chamadas por execução |
| 2 | Duas rondas de três pareceres e uma síntese: até sete chamadas por candidatura |
| 3 | Até 14 chamadas globais, reservando uma para o dossiê; até três tentativas por análise |

Cada chamada tem timeout de 120 segundos. Os contadores medem invocações explícitas a `agent.run`, não repetições HTTP internas do SDK. Os tokens são registados quando disponíveis.

Em D4, a fonte indisponível é detetada antes de chamar custos: há três tentativas, mas zero chamadas a esse especialista. Os cálculos financeiros usam os dados extraídos da fonte e o cenário de procura escolhido; os resultados esperados não substituem dados em falta.

Erros de autenticação, configuração ou validação ficam visíveis no registo, sem substituição por respostas esperadas. As verificações automáticas de rotas e veredictos não substituem a leitura das evidências.

## Testes de regressão

```bash
python -m unittest test_casos -v
```

Não usam credenciais nem tokens. Verificam a orquestração e a autenticação por chave com respostas controladas; não substituem os testes R/F/D com o modelo real.
