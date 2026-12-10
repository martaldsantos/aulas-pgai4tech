"""Ligação ao projeto Foundry da turma por chave de API (Aula 3)."""
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().with_name(".env"))


def _variavel(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor:
        raise ValueError(f"Preencha {nome} no ficheiro .env da pasta codigo.")
    return valor


MODELO = _variavel("FOUNDRY_MODEL")


def agente_em_codigo(nome: str, instrucoes: str, modelo: str | None = None) -> Agent:
    """Usa o endpoint do projeto Foundry e a chave, sem autenticação CLI."""
    endpoint = _variavel("FOUNDRY_PROJECT_ENDPOINT").rstrip("/")
    url = urlsplit(endpoint)
    if (
        url.scheme != "https"
        or not url.hostname
        or url.username is not None
        or url.password is not None
        or re.fullmatch(r"/api/projects/[^/]+", url.path) is None
        or url.query
        or url.fragment
    ):
        raise ValueError(
            "FOUNDRY_PROJECT_ENDPOINT deve ser o endpoint HTTPS do projeto, "
            "por exemplo https://<recurso>.services.ai.azure.com/api/projects/<projeto>, "
            "sem /openai/v1/, parametros ou fragmentos."
        )
    chave = _variavel("FOUNDRY_API_KEY")
    cliente = OpenAIChatClient(
        base_url=f"{endpoint}/openai/v1/",
        api_key=chave,
        default_headers={"api-key": chave},
        model=modelo or MODELO,
    )
    return Agent(client=cliente, name=nome, instructions=instrucoes)
