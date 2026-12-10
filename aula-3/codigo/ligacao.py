"""Ligação ao projeto da turma no Microsoft Foundry (Aula 3).

Dois tipos de agente:
- agente_do_portal(): liga-se, pelo nome e pela versão, a um agente criado no portal.
  O modelo, as instruções e as ferramentas ficam no Foundry e o código não os muda.
- agente_em_codigo(): declara um agente em código sobre uma implementação de modelo do projeto.
"""
import os

from agent_framework import Agent
from agent_framework.foundry import FoundryAgent, FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()  # o Agent Framework não lê o ficheiro .env sozinho

ENDPOINT = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
MODELO = os.environ["FOUNDRY_MODEL"]
ALUNO = os.environ["ALUNO"]

_credencial = AzureCliCredential()  # usa a sessão aberta com `az login`


def agente_do_portal(nome: str, versao: str) -> FoundryAgent:
    """Liga-se a um agente que já existe no portal do Foundry."""
    return FoundryAgent(
        project_endpoint=ENDPOINT,
        agent_name=nome,
        agent_version=versao,
        credential=_credencial,
    )


def agente_em_codigo(nome: str, instrucoes: str, modelo: str | None = None) -> Agent:
    """Declara um agente em código. Por omissão usa o modelo do ficheiro .env."""
    cliente = FoundryChatClient(
        project_endpoint=ENDPOINT,
        model=modelo or MODELO,
        credential=_credencial,
    )
    return Agent(client=cliente, name=nome, instructions=instrucoes)
