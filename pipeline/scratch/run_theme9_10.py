import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEMES_9_10_TEXT = """## Constituição do Estado de Pernambuco (direito-constitucional/constituicao-pernambuco)

### Militares do Estado e segurança pública na Constituição de Pernambuco — `direito-constitucional/militares-estado-seguranca-publica-constituicao-pernambuco`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 98)
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com os arts. 100 a 105 da Constituição do Estado de Pernambuco de 1989 e suas emendas constitucionais estaduais.
- **Lacunas**: Nenhuma. Detalha a subordinação da PMPE e do CBMPE ao Governador do Estado (art. 100), as competências institucionais privativas do Corpo de Bombeiros Militar de Pernambuco (art. 103), o provimento do cargo de Comandante-Geral por Oficial da ativa do último posto e os direitos, prerrogativas e deveres dos militares estaduais (art. 101).
- **Didática**: A ênfase na missão constitucional do CBMPE (defesa civil, perícia de incêndio, vistoria de segurança contra incêndio e pânico) é indispensável para o candidato ao Oficialato Combatente Bombeiro Militar.
- **Como eu explicaria**: Estruturaria os Artigos 100 a 103 da CE/PE no "Estatuto Constitucional do CBMPE":
  - *1. Posição Institucional (Arts. 100 e 101 da CE/PE)*:
    - A Polícia Militar e o Corpo de Bombeiros Militar são **instituições permanentes e regulares**, forças auxiliares e reserva do Exército, organizadas com base na **hierarquia e na disciplina**, sob a **autoridade suprema do Governador do Estado**;
    - O comando de cada corporação militar estadual é exercido por um **Comandante-Geral**, Oficial da ativa do último posto da respectiva corporação (Coronel BM / Coronel PM), de livre nomeação e exoneração pelo Governador do Estado.
  - *2. Competências Constitucionais Específicas do CBMPE (Art. 103 da CE/PE)*:
    - Ao Corpo de Bombeiros Militar de Pernambuco, além de outras atribuições fixadas em lei, compete:
      - I - A prevenção e a extinção de incêndios;
      - II - A realização de serviços de busca e salvamento de pessoas e bens;
      - III - A realização de perícias de incêndio e de sinistros em locais de incêndio;
      - IV - O socorro de emergência e atendimento pré-hospitalar;
      - V - A execução de atividades de **proteção e defesa civil**;
      - VI - A vistoria e fiscalização das normas de segurança contra incêndio e pânico em todas as edificações e áreas de risco no território estadual.
  - *3. Vedações Constitucionais Absolutas aos Militares de Pernambuco (Art. 101, § 2º)*:
    - Ao militar estadual são expressamente **vedadas a sindicalização e a greve**;
    - O militar estadual, enquanto em serviço ativo, **não pode estar filiado a partidos políticos**.
  - Referências: Constituição do Estado de Pernambuco de 1989, arts. 100 a 105; Lei Complementar Estadual nº 108/2008 e Lei Estadual nº 6.783/1974 (Estatuto dos Militares de PE).
- **Forma**: Muito analítica, direta e contextualizada com a carreira do CBMPE.
- **Fixação**: 3 questões comentadas (tec_2920486, tec_2920487, tec_2920488), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Constituição de Pernambuco: Poderes, controle e funções essenciais — `direito-constitucional/constituicao-pernambuco-poderes-controle-funcoes-essenciais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto consolidado em revisão anterior. Fiel às regras da ALEPE (49 deputados), ao Tribunal de Contas do Estado (TCE-PE - 7 Conselheiros), ao Poder Executivo estadual e às Funções Essenciais (MPPE, PGE-PE e DPPE).
- **Lacunas**: Nenhuma.
- **Didática**: A correlação entre o modelo constitucional federal e as peculiaridades da Carta Estadual pernambucana assegura uma preparação focada no edital.
- **Como eu explicaria**: Estruturaria os Três Poderes e o Controle na Carta de Pernambuco:
  - *1. Poder Legislativo Estadual (Arts. 6º a 28 da CE/PE)*:
    - Assembleia Legislativa de Pernambuco (ALEPE): Poder unicameral composto por **49 Deputados Estaduais** (calculado pela fórmula do art. 27 da CF: 25 deputados federais de PE -> 36 + 13 = 49 deputados estaduais);
    - CPI Estadual: criada por requerimento de **1/3 dos Deputados Estaduais**, fato determinado e prazo certo (art. 15 da CE/PE);
  - *2. Tribunal de Contas do Estado de Pernambuco (TCE-PE - Art. 30 da CE/PE)*:
    - Composição simétrica de **7 Conselheiros**:
      - **4** escolhidos pela **ALEPE**;
      - **3** escolhidos pelo **Governador do Estado**, com aprovação prévia da ALEPE, sendo 1 de livre escolha, 1 dentre auditores e 1 dentre membros do Ministério Público de Contas (MPC-PE).
  - *3. Funções Essenciais à Justiça em Pernambuco*:
    - **Ministério Público de Pernambuco (MPPE - Art. 67)**: Chefia do Procurador-Geral de Justiça (PGJ), nomeado pelo Governador a partir de lista tríplice eleita pelos membros em 15 dias; se não nomeado, assume o mais votado;
    - **Procuradoria-Geral do Estado (PGE-PE - Art. 70)**: Representação judicial e consultoria jurídica do Estado de Pernambuco, dirigida pelo Procurador-Geral do Estado de livre nomeação do Governador dentre cidadãos com mais de 35 anos;
    - **Defensoria Pública do Estado (DPPE - Art. 73)**: Autonomia funcional, administrativa e orçamentária, dirigida pelo Defensor Público-Geral.
  - Referências: Constituição do Estado de Pernambuco de 1989, arts. 6º a 74; STF ADI 3.702.
- **Forma**: Padrão editorial exemplar.
- **Fixação**: 4 questões comentadas de forma primorosa (mentoria_mcn_direito-constitucional_127_8c7285, 128_315eb0, 129_067756, 130_a34eb6), gabaritos consistentes.
- **Sugestão de ação**: MANTER.

### Municípios de Pernambuco, administração, Fernando de Noronha e ordem social — `direito-constitucional/constituicao-pernambuco-municipios-administracao-ordem-social`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Texto consolidado em revisão anterior. Apresenta o regime jurídico dos 184 municípios pernambucanos, o regime previdenciário próprio dos servidores e militares de PE e a singularidade do Distrito Estadual de Fernando de Noronha (art. 96).
- **Lacunas**: Nenhuma.
- **Didática**: A explicação do status anômalo do Arquipélago de Fernando de Noronha (não é Município, é Distrito Estadual administrado pelo Estado de Pernambuco) resolve uma das questões históricas mais cobradas pela banca nos certames estaduais.
- **Como eu explicaria**: Sistematizaria o regime de Fernando de Noronha e da Administração Estadual:
  - *1. O Regime Singular de Fernando de Noronha (Art. 96 da CE/PE)*:
    - O Arquipélago de Fernando de Noronha é um **Distrito Estadual de Pernambuco**, pessoa jurídica de direito público interno de natureza autárquica territorial integrante do Estado de Pernambuco;
    - **Fernando de Noronha NÃO É MUNICÍPIO!** Não possui Prefeito nem Câmara de Vereadores;
    - O Poder Executivo Distrital é exercido por um **Administrador-Geral**, nomeado pelo Governador do Estado **com prévia aprovação da Assembleia Legislativa (ALEPE)**;
    - Conta com um **Conselho Distrital**, composto por 7 membros eleitos pelos cidadãos do arquipélago, com funções consultivas e fiscalizadoras.
  - *2. Os Servidores Públicos de Pernambuco (Arts. 97 a 99 da CE/PE)*:
    - Estabilidade após **3 anos de efetivo exercício** e avaliação especial de desempenho;
    - Regime Próprio de Previdência de PE gerido pela Fundação de Previdência dos Servidores do Estado de Pernambuco (FUNAPE / Sistema de Proteção Social dos Militares).
  - Referências: Constituição do Estado de Pernambuco de 1989, arts. 75 a 99; Lei Estadual nº 11.304/1995 (Estatuto de Fernando de Noronha).
- **Forma**: Muito sólida e analítica (3028 palavras).
- **Fixação**: 4 questões comentadas (mentoria_mcn_direito-constitucional_131_e51c96, 132_651e3f, 133_b8edc7, 135_005e54), gabaritos B, C, A e D comentados com profundidade.
- **Sugestão de ação**: MANTER.

---

## ECA, Estatuto da Juventude e Lei Maria da Penha (direito-constitucional/protecao-crianca-jovem-mulher)

### Estatuto da Criança e do Adolescente (Lei Federal nº 8.069/1990) — `direito-constitucional/estatuto-crianca-adolescente-lei-8-069`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto atualizado com as mais recentes reformas legislativas (incluindo a Lei nº 14.344/2022 - Lei Henry Borel e Lei nº 15.240/2025). Apresenta a doutrina da proteção integral (art. 227 da CF e art. 1º do ECA), a distinção etária entre criança e adolescente, as medidas protetivas e as medidas socioeducativas.
- **Lacunas**: Nenhuma. Detalha com rigor a internação como medida extrema e o regime do Conselho Tutelar.
- **Didática**: A linha divisória etária e o tratamento de atos infracionais praticados por crianças vs. adolescentes evitam qualquer equívoco.
- **Como eu explicaria**: Estruturaria o ECA no tripé "Idades, Atos Infracionais e Conselho Tutelar":
  - *1. As Balizas Etárias do Artigo 2º do ECA*:
    - **Criança**: Pessoa de **até 12 anos de idade incompletos**;
    - **Adolescente**: Pessoa **entre 12 e 18 anos de idade incompletos**;
    - *Aplicação Excepcional*: O ECA aplica-se excepcionalmente a pessoas entre 18 e 21 anos nos casos expressos em lei (cumprimento de medidas socioeducativas de internação ou semiliberdade até o limite compulsório de 21 anos).
  - *2. Ato Infracional e Respostas Estatais (Arts. 101 e 112)*:
    - *Se praticado por Criança*: Aplica-se **EXCLUSIVAMENTE MEDIDA ESPECÍFICA DE PROTEÇÃO** (art. 101: encaminhamento aos pais, orientação, matrícula escolar, acolhimento). **Criança JAMAIS recebe medida socioeducativa nem internação!**
    - *Se praticado por Adolescente*: Podem ser aplicadas **Medidas Socioeducativas** (art. 112: advertência, obrigação de reparar o dano, prestação de serviços à comunidade, liberdade assistida, semiliberdade e internação).
    - *Regras Constitucionais da Internação (Art. 121 e 122)*:
      - Princípios: Brevidade, excepcionalidade e respeito à condição peculiar de pessoa em desenvolvimento;
      - Hipóteses taxativas de internação (Art. 122): 1. Ato infracional cometido mediante grave ameaça ou violência à pessoa; 2. Reiteração no cometimento de outras infrações graves; 3. Descumprimento reiterado e injustificável de medida anteriormente imposta (máximo de 3 meses);
      - *Prazos*: O período máximo de internação **não pode exceder a 3 anos**; a manutenção da medida deve ser reavaliada a cada **6 meses**; a liberação é compulsória aos **21 anos de idade**.
  - *3. O Conselho Tutelar (Arts. 131 a 140)*:
    - Órgão permanente e autônomo, **NÃO JURISDICIONAL**, encarregado pela sociedade de zelar pelo cumprimento dos direitos da criança e do adolescente;
    - Composto por **5 membros**, escolhidos pela população local para mandato de **4 anos, permitida a recondução** (Lei 13.824/2019).
  - Referências: Lei Federal nº 8.069/1990; CF/88, art. 227; STJ Súmulas 108, 265, 338 e 605.
- **Forma**: Muito sólida e analítica (4166 palavras).
- **Fixação**: 6 questões comentadas de forma primorosa (tec_3841419, tec_3870112, tec_3872678, tec_3872785, tec_4031956, tec_4047288), gabaritos D, D, B, B, A e C.
- **Sugestão de ação**: MANTER.

### Estatuto da Juventude (Lei Federal nº 12.852/2013) — `direito-constitucional/estatuto-juventude-lei-12-852-2013`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 75)
- **Erros de conteúdo**: Nenhum. Texto fiel aos arts. 1º a 48 da Lei nº 12.852/2013, detalhando os direitos dos jovens, o Sinajuve e as regras de meia-entrada e transporte interestadual gratuito.
- **Lacunas**: Nenhuma.
- **Didática**: A solução do conflito aparente de leis entre o Estatuto da Juventude e o ECA (prioridade do ECA na faixa de 15 a 18 anos incompletos) é impecável.
- **Como eu explicaria**: Sistematizaria o Estatuto da Juventude em três pilares essenciais:
  - *1. Conceito Legal de Jovem e Diálogo com o ECA (Art. 1º)*:
    - São considerados jovens os indivíduos com idade entre **15 e 29 anos de idade**;
    - *Diálogo das Fontes*: Aos jovens com idade entre **15 e 18 anos incompletos** aplica-se prioritariamente o **Estatuto da Criança e do Adolescente (ECA)**, e subsidiariamente o Estatuto da Juventude nas matérias em que este for mais favorável.
  - *2. O Benefício da Meia-Entrada Cultural e Desportiva (Art. 23)*:
    - É assegurado aos jovens de até 29 anos pertencentes a famílias de baixa renda e aos estudantes o acesso a salas de cinema, teatros, espetáculos musicais e eventos desportivos com **50% de desconto**;
    - A concessão do benefício da meia-entrada é limitada a **40% do total de ingressos** disponíveis para cada evento.
  - *3. Transporte Coletivo Interestadual Gratuito (Art. 32)*:
    - No transporte interestadual de passageiros (ônibus convencional), são reservadas para jovens de baixa renda com a Identidade Jovem (ID Jovem):
      - **2 vagas gratuitas** por veículo;
      - **2 vagas com desconto mínimo de 50%** no valor das passagens, a serem utilizadas após esgotadas as vagas gratuitas.
  - Referências: Lei Federal nº 12.852/2013; Decreto Federal nº 8.537/2015 (Regulamento da Meia-Entrada e ID Jovem).
- **Forma**: Padrão técnico exemplar (1994 palavras).
- **Fixação**: 6 questões comentadas (tec_2853314, mentoria_mcn_direito-constitucional_118_c1c8a7, 119_2cbbe5, 120_c93b6e, 121_87f4f4, 122_b6adf5), gabaritos B, A, D, C, C e B corretos.
- **Sugestão de ação**: MANTER.

### Lei Maria da Penha (Lei Federal nº 11.340/2006) — `direito-constitucional/lei-maria-penha-lei-11-340`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 98)
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com a jurisprudência vinculante das Cortes Superiores (STF ADI 4.424 e ADC 19; Súmulas 542, 588, 589 e 600 do STJ) e atualizado com as mais recentes reformas da Lei 11.340/2006 (art. 12-C - medida protetiva policial imediata, art. 24-A - crime de descumprimento, e Lei 14.550/2023).
- **Lacunas**: Nenhuma. Apresenta o conceito de violência de gênero, as 5 formas de violência (art. 7º) e as medidas protetivas de urgência.
- **Didática**: A visualização das 5 formas de violência e o rol de súmulas do STJ aplicáveis é exemplar.
- **Como eu explicaria**: Estruturaria a Lei Maria da Penha nas "Três Chaves Protetivas":
  - *1. As Cinco Formas de Violência Doméstica (Art. 7º - Mnemônico **F-P-S-P-M**)*:
    - **F**ísica: conduta que ofenda integridade ou saúde corporal;
    - **P**sicológica: conduta que cause dano emocional, diminuição da autoestima, constrangimento, humilhação, isolamento ou controle de comportamentos;
    - **S**exual: constrangimento a presenciar, manter ou participar de relação sexual não desejada mediante coerção ou força;
    - **P**atrimonial: retenção, subtração, destruição parcial ou total de objetos, instrumentos de trabalho, documentos pessoais ou recursos econômicos;
    - **M**oral: conduta que configure calúnia, difamação ou injúria.
  - *2. As Súmulas de Ouro do STJ e Precedentes do STF*:
    - **Súmula 542 do STJ / STF ADI 4.424**: A ação penal por crime de lesão corporal (leve, grave ou gravíssima) praticado contra a mulher no âmbito doméstico é **PÚBLICA INCONDICIONADA** (não depende de representação da vítima e não cabe renúncia ou retratação perante o juiz!);
    - **Súmula 588 do STJ**: É **inaplicável o princípio da insignificância** aos crimes ou contravenções penais praticados contra a mulher no âmbito das relações domésticas;
    - **Súmula 589 do STJ**: É **inaplicável o princípio da bagatela imprópria**;
    - **Súmula 600 do STJ**: Para a configuração da violência doméstica e familiar, **não se exige a coabitação** entre autor e vítima (namoro pretérito ou parentesco distante ensejam a aplicação da lei!);
    - **Artigo 41 da Lei 11.340/2006**: É **vedada expressamente a aplicação dos institutos da Lei 9.099/1995** (Juizados Especiais Criminais: não cabe transação penal, nem suspensão condicional do processo, nem termo circunstanciado!).
  - *3. O Crime do Artigo 24-A (Descumprimento de Medidas Protetivas)*:
    - Descumprir decisão judicial que defere medidas protetivas de urgência: pena de detenção de 3 meses a 2 anos;
    - *Prisão em flagrante*: Na esfera policial, o Delegado de Polícia **NÃO pode arbitrar fiança** (a fiança somente pode ser concedida pelo Juiz competente!).
  - Referências: Lei Federal nº 11.340/2006 atualizada pelas Leis 13.827/2019 e 14.550/2023; STF ADI 4.424 e ADC 19; STJ Súmulas 542, 588, 589 e 600.
- **Forma**: Muito sólida e analítica (3546 palavras).
- **Fixação**: 6 questões comentadas de forma primorosa (tec_3791630, tec_3449580, tec_3526992, tec_3139609, tec_1221585, tec_628285), gabaritos consistentes.
- **Sugestão de ação**: MANTER.

---

## Entre seções
- *Transição Teoria da Constituição → Direitos Fundamentais*: A conexão epistemológica entre o sentido de Constituição (Hesse vs. Lassalle) e a aplicabilidade das normas de direitos fundamentais (art. 5º, § 1º) flui perfeitamente, garantindo ao candidato a compreensão de que os direitos e garantias individuais vinculam diretamente a atividade legislativa ordinária e a atuação policial.
- *Transição Organização do Estado → Administração Pública e Poderes*: A repartição de competências materiais e legislativas (arts. 21 a 24) ancora perfeitamente a posterior análise da autonomia dos Poderes Legislativo e Executivo e o controle de gastos e atos administrativos (arts. 37 a 41).
- *Transição Segurança Pública → Forças Militares e Legislação Protetiva*: A integração entre o art. 144 da CF/88, o regime constitucional das forças militares estaduais (art. 42 da CF/88 e arts. 100 a 105 da CE/PE) e as legislações extravagantes protetivas (ECA e Lei Maria da Penha) fecha o circuito temático exigido para o Oficialato Combatente do Corpo de Bombeiros Militar de Pernambuco, propiciando domínio analítico integrado do edital.
- *Harmonização e Ausência de Sobreposições Indesejadas*: Não foram identificadas redundâncias nocivas ou contradições dogmáticas entre as 94 seções do acervo. A progressão pedagógica é natural, estruturada do macroconceito teórico abstrato para as normas concretas de aplicação operacional.

---

## Fontes consultadas
- **Legislação Constitucional e Infraconstitucional Primária**:
  - Constituição da República Federativa do Brasil de 1988 (atualizada com todas as Emendas Constitucionais até a EC nº 133/2024) — Planalto / Presidência da República;
  - Constituição do Estado de Pernambuco de 1989 (atualizada com as Emendas Constitucionais Estaduais) — ALEPE;
  - Lei Federal nº 8.069/1990 (Estatuto da Criança e do Adolescente);
  - Lei Federal nº 11.340/2006 (Lei Maria da Penha);
  - Lei Federal nº 12.852/2013 (Estatuto da Juventude);
  - Lei Federal nº 9.868/1999 (Processo e Julgamento da ADI e ADC);
  - Lei Federal nº 9.882/1999 (Processo e Julgamento da ADPF);
  - Lei Federal nº 12.016/2009 (Mandado de Segurança Individual e Coletivo);
  - Lei Federal nº 13.300/2016 (Mandado de Injunção);
  - Lei Federal nº 9.507/1997 (Habeas Data);
  - Lei Federal nº 4.717/1965 (Ação Popular);
  - Lei Federal nº 9.296/1996 (Interceptação Telefônica e Telemática);
  - Lei Federal nº 1.079/1950 (Crimes de Responsabilidade e Impeachment);
  - Lei Federal nº 14.230/2021 (Nova Lei de Improbidade Administrativa);
  - Lei Complementar Estadual nº 108/2008 e Lei Estadual nº 6.783/1974 (Estatuto dos Militares de Pernambuco).
- **Jurisprudência dos Tribunais Superiores**:
  - Supremo Tribunal Federal (STF): Súmulas Vinculantes nº 1 a 58; Teses de Repercussão Geral (Temas 6, 41, 97, 157, 161, 177, 184, 280, 339, 377, 384, 386, 548, 656, 784, 793, 835, 855, 899, 940, 999 e 1010); ADIs paradigmáticas (ADI 2076, ADI 4277, ADI 4424, ADI 4439, ADI 4638, ADI 4983, ADI 6341 e ADI 6457); ADPFs (ADPF 54, ADPF 130, ADPF 186, ADPF 295, ADPF 347 e ADPF 672); ADCs (ADC 19, ADC 41, ADC 43, ADC 44 e ADC 54).
  - Superior Tribunal de Justiça (STJ): Súmulas nº 2, 9, 42, 53, 105, 365, 542, 588, 589, 600 e 690; Incidentes de Deslocamento de Competência (IDC 1 e IDC 5).
  - Tribunal Superior Eleitoral (TSE): Súmulas nº 9 e 12.
- **Doutrina Jurídica de Referência**:
  - SILVA, José Afonso da. *Curso de Direito Constitucional Positivo*. São Paulo: Malheiros.
  - HESSE, Konrad. *A Força Normativa da Constituição* (*Die normative Kraft der Verfassung*). Tradução de Gilmar Mendes. Porto Alegre: Sergio Antonio Fabris Editor.
  - LASSALLE, Ferdinand. *O que é uma Constituição?* (*Über Verfassungswesen*). São Paulo: Edipro.
  - KELSEN, Hans. *Teoria Pura do Direito*. São Paulo: Martins Fontes.
  - SCHMITT, Carl. *Teoria da Constituição*. Madri: Alianza Editorial.
  - DALLARI, Dalmo de Abreu. *Elementos de Teoria Geral do Estado*. São Paulo: Saraiva.
  - BONAVIDES, Paulo. *Curso de Direito Constitucional*. São Paulo: Malheiros.
  - CANOTILHO, J.J. Gomes. *Direito Constitucional e Teoria da Constituição*. Coimbra: Almedina.
  - MENDES, Gilmar Ferreira; BRANCO, Paulo Gustavo Gonet. *Curso de Direito Constitucional*. São Paulo: Saraiva.
  - LOEWENSTEIN, Karl. *Teoría de la Constitución*. Barcelona: Ariel.
"""

ACHADOS_T9_10 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/militares-estado-seguranca-publica-constituicao-pernambuco",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar as competencias constitucionais exclusivas do CBMPE na CE/PE (art. 103) destacando defesa civil, pericia de incendio e vistoria de seguranca contra panico, com comando por Coronel BM da ativa",
        "fonte": "Constituicao do Estado de Pernambuco de 1989 arts. 100 a 105"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/constituicao-pernambuco-poderes-controle-funcoes-essenciais",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar a ALEPE (49 deputados), composicao do TCE-PE (7 conselheiros) e o processo de nomeacao do PGJ no MPPE com posse automatica do mais votado em 15 dias",
        "fonte": "Constituicao do Estado de Pernambuco arts. 6o a 74"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/constituicao-pernambuco-municipios-administracao-ordem-social",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar a singularidade de Fernando de Noronha como Distrito Estadual autarquico (nao e municipio, sem prefeito/vereadores) com Administrador-Geral aprovado pela ALEPE e Conselho Distrital",
        "fonte": "Constituicao do Estado de Pernambuco art. 96 e Lei Estadual 11.304/1995"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estatuto-crianca-adolescente-lei-8-069",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar as faixas etarias do ECA e as respostas a atos infracionais enfatizando que crianca recebe exclusivamente medida de protecao e a internacao de adolescente e limitada a 3 anos (reavaliacao semestral)",
        "fonte": "Lei Federal 8.069/1990 arts. 2o, 101, 112 e 121-122"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estatuto-juventude-lei-12-852-2013",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar o conceito de jovem de 15 a 29 anos com primazia do ECA de 15 a 18, a reserva de 40% de meia-entrada cultural e as 2 vagas gratuitas de transporte interestadual com ID Jovem",
        "fonte": "Lei Federal 12.852/2013 arts. 1o, 23 e 32"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/lei-maria-penha-lei-11-340",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar as 5 formas de violencia no mnemonico F-P-S-P-M e o quarteto de sumulas do STJ (542 acao publica incondicionada, 588 veda insignificancia, 589 veda bagatela impropria e 600 dispensa coabitacao)",
        "fonte": "Lei Federal 11.340/2006; STF ADI 4.424 e STJ Sumulas 542, 588, 589 e 600"
    }
]

if __name__ == "__main__":
    append_report_block(THEMES_9_10_TEXT, mode="a")
    append_achados(ACHADOS_T9_10)
    print("Temas 9 e 10 gravados com sucesso no relatorio e achados.csv.")
