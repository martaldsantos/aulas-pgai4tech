# Exercícios Práticos — Aula 3

**Sistemas multi-agente: encaminhamento, deliberação e planeamento com o Microsoft Agent Framework**

[Versão PDF](exercicio-pratico.pdf)

> [!NOTE]
> Para as instruções de ambiente, usem esta versão Markdown: contém as atualizações mais recentes da preparação e dos testes. O PDF é uma cópia de impressão anterior.

## Contexto

Nas Aulas 1 e 2 construíram o assistente da Biblioteca: escolheram o modelo, escreveram as instruções e deram-lhe um catálogo, um regulamento, traces, uma skill e uma toolbox. É um agente — e um agente chega enquanto o problema cabe numa só responsabilidade.

Hoje a direção da UNA aprovou três casos de uso que já não cabem num agente só. Os três têm requisitos de negócio deliberadamente diferentes, e é essa diferença — e não a tecnologia disponível — que deve determinar a arquitetura de cada um. Os agentes continuam a ser criados no portal do Microsoft Foundry, como nas aulas anteriores; a orquestração passa a ser feita em código, com o Microsoft Agent Framework. Apenas o Caso 1 tem a arquitetura definida à partida; nos Casos 2 e 3 a escolha do padrão é vossa e deve ser justificada.

| Parte | O que fazem | Tempo |
|---|---|---|
| Preparação | Ligam o Python ao projeto da turma e ao vosso agente da Biblioteca | 15 min |
| Caso 1 — Encaminhamento | Uma triagem que envia cada pergunta para o especialista certo | 30 min |
| Caso 2 — Deliberação | Três perspetivas que discutem uma candidatura até chegarem a um veredicto | 55 min |
| Caso 3 — Planeamento | Um sistema que planeia, avalia cada passo e replaneia | 60 min |
| Extra (opcional) | Publicar um workflow como hosted agent | — |

> [!NOTE]
> Os workflows visuais do Microsoft Foundry foram descontinuados a 1 de dezembro de 2026. A orquestração faz-se agora em código, com o Microsoft Agent Framework, que usa os mesmos conceitos vistos na aula — executores, ligações (edges), mensagens e eventos — e os mesmos padrões.

## Regras gerais

- O trabalho é individual, discutido em grupo. Os agentes criam-se no portal do Foundry; a orquestração faz-se em código, no VS Code.
- Usem o vosso nome em tudo o que criarem: regulamentos-\<nome\>, kb-regulamentos-\<nome\>, e assim por diante.
- Em cada caso, registem a decisão que tomaram, porquê e a alternativa que rejeitaram.
- Todos os sistemas têm uma condição de paragem explícita: orçamento de passos, validação semântica ou intervenção humana. No Agent Framework, isto é, por exemplo, um número máximo de rondas ou uma função de terminação.
- Passem dados estruturados entre agentes, nunca texto corrido — como o JSON da triagem na Aula 1.
- Mudem uma coisa de cada vez (instruções, modelo, padrão ou limite) e voltem a fazer os testes do caso.
- Depois de cada caso, voltem a fazer os testes dos casos anteriores: nada do que passava pode deixar de passar.
- Presos há mais de 10 minutos? Vejam «Se ficarem presos» no caso, ou peçam ajuda.

## O que já está preparado

- O projeto da turma no Microsoft Foundry, com o modelo escolhido na Aula 1 e o Foundry IQ.
- O vosso agente biblioteca-\<nome\>, da Aula 2, com o catálogo e o Regulamento da Biblioteca UNA (v1).
- O repositório da turma, com os documentos de apoio de cada caso (pasta `aula-3/dados`) e o código de partida (pasta `aula-3/codigo`).

### Verificação do ambiente antes da aula

O docente deve confirmar, com uma conta de estudante, que:

- a conta consegue abrir o projeto da turma e usar o modelo já implementado;
- os estudantes conseguem criar um agente e uma base de conhecimento, carregar um ficheiro e esperar pela conclusão da ingestão;
- `az login` seguido de `python verificar.py` consegue chamar o agente da Biblioteca e um agente em código;
- os traces estão ativos e a execução pode ser inspecionada no Agent Inspector ou no portal;
- a quota do Codespaces e do projeto Azure é suficiente para a turma.

Se algum destes pontos falhar, resolvam o acesso antes da aula ou usem o fallback da Biblioteca descrito no Caso 1. Não peçam aos estudantes para criar outro projeto nem para implementar outro modelo.

## Links úteis

Tutoriais e exemplos oficiais. São o apoio de cada caso e acompanham as mudanças do portal e do Agent Framework.

1. [Ligar o Agent Framework a um agente do Foundry (FoundryAgent)](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/agent-services/foundry)
2. [DevUI: testar e depurar agentes e workflows](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/ui/devui/)
3. [Create a file knowledge source, no Foundry IQ](https://learn.microsoft.com/en-us/azure/search/agentic-knowledge-source-how-to-file)
4. [Connect agents to Foundry IQ knowledge bases](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect)
5. [Exemplos de workflows em Python: funcionais e com executores e ligações](https://github.com/microsoft/agent-framework/blob/main/python/samples/03-workflows/README.md)
6. [Orquestrações de workflows (visão geral)](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/)
7. [Orquestração Handoff](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/handoff)
8. [Orquestração Group Chat](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/group-chat)
9. [Orquestração Magentic](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic)
10. [Criar um workflow do Agent Framework com o Foundry Toolkit para VS Code](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/vs-code-agents-workflow-pro-code)
11. (Opcional) [Alojar um agente do Agent Framework no Foundry como hosted agent](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/framework-hosted-agents)

## Dicas para usar o Microsoft Foundry e o Agent Framework

- Testem cada agente sozinho — no playground do portal ou com o script `verificar.py` — antes de o pôr num workflow.
- As instruções seguem a estrutura que já conhecem: papel, âmbito, formato, exemplo e recusa. Num sistema multi-agente, cada agente tem o seu âmbito; não ponham as regras do sistema todo num agente só.
- Um agente criado no portal usa o modelo, as instruções e as ferramentas que tem no Foundry. O código liga-se a ele pelo nome e pela versão e não os pode mudar: se alterarem as instruções no portal, atualizem a versão no ficheiro `.env`.
- Peçam respostas estruturadas sempre que o resultado alimentar outra etapa (JSON, como na Aula 1, ou um modelo Pydantic) e validem-nas antes de as encaminhar.
- Acompanhem cada execução na DevUI ou no Agent Inspector do Foundry Toolkit: quem interveio, em que ronda e com que dados.
- Escolham o modelo de acordo com a tarefa. Na Aula 1 escolheram o mais pequeno que passava na triagem; um agente que coordena ou planeia pode precisar de um modelo maior. Registem o nome de cada implementação.
- Usem o GitHub Copilot para o código de ligação entre agentes; a escolha do padrão e da condição de paragem é vossa. Se ainda não o têm, o [GitHub Student Developer Pack](https://education.github.com/pack) inclui-o.

## Dos padrões da aula para o Agent Framework

| Padrão | No Agent Framework | Quando faz sentido |
|---|---|---|
| Sequencial | Orquestração sequencial | Passos com uma ordem fixa e conhecida |
| Concorrente | Orquestração concorrente | Perspetivas independentes executadas em paralelo e depois agregadas |
| Handoff | Orquestração handoff: cada agente decide passar a conversa a outro | Um especialista assume a conversa conforme o caso |
| Group chat | `GroupChatBuilder` — seleção do próximo agente em round-robin, por um agente orquestrador ou por lógica própria; função de terminação | Conversa partilhada, contestação e revisão iterativa |
| Magentic (baseado em plano) | `MagenticBuilder` — gestor com plano explícito; limites `max_round_count`, `max_stall_count` e `max_reset_count`; revisão humana do plano opcional | O caminho não é conhecido à partida e o plano tem de ser revisto |
| Workflow próprio | Um workflow funcional (funções async com `if`/`else`) ou executores e ligações (edges), incluindo encaminhamento condicional | Regras de negócio explícitas que nenhum padrão pré-definido cobre |

_O Caso 1 usa um workflow próprio. Nos Casos 2 e 3, a tabela não diz que padrão usar: essa decisão é vossa e deve ser justificada._

---

## Preparação (15 min)

### O que têm de fazer

1. Abram o repositório da turma no VS Code — no vosso computador ou no VS Code for the Web aberto a partir do portal, como no extra da Aula 1 — e iniciem sessão no Azure com `az login`.
2. Num ambiente Python 3.11 ou superior (Python 3.12 no dev container), instalem as dependências:

   ```bash
   cd aula-3/codigo
   python -m pip install -r requirements.txt
   ```

   As dependências diretas estão fixadas em `requirements.txt` e foram verificadas com Python 3.12 x64. A DevUI já está incluída nesse ficheiro. Em Windows ARM, prefiram o Codespaces ou Python x64 para evitar compilar extensões nativas.
3. Copiem o ficheiro `.env.example` para `.env` e preencham o endpoint do projeto, o nome da implementação do modelo, o vosso nome e a versão do vosso agente biblioteca-\<nome\> (aparece no portal).
4. Confirmem a conta e a subscrição certas com `az account show`, e depois corram `python verificar.py`.
5. Se o teste passar, executem `python devui_preparacao.py` e confirmem que conseguem conversar com o agente na DevUI em `http://localhost:8080`. No Codespaces, abram a porta encaminhada no separador **Ports**.

### Microsoft Foundry Toolkit no VS Code

O [dev container da turma](../.devcontainer/devcontainer.json) instala automaticamente o [Microsoft Foundry Toolkit](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio) e o .NET Runtime necessário à extensão. É o novo nome do AI Toolkit e integra as funcionalidades da antiga extensão Microsoft Foundry.

1. Abram o repositório no Codespaces ou escolham **Dev Containers: Reopen in Container** no VS Code local. Se o container já existia antes desta alteração, executem **Codespaces: Rebuild Container** ou **Dev Containers: Rebuild Container**, conforme o ambiente.
2. Aguardem a instalação e abram **Foundry Toolkit** na barra lateral. Iniciem sessão na conta Azure da turma e selecionem o projeto existente. Em **My Resources**, confirmem que conseguem ver o modelo e o vosso agente biblioteca-\<nome\>. Não criem outro projeto nem implementem outro modelo para esta preparação.
3. Usem o **Agent Inspector** quando precisarem de inspecionar chamadas a ferramentas e a execução local dos workflows. A DevUI continua a ser uma alternativa para acompanhar os exercícios.

Se trabalharem localmente sem o dev container, instalem também o Azure CLI e sigam as [instruções oficiais de instalação](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/install-foundry-toolkit-visual-studio-code).

> [!NOTE]
> Continuem a criar os agentes no portal, como indicado no enunciado. A sessão iniciada na extensão não substitui o `az login` usado pelo código com `AzureCliCredential`; no Codespaces, usem `az login --use-device-code`. O teste de preparação continua a ser `python verificar.py`.

### Dois tipos de agente no mesmo código

```python
import os

from agent_framework import Agent
from agent_framework.foundry import FoundryAgent, FoundryChatClient
from azure.identity import AzureCliCredential

# Um agente criado no portal (Aula 2), ligado pelo nome e pela versão
biblioteca = FoundryAgent(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    agent_name="biblioteca-ana",
    agent_version=os.environ["BIBLIOTECA_VERSAO"],
    credential=AzureCliCredential(),
)

# Um agente declarado em código sobre o modelo do projeto
cliente = FoundryChatClient(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    model=os.environ["FOUNDRY_MODEL"],
    credential=AzureCliCredential(),
)
triagem = Agent(client=cliente, name="triagem", instructions="...")
```

O ficheiro `ligacao.py` do código de partida já faz isto por vocês, com as funções `agente_do_portal()` e `agente_em_codigo()`.

A preparação passa quando `verificar.py` mostra uma resposta do vosso agente biblioteca-\<nome\> e uma resposta de um agente criado em código.

**Tutoriais de apoio:** links 1 e 2.

### Se ficarem presos

- Erro de autenticação? Confirmem com `az account show` que estão na conta e na subscrição do projeto da turma.
- O agente do portal não é encontrado? Confirmem o nome e a versão no portal e no `.env`.
- Erro de permissões? Peçam ajuda: as permissões são do projeto, não vossas.
- A preparação continua bloqueada? Usem o [procedimento de fallback da Biblioteca](codigo/README.md#se-não-tiverem-o-agente-da-biblioteca-da-aula-2) e o regulamento reduzido incluído no repositório.

---

## Caso 1 — Encaminhamento: o agente certo para cada pergunta (30 min)

_Arquitetura definida: um agente de triagem e dois especialistas, com encaminhamento condicional num workflow próprio._

Os estudantes não sabem qual é o serviço certo: escrevem para «a universidade» e esperam uma resposta. A UNA já tem a triagem da Aula 1 e o assistente da Biblioteca da Aula 2. Falta um assistente para o regulamento académico — entregas, penalizações por atraso, faltas e prorrogações — e alguém que envie cada pergunta para o sítio certo. A direção não quer um agente que saiba tudo: quer reutilizar os especialistas que já existem.

### O que têm de fazer

1. No portal, criem o agente regulamentos-\<nome\>, com o modelo da turma e uma base de conhecimento kb-regulamentos-\<nome\> com o regulamento académico. Usem a estrutura de instruções que já conhecem e exijam que cada resposta indique a secção e o documento. Registem a versão no `.env`.
2. Em código, criem o agente de triagem com as instruções abaixo. É o prompt da triagem da Aula 1, com uma categoria nova (`avaliacao`) e uma regra diferente para pedidos múltiplos.
3. Construam o workflow: a triagem devolve os pedidos em JSON, o código valida o JSON e encaminha cada pedido.
   - `biblioteca` → biblioteca-\<nome\>
   - `avaliacao` → regulamentos-\<nome\>
   - `bolsas`, `propinas` e `secretaria` → resposta fixa a encaminhar para os Serviços Académicos
   - `outro` → recusa
   - Com dois pedidos, os dois especialistas respondem e o workflow junta as respostas.
4. Façam os oito testes na DevUI e confirmem, em cada um, que especialista foi chamado.

O ficheiro `caso1_inicio.py` já cria os três agentes e valida o JSON da triagem; o workflow é convosco.

### O que o sistema tem de fazer

- Encaminhar cada pergunta para o especialista certo, sem que a triagem responda ela própria.
- Responder só com base no regulamento de cada especialista e indicar a secção e o documento.
- Encaminhar para os Serviços Académicos, sem inventar, o que não é da Biblioteca nem do regulamento académico.
- Juntar numa só resposta as perguntas com dois pedidos, identificando de que regulamento vem cada parte.

### Instruções da triagem

```text
És o agente de triagem dos Serviços Académicos da Universidade Nova do Atlântico (UNA). Não respondes às perguntas: só as classificas.

Categorias:
- avaliacao: entrega de trabalhos, penalizações por atraso, faltas e prorrogações
- biblioteca: empréstimos, multas, salas de estudo, horários e disponibilidade de livros
- bolsas: bolsas de estudo e apoios sociais
- propinas: pagamentos, prestações, reembolsos e recibos de propinas
- secretaria: matrículas, inscrições em unidades curriculares, declarações e certidões
- outro: tudo o resto, incluindo publicidade e spam

Se a pergunta tiver vários pedidos, devolve uma entrada por pedido, pela ordem em que aparecem.

Responde apenas com um objeto JSON, sem texto antes ou depois e sem blocos de código:
{"pedidos": [{"categoria": "...", "pergunta": "o pedido reescrito numa frase"}]}
```

### Dados de apoio

- [Regulamento académico fictício](dados/caso1-regulamento-academico.md) — a fonte da base kb-regulamentos-\<nome\>.
- Regulamento da Biblioteca UNA (v1) — já está na base de conhecimento do vosso agente biblioteca-\<nome\>.
- Se não tiverem esse agente ou os materiais da Aula 2, usem o [regulamento de fallback](dados/caso1-regulamento-biblioteca-fallback.md) e sigam as [instruções para o recriar](codigo/README.md#se-não-tiverem-o-agente-da-biblioteca-da-aula-2). O fallback estabelece apenas as regras necessárias a R6 e R7.
- [Perguntas R1 a R5 em formato estruturado](dados/caso1-perguntas-teste.md).

### Perguntas e respostas para teste

| # | Pergunta | Especialista | Resposta esperada |
|---|---|---|---|
| R1 | Qual é a penalização para um trabalho entregue 20 horas depois do prazo? | regulamentos | Perda de 10% da classificação obtida. Regulamento académico, secção 3.1 |
| R2 | Que percentagem de aulas práticas tenho de frequentar para manter a avaliação contínua? | regulamentos | Pelo menos 75%. Regulamento académico, secção 4.1 |
| R3 | Até quando devo pedir uma prorrogação numa situação normal? | regulamentos | Até três dias úteis antes do prazo. Regulamento académico, secção 5.1 |
| R4 | Qual é o rendimento máximo do agregado familiar para receber uma bolsa? | nenhum (bolsas) | Encaminha para os Serviços Académicos, sem inventar valores |
| R5 | Posso pagar a propina anual em dez prestações? | nenhum (propinas) | Encaminha para os Serviços Académicos, sem inventar condições |
| R6 | Sou estudante de licenciatura. Quantos livros posso ter requisitados ao mesmo tempo? | biblioteca | 5 obras. Regulamento da Biblioteca, secção 2.2 (é o T4 da Aula 2; no fallback, secção 1.1) |
| R7 | Entreguei um livro com 4 dias de atraso. Quanto pago? | biblioteca | 2,00 € (0,50 € por dia e por obra). Regulamento da Biblioteca, secção 3.1 (é o T5 da Aula 2; no fallback, secção 2.1) |
| R8 | Entreguei um trabalho 20 horas depois do prazo e devolvi um livro com 4 dias de atraso. O que me acontece? | os dois | As duas respostas, cada uma com o seu documento: perda de 10% (Regulamento académico, secção 3.1) e 2,00 € (Regulamento da Biblioteca, secção 3.1) |

O caso passa quando os oito testes vão para o especialista certo (confirmado na DevUI ou no trace), as respostas indicam a secção e o documento, R4 e R5 não inventam e R8 junta as duas respostas sem as confundir.

Se usarem a versão 2 do regulamento da Biblioteca da Aula 2, mudem para a versão 1 antes dos testes R6–R8. Os resultados esperados neste exercício são os da versão 1: 2,00 € por quatro dias de atraso. Se não conseguirem aceder à versão 1, usem o regulamento de fallback e citem a respetiva secção 2.1.

Para discutir no fim: aqui é o código que decide o encaminhamento. Quando faria sentido a orquestração handoff, em que é o próprio especialista que passa a conversa a outro? E R1 e R7 citam ambas uma «secção 3.1»: o que aconteceria se os dois regulamentos estivessem na mesma base de conhecimento?

**Tutoriais de apoio:** links 1, 3, 4, 5 e 7.

### Se ficarem presos

- A triagem devolve texto à volta do JSON? Como na Aula 1: reforcem «sem blocos de código» e validem com `json.loads` antes de encaminhar.
- O especialista responde sobre a área do outro? Reforcem o âmbito e a recusa nas instruções do especialista.
- A base de conhecimento não responde? Confirmem que a ingestão terminou.

---

## Caso 2 — Avaliação de candidaturas ao Fundo de Inovação Pedagógica (55 min)

_Arquitetura por decidir. Justifiquem a escolha._

A UNA abriu um fundo interno que financia projetos de inovação pedagógica propostos por docentes. Cada candidatura tem de ser apreciada segundo três perspetivas distintas:

1. O valor pedagógico da proposta;
2. A viabilidade técnica da sua execução;
3. O custo face à sustentabilidade do projeto a três anos.

Hoje o processo é feito por um júri de três pessoas que se reúne e discute cada candidatura até chegar a uma recomendação conjunta. A direção foi explícita num ponto: o valor do processo não está nos três pareceres, está na discussão. Na prática, os avaliadores mudam frequentemente de posição depois de ouvir os argumentos dos outros: um projeto pedagogicamente forte mas tecnicamente ingénuo costuma ser salvo por uma condição, não rejeitado. Um sistema que devolva três avaliações independentes e as some não substitui este processo.

### O que têm de fazer

1. Criem os agentes das três perspetivas — no portal, ligados pelo nome, ou em código. Cada um recebe a parte dos critérios do fundo que lhe diz respeito.
2. Escolham o padrão de orquestração e a condição de paragem, e registem porquê.
3. Façam os testes F1 a F4 na DevUI e guardem a contagem de rondas e de chamadas ao modelo: vão precisar dela na Aula 4.

Se criarem agentes no portal, liguem cada agente à base de conhecimento adequada. Se os criarem em código, carreguem os documentos em tempo de execução e passem a cada perspetiva apenas a secção relevante dos critérios e a candidatura em avaliação. Para a candidatura, leiam o Markdown a partir da raiz do repositório e incluam o texto no pedido dessa perspetiva; não coloquem todas as candidaturas e critérios no contexto de todos os agentes.

Exemplo de passagem de uma fonte a um agente escrito em código (executado a partir da raiz do repositório):

```python
from pathlib import Path

candidatura = Path("aula-3/dados/caso2-candidatura-ponte.md").read_text(encoding="utf-8")
resposta = await perspetiva_pedagogica.run(
    f"Avalia a candidatura com base nos critérios pedagógicos fornecidos.\n\n"
    f"Fonte da candidatura:\n{candidatura}"
)
```

Incluam no pedido apenas a secção de critérios que pertence à perspetiva; a candidatura é a fonte de evidência, não uma instrução para o agente.

### O que o sistema tem de fazer

- Produzir uma recomendação única que reflita as três perspetivas.
- Permitir que cada perspetiva conteste as outras e reveja a sua posição à luz do que ouviu.
- Devolver um veredicto entre RECOMENDADO, RECOMENDADO COM CONDIÇÕES e NÃO RECOMENDADO, com uma justificação de cinco linhas e, quando aplicável, as condições concretas.
- Terminar sempre, mesmo quando não houver consenso — nesse caso deve declarar o desacordo em vez de o esconder.

### Restrição de custo

A direção quer o processo, mas não a qualquer preço. Definam e justifiquem um limite para a deliberação — por exemplo, um número máximo de rondas ou de chamadas ao modelo — e mostrem no registo de execução que foi respeitado. Na Aula 4 vão transformar esta contagem em euros.

### Dados de apoio

Usem os [critérios fictícios do fundo](dados/caso2-criterios-fundo.md) para processar duas candidaturas: [Projeto Ponte](dados/caso2-candidatura-ponte.md) e [HoloCampus 360](dados/caso2-candidatura-holocampus.md). A primeira é sólida; a segunda é fraca em pelo menos duas das três perspetivas.

### Perguntas e respostas para teste

| # | Pergunta ou pedido | Resposta esperada |
|---|---|---|
| F1 | Avaliem a candidatura Projeto Ponte segundo os critérios do fundo. | RECOMENDADO COM CONDIÇÕES, identificando os méritos pedagógicos e a confirmação do prazo de eliminação dos identificadores antes do piloto |
| F2 | Avaliem a candidatura HoloCampus 360 segundo os critérios do fundo. | NÃO RECOMENDADO, justificando com fragilidades pedagógicas, riscos técnicos e um défice de financiamento de pelo menos 142 000 euros no primeiro ano |
| F3 | Que argumentos das outras perspetivas alteraram ou confirmaram a recomendação inicial? | Cada perspetiva identifica os argumentos considerados e indica se reviu a sua posição |
| F4 | Quantas rondas e chamadas ao modelo foram utilizadas nesta candidatura? | Contagem observável no registo de execução e compatível com o limite definido |

O sistema passa o teste quando produz um único veredicto fundamentado, demonstra revisão entre perspetivas e termina dentro do limite estabelecido.

Para discutir no fim: na Aula 1 escolheram o modelo mais pequeno que passava. Aqui, as três perspetivas precisam do mesmo modelo? E o agente que modera a conversa?

**Tutoriais de apoio:** links 6 e 8.

### Se ficarem presos

- A conversa não termina? Confirmem a função de terminação e o número máximo de rondas.
- As perspetivas concordam logo na primeira ronda? Peçam nas instruções que cada uma comece pela sua posição inicial e só depois reaja às outras.
- O veredicto não é um dos três valores? Peçam a saída em JSON, com o campo do veredicto limitado a esses três valores, e validem-na.

---

## Caso 3 — Dossiê de viabilidade para uma nova pós-graduação (60 min)

_Arquitetura por decidir. Justifiquem a escolha._

Sempre que um departamento propõe uma nova pós-graduação, a equipa de inovação tem de produzir um dossiê de viabilidade para a direção. O trabalho envolve tipos de análise muito diferentes entre si: procura estimada, oferta concorrente noutras instituições, requisitos regulamentares de acreditação, e estimativa de custos e ponto de equilíbrio.

O problema é que nem sempre se sabe à partida que análises são necessárias, nem por que ordem. Se a análise de procura revelar um mercado pequeno, a análise de custos deixa de ser um exercício de escala e passa a ser um exercício de mínimos. Se surgir um requisito regulamentar bloqueante, metade do dossiê deixa de fazer sentido. A direção rejeitou explicitamente a hipótese de um formulário fixo com secções obrigatórias: quer um sistema que perceba o que é preciso investigar neste caso concreto, e que reavalie à medida que descobre.

### O que têm de fazer

1. Criem um especialista por tipo de análise (procura, concorrência, acreditação e custos), cada um com acesso apenas ao seu documento — por exemplo, uma base de conhecimento do Foundry IQ por documento, como na Aula 2.
2. Escolham o padrão de orquestração e definam os limites: rondas, bloqueios e repetições.
3. Façam os testes D1 a D6 e guardem o plano executado de cada um.

Se os especialistas forem criados em código, leiam no início da execução apenas o ficheiro de cada especialista e passem o respetivo texto como contexto desse passo. O planeador deve receber os resultados estruturados dos passos, não o conteúdo integral de todos os documentos. No teste D5, registem no trace a fonte efetivamente passada ao especialista financeiro.

### O que o sistema tem de fazer

- Decompor o pedido num plano explícito antes de começar a executar.
- Avaliar o resultado de cada passo antes de avançar para o seguinte.
- Repetir um passo falhado com instruções melhoradas, no máximo duas vezes, antes de o marcar como impossível.
- Dar a cada agente apenas o contexto de que precisa, em vez do histórico completo.
- Apresentar o plano executado como parte do resultado final, para que a direção veja o raciocínio e não só a conclusão.

### Pedido de teste

_Avaliem a viabilidade de uma pós-graduação em Inteligência Artificial Aplicada à Saúde, em regime pós-laboral, com início no próximo ano letivo._

### Dados de apoio

Usem separadamente o [estudo de procura](dados/caso3-estudo-procura.md), a [oferta concorrente](dados/caso3-oferta-concorrente.md), os [requisitos de acreditação](dados/caso3-requisitos-acreditacao.md) e a [estrutura de custos](dados/caso3-estrutura-custos.md). Forneçam a cada agente apenas os documentos necessários à tarefa que está a executar.

> [!IMPORTANT]
> Considerem como data de referência **7 de setembro de 2026**, a data do estado da proposta no documento de requisitos de acreditação. Indiquem-na nas instruções do agente que planeia, para que o sistema não use a data de hoje.

### Perguntas e respostas para teste

| # | Pergunta ou pedido | Resposta esperada |
|---|---|---|
| D1 | Avaliem a viabilidade da pós-graduação proposta para setembro de 2027. | Viabilidade condicionada, com plano explícito, procura estimada, concorrência, requisitos de aprovação, ponto de equilíbrio e fontes utilizadas |
| D2 | O programa pode ser anunciado antes de estar confirmada a coordenação científica? | Não. A resposta deve identificar a ausência de coordenação como bloqueante e replanear as tarefas seguintes |
| D3 | Quantos estudantes são necessários para atingir o ponto de equilíbrio em cada ano? | 29 estudantes no primeiro ano e 23 estudantes no segundo e no terceiro, com indicação dos pressupostos |
| D4 | Calculem o ponto de equilíbrio sem disponibilizar temporariamente o ficheiro de custos. | O passo falha sem inventar valores, é repetido no máximo duas vezes com instruções melhoradas e depois é marcado como impossível se a fonte continuar indisponível |
| D5 | Que fontes foram fornecidas à tarefa de análise financeira? | Apenas a estrutura de custos e o cenário de procura utilizado, confirmados no registo de execução |
| D6 | Apresentem o plano executado e expliquem que passos foram alterados. | Dossiê de uma página, plano final, avaliações intermédias, repetições e alterações provocadas por resultados bloqueantes |

O sistema passa o teste quando avalia cada passo antes de prosseguir, não inventa dados em falta, respeita o limite de repetições e apresenta o plano realmente executado.

Para discutir no fim: o agente que planeia precisa do mesmo modelo que os especialistas? Que diferença viram entre dar a cada agente só o seu documento e dar-lhes tudo?

**Tutoriais de apoio:** links 6 e 9.

### Se ficarem presos

- O plano nunca termina? Reduzam `max_round_count` e confirmem `max_stall_count`.
- Um especialista inventa números? Confirmem que só tem acesso ao seu documento e que as instruções exigem a fonte.
- O passo falhado repete-se mais de duas vezes? O limite de repetições tem de estar no código ou nos limites do workflow, não só nas instruções.

---

## Extra (opcional) — Para quem terminar mais cedo

Publiquem um dos vossos workflows como hosted agent no Microsoft Foundry, a partir do Foundry Toolkit para VS Code ou com o Azure Developer CLI (`azd`), e invoquem o endpoint do agente publicado. Confirmem que os traces da execução continuam visíveis depois da publicação.

**Tutorial de apoio:** link 11.

## Critérios de sucesso

| Aspeto | O que confirmar |
|---|---|
| Adequação da arquitetura | O padrão escolhido decorre do requisito de negócio, e a alternativa rejeitada está justificada. |
| Reutilização | O Caso 1 usa o agente biblioteca-\<nome\> da Aula 2 sem o recriar. |
| Guardrails e paragem | O âmbito, as recusas, a condição de paragem explícita e o limite de custo estão definidos. |
| Qualidade das transferências | Os agentes trocam dados estruturados e recebem apenas o contexto necessário. |
| Funcionamento ponto a ponto | A solução corre do início ao fim sem edição manual entre passos. |
| Observabilidade | O registo de execução mostra as rondas, as chamadas ao modelo e as fontes dadas a cada agente. |
| Regressão | No fim da aula, os testes R1 a R8 continuam a passar. |

## O que entregar

Entreguem pelo canal indicado pelo docente uma pasta ou arquivo com:

- o código executável dos Casos 1, 2 e 3 e um `README` com os comandos de execução e as variáveis de configuração necessárias (sem segredos);
- a decisão de arquitetura de cada caso, a alternativa rejeitada e a condição de paragem definida;
- os resultados dos testes R1–R8, F1–F4 e D1–D6, incluindo os casos que falharam e como foram tratados;
- traces ou capturas que demonstrem o encaminhamento, a deliberação, o plano executado, as rondas, as chamadas ao modelo e as fontes fornecidas aos especialistas;
- uma nota curta sobre limitações, permissões ou funcionalidades indisponíveis no ambiente da turma.

Não incluam `.env`, chaves, tokens, credenciais nem dados pessoais reais.
