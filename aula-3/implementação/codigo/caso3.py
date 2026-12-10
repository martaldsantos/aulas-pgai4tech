"""Caso 3: plano adaptativo, fontes limitadas e falha financeira controlada."""

import argparse
import asyncio
import math
from pathlib import Path
from typing import Literal

from pydantic import Field

from comum import Citacao, Estrutura, Motor, ler, mostrar_destino, validar_fontes

Especialista = Literal["procura", "concorrencia", "acreditacao", "custos", "direcao"]
Estado = Literal["pendente", "concluido", "suspenso", "impossivel"]
FONTES = {
    "procura": "caso3-estudo-procura.md",
    "concorrencia": "caso3-oferta-concorrente.md",
    "acreditacao": "caso3-requisitos-acreditacao.md",
    "custos": "caso3-estrutura-custos.md",
}
PEDIDO = (
    "Avaliar a viabilidade de uma pos-graduacao em Inteligencia Artificial Aplicada "
    "a Saude, pos-laboral, com inicio em setembro de 2027."
)
DATA = "2026-09-07"


class Passo(Estrutura):
    id: str = Field(min_length=1)
    objetivo: str = Field(min_length=1)
    especialista: Especialista
    dependencias: list[str]
    estado: Estado = "pendente"
    condicao_retoma: str = ""


class Plano(Estrutura):
    passos: list[Passo] = Field(min_length=5, max_length=5)


class Cenario(Estrutura):
    nome: str = Field(min_length=1)
    estudantes: list[int] = Field(min_length=3, max_length=3)
    pressupostos: list[str] = Field(min_length=1)


class Custos(Estrutura):
    propina: float = Field(gt=0)
    variavel_por_estudante: float = Field(ge=0)
    fixos: list[float] = Field(min_length=3, max_length=3)
    capacidade: int = Field(gt=0)


class Bloqueio(Estrutura):
    motivo: str = Field(min_length=1)
    impede: list[
        Literal["submissao", "abertura_candidaturas", "compromissos_permanentes"]
    ] = Field(min_length=1)
    condicao_retoma: str = Field(min_length=1)


class Analise(Estrutura):
    estado: Literal["concluido", "falhou"]
    conclusoes: list[str] = Field(min_length=1)
    fontes: list[Citacao]
    pressupostos: list[str]
    bloqueios: list[Bloqueio]
    cenario: Cenario | None = None
    custos: Custos | None = None


class Dossie(Estrutura):
    viabilidade: Literal["viavel", "condicionada", "nao_viavel", "por_concluir"]
    justificacao: str = Field(min_length=1)
    condicoes: list[str]
    por_concluir: list[str]


def validar_plano(plano: Plano) -> None:
    passos = plano.passos
    ids = {p.id for p in passos}
    if len(ids) != len(passos):
        raise ValueError("O plano tem identificadores repetidos.")
    if sorted(p.especialista for p in passos) != sorted([*FONTES, "direcao"]):
        raise ValueError("O plano deve ter quatro analises e um marco de decisao da direcao.")
    for passo in passos:
        if passo.estado != "pendente" or passo.id in passo.dependencias:
            raise ValueError("Estado inicial ou dependencia do proprio passo invalida.")
        if not set(passo.dependencias) <= ids:
            raise ValueError("O plano refere passos inexistentes.")
    resolvidos: set[str] = set()
    while True:
        novos = {p.id for p in passos if set(p.dependencias) <= resolvidos} - resolvidos
        if not novos:
            break
        resolvidos.update(novos)
    if resolvidos != ids:
        raise ValueError("O plano contem um ciclo de dependencias.")
    procura = next(p for p in passos if p.especialista == "procura")
    custos = next(p for p in passos if p.especialista == "custos")
    direcao = next(p for p in passos if p.especialista == "direcao")
    if procura.id not in custos.dependencias:
        raise ValueError("A analise financeira deve depender da procura.")
    analises = {p.id for p in passos if p.especialista != "direcao"}
    if not analises <= set(direcao.dependencias):
        raise ValueError("A decisao final deve depender das quatro analises.")


def calcular(custos: Custos, cenario: Cenario) -> dict[str, object]:
    margem = custos.propina - custos.variavel_por_estudante
    if margem <= 0 or any(valor < 0 for valor in custos.fixos):
        raise ValueError("Margem nao positiva ou custos fixos negativos.")
    if any(n < 0 for n in cenario.estudantes):
        raise ValueError("O cenario contem numeros negativos de estudantes.")
    estudantes = [min(n, custos.capacidade) for n in cenario.estudantes]
    resultados = [round(n * margem - fixo, 2) for n, fixo in zip(estudantes, custos.fixos)]
    return {
        "cenario": cenario.model_dump(),
        "estudantes_limitados_a_capacidade": estudantes,
        "margem_por_estudante": margem,
        "ponto_equilibrio": [math.ceil(fixo / margem) for fixo in custos.fixos],
        "resultados_anuais": resultados,
        "resultado_acumulado": round(sum(resultados), 2),
        "pressupostos_custos": custos.model_dump(),
    }


def aplicar_bloqueios(
    motor: Motor, passos: list[Passo], analise: Analise, origem: str
) -> None:
    if not analise.bloqueios:
        return
    direcao = next(p for p in passos if p.especialista == "direcao")
    condicoes = "; ".join(b.condicao_retoma for b in analise.bloqueios)
    identificador = f"resolver-{origem}"
    passos.append(
        Passo(
            id=identificador,
            objetivo="Resolver bloqueios antes de autorizar submissao, abertura ou compromissos.",
            especialista="direcao",
            dependencias=[origem],
            estado="suspenso",
            condicao_retoma=condicoes,
        )
    )
    direcao.dependencias.append(identificador)
    direcao.estado = "suspenso"
    direcao.condicao_retoma = condicoes
    motor.registar(
        "replaneamento",
        motivo=[b.model_dump() for b in analise.bloqueios],
        alteracao="Acrescentada resolucao de bloqueios; autorizacao suspensa.",
        continuam="Analises independentes que tenham as dependencias satisfeitas.",
        plano=[p.model_dump() for p in passos],
    )


async def analisar(
    motor: Motor,
    passo: Passo,
    resultados: dict[str, Analise],
    falha_custos: bool,
) -> tuple[Analise | None, dict[str, object] | None]:
    nome_fonte = FONTES[passo.especialista]
    erro_anterior = ""
    for tentativa in range(1, 4):
        instrucao = (
            f"Es especialista em {passo.especialista}. Cumpre o objetivo do passo usando "
            "apenas as fontes e os resultados recebidos. Indica fontes com trechos exatos. "
            "Um bloqueio de negocio nao e uma execucao falhada: usa estado concluido "
            "e descreve o que impede e a condicao de retoma. So usa falhou se nao conseguires "
            "realizar a analise com os dados disponiveis. "
            "Para procura, seleciona um cenario explicitamente presente no estudo e "
            "preenche cenario com tres anos e pressupostos. "
            "Para custos, extrai propina, custo variavel, custos fixos dos tres anos e "
            "capacidade no campo custos; os calculos finais serao feitos pelo codigo. "
            "Para as restantes especialidades, cenario e custos devem ser null."
        )
        if erro_anterior:
            instrucao += (
                f"\nTentativa {tentativa} de 3. Tentativa anterior falhou: {erro_anterior}. "
                "Verifica a disponibilidade da fonte e corrige concretamente a falha "
                "antes de concluir. Nao substituas a fonte por memoria ou estimativas."
            )
        if tentativa == 3:
            instrucao += (
                " Ultima tentativa: verifica cada campo contra a fonte original; "
                "se faltar evidencia indispensavel, declara falhou e identifica a lacuna."
            )
        motor.registar(
            "tentativa",
            passo=passo.id,
            numero=tentativa,
            instrucao=instrucao,
            fonte=nome_fonte,
        )
        try:
            if falha_custos and passo.especialista == "custos":
                raise FileNotFoundError("Fonte de custos indisponivel por simulacao D4.")
            if motor.chamadas >= motor.limite - 1:
                raise ValueError("Orcamento esgotado; a ultima chamada esta reservada ao dossie.")
            documentos = {nome_fonte: ler(nome_fonte)}
            contexto: dict[str, object] = {
                "pedido": PEDIDO,
                "data_referencia": DATA,
                "objetivo": passo.objetivo,
                "documentos": documentos,
            }
            if passo.especialista == "custos":
                procura = resultados.get("procura")
                if procura is None or procura.cenario is None:
                    raise ValueError("Falta o resultado estruturado do cenario de procura.")
                contexto["cenario_procura"] = procura.cenario.model_dump()
            resposta = await motor.json(passo.especialista, instrucao, contexto, Analise)
            if resposta.estado == "falhou":
                raise ValueError("; ".join(resposta.conclusoes))
            validar_fontes(resposta.fontes, documentos)
            financeiro = None
            if passo.especialista == "procura":
                if resposta.cenario is None or any(n < 0 for n in resposta.cenario.estudantes):
                    raise ValueError("Falta um cenario valido com os tres anos.")
            if passo.especialista == "custos":
                if resposta.custos is None:
                    raise ValueError("Faltam os valores financeiros estruturados.")
                cenario = resultados["procura"].cenario
                if cenario is None:
                    raise ValueError("Cenario de procura em falta.")
                financeiro = calcular(resposta.custos, cenario)
            motor.registar("avaliacao", passo=passo.id, tentativa=tentativa, aceite=True)
            return resposta, financeiro
        except (ValueError, FileNotFoundError) as erro:
            erro_anterior = str(erro)
            motor.registar(
                "avaliacao", passo=passo.id, tentativa=tentativa, aceite=False, motivo=erro_anterior
            )
    passo.estado = "impossivel"
    motor.registar("passo_impossivel", passo=passo.id, motivo=erro_anterior)
    return None, None


async def planear(motor: Motor, falha_custos: bool = False) -> dict[str, object]:
    plano = await motor.json(
        "planeador",
        "Cria um plano para o pedido com exatamente cinco passos pendentes: uma analise "
        "por especialista e um marco de autorizacao da direcao, sem executar acoes externas. "
        "Especialistas: procura estima cenarios; concorrencia compara ofertas; acreditacao "
        "verifica requisitos e impedimentos; custos calcula sustentabilidade. "
        "Custos depende da procura; direcao depende das quatro analises. "
        "Escolhe a ordem e as restantes dependencias segundo o pedido. "
        "O plano sera atualizado pelo codigo perante bloqueios ou falhas.",
        {"pedido": PEDIDO, "data_referencia": DATA},
        Plano,
    )
    validar_plano(plano)
    passos = plano.passos
    inicial = [p.model_dump() for p in passos]
    motor.guardar("plano-inicial.json", inicial)
    resultados: dict[str, Analise] = {}
    financeiro: dict[str, object] | None = None
    while True:
        estados = {p.id: p.estado for p in passos}
        passo = next(
            (
                p for p in passos
                if p.estado == "pendente"
                and all(estados[d] == "concluido" for d in p.dependencias)
            ),
            None,
        )
        if passo is None:
            break
        if passo.especialista == "direcao":
            passo.estado = "concluido"
            motor.registar("marco_avaliado", passo=passo.id, acao_externa=False)
        else:
            resposta, calculo = await analisar(motor, passo, resultados, falha_custos)
            if resposta is not None:
                passo.estado = "concluido"
                resultados[passo.especialista] = resposta
                if calculo is not None:
                    financeiro = calculo
                aplicar_bloqueios(motor, passos, resposta, passo.id)
        motor.guardar("plano-executado.json", [p.model_dump() for p in passos])
    for passo in passos:
        if passo.estado == "pendente":
            passo.estado = "suspenso"
            passo.condicao_retoma = "Resolver as dependencias por concluir: " + ", ".join(
                passo.dependencias
            )
    motor.guardar("plano-executado.json", [p.model_dump() for p in passos])
    dossie = await motor.json(
        "relator",
        "Redige a conclusao de um dossie curto de viabilidade em portugues europeu. "
        "Usa exclusivamente os resultados recebidos; nao inventes valores financeiros. "
        "Se houver passos impossiveis, usa por_concluir e enumera as lacunas. "
        "Se houver bloqueios de negocio sem falhas de execucao, a viabilidade e condicionada "
        "ou nao_viavel, nunca viavel. Explicita que nao se podem anunciar candidaturas "
        "nem assumir compromissos permanentes enquanto subsistirem esses impedimentos. "
        "O conjunto justificacao e condicoes deve ter cerca de 250 a 350 palavras; "
        "as analises e os numeros serao acrescentados pelo programa.",
        {
            "pedido": PEDIDO,
            "data_referencia": DATA,
            "resultados": {nome: r.model_dump() for nome, r in resultados.items()},
            "financeiro": financeiro,
            "plano_executado": [p.model_dump() for p in passos],
        },
        Dossie,
    )
    impossiveis = [p.id for p in passos if p.estado == "impossivel"]
    bloqueios = [b for r in resultados.values() for b in r.bloqueios]
    if impossiveis and (dossie.viabilidade != "por_concluir" or not dossie.por_concluir):
        raise ValueError("O dossie ocultou analises impossiveis.")
    if bloqueios and dossie.viabilidade == "viavel":
        raise ValueError("O dossie ignorou bloqueios de negocio.")
    resultado = {
        "pedido": PEDIDO,
        "data_referencia": DATA,
        "falha_custos_simulada": falha_custos,
        "plano_inicial": inicial,
        "plano_executado": [p.model_dump() for p in passos],
        "analises": {nome: r.model_dump() for nome, r in resultados.items()},
        "financeiro": financeiro,
        "dossie": dossie.model_dump(),
        "chamadas": motor.chamadas,
        "limite": motor.limite,
    }
    motor.guardar("resultado.json", resultado)
    linhas = [
        "# Dossie de viabilidade",
        f"\nData de referencia: {DATA}. Inicio previsto: setembro de 2027.",
        f"\n## Decisao: {dossie.viabilidade}\n",
        dossie.justificacao,
        "\n## Analises\n",
    ]
    for nome, analise in resultados.items():
        linhas.append(f"- **{nome}:** {'; '.join(analise.conclusoes)}")
        linhas.extend(f"  - Fonte: {f.documento} — {f.trecho}" for f in analise.fontes)
    linhas.append("\n## Resultado financeiro\n")
    linhas.append(
        json_resumo_financeiro(financeiro) if financeiro is not None
        else "Por concluir: nao foi possivel obter uma analise financeira validada."
    )
    linhas.append("\n## Condicoes\n")
    linhas.extend(f"- {condicao}" for condicao in dossie.condicoes)
    if dossie.por_concluir:
        linhas.append("\n## Por concluir\n")
        linhas.extend(f"- {pendencia}" for pendencia in dossie.por_concluir)
    (motor.pasta / "dossie.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return resultado


def json_resumo_financeiro(financeiro: dict[str, object]) -> str:
    return (
        f"Ponto de equilibrio nos anos 1, 2 e 3: {financeiro['ponto_equilibrio']} estudantes. "
        f"Resultado anual: {financeiro['resultados_anuais']} euros. "
        f"Resultado acumulado: {financeiro['resultado_acumulado']} euros. "
        f"Estudantes por ano, limitados a capacidade: "
        f"{financeiro['estudantes_limitados_a_capacidade']}."
    )


async def executar(falha_custos: bool = False, pasta: Path | None = None) -> Path:
    motor = Motor("caso3-D4" if falha_custos else "caso3-D1", limite=14, pasta=pasta)
    resultado = await planear(motor, falha_custos)
    print(f"\nDossie: {resultado['dossie']}")
    mostrar_destino(motor)
    return motor.pasta


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--falha-custos", action="store_true", help="Executa D4 numa sessao nova.")
    parser.add_argument("--saida", type=Path)
    args = parser.parse_args()
    asyncio.run(executar(args.falha_custos, args.saida))


if __name__ == "__main__":
    main()
