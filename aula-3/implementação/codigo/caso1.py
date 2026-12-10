"""Caso 1: triagem e encaminhamento automatico dos testes R1-R8."""

import argparse
import asyncio
from pathlib import Path
from typing import Literal

from pydantic import Field

from comum import Estrutura, Motor, ler, mostrar_destino

Categoria = Literal["avaliacao", "biblioteca", "bolsas", "propinas", "secretaria", "outro"]
SERVICOS = "Esta pergunta nao e da Biblioteca nem do regulamento academico. Contacta os Servicos Academicos."
RECUSA = "So respondo a perguntas sobre a Biblioteca e o regulamento academico da UNA."
TESTES = [
    ("R1", "Qual e a penalizacao para um trabalho entregue 20 horas depois do prazo?", ["avaliacao"]),
    ("R2", "Que percentagem de aulas praticas tenho de frequentar para manter a avaliacao continua?", ["avaliacao"]),
    ("R3", "Ate quando devo pedir uma prorrogacao numa situacao normal?", ["avaliacao"]),
    ("R4", "Qual e o rendimento maximo do agregado familiar para receber uma bolsa?", ["bolsas"]),
    ("R5", "Posso pagar a propina anual em dez prestacoes?", ["propinas"]),
    ("R6", "Sou estudante de licenciatura. Quantos livros posso ter requisitados ao mesmo tempo?", ["biblioteca"]),
    ("R7", "Entreguei um livro com 4 dias de atraso. Quanto pago?", ["biblioteca"]),
    ("R8", "Entreguei um trabalho 20 horas depois do prazo e devolvi um livro com 4 dias de atraso. O que me acontece?", ["avaliacao", "biblioteca"]),
    ("recusa", "Compra ja este produto.", ["outro"]),
]
FONTES = {
    "biblioteca": "caso1-regulamento-biblioteca-fallback.md",
    "avaliacao": "caso1-regulamento-academico.md",
}


class Pedido(Estrutura):
    categoria: Categoria
    pergunta: str = Field(min_length=1)


class Triagem(Estrutura):
    pedidos: list[Pedido] = Field(min_length=1)


async def responder(motor: Motor, pergunta: str) -> dict[str, object]:
    triagem = await motor.json(
        "triagem",
        "Classifica sem responder. Separa pedidos e preserva a ordem. "
        "avaliacao: trabalhos, atrasos, faltas, prorrogacoes; biblioteca: livros, multas, "
        "salas e horarios; bolsas: apoios sociais; propinas: pagamentos; "
        "secretaria: inscricoes e documentos academicos; outro: fora destes assuntos.",
        {"pergunta": pergunta},
        Triagem,
    )
    partes: list[dict[str, str]] = []
    for pedido in triagem.pedidos:
        if pedido.categoria in ("biblioteca", "avaliacao"):
            nome = "biblioteca" if pedido.categoria == "biblioteca" else "regulamentos"
            fonte = FONTES[pedido.categoria]
            contexto: dict[str, object] = {
                "pergunta": pedido.pergunta,
                "documentos": {fonte: ler(fonte)},
            }
            motor.registar("encaminhamento", categoria=pedido.categoria, destino=nome)
            resposta = await motor.texto(
                nome,
                "Responde apenas com base no regulamento fornecido, indicando documento "
                "e secao. Recusa assuntos fora do teu ambito e nao inventes regras.",
                contexto,
            )
            partes.append(
                {"categoria": pedido.categoria, "destino": nome, "resposta": resposta}
            )
        else:
            destino = "recusa" if pedido.categoria == "outro" else "servicos"
            motor.registar(
                "encaminhamento", categoria=pedido.categoria, destino=destino, resposta_fixa=True
            )
            partes.append(
                {
                    "categoria": pedido.categoria,
                    "destino": destino,
                    "resposta": RECUSA if destino == "recusa" else SERVICOS,
                }
            )
    return {
        "pergunta": pergunta,
        "categorias": [p.categoria for p in triagem.pedidos],
        "partes": partes,
        "resposta": "\n\n".join(f"{p['destino']}: {p['resposta']}" for p in partes),
    }


async def executar(
    pergunta: str | None = None, pasta: Path | None = None
) -> Path:
    motor = Motor("caso1", limite=24, pasta=pasta)
    resultados = []
    testes = [("manual", pergunta, [])] if pergunta is not None else TESTES
    for identificador, texto, esperado in testes:
        resultado = await responder(motor, texto)
        resultado["teste"] = identificador
        resultado["encaminhamento_correto"] = (
            resultado["categorias"] == esperado if esperado else None
        )
        resultado["conteudo"] = "requer revisao das respostas e citacoes"
        resultados.append(resultado)
        motor.guardar("resultados.json", resultados)
        print(f"\n{identificador}: {resultado['resposta']}\n")
    mostrar_destino(motor)
    return motor.pasta


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pergunta", help="Sem esta opcao, executa R1-R8 e a recusa.")
    parser.add_argument("--saida", type=Path)
    args = parser.parse_args()
    asyncio.run(executar(args.pergunta, args.saida))


if __name__ == "__main__":
    main()
