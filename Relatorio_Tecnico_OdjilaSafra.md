# Relatório Técnico

## OdjilaSafra --- Seguro Paramétrico Agrícola

### Arquitectura, decisões funcionais, implementação realizada e plano de evolução

**Data de referência:** 15 de Dezembro de 2026\
**Projecto:** `nossa-seguros-mvp`\
**Contexto:** preparação do MVP para o Hackathon Protecção Rural ---
Seguro Paramétrico Agrícola, NOSSA Seguros / ITEL.

------------------------------------------------------------------------

## 1. Finalidade e âmbito deste relatório

Este documento consolida o estado conhecido do projecto OdjilaSafra:
objectivos, requisitos do desafio, decisões de produto, arquitectura
técnica, componentes implementados, resultados já testados, desenho
funcional do Laboratório de Simulação Histórica e trabalho ainda por
realizar.

Para evitar confusão entre implementação e intenção, o relatório
distingue:

-   **Implementado e testado:** funcionalidade cuja implementação e
    validação foram relatadas durante o desenvolvimento.
-   **Decidido/desenhado:** comportamento funcional acordado, mas cuja
    implementação não está confirmada.
-   **Planeado:** trabalho proposto para fases seguintes.
-   **Pendente de confirmação:** informação que não deve ser assumida
    como verdadeira sem documentação ou validação adicional.

Este relatório reflecte o contexto de desenvolvimento e os resultados
comunicados até à data de referência. Não substitui uma auditoria ao
repositório, ao banco de dados, ao protótipo Figma ou aos documentos
oficiais do hackathon.

## 2. Visão geral do produto

O OdjilaSafra é uma proposta de solução digital para seguro paramétrico
agrícola. O produto pretende permitir que agricultores contratem
protecção baseada em indicadores climáticos observáveis, com destaque
para a precipitação acumulada durante uma campanha ou período
contratual.

Ao contrário de um seguro agrícola tradicional baseado na avaliação
individual dos prejuízos, o seguro paramétrico utiliza condições e
indicadores previamente definidos na apólice. Quando os dados válidos
atingem o gatilho contratual, o motor determina a severidade e calcula a
indemnização segundo as regras aceites.

O MVP considera desde o início dois riscos:

1.  **Seca:** precipitação acumulada abaixo do limite contratual.
2.  **Excesso de chuva:** precipitação acumulada acima do limite
    contratual.

O produto deve ser explicável para o agricultor, configurável para a
seguradora e auditável nas suas decisões.

## 3. Requisitos do desafio e cobertura funcional pretendida

O desafio exige um MVP funcional que demonstre um processo de seguro
coerente, não apenas um protótipo visual. O fluxo de referência inclui:

1.  Registo de cliente e localização da exploração.
2.  Simulação de cobertura, prémio e possível indemnização.
3.  Aceitação das condições e simulação do pagamento do prémio.
4.  Emissão e consulta de apólice digital.
5.  Recepção ou simulação de dados climáticos externos.
6.  Demonstração de cenário sem activação e com activação.
7.  Cálculo automático da indemnização.
8.  Simulação do pagamento e notificação do cliente.
9.  Consulta do evento, regra aplicada e evidências no painel NOSSA.
10. Tratamento de falha de dados ou evento duplicado.

Os perfis funcionais previstos são:

-   **Cliente/agricultor:** registar-se, simular, aderir, consultar
    apólices, acompanhar indicadores e receber notificações.
-   **Gestor NOSSA:** configurar produto, consultar carteira e
    exposição, supervisionar eventos, excepções, indemnizações e
    pagamentos.
-   **Operador:** analisar casos encaminhados, registar decisões
    fundamentadas e manter o histórico de tratamento.

Também são relevantes os requisitos de segurança, segregação de
permissões, qualidade dos dados, rastreabilidade, prevenção de
duplicações, explicabilidade, tratamento de indisponibilidade e
documentação de limitações.

## 4. Decisões funcionais consolidadas

### 4.1. Riscos, indicador e período

-   Riscos cobertos desde o desenho inicial: seca e excesso de chuva.
-   Indicador principal: precipitação acumulada.
-   Período de análise: campanha, com possibilidade de análise por ano
    civil no Laboratório Histórico.
-   A cobertura é definida por apólice, localização, cultura e período.
-   O cálculo definitivo deve respeitar a janela contratual e a
    qualidade dos dados disponíveis.
-   A monitorização pode ser contínua, mas a decisão de indemnização
    deve ocorrer segundo o período e as regras definidos na apólice.

### 4.2. Métodos de severidade

Foram escolhidos dois métodos para estudo e comparação:

-   **Contínuo:** a severidade varia proporcionalmente entre o limite de
    activação e o limite de severidade máxima.
-   **Por escalões:** a severidade é atribuída segundo intervalos e
    percentagens predefinidos.

A comparação dos métodos deve utilizar os mesmos dados, capital,
localização, período e limites. A comparação é analítica; a apólice deve
identificar previamente o método contratual que determina o pagamento.

### 4.3. Modalidades de apólice

Foram definidas duas modalidades de serviço:

**Apólice Normal** - Monitorização da precipitação e dos indicadores
contratualmente relevantes. - Consulta de precipitação acumulada,
comparação com limites, histórico e alertas. - Não inclui recomendações
agrícolas.

**Apólice com Acompanhamento** - Inclui as funcionalidades da modalidade
Normal. - Acrescenta orientações preventivas para a produção, adaptadas
à cultura, localização, fase da campanha e indicadores climáticos. - O
serviço tem um custo adicional ao prémio normal. - O custo adicional
deve ser proporcional e sujeito a limite máximo configurável. - As
recomendações são orientativas e não substituem assistência técnica
especializada.

A modalidade não altera o capital seguro, os gatilhos, a severidade ou a
indemnização. Deve ficar registada na proposta, no pagamento e na
apólice. A alteração só é permitida antes da emissão.

### 4.4. Produto, planos e franquia/participação

Foi discutido um modelo comercial que separa:

1.  **Nível de protecção/capital seguro:** define o máximo
    contratualmente coberto.
2.  **Franquia ou participação do agricultor:** define a parte da
    indemnização calculada que fica a cargo do agricultor, conforme a
    estrutura contratual aprovada.

Foram considerados planos ilustrativos Básico, Intermédio e Avançado,
com capitais demonstrativos de 100.000 Kz, 200.000 Kz e 300.000 Kz.
Estes valores não constituem tarifas ou condições comerciais oficiais.

A abordagem escolhida para estudo foi a de equilíbrio entre
acessibilidade do agricultor e sustentabilidade financeira da
seguradora. Ficou recomendada a análise de franquia variável por plano e
risco, bem como o estudo comparativo de uma opção de 0%, sem decisão
comercial definitiva registada.

**Nota terminológica:** uma percentagem deduzida à indemnização bruta
aproxima-se tecnicamente de uma participação ou coparticipação. A
designação contratual de "franquia" deve ser validada pela equipa
actuarial/jurídica e, quando aplicável, pelo enquadramento regulatório.

A participação não deve ser aplicada antes de verificar a validade da
apólice, a qualidade dos dados, a activação e a indemnização bruta. O
acompanhamento agrícola não altera esta componente.

### 4.5. Fórmulas do motor de indemnização

Definições:

-   `CS`: capital seguro.
-   `P`: precipitação acumulada observada.
-   `Ts`: limite de activação para seca.
-   `Ls`: limite de severidade máxima para seca, com `Ls < Ts`.
-   `Te`: limite de activação para excesso de chuva.
-   `Le`: limite de severidade máxima para excesso, com `Le > Te`.
-   `S`: severidade entre 0 e 1.
-   `Ib`: indemnização bruta.
-   `F`: percentagem de participação/franquia, expressa entre 0 e 1.
-   `Il`: indemnização líquida.

**Seca --- severidade contínua**

\[ S_s =
```{=tex}
\begin{cases}
0, & P \geq Ts\\
(Ts-P)/(Ts-Ls), & Ls < P < Ts\\
1, & P \leq Ls
\end{cases}
```
\]

**Excesso de chuva --- severidade contínua**

\[ S_e =
```{=tex}
\begin{cases}
0, & P \leq Te\\
(P-Te)/(Le-Te), & Te < P < Le\\
1, & P \geq Le
\end{cases}
```
\]

**Indemnização bruta**

\[ Ib = CS `\times `{=tex}S \]

A indemnização bruta deve respeitar `0 ≤ Ib ≤ CS`.

**Método por escalões**

\[ Ib = CS `\times `{=tex}S\_{escalao} \]

Os limites dos escalões e as percentagens de severidade ainda precisam
de calibração e aprovação. Os exemplos de percentagens apresentados
durante a discussão são meramente ilustrativos.

**Participação/franquia percentual sobre a indemnização bruta**

\[ F_v = Ib `\times `{=tex}F \]

\[ Il = Ib `\times `{=tex}(1-F) \]

Deve verificar-se `0 ≤ Il ≤ Ib`. A participação é aplicada depois do
cálculo da indemnização bruta. A ausência de activação resulta em
indemnização zero. Dados insuficientes, contraditórios ou de qualidade
inadequada bloqueiam a decisão automática e podem exigir análise humana.

### 4.6. Regras de qualidade, decisão e auditoria

-   Não interpretar dados em falta como precipitação zero.
-   Não calcular/pagar automaticamente quando a cobertura temporal ou
    qualidade dos dados é insuficiente.
-   Prevenir eventos e importações duplicados.
-   Registar origem, localização, data, valor, unidade, versão dos dados
    e evidências utilizadas.
-   Registar parâmetros contratuais, versão das regras, resultados e
    decisões.
-   Encaminhar para análise humana os casos incompletos, contraditórios
    ou não previstos.
-   Preservar informação suficiente para reproduzir um cálculo.

## 5. Arquitectura técnica do backend

### 5.1. Stack tecnológica conhecida

O ambiente de desenvolvimento reportado é:

-   Sistema operativo: Windows.
-   Linguagem: Python 3.13.5 no ambiente virtual.
-   Framework API: FastAPI 0.167.0.
-   Servidor ASGI: Uvicorn 0.56.0.
-   ORM: SQLAlchemy 2.1.10.
-   Driver PostgreSQL: psycopg 3.3.10.
-   Configuração de ambiente: python-dotenv 1.2.4.
-   Base de dados: PostgreSQL 18.7.
-   Cliente de testes manuais: Postman.

O projecto está localizado em:

`C:\Users\lucio\Documents\Projetos\nossa-seguros-mvp`

A base de dados utilizada no desenvolvimento chama-se `nossa_seguros`.
As credenciais são mantidas fora do código, num ficheiro de ambiente
local. Não devem ser incluídas neste relatório nem partilhadas em
repositórios.

### 5.2. Estilo arquitectural

A solução foi organizada como um **backend monolítico modular**, com
separação por responsabilidades:

-   API/routes: endpoints HTTP.
-   Schemas: validação e estrutura dos dados de entrada/saída.
-   Models: entidades persistidas.
-   Services: regras de aplicação e operações de domínio.
-   Weather: integração com fontes meteorológicas.
-   Indicators: cálculo de indicadores.
-   Data quality: validação e registo de problemas de qualidade.
-   Historical analysis: comparação e análise histórica.
-   Rules engine / indemnity / policies / audit: áreas de domínio
    previstas para regras, indemnizações, apólices e auditoria.

Não foi adoptada uma arquitectura de microserviços. A opção é manter o
MVP mais simples de instalar, testar e demonstrar, sem impedir uma
evolução futura.

### 5.3. Estrutura de pastas conhecida

A estrutura reportada inclui:

``` text
backend/app/
  main.py
  api/routes/
    weather.py
  core/
    database.py
  models/
    base.py
    weather.py
    data_quality.py
  schemas/
    weather.py
  services/
    weather_service.py
    weather_import_service.py
    precipitation_service.py
    historical_comparison_service.py
  weather/
    open_meteo.py
  indicators/
    precipitation_indicators.py
  data_quality/
  historical_analysis/
  rules_engine/
  indemnity/
  policies/
  audit/
```

Esta árvore representa a estrutura conhecida durante o desenvolvimento;
não constitui uma listagem auditada do estado actual de todos os
ficheiros. Os módulos de `rules_engine`, `indemnity`, `policies` e
`audit` foram identificados como áreas da arquitectura, mas não se deve
concluir que todas as funcionalidades previstas nessas pastas já estejam
implementadas.

### 5.4. Persistência e modelo meteorológico

Foram implementados ou reportados:

-   Modelo `WeatherObservation`.
-   Modelo `DataQualityIssue`.
-   Restrição única para `(source, source_record_id)`, para evitar
    duplicação de registos da mesma origem.
-   Registo de problemas de qualidade, incluindo duplicações com valores
    conflituantes.
-   Schema de observação de precipitação com localização, coordenadas,
    data, valor, unidade, origem e fonte.
-   Campo `data_origin` com categorias `observed`, `reanalysis` e
    `simulated`, segundo o desenho reportado.

A validação de `data_origin` nos endpoints deve ser verificada no código
actual antes de se assumir que todas as categorias são aceites em todas
as rotas.

## 6. Integração meteorológica já realizada

### 6.1. Open-Meteo / ERA5

Foi implementada uma integração com dados históricos ERA5 através do
Open-Meteo, com:

-   Identificador de localização de demonstração: `LUANDA-001`.
-   Fonte: `OPEN_METEO_ERA5`.
-   Origem dos dados: `reanalysis`.
-   Fuso horário: `Africa/Luanda`.
-   Importação de precipitação diária.
-   Limite de 31 dias por pedido na operação reportada.

**Limitação:** ERA5 é reanálise, não observação directa de uma estação
INAMET. Deve ser identificado como tal e não apresentado como fonte
nacional oficial ou como medição local directa.

### 6.2. Endpoints meteorológicos reportados

-   `POST /weather/observations`: registar observação.
-   `POST /weather/import/open-meteo`: importar precipitação histórica
    do Open-Meteo/ERA5.
-   `GET /weather/campaign-summary`: obter resumo de precipitação de uma
    campanha.
-   `GET /weather/historical-comparison`: comparar a campanha com
    campanhas históricas homólogas.

Os caminhos e contratos exactos devem ser confirmados no código antes de
se produzir documentação de API definitiva.

### 6.3. Idempotência e conflitos

O serviço meteorológico foi desenvolvido para:

-   Criar observações.
-   Reconhecer duplicações exactas.
-   Evitar inserir novamente um registo já recebido.
-   Registar um `DataQualityIssue` quando a mesma chave de origem
    aparece com conteúdo conflituante.
-   Responder com HTTP 409 em caso de conflito reportado.

Durante o desenvolvimento foram resolvidos problemas de ligação à base
de dados, validação de pedidos, conflitos 409 e um erro de indentação em
`weather.py`.

## 7. Indicadores de precipitação implementados e resultados testados

O serviço de precipitação calcula, para uma janela:

-   Precipitação acumulada.
-   Número de dias válidos.
-   Número de dias em falta.
-   Duplicações.
-   Cobertura temporal.
-   Indicador de completude.
-   Máximo diário e respectiva data.
-   Máxima acumulação em três dias.
-   Máxima acumulação em cinco dias.
-   Dias secos (precipitação igual a zero).
-   Dias húmidos (precipitação superior a zero).

Quando a janela não está completa, os indicadores de distribuição são
marcados como indisponíveis, de acordo com o comportamento reportado.

O serviço de comparação histórica calcula campanhas homólogas, média
histórica, diferença e desvio. Foram também implementados indicadores de
défice de precipitação para seca e excesso relativo à média histórica.

### 7.1. Resultado de teste reportado

Para a localização de demonstração `LUANDA-001`, no período de
01/12/2025 a 07/12/2025:

-   Precipitação acumulada: 13,4 mm.
-   Dias válidos: 7/7.
-   Campanha completa: sim.
-   Máximo diário: 6,7 mm em 07/12/2025.
-   Máxima acumulação em três dias: 10,0 mm.
-   Máxima acumulação em cinco dias: 13,3 mm.
-   Dias secos: 1.
-   Dias húmidos: 6.

A comparação histórica reportada para 2015--2024 considerou dez
campanhas completas e obteve média de 13,08 mm. A diferença relativa
reportada foi +2,45%, com défice de seca de 0% e excesso relativo de
2,45%.

Estes resultados pertencem ao teste com a fonte ERA5 e à localização de
demonstração indicada. Não devem ser confundidos com os dados do CSV
INAMET de Calulo.

## 8. Ficheiro histórico INAMET recebido: `CaculoVS.csv`

Foi inspeccionado o ficheiro disponibilizado no projecto.

### 8.1. Estrutura observada

O ficheiro contém 12.784 linhas e sete colunas:

  Coluna            Tipo detectado     Observação
  ----------------- ------------------ --------------------------------------
  `Station Name`    Texto              `Calulo (Virtual Station)`
  `Lat.`            Numérico           -10.005
  `Lon.`            Numérico           14.906389
  `Land Id.`        Texto              `AGO`
  `Alt.`            Inteiro            350
  `Date`            Texto              Datas apresentadas como `DD/MM/YYYY`
  `Precipitation`   Numérico decimal   Valores entre 0 e 54,8

Não foram detectados valores nulos nas sete colunas durante a leitura
efectuada. O ficheiro apresenta uma única designação de estação, um
único conjunto de coordenadas e um único identificador territorial.

### 8.2. Estatísticas descritivas observadas

-   Primeira data apresentada: 01/01/1991.
-   Última data apresentada: 31/12/2025.
-   Número de registos: 12.784.
-   Média da coluna `Precipitation`: aproximadamente 2,262742.
-   Desvio-padrão: aproximadamente 5,093234.
-   Mínimo: 0.
-   Máximo: 54,8.
-   Mediana: 0.
-   Percentil 75: 1,1.

A sequência de datas aparenta representar uma série diária ao longo do
período indicado. A continuidade e unicidade das datas devem, contudo,
ser verificadas explicitamente pelo importador, em vez de serem
presumidas a partir da contagem de linhas.

### 8.3. Pendências de validação da fonte

Antes de utilizar o ficheiro no cálculo de indemnizações, é necessário
confirmar:

1.  Se a unidade de `Precipitation` é milímetro (mm).
2.  Se os valores são observações medidas, estimativas, dados
    reconstruídos ou resultados de uma estação virtual/modelo.
3.  Qual é a metodologia de geração da estação virtual.
4.  Se existem metadados adicionais, flags de qualidade ou convenções
    para valores ausentes.
5.  Se o uso dos dados está autorizado para desenvolvimento,
    demonstração e eventual utilização comercial, e quais são as
    condições de atribuição/licença.

O nome `Calulo (Virtual Station)` deve ser preservado. Até à confirmação
metodológica, não se deve apresentar esta série como medição directa de
uma estação física.

## 9. Laboratório de Simulação Histórica --- desenho funcional consolidado

### 9.1. Decisões confirmadas

-   **Campanhas:** suportar ano civil e campanha agrícola configurável.
-   **Histórico:** utilizar todo o período disponível nos ficheiros
    importados.
-   **Perfis com acesso:** Gestor NOSSA e Operador.
-   **Finalidade:** simulação e análise retrospectiva; não emitir
    pagamentos reais relativos a campanhas passadas.

### 9.2. Modo A --- Simulação de uma apólice numa campanha histórica

Fluxo previsto:

1.  Seleccionar estação/localização.
2.  Consultar a disponibilidade e qualidade do histórico.
3.  Seleccionar ano civil ou campanha agrícola e as datas.
4.  Configurar cultura, risco, capital, gatilho, severidade, método e
    eventual participação.
5.  Congelar os parâmetros antes do início do período simulado.
6.  Consultar as observações históricas.
7.  Validar a qualidade e cobertura temporal.
8.  Calcular precipitação acumulada e indicadores relevantes.
9.  Determinar activação e severidade.
10. Calcular indemnização bruta e líquida.
11. Guardar parâmetros, dados, versão das regras e resultado.

A configuração é hipotética. A simulação não representa uma apólice
realmente emitida nem um sinistro real.

### 9.3. Modo B --- Backtesting de várias campanhas

O utilizador define uma configuração de produto e executa as mesmas
condições em todas as campanhas elegíveis no histórico disponível.

Indicadores previstos:

-   Número de campanhas analisadas.
-   Campanhas com e sem activação.
-   Frequência de activação.
-   Indemnização por campanha.
-   Indemnização acumulada.
-   Indemnização média por campanha.
-   Maior indemnização observada.
-   Exposição máxima contratada hipoteticamente.
-   Comparação entre método contínuo e método por escalões.

Campanhas incompletas ou não elegíveis devem ser apresentadas
separadamente, com motivo de exclusão. Não podem ser contabilizadas como
campanhas sem activação.

### 9.4. Comparação de métodos

Os dois métodos serão aplicados aos mesmos dados e aos mesmos parâmetros
comparáveis. O relatório apresentará a diferença de resultados por
campanha e no conjunto histórico.

A comparação não deve escolher automaticamente o método mais barato. A
decisão de produto deve considerar adequação do risco, previsibilidade,
experiência do agricultor, sustentabilidade e validação actuarial.

### 9.5. Áreas de interface previstas

1.  **Dados históricos:** importação, estações, períodos, qualidade e
    histórico de importações.
2.  **Simulação de apólice:** configuração e execução de uma campanha.
3.  **Backtesting:** análise de várias campanhas e comparação de
    métodos.
4.  **Análise geográfica:** consulta e comparação de estações/regiões
    disponíveis.
5.  **Histórico e auditoria:** simulações anteriores, parâmetros,
    evidências e resultados.

### 9.6. Permissões previstas

  Operação                                 Gestor NOSSA   Operador
  ---------------------------------------- -------------- ----------
  Consultar dados históricos               Sim            Sim
  Consultar qualidade                      Sim            Sim
  Criar simulação                          Sim            Sim
  Executar backtesting                     Sim            Sim
  Comparar métodos                         Sim            Sim
  Consultar resultados                     Sim            Sim
  Alterar parâmetros oficiais do produto   Sim            Não
  Consultar auditoria                      Sim            Sim
  Apagar evidências de simulação           Não            Não

A autorização para importar ficheiros pode ser atribuída ao Gestor e a
operadores habilitados. A política final de permissões deve ser
implementada e testada.

## 10. Arquitectura proposta para o Laboratório Histórico

A integração deve reutilizar os serviços existentes de meteorologia,
precipitação, qualidade e indicadores. Não se pretende duplicar o modelo
de observações nem criar um segundo motor de precipitação.

A organização lógica proposta é:

``` text
backend/app/
  historical_analysis/
    csv_import_service.py
    historical_data_service.py
    campaign_service.py
    simulation_service.py
    backtesting_service.py

  api/routes/
    historical.py

  models/
    historical_station.py
    historical_import.py
    historical_simulation.py
```

Estes nomes são uma proposta de organização. Antes de criar módulos ou
modelos, deve-se inspeccionar a estrutura actual e reutilizar entidades
existentes quando apropriado.

Operações HTTP propostas:

  Método e rota                        Responsabilidade
  ------------------------------------ --------------------------------
  `POST /historical/import`            Importar ficheiro histórico
  `GET /historical/stations`           Consultar estações
  `GET /historical/availability`       Consultar períodos disponíveis
  `POST /historical/simulations`       Criar simulação de campanha
  `POST /historical/backtests`         Executar backtesting
  `GET /historical/simulations/{id}`   Consultar simulação
  `GET /historical/backtests/{id}`     Consultar relatório

As rotas são propostas e não devem ser consideradas implementadas.

### 10.1. Modelo de importação e proveniência

Cada importação deverá preservar, no mínimo:

-   Nome e identificação do ficheiro.
-   Data e utilizador responsável pela importação.
-   Identificação da fonte e da estação.
-   Coordenadas e altitude fornecidas.
-   Unidade original e unidade normalizada.
-   Intervalo temporal encontrado.
-   Quantidade de registos lidos, inseridos, ignorados e rejeitados.
-   Duplicações e conflitos detectados.
-   Resultado da validação e versão do processo de importação.

Cada observação deve manter a ligação à sua origem. O processo deve ser
idempotente e não deve substituir silenciosamente dados previamente
importados.

### 10.2. Campanhas e calendário

O modo ano civil usa um intervalo de 1 de Janeiro a 31 de Dezembro,
salvo quando o utilizador define explicitamente outro intervalo de datas
para a simulação.

O modo campanha agrícola permite definir data de início e fim, incluindo
campanhas que atravessam dois anos civis. A cultura e a localização
devem acompanhar a configuração.

Não se deve assumir que todas as culturas ou regiões partilham o mesmo
calendário agrícola. O calendário será configurável e os pressupostos
deverão ser registados na simulação.

## 11. Protótipo interactivo Figma Make

Foi decidido construir primeiro um protótipo interactivo para cobrir os
requisitos funcionais e validar os percursos dos três perfis,
respeitando o Design System fornecido pelo utilizador.

### 11.1. Etapas de prototipagem realizadas ou especificadas

-   **Prompt 01 --- Entrada, boas-vindas e autenticação:** estrutura
    inicial, selecção de perfis Cliente/Gestor/Operador, autenticação
    demonstrativa, encaminhamento e sessão.
-   **Prompt 02 --- Registo e perfil do agricultor:** dados do
    agricultor, exploração, cultura, área, localização, mapa,
    confirmação e perfil.
-   **Prompt 03 --- Simulação do seguro:** escolha de exploração,
    cultura, localização, campanha, risco, capital, gatilhos, prémio e
    possíveis indemnizações.
-   **Prompt 04 --- Adesão, pagamento e emissão:** elegibilidade,
    condições, aceitação, pagamento demonstrativo, emissão e consulta de
    apólice.
-   **Actualização do Prompt 04 --- Modalidades:** Apólice Normal e
    Apólice com Acompanhamento.
-   **Prompt 05 --- Monitorização e acompanhamento agrícola:**
    indicadores de precipitação, qualidade, alertas e recomendações
    segundo a modalidade.
-   **Prompt 06 --- Gestão de sinistros e motor de indemnizações:**
    regras para seca/excesso, cálculo, encaminhamento humano, operador,
    auditoria e testes.

O Prompt 01 foi descrito pelo utilizador como excepcional. Os prompts
seguintes foram fornecidos ao longo do trabalho. O estado exacto de
implementação e validação de cada prompt deve ser confirmado no projecto
Figma; o Prompt 06 foi fornecido, mas não existe confirmação de
conclusão no contexto consolidado.

### 11.2. Critérios de interface definidos

-   Respeitar o Design System e a identidade visual fornecidos.
-   Preservar o logótipo original da NOSSA Seguros.
-   Manter a palavra `OdjilaSafra` com os caracteres uniformes, sem
    alterações tipográficas indevidas.
-   Interface simples, elegante, acessível e responsiva.
-   Evitar scroll desnecessário no login e overflow horizontal.
-   Sidebar fixa em desktop, com scroll independente do conteúdo
    principal.
-   Navegação móvel adaptada.
-   Não mostrar fórmulas ou cálculos técnicos internos na experiência do
    agricultor.
-   Apresentar valores finais e explicações compreensíveis.
-   Não apresentar recomendações agrícolas na Apólice Normal.
-   Não tratar recomendações da modalidade com Acompanhamento como
    aconselhamento técnico profissional.
-   Manter transparência sobre pagamentos e operações demonstrativas nos
    pontos em que isso é necessário, sem poluir todas as telas com
    etiquetas repetidas.
-   Preservar funcionalidades já aprovadas ao aplicar correcções.

O Laboratório Histórico deverá ser integrado no painel interno
Gestor/Operador, sem reconstruir as áreas já aprovadas.

## 12. Segurança, auditoria e governação dos dados

O desenho do produto prevê:

-   Credenciais fora do código e protegidas por variáveis de ambiente.
-   Separação de permissões por perfil.
-   Validação de dados de entrada.
-   Registo de operações, erros, alterações de estado e decisões
    humanas.
-   Identificação da origem e versão dos dados meteorológicos.
-   Evidências reproduzíveis para cada cálculo.
-   Prevenção de duplicações.
-   Bloqueio de decisões automáticas quando a qualidade dos dados é
    insuficiente.
-   Uso de dados fictícios, sintéticos ou autorizados na demonstração.
-   Documentação de dependências, custos, licenças, pressupostos e
    limitações.

Ainda é necessário verificar e completar autenticação real, autorização
no backend, política de retenção, protecção de dados em repouso e em
trânsito, gestão de segredos e testes de segurança. O protótipo visual
de perfis não equivale a controlo de acesso seguro no servidor.

## 13. Limitações e riscos conhecidos

### 13.1. Risco de base

O indicador de precipitação numa estação ou série de referência pode não
representar exactamente as condições vividas numa exploração agrícola.
Assim, pode existir perda real sem activação do gatilho, ou activação
sem perda proporcional na exploração.

A mitigação deve considerar localização, distância à estação, fontes
complementares, calibração dos limites, comunicação clara e processo de
reclamação/análise.

### 13.2. Qualidade e representatividade

Uma série histórica longa não é automaticamente uma série adequada. A
qualidade, a metodologia de obtenção, a continuidade, a unidade, a
localização e a representatividade precisam de ser verificadas.

### 13.3. Prémio e sustentabilidade

A indemnização histórica não é suficiente para determinar um prémio
sustentável. A tarifação deve considerar, entre outros elementos,
frequência e severidade dos eventos, exposição, custos operacionais,
despesas, resseguro, incerteza, margem de segurança e enquadramento
actuarial.

### 13.4. Limites contratuais

Os limiares, escalões, capitais, franquias/participações e prémios
apresentados como exemplos não são tarifas oficiais da NOSSA. Necessitam
de calibração e validação actuarial, jurídica e comercial.

### 13.5. Fontes meteorológicas

A estratégia definida privilegia a validação com INAMET. GGPEN pode
apoiar componentes geoespaciais/satélite. CHIRPS e Copernicus/ERA5 são
fontes complementares para histórico, lacunas e testes, sujeitos a
condições de uso. A fonte usada deve ser identificada correctamente em
cada observação e resultado.

## 14. Estado consolidado do projecto

  -----------------------------------------------------------------------
  Área                                Estado conhecido
  ----------------------------------- -----------------------------------
  Ligação PostgreSQL                  Implementada e testada

  Estrutura inicial de modelos        Implementada e testada
  meteorológicos                      

  Registo de observações              Implementado e testado

  Prevenção de duplicações exactas    Implementada e testada

  Registo de duplicações              Implementado e testado
  conflituantes                       

  Importação Open-Meteo/ERA5          Implementada e testada

  Resumo de campanha                  Implementado e testado

  Indicadores diários, 3 e 5 dias     Implementados e testados

  Comparação histórica                Implementada e testada

  Indicadores de défice/excesso       Implementados e testados

  Fórmulas funcionais de indemnização Desenhadas; implementação completa
                                      não confirmada

  Motor integrado de sinistros        Desenhado; implementação completa
                                      não confirmada

  Apólices, pagamentos e notificações Não confirmados como implementados
  no backend                          

  Protótipo Figma                     Prompts e fluxos especificados;
                                      validação final por etapa pendente

  Importação CSV INAMET               Ficheiro inspeccionado; importador
                                      ainda por implementar

  Laboratório de Simulação Histórica  Desenho funcional consolidado;
                                      ainda por implementar

  Backtesting multi-campanha          Planeado

  Painel histórico e relatórios       Planeados

  Autenticação/autorização de         Não confirmadas como concluídas
  produção                            

  Testes automatizados abrangentes    Pendentes de confirmação
  -----------------------------------------------------------------------

## 15. Plano de trabalho recomendado

### Fase 1 --- Fechar validação dos dados INAMET

1.  Obter documentação do CSV.
2.  Confirmar unidade e significado da precipitação.
3.  Confirmar a natureza da estação virtual e metodologia.
4.  Verificar datas, continuidade, duplicações, valores e flags de
    qualidade.
5.  Confirmar condições de utilização e atribuição da fonte.

**Critério de saída:** especificação de importação aprovada e dados
caracterizados sem ambiguidades críticas.

### Fase 2 --- Importação e gestão histórica

1.  Inspeccionar o código actual e o esquema da base de dados.
2.  Definir como as estações históricas se relacionam com as
    localizações existentes.
3.  Implementar importação CSV idempotente.
4.  Validar unidade, datas, localização e qualidade.
5.  Registar proveniência e relatório de importação.
6.  Testar reimportação e conflitos.

**Critério de saída:** ficheiro de Calulo importado sem duplicações, com
relatório de qualidade e rastreabilidade.

### Fase 3 --- Simulação de uma campanha

1.  Implementar selecção de estação e período.
2.  Suportar ano civil e campanha agrícola.
3.  Reutilizar indicadores de precipitação.
4.  Integrar regras de seca e excesso.
5.  Calcular os métodos contínuo e por escalões.
6.  Aplicar participação contratual, se configurada.
7.  Guardar simulação e evidências.

**Critério de saída:** resultados reproduzíveis para campanhas completas
e bloqueio correcto de campanhas não elegíveis.

### Fase 4 --- Backtesting

1.  Definir campanhas elegíveis no histórico.
2.  Executar produto/configuração em todas as campanhas.
3.  Calcular frequência, severidade e indemnizações.
4.  Comparar métodos.
5.  Separar campanhas completas, incompletas e excluídas.
6.  Gerar relatório e indicadores de exposição.

**Critério de saída:** relatório reproduzível, com pressupostos
explícitos e sem classificar dados ausentes como ausência de risco.

### Fase 5 --- Interface, permissões e auditoria

1.  Integrar o Laboratório no painel Gestor/Operador.
2.  Implementar permissões reais no backend.
3.  Apresentar relatórios e gráficos.
4.  Consultar e reproduzir simulações anteriores.
5.  Testar erros, indisponibilidade e duplicações.
6.  Documentar instalação, configuração e limitações.

### Fase 6 --- Fecho do ciclo do seguro

Completar e validar o processo de ponta a ponta:

-   registo do agricultor;
-   simulação e adesão;
-   emissão de apólice;
-   monitorização;
-   activação e criação de sinistro;
-   cálculo e aprovação;
-   pagamento demonstrativo;
-   notificação;
-   painel e auditoria.

O Laboratório Histórico reforça a calibração e demonstração, mas não
substitui o fluxo operacional de uma apólice vigente.

## 16. Critérios globais de aceitação do MVP

O MVP deverá ser considerado funcionalmente demonstrável quando:

1.  Um cliente fictício consegue registar-se e associar uma exploração.
2.  Consegue simular e aderir a uma apólice com condições
    compreensíveis.
3.  A apólice é emitida e consultável.
4.  O sistema importa ou recebe dados meteorológicos com origem
    identificada.
5.  A monitorização distingue dados completos de dados insuficientes.
6.  O motor demonstra cenários de seca e excesso de chuva.
7.  A indemnização é calculada de forma reproduzível e limitada ao
    capital.
8.  Duplicações não provocam pagamentos duplicados.
9.  Casos excepcionais podem ser analisados por um Operador.
10. O pagamento demonstrativo actualiza o estado e gera registo de
    auditoria.
11. O Gestor consulta carteira, eventos, exposição e pagamentos.
12. O Laboratório Histórico executa simulações e backtesting sobre dados
    INAMET validados.
13. A origem, limitações e natureza demonstrativa dos dados e operações
    são comunicadas correctamente.

## 17. Glossário

-   **Seguro paramétrico:** seguro cuja activação e indemnização
    dependem de indicadores e condições definidos contratualmente.
-   **Gatilho/limite de activação:** valor do indicador que determina se
    o risco contratual foi activado.
-   **Severidade:** grau de intensidade do evento, utilizado para
    determinar a indemnização.
-   **Capital seguro:** limite máximo de cobertura contratual.
-   **Indemnização bruta:** valor calculado antes da aplicação de
    eventual participação/franquia.
-   **Indemnização líquida:** valor a pagar após a participação
    contratual do agricultor.
-   **Reanálise:** reconstrução histórica de condições meteorológicas
    através de modelos e observações assimiladas; não equivale
    necessariamente a medição local directa.
-   **Backtesting:** aplicação retrospectiva de regras ou configurações
    a dados históricos para avaliar o seu comportamento.
-   **Risco de base:** diferença entre o evento paramétrico medido e a
    perda real da exploração.

------------------------------------------------------------------------

## 18. Conclusão

O projecto já dispõe de uma base técnica funcional para recolha,
armazenamento, importação e análise de precipitação, incluindo
integração de reanálise ERA5, indicadores de campanha e comparação
histórica. Também existe um desenho funcional abrangente para o produto,
os perfis, as modalidades, o motor de indemnização, a gestão de
sinistros e o Laboratório de Simulação Histórica.

A próxima prioridade técnica é validar a semântica e a qualidade do
ficheiro INAMET `CaculoVS.csv` e, em seguida, implementar a sua
importação com proveniência e idempotência. Só depois se deve avançar
para simulação de campanhas e backtesting, reutilizando os serviços
meteorológicos já existentes.

O objectivo final é demonstrar um ciclo de seguro paramétrico completo,
com regras explicáveis, dados rastreáveis, decisões auditáveis e
limitações claramente documentadas.

------------------------------------------------------------------------

**Fim do relatório.**
