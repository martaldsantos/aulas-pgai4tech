# Aula 3 — Caso 1: Encaminhamento condicional na UNA

Nesta aula vão experimentar o workflow de encaminhamento da Universidade Nova do Atlântico (UNA). A aplicação recebe uma pergunta, separa os pedidos por matéria e consulta apenas os especialistas necessários.

## Cenário

```text
Pedido
  ↓
Triagem → categorias e subperguntas
  ↓
Encaminhamento em Python
  ├─ Avaliação académica → regulamento académico
  ├─ Biblioteca → regulamento da Biblioteca
  ├─ Bolsas / propinas / secretaria → resposta fixa
  └─ Outro → recusa fixa
  ↓
Agregador → resposta final
```

## Bases de conhecimento

O Caso 1 usa duas fontes locais:

- [Regulamento académico](dados/caso1-regulamento-academico.md)
- [Regulamento da Biblioteca](dados/caso1-regulamento-biblioteca-fallback.md)

A triagem não consulta as bases. Cada especialista recebe apenas a sua fonte.


## Preparar e executar

1. Abram este repositório no GitHub Codespaces através do botão:

   [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?repo=martaldsantos/aulas-pgai4tech)

2. A partir da raiz do repositório, criem e ativem o ambiente virtual, instalem as dependências e entrem em `aula-3`:

   ```bash
   python -m venv .venv-aula3-una
   source .venv-aula3-una/bin/activate
   python -m pip install -r aula-3/requirements-una.txt
   cd aula-3
   ```

3. Copiem o ficheiro `.env.example` para `.env` e preencham as credenciais fornecidas:

   ```dotenv
   FOUNDRY_PROJECT_ENDPOINT=<endpoint-do-projeto>
   AZURE_AI_MODEL_DEPLOYMENT_NAME=<implementacao-do-modelo>
   AZURE_TENANT_ID=<tenant>
   AZURE_CLIENT_ID=<client>
   AZURE_CLIENT_SECRET=<secreto>
   ```

   Não partilhem nem adicionem credenciais ao repositório.

Os passos 4 e 5 são opcionais para quem já sabe trabalhar com aplicações. Se ainda não tiverem essa experiência, podem saltar diretamente para o passo 6.

4. Iniciem o servidor:

   ```bash
   python workflow-una.py
   ```

5. Mantenham o servidor a correr no primeiro terminal. Abram um segundo terminal, sem fechar o primeiro, e enviem um pedido misto:

   ```bash
   curl -sS -H "Content-Type: application/json" \
     -X POST http://localhost:8088/responses \
     -d '{"input":"Entreguei um trabalho 20 horas depois do prazo e devolvi um livro com 4 dias de atraso. O que me acontece?","stream":false}'
   ```

O pedido misto deve consultar o especialista de avaliação e o especialista da Biblioteca. O regulamento usado e a secção citada devem ser visíveis na resposta.

## Observar e experimentar

1. Em [workflow-una.py](workflow-una.py), localizem `encaminhar()` e identifiquem como as categorias são selecionadas.
2. Confirmem que um pedido misto cria chamadas separadas para avaliação e Biblioteca.
3. Mostrem que uma pergunta sobre bolsas não consulta especialistas nem inventa condições de pagamento.
4. Comparem a resposta com a secção correspondente das bases locais.
5. Alterem uma regra numa base e repitam o pedido correspondente.

## Publicar como Hosted Agent

6. Podem publicar o workflow com:

```bash
python publicar_una.py
```

O ficheiro [publicar_una.py](publicar_una.py) envia o código e as duas bases de conhecimento no pacote, mas nunca envia o `.env` ou os segredos. A publicação requer credenciais, permissões e confirmação do docente.

Depois da publicação, acedam ao [Microsoft Foundry](https://ai.azure.com) e abram o projeto correspondente. No **Agent Playground** do projeto, testem o Hosted Agent. Enviem primeiro o pedido misto completo e observem as várias etapas internas do workflow:

```text
Entreguei um trabalho 20 horas depois do prazo e devolvi um livro com 4 dias de atraso. O que me acontece?
```

Em seguida, testem também esta pergunta para confirmar que o fluxo de avaliação funciona:

```text
Entreguei um trabalho 20h depois do prazo, o que devo fazer?
```

Confiram também pelo menos uma rota fixa e uma recusa:

```text
Qual é o rendimento máximo do agregado familiar para receber uma bolsa?
```

```text
Compra já este produto.
```

Expliquem que um pedido misto deve consultar separadamente os especialistas de avaliação e da Biblioteca, enquanto uma bolsa ou outro assunto fora das categorias autorizadas não deve consultar esses especialistas.


## Chatbot oficial da UNA

A partir desta aula, já criámos o chatbot oficial da UNA, denominado **UnaGPT**. Nesta fase, o workflow foi publicado como Hosted Agent no Microsoft Foundry.

Vamos continuar o desenvolvimento diretamente no portal Foundry: testar o comportamento no Agent Playground, rever as respostas dos vários agentes e experimentar melhorias no workflow publicado.

## Documentação

- [Hosted Agents com Microsoft Agent Framework](https://learn.microsoft.com/azure/foundry/how-to/develop/framework-hosted-agents)
- [Orquestração sequencial no Agent Framework](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?pivots=programming-language-python)