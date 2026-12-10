"""Caso 1 — ponto de partida.

Os três agentes já estão criados e a triagem já devolve JSON validado.
O workflow que encaminha cada pedido para o especialista certo é convosco (ver o enunciado).
"""
import asyncio
import json
import os

from ligacao import ALUNO, agente_do_portal, agente_em_codigo

INSTRUCOES_TRIAGEM = """És o agente de triagem dos Serviços Académicos da Universidade Nova do Atlântico (UNA). Não respondes às perguntas: só as classificas.

Categorias:
- avaliacao: entrega de trabalhos, penalizações por atraso, faltas e prorrogações
- biblioteca: empréstimos, multas, salas de estudo, horários e disponibilidade de livros
- bolsas: bolsas de estudo e apoios sociais
- propinas: pagamentos, prestações, reembolsos e recibos de propinas
- secretaria: matrículas, inscrições em unidades curriculares, declarações e certidões
- outro: tudo o resto, incluindo publicidade e spam

Se a pergunta tiver vários pedidos, devolve uma entrada por pedido, pela ordem em que aparecem.

Responde apenas com um objeto JSON, sem texto antes ou depois e sem blocos de código:
{"pedidos": [{"categoria": "...", "pergunta": "o pedido reescrito numa frase"}]}"""

CATEGORIAS = {"avaliacao", "biblioteca", "bolsas", "propinas", "secretaria", "outro"}

RESPOSTA_SERVICOS = (
    "Esta pergunta não é da Biblioteca nem do regulamento académico. "
    "Contacta os Serviços Académicos."
)
RESPOSTA_RECUSA = "Só respondo a perguntas sobre a Biblioteca e o regulamento académico da UNA."

triagem = agente_em_codigo("triagem", INSTRUCOES_TRIAGEM)
biblioteca = agente_do_portal(f"biblioteca-{ALUNO}", os.environ["BIBLIOTECA_VERSAO"])
regulamentos = agente_do_portal(f"regulamentos-{ALUNO}", os.environ["REGULAMENTOS_VERSAO"])


async def classificar(pergunta: str) -> list[dict]:
    """Pede à triagem os pedidos e valida o JSON antes de o usar (como na Aula 1)."""
    resposta = await triagem.run(pergunta)
    dados = json.loads(resposta.text)
    pedidos = dados["pedidos"]
    for pedido in pedidos:
        if pedido.get("categoria") not in CATEGORIAS:
            raise ValueError(f"Categoria inválida devolvida pela triagem: {pedido}")
    return pedidos


# TODO — o vosso workflow do Caso 1:
#   1. classificar a pergunta;
#   2. encaminhar cada pedido: biblioteca -> biblioteca, avaliacao -> regulamentos,
#      bolsas/propinas/secretaria -> RESPOSTA_SERVICOS, outro -> RESPOSTA_RECUSA;
#   3. com dois pedidos, chamar os dois especialistas e juntar as respostas.
# Podem escrevê-lo como um workflow funcional (funções async com if/else e asyncio.gather)
# ou com executores e ligações condicionais. Exemplos: link 5 do enunciado.


async def main() -> None:
    pergunta = (
        "Entreguei um trabalho 20 horas depois do prazo e devolvi um livro "
        "com 4 dias de atraso. O que me acontece?"
    )
    pedidos = await classificar(pergunta)
    print(json.dumps(pedidos, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
