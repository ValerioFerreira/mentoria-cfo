import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEME7_TEXT = """## Defesa do Estado e ordem social (direito-constitucional/defesa-estado-ordem-social)

### Estado de defesa e estado de sítio — `direito-constitucional/estado-defesa-estado-sitio`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Análise impecável dos pressupostos materiais e procedimentais do Estado de Defesa (art. 136) e do Estado de Sítio (arts. 137 a 139) da Carta Magna.
- **Lacunas**: Nenhuma. Apresenta com minúcia as garantias fundamentais preservadas na exceção, as medidas coercitivas taxativas e a vedação expressa de incomunicabilidade do preso (art. 136, § 3º, IV).
- **Didática**: A tabela comparativa entre Estado de Defesa e Estado de Sítio (hipóteses, locais, prazos e momentos de controle parlamentar) é modelar.
- **Como eu explicaria**: Estruturaria o Sistema Constitucional das Crises no contraste direto "Defesa vs. Sítio":
  - *Estado de Defesa (Art. 136 - Menos Grave)*:
    - *Finalidade*: Preservar ou restabelecer a ordem pública ou paz social ameaçadas por grave e iminente instabilidade institucional ou atingidas por calamidades de grandes proporções na natureza;
    - *Abrangência*: **Locais restritos e determinados** (não pode abranger o país inteiro!);
    - *Decreto*: O Presidente decreta diretamente, ouvidos previamente os Conselhos da República e de Defesa Nacional (pareceres opinativos);
    - *Controle do Congresso*: **Controle Sucessivo / Posterior**: o decreto é submetido em **24 horas** ao Congresso Nacional, que decide por **maioria simples**;
    - *Prazo*: Não superior a **30 dias**, podendo ser prorrogado **uma única vez, por igual período** (máximo de 60 dias contínuos);
    - *Direitos afetados*: Restrição ao direito de reunião, sigilo de correspondência e sigilo de comunicação telegráfica e telefônica. Prisão sem ordem judicial comunicada imediatamente ao juiz (máximo de 10 dias). **É absolutamente vedada a incomunicabilidade do preso!**
  - *Estado de Sítio (Arts. 137 e 138 - Mais Grave)*:
    - *Hipóteses*:
      - I - Comoção grave de repercussão nacional ou fatos que comprovem a ineficácia do estado de defesa (prazo de até 30 dias, prorrogável de cada vez sem limite formal de vezes);
      - II - Declaração de estado de guerra ou agressão armada estrangeira (prazo indeterminado: durante todo o tempo que durar a guerra);
    - *Controle do Congresso*: **Controle Prévio / Anterior**: o Presidente **solicita autorização prévia** ao Congresso Nacional, que delibera por **maioria absoluta**;
    - *Abrangência*: Pode alcançar o território nacional inteiro;
    - *Medidas coercitivas (Art. 139)*: Obrigação de permanência em localidade determinada, detenção em edifício não destinado a criminosos comuns, suspensão da liberdade de reunião, busca e apreensão domiciliar, intervenção em empresas de serviços públicos e requisição de bens.
  - Referências: CF/88, arts. 136 a 141; José Afonso da Silva (*Processo Constitucional de Defesa do Estado*).
- **Forma**: Muito sólida e equilibrada.
- **Fixação**: 8 questões comentadas de alto nível (tec_3791508, tec_3614164, tec_2775555, tec_2921193, tec_3179410, tec_2509202, tec_2523921, tec_3093000), gabaritos consistentes.
- **Sugestão de ação**: MANTER.

### Forças Armadas e o regime constitucional dos militares — `direito-constitucional/forcas-armadas-regime-constitucional-militares`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto plenamente alinhado com o art. 142 da CF/88 e com o paradigmático julgamento da **ADI nº 6.457/DF pelo STF** (afastamento categórico de qualquer leitura que atribua às Forças Armadas o papel de "Poder Moderador").
- **Lacunas**: Nenhuma. Detalha a subordinação hierárquica e disciplinar, a autoridade suprema do Presidente da República, as vedações de greve, sindicalização e filiação partidária para militares da ativa (§ 3º, IV e V), e a elegibilidade dos militares (§ 3º, VIII).
- **Didática**: A explicação do não cabimento de habeas corpus em transgressões militares (art. 142, § 2º) harmonizada com o controle de legalidade formal da Súmula 690 do STF é exemplar.
- **Como eu explicaria**: Estruturaria o Artigo 142 no "Estatuto Constitucional da Caserna e a Tese da ADI 6.457":
  - *1. Destinação Constitucional e Inexistência de Poder Moderador (STF ADI 6.457)*:
    - As Forças Armadas (Marinha, Exército e Aeronáutica) são instituições nacionais permanentes e regulares, organizadas com base na **hierarquia e na disciplina**, sob a **autoridade suprema do Presidente da República**;
    - Destinam-se à defesa da Pátria, à garantia dos poderes constitucionais e, por iniciativa de qualquer destes, da lei e da ordem (operações de GLO);
    - *A Tese do STF na ADI 6.457*: A Constituição de 1988 não consagra poder moderador para as Forças Armadas. As Forças Armadas não são poder e estão subordinadas aos poderes constitucionais civis. A atuação em GLO é ato excepcional de polícia subordinado ao controle de legalidade judicial.
  - *2. Vedações Constitucionais Absolutas aos Militares*:
    - **Proibição de Greve e Sindicalização** (Art. 142, § 3º, IV): Aplicável tanto aos militares federais das Forças Armadas quanto aos militares estaduais (Polícia Militar e Corpo de Bombeiros Militar, art. 42, § 1º c/c STF Tema 41);
    - **Proibição de Filiação Partidária** (Art. 142, § 3º, V): O militar, enquanto em serviço ativo, não pode estar filiado a partidos políticos.
  - *3. A Elegibilidade do Militar (Art. 142, § 3º, VIII)*:
    - Se contar **menos de 10 anos de serviço**: deverá afastar-se definitivamente da atividade militar (demissão/ex-officio);
    - Se contar **mais de 10 anos de serviço**: será agregado pela autoridade superior e, se eleito, passará automaticamente, no ato da diplomação, para a inatividade (reserva remunerada com proventos proporcionais).
  - *4. Punição Disciplinar Militar e Habeas Corpus (Art. 142, § 2º e Súmula 690 do STF)*:
    - Não cabe HC para discutir o **mérito administrativo** da punição disciplinar (justiça da pena, conveniência ou oportunidade);
    - **CABE SIM HABEAS CORPUS** para discutir a **legalidade e a regularidade formal** do ato disciplinar (competência da autoridade, existência de previsão legal, devido processo legal e respeito aos direitos fundamentais).
  - Referências: CF/88, arts. 42 e 142; STF ADI 6.457/DF, Súmula 690 e ARE 654.432 (Tema 41).
- **Forma**: Padrão editorial excelente.
- **Fixação**: 4 questões comentadas (tec_2775557, tec_2775563, tec_841826, tec_4106611), gabaritos D, D, B e D comentados com precisão.
- **Sugestão de ação**: MANTER.

### Segurança pública: órgãos constitucionais e competências — `direito-constitucional/seguranca-publica-orgaos-constitucionais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 98)
- **Erros de conteúdo**: Nenhum. Texto atualizado com a **Emenda Constitucional nº 104/2019** (criação das Polícias Penais federal, estaduais e distrital) e com as decisões paradigmáticas do STF sobre as Guardas Municipais (ADPF 295 e Tema 656 de Repercussão Geral).
- **Lacunas**: Nenhuma. Análise exaustiva dos incisos do art. 144: PF, PRF, PFF, PC, PM e CBM, além da Segurança Viária (§ 10, EC 82/2014).
- **Didática**: A tabela de atribuições específicas de cada corporação policial e a explicitação da missão dos Corpos de Bombeiros Militares (§ 5º) são perfeitas para o concurso de Oficiais Combatentes Bombeiros Militares (CFO BM).
- **Como eu explicaria**: Estruturaria o Artigo 144 da CF/88 no "Mosaico da Segurança Pública":
  - *O Rol Taxativo do Caput do Artigo 144*: A segurança pública, dever do Estado, direito e responsabilidade de todos, é exercida para a preservação da ordem pública e da incolumidade das pessoas e do patrimônio, através dos seguintes órgãos:
    - I - Polícia Federal (órgão permanente, apura infrações contra a ordem política e social ou bens da União, repressão ao tráfico internacional de drogas e contrabando, polícia marítima, aeroportuária e de fronteiras, e exerce com exclusividade as funções de polícia judiciária da União);
    - II - Polícia Rodoviária Federal (órgão permanente, destina-se ao patrulhamento ostensivo das rodovias federais);
    - III - Polícia Ferroviária Federal (patrulhamento ostensivo das ferrovias federais);
    - IV - Polícias Civis (dirigidas por delegados de polícia de carreira, competem as funções de polícia judiciária e a apuração de infrações penais, exceto as militares e as de competência da União);
    - V - Polícias Militares e **Corpos de Bombeiros Militares**:
      - Às Polícias Militares cabem a polícia ostensiva e a preservação da ordem pública;
      - **Aos Corpos de Bombeiros Militares**, além das atribuições definidas em lei estadual, incumbe precipuamente a **execução de atividades de defesa civil**;
      - Ambas são forças auxiliares e reserva do Exército e subordinam-se aos **Governadores dos Estados, do DF e dos Territórios** (§ 6º);
    - VI - **Polícias Penais (EC 104/2019)**: vinculadas ao órgão administrador do sistema penal da unidade federativa, responsáveis pela segurança dos estabelecimentos penais.
  - *As Guardas Municipais (Art. 144, § 8º e STF ADPF 295)*:
    - Os Municípios podem constituir guardas municipais para a proteção de seus bens, serviços e instalações;
    - *Tese do STF*: As Guardas Municipais **integram o Sistema de Segurança Pública (SUSP)**, possuindo poder de polícia para atuar na segurança urbana comunitária, realizar abordagens e prisões em flagrante delito.
  - Referências: CF/88, art. 144 atualizado pelas ECs 82/2014 e 104/2019; STF ADPF 295 e RE 846.854 (Tema 656).
- **Forma**: Muito analítica e sólida (2917 palavras).
- **Fixação**: 9 questões comentadas de forma primorosa (tec_2900761, tec_2920461, tec_2921189, tec_3136080, tec_2062979, tec_2063631, tec_2063660, tec_2236107, tec_2239051).
- **Sugestão de ação**: MANTER.

### Ordem social e seguridade social: princípios e financiamento — `direito-constitucional/ordem-social-seguridade-social-principios-financiamento`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto alinhado com o art. 193 (primado do trabalho e bem-estar/justiça social) e arts. 194 e 195 da CF/88.
- **Lacunas**: Nenhuma. Detalha os sete objetivos constitucionais da seguridade social (art. 194, parágrafo único), as fontes de financiamento (art. 195) e o princípio da noventena (§ 6º).
- **Didática**: A memorização dos sete objetivos do art. 194 é facilitada por quadros conceituais claros.
- **Como eu explicaria**: Estruturaria a Seguridade Social no "Tripé da Seguridade (PAS)" e nos 7 Princípios:
  - *O Tripé da Seguridade Social*:
    - **P**revidência Social (contributiva e de filiação obrigatória);
    - **A**ssistência Social (não contributiva, para quem dela necessitar);
    - **S**aúde (direito de todos e dever do Estado, universal e não contributiva).
  - *Os Sete Objetivos Constitucionais da Seguridade (Art. 194, Parágrafo Único)*:
    - I - Universalidade da cobertura e do atendimento;
    - II - Uniformidade e equivalência dos benefícios e serviços às populações urbanas e rurais;
    - III - Seletividade e distributividade na prestação dos benefícios e serviços;
    - IV - Irredutibilidade do valor dos benefícios;
    - V - Equidade na forma de participação no custeio;
    - VI - Diversidade da base de financiamento;
    - VII - Caráter democrático e descentralizado da administração, mediante gestão quadripartite (trabalhadores, empregadores, aposentados e governo).
  - *A Noventena / Anterioridade Mitigada da Seguridade Social (Art. 195, § 6º)*:
    - As contribuições sociais de seguridade social só poderão ser exigidas após decorridos **90 dias da data da publicação da lei** que as houver instituído ou modificado. **NÃO SE APLICA a anterioridade de exercício financeiro (não precisa esperar 1º de janeiro do ano seguinte!)**.
  - Referências: CF/88, arts. 193 a 195; STF RE 587.008/SP (Tema 177).
- **Forma**: Muito sólida (4022 palavras).
- **Fixação**: 3 questões comentadas (tec_3451697, tec_3250544, tec_3261310), gabaritos C, D e D comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Saúde e o Sistema Único de Saúde (SUS) — `direito-constitucional/saude-sistema-unico-saude`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto ajustado aos arts. 196 a 200 da CF/88 e às recentes decisões vinculantes do STF sobre fornecimento de medicamentos de alto custo (Temas 6 e 793).
- **Lacunas**: Nenhuma. Aborda as diretrizes organizativas do SUS (descentralização, atendimento integral e participação da comunidade), o papel da iniciativa privada em caráter complementar (art. 199) e os pisos constitucionais de saúde.
- **Didática**: A síntese dos limites da participação privada na saúde (preferência para entidades sem fins lucrativos e vedação de auxílios públicos a empresas com fins lucrativos) é impecável.
- **Como eu explicaria**: Estruturaria o Regime Constitucional da Saúde em três vetores essenciais:
  - *1. Definição (Art. 196)*: "A saúde é direito de todos e dever do Estado, garantido mediante políticas sociais e econômicas que visem à redução do risco de doença e de outros agravos e ao acesso universal e igualitário às ações e serviços para sua promoção, proteção e recuperação".
  - *2. As Três Diretrizes do SUS (Art. 198)*:
    - I - **Descentralização**, com direção única em cada esfera de governo;
    - II - **Atendimento integral**, com prioridade para as atividades preventivas, sem prejuízo dos serviços assistenciais;
    - III - **Participação da comunidade** (Conselhos e Conferências de Saúde - Lei 8.142/1990).
  - *3. A Iniciativa Privada na Saúde (Art. 199)*:
    - A assistência à saúde é livre à iniciativa privada;
    - As instituições privadas poderão participar de forma **complementar** do SUS, mediante contrato de direito público ou convênio, **tendo preferência as entidades filantrópicas e as sem fins lucrativos**;
    - *Vedações expressas*: É **vedada** a destinação de recursos públicos para auxílios ou subvenções a instituições privadas com fins lucrativos (§ 2º), bem como a participação direta ou indireta de empresas estrangeiras, salvo casos previstos em lei (§ 3º);
    - É vedado todo tipo de comercialização de órgãos, tecidos e substâncias humanas para fins de transplante ou pesquisa (§ 4º).
  - Referências: CF/88, arts. 196 a 200; STF RE 566.471 (Tema 6) e RE 855.178 (Tema 793).
- **Forma**: Padrão editorial excelente.
- **Fixação**: 3 questões comentadas (tec_2982276, tec_3261325, tec_3261326), gabaritos A, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Previdência social e assistência social — `direito-constitucional/previdencia-social-assistencia-social`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com a **Emenda Constitucional nº 103/2019** (Reforma da Previdência nos arts. 201 e 202 da CF/88) e com o regime de Assistência Social dos arts. 203 e 204.
- **Lacunas**: Nenhuma. Detalha a cobertura dos eventos de incapacidade, velhice, salário-família, pensão por morte, o Benefício de Prestação Continuada (BPC/LOAS no art. 203, V) e a previdência complementar fechada e aberta.
- **Didática**: A tabela de contraste entre Previdência (contributiva) e Assistência (não contributiva) orienta de forma segura o estudante.
- **Como eu explicaria**: Estruturaria o confronto "Previdência vs. Assistência":
  - *Previdência Social (Art. 201 e EC 103/2019)*:
    - Natureza: **Caráter contributivo e de filiação obrigatória**;
    - Equilíbrio: Financeiro e atuarial;
    - Não há benefício sem a correspondente fonte de custeio (art. 195, § 5º);
    - Regras da EC 103/2019: Fim da aposentadoria por tempo de contribuição comum; fixação de idade mínima constitucional geral (65 anos homem, 62 anos mulher para trabalhadores urbanos; 60 homem e 55 mulher para trabalhadores rurais).
  - *Assistência Social (Arts. 203 e 204)*:
    - Natureza: **NÃO CONTRIBUTIVA** (prestada a quem dela necessitar, independentemente de contribuição à seguridade social!);
    - *O Benefício de Prestação Continuada (BPC/LOAS - Art. 203, V)*: Garantia de **um salário mínimo mensal** à pessoa com deficiência e ao idoso (65 anos ou mais) que comprovem não possuir meios de prover à própria manutenção nem de tê-la provida por sua família, conforme dispuser a lei.
  - Referências: CF/88, arts. 201 a 204; EC 103/2019; Lei nº 8.742/1993 (LOAS) e STF RE 567.985/MT.
- **Forma**: Muito sólida e equilibrada (3647 palavras).
- **Fixação**: 3 questões comentadas (tec_2920448, tec_3451696, tec_3451704), gabaritos D, B e D corretos.
- **Sugestão de ação**: MANTER.

### Educação, cultura e desporto na Constituição — `direito-constitucional/educacao-cultura-desporto`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA
- **Erros de conteúdo**: Nenhum. Texto atualizado com os arts. 205 a 217 da Carta Magna, detalhando os princípios do ensino (art. 206), os deveres do Estado na educação (art. 208 - educação básica obrigatória e gratuita dos 4 aos 17 anos), o FUNDEB permanente (EC 108/2020) e as garantias do desporto.
- **Lacunas**: Nenhuma. Aborda a autonomia didático-científica das universidades (art. 207) e a repartição dos percentuais mínimos de impostos aplicados em educação (União mínimo de 18%; Estados, DF e Municípios mínimo de 25% - art. 212).
- **Didática**: A sistematização das porcentagens e deveres prioritários de cada ente federado (Municípios prioritariamente infantil e fundamental; Estados prioritariamente fundamental e médio) é muito clara.
- **Como eu explicaria**: Estruturaria as Regras de Ouro da Educação no Artigo 208 e 212:
  - *Dever do Estado com a Educação (Art. 208)*:
    - I - Educação básica obrigatória e gratuita dos **4 aos 17 anos de idade** (pré-escola, ensino fundamental e ensino médio);
    - II - Progressiva extensão da gratuidade ao ensino médio;
    - III - Atendimento educacional especializado aos portadores de deficiência, preferencialmente na rede regular de ensino;
    - IV - Educação infantil, em creche e pré-escola, às crianças até **5 anos de idade** (STF Tema 548: dever de vaga em creche é direito subjetivo executável judicialmente);
    - § 1º: O acesso ao ensino obrigatório e gratuito é **direito público subjetivo**; o não oferecimento ou a oferta irregular importa **responsabilidade da autoridade competente** (§ 2º).
  - *Pisos Orçamentários Constitucionais da Educação (Art. 212)*:
    - **União**: Nunca menos de **18%** da receita resultante de impostos;
    - **Estados, Distrito Federal e Municípios**: Nunca menos de **25%** da receita resultante de impostos.
  - Referências: CF/88, arts. 205 a 217; EC 108/2020 (FUNDEB); STF RE 842.844 (Tema 548).
- **Forma**: Padrão técnico irrepreensível.
- **Fixação**: 3 questões comentadas (tec_2920450, tec_2920456, tec_2920459), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Ciência, tecnologia, comunicação social e meio ambiente — `direito-constitucional/ciencia-tecnologia-comunicacao-social-meio-ambiente`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Texto ajustado com os arts. 218 a 219-B (Sistema Nacional de Ciência e Tecnologia da EC 85/2015), arts. 220 a 224 (Comunicação Social) e art. 225 da CF/88 (Meio Ambiente).
- **Lacunas**: Nenhuma. Contempla o julgamento histórico da Vaquejada pelo STF (ADI 4.983) e a reação legislativa da Emenda Constitucional nº 96/2017 (§ 7º do art. 225).
- **Didática**: A análise do art. 225 e das ferramentas preventivas (EIA/RIMA) é precisa e didática.
- **Como eu explicaria**: Estruturaria o Direito Ambiental Constitucional (Art. 225) em três dogmas:
  - *1. Definição (Art. 225, caput)*:
    - "Todos têm direito ao meio ambiente ecologicamente equilibrado, bem de uso comum do povo e essencial à sadia qualidade de vida, impondo-se ao Poder Público e à coletividade o dever de defendê-lo e preservá-lo para as presentes e futuras gerações" (Direito Fundamental de 3ª Dimensão e Solidariedade Intergeracional);
  - *2. Os Instrumentos de Proteção do Poder Público (§ 1º)*:
    - Inciso IV: Exigir, na forma da lei, para instalação de obra ou atividade potencialmente causadora de **significativa degradação do meio ambiente**, estudo prévio de impacto ambiental (**EIA/RIMA**), a que se dará publicidade;
    - Inciso VII: Proteger a fauna e a flora, vedadas, na forma da lei, as práticas que coloquem em risco sua função ecológica, provoquem a extinção de espécies ou **submetam os animais a crueldade**;
  - *3. O Caso da Vaquejada e o "Efeito Backlash" da EC 96/2017 (§ 7º)*:
    - O STF julgou a vaquejada inconstitucional na ADI 4.983 por considerar a crueldade com bovinos inerente à prática;
    - O Congresso reagiu politicamente e aprovou a **Emenda Constitucional nº 96/2017**, inserindo o § 7º no art. 225: não se consideram cruéis as manifestações culturais registradas como bem de natureza imaterial integrante do patrimônio cultural brasileiro que utilizem animais em atividades desportivas regulamentadas.
  - *Tríplice Responsabilidade Ambiental (§ 3º)*: As condutas e atividades lesivas ao meio ambiente sujeitarão os infratores, pessoas físicas ou jurídicas, a **sanções penais e administrativas, independentemente da obrigação de reparar os danos causados** (responsabilidade cumulativa civil, penal e administrativa!).
  - Referências: CF/88, arts. 218 a 225; EC 96/2017; STF ADI 4.983/CE e RE 654.833 (Tema 999 - imprescritibilidade da reparação civil por dano ambiental).
- **Forma**: Muito sólida (2833 palavras).
- **Fixação**: 3 questões comentadas (tec_2920447, tec_2920452, tec_2920454), gabaritos D, D e C comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Família, criança, adolescente, jovem, idoso e povos indígenas — `direito-constitucional/familia-crianca-adolescente-jovem-idoso-povos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto plenamente alinhado com os arts. 226 a 232 da CF/88 e com o julgamento da ADI 4.277 / ADPF 132 pelo STF (reconhecimento da união homoafetiva como entidade familiar).
- **Lacunas**: Nenhuma. Apresenta o princípio da prioridade absoluta da criança e do adolescente (art. 227), os direitos dos idosos (art. 230) e os direitos originários dos povos indígenas sobre as terras que tradicionalmente ocupam (art. 231).
- **Didática**: A enumeração dos tipos de família reconhecidos pela CF e jurisprudência (matrimonial, união estável, monoparental, homoafetiva e anaparental) é muito clara.
- **Como eu explicaria**: Sistematizaria o Artigo 227 e o Artigo 231 em dois grandes postulados:
  - *1. A Doutrina da Proteção Integral e Prioridade Absoluta (Art. 227)*:
    - É dever da família, da sociedade e do Estado assegurar à criança, ao adolescente e ao jovem, **com absoluta prioridade**, o direito à vida, à saúde, à alimentação, à educação, ao lazer, à profissionalização, à cultura, à dignidade, ao respeito, à liberdade e à convivência familiar e comunitária, além de colocá-los a salvo de toda forma de negligência, discriminação, exploração, violência, crueldade e opressão;
    - *Igualdade Filial (Art. 227, § 6º)*: Os filhos, havidos ou não da relação do casamento, ou por adoção, **terão os mesmos direitos e qualificações**, proibidas quaisquer designações discriminatórias relativas à filiação (é inconstitucional usar termos como "bastardo", "ilegítimo" ou "adotivo" em certidões).
  - *2. Os Direitos Indígenas sobre as Terras Tradicionalmente Ocupadas (Art. 231)*:
    - São reconhecidos aos indígenas sua organização social, costumes, línguas, crenças e tradições, e os **direitos originários** sobre as terras que tradicionalmente ocupam, competindo à União demarcá-las, proteger e fazer respeitar todos os seus bens;
    - As terras tradicionalmente ocupadas pelos índios são **bens da União** (art. 20, XI); os índios detêm a posse permanente e o usufruto exclusivo das riquezas do solo, dos rios e dos lagos nelas existentes (§ 2º);
    - Essas terras são **inalienáveis e indisponíveis**, e os direitos sobre elas são **imprescritíveis** (§ 4º).
  - Referências: CF/88, arts. 226 a 232; STF ADI 4.277/DF (União homoafetiva) e Pet 3.388/RR (Caso Raposa Serra do Sol).
- **Forma**: Muito sólida e sem avisos.
- **Fixação**: 3 questões comentadas (tec_2920455, tec_2920458, tec_2920460), gabaritos D, D e C comentados detalhadamente.
- **Sugestão de ação**: MANTER.

---
"""

ACHADOS_T7 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estado-defesa-estado-sitio",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Contrastar Estado de Defesa (controle posterior em 24h por maioria simples, prazo 30+30 dias, locais restritos) com Estado de Sitio (autorizacao previa por maioria absoluta, todo o pais)",
        "fonte": "CF/88 arts. 136 a 141"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/forcas-armadas-regime-constitucional-militares",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a tese da ADI 6.457 do STF sobre inexistencia de poder moderador militar, as vedacoes de greve/filiacao partidaria e cabimento de HC na transgressao militar para legalidade formal",
        "fonte": "CF/88 art. 142; STF ADI 6.457/DF e Sumula 690"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/seguranca-publica-orgaos-constitucionais",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar os orgaos do art. 144 enfatizando a missao de defesa civil dos Corpos de Bombeiros Militares e a integracao das Guardas Municipais no SUSP (STF ADPF 295 e Tema 656)",
        "fonte": "CF/88 art. 144 atualizado pela EC 104/2019; STF ADPF 295"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/ordem-social-seguridade-social-principios-financiamento",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar o tripe da Seguridade Social PAS (Previdencia, Assistencia e Saude), os 7 objetivos constitucionais do art. 194 e o principio da noventena (anterioridade mitigada do art. 195 par. 6o)",
        "fonte": "CF/88 arts. 193 a 195"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/saude-sistema-unico-saude",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Apresentar as tres diretrizes constitucionais do SUS no art. 198 e os limites da participacao complementar privada na saude com preferencia a entidades filantropicas (art. 199)",
        "fonte": "CF/88 arts. 196 a 200; STF Temas 6 e 793"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/previdencia-social-assistencia-social",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Confrontar a Previdencia Social contributiva reformada pela EC 103/2019 com a Assistencia Social nao contributiva do BPC/LOAS no art. 203 V",
        "fonte": "CF/88 arts. 201 a 204 atualizados pela EC 103/2019"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/educacao-cultura-desporto",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar a educacao basica obrigatoria dos 4 aos 17 anos (art. 208 I) e os pisos orcamentarios minimos constitucionais de 18% para Uniao e 25% para Estados e Municipios (art. 212)",
        "fonte": "CF/88 arts. 205 a 217; EC 108/2020 (FUNDEB) e STF RE 842.844 (Tema 548)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/ciencia-tecnologia-comunicacao-social-meio-ambiente",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar o art. 225 em tres dogmas: bem de uso comum do povo, exigencia de EIA/RIMA para significativo impacto e o caso da Vaquejada e efeito backlash da EC 96/2017",
        "fonte": "CF/88 art. 225; EC 96/2017 e STF ADI 4.983/CE"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/familia-crianca-adolescente-jovem-idoso-povos",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a doutrina da protecao integral e prioridade absoluta da crianca no art. 227 e a natureza originaria e imprescritivel dos direitos indigenas sobre terras tradicionais no art. 231",
        "fonte": "CF/88 arts. 226 a 232; STF ADI 4.277 e Pet 3.388"
    }
]

if __name__ == "__main__":
    append_report_block(THEME7_TEXT, mode="a")
    append_achados(ACHADOS_T7)
    print("Tema 7 gravado com sucesso no relatorio e achados.csv.")
