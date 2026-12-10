"""Caso 2: duas rondas de deliberacao, seguidas de sintese."""

import argparse
import asyncio
import re
from pathlib import Path
from typing import Literal

from pydantic import Field

from comum import Citacao, Estrutura, Motor, ler, mostrar_destino, validar_fontes

Veredicto = Literal["RECOMENDADO", "RECOMENDADO COM CONDIÇÕES", "NÃO RECOMENDADO"]
PAPEIS = {"pedagogica": 2, "tecnica": 3, "financeira": 4}
CANDIDATURAS = {
    "ponte": "caso2-candidatura-ponte.md",
    "holocampus": "caso2-candidatura-holocampus.md",
}
CRITERIOS = "caso2-criterios-fundo.md"


class Condicao(Estrutura):
    acao: str = Field(min_length=1)
    responsavel: str = Field(min_length=1)
    prazo: str = Field(min_length=1)


class Parecer(Estrutura):
    perspetiva: Literal["pedagogica", "tecnica", "financeira"]
    recomendacao: Veredicto
    evidencias: list[Citacao] = Field(min_length=1)
    riscos: list[str]
    condicoes: list[Condicao]
    argumentos_considerados: list[str]
    posicao_alterada: bool
    defice_primeiro_ano: float | None = Field(default=None, ge=0)


class Sintese(Estrutura):
    veredicto: Veredicto
    justificacao: list[str] = Field(min_length=5, max_length=5)
    condicoes: list[Condicao]
    desacordos: list[str]


def criterios_para(texto: str, secao: int) -> str:
    partes = re.split(r"(?=^## \d+\.)", texto, flags=re.MULTILINE)
    return "\n".join(
        parte for parte in partes
        if any(parte.startswith(f"## {numero}.") for numero in (1, secao, 5))
    )


async def deliberar(motor: Motor, candidatura: str) -> dict[str, object]:
    ficheiro = CANDIDATURAS[candidatura]
    documento = ler(ficheiro)
    criterios = ler(CRITERIOS)
    rondas: list[dict[str, Parecer]] = []
    for ronda in (1, 2):
        atuais: dict[str, Parecer] = {}
        for papel, secao in PAPEIS.items():
            fontes = {ficheiro: documento, CRITERIOS: criterios_para(criterios, secao)}
            contexto: dict[str, object] = {"ronda": ronda, "documentos": fontes}
            if rondas:
                contexto["parecer_anterior"] = rondas[0][papel].model_dump()
                contexto["outros_pareceres"] = [
                    parecer.model_dump() for outro, parecer in rondas[0].items()
                    if outro != papel
                ]
            parecer = await motor.json(
                papel,
                f"Es a perspetiva {papel} do fundo. Aplica apenas os criterios recebidos. "
                "Na ronda 1, avalia independentemente; argumentos_considerados deve ser [] "
                "e posicao_alterada false. Na ronda 2, reage explicitamente a argumentos "
                "das outras duas perspetivas, sem forcar mudanca de opiniao. "
                "Cada risco resoluvel precisa de condicao com acao, responsavel e prazo. "
                "Distingue compromissos ja confirmados de condicoes a confirmar. "
                "A perspetiva financeira deve calcular o defice de financiamento do primeiro "
                "ano, se existir; as restantes deixam esse campo null. Nao omitas a discussao.",
                contexto,
                Parecer,
            )
            validar_fontes(parecer.evidencias, fontes)
            if parecer.perspetiva != papel:
                raise ValueError(f"O agente {papel} devolveu outra perspetiva.")
            if ronda == 1 and (parecer.posicao_alterada or parecer.argumentos_considerados):
                raise ValueError(f"A posicao inicial de {papel} nao pode reagir a outros pareceres.")
            if ronda == 2:
                alterada = parecer.recomendacao != rondas[0][papel].recomendacao
                if parecer.posicao_alterada != alterada or not parecer.argumentos_considerados:
                    raise ValueError(f"Revisao de posicao inconsistente: {papel}")
            atuais[papel] = parecer
            motor.registar("parecer", ronda=ronda, agente=papel, parecer=parecer.model_dump())
        rondas.append(atuais)
    finais = rondas[-1]
    sintese = await motor.json(
        "moderador",
        "Sintetiza os tres pareceres finais. Nao votes por maioria nem ocultes desacordos. "
        "Usa RECOMENDADO COM CONDIÇÕES quando as fragilidades sao resoluveis por medidas "
        "concretas; NÃO RECOMENDADO quando ha falhas fundamentais ou condicoes inexequiveis. "
        "Nao inventes evidencias ou condicoes desligadas dos pareceres. "
        "A justificacao tem exatamente cinco elementos, um por linha.",
        {"pareceres": [p.model_dump() for p in finais.values()]},
        Sintese,
    )
    recomendacoes = {p.recomendacao for p in finais.values()}
    if len(recomendacoes) > 1 and not sintese.desacordos:
        raise ValueError("A sintese omitiu desacordos entre as perspetivas.")
    if sintese.veredicto == "RECOMENDADO COM CONDIÇÕES" and not sintese.condicoes:
        raise ValueError("Veredicto condicionado sem condicoes.")
    esperado = "RECOMENDADO COM CONDIÇÕES" if candidatura == "ponte" else "NÃO RECOMENDADO"
    return {
        "candidatura": candidatura,
        "rondas": [{papel: p.model_dump() for papel, p in r.items()} for r in rondas],
        "decisao": sintese.model_dump(),
        "contadores": {"rondas": len(rondas), "chamadas": motor.chamadas, "limite": motor.limite},
        "verificacoes": {
            "veredicto_esperado": sintese.veredicto == esperado,
            "F3_revisao_observada": all(p.argumentos_considerados for p in finais.values()),
            "F4_dentro_do_limite": motor.chamadas <= motor.limite,
            "conteudo_e_condicoes": "requer revisao das evidencias e justificacoes",
        },
    }


async def executar(candidatura: str = "todas", pasta: Path | None = None) -> list[Path]:
    pastas = []
    for nome in CANDIDATURAS if candidatura == "todas" else [candidatura]:
        motor = Motor(f"caso2-{nome}", limite=7, pasta=pasta)
        resultado = await deliberar(motor, nome)
        motor.guardar("resultado.json", resultado)
        decisao = Sintese.model_validate(resultado["decisao"])
        linhas = [
            f"# {nome}: {decisao.veredicto}\n",
            *decisao.justificacao,
            "\n## Condicoes\n",
            *[
                f"- {c.acao} | Responsavel: {c.responsavel} | Prazo: {c.prazo}"
                for c in decisao.condicoes
            ],
            "\n## Desacordos\n",
            *decisao.desacordos,
            f"\nRondas: 2. Chamadas: {motor.chamadas}/{motor.limite}.",
        ]
        (motor.pasta / "decisao.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
        print(f"\n{nome}: {resultado['decisao']}")
        mostrar_destino(motor)
        pastas.append(motor.pasta)
    return pastas


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidatura", choices=["todas", *CANDIDATURAS], default="todas")
    parser.add_argument("--saida", type=Path)
    args = parser.parse_args()
    asyncio.run(executar(args.candidatura, args.saida))


if __name__ == "__main__":
    main()
