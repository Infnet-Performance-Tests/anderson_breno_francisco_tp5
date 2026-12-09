# Projeto de Bloco: Análise e Segurança de Agentes de IA - Entrega de Projeto [Obrigatório]

## Contexto do projeto

Este é o momento de entregar o seu projeto de bloco, já atualizado com todos os feedbacks dos TPs.

## Entrega de Projeto

É muito importante que você analise cuidadosamente os feedbacks doe todos TPs, principalmente nas questões em que a competência não foi demonstrada e reescreva ou complemente seu trabalho.

É sempre bom lembrar também que a entrega do arquivo no Moodle é apenas uma parte do Projeto de Bloco, insuficiente para a aprovação sem a apresentação ao vivo do mesmo.

O trabalho será apresentado em formato de vídeo. Todos os membros do grupo devem participar da apresentação e falar de maneira proporcional ao número de participantes. Vocês devem apresentar o trabalho final com as correções realizadas e todos os exercícios de ataque e testes de segurança para a API adversária. Abaixo estão as regras para criar a apresentação de vídeo.

## Formato de entrega

### Regras para vídeo de apresentação com Link do Youtube

O vídeo deve ter no máximo 30 minutos, estar hospedado em youtube.com, com link acessível (público ou não listado) pelo professor. A apresentação deve seguir os seguintes critérios:

### Orientações para Defesa do Trabalho em Vídeo

1. **Utilize uma ferramenta adequada:** É preciso que apareça a tela com seu trabalho e a imagem da sua webcam. Sugestão de ferramenta para gravação do vídeo: OBS.
2. **Escolha um local adequado:** Grave em um ambiente calmo, sem ruídos ou distrações, para garantir boa qualidade de áudio e foco durante a defesa.
3. **Webcam ligada:** Certifique-se de que a webcam esteja ativada, com boa iluminação e enquadrando você de forma clara e centralizada.
4. **Revise o vídeo:** Assista a gravação para verificar se o vídeo e o áudio estão bons.
5. **Corte o vídeo:** Você não precisa gravar o vídeo em uma única tomada. Você pode gravar partes do vídeo e depois juntá-las. No entanto, a apresentação de cada exercício deve ser realizada em uma única tomada.

### Importante

- **O vídeo é obrigatório para correção do trabalho e atribuição de nota.**
- **Trabalhos que não sigam as regras de entrega não serão corrigidos ou avaliados.**
- O vídeo deve demonstrar que você implementou e executou os exercícios.
- O vídeo funciona como uma exposição técnica do conteúdo, demonstrando sua capacidade de executar corretamente as tarefas solicitadas e **explicar tecnicamente o que está sendo realizado.**

Assim que terminar, salve seu trabalho em PDF nomeando o arquivo conforme a regra `nome1_sobrenome1_nome2_sobrenome2_PB.PDF` e poste como resposta ao Projeto de Bloco.

**Data de entrega:** terça, 15 dez 2026, 23:59

## Rubricas

### 1. Definir o domínio do sistema com EDA exploratória e API FastAPI autenticada como base
- O aluno escolheu um dataset com coluna de texto e coluna de intenção/categoria? (com pelo menos 500 amostras)
- O aluno documentou a fonte, licença e justificativa da escolha?
- O aluno inspecionou o dataset com shape, dtypes, describe() e análise de valores ausentes? (no notebook)
- O aluno produziu pelo menos 3 visualizações relevantes para o dataset escolhido?
- O aluno formulou pelo menos 3 hipóteses sobre as intenções dos usuários com base nos padrões observados? (documentadas no notebook)
- A API FastAPI está rodando com uvicorn e respondendo às 3 rotas exigidas?
- A rota POST /predict retorna 401 sem token e 200 com token válido? (comportamento correto de autenticação JWT)
- O DFD identifica entradas, saídas, trust boundaries e componentes da API?
- A análise CIA foi aplicada a pelo menos 3 componentes do sistema? (documentada)
- O repositório está público (ou acessível ao professor) com estrutura de pastas organizada?
- O README contém instruções de instalação e execução verificáveis sem conhecimento prévio do projeto?

### 2. Implementar análise estatística completa e controles OWASP Top 10 na API FastAPI auditada por ZAP
- O notebook contém heatmap de correlação produzido com seaborn?
- O aluno executou pelo menos um teste de hipótese formal com SciPy e interpretou o p-valor?
- Os resultados foram narrados em linguagem acessível, conectando as estatísticas às hipóteses do TP1?
- A API rejeita campos extras no body com status 422? (Pydantic extra='forbid' em funcionamento)
- As rotas que retornam recursos por ID verificam se o recurso pertence ao usuário autenticado? (proteção BOLA)
- Os headers HSTS, X-Frame-Options e X-Content-Type-Options estão presentes nas respostas da API?
- O endpoint POST /auth/token retorna 429 após exceder o limite de requisições configurado?
- O limite escolhido e a justificativa técnica estão documentados no README ou nos comentários do código?
- O relatório ZAP exportado está presente no repositório ou entregue como anexo?
- Para cada finding Medium ou High, há um documento com: o que é, por que é um problema e o que foi feito? (corrigido ou aceito com justificativa)
- O relatório de EDA possui as seções: problema, dados, análise, insights e próximos passos?
- O relatório conecta os insights da análise estatística à pergunta de classificação que vem no TP3?

### 3. Consolidar o sistema estatístico e a API segura documentando a transição para a fase preditiva
- O notebook contém o pipeline completo: pré-processamento → LinearRegression → regressão múltipla?
- As métricas R² e RMSE estão calculadas e interpretadas no contexto do problema?
- A seção de limitações explica por que a regressão não resolve a tarefa de classificação de intenções? (com argumentos técnicos)
- A suite pytest tem pelo menos 5 casos de segurança cobrindo autenticação, BOLA, entradas inválidas e rate limiting?
- O workflow GitHub Actions está configurado e roda os testes automaticamente? (arquivo .yml presente no repositório)
- Todos os testes passam com pytest tests/ -v?
- O documento de pergunta de classificação define as classes/intenções com distribuição no dataset?
- O documento justifica a escolha de ML supervisionado em vez de abordagens estatísticas? (com argumentos baseados nos dados)
- O plano T2 especifica o modelo candidato, a estratégia de feature engineering e a justificativa técnica?
- O colega adversário foi identificado e a URL/IP da API alvo está registrado?
- O checklist de segurança da API confirma que todos os findings ZAP Medium/High foram resolvidos?
- A especificação OpenAPI (/docs) está acessível e documenta todos os endpoints com schemas de entrada e saída?

### 4. Avaliar a postura de segurança da API adversária com pentest documentado e sistema agêntico completo
- O aluno treinou o classificador de intenções utilizando o pipeline do scikit-learn (TF-IDF + estimador) e otimizou os hiperparâmetros com GridSearchCV?
- O aluno calculou e interpretou corretamente as métricas de avaliação, incluindo matriz de confusão, F1-score por classe e ROC-AUC?
- O aluno comparou o desempenho do modelo com uma baseline simples, justificando adequadamente se o modelo obteve aprendizado útil?
- O aluno implementou o endpoint POST /classify na API FastAPI, recebendo texto, exigindo autenticação JWT e retornando a intenção e a probabilidade?
- O aluno serializou o modelo treinado no repositório e garantiu seu carregamento correto durante a inicialização da API?
- O aluno construiu o agente autônomo utilizando Agent, Runner e implementou a @function_tool para consumir o endpoint /classify?
- O aluno demonstrou uma interação de pelo menos três turnos, comprovando a capacidade do agente de reconhecer diferentes intenções e responder adequadamente?
- O aluno documentou no log de pentest a execução de ao menos dois ataques JWT utilizando jwt_tool, apresentando método, resultado e evidência?
- O aluno executou e documentou o reconhecimento ativo, listando os endpoints descobertos com Kiterunner e as portas/serviços identificados com Nmap?
- O aluno realizou e documentou testes de autorização quebrada (BOLA/BFLA/IDOR) e fuzzing de parâmetros utilizando ferramentas como Burp Intruder ou Wfuzz?
- O aluno estruturou adequadamente o log parcial de pentest por tipo de ataque, incluindo método, payloads, respostas recebidas e evidências comprobatórias?
- O aluno elaborou uma avaliação preliminar no log, incluindo hipóteses fundamentadas sobre as vulnerabilidades suspeitas a serem exploradas na próxima fase?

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
