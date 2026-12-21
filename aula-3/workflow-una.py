"""Caso 1 da UNA: encaminhamento condicional de perguntas académicas."""

import json
import os
from pathlib import Path

from agent_framework import Agent, AgentExecutor, WorkflowBuilder
from agent_framework.foundry import (
    FoundryChatClient,
    InvalidHostedRequest,
    ResponsesRequest,
    ResponsesWorkflowHostServer,
    WorkflowTurn,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

PASTA = Path(__file__).resolve().parent
load_dotenv(PASTA / ".env")


def ler_base(nome: str) -> str:
    return (PASTA / "dados" / nome).read_text(encoding="utf-8")


def extrair_pergunta(texto: str) -> str:
    texto = texto.strip()
    if texto.startswith("{"):
        try:
            dados = json.loads(texto)
            pergunta = dados.get("pergunta")
            if isinstance(pergunta, str) and pergunta.strip():
                return pergunta.strip()
        except json.JSONDecodeError:
            pass
    return texto


def encaminhar(pergunta: str) -> list[str]:
    texto = pergunta.lower()
    categorias: list[str] = []

    palavras_avaliacao = (
        "trabalho", "prazo", "entreg", "atras", "prorroga", "prorrogação",
        "frequência", "frequencia", "falta", "aulas práticas", "avaliação contínua",
    )
    palavras_biblioteca = (
        "livro", "livros", "biblioteca", "requisit", "devolv", "obra", "obras",
    )
    palavras_bolsas = ("bolsa", "bolsas", "rendimento")
    palavras_propinas = ("propina", "propinas", "pagamento", "prestação", "prestacoes")
    palavras_secretaria = ("matrícula", "matricula", "inscrição", "inscricao", "certificado")

    if any(palavra in texto for palavra in palavras_avaliacao):
        categorias.append("avaliacao")
    if any(palavra in texto for palavra in palavras_biblioteca):
        categorias.append("biblioteca")
    if any(palavra in texto for palavra in palavras_bolsas):
        categorias.append("bolsas")
    if any(palavra in texto for palavra in palavras_propinas):
        categorias.append("propinas")
    if any(palavra in texto for palavra in palavras_secretaria):
        categorias.append("secretaria")
    if not categorias:
        categorias.append("outro")

    return categorias


def criar_workflow(request: ResponsesRequest):
    endpoint = os.environ.get("FOUNDRY_PROJECT_ENDPOINT", "").strip()
    if not endpoint:
        raise ValueError("Defina FOUNDRY_PROJECT_ENDPOINT no ambiente ou no ficheiro .env.")

    modelo = (
        os.environ.get("AZURE_AI_MODEL_DEPLOYMENT_NAME", "").strip()
        or os.environ.get("FOUNDRY_MODEL", "").strip()
    )
    if not modelo:
        raise ValueError(
            "Defina AZURE_AI_MODEL_DEPLOYMENT_NAME ou FOUNDRY_MODEL "
            "com o nome da implementação do modelo."
        )

    cliente = FoundryChatClient(
        project_endpoint=endpoint,
        model=modelo,
        credential=DefaultAzureCredential(),
    )

    pergunta = extrair_pergunta(request.get_input_text())
    categorias = encaminhar(pergunta)

    triagem = Agent(
        client=cliente,
        name="Triagem",
        instructions=(
            "Decompoe a pergunta numa lista de pedidos separados. "
            "Classifica cada pedido apenas com uma destas categorias: avaliacao, biblioteca, "
            "bolsas, propinas, secretaria ou outro. Usa factos presentes na pergunta e não inventes. "
            "Devolve uma síntese curta de cada subpedido e indica a categoria em código. "
            "Não respondas à pergunta e não consultes regulamentação. Escreve em português europeu."
        ),
    )
    triagem_executor = AgentExecutor(triagem, id="triagem", context_mode="last_agent")

    executores = [triagem_executor]
    anterior = triagem_executor

    if "avaliacao" in categorias:
        regulamento = ler_base("caso1-regulamento-academico.md")
        avaliacao = Agent(
            client=cliente,
            name="Especialista em avaliação",
            instructions=(
                "Responde apenas à subpergunta académica usando exclusivamente este regulamento:\n"
                f"{regulamento}\n"
                "Usa a secção indicada no regulamento. Declara claramente quando o documento não permite "
                "confirmar a pergunta. Não inventes exceções ou prazos adicionais."
            ),
        )
        avaliacao_executor = AgentExecutor(avaliacao, id="avaliacao", context_mode="last_agent")
        executores.append(avaliacao_executor)

    if "biblioteca" in categorias:
        regulamento = ler_base("caso1-regulamento-biblioteca-fallback.md")
        biblioteca = Agent(
            client=cliente,
            name="Especialista da Biblioteca",
            instructions=(
                "Responde apenas à subpergunta da Biblioteca usando exclusivamente esta fonte:\n"
                f"{regulamento}\n"
                "Cita o documento e a secção efetivamente usada. Declara lacunas em vez de supor regras."
            ),
        )
        biblioteca_executor = AgentExecutor(biblioteca, id="biblioteca", context_mode="last_agent")
        executores.append(biblioteca_executor)

    fixed_categories = [categoria for categoria in categorias if categoria in {"bolsas", "propinas", "secretaria"}]
    if fixed_categories:
        fixed_resposta = Agent(
            client=cliente,
            name="Resposta fixa de Serviços Académicos",
            instructions=(
                "Responde de forma curta: para bolsas, propinas ou assuntos da secretaria, direcione o "
                "estudante para confirmar os detalhes com os Serviços Académicos da UNA. Não inventes "
                "valores, prazos, requisitos, contactos, documentos ou prestações. Escreve em português europeu."
            ),
        )
        fixed_executor = AgentExecutor(fixed_resposta, id="servicos-academicos", context_mode="last_agent")
        executores.append(fixed_executor)

    if categorias == ["outro"]:
        recusa = Agent(
            client=cliente,
            name="Resposta fixa",
            instructions=(
                "Devolve apenas esta recusa em português europeu: Não posso ajudar com esse assunto. "
                "Este serviço responde apenas a perguntas académicas, da Biblioteca, de bolsas, de propinas "
                "ou da secretaria da UNA."
            ),
        )
        recusa_executor = AgentExecutor(recusa, id="recusa", context_mode="last_agent")
        executores.append(recusa_executor)

    revisor = Agent(
        client=cliente,
        name="Agregador",
        instructions=(
            "Agrega pela ordem original da pergunta as respostas recebidas. Mantém fontes e secções separadas. "
            "Remove repetições e devolve apenas a resposta final ao estudante, em português europeu. "
            "Não juntes informação de um especialista noutra matéria. Não acrescentes factos não sustentados."
        ),
    )
    revisor_executor = AgentExecutor(revisor, id="agregador", context_mode="last_agent")

    construtor = WorkflowBuilder(
        name="caso1-encaminhamento-una",
        start_executor=triagem_executor,
        output_executors=[revisor_executor],
    )

    for executor in executores[1:]:
        construtor.add_edge(anterior, executor)
        anterior = executor

    if anterior is triagem_executor:
        construtor.add_edge(triagem_executor, revisor_executor)
    else:
        construtor.add_edge(anterior, revisor_executor)

    return construtor.build()


def interpretar_pedido(request: ResponsesRequest) -> WorkflowTurn[str]:
    texto = request.get_input_text().strip()
    if not texto:
        raise InvalidHostedRequest("O pedido deve conter texto.")
    return WorkflowTurn(input=texto)


def main() -> None:
    servidor = ResponsesWorkflowHostServer(
        workflow=criar_workflow,
        parse_input=interpretar_pedido,
    )
    servidor.run()


if __name__ == "__main__":
    main()
