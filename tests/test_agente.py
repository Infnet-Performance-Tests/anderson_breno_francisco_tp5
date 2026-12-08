"""TP4 — agente: a ferramenta chama o /classify real com JWT (sem LLM nos testes).

As chamadas HTTP do agente vão para o app em memória via httpx.ASGITransport, então o teste
exercita login, Bearer token, a rota e o modelo, sem rede e sem chave de API.
"""

import asyncio
import json

import httpx
import pydantic
import pytest

from agente.atendente import (
    INSTRUCOES,
    LIMIAR_CONFIANCA,
    BuscarPredicaoInput,
    SuporteApi,
    construir_agente,
    formatar_resultado,
)
from main import app


@pytest.fixture
def api(client):  # `client` garante o banco de teste e o lifespan do app
    return SuporteApi(
        base_url="http://testserver",
        username="alice",
        password="alice123",
        transport=httpx.ASGITransport(app=app),
    )


def test_ferramenta_autentica_e_classifica(api):
    resultado = asyncio.run(api.classificar("I want my money back"))

    assert resultado["intent"] == "refund_request"
    assert api._token  # o login gerou um JWT


def test_ferramenta_renova_token_expirado(api):
    api._token = "token.expirado.ou.invalido"

    resultado = asyncio.run(api.classificar("please cancel my order"))

    assert resultado["intent"] == "cancellation_request"
    assert api._token != "token.expirado.ou.invalido"


def test_senha_errada_vira_erro_http(api):
    api.password = "errada"

    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(api.classificar("refund"))


def test_formatar_resultado_sinaliza_baixa_confianca():
    probabilidades = {"refund_request": 0.4, "billing_inquiry": 0.35, "product_inquiry": 0.25}
    saida = json.loads(
        formatar_resultado(
            {"intent": "refund_request", "confidence": 0.4, "probabilities": probabilidades}
        )
    )

    assert saida["intencao"] == "refund_request"
    assert LIMIAR_CONFIANCA == 0.6
    assert saida["baixa_confianca"] is True


def test_agente_tem_as_ferramentas_e_o_prompt_de_atendimento():
    agente = construir_agente("modelo-de-teste")

    # TP5: duas ferramentas — a de classificação (TP4) e a de busca de predição (TP5).
    assert [t.name for t in agente.tools] == ["classificar_intencao", "buscar_predicao"]
    # Padrão "auto": os modelos Claude 5 rejeitam forced tool use; o prompt obriga a classificar.
    assert agente.model_settings.tool_choice == "auto"
    assert "classificar_intencao" in INSTRUCOES
    assert "buscar_predicao" in INSTRUCOES
    assert "atendimento ao cliente" in INSTRUCOES


def test_construir_agente_aceita_tool_use_behavior_e_tool_choice():
    """TP5: as configurações pedidas na tarefa 2 são aplicadas ao agente."""
    agente = construir_agente(
        "modelo-de-teste",
        tool_use_behavior="stop_on_first_tool",
        tool_choice="classificar_intencao",
    )

    assert agente.tool_use_behavior == "stop_on_first_tool"
    assert agente.model_settings.tool_choice == "classificar_intencao"

    padrao = construir_agente("modelo-de-teste")
    assert padrao.tool_use_behavior == "run_llm_again"


def test_buscar_predicao_tem_input_pydantic_tipado():
    """TP5, tarefa 1: a ferramenta extra define os inputs com um modelo Pydantic."""
    assert issubclass(BuscarPredicaoInput, pydantic.BaseModel)

    ok = BuscarPredicaoInput(prediction_id=3)
    assert ok.prediction_id == 3

    # prediction_id é int >= 1: valores inválidos são rejeitados na validação.
    for invalido in (0, -1, "abc"):
        with pytest.raises(pydantic.ValidationError):
            BuscarPredicaoInput(prediction_id=invalido)
