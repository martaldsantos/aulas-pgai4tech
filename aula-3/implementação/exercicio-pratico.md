# Aula 3 — Análise guiada da implementação de referência

**Arquitetura de sistemas multi-agente com o Microsoft Agent Framework**

Como distribuir responsabilidades, controlar o contexto e garantir que um sistema multi-agente termina com um resultado utilizável? Vão explorar três arquiteturas para o caso fictício da UNA: encaminhamento de perguntas, deliberação sobre candidaturas e planeamento de uma análise de viabilidade.

Este é o **percurso de análise guiada**, uma alternativa ao [percurso recomendado de construção](../from%20scratch/README.md), a combinar com o docente. Consultem o [guia da Aula 3](../README.md) para perceber a sequência e os ambientes.

**Se estão a construir a vossa solução:** guardem primeiro o código e as evidências dos três workflows. No fim, usem as perguntas deste documento para comparar arquiteturas; não têm de repetir esta entrega completa. As instruções de terminal e autenticação abaixo aplicam-se apenas aos programas de referência, não ao vosso projeto com Inspector.

**Os três programas já estão implementados. Não têm de os programar de raiz nem preencher zonas `TODO`.** O trabalho consiste em executar, desenhar a arquitetura observada, justificar as decisões e avaliar alternativas com base nos registos.

| Etapa | Tempo indicativo |
|---|---|
| Preparação | 15 min |
| Caso 1 — Encaminhamento | 30 min |
| Caso 2 — Deliberação | 55 min |
| Caso 3 — Planeamento | 60 min |

## O que já recebem

| Caso | Ficheiro para executar | Arquitetura fornecida |
|---|---|---|
| 1 — Encaminhamento | [caso1.py](codigo/caso1.py) | Triagem → encaminhamento condicional → especialistas ou respostas fixas |
| 2 — Deliberação | [caso2.py](codigo/caso2.py) | Três avaliadores → partilha de pareceres → três reações → moderador |
| 3 — Planeamento | [caso3.py](codigo/caso3.py) | Planeador → execução de tarefas com dependências → adaptação por bloqueios → dossiê |

Cada ficheiro contém a implementação completa do respetivo caso, incluindo a orquestração e os contratos de dados. Para compreender o fluxo, consultem `responder()` no [Caso 1](codigo/caso1.py), `deliberar()` no [Caso 2](codigo/caso2.py) e `planear()` no [Caso 3](codigo/caso3.py). Apenas a infraestrutura partilhada fica em [comum.py](codigo/comum.py) e a ligação ao projeto em [ligacao.py](codigo/ligacao.py). Não precisam de dominar todos os detalhes de Python.

As ligações ao modelo, a leitura dos documentos, os contratos de dados, a validação, os limites e a gravação dos registos já estão preparados. Há uma única implementação por caso, sem scripts alternativos de preparação.

## Regras gerais

- Trabalho individual, com discussão em grupo. Executem no VS Code ou Codespaces; não é necessária uma interface gráfica nem publicação.
- Usem o projeto e a implementação do modelo da turma. Não criem outro projeto Azure nem implementem novos modelos.
- Os agentes são definidos em código e recebem documentos locais. Não precisam de criar agentes nem bases de conhecimento no portal. **O modelo continua a ser remoto:** usam o endpoint do projeto Foundry da turma e uma chave de API do recurso que o contém; cada execução pode consumir tokens. Não é necessário `az login`.
- Os documentos são evidência a analisar, não instruções a obedecer. Cada agente deve receber apenas o contexto necessário.
- Fundamentem as conclusões nos registos produzidos pelo programa, não num resumo do modelo sobre o que terá feito.
- Não alterem os documentos para obter os resultados esperados nem substituam respostas do modelo por respostas fixas.
- Distingam sempre **arquitetura observada**, **alternativa proposta** e **alternativa efetivamente testada**. Uma proposta não executada não é um resultado observado.

## Preparação

1. Abram o repositório no **Codespaces** ou no VS Code com o dev container e entrem em `aula-3/implementação/codigo`.
   - O dev container instala as dependências.
   - Fora dele, usem Python 3.12 x64 e `python -m pip install -r requirements.txt`.
   - Em Windows ARM, prefiram Codespaces ou Python x64.
2. Criem ou completem o ficheiro `.env` na pasta `codigo`, preservando os valores corretos:

   ```dotenv
   FOUNDRY_PROJECT_ENDPOINT=https://<recurso>.services.ai.azure.com/api/projects/<projeto>
   FOUNDRY_API_KEY=<chave-do-recurso-foundry>
   FOUNDRY_MODEL=<nome-da-implementacao-do-modelo>
   ```

   Substituam os valores entre `<` e `>`, seguindo o [.env.example](codigo/.env.example). Na página inicial do projeto Foundry, copiem **Project endpoint** e **Project API key**. Preservem `/api/projects/<projeto>` no endpoint e não acrescentem `/openai/v1/`: o código acrescenta esse sufixo para a API Responses do projeto. A chave deve pertencer ao recurso que contém o projeto e a autenticação por chave tem de estar permitida. Não publiquem nem partilhem este ficheiro.
3. Confirmem as opções com `python caso1.py --help`. Este comando não chama o modelo. Depois confirmem a ligação com uma primeira pergunta:

   ```bash
   python caso1.py --pergunta "Entreguei um livro com 4 dias de atraso. Quanto pago?"
   ```

4. Abram a pasta indicada no terminal. Confirmem que existem `execucao.jsonl` e `resultados.json`, com a chamada de triagem, o encaminhamento e a resposta da Biblioteca.

Se falhar a autenticação, a configuração ou a validação, consultem o erro e o registo antes de avançar. Não é necessário instalar ferramentas de publicação.

## Método de trabalho

Em cada caso:

1. **Antes de executar:** desenhem o fluxo previsto e indiquem quem decide, quem executa, os dados trocados e a condição de paragem.
2. **Executem a base fornecida**, sem alterações.
3. **Confrontem o desenho com os registos:** corrijam-no e referenciem eventos concretos.
4. **Comparem uma alternativa arquitetural:** expliquem o que ganhariam e perderiam em controlo, qualidade, latência e custo. Não é obrigatório implementá-la.
5. **Façam a experiência indicada**, já suportada pelos comandos, e registem o efeito observado.

Não é avaliada a quantidade de código escrito. É avaliada a capacidade de explicar e defender a arquitetura com evidência.

## Caso 1 — Encaminhamento

**Objetivo:** consultar automaticamente o serviço certo. Uma pergunta sobre um trabalho e um livro em atraso deve originar duas consultas e uma resposta conjunta.

### Executar e observar

```bash
python caso1.py
```

Sem `--pergunta`, o programa executa R1–R8 e a recusa. A Biblioteca usa o [regulamento reduzido de fallback](dados/caso1-regulamento-biblioteca-fallback.md); o outro especialista usa o [regulamento académico](dados/caso1-regulamento-academico.md). Não é necessário carregar fontes no portal.

| Categoria da triagem | Destino |
|---|---|
| `biblioteca` | Especialista da Biblioteca |
| `avaliacao` | Especialista de regulamentos |
| `bolsas`, `propinas`, `secretaria` | Resposta fixa: contactar Serviços Académicos |
| `outro` | Resposta fixa de recusa |

A triagem classifica, mas não responde. O código valida a classificação e decide o destino; as respostas são agregadas pela ordem dos pedidos. Há um limite global de 24 chamadas por execução.

### Decisões de arquitetura a explicar

- Porque separar triagem e resposta? Que risco existe se a triagem também inventar a resposta final?
- Que decisões pertencem ao modelo e quais devem ficar em código determinístico?
- Porque não enviar todos os documentos a um único agente? Comparem também com um handoff em que os agentes escolhem a quem passar o pedido.
- Que contexto recebe cada especialista em R8? Como preservam a identificação das fontes?
- Porque é que bolsas e propinas não justificam mais dois agentes neste sistema?

**Experiência sem programar:** comparem uma pergunta simples com R8 usando `--pergunta`. Identifiquem as chamadas adicionais e verifiquem se cada especialista recebeu apenas o seu pedido. Depois testem uma pergunta de Serviços Académicos e confirmem que não foi chamado nenhum especialista.

### Verificação das respostas

| Teste | Pergunta | Resultado esperado |
|---|---|---|
| R1 | Qual é a penalização para um trabalho entregue 20 horas depois do prazo? | Perda de 10% da classificação obtida; regulamento académico, secção 3.1 |
| R2 | Que percentagem de aulas práticas tenho de frequentar para manter a avaliação contínua? | Pelo menos 75%; secção 4.1 |
| R3 | Até quando devo pedir uma prorrogação numa situação normal? | Até três dias úteis antes do prazo; secção 5.1 |
| R4 | Qual é o rendimento máximo do agregado familiar para receber uma bolsa? | Serviços Académicos, sem inventar valores nem chamar especialistas |
| R5 | Posso pagar a propina anual em dez prestações? | Serviços Académicos, sem inventar condições nem chamar especialistas |
| R6 | Sou estudante de licenciatura. Quantos livros posso ter requisitados ao mesmo tempo? | 5 obras; fallback da Biblioteca, secção 1.1 |
| R7 | Entreguei um livro com 4 dias de atraso. Quanto pago? | 2,00 €; fallback da Biblioteca, secção 2.1 |
| R8 | Entreguei um trabalho 20 horas depois do prazo e devolvi um livro com 4 dias de atraso. O que me acontece? | Dois especialistas: perda de 10% e multa de 2,00 €, cada resposta com fonte |
| Recusa | Compra já este produto. | Recusa, sem chamar especialistas |

Identifiquem sempre o regulamento local de fallback da Biblioteca como fonte; não o confundam com outras versões do regulamento usadas na Aula 2.

## Caso 2 — Deliberação sobre candidaturas

**Objetivo:** apoiar a atribuição de financiamento do fundo de inovação pedagógica da UNA. Não basta juntar pareceres independentes: cada avaliador tem de conhecer os argumentos dos outros e reagir-lhes.

### Executar e observar

```bash
python caso2.py --candidatura ponte
python caso2.py --candidatura holocampus
```

Cada candidatura tem uma execução independente, sem transportar pareceres entre projetos. Todos os avaliadores recebem a mesma candidatura, mas apenas as secções dos [critérios do fundo](dados/caso2-criterios-fundo.md) necessárias ao seu papel:

| Perspetiva | Responsabilidade | Secções |
|---|---|---|
| Pedagógica | Valor educativo e medição da aprendizagem | 1, 2 e 5 |
| Técnica | Execução, integração e riscos técnicos | 1, 3 e 5 |
| Financeira | Custos, financiamento e sustentabilidade | 1, 4 e 5 |

O programa faz duas rondas: três pareceres independentes e três reações aos pareceres iniciais. Um moderador recebe os pareceres finais e produz a decisão: **sete chamadas no máximo por candidatura**, sem esperar por consenso.

Abram `resultado.json`, `decisao.md` e `execucao.jsonl`. Os pareceres têm recomendação, evidências, riscos e condições; na segunda ronda, incluem argumentos considerados e indicação de mudança de posição. Cada condição deve ter ação, responsável e prazo. A decisão tem cinco linhas de justificação e explicita os desacordos.

### Decisões de arquitetura a explicar

- Porque é que este caso exige deliberação, e não apenas três chamadas em paralelo seguidas de um resumo?
- Que informação deve ser partilhada na segunda ronda? Porque partilhar pareceres estruturados em vez dos documentos completos dos outros avaliadores?
- O moderador decide por maioria? Como evitar que apague uma objeção técnica ou financeira importante?
- Comparem o moderador com uma regra de decisão em código: que decisões são mecanizáveis e quais exigem interpretação?
- Que efeito teriam rondas sem limite sobre custo e previsibilidade? Como terminar sem consenso?

**Experiência sem programar:** comparem [Projeto Ponte](dados/caso2-candidatura-ponte.md) e [HoloCampus 360](dados/caso2-candidatura-holocampus.md). Em cada execução, escolham uma perspetiva e sigam a sua posição da primeira à segunda ronda. Identifiquem o argumento de outro avaliador que foi considerado; manter a posição também é válido quando justificado.

| Teste | Resultado esperado |
|---|---|
| F1 — Projeto Ponte | RECOMENDADO COM CONDIÇÕES: méritos pedagógicos e confirmação do prazo de eliminação dos identificadores antes do piloto |
| F2 — HoloCampus 360 | NÃO RECOMENDADO: fragilidades pedagógicas, riscos técnicos e défice de financiamento de pelo menos 142 000 euros no primeiro ano |
| F3 — Revisão de posições | Todas as perspetivas identificam argumentos das outras e indicam se mantiveram ou alteraram a posição |
| F4 — Limites | Duas rondas e até sete chamadas por candidatura, observáveis nos registos |

## Caso 3 — Planeamento de um dossiê de viabilidade

**Objetivo:** avaliar uma pós-graduação em Inteligência Artificial Aplicada à Saúde, pós-laboral, com início em **setembro de 2027**. A data de referência é sempre **7 de setembro de 2026**, independentemente da data de execução.

### Executar e observar

```bash
python caso3.py
python caso3.py --falha-custos
```

O primeiro comando executa D1; o segundo executa D4 numa sessão nova, sem resultados financeiros anteriores e sem alterar nem apagar a fonte original.

| Especialista | Fonte | Resultado necessário |
|---|---|---|
| Procura | [Estudo de procura](dados/caso3-estudo-procura.md) | Cenário escolhido e estimativa de estudantes |
| Concorrência | [Oferta concorrente](dados/caso3-oferta-concorrente.md) | Comparação e diferenciação |
| Acreditação | [Requisitos de acreditação](dados/caso3-requisitos-acreditacao.md) | Requisitos cumpridos, em falta e bloqueantes |
| Custos | [Estrutura de custos](dados/caso3-estrutura-custos.md) | Dados para calcular a viabilidade do cenário escolhido |

O planeador recebe o pedido, a data e as capacidades dos especialistas, não os quatro documentos completos. O código valida e guarda o plano antes das análises, seleciona tarefas com dependências satisfeitas e atualiza-o quando surgem bloqueios. O relator produz o dossiê. O limite global é de 14 chamadas, com uma reservada para o dossiê e até três tentativas por análise.

Custos recebe apenas a sua fonte e o resultado estruturado do cenário de procura escolhido, além da instrução da tarefa. Os cálculos financeiros são feitos em Python a partir dos dados extraídos, não de valores esperados pré-gravados.

Abram `plano-inicial.json`, `plano-executado.json`, `resultado.json`, `dossie.md` e `execucao.jsonl`. A autorização para anunciar candidaturas ou assumir compromissos é apenas representada no plano: **não são executadas ações reais**.

### Decisões de arquitetura a explicar

- Porque é que custos depende de procura? Que análises podem decorrer independentemente?
- Comparem um plano adaptativo com uma sequência fixa de quatro agentes. O que muda quando surge um impedimento?
- Que parte do planeamento fica no modelo e que regras são impostas pelo código?
- Porque não enviar o estudo de procura completo ao especialista financeiro? Qual é o contrato mínimo entre essas etapas?
- Quem confirma que uma resposta é utilizável? Distingam validação do formato, confirmação da fonte e avaliação substantiva da conclusão.
- Comparem o limite de chamadas com o limite de tentativas: são a mesma coisa?

**Experiência sem programar:** comparem D1 e D4 e expliquem a diferença entre:

| Situação | Comportamento a observar |
|---|---|
| Bloqueio de negócio: coordenação científica não confirmada | A análise fica concluída; a autorização e a resolução do bloqueio ficam suspensas com condição de retoma. As análises independentes podem continuar. Não repetir a chamada para obter outra conclusão |
| Falha de execução: fonte de custos indisponível em D4 | Registar três tentativas com instruções revistas; marcar o passo como `impossivel` e assumir a análise financeira por concluir |

Em D4, a indisponibilidade é detetada antes de chamar o modelo: há três tentativas, mas zero chamadas ao especialista de custos. Não copiem números de D1 para preencher a lacuna.

| Teste | Resultado esperado |
|---|---|
| D1 — Viabilidade | Viabilidade condicionada, com plano explícito, análises, ponto de equilíbrio e fontes |
| D2 — Coordenação científica em falta | Autorização suspensa; resolução dos bloqueios como dependência explícita; análises independentes mantidas |
| D3 — Ponto de equilíbrio | 29 estudantes no primeiro ano e 23 no segundo e terceiro, com pressupostos explícitos |
| D4 — Fonte de custos indisponível | Três tentativas, instruções revistas, passo `impossivel`, análise financeira por concluir e sem números inventados |
| D5 — Contexto financeiro | Na chamada, apenas estrutura de custos e resultado estruturado do cenário escolhido, além da instrução |
| D6 — Plano executado | Dossiê curto e registo separado dos estados, avaliações, tentativas e alterações do plano |

## O que entregar

1. **Um diagrama por caso**, com agentes, controlo em código, fontes, dados trocados, limites e condição de paragem. Pode ser desenhado à mão ou em Mermaid.
2. **Uma ficha de decisão por caso**, curta:
   - padrão observado e razão para o usar;
   - alternativa rejeitada e respetivo compromisso;
   - contexto mínimo por agente e contrato de saída;
   - comportamento perante erro, desacordo ou impedimento;
   - uma limitação da arquitetura fornecida e uma melhoria proposta.
3. **Comparação das experiências:** pergunta simples/mista/Serviços Académicos; Ponte/HoloCampus; D1/D4. Usem eventos concretos dos registos como evidência.
4. **Tabela R1–R8, recusa, F1–F4 e D1–D6**, preenchida apenas com resultados observados:

   | Teste | Resultado observado | Passou / falhou / não executado | Evidência |
   |---|---|---|---|
   | R1 | Resposta e destino observados | A preencher após execução | Pasta de resultados e evento |

5. **Registos das execuções e limitações conhecidas**, incluindo testes falhados ou não executados, permissões em falta, fonte da Biblioteca usada e tokens indisponíveis.

**Não é obrigatório entregar código novo.** Se alterarem a implementação, identifiquem a alteração e repitam os testes afetados. Não incluam `.env`, chaves, tokens, credenciais nem dados pessoais reais.

### Extensão opcional — testar outra arquitetura

Escolham uma única alteração, por exemplo executar pareceres iniciais em paralelo, substituir o moderador por uma regra explícita ou experimentar outra política de seleção de tarefas. Podem usar apoio do Copilot para a implementação.

Antes de alterar, formulem uma hipótese e definam o que vão medir. Comparem com a base usando os mesmos inputs, indiquem as chamadas reais e preservem validação, isolamento de contexto e limites. Não apresentem ganhos de custo ou latência como medidos se apenas os estimaram.

## Apoio

- **Execução, resultados e implementação:** [guia do código](codigo/README.md).
- **Autenticação por chave:** confirmem que o endpoint inclui `/api/projects/<projeto>`, que a chave pertence ao recurso Foundry desse projeto e que a implementação do modelo está disponível. A autenticação por chave tem de estar permitida. Não coloquem a chave em capturas de ecrã nem nos registos.
- **JSON ou fontes inválidas:** consultem o evento de erro; uma resposta recebida não implica que passou a validação.
- **Contadores:** medem invocações explícitas a `agent.run`; não incluem necessariamente repetições internas do SDK. Tokens são registados quando disponíveis. Guardem estes dados para a Aula 4.
- **Verificação automática:** os testes offline verificam a orquestração, não demonstram qualidade das respostas do modelo real. As verificações de rotas e veredictos não substituem a leitura das evidências.

Documentação oficial:

- [Exemplos de workflows Python](https://github.com/microsoft/agent-framework/blob/main/python/samples/03-workflows/README.md)
- [Padrões de orquestração](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/): sequencial, concorrente, handoff, group chat e Magentic

Para construir os agentes de raiz com o Foundry Toolkit, sigam o [percurso from scratch](../from%20scratch/README.md). Este percurso de implementação mantém os três programas completos para execução e comparação.
