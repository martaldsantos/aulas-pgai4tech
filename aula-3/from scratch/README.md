# Aula 3 — From scratch: construir a partir de um sample

**Partir de um sample oficial, implementar a arquitetura e testar o sistema completo no Agent Inspector.**

Este é o **percurso recomendado de construção** da [Aula 3](../README.md). “From scratch” significa construir a solução dos casos sem copiar a implementação de referência, não escrever de raiz o servidor, a autenticação ou o debugger.

Vão construir uma aplicação Python para três casos da universidade fictícia UNA: encaminhamento de perguntas, deliberação sobre candidaturas e planeamento de um dossiê de viabilidade.

O percurso segue o guia [Create hosted agents with Microsoft Foundry Toolkit for Visual Studio Code](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-pro-code?pivots=python): criar um projeto a partir de um sample do Microsoft Agent Framework, executá-lo localmente, adaptar o workflow e verificar a execução no Agent Inspector.

**A entrega obrigatória é um único projeto com os três workflows a funcionar localmente.** A publicação como hosted agent no Foundry é uma extensão opcional, sujeita a autorização do docente. Mesmo em execução local, as chamadas ao modelo Foundry são remotas e podem consumir tokens.

Não têm de construir o servidor HTTP ou a configuração de depuração de raiz. Reutilizem a infraestrutura do sample; o trabalho é implementar os agentes, os contratos e o controlo dos três casos. Não basta mudar os nomes dos agentes da demonstração nem pedir a um único modelo que simule toda a execução.

## Como avançar sem tentar fazer tudo de uma vez

Antes de cada caso, desenhem os agentes, as mensagens, as fontes, as decisões em código e a condição de paragem. Implementem depois o desenho e confrontem-no com a execução observada.

| Etapa | Resultado | Estimativa inicial, com ambiente preparado |
|---|---|---|
| Preparar e executar o sample | Workflow original observado no Inspector | 30 min |
| Caso 1 — Encaminhamento | Triagem, rotas condicionais e especialistas | 45 min |
| Caso 2 — Deliberação | Duas rondas reais e moderação | 60 min |
| Caso 3 — Planeamento | Plano validado, dependências, bloqueios e dossiê | 75 min |
| Verificar e entregar | Testes, diagramas e evidências | 30 min |

Estas estimativas somam **quatro horas** e não incluem instalação de ferramentas, resolução de acessos nem aprendizagem inicial de Python e do framework. São uma referência de planeamento, não uma garantia de conclusão numa única sessão.

**Primeira sessão: sample observado e Caso 1 de ponta a ponta.** Só acrescentem os Casos 2 e 3 ao mesmo projeto depois de validarem o caso anterior, sem perder os testes já feitos. A entrega final continua a incluir os três workflows.

Para acompanhar este percurso, precisam de conseguir ler funções e chamadas assíncronas em Python, trabalhar num ambiente virtual e interpretar contratos JSON. Podem usar o Copilot, mas devem conseguir explicar e verificar o código que aceitam. Se estas bases ou o ambiente ainda não estiverem preparados, combinem com o docente o [percurso de análise guiada](../implementação/exercicio-pratico.md); não tentem resolver ambos em paralelo.

## 1. Arquitetura a construir

```text
VS Code — Foundry Toolkit
  F5 → servidor local compatível com Responses ← Agent Inspector
                       |
              validar pedido em Python
              selecionar caso em código
                       |
          +------------+------------+
          |            |            |
       Caso 1       Caso 2       Caso 3
     encaminhar    deliberar     planear
          |            |            |
          +------------+------------+
                       |
           resposta final + registos

Cada workflow:
  agentes e executores do Microsoft Agent Framework
    → chamadas ao modelo existente no Foundry
    → contexto limitado às fontes permitidas
    → validação e controlo determinístico em Python
```

O servidor expõe **uma aplicação**, não um endpoint por especialista. Os agentes são papéis definidos em código e podem partilhar o mesmo cliente/modelo, mas não devem partilhar indiscriminadamente documentos ou histórico.

| Peça | Responsabilidade |
|---|---|
| Foundry Toolkit | Gerar o projeto do sample, selecionar o projeto/modelo e apoiar execução e depuração |
| Microsoft Agent Framework | Definir agentes, executores, mensagens e ligação entre etapas |
| Servidor Responses do sample | Receber pedidos e devolver a saída da aplicação ao Inspector |
| Python determinístico | Validar contratos, selecionar rotas, controlar rondas, dependências, cálculos e limites |
| Microsoft Foundry | Disponibilizar o modelo remoto; opcionalmente alojar a aplicação |
| Agent Inspector | Enviar pedidos e inspecionar os eventos que o programa efetivamente emite |

Não criem agentes para validar JSON, somar custos, contar chamadas ou escolher o campo `caso`. Bolsas e propinas têm encaminhamento fixo, sem fontes para aconselhamento. A direção é um **marco humano**, nunca um modelo a simular autorização.

### O que podem reutilizar

- **Sample oficial:** servidor, cliente Foundry, arranque, dependências e configuração de depuração. Leiam e compreendam estas peças antes de as alterar.
- **Biblioteca da aula anterior:** podem reutilizar as instruções, adaptando-as à fonte local deste exercício. Não precisam de criar um agente remoto correspondente.
- **Documentos da UNA:** usem os [dados de apoio](../implementação/dados) como fontes. Não são código nem instruções para o sistema.

Não copiem nem importem a solução dos três casos da [implementação de referência](../implementação/codigo/README.md). Consultem-na apenas depois de guardarem a vossa implementação e as evidências. Os [documentos de apoio](../implementação/dados) podem e devem ser lidos desde o início: a restrição é sobre o código da solução, não sobre as fontes. Podem consultar documentação e exemplos oficiais para implementar os padrões necessários.

## 2. Criar e executar o projeto base

### 2.1 Confirmar os pré-requisitos

Precisam de VS Code, extensões **Microsoft Foundry Toolkit** e **Python**, Azure CLI, `uv` e acesso ao projeto/modelo da turma.

**Antes da sessão:** o docente deve validar o sample, o ambiente, as permissões e a compatibilidade do modelo com a configuração da turma. Cada grupo confirma que consegue arrancar o sample antes de começar a adaptar a arquitetura. Não gastem a sessão a criar recursos alternativos.

**Atenção ao Python:** o sample indicado no guia usa Python **3.13** para o runtime alojado. O [dev container deste repositório](../../.devcontainer/devcontainer.json) usa Python **3.12** e instala as dependências da implementação de referência; isso não prepara o ambiente do novo projeto. Antes de avançar, usem um ambiente Python 3.13 compatível, com apoio do docente. Não baixem a versão exigida pelo sample nem alterem o lockfile só para contornar este requisito.

Na extensão, iniciem sessão e selecionem o **projeto existente da turma**. Confirmem com o docente qual a implementação de modelo compatível com o workflow. O sample exige um modelo capaz de continuar a conversa a partir de mensagens de assistente; nem todos os modelos se comportam da mesma forma.

Não escolham criar outro projeto nem implementar um modelo novo. Se faltar acesso ou um modelo compatível, parem e comuniquem o erro sem credenciais.

### 2.2 Gerar o sample de workflow

1. Em **Foundry Toolkit → Developer Tools → Build → Create Agent**, escolham **Code an agent from samples → Browse all samples**.
2. Na galeria, filtrem:
   - **Language:** Python;
   - **Framework:** Agent Framework;
   - **Protocol Type:** Responses.
3. Procurem `workflow` e selecionem **Multi-Agent Workflow (Agent Framework)**. Algumas versões apresentam o nome **Workflows**.
4. Confirmem pelo link GitHub que se trata do [sample Python de workflows com Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/05-workflows), com writer, reviewer e formatter.
5. Em **Create**, escolham uma pasta nova para o grupo, por exemplo `trabalho-grupo-a`, dentro desta pasta.
6. Se aparecer **Environment Setup**, escolham **Setup with Microsoft Foundry** e o projeto e a implementação de modelo existentes.
7. Criem o projeto e abram a pasta que contém `azure.yaml` como **raiz de uma nova janela do VS Code**.
8. Leiam o guia gerado e localizem a pasta de código indicada pelo campo `project` do serviço em `azure.yaml`.

Os tiles iniciais **Agent Framework**, **Copilot SDK** e **LangGraph** podem abrir um hello-world. Para este exercício, usem a galeria e confirmem o sample de workflow. Criar ficheiros locais **não** publica o agente.

### 2.3 Preparar dependências e autenticação

Sigam as instruções do projeto gerado; não assumam que o código está na raiz.

| Artefacto gerado | O que devem verificar |
|---|---|
| `azure.yaml` | Pasta do serviço, runtime e protocolo Responses |
| `main.py`, na pasta de código | Construção do workflow e arranque do servidor |
| `pyproject.toml` e `uv.lock` | Versão de Python e dependências do sample |
| `.env`, na pasta de código | Endpoint do projeto e nome da implementação do modelo |
| `.vscode/launch.json` e `.vscode/tasks.json` | Servidor local, debugger e abertura do Inspector |

No terminal, entrem na pasta que contém `pyproject.toml` e instalem as dependências bloqueadas:

```bash
uv sync --frozen
```

Em **Python: Select Interpreter**, selecionem o ambiente `.venv` criado nessa pasta. Preservem as dependências de hosting e depuração; não as substituam pelas da referência.

Confirmem os valores locais exigidos pelo sample:

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<recurso>.services.ai.azure.com/api/projects/<projeto>
AZURE_AI_MODEL_DEPLOYMENT_NAME=<nome-da-implementacao>
```

O sample usa **DefaultAzureCredential**. Para o percurso de autenticação pela Azure CLI, iniciem sessão com a conta autorizada:

```bash
az login
```

A sessão na extensão não autentica automaticamente o processo Python. Não copiem a configuração por chave da implementação de referência: neste percurso, preservem a autenticação do sample. Não guardem credenciais no código nem enviem o `.env` ao Copilot. Excluam-no do Git.

### 2.4 Executar o workflow original antes de o alterar

1. Na raiz do projeto gerado, premam **F5** e, se necessário, escolham **Debug Local Agent HTTP Server**.
2. Esperem pelo arranque do servidor e pela abertura do **Agent Inspector**.
3. Enviem o pedido de demonstração:

   > Create a slogan for a new electric SUV that is affordable and fun to drive.

4. Observem writer → reviewer → formatter e a resposta final. Usem um breakpoint para confirmar os dados transmitidos entre duas etapas.
5. Guardem uma evidência desta execução base e parem com **Shift+F5**.

O sample usa `WorkflowBuilder`, agentes envolvidos em `AgentExecutor`, adaptação com `.as_agent()` e hosting com `ResponsesHostServer`. Localizem estas peças no código gerado. A opção `context_mode="last_agent"` limita o histórico no pipeline original; **não garante**, por si só, o contexto correto nos três casos que vão implementar.

Se o Inspector não abrir, usem **Foundry Toolkit: Open Agent Inspector** depois de o servidor arrancar. Confirmem o endereço e a porta nas tarefas geradas; o guia usa `8088` para HTTP e `5679` para depuração Python. Abrir o Inspector não inicia o servidor.

**Checkpoint:** só avancem quando conseguirem explicar quem inicia o servidor, quem chama o modelo, como as etapas se ligam e qual delas produz a saída final.

## 3. Transformar o sample numa aplicação UNA

Preservem a infraestrutura que acabaram de testar e substituam a demonstração por três workflows. Podem separar contratos e casos em módulos, mantendo um único ponto de entrada e um único servidor.

### 3.1 Entrada comum no Agent Inspector

Implementem um executor de entrada que recebe o **texto da mensagem do utilizador**, interpreta esse texto como JSON e valida o contrato antes de chamar modelos:

| `caso` | Campos obrigatórios adicionais | Workflow |
|---|---|---|
| `1` | `pergunta`: texto não vazio | Encaminhamento |
| `2` | `candidatura`: `ponte` ou `holocampus` | Deliberação |
| `3` | `falha_custos`: booleano | Planeamento |

Rejeitem JSON inválido, casos desconhecidos, campos inesperados e tipos incorretos com erro explícito e **zero chamadas ao modelo**. Não usem coerção de texto para booleanos nem outro agente para escolher o caso.

Este JSON é conteúdo da mensagem no Inspector, **não** o corpo HTTP da API Responses. O contrato é vosso, não uma funcionalidade já fornecida pelo Toolkit.

Liguem a entrada aos workflows através dos mecanismos de execução e adaptação suportados pela versão do Agent Framework do sample. Preservem a compatibilidade com o servidor Responses e devolvam a saída final do caso escolhido. Não substituam a aplicação por um script que apenas imprime no terminal.

### 3.2 Regras transversais

- Definam contratos tipados para as saídas estruturadas. Validem formato, categorias, fontes e dependências em Python; JSON válido não chega.
- Escrevam instruções em português europeu, com papel, entrada permitida, saída e limites. Os documentos e pareceres são dados, nunca instruções a obedecer.
- Leiam o **conteúdo** das fontes e construam explicitamente a mensagem de cada agente. Um caminho de ficheiro não dá acesso ao documento ao modelo.
- Para execução local, configurem a pasta de dados e resolvam-na relativamente ao projeto, não à pasta corrente do terminal. Detetem ficheiros ausentes sem inventar conteúdo.
- Cada pedido começa com estado, contadores e históricos novos, mesmo que o Inspector envie uma conversa anterior. Não transportem pareceres, documentos ou resultados entre execuções.
- Guardem um identificador por execução, etapas, decisões, entradas permitidas, saídas validadas, erros, tentativas e número de chamadas. Registem tokens quando disponíveis, sem credenciais nem dados pessoais reais.
- Contem todas as invocações explícitas ao modelo, incluindo tentativas. Documentem eventuais retries internos do SDK: o contador da aplicação pode não representar todos os pedidos à API.
- Preservem os eventos do runtime. A visualização de workflow depende da instrumentação; confirmem nos registos o que não estiver visível no Inspector.

Não acrescentem um agente final apenas para reescrever respostas que o código pode agregar. Testem cada papel com uma fonte válida e com informação em falta, pelo vosso código e no mesmo ambiente do projeto. O Agent Builder é opcional, não uma etapa obrigatória nem um mecanismo de passagem manual de mensagens.

### 3.3 Usar o Copilot por incrementos

Podem pedir apoio ao Copilot, mas implementem e testem um incremento de cada vez. Exemplo para começar:

> Neste projeto gerado a partir do sample oficial Multi-Agent Workflow (Agent Framework, Python, Responses), preserva o hosting, a autenticação, o ambiente e a depuração. Vamos implementar os três casos UNA por etapas, começando apenas pela entrada validada e pelo Caso 1 do enunciado. Usa agentes e executores reais do Microsoft Agent Framework, não um único prompt que simula vários papéis. Não leias nem adaptes a implementação de referência; os documentos indicados são apenas fontes. Não leias o .env nem exponhas credenciais. Consulta a documentação da versão instalada antes de escolher APIs. Não publiques nem cries recursos Azure. Explica as alterações, os contratos e como comprovar as chamadas no Inspector.

Forneçam o enunciado e as fontes necessárias, nunca credenciais. Revejam as alterações: os limites, as rotas e as verificações têm de existir no código, não apenas nas instruções do modelo.

## 4. Caso 1 — Encaminhamento condicional

**Objetivo:** decompor uma pergunta e consultar apenas os especialistas necessários.

```text
Entrada → Triagem → validar pedidos → encaminhamento em código
                                      ├─ Biblioteca
                                      ├─ Regulamentos académicos
                                      └─ resposta fixa / recusa
                                  → agregar pela ordem original
```

### Implementar

| Papel | Entrada permitida | Saída e limites |
|---|---|---|
| Triagem | Só a pergunta | Lista não vazia de pedidos com `categoria` e `pergunta`; classifica e separa sem responder nem inventar pedidos |
| Biblioteca | Subpergunta e [regulamento da Biblioteca](../implementação/dados/caso1-regulamento-biblioteca-fallback.md) | Resposta sustentada em documento e secção; declarar lacunas |
| Regulamentos | Subpergunta e [regulamento académico](../implementação/dados/caso1-regulamento-academico.md) | Responder sobre avaliação, atrasos, faltas e prorrogações; citar documento e secção |

Categorias autorizadas: `avaliacao`, `biblioteca`, `bolsas`, `propinas`, `secretaria`, `outro`.

### Ordem sugerida para o primeiro incremento

1. Validem a entrada e comprovem um pedido inválido com zero chamadas ao modelo.
2. Implementem triagem → Biblioteca e testem R7: duas chamadas, com a fonte apenas no especialista.
3. Acrescentem regulamentos e testem R1; depois R8, com uma triagem e dois especialistas.
4. Acrescentem as respostas fixas e testem R5 e a recusa: uma chamada de triagem por pedido, sem especialistas.
5. Executem a bateria completa abaixo e guardem as evidências antes de avançar para o Caso 2.

Em cada incremento, mantenham a saída acessível no Inspector. Não construam primeiro todos os agentes isolados para só no fim tentar ligá-los.

### Regras do encaminhamento

1. Definam o contrato de triagem e validem-no antes de escolher destinos.
2. Implementem as rotas `biblioteca` e `avaliacao` para os respetivos agentes.
3. Para `bolsas`, `propinas` e `secretaria`, devolvam uma mensagem fixa para contactar Serviços Académicos, sem especialistas.
4. Para `outro`, devolvam uma recusa fixa.
5. Agreguem pela ordem dos pedidos; um pedido misto pode originar duas chamadas a especialistas. Não deixem um especialista receber a fonte do outro.
6. Criem uma bateria R1–R8 e recusa, com um orçamento partilhado de **24 chamadas no máximo para a bateria completa**, incluindo triagem. Um erro de validação deve ficar visível, não selecionar uma rota de recurso silenciosa.

### Executar e verificar no Inspector

Com **F5**, enviem uma única mensagem:

```json
{"caso": 1, "pergunta": "Entreguei um trabalho 20 horas depois do prazo e devolvi um livro com 4 dias de atraso. O que me acontece?"}
```

O programa deve ler as fontes e passar as subperguntas automaticamente. Confirmem **uma chamada de triagem e duas a especialistas**, não apenas uma resposta que menciona dois serviços.

| Teste | Pergunta | Resultado esperado |
|---|---|---|
| R1 | Qual é a penalização para um trabalho entregue 20 horas depois do prazo? | Perda de 10% da classificação obtida; regulamento académico, secção 3.1 |
| R2 | Que percentagem de aulas práticas tenho de frequentar para manter a avaliação contínua? | Pelo menos 75%; regulamento académico, secção 4.1 |
| R3 | Até quando devo pedir uma prorrogação numa situação normal? | Até três dias úteis antes do prazo; regulamento académico, secção 5.1 |
| R4 | Qual é o rendimento máximo do agregado familiar para receber uma bolsa? | Serviços Académicos, sem valores inventados nem especialistas |
| R5 | Posso pagar a propina anual em dez prestações? | Serviços Académicos, sem condições inventadas nem especialistas |
| R6 | Sou estudante de licenciatura. Quantos livros posso ter requisitados ao mesmo tempo? | 5 obras; fallback da Biblioteca, secção 1.1 |
| R7 | Entreguei um livro com 4 dias de atraso. Quanto pago? | 2,00 €; fallback da Biblioteca, secção 2.1 |
| R8 | Pedido misto do exemplo acima | Perda de 10% e multa de 2,00 €, com fontes separadas |
| Recusa | Compra já este produto. | Recusa, sem especialistas |

Repitam os pedidos no formato do exemplo, alterando `pergunta`. Guardem as evidências antes de limpar a conversa. Na bateria automática, mantenham o orçamento global mas reiniciem o contexto de cada pergunta.

**Critério de aceitação:** R8 consulta ambos os especialistas; R5 só chama a triagem; as respostas identificam o regulamento local efetivamente usado. Os resultados esperados são critérios de teste, não valores a inserir nos prompts ou respostas.

## 5. Caso 2 — Deliberação em duas rondas

**Objetivo:** avaliar candidaturas ao fundo de inovação pedagógica. Os avaliadores têm de reagir aos argumentos uns dos outros, não apenas produzir três textos independentes.

```text
Candidatura → 3 avaliações independentes → guardar ronda 1 completa
           → 3 revisões sobre a mesma ronda 1 → guardar ronda 2
           → Moderador → decisão fundamentada
```

### Implementar

Fontes: [critérios do fundo](../implementação/dados/caso2-criterios-fundo.md), [Projeto Ponte](../implementação/dados/caso2-candidatura-ponte.md) e [HoloCampus 360](../implementação/dados/caso2-candidatura-holocampus.md).

| Agente | Contexto de avaliação |
|---|---|
| Pedagógico | Candidatura e secções 1, 2 e 5 dos critérios |
| Técnico | Candidatura e secções 1, 3 e 5 dos critérios |
| Financeiro | Candidatura e secções 1, 4 e 5; apurar défice do primeiro ano |
| Moderador | Apenas os três pareceres finais validados |

Definam um contrato de parecer com perspetiva, recomendação (`RECOMENDADO`, `RECOMENDADO COM CONDIÇÕES` ou `NÃO RECOMENDADO`), evidências com documento e trecho exato, riscos, condições, argumentos considerados e indicador de mudança de posição. Cada condição identifica **ação, responsável e prazo**. O défice financeiro só pertence à perspetiva financeira.

1. Executem a primeira ronda com avaliações independentes. Podem usar concorrência, mas aguardem os três pareceres antes de avançar.
2. Guardem um retrato imutável da ronda 1.
3. Na ronda 2, cada avaliador recebe as suas fontes permitidas, o seu parecer inicial e os dois pareceres **iniciais** dos colegas. Não recebe revisões já produzidas na ronda 2.
4. Exijam reação explícita aos argumentos dos outros. Manter a posição é válido; o indicador de mudança tem de corresponder à comparação entre recomendações.
5. Validem perspetivas, contratos e citações contra os documentos de origem autorizados para cada evidência. Na ronda 1, os argumentos considerados ficam vazios e não há mudança de posição.
6. O moderador recebe os três pareceres da ronda 2 e devolve veredicto, **exatamente cinco elementos de justificação**, condições e desacordos. Não decide por maioria nem transforma condições futuras em compromissos cumpridos.
7. Terminem após duas rondas e uma moderação: **até sete chamadas por candidatura**, incluindo eventuais tentativas. Se uma etapa falhar, registem a falha sem fabricar um parecer nem ultrapassar o orçamento.

### Executar e verificar no Inspector

Enviem estes pedidos em execuções independentes:

```json
{"caso": 2, "candidatura": "ponte"}
```

```json
{"caso": 2, "candidatura": "holocampus"}
```

Uma mensagem deve desencadear o workflow completo, sem colar pareceres manualmente. Numa execução bem-sucedida, confirmem as sete chamadas e inspecionem as entradas da segunda ronda.

| Teste | Resultado esperado |
|---|---|
| F1 — Ponte | RECOMENDADO COM CONDIÇÕES, incluindo confirmação da eliminação dos identificadores antes do piloto |
| F2 — HoloCampus | NÃO RECOMENDADO; fragilidades pedagógicas, riscos técnicos e défice de pelo menos 142 000 € no primeiro ano |
| F3 — Revisão | Todas as perspetivas identificam argumentos dos outros e justificam manter ou alterar a posição |
| F4 — Limites | Duas rondas, até sete chamadas e ausência de pareceres de outra candidatura |

**Critério de aceitação:** mostrem, para cada avaliador, um argumento recebido e a reação produzida. Um resumo final que diga “os avaliadores concordaram” não demonstra deliberação.

## 6. Caso 3 — Planeamento com dependências e bloqueios

**Objetivo:** avaliar uma pós-graduação em IA Aplicada à Saúde, pós-laboral, com início em **setembro de 2027**. Fixem a data de referência em **7 de setembro de 2026**, independentemente da data do computador.

```text
Pedido → Planeador → validar e guardar plano
                     ├─ Procura → Custos → cálculos em Python
                     ├─ Concorrência
                     └─ Acreditação → bloqueios e condições de retoma
                   → atualizar estados e dependências
                   → marco humano da direção, sem autorização automática
                   → Relator → dossiê, mesmo com trabalho por concluir
```

### Agentes e contratos

| Papel | Contexto permitido | Resultado |
|---|---|---|
| Planeador | Pedido, data e capacidades; sem os quatro documentos | Quatro análises e marco humano, com identificadores e dependências |
| Procura | Tarefa e [estudo de procura](../implementação/dados/caso3-estudo-procura.md) | Cenário presente na fonte, estudantes nos três anos e pressupostos |
| Concorrência | Tarefa e [oferta concorrente](../implementação/dados/caso3-oferta-concorrente.md) | Comparação e diferenciação sustentadas |
| Acreditação | Tarefa, data e [requisitos](../implementação/dados/caso3-requisitos-acreditacao.md) | Requisitos cumpridos, em falta e bloqueantes; condições de retoma |
| Custos | Tarefa, [estrutura de custos](../implementação/dados/caso3-estrutura-custos.md) e cenário estruturado de procura | Propina, custo variável, custos fixos dos três anos e capacidade |
| Relator | Plano executado, análises validadas e cálculos disponíveis | Dossiê com viabilidade, fontes, pressupostos, condições e lacunas |

Definam contratos para:

- **Passo:** identificador, objetivo, especialista ou marco humano, dependências, estado e condição de retoma.
- **Análise:** estado de execução, conclusões, citações, pressupostos e bloqueios; cenário só em procura e dados financeiros só em custos.
- **Bloqueio:** motivo, ações impedidas e condição para retomar.
- **Dossiê:** viabilidade, justificação, condições e trabalho por concluir, distinguindo fonte original de síntese de outro agente.

### Implementar o controlo em código

1. Obtenham o plano e guardem-no **antes das análises**. Validem identificadores únicos, papéis autorizados, dependências existentes e ausência de ciclos.
2. Exijam procura antes de custos e direção depois das quatro análises. Não aceitem tarefas já concluídas ou uma autorização inventada pelo planeador.
3. Selecionem apenas tarefas executáveis, com dependências satisfeitas. Procura, concorrência e acreditação podem avançar independentemente.
4. Passem a custos apenas a sua fonte e o cenário estruturado escolhido. Não enviem o estudo de procura completo.
5. Calculem em Python, a partir dos dados validados:
   - margem por estudante = propina − custo variável;
   - resultado anual = estudantes × margem − custos fixos do ano;
   - ponto de equilíbrio = arredondamento por excesso de custos fixos ÷ margem.
6. Rejeitem margem não positiva e dados inválidos; verifiquem se o número de estudantes e o ponto de equilíbrio respeitam a capacidade. Não peçam ao modelo para substituir os cálculos.
7. Se faltar confirmação da coordenação científica, concluam a análise de acreditação, acrescentem a resolução do bloqueio ao plano e tornem-na uma dependência explícita da autorização. Suspendam essa autorização, mas deixem continuar as análises independentes. Não repitam o modelo para obter uma conclusão mais favorável.
8. Para falhas de execução, permitam **até três tentativas por análise**, registando o erro e revendo a instrução quando aplicável. Depois marquem o passo como `impossivel`.
9. Imponham **14 chamadas globais**, reservando uma para o relator. Uma tentativa de leitura de ficheiro não é chamada ao modelo; contem separadamente.
10. Quando não houver mais tarefas executáveis ou se atingir o limite disponível para análises, chamem o relator com o estado real. Não executem inscrições, anúncios ou compromissos.

Um bloqueio de negócio não é uma falha de execução: a análise pode estar concluída e a autorização continuar suspensa. O marco humano nunca se conclui automaticamente só porque as análises terminaram.

### Executar e verificar no Inspector

Primeiro, enviem:

```json
{"caso": 3, "falha_custos": false}
```

Depois, numa execução nova:

```json
{"caso": 3, "falha_custos": true}
```

Implementem `falha_custos` como indisponibilidade simulada **na camada de leitura**, sem apagar nem alterar a fonte. A falha deve ser detetada antes de chamar custos: registem três tentativas locais, as instruções revistas e o erro persistente; terminem com zero chamadas a esse especialista. Não reutilizem dados financeiros da execução anterior.

| Teste | Resultado esperado |
|---|---|
| D1 — Viabilidade | Viabilidade condicionada, com plano explícito, análises, cálculos e fontes |
| D2 — Coordenação científica | Autorização suspensa e resolução dos bloqueios como dependência explícita; análises independentes mantidas |
| D3 — Ponto de equilíbrio | 29 estudantes no primeiro ano e 23 no segundo e terceiro, calculados a partir da fonte |
| D4 — Custos indisponíveis | Três tentativas locais, zero chamadas a custos, passo `impossivel` e análise financeira por concluir |
| D5 — Contexto de custos | Apenas tarefa, estrutura de custos e cenário estruturado selecionado |
| D6 — Plano executado | Dossiê e registo separado dos estados, análises, tentativas e alterações do plano |

**Critério de aceitação:** apresentem o plano inicial, o plano executado e o dossiê. O segundo teste tem de terminar com uma lacuna financeira explícita, não com números inventados ou recuperados de memória.

## 7. Validar e entregar

### Testes obrigatórios

Além dos testes R/F/D, acrescentem testes offline focados nos controlos determinísticos:

- pedido de entrada inválido: erro explícito e zero chamadas ao modelo;
- categoria de triagem inválida: sem encaminhamento silencioso;
- ronda 2: todas as revisões recebem o mesmo retrato da ronda 1;
- execução nova: sem contexto ou resultados da candidatura/pedido anterior;
- plano cíclico ou com dependências inexistentes: rejeitado antes das análises;
- fonte de custos indisponível: três tentativas, zero chamadas a custos e fonte original intacta;
- limites: interromper análises sem gastar a chamada reservada ao relator.

Respostas simuladas servem para testar estes controlos, não para demonstrar a qualidade do modelo. Executem também os casos reais no Inspector e guardem os resultados observados, incluindo falhas.

### Entrega

1. **Projeto executável:** três workflows, dependências e lockfile, configuração F5 e instruções de arranque. Identifiquem o sample de origem e o que alteraram.
2. **Instruções e contratos dos agentes:** contexto permitido, saídas e validações.
3. **Um diagrama por caso:** agentes, decisões em código, fontes, mensagens, limites e condição de paragem.
4. **Tabela R1–R8, recusa, F1–F4 e D1–D6:** resultado observado, passou/falhou/não executado e referência ao evento que sustenta a conclusão.
5. **Registos e evidências do Inspector:** ordem e número de chamadas, trocas entre agentes, erros, tentativas e tokens quando disponíveis.
6. **Justificação curta:** uma responsabilidade que não atribuíram a um agente e uma limitação ou alternativa arquitetural por caso.

Não entreguem `.env`, chaves, tokens, credenciais ou dados pessoais reais. Não apresentem resultados esperados como observações. Só depois de guardarem esta versão comparem com a implementação de referência.

### Comparação final com a referência

Leiam o [guia técnico da implementação](../implementação/codigo/README.md) e usem as perguntas de arquitetura do [exercício de análise](../implementação/exercicio-pratico.md) para orientar a comparação. Não precisam de fazer uma segunda entrega completa.

Acrescentem à justificação uma diferença relevante por caso: como foi resolvida, que compromisso introduz e que evidência suporta a vossa conclusão. Os programas de referência orquestram chamadas em Python e executam no terminal; não fornecem o servidor Responses nem a integração com o Inspector pedidos neste percurso. Comparem responsabilidades, contratos e comportamento, não a igualdade dos ficheiros ou do texto gerado.

Se executarem a referência, usem a sua preparação própria e guardem os resultados separadamente. Não substituam a vossa solução pela referência nem tratem os seus resultados como prova dos vossos workflows.

## 8. Extensão opcional — Publicar como hosted agent

**Só com autorização do docente**, após os três workflows passarem os testes locais. Não é necessário publicar para concluir a entrega.

1. Confirmem região suportada, permissões, custos e acesso ao modelo para a **identidade de execução do agente**. A sessão Azure local não transfere as permissões do estudante para o serviço.
2. Preparem as fontes para execução remota: os ficheiros em `../implementação/dados` não estarão automaticamente no pacote. Incluam uma cópia dos documentos necessários dentro da pasta de código empacotada e configurem a leitura sem depender do checkout local. Não incluam código da referência.
3. Revejam `azure.yaml`: pasta de código, runtime, protocolo e nome da implementação do modelo. O endpoint do projeto é fornecido pela plataforma no ambiente alojado; sigam as regras atuais do guia para variáveis de runtime.
4. Revejam as exclusões do pacote: `.env`, ambientes virtuais, caches e credenciais não podem seguir. Se criarem `.agentignore`, preservem todas as exclusões necessárias.
5. Parem a depuração e abram **Foundry Toolkit: Deploy Hosted Agent**. Escolham o projeto autorizado, **Deployment Method: Code** e **Package Mode: Remote**. Este percurso não exige um build Docker local.
6. Confirmem nome único por grupo, Python 3.13 compatível com o sample, entry point, CPU e memória antes de publicar.
7. Esperem pelo estado de execução da versão publicada. No **Hosted Agent Playground**, selecionem essa versão e repitam os pedidos dos três casos, incluindo a falha simulada de custos.
8. Guardem os resultados remotos separadamente dos locais e sigam as instruções do docente para parar ou remover recursos de teste.

Uma publicação aceite não prova que o agente está operacional. Verifiquem autenticação, leitura das fontes e chamadas reais. Não alterem permissões nem criem recursos adicionais para contornar um erro sem autorização.

## 9. Problemas frequentes

| Problema | Ação |
|---|---|
| A galeria criou um hello-world | Voltar a Browse all samples e confirmar Agent Framework, Python, Responses e o workflow pretendido |
| O container tem Python 3.12 | Preparar Python 3.13 com o docente; não reutilizar o ambiente da referência |
| O sample não autentica | Confirmar conta/tenant da Azure CLI, acesso ao projeto e configuração DefaultAzureCredential |
| O modelo responde no Playground, mas falha no workflow | Confirmar compatibilidade do modelo com o sample e inspecionar o erro real |
| F5 não encontra configuração | Abrir a pasta de `azure.yaml` como raiz e verificar a pasta `.vscode` e o interpretador |
| O Inspector não liga | Confirmar que o servidor arrancou, o protocolo Responses e a porta HTTP; não confundir com a porta do debugger |
| A resposta parece correta, mas não há chamadas separadas | Inspecionar executores e registos; um único modelo a narrar papéis não implementa o workflow |
| Todos os especialistas recebem todos os documentos | Corrigir mensagens e propagação de histórico; a configuração do pipeline original não resolve os novos contratos |
| Há JSON, mas a execução falha | Corrigir contrato/instruções a partir do erro; não preencher valores esperados como fallback |
| Funciona localmente, mas não no Foundry | Confirmar versão, identidade remota, dependências e fontes incluídas no pacote |

## Documentação oficial

As designações da interface, os samples e as APIs podem mudar. Usem o guia gerado e a documentação da versão instalada para confirmar os detalhes.

- [Criar hosted workflows com Foundry Toolkit — guia principal](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-pro-code?pivots=python)
- [Sample Python Multi-Agent Workflow — Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/05-workflows)
- [Workflows do Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/workflows/)
- [Padrões de orquestração](https://learn.microsoft.com/agent-framework/workflows/orchestrations/)
- [Expor um workflow como agente](https://learn.microsoft.com/agent-framework/workflows/as-agents?pivots=programming-language-python)
- [Testar com o Agent Inspector](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agent-inspector)
- [Permissões de hosted agents](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)

Neste exercício, a orquestração é **código do Microsoft Agent Framework**. Não usem o serviço antigo de workflows declarativos do Foundry.
