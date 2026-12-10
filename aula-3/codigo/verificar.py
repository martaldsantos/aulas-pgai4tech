"""Preparação da Aula 3: confirma que o Python fala com o vosso agente da Aula 2 e com um agente em código."""
import asyncio
import os

from ligacao import ALUNO, agente_do_portal, agente_em_codigo


async def main() -> None:
    biblioteca = agente_do_portal(f"biblioteca-{ALUNO}", os.environ["BIBLIOTECA_VERSAO"])
    resposta = await biblioteca.run("Entreguei um livro com 4 dias de atraso. Quanto pago?")
    print(f"biblioteca-{ALUNO}: {resposta}\n")

    eco = agente_em_codigo("eco", "Responde numa frase curta, em português europeu.")
    resposta = await eco.run("Diz olá à turma da Aula 3.")
    print(f"agente em código: {resposta}")


if __name__ == "__main__":
    asyncio.run(main())
