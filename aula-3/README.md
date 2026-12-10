# Aula 3 — Arquitetura de sistemas multi-agente

Três casos da universidade fictícia UNA para aprender a distribuir responsabilidades, limitar contexto e controlar a execução: **encaminhamento**, **deliberação** e **planeamento**.

## Por onde começar

**O percurso recomendado começa em [from scratch](from%20scratch/README.md), a partir de um sample oficial, e termina com uma comparação crítica com a implementação de referência.** O objetivo não é escrever toda a infraestrutura de raiz: é construir e explicar as decisões de arquitetura, sem começar por copiar uma solução.

Antes de programar cada caso, desenhem o fluxo previsto: quem decide, que contexto recebe cada agente, que validações ficam em código e quando termina a execução.

| Etapa | O que fazer | Condição para avançar |
|---|---|---|
| 1 — Preparar | Seguir a preparação do [percurso de construção](from%20scratch/README.md#2-criar-e-executar-o-projeto-base) e executar o sample sem alterações | Conseguir observar e explicar as etapas no Agent Inspector |
| 2 — Construir o primeiro caso | Implementar entrada validada, triagem, encaminhamento e especialistas | Demonstrar pergunta simples, pergunta mista e encaminhamento fixo, com contexto e chamadas verificáveis |
| 3 — Aumentar a complexidade | Acrescentar deliberação em duas rondas e, depois, planeamento com dependências | Validar cada caso sem perder os testes anteriores |
| 4 — Guardar evidências | Concluir os testes e guardar código, diagramas, registos e limitações | Distinguir resultados observados de resultados esperados |
| 5 — Comparar | Só então consultar o [exercício de análise](implementação/exercicio-pratico.md) e o [código de referência](implementação/codigo/README.md) | Explicar diferenças de controlo, contexto, custo e comportamento perante falhas |

**Na primeira sessão, o marco recomendado é o Caso 1 de ponta a ponta**, não os três casos incompletos. Os Casos 2 e 3 são a continuação do mesmo projeto; a entrega completa do percurso de construção continua a incluir os três.

## Dois percursos, não duas tarefas acumuladas

| Percurso | Quando usar | Entrega |
|---|---|---|
| [Construção — from scratch](from%20scratch/README.md) | Percurso recomendado, com bases de Python e ambiente preparado | Projeto com três workflows, testes e evidências, conforme o respetivo enunciado |
| [Análise guiada — implementação](implementação/exercicio-pratico.md) | Alternativa acordada com o docente quando o objetivo é analisar arquitetura sem a programar | Diagramas, decisões e experiências sobre os programas fornecidos; não exige código novo |

Quem segue a construção usa a referência no fim para comparar, **não tem de repetir uma segunda entrega completa de análise guiada**. A referência é uma implementação possível, não um gabarito a reproduzir linha por linha.

## Preparar o ambiente certo

Os percursos partilham as fontes e os cenários, mas **não partilham a configuração de execução**.

| | Construção com sample | Implementação de referência |
|---|---|---|
| Ambiente | Ambiente próprio do projeto gerado; o sample indicado exige Python 3.13 | Python 3.12; dependências instaladas pelo dev container |
| Dependências | `pyproject.toml` e `uv.lock` do sample | `requirements.txt` da referência |
| Autenticação | `DefaultAzureCredential`; no percurso indicado, sessão Azure CLI autorizada | Chave de API em `.env` local |
| Execução e evidência | F5, servidor Responses e Agent Inspector, com registos da aplicação | Comandos no terminal e ficheiros de resultados |

O dev container do repositório prepara a referência, **não o novo projeto de construção**. O docente deve validar previamente Python, ferramentas, acesso e modelo com o sample indicado. Se houver um bloqueio, comuniquem-no; não mudem de autenticação nem criem recursos Azure para o contornar.

Ambos os percursos fazem chamadas a um **modelo remoto**, com possível consumo de tokens. Publicar como hosted agent é opcional e exige autorização.

## Materiais

- [Enunciado de construção e critérios de aceitação](from%20scratch/README.md).
- [Enunciado de análise guiada](implementação/exercicio-pratico.md).
- [Fontes dos três casos](implementação/dados): podem ser consultadas desde o início, mesmo estando dentro de `implementação`.
- [Guia técnico da referência](implementação/codigo/README.md): consultar no momento indicado pelo percurso.

Usem as fontes locais indicadas em cada caso. O regulamento reduzido da Biblioteca é a fonte comum deste exercício, mesmo para quem tem um agente da Aula 2. Não é necessário invocar esse agente remoto.
