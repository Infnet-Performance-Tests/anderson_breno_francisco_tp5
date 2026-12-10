# Agente de atendimento — TP5 (ferramenta extra, tool_use_behavior/tool_choice, memória)

Código: [`agente/atendente.py`](../agente/atendente.py). Testes: [`tests/test_agente.py`](../tests/test_agente.py).
O agente usa o **OpenAI Agents SDK** com um modelo **Claude**, servido pelo **endpoint
OpenAI-compatível da Anthropic** (`https://api.anthropic.com/v1/`) pela mesma
`OpenAIChatCompletionsModel` do SDK — sem dependência extra.

As demonstrações abaixo foram executadas de verdade com **`claude-opus-5-5`**; os transcritos
estão em `pentest/tp5/evidencias/agente_*.txt`.

## Como rodar

Com a **API no ar** (`cd fastapi && uvicorn main:app`) e as variáveis definidas:

```bash
export ANTHROPIC_API_KEY=sk-ant-...        # chave da Anthropic (Claude)
export AGENTE_USERNAME=alice               # um usuário da API
export AGENTE_PASSWORD=alice123
export API_URL=http://127.0.0.1:8000       # onde a API está
# opcional: export AGENT_MODEL=claude-opus-5-5   (padrão: claude-sonnet-5-5)

python agente/atendente.py                         # demo de 4 turnos
python agente/atendente.py --interativo            # conversa livre
python agente/atendente.py --sessao cliente42      # memória persistente
python agente/atendente.py --sessao cliente42 --mensagem "..."   # 1 turno (demo de persistência)
python agente/atendente.py --demo-comportamento    # compara tool_use_behavior e tool_choice
```

---

## Tarefa 1 — `@function_tool` adicional com input Pydantic (via `requests`)

Além de `classificar_intencao` (TP4, httpx), foi adicionada a ferramenta **`buscar_predicao`**:

- **Input tipado com Pydantic** — `BuscarPredicaoInput(prediction_id: int = Field(..., ge=1))`.
  O SDK gera o schema da ferramenta a partir desse modelo; `0`, negativo ou não-inteiro é
  rejeitado na validação (`pydantic.ValidationError`, coberto em `tests/test_agente.py`).
- **Chama a API via `requests`** — faz `POST /auth/token` e depois `GET /predictions/{id}`.
- **Chamada pelo agente** — evidência em `agente_buscar_predicao.txt`: ao perguntar *"o que deu
  na minha consulta de número 1?"*, o agente chamou
  `buscar_predicao({"entrada": {"prediction_id": 1}})` e respondeu com o resultado
  (`refund_request`, "I need a refund for my last order").

---

## Tarefa 2 — `tool_use_behavior` e `tool_choice`

`construir_agente(modelo, *, tool_use_behavior=..., tool_choice=...)` parametriza os dois.
`python agente/atendente.py --demo-comportamento` roda a MESMA mensagem
(*"I want my money back for a broken product"*) em cada configuração.
Evidência: `agente_tool_behavior.txt`.

### `tool_use_behavior` (observado)

| Configuração | `final_output` observado |
| --- | --- |
| `run_llm_again` (padrão do SDK) | Texto de atendimento: *"I'm sorry your product arrived broken... Would you like me to forward your case to a human agent?"* (o LLM redige depois da ferramenta). |
| `stop_on_first_tool` | O **JSON cru da ferramenta**: `{"intencao":"refund_request","confianca":0.936,...}` — o ciclo encerra na 1ª ferramenta, sem 2ª ida ao LLM. |

**Diferença:** com o padrão há 2 chamadas ao LLM (decidir a ferramenta → redigir) e o cliente
recebe linguagem natural; com `stop_on_first_tool` há 1 chamada, a resposta é a saída estruturada
da ferramenta — útil quando outro sistema (não uma pessoa) consome o JSON.

### `tool_choice` (observado)

| Configuração | Observado |
| --- | --- |
| `auto` (**padrão aqui**) | O modelo decide; com o prompt de atendimento, ele **chama** `classificar_intencao`. |
| `none` | O agente **não** chama ferramenta (sem linha `[ferramenta]`). |
| `required` (obrigar alguma) | **Rejeitado pelos modelos Claude 5** (HTTP 400): `tool_choice: type "tool" and "any" are not supported for this model`. |
| nome de ferramenta (forçar uma específica — **item 3(b)**) | Mesmo caso de forced tool use: o provedor **rejeita com o mesmo 400** — a própria mensagem acima nomeia tanto `any` (required) quanto `tool` (ferramenta nomeada). A demo roda esse caso como `[E]` (`tool_choice="classificar_intencao"`). |

**Achado importante:** diferente de muitos provedores, **os modelos Claude 5 não suportam
forced tool use** (`tool_choice="required"` nem forçar uma ferramenta nomeada). Por isso o agente
usa `tool_choice="auto"` e **garante a classificação pela instrução do prompt** (regra nº 1), em
vez de forçar pela API. A diferença "com/sem" fica clara entre `auto` (chama a ferramenta) e
`none` (não chama); e a tentativa de `required` está documentada com o erro 400 real.

> Em TPs anteriores, com OpenAI/Ollama, era usado `tool_choice="required"` (esses provedores
> aceitam). A troca para `auto` é a adaptação necessária ao usar Claude 5.

---

## Memória — `SQLiteSession` persistente entre execuções

A conversa é mantida por `SQLiteSession(<id>, "agente/memoria_agente.db")`, passada ao
`Runner.run(..., session=...)`. O SDK grava cada turno no arquivo SQLite e o recarrega na
execução seguinte — a conversa continua **depois de encerrar e reabrir o programa**.

Duas evidências:

1. **Mecanismo** (`agente_sqlite_session.txt`): dois processos Python distintos — o 1º grava 2
   itens na sessão, o 2º (reiniciado) recupera os mesmos 2 itens do disco.
2. **Com o LLM** (`agente_memoria_persistente.txt`): **execução 1** — o cliente diz *"meu nome é
   Bruno e o pedido 4471 chegou com a tela trincada"*; o programa **encerra**; **execução 2**
   (novo processo) — *"qual era o número do meu pedido e o meu nome?"* → o agente responde
   *"Você se apresentou como Bruno e disse que o número do seu pedido é 4471"*, recuperando o
   contexto da execução anterior.

## Conversa de demonstração (classificação + contexto)

`agente_conversa_demo.txt`: 4 turnos numa sessão. O agente classifica cada mensagem
(`refund_request`, depois `cancellation_request` com **baixa confiança 0.424 → pede
esclarecimento**, `technical_issue`, `product_inquiry`), formula respostas dentro da política
(não inventa reembolsos, oferece atendente humano, não pede senha/cartão) e **mantém o contexto**
— nos turnos 3 e 4 ele se refere a *"os três assuntos"* levantados antes.
