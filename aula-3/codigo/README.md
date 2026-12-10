# Código de partida — Aula 3

| Ficheiro | Para que serve |
|---|---|
| `requirements.txt` | Dependências (instalem também a DevUI com `pip install agent-framework-devui --pre`) |
| `.env.example` | Modelo do ficheiro `.env` com o endpoint, o modelo, o vosso nome e as versões dos agentes |
| `ligacao.py` | Liga-se ao projeto da turma: `agente_do_portal()` e `agente_em_codigo()` |
| `verificar.py` | Verificação da preparação: fala com o vosso biblioteca-\<nome\> e com um agente em código |
| `caso1_inicio.py` | Ponto de partida do Caso 1: os três agentes e a triagem com JSON validado |

```bash
cd aula-3/codigo
pip install -U -r requirements.txt
pip install agent-framework-devui --pre
cp .env.example .env   # e preencham os valores
az login
python verificar.py
```

> [!WARNING]
> Nunca façam commit do ficheiro `.env`. O `.gitignore` do repositório já o exclui.
