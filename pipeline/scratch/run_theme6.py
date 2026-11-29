import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEME6_TEXT = """## Poder Judiciário e funções essenciais à Justiça (direito-constitucional/judiciario-funcoes-essenciais)

### Estrutura orgânica e garantias institucionais do Poder Judiciário — `direito-constitucional/estrutura-organica-garantias-institucionais-poder-judiciario`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. Análise impecável dos órgãos do Poder Judiciário no art. 92 da CF/88 (STF, CNJ, STJ, TST e TRTs, TSE e TREs, STM e TJMs, TRFs e Juízes Federais, TJs e Juízes Estaduais).
- **Lacunas**: Nenhuma. Detalha a autonomia administrativa e financeira dos tribunais (art. 99), a elaboração de suas propostas orçamentárias dentro dos limites da LDO e a garantia de que as sessões e julgamentos sejam públicos e as decisões motivadas, sob pena de nulidade absoluta (art. 93, IX).
- **Didática**: A visualização em pirâmide dos ramos da Justiça Comum (Federal e Estadual) e Justiça Especializada (Trabalhista, Eleitoral e Militar) organiza perfeitamente o estudo.
- **Como eu explicaria**: Estruturaria o Judiciário na fórmula "Cúpula, Conselho e Quatro Ramos":
  - *Cúpula Máxima*: Supremo Tribunal Federal (Guardião da Constituição);
  - *Órgão de Controle Interno*: Conselho Nacional de Justiça (órgão puramente administrativo do art. 92, I-A);
  - *Ramos da Justiça*:
    1. *Justiça Comum Federal*: TRFs e Juízes Federais (art. 106 a 110) -> Cúpula infraconstitucional: Superior Tribunal de Justiça (STJ);
    2. *Justiça Comum Estadual*: Tribunais de Justiça e Juízes de Direito (art. 125) -> Cúpula infraconstitucional: STJ;
    3. *Justiça Especializada do Trabalho*: Varas do Trabalho, TRTs e Tribunal Superior do Trabalho (TST);
    4. *Justiça Especializada Eleitoral*: Juízes Eleitorais, Juntas Eleitorais, TREs e Tribunal Superior Eleitoral (TSE);
    5. *Justiça Especializada Militar*: Conselhos de Justiça Militar, TJM (onde houver) e Superior Tribunal Militar (STM).
  - *A Regra de Ouro da Motivação (Art. 93, IX)*: Todos os julgamentos dos órgãos do Poder Judiciário serão públicos, e fundamentadas todas as decisões, **sob pena de nulidade**. A lei só pode limitar a publicidade dos atos quando a preservação do direito à intimidade do interessado no sigilo não prejudique o interesse público à informação.
  - Referências: CF/88, arts. 92, 93, IX e 99; STF AI 791.292/PE (Tema 339).
- **Forma**: Muito analítica e clara.
- **Fixação**: 3 questões comentadas (tec_2579413, tec_2609629, tec_2775272), gabaritos C, A e D comentados com rigor.
- **Sugestão de ação**: MANTER.

### Estatuto da magistratura: garantias, vedações e carreira judicial — `direito-constitucional/estatuto-magistratura-garantias-vedacoes-carreira-judicial`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Texto rigorosamente fiel ao art. 95 da CF/88, detalhando as três garantias vitais (vitaliciedade, inamovibilidade e irredutibilidade de subsídio) e as cinco vedações constitucionais expressas no parágrafo único.
- **Lacunas**: Nenhuma. Apresenta o estágio probatório da magistratura (2 anos para vitaliciedade), a perda do cargo do juiz vitalício (apenas por sentença judicial transitada em julgado) e a quarentena de saída de 3 anos.
- **Didática**: A tabela de contraste entre Estabilidade do servidor comum e Vitaliciedade do magistrado é extremamente elucidativa.
- **Como eu explicaria**: Sistematizaria o Artigo 95 no "Tripé das Garantias vs. Escudo das Vedações":
  - *O Tripé das Garantias dos Juízes (Art. 95)*:
    1. **Vitaliciedade**: Adquirida após **2 anos de efetivo exercício** (no primeiro grau). Antes dos 2 anos, o juiz pode perder o cargo por deliberação do tribunal a que estiver vinculado; após 2 anos, **só perde o cargo por SENTENÇA JUDICIAL TRANSITADA EM JULGADO** (um PAD no tribunal ou no CNJ só pode aplicar aposentadoria compulsória, jamais demissão!);
    2. **Inamovibilidade**: O juiz não pode ser removido ou promovido compulsoriamente de comarca, SALVO por motivo de interesse público, fundado em decisão por voto de **2/3 dos membros do respectivo tribunal ou do CNJ**, assegurada ampla defesa (art. 93, VIII);
    3. **Irredutibilidade de subsídio**: Proteção do valor nominal contra reduções arbitrárias, ressalvado o teto constitucional e tributos gerais.
  - *As Vedações aos Magistrados (Art. 95, Parágrafo Único)*:
    - I - Exercer, ainda que em disponibilidade, outro cargo ou função, **salvo UMA de magistério**;
    - II - Receber, a qualquer título ou pretexto, custas ou participação em processo;
    - III - Dedicar-se à **atividade político-partidária** (vedação absoluta: juiz não pode filiar-se a partido nem fazer militância política!);
    - IV - Receber auxílios ou contribuições de pessoas físicas ou entidades públicas/privadas;
    - V - **Quarentena de Saída**: Exercer a advocacia no juízo ou tribunal do qual se afastou, antes de decorridos **3 anos** do afastamento do cargo por aposentadoria ou exoneração.
  - Referências: CF/88, arts. 93 e 95; STF ADI 3.367/DF e ADI 4.638/DF.
- **Forma**: Impecável e estruturada com primor.
- **Fixação**: 3 questões comentadas (tec_2984650, tec_3106704, tec_3145686), gabaritos E, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Órgão Especial, Quinto Constitucional e reserva de plenário — `direito-constitucional/orgao-especial-quinto-constitucional-reserva-plenario`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto alinhado com o art. 93, XI (Órgão Especial), art. 94 (Quinto Constitucional) e art. 97 da CF/88 c/c Súmula Vinculante 10 do STF (Cláusula de Reserva de Plenário).
- **Lacunas**: Nenhuma.
- **Didática**: O procedimento em três etapas do Quinto Constitucional (lista sêxtupla da OAB/MP -> lista tríplice do Tribunal -> escolha pelo Chefe do Executivo em 20 dias) evita erros frequentes de concurso.
- **Como eu explicaria**: Estruturaria o Quinto Constitucional e a Reserva de Plenário em dois esquemas didáticos:
  - *1. O Passo a Passo do Quinto Constitucional (Art. 94)*:
    - *Quem tem direito?* **1/5 dos lugares** dos Tribunais de Justiça estaduais, dos TRFs, do TST e dos TRTs é reservado a membros do Ministério Público (com mais de 10 anos de carreira) e Advogados de notório saber e reputação ilibada (com mais de 10 anos de efetiva atividade profissional);
    - *Etapa 1*: A classe (OAB ou MP) forma uma **lista SÊXTUPLA** e envia ao Tribunal;
    - *Etapa 2*: O Tribunal vota e reduz a lista a uma **lista TRÍPLICE** e a envia ao Chefe do Executivo (Governador ou Presidente da República);
    - *Etapa 3*: O Chefe do Executivo tem **20 dias** para nomear um dos integrantes da lista tríplice.
  - *2. A Cláusula de Reserva de Plenário (Art. 97 e Súmula Vinculante 10)*:
    - Somente pelo voto da **maioria absoluta de seus membros** ou dos membros do respectivo **órgão especial** podem os tribunais declarar a inconstitucionalidade de lei ou ato normativo do Poder Público;
    - *Súmula Vinculante 10*: Viola a reserva de plenário a decisão de órgão fracionário de tribunal (câmara, turma ou seção) que, embora não declare expressamente a inconstitucionalidade de lei ou ato normativo, afasta sua incidência no todo ou em parte!
  - Referências: CF/88, arts. 93, XI, 94 e 97; STF Súmula Vinculante 10 e RE 494.601.
- **Forma**: Padrão editorial excelente.
- **Fixação**: 3 questões comentadas (tec_3262141, tec_2681286, tec_2063639), gabaritos D, E e B comentados de forma rica.
- **Sugestão de ação**: MANTER.

### Conselho Nacional de Justiça: estrutura, composição e fiscalização — `direito-constitucional/conselho-nacional-justica-estrutura-composicao-fiscalizacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Texto atualizado com o art. 103-B da CF/88 (inserido pela EC 45/2004) e com o histórico julgamento da ADI 4.638 pelo STF (competência disciplinar concorrente e originária do CNJ).
- **Lacunas**: Nenhuma. Detalha os 15 membros do CNJ, o mandato de 2 anos permitida uma recondução e suas competências estritamente administrativas, financeiras e disciplinares.
- **Didática**: A ênfase na AUSÊNCIA de função jurisdicional do CNJ é um ponto forte da seção.
- **Como eu explicaria**: Estruturaria o CNJ no mnemônico dos 15 Membros e no "Limiar da Jurisdição":
  - *Natureza Jurídica*: O CNJ é órgão do Poder Judiciário (art. 92, I-A), com sede em Brasília. Porém, **NÃO EXERCE JURISDIÇÃO** (não julga processos de partes, não reforma sentenças judiciais nem profere decisões com mérito jurisdicional!). Atua exclusivamente no controle da atuação administrativa e financeira do Judiciário e no cumprimento dos deveres funcionais dos juízes.
  - *A Composição dos 15 Membros (Art. 103-B - Mandato de 2 anos, admitida 1 recondução)*:
    - **1** Ministro do STF (que é o Presidente do STF e preside o CNJ);
    - **1** Ministro do STJ (que atua como Corregedor Nacional de Justiça);
    - **1** Ministro do TST;
    - **1** Desembargador de TJ e **1** Juiz estadual (indicados pelo STF);
    - **1** Desembargador de TRF e **1** Juiz federal (indicados pelo STJ);
    - **1** Desembargador de TRT e **1** Juiz do trabalho (indicados pelo TST);
    - **1** Membro do MPU (indicado pelo PGR) e **1** Membro do MPE (indicado pelo Colégio de PGJs);
    - **2** Advogados (indicados pelo Conselho Federal da OAB);
    - **2** Cidadãos de notável saber e reputação (1 indicado pela Câmara e 1 pelo Senado).
  - *A Tese da ADI 4.638 do STF*: O CNJ possui **competência correicional concorrente originária** com as corregedorias locais dos tribunais. O CNJ pode instaurar processo administrativo disciplinar diretamente contra magistrados, sem necessidade de esgotamento prévio das instâncias administrativas locais!
  - Referências: CF/88, art. 103-B; STF ADI 3.367/DF e ADI 4.638/DF.
- **Forma**: Muito sólida e sem avisos.
- **Fixação**: 3 questões comentadas (tec_2236464, tec_2334290, tec_2579414), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Supremo Tribunal Federal: composição, competências e jurisprudência — `direito-constitucional/supremo-tribunal-federal-composicao-competencias-jurisprudencia`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 98)
- **Erros de conteúdo**: Nenhum. Texto minuciosamente ajustado aos arts. 101 e 102 da CF/88 e à Emenda Constitucional nº 122/2022 (idade limite de 35 a 70 anos para ingresso nos tribunais superiores).
- **Lacunas**: Nenhuma.
- **Didática**: A classificação das competências originárias do art. 102, I (penais, não penais e de controle concentrado) e recursais extraordinárias (art. 102, III - repercussão geral) é exposta com admirável organização.
- **Como eu explicaria**: Sistematizaria a Cúpula do STF na regra do "Time de Futebol e o Filtro Constitucional":
  - *Composição (Art. 101 - Mnemônico: Somos Todos Futebol = 11 Ministros)*:
    - 11 cidadãos brasileiros natos (art. 12, § 3º, I), com mais de 35 e menos de 70 anos de idade (EC 122/2022), de notável saber jurídico e reputação ilibada;
    - Nomeados pelo Presidente da República após aprovação por **maioria absoluta do Senado Federal** (sabatina).
  - *Quatro Competências Originárias Exclusivas Mais Cobradas (Art. 102, I)*:
    1. Ação Direta de Inconstitucionalidade (ADI), ADC, ADO e ADPF (alínea *a*);
    2. Infrações penais comuns cometidas por: Presidente, Vice, membros do Congresso Nacional, seus próprios Ministros e o Procurador-Geral da República (alínea *b*);
    3. Conflito federativo: litígio entre a União e os Estados, ou entre uns e outros, inclusive as respectivas entidades da administração indireta (alínea *f*);
    4. Litígio entre Estado estrangeiro ou organismo internacional e a União, o Estado, o DF ou o Território (alínea *e* - atenção de prova: se o litígio for contra Município ou particular, a competência é do Juiz Federal de 1º grau, com recurso ordinário direto para o STJ!).
  - *O Recurso Extraordinário (Art. 102, III)*: Exige demonstração da **Repercussão Geral** das questões constitucionais discutidas no caso, que só pode ser recusada pela manifestação de **2/3 dos membros do STF** (8 votos, art. 102, § 3º).
  - Referências: CF/88, arts. 101 e 102; EC 122/2022; STF ACO 1.048 e Súmula 735.
- **Forma**: Padrão editorial excelente (3375 palavras).
- **Fixação**: 3 questões de peso (tec_2609630, tec_2609633, tec_2775273), gabaritos D, C e D comentados de forma rica.
- **Sugestão de ação**: MANTER.

### Superior Tribunal de Justiça e incidente de deslocamento de competência — `direito-constitucional/superior-tribunal-justica-deslocamento-competencia`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Texto atualizado com a relevantíssima **Emenda Constitucional nº 125/2022**, que instituiu o filtro da *relevância da questão de direito federal infraconstitucional* no Recurso Especial (art. 105, §§ 2º e 3º da CF/88).
- **Lacunas**: Nenhuma.
- **Didática**: A repartição tripartite das vagas de Ministro do STJ e o Incidente de Deslocamento de Competência (IDC - art. 109, § 5º) são explicados com grande clareza técnica.
- **Como eu explicaria**: Estruturaria o STJ no mnemônico "33 da Trindade" e na novidade da EC 125/2022:
  - *Composição (Art. 104 - Mnemônico: "Somos Todos Jesus" = 33 Ministros)*:
    - Mínimo de 33 Ministros brasileiros (natos ou naturalizados), idade entre 35 e 70 anos (EC 122/2022), nomeados pelo Presidente após aprovação por maioria absoluta do Senado;
    - Divisão Tripartite das 33 vagas (Art. 104, parágrafo único):
      - **1/3** dentre Juízes dos Tribunais Regionais Federais;
      - **1/3** dentre Desembargadores dos Tribunais de Justiça estaduais;
      - **1/3** em partes iguais, alternadamente, dentre advogados e membros do Ministério Público (Federal e Estadual).
  - *O Filtro da Relevância no Recurso Especial (Art. 105, §§ 2º e 3º - EC 125/2022)*:
    - No Recurso Especial (REsp), o recorrente deve demonstrar a relevância das questões de direito federal infraconstitucional;
    - O recurso só pode ser recusado pelo voto de **2/3 dos membros do órgão competente** para julgamento;
    - *Presunções Absolutas de Relevância (§ 3º)*: A relevância é presumida de pleno direito em: ações penais, improbidade administrativa, causas com valor superior a 500 salários mínimos, ações de inelegibilidade e hipóteses de contrariedade à jurisprudência dominante do STJ.
  - *Incidente de Deslocamento de Competência (IDC ou Federalização - Art. 109, § 5º)*:
    - Nas hipóteses de **grave violação de direitos humanos**, o **Procurador-Geral da República (PGR)**, com a finalidade de assegurar o cumprimento de obrigações decorrentes de tratados internacionais de que o Brasil seja parte, poderá suscitar perante o **STJ**, em qualquer fase do inquérito ou processo, o deslocamento da competência para a **Justiça Federal**.
  - Referências: CF/88, arts. 104, 105 (EC 125/2022) e art. 109, § 5º; STJ IDC 1/PA e IDC 5/RJ (Caso Marielle Franco).
- **Forma**: Muito sólida e sem avisos.
- **Fixação**: 3 questões comentadas (tec_2984651, tec_3106705, tec_3145688), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Justiças Federal e do Trabalho: organização e competências — `direito-constitucional/justicas-federal-trabalho`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto rigorosamente fiel às competências cíveis e criminais dos Juízes Federais no art. 109 e à competência da Justiça do Trabalho no art. 114 (reformado pela EC 45/2004).
- **Lacunas**: Nenhuma.
- **Didática**: A diferenciação dos entes da União que atraem a Justiça Federal (autarquias e empresas públicas federais no polo) vs. aqueles que NÃO atraem (sociedades de economia mista como Banco do Brasil e Petrobras - Súmula 556 do STF e Súmula 508 do STF) é fundamental.
- **Como eu explicaria**: Estruturaria o Artigo 109, I e o Artigo 114 em dois testes objetivos:
  - *1. O Teste de Competência Cível da Justiça Federal (Art. 109, I)*:
    - Compete aos Juízes Federais processar e julgar as causas em que a **União, entidade autárquica ou empresa pública federal** forem interessadas na condição de autoras, rés, assistentes ou oponentes;
    - *As Quatro Exceções Expressas (NÃO vão para a Justiça Federal mesmo com a União no polo!)*:
      1. Falência;
      2. Acidentes de trabalho (competência da Justiça Estadual Comum, Súmula 501 do STF);
      3. Matérias sujeitas à Justiça Eleitoral;
      4. Matérias sujeitas à Justiça do Trabalho.
    - *Sociedade de Economia Mista Federal*: Caixa Econômica Federal (Empresa Pública) = Justiça Federal; Banco do Brasil e Petrobras (Sociedade de Economia Mista) = Justiça Estadual Comum (Súmula 556 do STF e Súmula 42 do STJ).
  - *2. A Justiça do Trabalho pós-EC 45/2004 (Art. 114)*:
    - Julga as ações oriundas da **relação de trabalho** (conceito mais amplo que relação de emprego), ações de greve e interditos proibitórios;
    - *Súmula Vinculante 23 e 39*: Ações de indenização por dano moral ou patrimonial decorrentes de acidente de trabalho propostas por empregado contra empregador são da competência da **Justiça do Trabalho**;
    - *Servidores Públicos Estatutários (STF ADI 3.395)*: As causas entre o Poder Público e servidores estatutários a ele vinculados por regime jurídico-administrativo pertencem à **Justiça Comum** (Federal ou Estadual), e NÃO à Justiça do Trabalho!
  - Referências: CF/88, arts. 109 e 114; STF ADI 3.395/DF, Súmula Vinculante 23 e Súmula 556.
- **Forma**: Muito organizada e técnica.
- **Fixação**: 3 questões comentadas (tec_3262142, tec_2681287, tec_2063640), gabaritos D, D e C corretos.
- **Sugestão de ação**: MANTER.

### Justiças Eleitoral e Militar e os Tribunais Estaduais — `direito-constitucional/justicas-eleitoral-militar-tribunais-estaduais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto ajustado com os arts. 118 a 126 da CF/88. Destaca a composição híbrida da Justiça Eleitoral (não possui quadro próprio de juízes de carreira), a competência da Justiça Militar da União (art. 124) e a Justiça Militar Estadual (art. 125, §§ 3º a 5º, alterado pela EC 45/2004).
- **Lacunas**: Nenhuma.
- **Didática**: A separação entre o julgamento de civis na JMU (permitido) e na JME (absolutamente proibido) é essencial para provas militares.
- **Como eu explicaria**: Estruturaria a Justiça Militar em dois blocos federativos opostos:
  - *1. Justiça Militar da União (Art. 124 - STM e Auditorias Federais)*:
    - Julga os crimes militares definidos em lei praticados por militares das Forças Armadas;
    - **JULGA CIVIL? SIM!** O civil que atenta contra as Forças Armadas, patrimônio sob administração militar federal ou em missão de GLO comete crime militar da União e é julgado pela JMU monocraticamente pelo Juiz Federal da JM (art. 30, I-B da Lei 8.457/1992).
  - *2. Justiça Militar Estadual (Art. 125, § 4º - TJM e Juízos Militares)*:
    - Julga os militares dos Estados (Polícia Militar e Corpo de Bombeiros Militar) nos crimes militares definidos em lei e as ações judiciais contra atos disciplinares militares;
    - **JULGA CIVIL? NUNCA!** A Justiça Militar Estadual é absolutamente incompetente para processar e julgar civis em tempo de paz (Súmula 53 do STJ). Se um civil depredar um quartel da PM ou do CBM, comete crime comum julgado pela Justiça Estadual Comum!
    - *Tribunal de Justiça Militar Estadual (§ 3º)*: Só pode ser criado nos Estados onde o efetivo militar estadual seja **superior a 20.000 integrantes** (atualmente só existem em SP, MG e RS). Nos demais Estados (como em Pernambuco), a 2ª instância recursal é exercida pelo próprio Tribunal de Justiça Comum (TJPE).
  - Referências: CF/88, arts. 121, 124 e 125; STJ Súmula 53 e STF RHC 124.755/RJ.
- **Forma**: Padrão técnico exemplar.
- **Fixação**: 3 questões comentadas (tec_2236465, tec_2334291, tec_2579415), gabaritos D, D e C comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Precatórios e Requisições de Pequeno Valor (RPV) — `direito-constitucional/precatorios-requisicoes-pequeno-valor`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto minuciosamente atualizado com o art. 100 da CF/88 após as reformas estruturais das **Emendas Constitucionais nº 113/2021 e nº 114/2021** (novo regime de parcelamento e limites de pagamento de precatórios).
- **Lacunas**: Nenhuma.
- **Didática**: A distinção entre pagamentos por Precatório (execução ordinária) e por RPV (dispensa precatório) é didática e objetiva.
- **Como eu explicaria**: Estruturaria o Artigo 100 no contraste "RPV vs. Precatório":
  - *1. Requisição de Pequeno Valor (RPV - Art. 100, §§ 3º e 4º)*:
    - Dispensa a expedição de precatório; o pagamento é direto no prazo de até **60 dias** após a intimação do ente público devedor;
    - *Tetos constitucionais subsidiários da RPV*:
      - União: 60 salários mínimos;
      - Estados e DF: 40 salários mínimos (ou valor fixado por lei local não inferior ao maior benefício do RGPS);
      - Municípios: 30 salários mínimos (ou valor fixado por lei local não inferior ao maior benefício do RGPS).
  - *2. O Regime dos Precatórios (Art. 100, caput e §§ 1º e 2º)*:
    - Os pagamentos devidos pelas Fazendas Públicas em virtude de sentença judiciária far-se-ão exclusivamente na **ordem cronológica de apresentação dos precatórios**;
    - *Regra do 2 de Abril (EC 114/2021)*: Os precatórios apresentados até **2 de abril** devem ter seu valor inserido no orçamento e pagos até o final do exercício seguinte; os apresentados após 2 de abril entram no orçamento subsequente;
    - *Superpreferência dos Créditos Alimentares (§ 2º)*: Débitos de natureza alimentícia (salários, pensões, aposentadorias, indenizações por morte/invalidez) cujos titulares tenham **60 anos de idade, sejam portadores de doença grave ou pessoas com deficiência** serão pagos com preferência sobre todos os demais, até o valor equivalente ao **triplo da RPV**! O restante é pago na ordem comum.
  - Referências: CF/88, art. 100 atualizado pelas ECs 113 e 114/2021; STF ADI 4.425 e ADI 6.556.
- **Forma**: Muito sólida e analítica.
- **Fixação**: 3 questões comentadas (tec_2609631, tec_2609634, tec_2775274), gabaritos D, D e C comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Preferências, cessão e uso de precatórios na Constituição — `direito-constitucional/preferencias-cessao-uso-precatorios`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA
- **Erros de conteúdo**: Nenhum. Texto consolidado com os parágrafos 11 a 21 do art. 100 da Carta Magna, detalhando a cessão de créditos, o uso do precatório para quitação de débitos inscritos em dívida ativa e compra de imóveis públicos.
- **Lacunas**: Nenhuma.
- **Didática**: A operacionalização do precatório como moeda financeira perante o Estado é demonstrada em passos sequenciais claros.
- **Como eu explicaria**: Sistematizaria o Precatório como Instrumento Financeiro em três faculdades constitucionais:
  - *1. Cessão de Precatórios (Art. 100, § 13)*:
    - O credor pode ceder, total ou parcialmente, seus créditos em precatórios a terceiros, **independentemente da concordância do ente público devedor**! Basta a comunicação formal ao tribunal de origem e ao ente devedor. A cessão não altera a ordem de preferência cronológica original;
  - *2. Uso do Precatório como Moeda perante a Fazenda Pública (Art. 100, § 11)*:
    - É facultada ao credor a utilização de créditos próprios em precatórios para:
      - a) Quitação de débitos parcelados ou débitos inscritos em dívida ativa da Fazenda Pública devedora (compensação);
      - b) Compra de imóveis públicos pertencentes ao mesmo ente federativo;
      - c) Pagamento de outorga de delegações de serviços públicos e aquisição de participações societárias;
  - *3. Vedação de Vinculação e Penhora*: É vedada a expedição de precatório complementar ou suplementar de valor não pago originariamente, bem como o fracionamento do valor da execução para enquadrar parte na RPV (art. 100, § 8º e Súmula Vinculante 17).
  - Referências: CF/88, art. 100, §§ 8º a 21; STF Súmula Vinculante 17 e ADI 7.064/DF.
- **Forma**: Padrão técnico exemplar.
- **Fixação**: 3 questões comentadas (tec_2984652, tec_3106706, tec_3105733), gabaritos D, E e E corretos.
- **Sugestão de ação**: MANTER.

### Ministério Público: missão, princípios e funções institucionais — `direito-constitucional/ministerio-publico-missao-principios-funcoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto minuciosamente estruturado nos arts. 127 a 129 da CF/88. Destaca a autonomia funcional, administrativa e financeira, os três princípios institucionais e o rol das funções do art. 129.
- **Lacunas**: Nenhuma.
- **Didática**: A diferenciação entre o Ministério Público Comum e o MPTCU (órgão do art. 73, § 2º, que não integra o MPU nem o MPE) é de extremo valor prático.
- **Como eu explicaria**: Estruturaria o Ministério Público no tripé "Definição, Princípios e Funções":
  - *1. Definição Constitucional (Art. 127)*:
    - O Ministério Público é **instituição permanente, essencial à função jurisdicional do Estado**, incumbindo-lhe a defesa da **ordem jurídica**, do **regime democrático** e dos **interesses sociais e individuais indisponíveis**. Não integra nenhum dos três Poderes (é órgão autônomo com independência funcional);
  - *2. Os Três Princípios Institucionais (Art. 127, § 1º - Mnemônico **U-I-I**)*:
    - **U**nidade: Os membros do MP integram um só corpo institucional sob a mesma chefia em cada ramo;
    - **I**ndivisibilidade: Um membro do MP pode ser substituído por outro no mesmo processo sem que haja quebra da relação processual;
    - **I**ndependência Funcional: No exercício de suas funções, cada promotor ou procurador tem inteira liberdade de convicção jurídica, não se submetendo a ordens hierárquicas de mérito de seus superiores funcionais (não há subordinação hierárquica na atuação finalística!).
  - *3. As Funções Institucionais Vitais (Art. 129)*:
    - Inciso I: Promover, **privativamente**, a ação penal pública;
    - Inciso III: Promover o inquérito civil e a ação civil pública para proteção do patrimônio público e social, do meio ambiente e de outros interesses difusos e coletivos;
    - Inciso VII: Exercer o **controle externo da atividade policial**;
    - Inciso VIII: Requisitar diligências investigatórias e a instauração de inquérito policial;
    - *Vedação Absoluta (Inciso IX)*: O MP **NÃO PODE** exercer a representação judicial nem a consultoria jurídica de entidades públicas (isso é competência exclusiva da Advocacia Pública!).
  - Referências: CF/88, arts. 127 a 129; STF RE 593.727/MG (Tema 184 - Poder investigatório criminal próprio do MP).
- **Forma**: Muito sólida e analítica (3300 palavras).
- **Fixação**: 8 questões comentadas detalhadamente (tec_4090476, tec_4090540, tec_4090541, tec_4090723, tec_3449077, tec_3449182, tec_3451184, tec_3565830), gabaritos consistentes.
- **Sugestão de ação**: MANTER.

### Ministério Público: garantias, vedações e controle — `direito-constitucional/ministerio-publico-garantias-vedacoes-controle`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto fiel aos arts. 128 e 130-A da CF/88. Trata da composição do Conselho Nacional do Ministério Público (CNMP - 14 membros presidido pelo PGR), garantias funcionais (vitaliciedade em 2 anos, inamovibilidade e irredutibilidade) e o processo de escolha das chefias do MPU e MPE.
- **Lacunas**: Nenhuma.
- **Didática**: A comparação entre o processo de nomeação e destituição do PGR (União) e do PGJ (Estados) resolve questões complexas de concursos estaduais e federais.
- **Como eu explicaria**: Sistematizaria a Chefia do MP no confronto "PGR (Federal) vs. PGJ (Estadual)":
  - *1. Procurador-Geral da República (PGR - Art. 128, § 1º)*:
    - *Escolha*: Nomeado pelo **Presidente da República** dentre integrantes da carreira maiores de 35 anos, após aprovação por **maioria absoluta do Senado Federal**;
    - *Mandato*: **2 anos**, permitida a **recondução** (não há limite formal de reconduções na CF);
    - *Destituição antes do fim do mandato (§ 2º)*: Por iniciativa do Presidente da República, depende de prévia autorização da **maioria absoluta do Senado Federal**.
  - *2. Procurador-Geral de Justiça nos Estados e no DF (PGJ - Art. 128, § 3º)*:
    - *Escolha*: Os membros da carreira votam e formam uma **lista TRÍPLICE**. O **Governador do Estado** tem **15 dias** para escolher e nomear um dos nomes da lista. Se o Governador não nomear em 15 dias, **será investido automaticamente no cargo o membro mais votado da lista tríplice**!
    - *Mandato*: **2 anos**, permitida **uma única recondução consecutiva**;
    - *Destituição antecipada (§ 4º)*: Deliberada pela **maioria absoluta da Assembleia Legislativa**, na forma da lei complementar estadual.
  - *Composição do CNMP (Art. 130-A - 14 Membros presidido pelo PGR)*: 1 PGR (presidente), 4 do MPU, 3 dos MPEs, 2 juízes (1 STF e 1 STJ), 2 advogados (OAB) e 2 cidadãos (1 Câmara e 1 Senado).
  - Referências: CF/88, arts. 128 e 130-A; STF ADI 2.840/ES e ADI 3.327/DF.
- **Forma**: Padrão editorial exemplar.
- **Fixação**: 9 questões comentadas de forma primorosa (tec_4090478, tec_3449082, tec_3451290, tec_3564034, tec_3564043, tec_3565833, tec_3565836, tec_3145687, tec_3147671).
- **Sugestão de ação**: MANTER.

### Advocacia Pública, advocacia e Defensoria Pública — `direito-constitucional/advocacia-publica-advocacia-defensoria-publica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Texto harmonizado com os arts. 131 e 132 (Advocacia Pública), art. 133 (Advocacia Privada) e arts. 134 e 135 (Defensoria Pública) da CF/88, incorporando as Emendas Constitucionais nº 45/2004, 74/2013 e 80/2014 (autonomia e interiorização da Defensoria).
- **Lacunas**: Nenhuma.
- **Didática**: A tabela comparativa entre Procurador do Estado, Defensor Público e Advogado é modelar.
- **Como eu explicaria**: Estruturaria as Funções Essenciais na "Tríade de Defesa e Representação":
  - *1. Advocacia Pública (Arts. 131 e 132)*:
    - *Advocacia-Geral da União (AGU)*: Representa judicial e extrajudicialmente a União e exerce atividades de consultoria e assessoramento jurídico do Poder Executivo federal. Seu chefe é o **Advogado-Geral da União**, de livre nomeação do Presidente dentre cidadãos maiores de 35 anos, de notável saber e reputação;
    - *Procuradorias dos Estados e do DF (PGE / PGDF)*: Representação judicial e consultoria jurídica das respectivas unidades federadas. Ingresso na carreira por concurso público de provas e títulos com participação da OAB;
    - *Procuradoria-Geral da Fazenda Nacional (PGFN)*: Órgão da AGU competente privativamente para a execução da dívida ativa de natureza tributária da União (art. 131, § 3º).
  - *2. Advocacia Privada (Art. 133)*:
    - O advogado é **indispensável à administração da justiça**, sendo inviolável por seus atos e manifestações no exercício da profissão, nos limites da lei.
  - *3. Defensoria Pública (Art. 134 e ECs 45, 74 e 80)*:
    - Instituição permanente, essencial à função jurisdicional, incumbindo-lhe, como expressão e instrumento do regime democrático, fundamentalmente, a orientação jurídica, a promoção dos direitos humanos e a **defesa, em todos os graus, judicial e extrajudicial, dos direitos individuais e coletivos, de forma integral e gratuita, aos necessitados**;
    - *Autonomias Constitucionais (§§ 2º e 3º)*: Possui **autonomia funcional, administrativa e iniciativa para sua proposta orçamentária** (conferida à DPE pela EC 45/2004 e à DPU/DPDF pela EC 74/2013);
    - *Vedação expressa (§ 1º)*: Aos membros da Defensoria Pública é expressamente **vedado o exercício da advocacia fora das atribuições institucionais**!
  - Referências: CF/88, arts. 131 a 135; STF ADI 5.296/DF e ADI 3.964/DF.
- **Forma**: Muito sólida e equilibrada (3095 palavras).
- **Fixação**: 9 questões comentadas com alto rigor técnico (tec_3451291, tec_3569507, tec_3631400, tec_3013399, tec_3014256, tec_3179406, tec_2681264, tec_2007709, tec_2007714).
- **Sugestão de ação**: MANTER.

---
"""

ACHADOS_T6 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estrutura-organica-garantias-institucionais-poder-judiciario",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar o Judiciario na formula Cupula, Conselho e Quatro Ramos e a regra de ouro da motivacao obrigatoria de todas as decisoes sob pena de nulidade absoluta (art. 93 IX)",
        "fonte": "CF/88 arts. 92, 93 IX e 99; STF AI 791.292 (Tema 339)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estatuto-magistratura-garantias-vedacoes-carreira-judicial",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar o tripe das garantias dos juizes (vitaliciedade em 2 anos com perda de cargo so por transito em julgado) versus as cinco vedacoes incluindo a quarentena de saida de 3 anos",
        "fonte": "CF/88 art. 95 e par. unico"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/orgao-especial-quinto-constitucional-reserva-plenario",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar o procedimento do Quinto Constitucional em tres etapas (lista sextupla, triplice e nomeacao em 20 dias) e a Clausula de Reserva de Plenário da Sumula Vinculante 10",
        "fonte": "CF/88 arts. 94 e 97; STF Sumula Vinculante 10"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/conselho-nacional-justica-estrutura-composicao-fiscalizacao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar a composicao dos 15 membros do CNJ pelo mnemonico tematico e a tese da competencia disciplinar concorrente originaria do CNJ fixada na ADI 4.638 do STF",
        "fonte": "CF/88 art. 103-B; STF ADI 3.367 e ADI 4.638"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/supremo-tribunal-federal-composicao-competencias-jurisprudencia",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar a cupula do STF pelo mnemonico Somos Todos Futebol (11 ministros natos entre 35 e 70 anos) e as quatro competencias originarias mais cobradas do art. 102 I",
        "fonte": "CF/88 arts. 101 e 102 atualizados pela EC 122/2022"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/superior-tribunal-justica-deslocamento-competencia",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a divisao tripartite dos 33 Ministros do STJ, o filtro da relevancia do Recurso Especial inserido pela EC 125/2022 e o Incidente de Deslocamento de Competencia (art. 109 par. 5o)",
        "fonte": "CF/88 arts. 104, 105 (EC 125/2022) e art. 109 par. 5o"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/justicas-federal-trabalho",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar a regra de presenca da Uniao na Justica Federal (art. 109 I) destacando as quatro excecoes constitucionais e que causas de servidores estatutarios pertencem a Justica Comum (ADI 3.395)",
        "fonte": "CF/88 arts. 109 I e 114; STF ADI 3.395 e Sumula 556"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/justicas-eleitoral-militar-tribunais-estaduais",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Diferenciar a Justica Militar da Uniao (julga civil no art. 124) da Justica Militar Estadual (Sumula 53 do STJ proibe absolutamente julgamento de civis) e criacao de TJM com efetivo acima de 20 mil",
        "fonte": "CF/88 arts. 124 e 125; STJ Sumula 53"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/precatorios-requisicoes-pequeno-valor",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Contrastar RPV (pagamento direto em 60 dias) com Precatorios (regra do 2 de abril da EC 114/2021) e a superpreferencia dos creditos alimentares de idosos/doentes graves ate o triplo da RPV",
        "fonte": "CF/88 art. 100 atualizado pelas ECs 113 e 114/2021"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/preferencias-cessao-uso-precatorios",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar a cessao de precatorios a terceiros sem concordancia do devedor e o uso como moeda de compensacao com divida ativa e compra de imoveis publicos (art. 100 par. 11)",
        "fonte": "CF/88 art. 100 paragrafos 8o a 21 e Sumula Vinculante 17"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/ministerio-publico-missao-principios-funcoes",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Apresentar o Ministerio Publico nos tres principios institucionais U-I-I e suas funcoes privativas (acao penal publica) e vedacao expressa de consultoria a orgaos publicos (art. 129 IX)",
        "fonte": "CF/88 arts. 127 a 129 e STF RE 593.727 (Tema 184)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/ministerio-publico-garantias-vedacoes-controle",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Confrontar o PGR (indicacao presidencial, maioria absoluta do Senado e destituicao pelo Senado) com o PGJ (lista triplice votada, 15 dias para escolha do Governador e posse automatica do mais votado)",
        "fonte": "CF/88 arts. 128 e 130-A"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/advocacia-publica-advocacia-defensoria-publica",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar as Funcoes Essenciais na triade Advocacia Publica, Advocacia Privada e Defensoria Publica destacando a autonomia orcamentaria e vedacao de advocacia privada para Defensores",
        "fonte": "CF/88 arts. 131 a 135 atualizados pelas ECs 45, 74 e 80"
    }
]

if __name__ == "__main__":
    append_report_block(THEME6_TEXT, mode="a")
    append_achados(ACHADOS_T6)
    print("Tema 6 gravado com sucesso no relatorio e achados.csv.")
