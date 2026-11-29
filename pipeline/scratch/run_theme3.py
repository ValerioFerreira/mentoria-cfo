import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEME3_TEXT = """## Direitos e garantias fundamentais (direito-constitucional/direitos-garantias-fundamentais)

### Teoria geral dos direitos fundamentais — `direito-constitucional/teoria-geral-direitos-fundamentais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Apresentação exemplar da distinção entre direitos e garantias (Rui Barbosa), dimensões/gerações (Karel Vasak e Norberto Bobbio), teoria dos quatro status de Georg Jellinek (passivo, negativo, positivo e ativo), características (universalidade, relatividade, indisponibilidade, imprescritibilidade) e eficácias (vertical, horizontal e diagonal).
- **Lacunas**: Nenhuma. O texto aborda a teoria dos limites dos limites (*Schranken-Schranken*), o princípio da proibição do excesso (*Übermassverbot*) e a proteção do núcleo essencial (*Wesensgehalt*).
- **Didática**: Excelente. A presença de 11 questões de fixação dá robustez extrema ao estudo.
- **Como eu explicaria**: Estruturaria as Gerações e os Status em duas matrizes visuais:
  - *Matriz dos Quatro Status de Jellinek*:
    1. *Status Passivo (Subjectionis)*: O indivíduo em posição de subordinação ao Estado (deveres jurídicos e sujeição ao poder de império);
    2. *Status Negativo (Libertatis)*: O indivíduo no seu espaço de liberdade imune à interferência estatal (direitos civis de 1ª dimensão / não fazer do Estado);
    3. *Status Positivo (Civitatis)*: O indivíduo como credor de prestações materiais e serviços públicos do Estado (direitos sociais de 2ª dimensão / fazer do Estado);
    4. *Status Ativo (Activae Civitatis)*: O indivíduo participando diretamente da formação da vontade política do Estado (direitos políticos e voto).
  - *Matriz das Dimensões no Lema da Revolução Francesa*:
    - 1ª Dimensão = **Liberdade** (direitos civis e políticos, abstenção estatal, séc. XVIII);
    - 2ª Dimensão = **Igualdade** (direitos sociais, econômicos e culturais, prestação positiva, séc. XX);
    - 3ª Dimensão = **Fraternidade/Solidariedade** (direitos difusos, meio ambiente, paz, autodeterminação dos povos);
    - 4ª Dimensão (Norberto Bobbio / Paulo Bonavides) = Engenharia genética, biotecnologia, globalização política e democracia substantiva;
    - 5ª Dimensão (Paulo Bonavides) = Paz mundial.
  - Referências: CF/88, art. 5º, §§ 1º a 3º; Georg Jellinek (*System der subjektiven öffentlichen Rechte*); Norberto Bobbio (*A Era dos Direitos*); Paulo Bonavides (*Curso de Direito Constitucional*).
- **Forma**: Muito sólida e equilibrada.
- **Fixação**: 11 questões de alta qualidade comentadas minuciosamente.
- **Sugestão de ação**: MANTER.

### Direitos e deveres individuais: introdução, igualdade e legalidade — `direito-constitucional/direitos-deveres-individuais-introducao-igualdade-legalidade`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Análise impecável da titularidade dos direitos fundamentais no caput do art. 5º (interpretação extensiva do STF abrangendo brasileiros e estrangeiros residentes ou em trânsito no país, além de apátridas e pessoas jurídicas no que for compatível).
- **Lacunas**: Nenhuma. Aborda as ações afirmativas e cotas raciais (STF ADPF 186 e ADC 41), igualdade material vs. formal, princípio da legalidade ampla (art. 5º, II) vs. estrita legalidade administrativa (art. 37, caput), vedação à tortura e o uso de algemas sob a Súmula Vinculante 11.
- **Didática**: A articulação entre texto e jurisprudência vinculante dá muita segurança ao estudante.
- **Como eu explicaria**: Destacaria a fórmula mnemônica do uso de algemas da Súmula Vinculante 11:
  - *Mnemônico **PRFV** (Pressupostos da SV 11)*:
    - O uso de algemas só é lícito em casos de:
      - **P**erigo à integridade física própria ou alheia;
      - **R**esistência à prisão;
      - **F**uga (fundado receio de fuga);
      - **V**iolência iminente.
    - *Requisito formal inafastável*: Justificativa **por escrito** sob pena de responsabilidade disciplinar, civil e penal do agente e de nulidade da prisão ou do ato processual a que se refere.
  - *O Princípio da Legalidade em Dois Prismas*:
    - Para o Particular (art. 5º, II): "Ninguém será obrigado a fazer ou deixar de fazer alguma coisa senão em virtude de lei". Autonomia da vontade: o que a lei não proíbe, é permitido.
    - Para a Administração Pública (art. 37, caput): Legalidade estrita: o administrador público só pode agir quando e como a lei expressamente autoriza ou determina.
  - Referências: CF/88, art. 5º, caput, I, II e III; STF Súmula Vinculante 11; STF ADPF 186 (Cotas Universitárias) e ADC 41.
- **Forma**: Padrão editorial de alta precisão.
- **Fixação**: 7 questões comentadas (tec_2578554, tec_1663430, tec_958545, tec_673869, tec_674083, tec_786465, tec_555497), gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Liberdades: manifestação, consciência, crença e expressão — `direito-constitucional/liberdades-manifestacao-consciencia-crenca-expressao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Rigorosa análise do art. 5º, incisos IV, V, VI, VII, VIII e IX da CF/88.
- **Lacunas**: Nenhuma. Incorpora o julgamento da ADPF 130 (Lei de Imprensa e posição de preferência da liberdade de expressão), a vedação do anonimato, a escusa de consciência / objeção por motivo religioso (art. 5º, VIII) e o Tema 386 do STF (diploma de jornalismo inexigível).
- **Didática**: Excelente clareza na distinção entre liberdade de expressão e direito de resposta proporcional ao agravo (art. 5º, V).
- **Como eu explicaria**: Sistematizaria a Escusa de Consciência (Art. 5º, VIII) na "Regra dos Dois Passos da Perda de Direitos":
  - *Passo 1*: O cidadão alega imperativo de consciência (motivo de crença religiosa ou convicção filosófica/política) para se eximir de obrigação legal a todos imposta (ex.: serviço militar obrigatório em tempo de paz).
    - Ele pode se recusar? **SIM**, a Constituição garante essa liberdade de consciência.
  - *Passo 2*: O Estado então fixa uma **prestação alternativa** prevista em lei.
    - Se ele cumprir a prestação alternativa: seus direitos políticos permanecem intactos.
    - Se ele **recusar também a prestação alternativa**: aí sim incidirá a restrição de seus direitos políticos (privação dos direitos políticos por perda/suspensão, conforme o art. 15, IV da CF).
  - *Pegadinha do Anonimato*: A manifestação do pensamento é livre, sendo **vedado o anonimato**. Por isso, denúncias anônimas não podem servir por si sós para instaurar ação penal, mas podem deflagrar investigação preliminar para apurar a verossimilhança dos fatos (STF e STJ).
  - Referências: CF/88, art. 5º, IV a IX e art. 15, IV; STF ADPF 130, ADI 4.439 (Ensino religioso confessional nas escolas públicas) e RE 611.874 (Tema 386).
- **Forma**: Impecável.
- **Fixação**: 8 questões de bancas (tec_3526877, tec_2681265, tec_3884812, tec_2016371, tec_2062964, tec_2236455, tec_2579399, tec_2609614) com gabaritos C, C, C, C, E, C, B e C comentados com rigor.
- **Sugestão de ação**: MANTER.

### Intimidade, sigilos bancário/fiscal e inviolabilidade domiciliar — `direito-constitucional/intimidade-sigilos-bancario-fiscal-inviolabilidade-domiciliar`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com a jurisprudência mais recente do STF (Tema 280 da Repercussão Geral sobre violação de domicílio pela polícia) e com a LC 105/2001 (transferência de sigilo bancário ao Fisco - STF RE 601.314).
- **Lacunas**: Nenhuma.
- **Didática**: A tabela de situações de ingresso no domicílio (dia vs. noite) é padrão ouro de ensino em direito constitucional.
- **Como eu explicaria**: Estruturaria o art. 5º, XI na clássica "Matriz da Casa como Asilo Inviolável":
  - *Definição ampla de Domicílio (STF)*: Abarca não só a residência familiar, mas qualquer aposento ocupado de habitação coletiva (quarto de hotel ocupado), trailers, barcos e compartimentos privados não abertos ao público onde alguém exerce profissão (consultório médico, escritório de advocacia).
  - *Quando é permitido entrar na casa sem o consentimento do morador?*
    - **A QUALQUER HORA (Dia ou Noite)**:
      1. Flagrante delito;
      2. Desastre;
      3. Para prestar socorro.
    - **SOMENTE DURANTE O DIA**:
      4. Por determinação judicial (exige mandado judicial prévio).
    - *O Marco Temporal do Dia (Lei 13.869/2019 - Abuso de Autoridade)*: O cumprimento de mandado de busca e apreensão domiciliar só pode ocorrer entre as **05h00 e as 21h00** (cumprir mandado entre 21h e 05h configura crime de abuso de autoridade, art. 22 da Lei 13.869/2019).
    - *A Tese do Tema 280 do STF*: A entrada forçada em domicílio sem mandado judicial, mesmo em caso de crime permanente (como tráfico de drogas), só é legítima se amparada em **fundadas razões (justa causa prévia)** devidamente justificadas pelas circunstâncias fáticas anteriores, e não por mera intuição policial.
  - Referências: CF/88, art. 5º, X e XI; STF RE 603.616/RO (Tema 280); Lei nº 13.869/2019, art. 22.
- **Forma**: Muito precisa e clara.
- **Fixação**: 7 questões sólidas (tec_3526875, tec_2681267, tec_3451698, tec_3451700, tec_3564057, tec_3564065, tec_3631398), gabaritos plenamente fundamentados.
- **Sugestão de ação**: MANTER.

### Sigilo de comunicações, interceptação telefônica e liberdade profissional — `direito-constitucional/sigilo-comunicacoes-interceptacao-telefonica-liberdade-profissional`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Perfeita distinção entre interceptação telefônica (comunicação em fluxo entre terceiros), escuta telefônica (comunicação captada por terceiro com consentimento de um dos interlocutores) e gravação clandestina (gravação por um dos próprios interlocutores sem conhecimento do outro - lícita para legítima defesa segundo o STF).
- **Lacunas**: Nenhuma. Análise da Lei nº 9.296/1996 atualizada pelo Pacote Anticrime (Lei 13.964/2019 - captação ambiental) e da liberdade profissional (art. 5º, XIII - norma de eficácia contida, SV 70, 323 e 547).
- **Didática**: A diferenciação dos tipos de sigilo (correspondência, telegrafia, dados e telefônico) e seus graus de relatividade é muito precisa.
- **Como eu explicaria**: Sistematizaria os três tipos de captação de áudio e os limites da interceptação:
  - *Tabela das 3 Formas de Captação*:
    1. *Interceptação Telefônica em sentido estrito*: Feita por terceiro sem que nenhum dos dois interlocutores saiba -> **EXIGE ORDEM JUDICIAL** (art. 5º, XII e Lei 9.296/1996);
    2. *Escuta Telefônica*: Feita por terceiro com a autorização de UM dos interlocutores -> Exige ordem judicial em regra para instrução criminal;
    3. *Gravação Clandestina*: Feita por um dos próprios participantes da conversa sem o consentimento do outro -> **É LÍCITA** e prescinde de autorização judicial quando utilizada em autodefesa ou defesa de direitos em processo (STF Tema 97 da Repercussão Geral - RE 583.937).
  - *A Dupla Exigência da Interceptação no Art. 5º, XII*:
    - Só pode ser determinada:
      - 1. Por **Ordem Judicial** (cláusula de reserva de jurisdição: CPI, Ministério Público ou Polícia NÃO podem decretar!);
      - 2. Para fins de **investigação criminal ou instrução processual penal** (JAMAIS para processo civil ou administrativo disciplinar originário, embora caiba prova emprestada posterior).
  - Referências: CF/88, art. 5º, XII e XIII; Lei 9.296/1996; STF RE 583.937/RJ (Tema 97); Súmulas Vinculantes 70 e 323.
- **Forma**: Padrão técnico irrepreensível.
- **Fixação**: 8 questões comentadas (tec_3526879, tec_2681268, tec_2063628, tec_2236458, tec_2334283, tec_2579402, tec_2579407, tec_2609616), gabaritos D, E, D, C, D, C, D e A corretos.
- **Sugestão de ação**: MANTER.

### Informação, locomoção, reunião, associação, propriedade e herança — `direito-constitucional/informacao-locomocao-reuniao-associacao-propriedade-heranca`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto atualizado com a guinada jurisprudencial do STF sobre direito de reunião no Tema 855 da Repercussão Geral (RE 806.339: o aviso prévio não é condição de validade da manifestação pública).
- **Lacunas**: Nenhuma. Aborda o direito de propriedade e sua função social (art. 5º, XXII e XXIII), a desapropriação (XXIV) e a requisição administrativa em perigo público iminente (art. 5º, XXV - indenização ulterior somente se houver dano!).
- **Didática**: Excelente detalhamento das garantias de associação (art. 5º, XVII a XXI: dissolução compulsória só por decisão judicial transitada em julgado; suspensão por decisão judicial sem exigir trânsito).
- **Como eu explicaria**: Estruturaria o Direito de Reunião e o de Associação em dois quadros mnemônicos:
  - *O Direito de Reunião (Art. 5º, XVI e STF Tema 855)*:
    - Requisitos: Todos podem reunir-se pacificamente, sem armas, em locais abertos ao público, **independentemente de autorização**, desde que não frustrem outra reunião anteriormente convocada para o mesmo local, sendo apenas exigido **prévio aviso** à autoridade competente.
    - *Tese Paradigmática do STF (RE 806.339)*: A falta de notificação formal prévia NÃO torna a reunião ilegal, desde que haja publicidade anterior (notícias, redes sociais) que permita ao Poder Público garantir a segurança e o trânsito.
  - *O Direito de Associação (Arts. 5º, XVII a XXI)*:
    - Criação de associações: independe de autorização do Estado; vedada a interferência estatal em seu funcionamento;
    - Ninguém pode ser compelido a associar-se ou a permanecer associado;
    - *Intervenção Judicial*:
      - Para **Suspender** as atividades: basta **decisão judicial** (mesmo liminar ou de 1º grau);
      - Para **Dissolver compulsoriamente** a associação: exige **decisão judicial TRANSITADA EM JULGADO** (não cabe liminar para dissolver!).
  - Referências: CF/88, art. 5º, XIV a XXI e XXV; STF RE 806.339/SE (Tema 855); RE 573.232 (Representação associativa processual com autorização expressa).
- **Forma**: Estrutura analítica excelente.
- **Fixação**: 8 questões selecionadas (tec_3451702, tec_3451703, tec_3564036, tec_3564058, tec_3564066, tec_3631399, tec_2063630, tec_2236459), gabaritos D, E, B, E, C, C, A e D comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Direitos fundamentais: informação e segurança jurídica — `direito-constitucional/direitos-fundamentais-informacao-seguranca-juridica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto examinado na revisão e aprovado com mérito. Apresenta o direito de certidão (art. 5º, XXXIV, "b"), direito de petição (art. 5º, XXXIV, "a" - ambos independentes de pagamento de taxas) e a cláusula da segurança jurídica (art. 5º, XXXVI: ato jurídico perfeito, direito adquirido e coisa julgada).
- **Lacunas**: Nenhuma.
- **Didática**: Muito transparente ao demonstrar que a lei não prejudicará o direito adquirido, mas que inexiste direito adquirido contra nova Constituição ou contra regime jurídico/tributário instituído por lei (entendimento consolidado do STF).
- **Como eu explicaria**: Sistematizaria os três escudos da segurança jurídica do art. 5º, XXXVI:
  - *1. Ato Jurídico Perfeito*: Aquele já consumado e aperfeiçoado segundo a lei vigente ao tempo em que se efetuou (*tempus regit actum*);
  - *2. Coisa Julgada*: Decisão judicial de que já não caiba mais nenhum recurso (segurança e pacificação social);
  - *3. Direito Adquirido*: Aquele que o seu titular, ou alguém por ele, já pode exercer imediatamente, pois todos os requisitos legais foram preenchidos antes da alteração da lei.
  - *As Duas Exceções Capitais do STF (Pegadinhas de Prova)*:
    - 1. **Não há direito adquirido contra o Poder Constituinte Originário**: Uma nova Constituição rompe a ordem jurídica anterior e pode extinguir direitos que existiam antes dela;
    - 2. **Não há direito adquirido a regime jurídico ou a fórmula de cálculo de vencimentos/tributos**: O servidor público tem direito à irredutibilidade do valor nominal do seu subsídio/remuneração, mas não tem direito à imutabilidade da estrutura da sua carreira ou fórmula de cálculo de gratificações.
  - Referências: CF/88, art. 5º, XXXIII a XXXVI; LINDB, art. 6º; STF RE 563.965/RN (Tema 41 da Repercussão Geral).
- **Forma**: Muito boa, sem redundâncias.
- **Fixação**: 8 questões comentadas de forma primorosa (tec_2775253, tec_2984632, tec_2984633, tec_3106689, tec_3145671, tec_3262125, tec_2681270, tec_2007712), gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Juiz natural, Tribunal do Júri e garantias penais — `direito-constitucional/juiz-natural-juri-garantias-penais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Texto rigorosamente alinhado aos princípios do juiz natural (art. 5º, LIII e XXXVII - vedação de tribunal de exceção), anterioridade penal e reserva legal (art. 5º, XXXIX) e às quatro alíneas do Tribunal do Júri (art. 5º, XXXVIII).
- **Lacunas**: Nenhuma. O texto aborda a soberania dos veredictos, o sigilo das votações, a plenitude de defesa e a competência exclusiva para o julgamento dos crimes dolosos contra a vida (consumados e tentados).
- **Didática**: Excelente correlação com a jurisprudência criminal do STF e STJ.
- **Como eu explicaria**: Estruturaria o Tribunal do Júri no mnemônico **SP-SC**:
  - *As Quatro Garantias Constitucionais do Júri (Art. 5º, XXXVIII)*:
    - **S**igilo das votações (sala especial/secreta, incomunicabilidade dos jurados);
    - **P**lenitude de defesa (mais ampla que a ampla defesa comum: o defensor pode usar argumentos jurídicos, morais, religiosos e sociais);
    - **S**oberania dos veredictos (o tribunal de 2º grau pode anular o júri se a decisão for manifestamente contrária à prova dos autos, mas JAMAIS pode condenar ou absolver o réu diretamente: deve mandá-lo a novo júri!);
    - **C**ompetência para o julgamento dos crimes dolosos contra a vida (homicídio, induzimento ao suicídio/automutilação, infanticídio e aborto).
  - *Pegadinha Mortal de Prova*: O **Latrocínio** (roubo seguido de morte, art. 157, § 3º, II do CP) é crime contra o patrimônio qualificado pelo resultado morte! Portanto, a competência é do **Juiz Criminal Singular** e **NÃO** do Tribunal do Júri (Súmula 603 do STF).
  - Referências: CF/88, art. 5º, XXXVII, XXXVIII, XXXIX e LIII; STF Súmula 603 e Súmula Vinculante 45.
- **Forma**: Padrão técnico irrepreensível.
- **Fixação**: 8 questões comentadas detalhadamente (tec_2775254, tec_2984634, tec_3106690, tec_3145672, tec_3262127, tec_2681272, tec_2007713, tec_2016375), gabaritos E, C, C, A, A, A, B e C.
- **Sugestão de ação**: MANTER.

### Penas, crimes inafiançáveis e individualização da pena — `direito-constitucional/penas-crimes-inafiancaveis-individualizacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto atualizado com as Emendas Constitucionais e a jurisprudência do STF. Fidelidade absoluta aos arts. 5º, XLV (intranscendência da pena), XLVI (individualização), XLVII (penas proibidas) e incisos XLII, XLIII e XLIV (crimes inafiançáveis).
- **Lacunas**: Nenhuma.
- **Didática**: A tabela de diferenciação dos crimes inafiançáveis e imprescritíveis é um clássico de eficácia didática.
- **Como eu explicaria**: Estruturaria o confronto dos crimes odiosos no clássico esquema **RACAO / 3TH**:
  - *1. Imprescritíveis e Inafiançáveis (Mnemônico **RA-ÇÃO**)*:
    - **RA**cismo (art. 5º, XLII - abrange a injúria racial e a homofobia/transfobia conforme STF ADO 26 e Lei 14.532/2023);
    - **AÇÃO** de grupos armados, civis ou militares, contra a ordem constitucional e o Estado Democrático (art. 5º, XLIV).
    - Ambos sujeitos à pena de reclusão!
  - *2. Inafiançáveis e Insuscetíveis de Graça ou Anistia (Mnemônico **3TH**)*:
    - **T**ortura;
    - **T**ráfico ilícito de entorpecentes e drogas afins;
    - **T**errorismo;
    - **H**ediondos (definidos na Lei 8.072/1990).
    - *Atenção de prova*: Os crimes do **3TH NÃO são imprescritíveis** na CF/88! Prescrevem conforme os prazos ordinários do Código Penal.
  - *As 5 Penas Proibidas no Brasil (Art. 5º, XLVII)*:
    - a) De morte (salvo em caso de guerra declarada, art. 84, XIX);
    - b) De caráter perpétuo;
    - c) De trabalhos forçados;
    - d) De banimento;
    - e) Cruéis.
  - Referências: CF/88, art. 5º, XLII a XLVII; STF ADO 26 (Homofobia) e Lei Federal nº 14.532/2023.
- **Forma**: Impecável e estruturada com primor.
- **Fixação**: 8 questões comentadas de alto nível (tec_2775255, tec_2984636, tec_3106691, tec_3145673, tec_3262128, tec_2681273, tec_2016372, tec_2016376), gabaritos D, D, B, B, E, E, D e D.
- **Sugestão de ação**: MANTER.

### Processo justo, provas ilícitas e prisão processual — `direito-constitucional/processo-justo-prova-prisao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto em estrita consonância com os postulados do devido processo legal (art. 5º, LIV), contraditório e ampla defesa (LV), vedação das provas ilícitas e frutos da árvore envenenada (LVI), presunção de inocência (LVII) e prisão processual (LXI).
- **Lacunas**: Nenhuma. Contempla a tese das ADCs 43, 44 e 54 do STF (prisão pena somente após o trânsito em julgado, vedada execução provisória automática em 2ª instância).
- **Didática**: A explicação da teoria dos frutos da árvore envenenada (*fruits of the poisonous tree*) e das exceções da fonte independente e descoberta inevitável é precisa.
- **Como eu explicaria**: Estruturaria o raciocínio das Provas Ilícitas e da Prisão em dois blocos:
  - *1. Provas Ilícitas vs. Frutos da Árvore Envenenada (Art. 5º, LVI)*:
    - Prova Ilícita por derivação: a contaminação da prova original anula todas as provas que dela derivaram diretamente.
    - *Exceções de Salvação da Prova*:
      - a) Fonte Independente: se a prova secundária foi obtida por via probatória autônoma e desvinculada da ilícita;
      - b) Descoberta Inevitável: se a prova seria fatalmente encontrada no curso regular da investigação por procedimentos policiais de rotina.
  - *2. A Regra Constitucional da Prisão (Art. 5º, LXI)*:
    - Ninguém será preso senão em:
      - 1. **Flagrante delito**; ou
      - 2. Por **ordem escrita e fundamentada de autoridade judiciária competente** (mandado de prisão preventiva ou temporária);
      - *Exceção constitucional expressa*: nos casos de **transgressão militar** ou **crime propriamente militar**, definidos em lei (nestes casos, a autoridade militar administrativa pode prender sem ordem judicial prévia).
  - Referências: CF/88, art. 5º, LIV a LXI; CPP, art. 157; STF ADCs 43, 44 e 54 (Presunção de não culpabilidade).
- **Forma**: Padrão técnico exemplar.
- **Fixação**: 8 questões selecionadas (tec_2775257, tec_2984638, tec_3106692, tec_3145674, tec_3262129, tec_2681274, tec_2016373, tec_2016377), gabaritos comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Garantias do preso, gratuidade e proteção de dados — `direito-constitucional/garantias-preso-gratuidade-protecao-dados`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto atualizado com a Emenda Constitucional nº 115/2022, que elevou a proteção de dados pessoais (inclusive nos meios digitais) ao status de direito fundamental expresso no art. 5º, inciso LXXIX da CF/88.
- **Lacunas**: Nenhuma. Apresenta o direito ao silêncio (*nemo tenetur se detegere* - art. 5º, LXIII), identificação dos responsáveis pelo interrogatório (LXIV), audiência de custódia (STF ADPF 347 e Pacto de San José), gratuidade de certidão de nascimento e óbito para os reconhecidamente pobres (LXXVI) e gratuidade das ações de habeas corpus e habeas data (LXXVII).
- **Didática**: A incorporação do art. 5º, LXXIX pós-EC 115/2022 demonstra perfeita atualidade.
- **Como eu explicaria**: Sistematizaria os Direitos do Preso e a Proteção de Dados:
  - *A Tríade de Direitos do Preso no Art. 5º, LXIII e LXIV*:
    1. Direito de ser informado sobre seus direitos, entre os quais o de **permanecer calado** (o silêncio jamais pode ser interpretado em prejuízo do réu nem usado como presunção de culpa);
    2. Garantia de **assistência da família e de advogado** de sua escolha ou da Defensoria Pública;
    3. Direito à **identificação dos responsáveis por sua prisão** ou por seu interrogatório policial (vedação de agentes encapuzados ou anônimos no ato prisional).
  - *A Novidade da EC 115/2022 (Proteção de Dados Pessoais)*:
    - Inseriu o art. 5º, LXXIX: "é assegurado, nos termos da lei, o direito à proteção dos dados pessoais, inclusive nos meios digitais".
    - Inseriu o art. 22, XXX: competência legislativa privativa da União para legislar sobre proteção e tratamento de dados pessoais (LGPD - Lei 13.709/2018).
  - Referências: CF/88, art. 5º, LXII a LXXIX; EC 115/2022; STF ADPF 347 (Audiência de custódia e Estado de Coisas Inconstitucional).
- **Forma**: Muito organizada e atual.
- **Fixação**: 8 questões comentadas (tec_2775259, tec_2984639, tec_3106693, tec_3145675, tec_3262130, tec_2681275, tec_2016374, tec_2016378), gabaritos consistentes.
- **Sugestão de ação**: MANTER.

### Habeas corpus e habeas data — `direito-constitucional/habeas-corpus-habeas-data`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto consolidado em revisão anterior. Fiel aos arts. 5º, LXVIII (HC) e LXXII (HD).
- **Lacunas**: Nenhuma.
- **Didática**: Excelente. A comparação entre HC e HD desfaz qualquer confusão de objeto.
- **Como eu explicaria**: Estruturaria o contraste didático entre os dois remédios na tabela do "Remédio Certo":
  - *Habeas Corpus (Art. 5º, LXVIII)*:
    - *Bem protegido*: Liberdade de locomoção (ir, vir e permanecer);
    - *Legitimidade ativa*: Universal (qualquer pessoa física ou jurídica, nacional ou estrangeira, analfabeto, menor, sem procuração e sem capacidade postulatória / não exige advogado!);
    - *Gratuidade*: Totalmente gratuito (art. 5º, LXXVII);
    - *Hipóteses*: Violência ou coação ilegal ou abuso de poder.
    - *Pegadinha militar*: Não cabe HC contra punição disciplinar militar quanto ao *mérito* (conveniência e oportunidade da punição militar), mas **CABE SIM** para examinar a *legalidade* do ato (competência formal da autoridade, devido processo e previsão legal - STF e STJ).
  - *Habeas Data (Art. 5º, LXXII e Lei 9.507/1997)*:
    - *Bem protegido*: Dados e informações pessoais do impetrante constantes de bancos de dados governamentais ou de caráter público (natureza personalíssima: não cabe para dados de terceiros, salvo herdeiro/cônjuge para informações do falecido);
    - *Exigência inafastável (Súmula 2 do STJ)*: Exige **comprovação de prévia recusa** ou omissão da autoridade administrativa (prazo de 10 dias para fornecimento ou 15 dias para retificação). Sem recusa comprovada, há falta de interesse de agir!
    - *Gratuidade*: Ação judicial gratuita, mas o pedido administrativo inicial pode ter custos cartorários de certidão. Exige capacidade postulatória (precisa de advogado!).
  - Referências: CF/88, art. 5º, LXVIII e LXXII; Lei 9.507/1997; STJ Súmula 2; STF Súmula 690.
- **Forma**: Impecável e direta.
- **Fixação**: 8 questões comentadas de alto nível (tec_2775260, tec_2984640, tec_3106694, tec_3145676, tec_3262131, tec_2681276, tec_2063625, tec_2063629), gabaritos D, D, B, C, A, C, C e C.
- **Sugestão de ação**: MANTER.

### Mandado de segurança individual e coletivo — `direito-constitucional/mandado-seguranca-individual-coletivo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com a Lei nº 12.016/2009 e com os incisos LXIX e LXX do art. 5º da CF/88.
- **Lacunas**: Nenhuma.
- **Didática**: A definição de direito líquido e certo como matéria fática demonstrada de plano por prova documental pré-constituída é cirúrgica.
- **Como eu explicaria**: Estruturaria o Mandado de Segurança na regra dos "Cinco Traços Vitais da Lei 12.016/2009":
  - 1. *Objeto e Natureza Residual*: Protege **direito líquido e certo**, não amparado por *habeas corpus* ou *habeas data*, quando o responsável pela ilegalidade ou abuso de poder for autoridade pública ou agente de pessoa jurídica no exercício de atribuições do Poder Público;
  - 2. *Direito Líquido e Certo*: É aquele comprovado **de plano** por meio de **prova pré-constituída (documental)** anexada à petição inicial. No MS **NÃO HÁ dilação probatória** (não cabe perícia, oitiva de testemunhas ou prova testemunhal!);
  - 3. *Prazo Decadencial*: **120 dias** contados da ciência oficial do ato impugnado pelo interessado (prazo de decadência que não se interrompe nem se suspende);
  - 4. *Legitimidade Ativa no Mandado de Segurança Coletivo (Art. 5º, LXX)*:
    - a) Partido político com representação no Congresso Nacional (basta 1 Deputado Federal ou 1 Senador);
    - b) Organização sindical, entidade de classe ou associação legalmente constituída e em funcionamento há pelo menos **um ano**, em defesa dos interesses de seus membros ou associados (a exigência de 1 ano de funcionamento vale **apenas para associação**, e não para partidos ou sindicatos!).
  - 5. *Custas e Honorários*: O MS não é gratuito (paga custas ordinárias), mas a Lei 12.016/2009 veda a condenação em honorários advocatícios sucumbenciais (Súmulas 512 do STF e 105 do STJ).
  - Referências: CF/88, art. 5º, LXIX e LXX; Lei nº 12.016/2009; Súmula 512 do STF e Súmula 105 do STJ.
- **Forma**: Estrutura analítica exemplar.
- **Fixação**: 8 questões completas (tec_2775261, tec_2984641, tec_3106695, tec_3145677, tec_3262132, tec_2681277, tec_2063626, tec_2236453), gabaritos fundamentados com esmero.
- **Sugestão de ação**: MANTER.

### Mandado de injunção e tutela coletiva — `direito-constitucional/mandado-injuncao-tutela-coletiva`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto ajustado à Lei nº 13.300/2016 e à jurisprudência do STF que adotou a teoria concretista intermediária e geral.
- **Lacunas**: Nenhuma. Confronta o Mandado de Injunção (art. 5º, LXXI) com a Ação Direta de Inconstitucionalidade por Omissão (art. 103, § 2º) e a Ação Popular (art. 5º, LXXIII).
- **Didática**: A evolução das correntes doutrinárias (não concretista x concretista) é exposta com admirável clareza.
- **Como eu explicaria**: Estruturaria o Mandado de Injunção e a Ação Popular em dois blocos de distinção:
  - *1. O Mandado de Injunção (Art. 5º, LXXI e Lei 13.300/2016)*:
    - Cabimento: Sempre que a **falta de norma regulamentadora** torne inviável o exercício dos direitos e liberdades constitucionais e das prerrogativas inerentes à nacionalidade, à soberania e à cidadania.
    - *Efeito da Decisão (Teoria Concretista)*: O STF e o Judiciário não se limitam a avisar o legislador; eles fixam as condições sob as quais o direito será exercido ou determinam a aplicação analógica de legislação existente (ex.: aplicação da Lei de Greve da iniciativa privada aos servidores públicos no MI 670, MI 708 e MI 712).
  - *2. A Ação Popular (Art. 5º, LXXIII e Lei 4.717/1965)*:
    - *Quem pode propor?* Apenas o **Cidadão** (pessoa física em pleno gozo dos direitos políticos, comprovado pelo título de eleitor). Pessoa jurídica NÃO tem legitimidade ativa (Súmula 365 do STF)!
    - *Finalidade*: Anular ato lesivo ao patrimônio público ou de entidade de que o Estado participe, à moralidade administrativa, ao meio ambiente e ao patrimônio histórico e cultural.
    - *Gratuidade*: O autor é **isento de custas judiciais e do ônus da sucumbência**, SALVO comprovada má-fé.
  - Referências: CF/88, art. 5º, LXXI e LXXIII; Lei 13.300/2016 e Lei 4.717/1965; STF MI 670/ES e Súmula 365.
- **Forma**: Muito boa.
- **Fixação**: 8 questões comentadas (tec_2775262, tec_2984642, tec_3106696, tec_3145678, tec_3262133, tec_2681278, tec_2063627, tec_2236454), gabaritos E, D, C, D, C, D, A e D.
- **Sugestão de ação**: MANTER.

### Direitos sociais: lista constitucional e reserva do possível — `direito-constitucional/direitos-sociais-lista-constitucional-reserva-possivel`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto atualizado com os 11 direitos sociais expressos no caput do art. 6º da CF/88 (incluindo moradia, alimentação e transporte, acrescentados por emendas constitucionais).
- **Lacunas**: Nenhuma. Debate com densidade teórica a tensão entre a *Reserva do Possível* (limitação orçamentária estatal) e o *Mínimo Existencial* (núcleo irredutível da dignidade humana).
- **Didática**: A fixação dos direitos sociais por meio de siglas e correlações práticas com decisões de fornecimento de medicamentos pelo STF (Tema 793 e Tema 6) é altamente didática.
- **Como eu explicaria**: Ensinaria os 11 Direitos Sociais do art. 6º pelo mnemônico **"EDU MORA LA NO TRANSPORTE, ASSIS PROSSEGUE TRABALHANDO SEMPRE"**:
  - **Edu**cação
  - **Mora**dia
  - **La**zer
  - **Al**imentação
  - **Transporte** (inserido pela EC 90/2015)
  - **Assis**tência aos desamparados
  - **Pro**teção à maternidade e à infância
  - **Segu**rança
  - **Trabalho**
  - **Saúde**
  - **Previ**dência social.
  - *Mínimo Existencial vs. Reserva do Possível*:
    - O Estado alega a "Reserva do Possível" (falta de recursos financeiros) para não cumprir políticas públicas;
    - O Judiciário responde que a reserva do possível não pode ser invocada para aniquilar o "Mínimo Existencial" indispensável a uma vida digna (ex.: fornecimento de leitos de UTI, remédios oncológicos vitais e vagas em creches para a primeira infância, Tema 548 do STF).
  - Referências: CF/88, art. 6º; STF RE 592.581/RS (Dever estatal de garantir condições dignas em presídios); RE 842.844 (Tema 548 - Creches).
- **Forma**: Muito sólida e harmoniosa.
- **Fixação**: 3 questões comentadas (tec_2775263, tec_2775264, tec_2984643), gabaritos B, B e A corretos.
- **Sugestão de ação**: MANTER.

### Direitos dos trabalhadores: os trinta e quatro incisos do art. 7º — `direito-constitucional/direitos-trabalhadores-trinta-quatro-incisos-art`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA
- **Erros de conteúdo**: Nenhum. Rigorosa análise dos 34 incisos do art. 7º da CF/88.
- **Lacunas**: Nenhuma. Destaca o piso salarial, irredutibilidade do salário salvo acordo ou convenção coletiva (inciso VI), jornada padrão de 8h diárias e 44h semanais (inciso XIII), turno ininterrupto de revezamento de 6 horas salvo negociação (inciso XIV) e idade mínima de trabalho (inciso XXXIII).
- **Didática**: Muito estruturada na organização por blocos de remuneração, jornada, descanso e proteção especial.
- **Como eu explicaria**: Sistematizaria a Idade Limite de Trabalho (Art. 7º, XXXIII) no "Quadro das Três Faixas Etárias":
  - *Abaixo de 14 anos*: Proibição **ABSOLUTA** de qualquer trabalho (mesmo como aprendiz);
  - *Dos 14 aos 16 anos incompletos*: Permitido **SOMENTE na condição de APRENDIZ**;
  - *Dos 16 aos 18 anos incompletos*: Permitido o trabalho comum, MAS proibido expressamente o trabalho:
    - 1. **Noturno** (das 22h às 05h na atividade urbana);
    - 2. **Perigoso**;
    - 3. **Insalubre**.
  - *A partir dos 18 anos*: Plena capacidade laborativa (inclusive noturno, insalubre e perigoso).
  - *O Turno Ininterrupto de Revezamento (Inciso XIV)*: Jornada fixada constitucionalmente em **6 horas**, salvo negociação coletiva (Súmula 423 do TST permite fixar até 8h por convenção ou acordo coletivo).
  - Referências: CF/88, art. 7º; Súmula 423 do TST; CLT arts. 402 a 441.
- **Forma**: Excelente divisão temática.
- **Fixação**: 3 questões bem estruturadas (tec_3106697, tec_3145679, tec_3262134), gabaritos B, C e A comentados.
- **Sugestão de ação**: MANTER.

### Direitos coletivos dos trabalhadores e regime dos empregados domésticos — `direito-constitucional/direitos-coletivos-trabalhadores-regime-empregados-domesticos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA
- **Erros de conteúdo**: Nenhum. Análise dos arts. 8º a 11 da CF/88 e do parágrafo único do art. 7º (Emenda Constitucional nº 72/2013 - PEC das Domésticas).
- **Lacunas**: Nenhuma. Trata da unicidade sindical territorial (base não inferior à área de um Município), estabilidade sindical e direito de greve (art. 9º).
- **Didática**: O confronto dos direitos estendidos aos empregados domésticos com os dos trabalhadores urbanos/rurais previne erros de prova.
- **Como eu explicaria**: Destacaria a Regra de Ouro da Liberdade e Unicidade Sindical (Art. 8º):
  - *1. Liberdade Sindical*: A lei não pode exigir autorização do Estado para a fundação de sindicato, ressalvado o registro no órgão competente (Ministério do Trabalho) exclusivamente para controle da unicidade; é vedada ao Poder Público a interferência e a intervenção na organização sindical;
  - *2. Unicidade Sindical Territorial (Art. 8º, II)*: É vedada a criação de mais de uma organização sindical, em qualquer grau, representativa de categoria profissional ou econômica, **na mesma base territorial**, que será definida pelos trabalhadores, não podendo ser inferior à área de **um Município**.
  - *3. Estabilidade Sindical (Art. 8º, VIII)*: É vedada a dispensa do empregado sindicalizado a partir do registro da candidatura a cargo de direção ou representação sindical e, se eleito, ainda que suplente, até **um ano após o final do mandato**, salvo falta grave nos termos da lei.
  - Referências: CF/88, arts. 7º, parágrafo único, e arts. 8º a 11; Súmula Vinculante 40 (Contribuição confederativa).
- **Forma**: Padrão técnico irrepreensível.
- **Fixação**: 3 questões comentadas (tec_2681279, tec_2063632, tec_2236456), gabaritos E, E e E corretos.
- **Sugestão de ação**: MANTER.

### Nacionalidade brasileira: critérios, naturalização, perda e símbolos — `direito-constitucional/nacionalidade-brasileira-criterios-naturalizacao-perda-simbolos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Seção atualizada com a paradigmática **Emenda Constitucional nº 131/2023**, que revolucionou o regime de perda da nacionalidade brasileira no art. 12, § 4º da CF/88.
- **Lacunas**: Nenhuma. Aborda as hipóteses de brasileiro nato (art. 12, I, "a", "b" e "c"), brasileiro naturalizado (art. 12, II), cargos privativos de brasileiro nato (art. 12, § 3º) e distinção entre extradição de nato e naturalizado.
- **Didática**: A exposição dos critérios *jus soli* e *jus sanguinis* e dos cargos privativos é exemplar.
- **Como eu explicaria**: Estruturaria o novo regime pós-EC 131/2023 e os cargos privativos em duas chaves mestras:
  - *1. A Nova Perda de Nacionalidade pós-EC 131/2023 (Fim da perda automática por outra cidadania)*:
    - *Regra antiga (revogada)*: O brasileiro que adquiria voluntariamente outra nacionalidade perdia a brasileira automaticamente, salvo se imposta por lei estrangeira para permanência.
    - *Regra atual (EC 131/2023)*: A aquisição voluntária de outra nacionalidade **NÃO acarreta mais a perda da nacionalidade brasileira**!
    - Agora só perde a nacionalidade brasileira o indivíduo que:
      - a) Fizer **requerimento expresso** por escrito perante autoridade consular/brasileira, ressalvada a hipótese de resultar em apatridia (ninguém pode requerer para virar apátrida);
      - b) Tiver a naturalização cancelada por sentença judicial em virtude de **fraude no processo de naturalização** ou de **atentado contra a ordem constitucional e o Estado Democrático**.
  - *2. Os Cargos Privativos de Brasileiro Nato (Art. 12, § 3º - Mnemônico **MP3.COM**)*:
    - **M**inistro do STF (todos os 11!);
    - **P**residente e Vice-Presidente da República;
    - **P**residente da Câmara dos Deputados;
    - **P**residente do Senado Federal;
    - **C**arreira diplomática;
    - **O**ficial das Forças Armadas (Marinha, Exército e Aeronáutica - *atenção*: não alcança oficiais da PM ou CBM na CF!);
    - **M**inistro de Estado da Defesa (único Ministro de Estado privativo de nato!).
  - *Regra da Extradição (Art. 5º, LI)*: Brasileiro nato **NUNCA** é extraditado pelo Brasil. Naturalizado pode ser extraditado em duas situações: 1. Crime comum cometido **antes** da naturalização; 2. Comprovado envolvimento em tráfico ilícito de entorpecentes a qualquer tempo (antes ou depois!).
  - Referências: CF/88, art. 12, atualizado pela EC 131/2023; STF Extradição 1.585.
- **Forma**: Impecável e plenamente atualizada.
- **Fixação**: 3 questões comentadas (tec_2334284, tec_2579404, tec_2579408), gabaritos D, E e B comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Capacidade eleitoral ativa e passiva: quem vota e quem pode ser votado — `direito-constitucional/capacidade-eleitoral-ativa-passiva-quem-vota`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto fiel aos arts. 14, §§ 1º a 3º da CF/88.
- **Lacunas**: Nenhuma. Detalha o alistamento eleitoral e voto obrigatórios e facultativos, as condições de elegibilidade e a idade mínima constitucional na data da posse.
- **Didática**: A tabela de idades mínimas escalonadas evita qualquer equívoco em prova.
- **Como eu explicaria**: Estruturaria o Alistamento e as Idades Mínimas em duas chaves:
  - *1. Voto Obrigatório vs. Voto Facultativo (Art. 14, § 1º)*:
    - *Obrigatório*: Para os maiores de 18 anos e menores de 70 anos alfabetizados;
    - *Facultativo*: Para os analfabetos, maiores de 70 anos e jovens entre 16 e 18 anos incompletos;
    - *Inalistáveis (Não votam)*: Os estrangeiros e os conscritos (durante o serviço militar obrigatório).
  - *2. A "Escada das Idades Mínimas" de Elegibilidade (Art. 14, § 3º, VI)*:
    - **35 anos**: Presidente, Vice-Presidente da República e Senador;
    - **30 anos**: Governador e Vice-Governador de Estado e do DF;
    - **21 anos**: Deputado Federal, Deputado Estadual, Deputado Distrital, Prefeito, Vice-Prefeito e Juiz de Paz;
    - **18 anos**: Vereador.
    - *Regra Temporal do TSE e Súmula 12*: A idade mínima deve estar completada **na data da posse**, e não no registro da candidatura (salvo para Vereador com 18 anos, que a Lei 9.504/97 exige no registro).
  - Referências: CF/88, art. 14; Lei Federal nº 9.504/1997; Súmula 12 do TSE.
- **Forma**: Padrão técnico exemplar.
- **Fixação**: 3 questões bem elaboradas (tec_2609618, tec_2609623, tec_2775265), gabaritos C, A e D comentados com precisão.
- **Sugestão de ação**: MANTER.

### Direitos políticos negativos: inelegibilidades, perda e suspensão — `direito-constitucional/direitos-politicos-negativos-inelegibilidades-perda-suspensao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. Análise cirúrgica da desincompatibilização para outro cargo (renúncia 6 meses antes - art. 14, § 6º), reeleição para um único período subsequente (§ 5º), inelegibilidade reflexa (§ 7º e Súmula Vinculante 18) e hipóteses taxativas de perda e suspensão dos direitos políticos (art. 15).
- **Lacunas**: Nenhuma.
- **Didática**: Excelente tratamento da Súmula Vinculante 18 do STF sobre a dissolução do vínculo conjugal no curso do mandato.
- **Como eu explicaria**: Sistematizaria a Inelegibilidade Reflexa e a Perda/Suspensão:
  - *Inelegibilidade Reflexa de Parentesco (Art. 14, § 7º e Súmula Vinculante 18)*:
    - São inelegíveis, no território de jurisdição do titular, o cônjuge e os parentes consanguíneos ou afins até o **2º grau** ou por adoção do Presidente, Governador ou Prefeito, salvo se já titular de mandato eletivo e candidato à reeleição.
    - *Súmula Vinculante 18*: A dissolução da sociedade conjugal (divórcio ou separação) no curso do mandato **NÃO afasta a inelegibilidade reflexa** para o período subsequente (evita divórcio de fachada para burlar a norma constitucional!).
  - *Perda vs. Suspensão dos Direitos Políticos (Art. 15 - É vedada a cassação!)*:
    - I - Cancelamento da naturalização por sentença transitada em julgado -> **PERDA**;
    - II - Incapacidade civil absoluta -> **SUSPENSÃO**;
    - III - Condenação criminal transitada em julgado, enquanto durarem seus efeitos -> **SUSPENSÃO** (Súmula 9 do TSE: incide mesmo em caso de substituição de pena privativa de liberdade por restritiva de direitos);
    - IV - Recusa de cumprir obrigação a todos imposta ou prestação alternativa (art. 5º, VIII) -> Divergência doutrinária (STF tende a considerar suspensão enquanto durar a recusa);
    - V - Improbidade administrativa transitada em julgado (art. 37, § 4º) -> **SUSPENSÃO**.
  - Referências: CF/88, arts. 14 e 15; STF Súmula Vinculante 18; TSE Súmula 9.
- **Forma**: Muito analítica e rigorosa.
- **Fixação**: 3 questões comentadas (tec_2984644, tec_3106698, tec_3145680), gabaritos D, B e A corretos.
- **Sugestão de ação**: MANTER.

### Partidos políticos: cláusula de barreira, coligações e cotas — `direito-constitucional/partidos-politicos-clausula-barreira-coligacoes-cotas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto atualizado com as Emendas Constitucionais nº 97/2017 (vedação de coligações proporcionais e cláusula de desempenho/barreira), nº 111/2021 (contagem em dobro de votos para mulheres e negros para distribuição de fundo partidário), e a recentíssima **Emenda Constitucional nº 133/2024** (regras de financiamento e anistia a prestações de contas).
- **Lacunas**: Nenhuma.
- **Didática**: A linha do tempo escalonada da cláusula de desempenho até 2030 (art. 17, § 3º) facilita a compreensão de um tema complexo e dinâmico.
- **Como eu explicaria**: Ensinaria o Artigo 17 da CF/88 através de "Três Pilares Modernos":
  - *1. Autonomia e Vedações Constitucionais (Art. 17, § 1º)*:
    - Os partidos têm autonomia para definir estrutura interna, escolha de líderes e programas;
    - É livre a criação, fusão e incorporação;
    - *Vedações expressas*: partidos de caráter paramilitar e recebimento de recursos financeiros de procedência estrangeira ou subordinação a entidades ou governos estrangeiros;
  - *2. Vedação de Coligações nas Eleições Proporcionais (EC 97/2017)*:
    - Coligações são permitidas **apenas nas eleições majoritárias** (Presidente, Governador, Prefeito e Senador);
    - Nas eleições proporcionais (Deputados Federais, Estaduais, Distritais e Vereadores), as **coligações são PROIBIDAS**! Permitida a criação de **Federações Partidárias** (Lei 14.208/2021), que atuam como se fossem um único partido durante 4 anos;
  - *3. As Cotas Eleitorais de Mulheres e Negros*:
    - Mínimo de 30% de candidaturas de cada gênero e destinação de no mínimo 30% dos recursos públicos do Fundo Eleitoral e tempo de TV/rádio para mulheres (STF ADI 5617);
    - Votos dados a mulheres e pessoas negras contam em dobro para fins de distribuição dos fundos eleitoral e partidário (EC 111/2021).
  - Referências: CF/88, art. 17; EC 97/2017, EC 111/2021 e EC 133/2024; STF ADI 5617 e ADI 7041.
- **Forma**: Atualizada e irretocável.
- **Fixação**: 3 questões comentadas com rigor (tec_3262135, tec_2681280, tec_2063633), gabaritos C, A e D comentados detalhadamente.
- **Sugestão de ação**: MANTER.

---
"""

ACHADOS_T3 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/teoria-geral-direitos-fundamentais",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a teoria geral organizando os quatro status de Georg Jellinek (passivo, negativo, positivo e ativo) e as dimensoes no lema da Revolucao Francesa (Liberdade, Igualdade e Fraternidade)",
        "fonte": "Georg Jellinek e Norberto Bobbio (A Era dos Direitos)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direitos-deveres-individuais-introducao-igualdade-legalidade",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar os requisitos da Sumula Vinculante 11 para uso de algemas pelo mnemonico PRFV (Perigo, Resistencia, Fuga e Violencia) com justificativa escrita obrigatoria",
        "fonte": "STF Sumula Vinculante 11"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/liberdades-manifestacao-consciencia-crenca-expressao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar a escusa de consciencia do art. 5o VIII na regra dos dois passos (invocacao da crenca e recusa posterior da prestacao alternativa para gerar restricao de direitos)",
        "fonte": "CF/88 art. 5o VIII e art. 15 IV; STF ADPF 130"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/intimidade-sigilos-bancario-fiscal-inviolabilidade-domiciliar",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Organizar a inviolabilidade domiciliar na matriz Dia versus Noite, limites da Lei de Abuso de Autoridade (5h as 21h) e a tese de justa causa previa do Tema 280 do STF",
        "fonte": "CF/88 art. 5o XI; STF RE 603.616 (Tema 280) e Lei 13.869/2019"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/sigilo-comunicacoes-interceptacao-telefonica-liberdade-profissional",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Diferenciar gravacao clandestina, escuta e interceptacao telefonica, destacando a licitude da gravacao feita por um dos interlocutores sem autorizacao judicial (STF Tema 97)",
        "fonte": "CF/88 art. 5o XII; Lei 9.296/1996 e STF RE 583.937 (Tema 97)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/informacao-locomocao-reuniao-associacao-propriedade-heranca",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar a distincao entre decisao judicial para suspender atividade associativa versus transito em julgado para dissolucao compulsoria, e o Tema 855 do STF sobre aviso previo em reunioes",
        "fonte": "CF/88 art. 5o XVII-XXI e STF RE 806.339 (Tema 855)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direitos-fundamentais-informacao-seguranca-juridica",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar os tres escudos da seguranca juridica do art. 5o XXXVI e as duas excecoes capitais do STF: inexistencia de direito adquirido contra Poder Constituinte Originario ou contra regime juridico",
        "fonte": "CF/88 art. 5o XXXVI e STF RE 563.965 (Tema 41)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/juiz-natural-juri-garantias-penais",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar o Tribunal do Juri pelo mnemonico SP-SC e alertar para a Sumula 603 do STF (latrocinio julgado por juiz singular e nao pelo Juri)",
        "fonte": "CF/88 art. 5o XXXVIII e STF Sumula 603"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/penas-crimes-inafiancaveis-individualizacao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Confrontar os crimes imprescritiveis (RACAO) com os inafiancaveis insuscetiveis de graca/anistia (3TH), enfatizando que 3TH prescreve normalmente",
        "fonte": "CF/88 art. 5o XLII-XLVII; STF ADO 26 e Lei 14.532/2023"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/processo-justo-prova-prisao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a teoria dos frutos da arvore envenenada e suas excecoes de salvacao probatoria (fonte independente e descoberta inevitavel), alem da tese das ADCs 43, 44 e 54",
        "fonte": "CF/88 art. 5o LIV-LXI; CPP art. 157 e STF ADCs 43, 44 e 54"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/garantias-preso-gratuidade-protecao-dados",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Apresentar a triade de garantias do preso e o novo direito fundamental a protecao de dados pessoais nos meios digitais inserido pela EC 115/2022 no art. 5o LXXIX",
        "fonte": "CF/88 art. 5o LXIII, LXIV e LXXIX (EC 115/2022)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/habeas-corpus-habeas-data",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Contrastar HC (liberdade de ir e vir, universal, dispensa advogado) e HD (dados pessoais, Sumula 2 do STJ exige recusa previa, exige advogado) e cabimento de HC na transgressao militar para legalidade formal",
        "fonte": "CF/88 art. 5o LXVIII e LXXII; STJ Sumula 2 e STF Sumula 690"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/mandado-seguranca-individual-coletivo",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar os cinco tracos vitais da Lei 12.016/2009 no Mandado de Seguranca: prova documental pre-constituida sem dilacao probatoria, prazo de 120 dias e legitimados coletivos",
        "fonte": "CF/88 art. 5o LXIX-LXX e Lei Federal 12.016/2009"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/mandado-injuncao-tutela-coletiva",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Diferenciar Mandado de Injuncao (teoria concretista da Lei 13.300/2016 e aplicacao analogica da lei de greve) da Acao Popular (privativa de cidadao eleitor com isencao de custas salva ma-fe)",
        "fonte": "CF/88 art. 5o LXXI e LXXIII; Leis 13.300/2016 e 4.717/1965; STF MI 670"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direitos-sociais-lista-constitucional-reserva-possivel",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Memorizar os 11 direitos sociais do art. 6o pelo mnemonico EDU MORA LA NO TRANSPORTE, ASSIS PROSSEGUE TRABALHANDO SEMPRE e a tensao entre Reserva do Possivel e Minimo Existencial",
        "fonte": "CF/88 art. 6o e jurisprudencia do STF sobre direito a saude e educacao infantil"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direitos-trabalhadores-trinta-quatro-incisos-art",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Organizar a idade limite de trabalho em tres faixas: proibido abaixo de 14; aprendiz de 14 a 16; permitido acima de 16 exceto noturno, perigoso ou insalubre",
        "fonte": "CF/88 art. 7o XXXIII e Sumula 423 do TST"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direitos-coletivos-trabalhadores-regime-empregados-domesticos",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar os limites da unicidade sindical (base minima municipal) e a estabilidade sindical do art. 8o VIII (do registro da candidatura ate um ano apos o fim do mandato)",
        "fonte": "CF/88 art. 8o e Sumula Vinculante 40"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/nacionalidade-brasileira-criterios-naturalizacao-perda-simbolos",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar a nova perda de nacionalidade da EC 131/2023 (fim da perda automatica por outra cidadania) e o mnemonico MP3.COM para cargos privativos de brasileiro nato",
        "fonte": "CF/88 art. 12 atualizado pela EC 131/2023"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/capacidade-eleitoral-ativa-passiva-quem-vota",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar o alistamento facultativo e obrigatorio e a escada das idades minimas de elegibilidade (35, 30, 21 e 18 anos) aferidas na data da posse",
        "fonte": "CF/88 art. 14 e Sumula 12 do TSE"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direitos-politicos-negativos-inelegibilidades-perda-suspensao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a inelegibilidade reflexa e a Sumula Vinculante 18 (divorcio no curso do mandato nao afasta inelegibilidade) e o rol taxativo de perda e suspensao do art. 15",
        "fonte": "CF/88 arts. 14 e 15; STF Sumula Vinculante 18"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/partidos-politicos-clausula-barreira-coligacoes-cotas",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar o art. 17 em tres pilares modernos: autonomia e vedacoes, proibicao de coligacoes proporcionais com federacoes e cotas para mulheres e negros (EC 97, 111 e 133)",
        "fonte": "CF/88 art. 17 atualizado pelas ECs 97/2017, 111/2021 e 133/2024"
    }
]

if __name__ == "__main__":
    append_report_block(THEME3_TEXT, mode="a")
    append_achados(ACHADOS_T3)
    print("Tema 3 gravado com sucesso no relatorio e achados.csv.")
