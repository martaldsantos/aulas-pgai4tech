"""Abre o agente da Biblioteca da Aula 2 na DevUI para um teste manual."""
import os

from agent_framework.devui import serve

from ligacao import ALUNO, agente_do_portal


biblioteca = agente_do_portal(
    f"biblioteca-{ALUNO}",
    os.environ["BIBLIOTECA_VERSAO"],
)

serve(entities=[biblioteca], auto_open=True)
