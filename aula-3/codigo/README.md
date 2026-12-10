# Código de partida — Aula 3

| Ficheiro | Para que serve |
|---|---|
| `requirements.txt` | Versões fixadas das dependências, incluindo a DevUI |
| `.env.example` | Modelo do ficheiro `.env` com o endpoint, o modelo, o vosso nome e as versões dos agentes |
| `ligacao.py` | Liga-se ao projeto da turma: `agente_do_portal()` e `agente_em_codigo()` |
| `verificar.py` | Verificação da preparação: fala com o vosso biblioteca-\<nome\> e com um agente em código |
| `devui_preparacao.py` | Abre o vosso agente da Biblioteca na DevUI para confirmar a interface |
| `caso1_inicio.py` | Ponto de partida do Caso 1: os três agentes e a triagem com JSON validado |

No **GitHub Codespaces**, o [dev container](../../.devcontainer/devcontainer.json) instala automaticamente as dependências e o Azure CLI. Sigam as [instruções de arranque](../../README.md#opção-recomendada-github-codespaces): preparem o `.env`, executem `az login --use-device-code` e depois `python verificar.py`.

Para uma instalação local:

```bash
cd aula-3/codigo
python -m pip install -r requirements.txt
cp .env.example .env   # e preencham os valores
az login
python verificar.py
```

As dependências diretas estão fixadas em `requirements.txt` e foram instaladas e verificadas com Python 3.12 x64. Usem essa versão e arquitetura para manter o ambiente consistente. Em Windows ARM, prefiram Codespaces ou Python x64: algumas dependências podem tentar compilar extensões nativas se não houver uma wheel compatível. Não instalem a DevUI separadamente: já está incluída.

> [!WARNING]
> Nunca façam commit do ficheiro `.env`. O `.gitignore` do repositório já o exclui.

## Confirmar a DevUI

Depois de `python verificar.py` passar, iniciem a interface de teste:

```bash
python devui_preparacao.py
```

Abram `http://localhost:8080` (no Codespaces, usem o separador **Ports**) e testem uma pergunta da Biblioteca, por exemplo R6 ou R7. Para abrir o vosso próprio workflow depois de o construírem, usem a mesma API no respetivo ficheiro:

```python
from agent_framework.devui import serve

serve(entities=[workflow], auto_open=True)
```

A DevUI mostra os eventos e a progressão dos executores do workflow. Para confirmar o conteúdo das fontes, as rondas e as chamadas ao modelo, consultem também o Agent Inspector/trace do Foundry; os tokens podem não estar disponíveis na vista da DevUI.

## Se não tiverem o agente da Biblioteca da Aula 2

Usem o [regulamento de fallback](../dados/caso1-regulamento-biblioteca-fallback.md). Criem no projeto da turma uma base de conhecimento só com esse ficheiro e um agente chamado `biblioteca-<vosso-nome>` ligado a essa base. Nas instruções do agente, limitem as respostas a empréstimos e multas, exijam a secção e o nome do documento e mandem encaminhar outros assuntos para os Serviços Académicos. Quando a ingestão terminar, guardem a versão criada em `BIBLIOTECA_VERSAO` no `.env` e executem `python verificar.py`.

Este fallback contém apenas as regras necessárias para os testes R6 e R7; não substitui nem altera o agente e os materiais completos da Aula 2.
