"""Publica o workflow UNA como Hosted Agent a partir do código-fonte."""

import hashlib
import io
import os
import time
import zipfile
from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    CodeConfiguration,
    HostedAgentDefinition,
    ProtocolVersionRecord,
)
from azure.identity import ClientSecretCredential
from dotenv import load_dotenv

PASTA = Path(__file__).resolve().parent
NOME_AGENTE = "UnaGPT"


def variavel(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor:
        raise ValueError(f"Defina {nome} no ambiente ou no ficheiro .env de aula-3.")
    return valor


class PacoteCodigo(io.BytesIO):
    name = "apoio-una.zip"


def pacote_codigo() -> PacoteCodigo:
    pacote = PacoteCodigo()
    with zipfile.ZipFile(pacote, "w", zipfile.ZIP_DEFLATED) as ficheiro_zip:
        ficheiro_zip.write(PASTA / "workflow-una.py", "workflow-una.py")
        ficheiro_zip.write(PASTA / "requirements-una.txt", "requirements.txt")
        ficheiro_zip.write(
            PASTA / "dados" / "caso1-regulamento-academico.md",
            "dados/caso1-regulamento-academico.md",
        )
        ficheiro_zip.write(
            PASTA / "dados" / "caso1-regulamento-biblioteca-fallback.md",
            "dados/caso1-regulamento-biblioteca-fallback.md",
        )
    pacote.seek(0)
    return pacote


def aguardar_ativacao(projecto: AIProjectClient, versao: str, timeout: int = 1200) -> None:
    limite = time.monotonic() + timeout
    while time.monotonic() < limite:
        resultado = projecto.agents.get_version(agent_name=NOME_AGENTE, agent_version=versao)
        estado = resultado["status"]
        print(f"Estado: {estado}", flush=True)
        if estado == "active":
            return
        if estado == "failed":
            raise RuntimeError(f"A publicação falhou: {resultado.get('error')}")
        time.sleep(5)
    raise TimeoutError(
        f"A versão {versao} não ficou ativa em {timeout} segundos; consulte o estado no Foundry."
    )


def main() -> None:
    load_dotenv(PASTA / ".env")
    endpoint = variavel("FOUNDRY_PROJECT_ENDPOINT")
    modelo = os.environ.get("AZURE_AI_MODEL_DEPLOYMENT_NAME", "").strip()
    if not modelo:
        modelo = variavel("FOUNDRY_MODEL")

    with ClientSecretCredential(
        tenant_id=variavel("AZURE_TENANT_ID"),
        client_id=variavel("AZURE_CLIENT_ID"),
        client_secret=variavel("AZURE_CLIENT_SECRET"),
    ) as credencial, AIProjectClient(endpoint=endpoint, credential=credencial) as projecto:
        codigo = pacote_codigo()
        versao = projecto.agents.create_version_from_code(
            agent_name=NOME_AGENTE,
            definition=HostedAgentDefinition(
                cpu="1",
                memory="2Gi",
                code_configuration=CodeConfiguration(
                    runtime="python_3_13",
                    entry_point=["python", "workflow-una.py"],
                    dependency_resolution="remote_build",
                ),
                protocol_versions=[ProtocolVersionRecord(protocol="responses", version="2.0.0")],
                environment_variables={
                    "AZURE_AI_MODEL_DEPLOYMENT_NAME": modelo,
                    "PYTHONNOUSERSITE": "1",
                },
            ),
            code=codigo,
            code_zip_sha256=hashlib.sha256(codigo.getvalue()).hexdigest(),
            description="UnaGPT: encaminhamento condicional de perguntas académicas da UNA.",
        )
        print(f"Agente: {NOME_AGENTE}; versão: {versao.version}", flush=True)
        aguardar_ativacao(projecto, versao.version)
        print("Hosted Agent ativo. Teste-o no Agent Playground do projeto Foundry.")


if __name__ == "__main__":
    main()
