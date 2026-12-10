"""Testes offline da orquestracao; nao simulam uma validacao real dos modelos."""

import io
import importlib.util
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import httpx2 as httpx
from pydantic import BaseModel

import caso1
import caso2
import caso3
from comum import Citacao, Motor, ler


class MotorTeste(Motor):
    def __init__(self, pasta: Path, respostas: list[BaseModel | str], limite: int = 24):
        super().__init__("teste", limite=limite, pasta=pasta)
        self.respostas = iter(respostas)
        self.agentes: list[str] = []

    async def _executar(
        self, nome: str, instrucoes: str, mensagem: str
    ) -> tuple[str, dict[str, int | None]]:
        self.agentes.append(nome)
        resposta = next(self.respostas)
        return (
            resposta.model_dump_json() if isinstance(resposta, BaseModel) else resposta,
            {"entrada": 10, "saida": 5},
        )


def citacao(nome: str) -> Citacao:
    return Citacao(documento=nome, trecho=ler(nome).splitlines()[0])


def plano() -> caso3.Plano:
    return caso3.Plano(
        passos=[
            caso3.Passo(id="a", objetivo="Verificar requisitos", especialista="acreditacao", dependencias=[]),
            caso3.Passo(id="p", objetivo="Escolher cenario", especialista="procura", dependencias=[]),
            caso3.Passo(id="c", objetivo="Comparar ofertas", especialista="concorrencia", dependencias=[]),
            caso3.Passo(id="f", objetivo="Avaliar custos", especialista="custos", dependencias=["p"]),
            caso3.Passo(id="d", objetivo="Autorizar avancar", especialista="direcao", dependencias=["a", "p", "c", "f"]),
        ]
    )


def analises() -> list[caso3.Analise]:
    saidas = []
    for nome in ("acreditacao", "procura", "concorrencia", "custos"):
        saidas.append(
            caso3.Analise(
                estado="concluido",
                conclusoes=[f"Analise de {nome} com fonte."],
                fontes=[citacao(caso3.FONTES[nome])],
                pressupostos=["Dados ficticios"],
                bloqueios=[],
            )
        )
    saidas[0].bloqueios = [
        caso3.Bloqueio(
            motivo="Coordenacao nao confirmada",
            impede=["submissao", "abertura_candidaturas", "compromissos_permanentes"],
            condicao_retoma="Confirmar formalmente a coordenacao cientifica.",
        )
    ]
    saidas[1].cenario = caso3.Cenario(
        nome="Base", estudantes=[30, 26, 24], pressupostos=["Seis inscricoes financiadas."]
    )
    saidas[3].custos = caso3.Custos(
        propina=3900, variavel_por_estudante=550, fixos=[95000, 76000, 74000], capacidade=32
    )
    return saidas


class CasosTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.temporaria = tempfile.TemporaryDirectory()
        self.pasta = Path(self.temporaria.name)
        self.saida = redirect_stdout(io.StringIO())
        self.saida.__enter__()

    def tearDown(self) -> None:
        self.saida.__exit__(None, None, None)
        self.temporaria.cleanup()

    async def test_pedido_misto_preserva_ordem_e_separa_fontes(self) -> None:
        motor = MotorTeste(
            self.pasta,
            [
                caso1.Triagem(pedidos=[
                    caso1.Pedido(categoria="avaliacao", pergunta="Trabalho atrasado?"),
                    caso1.Pedido(categoria="biblioteca", pergunta="Livro atrasado?"),
                ]),
                "Regulamento academico, secao 3.1: 10%.",
                "Regulamento da Biblioteca, secao 2.1: 2,00 euros.",
            ],
        )
        resultado = await caso1.responder(motor, "Dois atrasos")
        self.assertEqual(motor.agentes, ["triagem", "regulamentos", "biblioteca"])
        self.assertEqual(resultado["categorias"], ["avaliacao", "biblioteca"])
        chamadas = [e for e in motor.eventos if e["evento"] == "chamada"]
        self.assertEqual(
            list(chamadas[1]["contexto"]["documentos"]), [caso1.FONTES["avaliacao"]]
        )
        self.assertEqual(
            list(chamadas[2]["contexto"]["documentos"]), [caso1.FONTES["biblioteca"]]
        )

    async def test_respostas_fixas_nao_chamam_especialistas(self) -> None:
        motor = MotorTeste(self.pasta, [caso1.Triagem(pedidos=[
            caso1.Pedido(categoria="bolsas", pergunta="Bolsa?"),
            caso1.Pedido(categoria="outro", pergunta="Spam"),
        ])])
        resultado = await caso1.responder(motor, "Bolsa e spam")
        self.assertEqual(motor.agentes, ["triagem"])
        self.assertIn(caso1.SERVICOS, resultado["resposta"])
        self.assertIn(caso1.RECUSA, resultado["resposta"])

    async def test_categoria_invalida_para_antes_de_encaminhar(self) -> None:
        motor = MotorTeste(self.pasta, ['{"pedidos":[{"categoria":"inventada","pergunta":"?"}]}'])
        with self.assertRaises(ValueError):
            await caso1.responder(motor, "?")
        self.assertEqual(motor.agentes, ["triagem"])

    async def test_duas_rondas_e_sintese_com_contexto_separado(self) -> None:
        condicao = caso2.Condicao(
            acao="Confirmar eliminacao de identificadores",
            responsavel="Responsavel de protecao de dados",
            prazo="Antes do piloto",
        )
        pareceres: list[BaseModel | str] = []
        for ronda in (1, 2):
            for papel in caso2.PAPEIS:
                pareceres.append(caso2.Parecer(
                    perspetiva=papel,
                    recomendacao="RECOMENDADO COM CONDIÇÕES",
                    evidencias=[citacao(caso2.CANDIDATURAS["ponte"])],
                    riscos=["Prazo de eliminacao por confirmar"],
                    condicoes=[condicao],
                    argumentos_considerados=["Considerei a privacidade e o financiamento."] if ronda == 2 else [],
                    posicao_alterada=False,
                ))
        pareceres.append(caso2.Sintese(
            veredicto="RECOMENDADO COM CONDIÇÕES",
            justificacao=["Evidencia fundamentada."] * 5,
            condicoes=[condicao],
            desacordos=[],
        ))
        motor = MotorTeste(self.pasta, pareceres, limite=7)
        resultado = await caso2.deliberar(motor, "ponte")
        self.assertEqual(motor.chamadas, 7)
        self.assertEqual(resultado["contadores"]["rondas"], 2)
        chamadas = [e for e in motor.eventos if e["evento"] == "chamada"]
        self.assertNotIn("outros_pareceres", chamadas[0]["contexto"])
        self.assertEqual(len(chamadas[3]["contexto"]["outros_pareceres"]), 2)
        criterios_tecnicos = chamadas[1]["contexto"]["documentos"][caso2.CRITERIOS]
        self.assertNotIn("## 2.", criterios_tecnicos)
        self.assertIn("## 3.", criterios_tecnicos)
        self.assertNotIn("## 4.", criterios_tecnicos)

    async def test_plano_reage_a_bloqueio_e_calcula_com_dados_recebidos(self) -> None:
        motor = MotorTeste(self.pasta, [
            plano(), *analises(),
            caso3.Dossie(
                viabilidade="condicionada",
                justificacao="Resolver os requisitos antes de avancar.",
                condicoes=["Confirmar coordenacao antes de anunciar candidaturas."],
                por_concluir=[],
            ),
        ])
        resultado = await caso3.planear(motor)
        self.assertEqual(resultado["financeiro"]["ponto_equilibrio"], [29, 23, 23])
        self.assertEqual(resultado["financeiro"]["resultado_acumulado"], 23000)
        self.assertEqual(len(resultado["plano_inicial"]), 5)
        self.assertEqual(len(resultado["plano_executado"]), 6)
        direcao = next(p for p in resultado["plano_executado"] if p["id"] == "d")
        self.assertEqual(direcao["estado"], "suspenso")
        self.assertIn("resolver-a", direcao["dependencias"])
        tentativas_acreditacao = [
            e for e in motor.eventos if e["evento"] == "tentativa" and e["passo"] == "a"
        ]
        self.assertEqual(len(tentativas_acreditacao), 1)
        financeiro = next(e for e in motor.eventos if e["evento"] == "chamada" and e["agente"] == "custos")
        self.assertEqual(
            set(financeiro["contexto"]), {"pedido", "data_referencia", "objetivo", "documentos", "cenario_procura"}
        )
        self.assertEqual(
            list(financeiro["contexto"]["documentos"]), [caso3.FONTES["custos"]]
        )
        self.assertTrue((motor.pasta / "dossie.md").is_file())

    async def test_D4_tres_tentativas_sem_ler_fonte_nem_inventar_financas(self) -> None:
        motor = MotorTeste(self.pasta, [
            plano(), *analises()[:3],
            caso3.Dossie(
                viabilidade="por_concluir",
                justificacao="Nao foi possivel concluir as financas.",
                condicoes=["Confirmar coordenacao."],
                por_concluir=["Calculo financeiro sem fonte de custos."],
            ),
        ])
        leitura = ler

        def ler_sem_custos(nome: str) -> str:
            if nome == caso3.FONTES["custos"]:
                self.fail("D4 tentou ler o documento de custos.")
            return leitura(nome)

        with patch.object(caso3, "ler", side_effect=ler_sem_custos):
            resultado = await caso3.planear(motor, falha_custos=True)
        self.assertIsNone(resultado["financeiro"])
        self.assertNotIn("custos", motor.agentes)
        tentativas = [e for e in motor.eventos if e["evento"] == "tentativa" and e["passo"] == "f"]
        self.assertEqual([e["numero"] for e in tentativas], [1, 2, 3])
        self.assertEqual(len({e["instrucao"] for e in tentativas}), 3)
        passo = next(p for p in resultado["plano_executado"] if p["id"] == "f")
        self.assertEqual(passo["estado"], "impossivel")
        self.assertNotIn("29", (motor.pasta / "dossie.md").read_text())

    async def test_limite_global_impede_chamada_extra(self) -> None:
        motor = MotorTeste(self.pasta, ["primeira"], limite=1)
        await motor.texto("eco", "Responde", {})
        with self.assertRaisesRegex(ValueError, "Limite global"):
            await motor.texto("eco", "Responde", {})
        self.assertEqual(motor.chamadas, 1)

    def test_plano_com_ciclo_e_rejeitado(self) -> None:
        invalido = plano()
        invalido.passos[0].dependencias = ["d"]
        with self.assertRaisesRegex(ValueError, "ciclo"):
            caso3.validar_plano(invalido)

    def test_financas_nao_sao_resultados_pre_gravados(self) -> None:
        calculo = caso3.calcular(
            caso3.Custos(propina=100, variavel_por_estudante=20, fixos=[161, 80, 0], capacidade=3),
            caso3.Cenario(nome="Teste", estudantes=[5, 2, 1], pressupostos=["Capacidade limitada"]),
        )
        self.assertEqual(calculo["ponto_equilibrio"], [3, 1, 0])
        self.assertEqual(calculo["estudantes_limitados_a_capacidade"], [3, 2, 1])
        self.assertEqual(calculo["resultados_anuais"], [79, 80, 80])

    async def test_resposta_sem_fonte_valida_e_repetida_ate_impossivel(self) -> None:
        invalida = analises()[1]
        invalida.fontes = [Citacao(documento=caso3.FONTES["procura"], trecho="Citacao inventada.")]
        motor = MotorTeste(self.pasta, [invalida, invalida, invalida])
        passo = caso3.Passo(id="p", objetivo="Estimar procura", especialista="procura", dependencias=[])
        resultado, calculo = await caso3.analisar(motor, passo, {}, False)
        self.assertIsNone(resultado)
        self.assertIsNone(calculo)
        self.assertEqual(passo.estado, "impossivel")
        self.assertEqual(motor.chamadas, 3)
        eventos = [
            json.loads(linha)
            for linha in (motor.pasta / "execucao.jsonl").read_text().splitlines()
        ]
        respostas = [e for e in eventos if e["evento"] == "resposta"]
        self.assertEqual(respostas[0]["tokens"], {"entrada": 10, "saida": 5})


class LigacaoTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.enterContext(patch.dict(os.environ, {
            "FOUNDRY_PROJECT_ENDPOINT": "https://exemplo.services.ai.azure.com/api/projects/turma",
            "FOUNDRY_API_KEY": "chave-ficticia-de-teste",
            "FOUNDRY_MODEL": "modelo-da-turma",
        }, clear=True))
        self.dotenv = self.enterContext(patch("dotenv.load_dotenv", return_value=False))
        caminho = Path(__file__).with_name("ligacao.py")
        spec = importlib.util.spec_from_file_location("ligacao_teste", caminho)
        assert spec is not None and spec.loader is not None
        self.ligacao = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.ligacao)

    def test_endpoint_do_projeto_e_chave_sem_cli(self) -> None:
        with (
            patch.object(self.ligacao, "OpenAIChatClient") as cliente,
            patch.object(self.ligacao, "Agent") as agente,
        ):
            resultado = self.ligacao.agente_em_codigo("eco", "Diz ola.")
        cliente.assert_called_once_with(
            base_url="https://exemplo.services.ai.azure.com/api/projects/turma/openai/v1/",
            api_key="chave-ficticia-de-teste",
            default_headers={"api-key": "chave-ficticia-de-teste"},
            model="modelo-da-turma",
        )
        agente.assert_called_once_with(
            client=cliente.return_value, name="eco", instructions="Diz ola."
        )
        self.assertIs(resultado, agente.return_value)
        self.dotenv.assert_called_once_with(Path(__file__).resolve().with_name(".env"))

    def test_chave_em_falta_nao_recua_para_cli(self) -> None:
        del os.environ["FOUNDRY_API_KEY"]
        with patch.object(self.ligacao, "OpenAIChatClient") as cliente:
            with self.assertRaisesRegex(ValueError, "FOUNDRY_API_KEY"):
                self.ligacao.agente_em_codigo("eco", "Diz ola.")
        cliente.assert_not_called()

    async def test_sdk_envia_chave_e_modelo_sem_login(self) -> None:
        pedidos: list[httpx.Request] = []

        async def enviar(
            _cliente: httpx.AsyncClient, pedido: httpx.Request, **_opcoes: object
        ) -> httpx.Response:
            pedidos.append(pedido)
            return httpx.Response(200, request=pedido, json={
                "id": "resp_teste",
                "object": "response",
                "created_at": 0,
                "status": "completed",
                "model": "modelo-da-turma",
                "output": [{
                    "id": "msg_teste",
                    "type": "message",
                    "role": "assistant",
                    "status": "completed",
                    "content": [{"type": "output_text", "text": "Ola.", "annotations": []}],
                }],
                "usage": {"input_tokens": 2, "output_tokens": 2, "total_tokens": 4},
            })

        with patch.object(httpx.AsyncClient, "send", new=enviar):
            async with self.ligacao.agente_em_codigo("eco", "Diz ola.") as agente:
                resposta = await agente.run("Ola.")
        self.assertEqual(resposta.text, "Ola.")
        self.assertEqual(len(pedidos), 1)
        self.assertEqual(pedidos[0].url.host, "exemplo.services.ai.azure.com")
        self.assertEqual(pedidos[0].url.path, "/api/projects/turma/openai/v1/responses")
        self.assertEqual(pedidos[0].headers["api-key"], "chave-ficticia-de-teste")
        self.assertEqual(json.loads(pedidos[0].content)["model"], "modelo-da-turma")

    def test_endpoint_invalido_rejeitado_antes_da_chamada(self) -> None:
        for endpoint in (
            "https://exemplo.services.ai.azure.com",
            "http://exemplo.services.ai.azure.com/api/projects/turma",
            "https://exemplo.services.ai.azure.com/api/projects/",
            "https://exemplo.services.ai.azure.com/api/projects/turma/openai/v1/",
            "https://exemplo.services.ai.azure.com/api/projects/turma?api-key=segredo",
        ):
            with self.subTest(endpoint=endpoint):
                os.environ["FOUNDRY_PROJECT_ENDPOINT"] = endpoint
                with patch.object(self.ligacao, "OpenAIChatClient") as cliente:
                    with self.assertRaisesRegex(ValueError, "FOUNDRY_PROJECT_ENDPOINT"):
                        self.ligacao.agente_em_codigo("eco", "Diz ola.")
                cliente.assert_not_called()

if __name__ == "__main__":
    unittest.main()
