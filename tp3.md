# Projeto de Bloco: Análise e Segurança de Agentes de IA - TP3

## Contexto do projeto
Olá! O TP3 é diferente dos outros, ele marca a virada do projeto.

Você está encerrando o Trimestre 1: a análise estatística está quase completa, a API FastAPI está blindada e auditada. Ao mesmo tempo, você está começando o Trimestre 2: em breve você vai treinar um modelo de classificação e, em paralelo, vai começar a atacar a API de um colega.

Neste TP, o seu trabalho não é adicionar novas funcionalidades ao sistema — é consolidar o que foi construído, documentar as limitações do que foi feito até agora e planejar com precisão o que vem a seguir. O entregável de TP3 é o pivô: o momento em que você demonstra que entendeu o problema analítico profundamente e está pronto para resolvê-lo com machine learning. Desenvolva as tarefas abaixo.

## Tarefas

### 1. Regressão linear e análise do modelo
#### Implemente um modelo de **regressão linear** utilizando os dados trabalhados no projeto. Como o problema principal do projeto é de classificação, defina uma **variável numérica** que possa ser utilizada como variável alvo da regressão, como quantidade de palavras do texto, comprimento da mensagem, frequência de determinados termos, score de sentimento ou outra variável numérica derivada do dataset. Treine o modelo e avalie seu desempenho utilizando as métricas **R²** e **RMSE**. Em seguida, analise os erros do modelo por meio de um **Residual Plot** e de um **Q-Q Plot**. Ao final, documente o experimento explicando qual variável foi escolhida como alvo, quais variáveis foram utilizadas como entrada, o significado dos resultados de R² e RMSE e quais limitações foram identificadas a partir das métricas e da análise dos resíduos. Explique também por que esse modelo de regressão não representa diretamente o problema principal de classificação de intenções do projeto.

### 2. Formalização do problema de classificação
#### Formalize o problema de Machine Learning que será utilizado no projeto considerando a seguinte pergunta: **Dado o texto de uma mensagem de atendimento ao cliente, qual é a intenção do usuário?** Defina claramente qual será a **variável de entrada (X)** e qual será a **variável alvo (y)** do modelo. Identifique e documente todas as **classes de intenção** que o modelo deverá prever e apresente a **quantidade e o percentual de exemplos de cada classe no dataset**. Utilize uma tabela e/ou gráfico para demonstrar essa distribuição e indique se existem classes significativamente mais frequentes que outras. Por fim, explique por que esse problema deve ser tratado como um problema de **classificação** e por que a **regressão linear não é adequada** para prever diretamente as intenções dos usuários.

### 3. Testes automatizados de segurança da API
#### Complete a suíte de testes automatizados da API utilizando **pytest** e o **TestClient do FastAPI**. Implemente **pelo menos 5 testes de segurança**, contemplando obrigatoriamente os seguintes aspectos:
- **Autenticação**: verificar o comportamento da API para credenciais válidas e/ou inválidas;
- **Autorização/BOLA**: verificar que um usuário autenticado não consegue acessar recursos pertencentes a outro usuário;
- **Validação de entrada**: verificar que entradas inválidas ou campos adicionais não permitidos pelos modelos Pydantic sejam rejeitados;
- **Rate limiting**: verificar que, após ultrapassar o limite de requisições configurado, a API retorne a resposta correspondente ao bloqueio;
- **Rota protegida**: verificar que uma rota que exige autenticação não possa ser acessada sem um token válido.
#### Os testes devem verificar explicitamente os status codes e, quando relevante, o conteúdo das respostas. Organize os testes no diretório tests/ e execute: pytest tests/ -v. Todos os testes implementados devem finalizar com sucesso. Caso seja necessário alterar o código da API para que os controles de segurança funcionem corretamente, documente brevemente as alterações realizadas.

### 4. Integração dos testes com GitHub Actions
#### Configure um pipeline de **Integração Contínua (CI)** utilizando **GitHub Actions** para executar automaticamente a suíte de testes do projeto. Crie um arquivo de workflow dentro de: .github/workflows/. O workflow deve ser executado automaticamente a cada **push** realizado no repositório e deve, no mínimo:
1. obter o código do repositório;
2. configurar a versão do Python utilizada pelo projeto;
3. instalar as dependências;
4. executar pytest tests/ -v;
5. finalizar com erro caso qualquer teste falhe.
#### Faça um push para o GitHub e execute o workflow com sucesso.

### 5. Auditoria final de segurança com OWASP ZAP
#### Execute uma **auditoria final de segurança da API utilizando OWASP ZAP** com a aplicação FastAPI em execução.
#### Analise os alerts/findings identificados pelo ZAP e corrija todos os findings classificados como Medium ou High. Para cada finding encontrado nessas severidades, documente:
- o finding identificado pelo ZAP;
- a severidade;
- por que o problema representa um risco para a aplicação;
- qual alteração foi realizada para corrigi-lo;
- evidência de que o problema não permanece após a correção. Indique com comentários no código-fonte onde o problema foi resolvido.
#### A API deverá disponibilizar uma documentação interativa funcional em **/docs**, contendo, para as principais rotas, descrição da operação, parâmetros ou corpo esperado, possíveis respostas e indicação dos mecanismos de autenticação quando aplicáveis.
#### Entregue também o **relatório final do ZAP** utilizado na auditoria.

### 6. Planejamento do modelo de classificação e do teste adversarial
#### Produza o documento de planejamento chamado planejamento_tp3.md da próxima etapa do projeto. O documento deve apresentar três definições:
1. **Modelo candidato**: escolha pelo menos um algoritmo de classificação que poderá ser utilizado para prever a intenção das mensagens, como **Regressão Logística** ou **SVM**. Explique brevemente por que o algoritmo é adequado para o problema.
2. **Estratégia de representação do texto**: defina o **CountVectorizer** como técnica para transformar os textos em atributos numéricos que possam ser utilizados pelo modelo. Explique o motivo da escolha.
3. **Alvo para o teste adversarial**: informe a **URL ou endereço IP da API da sua equipe** que será utilizada como alvo autorizado durante as atividades de pentest previstas no TP4/TP5.

## Entrega
Sua entrega deve ser realizada em um repositório git. O repositório deve estar público ou acessível para o e-mail do professor. No GitHub, o nome do repositório deve ser nome1_nome2..._tp3 onde nomeX representa o primeiro nome de cada aluno. O repositório do TP3 deve ser criado a partir de um clone do repositório do TP2 com as modificações necessárias para atender todas as questões e regras do TP3. A estrutura do repositório deve conter os seguintes diretórios e arquivos:

**Diretório Raiz**: deve conter o arquivo README.md com o objetivo do projeto, instruções de instalação, instruções de execução da API, instruções para criação/população do banco de dados, instruções para execução dos testes e estrutura de pastas do projeto.

**Diretório data**: deve conter o arquivo .csv contendo o Customer Support Ticket Dataset utilizado no projeto.

**Diretório eda**: deve conter exatamente um arquivo chamado eda_tp3.ipynb com o EDA completo do projeto. O notebook deve conter todas as etapas solicitadas do TP1, TP2 e TP3.

**Diretório fastapi**: deve conter todo o código-fonte da aplicação FastAPI. A aplicação deve contemplar todos os itens solicitados no TP1, TP2 e TP3.

**Arquivo fastapi/database.db**: deve conter o banco de dados SQLite utilizado pela aplicação, com usuários e recursos de exemplo pertencentes a usuários diferentes.

**Arquivo fastapi/sqlite_database.py**: deve conter o código necessário para criação e população inicial do banco de dados.

**Arquivo fastapi/sqlite_populate.py**: deve conter o código necessário para popular o banco de dados.

**Diretório tests**: deve conter os testes automatizados implementados com pytest.

**Diretório zap**: deve conter o relatório exportado pelo OWASP ZAP após a execução do scan passivo da API.

**Diretório zap/scan_passivo_zap_TP3.md**: deve conter um documento com a análise dos findings Medium e High encontrados pelo OWASP ZAP. Caso não existam findings Medium ou High, essa informação deve ser explicitamente documentada.

**Diretório .github/workflows/**: deve conter o workflow implementado com GitHub Actions solicitado nos exercícios.

**Diretório others**: deve conter o documento de planejamento planejamento.md.

No Moodle, deve ser anexado um arquivo PDF contendo as seguintes informações:
- Nome completo dos integrantes do grupo
- Link para o repositório Git do projeto

## Rubricas

### 3. Consolidar o sistema estatístico e a API segura documentando a transição para a fase preditiva
- O aluno implementou no notebook uma regressão linear com uma variável alvo numérica derivada do dataset, documentando a variável alvo, as variáveis de entrada e o processo de treinamento do modelo?
- O aluno apresentou a análise da regressão incluindo R², RMSE, Residual Plot e Q-Q Plot, interpretando os resultados e discutindo as limitações do modelo e o motivo de ele não representar diretamente o problema de classificação de intenções?
- O aluno formalizou o problema definindo com clareza a pergunta de classificação, a variável de entrada X e a variável alvo y, e identificando todas as classes de intenção a serem previstas pelo modelo?
- O aluno apresentou a distribuição das classes com quantidade e percentual de exemplos por intenção via tabela e/ou gráfico, analisando a presença de classes significativamente mais frequentes?
- O aluno construiu a suíte no pytest com pelo menos 5 testes de segurança utilizando TestClient para cobrir autenticação, autorização/BOLA, validação de entrada, rate limiting e acesso a rota protegida?
- O aluno organizou os testes no diretório tests/ para verificar explicitamente status codes e respostas relevantes, garantindo que todos finalizem com sucesso ao executar pytest tests/ -v?
- O aluno configurou o workflow do GitHub Actions no diretório .github/workflows/ para execução automática a cada push, realizando o checkout do código, configuração do ambiente Python e instalação de dependências?
- O aluno estruturou o pipeline de CI/CD para executar pytest tests/ -v com falha automatizada em caso de erro nos testes, apresentando evidência de uma execução bem-sucedida do workflow no GitHub?
- O aluno realizou a auditoria final com OWASP ZAP, documentando todos os achados (findings) de severidade Média ou Alta, incluindo análise de risco, correção efetuada e evidência de eliminação da vulnerabilidade?
- O aluno disponibilizou a interface /docs funcional e documentada com a descrição de operações, entradas, respostas e autenticação, além de entregar o relatório final da auditoria do OWASP ZAP?
- O aluno definiu e justificou tecnicamente pelo menos um modelo candidato de classificação, estabelecendo o CountVectorizer como estratégia de representação vetorial do texto e detalhando a escolha?
- O aluno registrou no planejamento o endereço IP ou URL da API da própria equipe que será utilizada como alvo autorizado para os testes adversariais das etapas subsequentes?