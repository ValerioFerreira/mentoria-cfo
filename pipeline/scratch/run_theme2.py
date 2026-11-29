import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEME2_TEXT = """## Teoria geral do Estado (direito-constitucional/teoria-geral-estado)

### Teoria geral do Estado e a Federação Brasileira — `direito-constitucional/teoria-geral-estado-federacao-brasileira`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 85)
- **Erros de conteúdo**: Nenhum. Conceituação impecável dos três elementos constitutivos do Estado (povo, território e governo soberano), das formas de Estado, formas de governo e regimes políticos, bem como da federação brasileira sob o art. 18 da CF/88.
- **Lacunas**: Nenhuma. O texto aborda a distinção entre soberania (atributo da República Federativa do Brasil no plano internacional) e autonomia (atributo dos entes federativos no plano interno: auto-organização, autogoverno, autolegislação e autoadministração).
- **Didática**: Muito clara. Contudo, as tipologias do federalismo (por agregação vs. desagregação; centrípeto vs. centrífugo; dual vs. cooperativo; simétrico vs. assimétrico) podem ser esquematizadas em um quadro sinóptico de fácil retenção.
- **Como eu explicaria**: Ensinaria a formação e a tipologia da Federação Brasileira com a "Regra do Movimento Centrífugo":
  - *Origem da Federação no Brasil*: Formou-se por **Desagregação / Segregação (Movimento Centrífugo)**. O Brasil era um Estado Unitário no Império (1824) que se descentralizou de dentro para fora em 1891 para criar os Estados federados. É o oposto dos EUA, que nasceram por **Agregação (Movimento Centrípeto)**, unindo 13 colônias soberanas independentes.
  - *Tipologia da Federação Brasileira*:
    - Quanto à concentração de poder: Federalismo Centrífugo (busca descentralizar);
    - Quanto à repartição de competências: Federalismo de Cooperação ou Cooperativo (competências comuns e concorrentes dos arts. 23 e 24, abandonando o modelo dual estanque);
    - Quanto ao equilíbrio: Federalismo Assimétrico (busca reduzir disparidades socioeconômicas regionais, conforme o art. 3º, III da CF);
    - Quanto aos níveis: Federalismo de Terceiro Grau ou Trino (União, Estados e Municípios dotados de autonomia política federativa, figura singular no direito comparado).
  - Referências: CF/88, arts. 1º e 18; Dalmo de Abreu Dallari (*Elementos de Teoria Geral do Estado*); Michel Temer (*Elementos de Direito Constitucional*).
- **Forma**: Excelente formatação com destaque para as 4 capacidades da autonomia política.
- **Fixação**: 3 questões bem escolhidas (tec_2900758, tec_3143753, tec_3298554), gabaritos B, B e A plenamente comentados.
- **Sugestão de ação**: MANTER.

### Estados federados e o Distrito Federal — `direito-constitucional/estados-federados-distrito-federal`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Exatidão na caracterização do Poder Constituinte Decorrente dos Estados (art. 25), nas regras das Assembleias Legislativas (art. 27), no processo de criação de regiões metropolitanas (§ 3º) e na natureza anômala/híbrida do Distrito Federal (art. 32).
- **Lacunas**: Nenhuma. Aborda os limites do subsídio dos Deputados Estaduais (até 75% dos Deputados Federais) e o modelo de subordinação e custeio das forças de segurança do DF.
- **Didática**: A tabela de contraste entre Estados e DF auxilia substancialmente a absorção das peculiaridades distritais.
- **Como eu explicaria**: Sistematizaria o regime híbrido do Distrito Federal na regra do *"DF = Estado + Município - Municípios"*:
  - O DF acumula as competências legislativas e materiais reservadas aos Estados e aos Municípios (art. 32, § 1º);
  - É expressamente **vedada** a sua divisão em Municípios (art. 32, *caput*);
  - Não possui Constituição, mas **Lei Orgânica**, votada em dois turnos com intervalo mínimo de 10 dias e aprovada por 2/3 dos membros da Câmara Legislativa do DF;
  - Não possui Prefeito nem Vereadores: possui Governador e Deputados Distritais;
  - *A "Pegadinha Tripla" das Forças de Segurança e Justiça do DF*:
    - Polícia Civil, Polícia Penal, Polícia Militar e Corpo de Bombeiros Militar do DF: são **organizados e mantidos pela União** (art. 21, XIV), mas **subordinados ao Governador do Distrito Federal** (art. 144, § 6º);
    - Poder Judiciário do DF (TJDFT) e Ministério Público do DF e Territórios (MPDFT): são **organizados e mantidos pela União** (art. 21, XIII), integrando a estrutura orgânica federal.
  - Referências: CF/88, arts. 21, XIII e XIV; art. 25, 27 e 32; STF ADI 3.306/DF.
- **Forma**: Padrão técnico irrepreensível.
- **Fixação**: 3 questões representativas (tec_2900716, tec_2984635, tec_3075146), gabaritos B, E e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Municípios: organização, competências e limites de gastos — `direito-constitucional/municipios-organizacao-competencias-limites-gastos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Rigoroso alinhamento com os arts. 29, 29-A, 30 e 31 da Carta Magna, detalhando as regras de eleição de Prefeito, composição de Vereadores por faixas populacionais e limites de gastos com o Legislativo.
- **Lacunas**: Nenhuma.
- **Didática**: Excelente. A seção aborda com precisão o foro por prerrogativa de função do Prefeito e a fiscalização contábil.
- **Como eu explicaria**: Estruturaria os dois temas mais cobrados em provas sobre Municípios:
  - *1. A Imunidade Material do Vereador e o "Limite Territorial"*:
    - Vereadores possuem inviolabilidade civil e penal por suas opiniões, palavras e votos, MAS exclusivamente **na circunscrição do Município** e no **exercício do mandato** (art. 29, VIII da CF). Não possuem imunidade formal/processual contra prisão cautelar nem foro por prerrogativa na Constituição Federal (salvo previsão expressa da Constituição Estadual perante o Tribunal de Justiça, conforme entendimento do STF).
  - *2. O Julgamento das Contas do Prefeito (Temas 157 e 835 do STF)*:
    - O Tribunal de Contas (TCE ou TCM) emite parecer prévio sobre as contas do Prefeito, mas **NÃO as julga**.
    - Compete **exclusivamente à Câmara Municipal** julgar tanto as *contas de governo* (anuais) quanto as *contas de gestão* (como ordenador de despesas), sendo que o parecer prévio do Tribunal de Contas só deixa de prevalecer por decisão de **2/3 dos membros da Câmara** (art. 31, § 2º). Se a Câmara não julgar, o Prefeito não se torna inelegível pela Lei da Ficha Limpa!
  - Referências: CF/88, arts. 29, 29-A e 31; STF RE 848.826/CE (Tema 835) e RE 729.744/MG (Tema 157); Súmula Vinculante 45.
- **Forma**: Muito completa e analítica (4459 palavras).
- **Fixação**: 3 questões de peso (tec_3526873, tec_3564056, tec_3256894), gabaritos E, D e A com explicações irretocáveis.
- **Sugestão de ação**: MANTER.

### Territórios federais, modificações federativas, vedações e bens públicos — `direito-constitucional/territorios-modificacoes-federativas-vedacoes-bens-publicos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA
- **Erros de conteúdo**: Nenhum. Fidelidade absoluta aos arts. 18 (§§ 3º e 4º), 19, 20, 26 e 33 da CF/88.
- **Lacunas**: Nenhuma. Abrange com minúcia as etapas de criação de Estados e Municípios e as vedações do art. 19.
- **Didática**: A discriminação entre bens da União (art. 20) e dos Estados (art. 26) resolve uma das áreas de maior decoreba em concursos.
- **Como eu explicaria**: Criaria um algoritmo comparativo para a criação de novos entes federativos:
  - *Criação de novos Estados (art. 18, § 3º)*:
    - 1. **Plebiscito**: consulta prévia à população diretamente interessada (todo o Estado original e não apenas a região que pretende se emancipar, conforme decidido pelo STF na ADI 2.650);
    - 2. **Oitiva**: audiência das respectivas Assembleias Legislativas (parecer meramente opinativo);
    - 3. **Aprovação**: por **Lei Complementar Federal** aprovada pelo Congresso Nacional.
  - *Criação de novos Municípios (art. 18, § 4º)*:
    - 1. **Lei Complementar Federal**: fixa o período nacional em que é permitida a criação;
    - 2. **Estudos de Viabilidade Municipal (EVM)**: apresentados e publicados na forma da lei;
    - 3. **Plebiscito**: consulta à população de todos os municípios envolvidos;
    - 4. **Aprovação**: por **Lei Ordinária Estadual** aprovada pela Assembleia Legislativa.
  - *Bens da União vs. Bens dos Estados (O Bizu das Ilhas e Terras Devolutas)*:
    - Terras Devolutas: se indispensáveis à defesa das fronteiras, fortificações e vias de comunicação federais = **União** (art. 20, II); as demais terras devolutas = **Estados** (art. 26, IV).
    - Ilhas Oceânicas e Costeiras: regra geral = **União** (art. 20, IV); exceções = as que contiverem a sede de Municípios e as afetadas ao domínio de Estados (como Fernando de Noronha em PE) ou particulares.
  - Referências: CF/88, arts. 18, §§ 3º e 4º, 19, 20 e 26; STF ADI 2.650/DF.
- **Forma**: Muito sólida e detalhada.
- **Fixação**: 3 questões comentadas (tec_3451284, tec_1912877, tec_1716350), gabaritos C, B e A corretos.
- **Sugestão de ação**: MANTER.

### Repartição de competências: competências exclusivas e privativas da União — `direito-constitucional/reparticao-competencias-competencias-exclusivas-privativas-uniao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Distinção cirúrgica entre a competência material exclusiva indelegável (art. 21) e a competência legislativa privativa delegável (art. 22).
- **Lacunas**: Nenhuma. Análise precisa da regra de ouro da delegação do art. 22, parágrafo único.
- **Didática**: A diferenciação dos verbos materiais e das matérias de direito é o núcleo do acerto de questões.
- **Como eu explicaria**: Apresentaria a "Fórmula da Delegação do Artigo 22, Parágrafo Único":
  - *Os Três Requisitos Cumulativos da Delegação*:
    1. Instrumento formal: **Lei Complementar Federal** (não pode ser lei ordinária nem medida provisória);
    2. Objeto restrito: apenas sobre **questões específicas** das matérias do art. 22 (não pode delegar o ramo do direito inteiro);
    3. Isonomia federativa: deve autorizar **todos os Estados e o DF indistintamente**, sendo inconstitucional autorizar apenas um Estado-membro específico.
  - Chave mnemônica dos Ramos Jurídicos Privativos da União (Art. 22, I): **CAPACETE de PIMENTA**:
    - **C**ivil, **A**grário, **P**enal, **A**eronáutico, **C**omercial, **E**leitoral, **T**rabalho, **E**spacial;
    - **P**rocessual, **I**nformática/Telecomunicações, **M**arítimo, **E**nergia, **N**acionalidade, **T**rânsito e transporte, **A**guas.
  - Referências: CF/88, arts. 21 e 22; STF ADI 3.473/SP e ADI 3.035/PR.
- **Forma**: Padrão editorial impecável.
- **Fixação**: 3 questões clássicas (tec_3601199, tec_2921188, tec_3256320), gabaritos C, C e A comentados detalhadamente.
- **Sugestão de ação**: MANTER.

### Competência legislativa privativa da União: artigo 22 e jurisprudência — `direito-constitucional/competencia-legislativa-privativa-uniao-art-22`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Acompanhamento rigoroso da jurisprudência vinculante do STF sobre os incisos do art. 22.
- **Lacunas**: Nenhuma. Cita expressamente a Súmula Vinculante 39, a Súmula Vinculante 46 e as teses de trânsito e telecomunicações.
- **Didática**: Agrupamento temático dos 30 incisos do art. 22 que simplifica a memorização.
- **Como eu explicaria**: Estruturaria os "Cinco Conflitos Clássicos do Art. 22 no STF":
  - 1. *Trânsito e Transporte (art. 22, XI)*: Lei estadual ou municipal que obriga instalação de equipamentos de segurança em veículos (ex.: cinto em transporte escolar, bafômetro, extintor, kit de primeiros socorros) é **INCONSTITUCIONAL** por invasão da competência privativa da União;
  - 2. *Crimes de Responsabilidade (art. 22, I e SV 46)*: "A definição dos crimes de responsabilidade e o estabelecimento das respectivas normas de processo e julgamento são da competência legislativa privativa da União";
  - 3. *Telecomunicações e Bloqueadores de Celular (art. 22, IV)*: Leis estaduais que obrigavam operadoras a instalar bloqueadores de sinal de celular em presídios foram declaradas **INCONSTITUCIONAIS** pelo STF;
  - 4. *Loterias e Bingos (art. 22, XX e SV 2)*: A competência legislativa para legislar sobre consórcios e sorteios é privativa da União. Porém, nas ADPFs 492 e 493, o STF firmou que a competência *material* para explorar serviços de loteria é comum a todos os entes federados;
  - 5. *Direito Processual vs. Procedimento (art. 22, I vs. art. 24, XI)*: Processo = competência privativa da União (ex.: recursos, nulidades, prazos peremptórios); Procedimento em matéria processual = competência concorrente da União e dos Estados (ex.: criação de juizados, custas locais).
  - Referências: CF/88, art. 22; STF Súmulas Vinculantes 2, 39 e 46; ADPFs 492 e 493.
- **Forma**: Muito boa, divisão fluida e semântica.
- **Fixação**: 4 questões ricas (tec_2063659, tec_2189356, tec_2609624, tec_1717331), gabaritos B, A, B e E comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Competências comuns, concorrentes e competências dos Estados — `direito-constitucional/competencias-comuns-concorrentes-estaduais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Precisão nos limites materiais do art. 23 e na dinâmica vertical da competência concorrente do art. 24.
- **Lacunas**: Nenhuma.
- **Didática**: O tratamento dos quatro parágrafos do art. 24 é um dos pontos altos do texto.
- **Como eu explicaria**: Ensinaria a Competência Legislativa Concorrente com a mnemônica **PUT-TE-FO** e a "Regra da Mola Vertical":
  - *Mnemônico dos Ramos do Art. 24, I*: **PUT-TE-FO**:
    - **P**enitenciário, **U**rbanístico, **T**ributário, **T**ributário, **E**conômico, **F**inanceiro, **O**rçamentário.
    - *Atenção máxima de prova*: Os **Municípios NÃO constam no rol do art. 24**! Competência concorrente é apenas da União, dos Estados e do DF.
  - *A Regra da Mola Vertical (Art. 24, §§ 1º a 4º)*:
    - § 1º: A União limita-se a estabelecer **Normas Gerais**;
    - § 2º: A competência da União para normas gerais não exclui a competência suplementar dos Estados;
    - § 3º: Inexistindo lei federal sobre normas gerais, os Estados exercem a **competência legislativa plena** para atender às suas peculiaridades locais;
    - § 4º (A Pegadinha Mais Cobrada): A superveniência de lei federal sobre normas gerais **SUSPENDE A EFICÁCIA** da lei estadual no que lhe for contrário. Jamais use o verbo "revoga"! É suspensão temporária de eficácia: se a lei federal for declarada inconstitucional ou revogada, a lei estadual volta a produzir efeitos plenamente (efeito repristinatório tácito).
  - Referências: CF/88, arts. 23, 24 e 25; STF ADI 6341 (competências sanitárias na pandemia) e ADPF 672.
- **Forma**: Estrutura exemplar e gráficos elucidativos.
- **Fixação**: 4 questões de alto padrão (tec_3451699, tec_3631401, tec_3015989, tec_3260597), gabaritos A, B, B e A justificados exaustivamente.
- **Sugestão de ação**: MANTER.

### Competências municipais e fiscalização de contas — `direito-constitucional/competencias-municipais-controle-contas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Aborda as competências legislativas privativas municipais de interesse local (art. 30, I e II), serviços públicos essenciais e transporte coletivo (§ 30, V), e a fiscalização do art. 31.
- **Lacunas**: Nenhuma. Incorpora as Súmulas Vinculantes 38 e 49.
- **Didática**: Muito eficiente em distinguir o interesse predominantemente local das competências estaduais e federais.
- **Como eu explicaria**: Destacaria a "Tríade Municipal de Súmulas Vinculantes do STF":
  - 1. **Súmula Vinculante 38**: "É competente o Município para fixar o horário de funcionamento de estabelecimento comercial". Não cabe ao Estado nem à União regular o horário do comércio local.
  - 2. **Súmula Vinculante 49**: É inconstitucional lei que fixa restrições à instalação de farmácias com base em critério de distância mínima ou territorial.
  - 3. **Tempo em Fila de Banco e Segurança dos Caixas**: O STF e o STJ pacificaram que o Município tem competência para legislar sobre o tempo máximo de espera em fila de agências bancárias e instalação de itens de conforto/segurança (sanitários, bebedouros, biombos), pois envolve proteção do consumidor e interesse local, não se confundindo com o funcionamento do sistema financeiro nacional (art. 22, VII).
  - *A Vedação Absoluta do Art. 31, § 4º*: É expressamente vedada a criação de novos Tribunais, Conselhos ou órgãos de Contas Municipais. Os únicos existentes no Brasil foram criados antes de 1988 e foram recepcionados: TCM-SP e TCM-Rio de Janeiro. Os demais Municípios são fiscalizados pelos Tribunais de Contas dos Estados (TCE) ou Tribunais de Contas dos Municípios (órgãos estaduais como na Bahia, Goiás e Pará).
  - Referências: CF/88, arts. 30 e 31; STF Súmulas Vinculantes 38 e 49; RE 610.221/SC.
- **Forma**: Padrão editorial excelente.
- **Fixação**: 4 questões comentadas de forma primorosa (tec_3706315, tec_3706331, tec_3753611, tec_3143751), gabaritos C, A, B e D corretos.
- **Sugestão de ação**: MANTER.

### Intervenção federal e intervenção estadual — `direito-constitucional/intervencao-federal-intervencao-estadual`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Apresentação precisa dos pressupostos materiais dos arts. 34 e 35 e das espécies procedimentais do art. 36.
- **Lacunas**: Nenhuma.
- **Didática**: A diferenciação entre intervenção espontânea e provocada (solicitação, requisição judicial e representação interventiva) é demonstrada com clareza.
- **Como eu explicaria**: Estruturaria o procedimento da Intervenção Federal em um fluxograma de "3 Trilhas Decisórias":
  - *Trilha 1: Intervenção Espontânea do Presidente da República*:
    - Hipóteses: Defesa da unidade nacional contra secessão (art. 34, I), repelir invasão estrangeira (II), pôr termo a grave comprometimento da ordem pública (III), reorganizar finanças (V). O Presidente decreta diretamente, ouvindo previamente os Conselhos da República e de Defesa Nacional (pareceres opinativos), e submete o decreto em 24h ao controle político do Congresso Nacional (art. 36, § 1º).
  - *Trilha 2: Intervenção Provocada por Solicitação*:
    - Coação contra o Legislativo ou Executivo local (art. 34, IV): depende de solicitação do respectivo Poder coagido; o Presidente avalia discricionariamente e decreta.
  - *Trilha 3: Intervenção Provocada por Requisição Judicial*:
    - Coação contra o Poder Judiciário: requisição do STF (art. 36, I);
    - Descumprimento de ordem ou decisão judicial (art. 34, IV): requisição do STF, do STJ ou do TSE (art. 36, II). O Presidente é **obrigado** a decretar (ato vinculado).
    - Violação aos Princípios Constitucionais Sensíveis (art. 34, VII - forma republicana, direitos da pessoa humana, prestação de contas, aplicação mínima em saúde e educação): depende de provimento pelo STF de **Representação Interventiva (ADI interventiva)** proposta com exclusividade pelo Procurador-Geral da República (art. 36, III).
    - *Bizu de Ouro do Art. 36, § 3º*: Nos casos de requisição judicial para cumprir ordem judicial, **DISPENSA-SE o controle político do Congresso Nacional**! O decreto limita-se a suspender a execução do ato impugnado.
  - Referências: CF/88, arts. 34 a 36; STF IF 5.105/DF e ADI 6.044/DF.
- **Forma**: Muito boa e fluida.
- **Fixação**: 3 questões bem estruturadas (tec_2984637, tec_3260951, tec_2509194), gabaritos B, A e B comentados de forma rica.
- **Sugestão de ação**: MANTER.

---
"""

ACHADOS_T2 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/teoria-geral-estado-federacao-brasileira",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a origem historica da federacao brasileira pela regra do movimento centrifugo por desagregracao em contraste com a agregacao dos EUA e tipologia em quatro eixos",
        "fonte": "CF/88 arts. 1o e 18; Dalmo Dallari (Elementos de Teoria Geral do Estado)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estados-federados-distrito-federal",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar o regime do DF na formula hibrida DF = Estado + Municipio - Municipios e destacar a pegadinha tripla das forcas de seguranca (organizadas pela Uniao e subordinadas ao Governador)",
        "fonte": "CF/88 arts. 21 XIII-XIV, 25, 27, 32 e 144 par. 6o; STF ADI 3.306/DF"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/municipios-organizacao-competencias-limites-gastos",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a imunidade material restrita a circunscricao do vereador e a tese de repercussao geral dos Temas 157 e 835 do STF sobre a competencia exclusiva da Camara para julgar todas as contas do Prefeito",
        "fonte": "CF/88 arts. 29 e 31; STF RE 848.826 (Tema 835) e RE 729.744 (Tema 157)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/territorios-modificacoes-federativas-vedacoes-bens-publicos",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Apresentar algoritmo comparativo para criacao de Estados versus Municipios e o bizu das terras devolutas e ilhas oceanicas/costeiras nos bens da Uniao versus Estados",
        "fonte": "CF/88 arts. 18, 19, 20 e 26; STF ADI 2.650/DF"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/reparticao-competencias-competencias-exclusivas-privativas-uniao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar a formula da delegacao do art. 22 par. unico em tres requisitos cumulativos e o classico mnemonico CAPACETE de PIMENTA para os ramos privativos",
        "fonte": "CF/88 arts. 21 e 22; STF ADI 3.473/SP"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/competencia-legislativa-privativa-uniao-art-22",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar os cinco conflitos classicos do art. 22 no STF: transito e transporte, crimes de responsabilidade SV 46, bloqueadores de celular, loterias ADPF 492 e processo versus procedimento",
        "fonte": "STF SV 2, SV 39, SV 46 e ADPFs 492 e 493"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/competencias-comuns-concorrentes-estaduais",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar os ramos da legislacao concorrente com o mnemonico PUT-TE-FO e a dinamica vertical dos paragrafos do art. 24 enfatizando que lei geral superveniente suspende a eficacia e nao revoga a estadual",
        "fonte": "CF/88 art. 24; STF ADI 6341 e ADPF 672"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/competencias-municipais-controle-contas",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Consolidar a triade municipal de Sumulas Vinculantes do STF (SV 38 e 49) com tempo em fila de banco e a vedacao constitucional expressa de novos tribunais ou conselhos de contas municipais",
        "fonte": "CF/88 arts. 30 e 31; STF SV 38, SV 49 e RE 610.221/SC"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/intervencao-federal-intervencao-estadual",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar o procedimento da intervencao em 3 Trilhas Decisorias (espontanea, solicitacao e requisicao judicial) destacando a dispensa de controle politico do Congresso no art. 36 par. 3o",
        "fonte": "CF/88 arts. 34 a 36; STF IF 5.105/DF e ADI 6.044/DF"
    }
]

if __name__ == "__main__":
    append_report_block(THEME2_TEXT, mode="a")
    append_achados(ACHADOS_T2)
    print("Tema 2 gravado com sucesso no relatorio e achados.csv.")
