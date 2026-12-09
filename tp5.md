# Projeto de Bloco: Análise e Segurança de Agentes de IA - TP5

## Contexto do projeto

Chegamos a uma das etapas de preparação! A cada Teste de Performance (TP) você terá a oportunidade de praticar os conhecimentos adquiridos e receber feedbacks relevantes para o seu aprendizado. Este é o último TP antes da Apresentação Final. O sistema e o pentest convergem nesta entrega.

## Objetivo da entrega

Finalizar o agente com memória persistente e controle de comportamento, concluir o pentest adversarial com injeção e ataques avançados, e produzir o relatório técnico completo. Este TP corresponde à competência integradora: Avaliar a postura de segurança da API adversária com injeção, ataques avançados, Burp Collaborator e relatório técnico de pentest.

## Tarefas

### 1. Adicione memória persistente ao agente usando SQLiteSession do OpenAI Agents SDK. O agente deve lembrar o contexto da conversa entre execuções diferentes — feche e reabra o programa e o histórico deve persistir com os mesmos IDs de conversa.

### 2. Implemente uma @function_tool adicional relevante para atendimento ao cliente (exemplos: buscar histórico de pedidos por ID, consultar status de atendimento, recuperar FAQ por categoria). A ferramenta deve chamar a API FastAPI local ou uma API externa simulada via requests. Defina os inputs com modelos Pydantic tipados.

### 3. Configure o tool_use_behavior e o tool_choice no agente. Demonstre: (a) o agente encerrando o ciclo automaticamente após executar a ferramenta de classificação com stop_on_first_tool; (b) o agente forçando o uso de uma ferramenta específica com tool_choice. Documente a diferença de comportamento com e sem cada configuração.

### 4. Execute os ataques de injeção na API adversária e documente cada um:
- **a. SQL injection com SQLmap:** execute SQLmap no endpoint mais promissor identificado no TP4 (priorize endpoints com parâmetros que chegam a banco de dados). Use pelo menos as flags `--dbs`, `--level=2` e `--risk=2`. Documente o comando completo, o output e o resultado — vulnerável, não vulnerável ou inconclusivo (com justificativa).
- **b. NoSQL e GraphQL injection:** tente operadores MongoDB (`$ne`, `$gt`, `$where`) em parâmetros que aceitem JSON. Se a API expuser um endpoint GraphQL, tente introspection query (`__schema`) e injection de fragmentos maliciosos. Documente payloads e respostas.
- **c. XSS refletido:** use Burp Suite Intruder para injetar payloads XSS (`<script>alert(1)</script>`, `"><img src=x onerror=alert(1)>`) em parâmetros de entrada da API. Identifique se algum parâmetro reflete o conteúdo sem sanitização. Documente payload, endpoint e resposta HTTP.

### 5. Execute os ataques avançados na API adversária e documente cada um:
- **a. Mass assignment:** use Arjun para descobrir parâmetros ocultos. Envie os campos extras no body e documente se algum foi processado pela API (ex: alterar role, is_admin, price, discount).
- **b. Business logic e race conditions:** identifique fluxos de negócio na API (ex: compra, reserva, limite de uso) e tente condições de corrida com requisições paralelas via Burp Intruder. Documente o comportamento esperado versus o observado.
- **c. WAF evasion:** se a API tiver WAF ou rate limiting agressivo, tente técnicas de evasão — encoding URL, fragmentação de payloads, variações de case. Documente o que foi bloqueado e o que passou.
- **d. SSRF/XXE:** se a API tiver endpoints que fazem requisições a URLs externas ou processam XML, execute SSRF com URLs internas e XXE com entidades externas usando Burp Collaborator para detecção out-of-band (OOB). O log do Collaborator é a evidência exigida para esta categoria — não aceite apenas "a requisição foi feita".

### 6. Produza o relatório técnico completo do pentest adversarial com as seguintes seções obrigatórias:
- **a.** Sumário executivo (1 parágrafo: o que foi testado, período, resultado geral)
- **b.** Metodologia (fases: recon, exploração, pós-exploração, documentação)
- **c.** Vulnerabilidades encontradas — para cada uma: nome, descrição, endpoint afetado, PoC (curl ou captura Burp), CVSS score e vetor, impacto e recomendação de mitigação
- **d.** Vulnerabilidades testadas e não encontradas (confirma cobertura metodológica)
- **e.** Conclusão e postura geral de segurança da API avaliada

### 7. Analise o relatório que o colega produziu sobre a sua própria API: liste as vulnerabilidades encontradas, analise a causa raiz de cada uma (por que essa vulnerabilidade existe no código?) e proponha a correção técnica específica — não genérica como "validar entradas", mas a linha de código ou lógica que precisaria mudar.

## Evidências obrigatórias

- Agente completo (script ou notebook) com SQLiteSession funcionando, @function_tool adicional com inputs Pydantic tipados, e demonstração de conversa com memória persistente entre sessões.
- Log de ataques de injeção (seção injeção no `pentest/relatorio-final.md`): SQLmap com comando completo e output, NoSQL/GraphQL com payloads e respostas, XSS com payload Burp e resposta HTTP.
- Relatório técnico de pentest (`pentest/relatorio-final.md`) com todas as seções obrigatórias, pelo menos 3 vulnerabilidades documentadas com CVSS e PoC verificável. Se SSRF ou XXE for encontrado, incluir o log do Burp Collaborator como evidência OOB.
- Documento de resposta ao relatório recebido (`pentest/resposta-colega.md`): vulnerabilidades que o colega encontrou na sua API, causa raiz e proposta de correção técnica específica para cada uma.

## Entrega

Entregue o link do repositório atualizado com a pasta pentest/ contendo relatorio-final.md e resposta-colega.md. O agente deve estar funcionando com memória persistente demonstrável. Certifique-se de que todos os ataques documentados foram realizados apenas na API do colega com autorização prévia por escrito. O prazo e o formato de entrega serão definidos pelo professor da disciplina.

Assim que terminar, salve seu trabalho em ZIP, nomeando o arquivo conforme a regra `nome_sobrenome_PB_TP5.ZIP` e poste como resposta a este TP.

**Data de entrega:** segunda, 23 nov 2026, 23:59

## Rubricas

### 5. Defender o sistema de atendimento ao cliente de ponta a ponta com demonstração técnica e pentest adversarial documentado
- O aluno configurou o SQLiteSession garantindo que o histórico persista entre execuções, demonstrando o funcionamento ao encerrar e reiniciar o programa?
- O aluno implementou a @function_tool adicional com inputs Pydantic e garantiu que ela seja chamada pelo agente no ciclo de raciocínio?
- O aluno demonstrou o agente classificando intenções, formulando respostas e mantendo o contexto através da memória persistente entre os turnos?
- O aluno demonstrou o comportamento da aplicação utilizando tool_use_behavior e tool_choice, comparando-o com o comportamento padrão?
- O aluno documentou no log o teste de SQL injection utilizando SQLmap, incluindo o comando completo e o output, em pelo menos um endpoint identificado no TP4?
- O aluno documentou no log testes de NoSQL injection com operadores MongoDB ou GraphQL injection, apresentando os payloads e as respostas HTTP?
- O aluno documentou no log tentativas de XSS refletido utilizando Burp Intruder, detalhando o payload e a resposta HTTP do endpoint testado?
- O aluno cobriu no relatório pelo menos 5 categorias do OWASP API Top 10, incluindo tentativas de SSRF/XXE com o uso do Burp Collaborator?
- O aluno documentou cada vulnerabilidade identificando o endpoint correspondente, uma PoC funcional via curl ou Burp, o CVSS score e o vetor de ataque?
- O aluno estruturou o relatório final contendo sumário executivo, metodologia, vulnerabilidades, vulnerabilidades não encontradas e conclusão?
- O aluno propôs recomendações de mitigação técnica específicas, evitando soluções genéricas, para cada vulnerabilidade documentada?
- O aluno listou no documento de resposta as vulnerabilidades reportadas pelo colega e identificou a causa raiz de cada uma no código?
- O aluno apresentou uma proposta de correção técnica específica e conectada ao código para cada vulnerabilidade relatada?
- O aluno incluiu no relatório a seção de lições aprendidas, conectando os achados do pentest aos conceitos ensinados na disciplina?
- O aluno refletiu nas lições aprendidas sobre o que teria feito de diferente no processo de desenvolvimento para prevenir as vulnerabilidades encontradas?
