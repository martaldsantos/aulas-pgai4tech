REGISTOS = {
    "10432": {"nome": "Ana Ribeiro", "estado": "Aprovada",
              "data_decisao": "2026-09-01", "observacoes": "Bolsa de mérito, 1.º ano"},
    "10518": {"nome": "Bruno Costa", "estado": "Em avaliação",
              "data_decisao": None, "observacoes": "Aguarda comprovativo de rendimentos"},
    "10677": {"nome": "Carla Mendes", "estado": "Recusada",
              "data_decisao": "2026-08-28", "observacoes": "Média abaixo do limiar definido"},
    "10890": {"nome": "Diogo Faria", "estado": "Em avaliação",
              "data_decisao": None, "observacoes": "Candidatura submetida fora de prazo"},
    "11002": {"nome": "Eva Nunes", "estado": "Aprovada",
              "data_decisao": "2026-09-03", "observacoes": "Bolsa de mérito, 2.º ano"},
}

def consultar_candidatura(numero_aluno: str) -> dict:
    registo = REGISTOS.get(numero_aluno)
    if registo is None:
        return {"encontrado": False, "numero_aluno": numero_aluno}
    return {"encontrado": True, "numero_aluno": numero_aluno, **registo}