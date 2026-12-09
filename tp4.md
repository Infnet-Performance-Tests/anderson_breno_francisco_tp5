# Projeto de Bloco: Análise e Segurança de Agentes de IA - TP4

## Contexto do projeto
Olá! Chegamos a uma das etapas de preparação! A cada Teste de Performance (TP) você terá a oportunidade de praticar os conhecimentos adquiridos e receber feedbacks relevantes para o seu aprendizado.

Você vai fazer duas coisas em paralelo: construir a inteligência do sistema (o classificador de intenções e o agente autônomo) e atacar a API de um colega com as técnicas que está aprendendo em Análise de Vulnerabilidades e Pentest.

Do lado construtivo: você vai treinar o modelo que classifica a intenção do usuário, integrá-lo à API FastAPI como endpoint, e construir o primeiro agente que usa esse modelo como ferramenta. O sistema começa a ganhar inteligência real.

Do lado ofensivo: você vai executar reconhecimento ativo, testar JWT attacks, lançar fuzzing e injeção de SQL na API do colega. Cada ataque bem-sucedido (ou mal-sucedido) precisa ser documentado com evidências.

## Objetivo da entrega
Integrar o classificador de intenções treinado e o agente autônomo à API, e entregar o log parcial do pentest adversarial com ataques JWT, recon e injeção documentados. Este TP corresponde à competência integradora: **Integrar o classificador de intenções e o agente autônomo à API com pentest parcial cobrindo recon com Kiterunner e JWT attacks com jwt_tool.**

## Tarefas

### 1. Treinamento e avaliação do classificador de intenções
#### Treine o classificador de intenções com **Scikit-learn** usando o pipeline definido no TP3 (**TF-IDF + LogisticRegression ou SVM**). Avalie com **matriz de confusão**, **precision**, **recall**, **F1-score por classe** e **ROC-AUC**. Documente o desempenho e compare com uma **baseline simples** (ex: classificar sempre a classe mais frequente).

### 2. Endpoint POST /classify na API FastAPI
#### Adicione o endpoint **POST /classify** à API FastAPI: recebe um texto JSON, autentica via **JWT**, passa pelo modelo treinado e retorna a intenção prevista com a probabilidade. Salve o modelo com **joblib** ou **pickle** no repositório.

### 3. Otimização de hiperparâmetros com GridSearchCV
#### Configure o **GridSearchCV** para buscar os melhores hiperparâmetros do classificador (pelo menos 2 parâmetros, pelo menos 3 valores cada). Documente os melhores parâmetros encontrados e o ganho de desempenho.

### 4. Agente autônomo com OpenAI Agents SDK
#### Construa o agente com **OpenAI Agents SDK**: crie um **Agent** com system prompt adequado ao contexto de atendimento ao cliente, implemente a **@function_tool** que chama o endpoint /classify com o texto do usuário, e use **Runner.run** para executar o ciclo do agente. Demonstre um exemplo de conversa com **pelo menos 3 turnos**.

### 5. Ataques à API adversária
#### Escolha um grupo com API adversária e execute os ataques na API adversária e documente cada um:
- **a. JWT attacks**: use **jwt_tool** para executar **JWT None Attack** (remover assinatura), **Algorithm Confusion** (RS256→HS256) e **crack de segredo HS256** com wordlist. Documente o resultado de cada tentativa: funcionou, por que funcionou (ou por que não).
- **b. Reconhecimento ativo**: use **Kiterunner** para descoberta de endpoints de API (é a ferramenta principal — tem wordlists específicas para APIs REST). Complemente com **Nmap** (varredura de portas) e **Gobuster** (diretórios). Liste os endpoints descobertos e as tecnologias identificadas.
- **c. Autorização quebrada e fuzzing**: execute **A-B testing** entre duas contas de usuários para identificar **BOLA** (troca de IDs de recursos entre contas) e **BFLA** (acesso a funções administrativas com token não privilegiado). Use **Burp Intruder** para enumerar IDs de recursos e verificar **IDOR**. Execute fuzzing de parâmetros com **Wfuzz** ou **Burp Intruder** em busca de endpoints ocultos. Documente cada teste com: método, payload enviado, resposta recebida e avaliação preliminar.

### 6. Documentação dos 12 testes
#### Para cada um dos 12 testes, apresente a documentação de cada teste contendo:
- **Identificação**: número e nome do teste.
- **Alvo**: URL e endpoint testado.
- **Execução**: comando, requisição e payload utilizados.
- **Resposta**: código HTTP e conteúdo relevante retornado.
- **Evidência**: captura de tela ou arquivo de log comprovando a execução.
- **Conclusão**: funcionou, não funcionou, inconclusivo ou não aplicável, com justificativa técnica.
- Para os testes de reconhecimento, apresente também uma tabela consolidada dos endpoints, portas e tecnologias identificadas.

## Evidências obrigatórias
- **Notebook de classificação** com pipeline completo (TF-IDF + modelo), GridSearchCV, matriz de confusão, métricas por classe e comparação com baseline.
- **API FastAPI atualizada** com endpoint POST /classify funcionando, modelo serializado no repositório, e autenticação JWT no endpoint.
- **Código do agente** (script Python ou notebook) com Agent + Runner + @function_tool funcionando, e demonstração de conversa com 3 turnos documentada.
- **Log parcial de pentest** (arquivo .md na pasta pentest/ do repositório) com seções: JWT attacks (com jwt_tool), reconhecimento ativo (Kiterunner + Nmap), autorização quebrada (BOLA/BFLA/IDOR) e fuzzing — cada um com: método, resultado e evidência (curl output, screenshot de Burp, ou saída de terminal).

## Entrega
Sua entrega deve ser realizada em um repositório git. O repositório deve estar público ou acessível para o e-mail do professor tiago.xavier@prof.infnet.edu.br. No GitHub, o nome do repositório deve ser nome1_nome2..._tp4 onde nomeX representa o primeiro nome de cada aluno. O repositório do TP4 deve ser criado a partir de um clone do repositório do TP3 com as modificações necessárias para atender todas as questões e regras do TP4. A estrutura do repositório deve conter os seguintes diretórios e arquivos:

**Diretório Raiz**: deve conter o arquivo README.md com o objetivo do projeto, instruções de instalação, instruções de execução da API, instruções para criação/população do banco de dados, instruções para execução dos testes e estrutura de pastas do projeto.

**Diretório data**: deve conter o arquivo .csv contendo o Customer Support Ticket Dataset utilizado no projeto.

**Diretório eda**: deve conter exatamente um arquivo chamado eda_tp3.ipynb com o EDA completo do projeto. O notebook deve conter todas as etapas solicitadas do TP1, TP2, TP3 e TP4.

**Diretório fastapi**: deve conter todo o código-fonte da aplicação FastAPI. A aplicação deve contemplar todos os itens solicitados no TP1, TP2, TP3 e TP4.

**Diretório tests**: deve conter os testes automatizados implementados com pytest.

**Diretório zap**: deve conter o relatório exportado pelo OWASP ZAP após a execução do scan passivo da API.

**Diretório zap/scan_passivo_zap_TP3.md**: deve conter um documento com a análise dos findings Medium e High encontrados pelo OWASP ZAP. Caso não existam findings Medium ou High, essa informação deve ser explicitamente documentada.

**Diretório .github/workflows/**: deve conter o workflow implementado com GitHub Actions solicitado nos exercícios.

**Diretório others**: deve conter o documento de planejamento planejamento.md.

**Diretório pentest**: deve conter o PDF com a documentação completa e todos os arquivos gerados nos testes de segurança.

Assim que terminar, salve seu trabalho em PDF, nomeando o arquivo conforme a regra `nome_sobrenome_PB_TP4.PDF` e poste como resposta a este TP. O PDF de documentação de testes de segurança deve ter o nome no formato `Nome1_Nome2_Nome3...,PENTEST.PDF` onde NomeX é o primeiro de cada integrante do grupo. A identificação do grupo com a API adversária deve ser realizada no PDF de documentação de testes de segurança.

**Importante: trabalhos que não seguirem as regras de entrega não serão corrigidos.**

**Data de entrega:** quarta, 2 dez 2026, 23:59

## Rubricas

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
