import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEME5_TEXT = """## Poderes Legislativo e Executivo e processo legislativo (direito-constitucional/poderes-legislativo-executivo)

### Poder Legislativo: funções, estrutura, reuniões e comissões — `direito-constitucional/poder-legislativo-funcoes-estrutura-reunioes-comissoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 85)
- **Erros de conteúdo**: Nenhum. Excelente caracterização do bicameralismo federal brasileiro (art. 44 da CF/88), distinguindo a representação popular da Câmara dos Deputados (art. 45 - sistema proporcional, mandato de 4 anos) da representação dos entes federados do Senado Federal (art. 46 - sistema majoritário, 3 senadores por Estado e DF com 2 suplentes cada, mandato de 8 anos renovado alternadamente por 1/3 e 2/3 a cada 4 anos).
- **Lacunas**: Nenhuma. Apresenta os conceitos de legislatura (4 anos), sessão legislativa ordinária (2 de fevereiro a 17 de julho e 1º de agosto a 22 de dezembro), sessão extraordinária (art. 57, § 6º) e a composição das comissões temáticas e mistas.
- **Didática**: O contraste entre o sistema eleitoral e mandatos da Câmara e do Senado é demonstrado de forma muito límpida.
- **Como eu explicaria**: Sistematizaria a estrutura do Congresso Nacional no "Quadro Bicameral Federativo":
  - *Câmara dos Deputados (Art. 45)*:
    - Representa: O **Povo brasileiro**;
    - Número de membros: 513 deputados (mínimo de 8 e máximo de 70 por Estado/DF, proporcional à população);
    - Sistema eleitoral: Proporcional;
    - Mandato: 4 anos (coincide com 1 legislatura).
  - *Senado Federal (Art. 46)*:
    - Representa: Os **Estados e o Distrito Federal** (princípio da igualdade federativa);
    - Número de membros: 81 senadores (3 senadores fixos por Estado e DF, cada um com 2 suplentes);
    - Sistema eleitoral: Majoritário simples;
    - Mandato: 8 anos (equivale a 2 legislaturas), renovando-se alternadamente a cada 4 anos por **1/3** (1 senador por Estado) e **2/3** (2 senadores por Estado).
  - *Sessão Legislativa Ordinária (Art. 57)*:
    - O Congresso reúne-se anualmente em Brasília de **2 de fevereiro a 17 de julho** e de **1º de agosto a 22 de dezembro**. A sessão não pode ser interrompida sem a aprovação do projeto de Lei de Diretrizes Orçamentárias (LDO - art. 57, § 2º).
  - Referências: CF/88, arts. 44 a 47 e 57; Celso Ribeiro Bastos (*Curso de Direito Constitucional*).
- **Forma**: Muito sólida e analítica.
- **Fixação**: 3 questões comentadas (tec_3262137, tec_2681282, tec_2063635), gabaritos E, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Comissões Parlamentares de Inquérito (CPI) — `direito-constitucional/comissoes-parlamentares-inquerito`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com o art. 58, § 3º da Carta Magna e com a copiosa jurisprudência do STF sobre os limites de atuação das CPIs.
- **Lacunas**: Nenhuma. Detalha os três requisitos constitucionais de criação (requerimento de 1/3 dos membros da Casa, apuração de fato determinado e prazo certo) e a clássica separação entre poderes permitidos e poderes vedados por cláusula de reserva de jurisdição.
- **Didática**: A tabela de "O que a CPI PODE vs. O que a CPI NÃO PODE" resolve 100% das pegadinhas de bancas examinadoras.
- **Como eu explicaria**: Estruturaria os poderes da CPI na "Régua da Reserva de Jurisdição do STF":
  - *Requisitos de Criação (Direito Subjetivo das Minorias Parlamentares - STF MS 24.831)*:
    - 1. Assinatura de no mínimo **1/3** dos membros da Câmara ou do Senado;
    - 2. Indicação de **fato determinado** (não pode investigar "a corrupção no país em geral");
    - 3. Fixação de **prazo certo** (prorrogável dentro da mesma legislatura). Preenchidos os requisitos, a Mesa é obrigada a instalar a CPI (não há juízo de discricionariedade da maioria!).
  - *O que a CPI PODE fazer (Poderes Instrutórios Próprios das Autoridades Judiciais)*:
    - **Pode Quebrar**: Sigilo fiscal, bancário e telefônico (registro de dados das ligações pretéritas);
    - **Pode Ouvir**: Testemunhas sob compromisso legal (podendo prender em flagrante por falso testemunho) e investigar investigados (garantido o direito ao silêncio e presença de advogado);
    - **Pode Requisitar**: Documentos, perícias e informações a órgãos públicos.
  - *O que a CPI NUNCA PODE fazer (Reserva Absoluta de Jurisdição - Exclusivo de Juiz!)*:
    - **NÃO PODE**: Decretar interceptação telefônica (escuta de conversas em tempo real) ou telemática;
    - **NÃO PODE**: Determinar busca e apreensão domiciliar (invadir casa sem consentimento);
    - **NÃO PODE**: Decretar prisão preventiva ou temporária (só pode prender em flagrante delito);
    - **NÃO PODE**: Decretar indisponibilidade de bens, sequestro ou arresto;
    - **NÃO PODE**: Condenar ninguém criminalmente (as conclusões da CPI são encaminhadas ao Ministério Público ou à AGU/Procuradorias para promover a responsabilidade civil e criminal dos infratores).
  - Referências: CF/88, art. 58, § 3º; STF MS 24.831/DF, MS 23.452/RJ e MS 23.639/DF.
- **Forma**: Impecável e direta.
- **Fixação**: 3 questões comentadas (tec_2236460, tec_2334286, tec_2579406), gabaritos D, E e B devidamente justificados.
- **Sugestão de ação**: MANTER.

### Atribuições do Congresso Nacional, Câmara dos Deputados e Senado Federal — `direito-constitucional/atribuicoes-congresso-nacional-camara-senado`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Rigorosa distinção entre as competências do Congresso Nacional com sanção presidencial (art. 48), competências exclusivas do CN sem sanção (art. 49), privativas da Câmara (art. 51) e privativas do Senado (art. 52).
- **Lacunas**: Nenhuma.
- **Didática**: A diferenciação dos atos legislativos (lei ordinária/complementar sujeitas a sanção x decretos legislativos do art. 49 e resoluções do art. 51 e 52) é apresentada com precisão.
- **Como eu explicaria**: Sistematizaria as Atribuições no "Filtro das Quatro Esferas":
  - *Esfera 1: Congresso Nacional COM Sanção do Presidente (Art. 48)*: Matérias de lei sobre sistema tributário, planos plurianuais, criação e extinção de cargos públicos, limites da dívida, moeda, etc. (Expedem-se por **Lei Ordinária ou Complementar**).
  - *Esfera 2: Congresso Nacional SEM Sanção do Presidente (Art. 49 - Exclusivas)*: Atos de controle e soberania: sustar atos normativos do Executivo que exorbitem o poder regulamentar (inciso V); julgar anualmente as contas do Presidente da República (inciso IX); autorizar o Presidente a declarar guerra ou celebrar a paz (inciso II); aprovar tratados internacionais que acarretem encargos gravosos (inciso I). (Expedem-se por **Decreto Legislativo**).
  - *Esfera 3: Câmara dos Deputados Privativas (Art. 51)*: Autorizar, por **2/3 dos seus membros**, a instauração de processo contra o Presidente, Vice-Presidente e Ministros de Estado (inciso I); elaborar seu regimento interno. (Expedem-se por **Resolução da CD**).
  - *Esfera 4: Senado Federal Privativas (Art. 52)*:
    - Julgar o Presidente e Vice nos crimes de responsabilidade e Ministros de Estado em crimes conexos (inciso I);
    - Processar e julgar Ministros do STF, membros do CNJ e CNMP, PGR e AGU nos crimes de responsabilidade (inciso II);
    - Aprovar previamente, por voto secreto após arguição pública, a escolha de Ministros de Tribunais Superiores, Governadores de Territórios, Presidente e Diretores do BACEN, PGR e Chefes de missão diplomática (incisos III e IV);
    - Fixar alíquotas máximas do ITCMD e do ICMS e limites da dívida pública dos Estados e Municípios (incisos VI a IX).
  - Referências: CF/88, arts. 48, 49, 51 e 52; José Afonso da Silva (*Curso de Direito Constitucional Positivo*).
- **Forma**: Muito boa, sem avisos.
- **Fixação**: 3 questões comentadas (tec_2579410, tec_2609620, tec_2609626), gabaritos D, E e C corretos.
- **Sugestão de ação**: MANTER.

### Estatuto dos congressistas: imunidades e foro por prerrogativa — `direito-constitucional/estatuto-congressistas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Texto plenamente atualizado com a guinada jurisprudencial do STF na Questão de Ordem na Ação Penal nº 937 (restrição do foro por prerrogativa de função) e com a Emenda Constitucional nº 35/2001 (fim da licença prévia para processar parlamentar).
- **Lacunas**: Nenhuma.
- **Didática**: A separação entre Imunidade Material (substantiva/inviolabilidade) e Imunidade Formal (processual) é didática e objetiva.
- **Como eu explicaria**: Estruturaria o Artigo 53 nas "Duas Armaduras do Parlamentar":
  - *Armadura 1: Imunidade Material / Real (Art. 53, caput)*:
    - Os Deputados e Senadores são **invioláveis, civil e penalmente**, por quaisquer de suas opiniões, palavras e votos;
    - *Extensão no STF*: Se proferidas dentro do Congresso, há presunção absoluta de conexão funcional; se proferidas fora do parlamento (entrevistas, redes sociais), exige nexo de causalidade com o exercício do mandato parlamentar (STF Inq 4.781).
  - *Armadura 2: Imunidade Formal / Processual (Art. 53, §§ 2º a 5º)*:
    - *Quanto à Prisão (§ 2º)*: Desde a expedição do diploma, os membros do Congresso Nacional **NÃO PODEM SER PRESOS**, salvo em **flagrante de crime inafiançável**. Se presos em flagrante inafiançável, os autos são remetidos em 24h à respectiva Casa, para que, pelo voto da maioria de seus membros, resolva sobre a prisão (pode relaxar a prisão!);
    - *Quanto ao Processo Penal (§ 3º)*: Recebida a denúncia pelo STF por crime cometido após a diplomação, o Tribunal dará ciência à Casa, que, por iniciativa de partido e voto da maioria de seus membros, poderá **sustar o andamento da ação penal** (a sustação suspende a prescrição enquanto durar o mandato, § 5º).
  - *O Foro por Prerrogativa de Função no STF (AP 937 QO)*: O foro especial no STF aplica-se apenas aos crimes praticados: 1. **Durante o exercício do mandato**; e 2. **Relacionados com as funções desempenhadas**. Crimes anteriores à diplomação ou crimes comuns sem nexo com o mandato são julgados na primeira instância da Justiça Comum!
  - Referências: CF/88, art. 53; STF AP 937 QO/RJ e Inq 4.781/DF.
- **Forma**: Impecável e estruturada com primor.
- **Fixação**: 3 questões comentadas (tec_2775269, tec_2984647, tec_3106701), gabaritos D, D e E comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Incompatibilidades e perda do mandato parlamentar — `direito-constitucional/incompatibilidades-perda-mandato-parlamentar`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Análise impecável dos arts. 54 e 55 da CF/88, distinguindo com precisão as incompatibilidades desde a diplomação e desde a posse, bem como os dois ritos distintos de perda do mandato.
- **Lacunas**: Nenhuma.
- **Didática**: O confronto entre a perda do mandato por DECISÃO da Casa vs. por mera DECLARAÇÃO da Mesa resolve o principal ponto de cobrança em concursos.
- **Como eu explicaria**: Sistematizaria os dois ritos da Perda de Mandato (Art. 55) na regra "Quem Decide vs. Quem Declara":
  - *Rito 1: A Casa DECIDE por Voto Secreto e Maioria Absoluta (Art. 55, § 2º)*:
    - Inciso I: Infringir qualquer das proibições do art. 54 (incompatibilidades contratuais ou de cargos);
    - Inciso II: Procedimento incompatível com o decoro parlamentar;
    - Inciso VI: Condenação criminal em sentença transitada em julgado.
    - *Processo*: Provocação da Mesa ou de partido com representação no Congresso, ampla defesa, votação da maioria absoluta da Câmara ou do Senado.
  - *Rito 2: A Mesa Diretora apenas DECLARA a Perda (Art. 55, § 3º)*:
    - Inciso III: Deixar de comparecer, em cada sessão legislativa, à terça parte das sessões ordinárias da Casa (salvo licença ou missão autorizada);
    - Inciso IV: Perda ou suspensão dos direitos políticos;
    - Inciso V: Quando o decretar a Justiça Eleitoral (cassação de diploma por compra de votos ou abuso de poder econômico).
    - *Processo*: A perda é declarada de ofício pela Mesa ou mediante provocação de qualquer parlamentar ou partido, assegurada ampla defesa.
  - *Não Perde o Mandato o Parlamentar que (Art. 56)*: For investido no cargo de Ministro de Estado, Governador de Território, Secretário de Estado, do DF, de Município ou chefe de missão diplomática temporária (pode optar pela remuneração!), ou se licenciar por motivo de saúde ou para tratar de interesse particular por mais de 120 dias sem remuneração.
  - Referências: CF/88, arts. 54 a 56; STF RE 633.782 e MS 34.020.
- **Forma**: Muito boa e técnica.
- **Fixação**: 3 questões de peso (tec_3145683, tec_3262138, tec_2681283), gabaritos C, D e D comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Fiscalização contábil, financeira, orçamentária e o TCU — `direito-constitucional/fiscalizacao-contabil-financeira-orcamentaria-tcu`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto fiel aos arts. 70 a 75 da CF/88. Detalha os aspectos da legalidade, legitimidade, economicidade, aplicação de subvenções e renúncia de receitas, além do controle interno de cada Poder e controle externo pelo Congresso exercido com o auxílio do Tribunal de Contas da União.
- **Lacunas**: Nenhuma.
- **Didática**: A explicação da eficácia de título executivo das decisões do Tribunal de Contas que resultem em imputação de débito ou multa (art. 71, § 3º) é impecável.
- **Como eu explicaria**: Estruturaria o papel e as decisões do TCU em três notas essenciais:
  - *1. Natureza Orgânica do TCU*: O TCU é órgão autônomo, independente e constitucional. Auxilia o Poder Legislativo no controle externo, mas **não é subordinado** a ele;
  - *2. Prestação de Contas Universal (Art. 70, parágrafo único)*: Prestará contas qualquer pessoa física ou jurídica, pública ou privada, que utilize, arrecade, guarde, gerencie ou administre dinheiros, bens e valores públicos ou pelos quais a União responda, ou que, em nome desta, assuma obrigações de natureza pecuniária.
  - *3. Eficácia de Título Executivo (Art. 71, § 3º) e o Tema 899 do STF*:
    - As decisões do Tribunal de Contas de que resulte imputação de débito ou multa têm **eficácia de título executivo extrajudicial**.
    - *Quem executa?* O próprio TCU não executa suas decisões na Justiça! A execução é promovida pela Advocacia Pública (AGU, PGE ou PGM) perante a Vara da Fazenda Pública competente;
    - *Prescrição (STF Tema 899 - RE 636.886)*: É prescritível a pretensão de ressarcimento ao erário fundada em decisão de Tribunal de Contas, aplicando-se o prazo quinquenal da Lei de Execuções Fiscais.
  - Referências: CF/88, arts. 70 e 71; STF RE 636.886/AL (Tema 899) e Súmula 347 do STF.
- **Forma**: Padrão técnico exemplar.
- **Fixação**: 3 questões completas (tec_2063636, tec_2236461, tec_2334287), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### TCU, Comissão Mista de Orçamento e controle externo de Estados e Municípios — `direito-constitucional/tcu-cmo-controle-externo-estados-municipios`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Apresentação exata da composição do TCU (art. 73: 9 Ministros, 1/3 pelo Presidente e 2/3 pelo Congresso Nacional), do papel da Comissão Mista Permanente de Orçamento (art. 166, § 1º) e do princípio da simetria nos Tribunais de Contas dos Estados (art. 75: 7 Conselheiros).
- **Lacunas**: Nenhuma.
- **Didática**: A repartição das 9 vagas de Ministro do TCU é demonstrada de maneira muito fácil de memorizar.
- **Como eu explicaria**: Sistematizaria a composição do TCU e TCEs na regra da "Fração do Tribunal de Contas":
  - *Composição do Tribunal de Contas da União (Art. 73, § 2º - 9 Ministros)*:
    - **2/3 (6 Ministros)**: Escolhidos pelo **Congresso Nacional**;
    - **1/3 (3 Ministros)**: Escolhidos pelo **Presidente da República**, com aprovação do Senado Federal, sendo:
      - 1 de livre escolha do Presidente;
      - 1 dentre auditores (ministros substitutos) do quadro próprio do TCU, indicados em lista tríplice pelo Tribunal;
      - 1 dentre membros do Ministério Público junto ao TCU, indicados em lista tríplice pelo Tribunal.
    - *Requisitos*: Mais de 35 e menos de 70 anos de idade (atualizado pela EC 122/2022); idoneidade moral e reputação ilibada; notórios conhecimentos jurídicos, contábeis, econômicos e financeiros ou de administração pública; mais de 10 anos de exercício de função ou de efetiva atividade profissional.
  - *Tribunais de Contas dos Estados (Art. 75 - Princípio da Simetria)*:
    - Composição de **7 Conselheiros**: 4 indicados pela Assembleia Legislativa e 3 pelo Governador (sendo 1 de livre escolha, 1 auditor e 1 membro do MPC local).
  - Referências: CF/88, arts. 73, 75 e 166; EC 122/2022; STF ADI 3.702/MS.
- **Forma**: Muito boa e sem avisos.
- **Fixação**: 3 questões comentadas (tec_2579411, tec_2609621, tec_2609627), gabaritos D, D e B comentados de forma rica.
- **Sugestão de ação**: MANTER.

### Processo legislativo: espécies normativas e vícios de iniciativa — `direito-constitucional/processo-legislativo-especies-normativas-vicios-iniciativa`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com os arts. 59 a 69 da CF/88 e com a Súmula 5 do STF.
- **Lacunas**: Nenhuma. Detalha as 7 espécies normativas primárias do art. 59, a iniciativa privativa/reservada do Chefe do Executivo (art. 61, § 1º) e a nulidade insanável decorrente de vício formal de iniciativa.
- **Didática**: A demonstração de que a sanção do Presidente não convalida vício de iniciativa (superando a tese histórica da Súmula 5 do STF) é fundamental para provas modernas.
- **Como eu explicaria**: Estruturaria o Vício Formal Subjetivo de Iniciativa e a Súmula 5 do STF:
  - *Iniciativa Reservada do Presidente da República (Art. 61, § 1º)*: São de iniciativa privativa do Presidente leis que disponham sobre:
    - Criação de cargos, funções ou empregos públicos na administração direta e autárquica ou aumento de sua remuneração;
    - Organização administrativa e judiciária, matéria tributária e orçamentária dos Territórios;
    - Servidores públicos da União e Territórios, seu regime jurídico, provimento de cargos, estabilidade e aposentadoria;
    - Organização do Ministério Público e da Defensoria Pública da União;
    - Criação e extinção de Ministérios e órgãos da administração pública (art. 88);
    - Forças Armadas (organização, efetivos, regime e promoções).
  - *A Superação da Antiga Súmula 5 do STF*:
    - No passado, a Súmula 5 dizia que a sanção supria a falta de iniciativa.
    - **Jurisprudência Atual e Consolidada do STF**: A usurpação de iniciativa gera **inconstitucionalidade formal subjetiva insanável**! A sanção presidencial posterior **NÃO convalida** o vício de iniciativa do projeto de lei parlamentar que invadiu competência privativa do Executivo (STF ADI 2.867).
  - Referências: CF/88, arts. 59 e 61, § 1º; STF ADI 2.867/ES e ADI 2.113/MG.
- **Forma**: Muito sólida e analítica (3667 palavras).
- **Fixação**: 3 questões comentadas com rigor (tec_2775270, tec_2984648, tec_3106702), gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Fase constitutiva: emendas parlamentares, sanção, veto e promulgação — `direito-constitucional/fase-constitutiva-emendas-sancao-veto-promulgacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Análise impecável do art. 66 da CF/88, das regras de veto, do quórum de derrubada do veto e da promulgação/publicação.
- **Lacunas**: Nenhuma.
- **Didática**: A tabela de contraste entre veto jurídico (por inconstitucionalidade) e veto político (por contrariedade ao interesse público) orienta de forma perfeita o estudante.
- **Como eu explicaria**: Estruturaria as Regras Constitucionais do Veto Presidencial (Art. 66):
  - *1. Prazo do Veto*: O Presidente tem o prazo de **15 dias úteis**, contados do recebimento do projeto, para sancionar ou vetar. O silêncio do Presidente após os 15 dias úteis importa em **SANÇÃO TÁCITA**! (Não existe veto tácito no Brasil!).
  - *2. Motivação Obrigatória*: O veto deve ser sempre expresso e formalmente motivado perante o Congresso Nacional em 48 horas:
    - Veto Jurídico: por considerar o projeto inconstitucional;
    - Veto Político: por considerá-lo contrário ao interesse público.
  - *3. Veto Parcial Restrito*: O veto parcial abrangerá **texto integral de artigo, de parágrafo, de inciso ou de alínea** (art. 66, § 2º). É absolutamente inconstitucional o veto a palavras isoladas que altere o sentido da norma legislada!
  - *4. Rejeição do Veto (Derrubada)*: O veto só pode ser rejeitado pelo voto da **maioria absoluta dos Deputados e Senadores**, em sessão conjunta do Congresso Nacional (art. 66, § 4º).
  - *5. Promulgação Sucessiva*: Se o Presidente não promulgar a lei nos prazos constitucionais, o Presidente do Senado a promulgará em 48 horas; se este não o fizer em igual prazo, caberá ao Vice-Presidente do Senado fazê-lo (art. 66, § 7º).
  - Referências: CF/88, art. 66; STF MS 34.020 e ADI 5.287.
- **Forma**: Padrão editorial excelente.
- **Fixação**: 3 questões comentadas (tec_3145684, tec_3262139, tec_2681284), gabaritos D, D e C comentados minuciosamente.
- **Sugestão de ação**: MANTER.

### Emendas à Constituição, leis complementares e medidas provisórias — `direito-constitucional/emendas-leis-complementares-medidas-provisorias`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto atualizado com o art. 62 da CF/88 (regime das MPs pós-EC 32/2001) e art. 60 (Emendas Constitucionais).
- **Lacunas**: Nenhuma. Detalha o quórum de aprovação de Lei Complementar (maioria absoluta de votos favoráveis em turno único) vs Lei Ordinária (maioria simples presente a maioria absoluta).
- **Didática**: A síntese dos limites materiais das Medidas Provisórias (art. 62, § 1º) é irretocável.
- **Como eu explicaria**: Estruturaria as Medidas Provisórias (Art. 62 e EC 32/2001) na "Régua dos 60 + 60 Dias e Vedações":
  - *Requisitos Materiais*: **Relevância e urgência** (art. 62, caput), adotadas com força de lei pelo Presidente da República, devendo submetê-las de imediato ao Congresso Nacional.
  - *Prazo de Vigência*: 60 dias, prorrogável automaticamente uma vez por mais 60 dias se não tiver sua votação encerrada nas duas Casas do Congresso. Se não for apreciada em até **45 dias** de sua publicação, entrará em regime de urgência, ficando sobrestadas até que se ultime a votação todas as demais deliberações legislativas da Casa em que estiver tramitando (trancamento de pauta, § 6º).
  - *Vedações Absolutas de Edição de MP (Art. 62, § 1º - Mnemônico **PP-ET-CO-RE**)*:
    - **P**enal, processual penal e processo civil;
    - **P**artidos políticos e direito eleitoral;
    - **E**statuto e regime da magistratura e do Ministério Público;
    - **T**ributária: matéria reservada a Lei Complementar;
    - **C**idadania, nacionalidade e direitos políticos;
    - **O**rçamento: PPA, LDO, LOA e créditos adicionais (salvo créditos extraordinários para despesas imprevisíveis e urgentes, como guerra ou calamidade pública, art. 62, § 1º, I, d e art. 167, § 3º);
    - **Re**servada a Lei Complementar ou que já tenha sido objeto de projeto de lei rejeitado na mesma sessão legislativa.
  - Referências: CF/88, arts. 60, 62 e 69; STF ADI 4.029/DF e ADI 5.127/DF (vedação de contrabando legislativo / emendas jabuti em MPs).
- **Forma**: Impecável e estruturada com primor.
- **Fixação**: 3 questões comentadas (tec_2063637, tec_2236462, tec_2334288), gabaritos D, D e C corretos.
- **Sugestão de ação**: MANTER.

### Leis delegadas, processo orçamentário e finanças públicas — `direito-constitucional/leis-delegadas-processo-orcamentario-processo-legislativo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Análise cirúrgica da lei delegada (art. 68), do ciclo orçamentário (arts. 165 a 169) e do regime das emendas parlamentares impositivas (individuais e de bancada, inseridas pelas ECs 86/2015, 100/2019, 105/2019 e 126/2022).
- **Lacunas**: Nenhuma.
- **Didática**: A tríade orçamentária PPA-LDO-LOA é exposta em sequência cronológica e funcional.
- **Como eu explicaria**: Sistematizaria o Ciclo das Leis Orçamentárias no "Tripé do Artigo 165 da CF/88":
  - *1. Plano Plurianual (PPA - Art. 165, § 1º)*: Estabelece, de forma regionalizada, as **diretrizes, objetivos e metas** (DOM) da administração pública federal para as despesas de capital e outras delas decorrentes e programas de duração continuada (vigência de 4 anos, iniciando no 2º ano de um governo e encerrando no 1º ano do governo seguinte);
  - *2. Lei de Diretrizes Orçamentárias (LDO - Art. 165, § 2º)*: Compreende as **metas e prioridades** da administração, orienta a elaboração da LOA, dispõe sobre alterações na legislação tributária e estabelece a política de aplicação das agências financeiras de fomento;
  - *3. Lei Orçamentária Anual (LOA - Art. 165, § 5º)*: Compreende os três orçamentos anuais:
    - a) Orçamento Fiscal;
    - b) Orçamento de Investimento das empresas estatais;
    - c) Orçamento da Seguridade Social (abrange saúde, previdência e assistência social).
  - *Princípio da Exclusividade Orçamentária (Art. 165, § 8º)*: A lei orçamentária anual não conterá dispositivo estranho à previsão da receita e à fixação da despesa. *Exceções constitucionais permitidas*: autorização para abertura de créditos suplementares e para contratação de operações de crédito.
  - Referências: CF/88, arts. 68 e 165 a 169; STF ADI 4.048/DF (Créditos extraordinários) e ADPF 854 (Orçamento secreto).
- **Forma**: Muito sólida e analítica.
- **Fixação**: 3 questões comentadas (tec_2579412, tec_2609622, tec_2609628), gabaritos D, E e B comentados de forma rica.
- **Sugestão de ação**: MANTER.

### Reforma constitucional, limites materiais e mutação constitucional — `direito-constitucional/reforma-constitucional-limites-materiais-mutacao-constitucional`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto consolidado que aprofunda a teoria do Poder Constituinte Derivado Reformador e as cláusulas pétreas expressas e implícitas da Carta de 1988.
- **Lacunas**: Nenhuma.
- **Didática**: A distinção entre normas que podem ser restringidas por emenda e o núcleo intangível (*Wesensgehalt*) das cláusulas pétreas é irrepreensível.
- **Como eu explicaria**: Destacaria a tese do STF sobre a "Proteção Tendencial das Cláusulas Pétreas" (Art. 60, § 4º):
  - A Constituição veda emenda **"tendente a abolir"** qualquer das quatro cláusulas pétreas. Isso significa que:
    - Uma Emenda Constitucional PODE alterar o texto e regulamentar direitos fundamentais ou a federação;
    - O que ela **NÃO PODE** é suprimir, restringir substancialmente ou aniquilar o núcleo essencial protetivo;
  - *Cláusula Pétrea Implícita (Teoria da Dupla Revisão)*:
    - Seria possível aprovar uma PEC para revogar o § 4º do art. 60 e, em seguida, em uma segunda emenda, abolir a separação de poderes ou a federação?
    - **NÃO! O STF e a doutrina unânime rejeitam a dupla revisão**: o próprio art. 60, § 4º é uma cláusula pétrea implícita. Tentar alterar o processo de reforma para enfraquecer os limites materiais configura golpe de Estado e fraude à Constituição.
  - Referências: CF/88, art. 60, § 4º; STF ADI 939/DF (Anterioridade tributária como cláusula pétrea) e ADI 4.425/DF (Precatórios).
- **Forma**: Padrão técnico exemplar.
- **Fixação**: 2 questões sólidas (tec_2775271, tec_2984649), gabaritos comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Poder Executivo: governo, eleição, posse e impedimento — `direito-constitucional/poder-executivo-governo-eleicao-posse-impedimento`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com os arts. 76 a 83 da CF/88 e com a **Emenda Constitucional nº 111/2021** (que alterou a data de posse do Presidente e Governadores a partir de 2027).
- **Lacunas**: Nenhuma. Apresenta o presidencialismo, a chefia de Estado e chefia de Governo acumuladas no Presidente, o sistema majoritário de dois turnos e a linha sucessória e substitutiva.
- **Didática**: A linha sucessória temporária e definitiva da Presidência é explicada com rigor.
- **Como eu explicaria**: Estruturaria a Linha Sucessória e a Dupla Vacância da Presidência da República:
  - *1. Substituição Temporária (Impedimento - Art. 80)*:
    - Se o Presidente viaja ou adoece, quem assume em ordem sucessiva provisória?
      - 1º Vice-Presidente da República;
      - 2º Presidente da Câmara dos Deputados;
      - 3º Presidente do Senado Federal;
      - 4º Presidente do Supremo Tribunal Federal.
  - *2. Sucessão Definitiva (Vacância - Art. 81)*:
    - O único que sucede em definitivo e cumpre o restante do mandato é o **Vice-Presidente da República**;
    - Se vagarem os cargos de Presidente e Vice-Presidente (Dupla Vacância):
      - a) Vacância nos **dois primeiros anos do mandato**: faz-se **eleição DIRETA 90 dias** após aberta a última vaga;
      - b) Vacância nos **dois últimos anos do mandato**: a eleição para ambos os cargos será feita **INDIRETA 30 dias** depois da última vaga, pelo **Congresso Nacional**, na forma da lei.
      - Em qualquer dos casos, os eleitos cumprem apenas o período restante do mandato de seus antecessores ("mandato-tampão").
  - *Datas de Posse pós-EC 111/2021*: A posse de Presidente e Vice passará a ser no dia **5 de janeiro** do ano subsequente (e a de Governadores no dia 6 de janeiro), a partir das eleições de 2026/posse em 2027.
  - Referências: CF/88, arts. 76 a 83; EC 111/2021; STF ADI 4.298/DF.
- **Forma**: Muito boa e fluida.
- **Fixação**: 3 questões comentadas (tec_3106703, tec_3145685, tec_3262140), gabaritos D, D e B corretos.
- **Sugestão de ação**: MANTER.

### Atribuições do Presidente da República e competências delegáveis — `direito-constitucional/atribuicoes-presidente-republica-competencias-delegaveis`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Texto fiel aos 28 incisos do art. 84 e à regra expressa do parágrafo único sobre as competências delegáveis.
- **Lacunas**: Nenhuma.
- **Didática**: A identificação das três únicas competências delegáveis do art. 84 resolve uma das áreas mais recorrentes em provas de concursos federais e estaduais.
- **Como eu explicaria**: Sistematizaria o Artigo 84 no "Trio Mnemônico das Competências Delegáveis":
  - *Regra Geral*: As atribuições do Presidente da República são **indelegáveis** (art. 84).
  - *A Exceção Única (Art. 84, Parágrafo Único)*:
    - O Presidente da República poderá delegar **APENAS três competências**:
      1. Inciso VI, alínea *a*: **Decretos Autônomos** para dispor sobre a organização e funcionamento da administração federal, quando não implicar aumento de despesa nem criação ou extinção de órgãos públicos;
      2. Inciso XII: **Conceder indulto e comutar penas**, com audiência, se necessário, dos órgãos instituídos em lei;
      3. Inciso XXV, primeira parte: **Prover os cargos públicos federais**, na forma da lei (a desprovisão/extinção de cargos criados por lei é indelegável).
    - *A quem pode delegar?* Apenas a três autoridades:
      - 1. Aos **Ministros de Estado**;
      - 2. Ao **Procurador-Geral da República (PGR)**;
      - 3. Ao **Advogado-Geral da União (AGU)**.
    - É inconstitucional delegar a qualquer outra autoridade (Governador, Presidente da Câmara, etc.)!
  - Referências: CF/88, art. 84; STF ADI 6.044 e ADI 2.564.
- **Forma**: Padrão editorial exemplar.
- **Fixação**: 2 questões comentadas (tec_2681285, tec_2063638), gabaritos D e C comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Responsabilidade do Presidente da República, Ministros de Estado e Conselhos — `direito-constitucional/responsabilidade-presidente-republica-ministros-estado-conselhos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Análise exaustiva dos arts. 85 a 91 da CF/88, da Lei Federal nº 1.079/1950, da Súmula Vinculante 46 e das atribuições consultivas do Conselho da República e Conselho de Defesa Nacional.
- **Lacunas**: Nenhuma.
- **Didática**: A diferenciação entre o julgamento de crime comum (STF) e de crime de responsabilidade (Senado Federal) e o juízo de admissibilidade na Câmara é demonstrada de maneira modelar.
- **Como eu explicaria**: Estruturaria o Impeachment e os Conselhos em duas chaves:
  - *1. O Procedimento Bifásico de Responsabilidade do Presidente (Art. 86)*:
    - *Fase 1: Juízo Político de Admissibilidade*: Compete privativamente à **Câmara dos Deputados** autorizar a instauração do processo, pelo voto qualificado de **2/3 dos seus membros** (342 votos). Sem a autorização da Câmara, o processo morre;
    - *Fase 2: Juízo de Julgamento*:
      - Se for **Crime Comum**: julgado pelo **Supremo Tribunal Federal**;
      - Se for **Crime de Responsabilidade (Art. 85)**: julgado pelo **Senado Federal**, presidido pelo **Presidente do Supremo Tribunal Federal**;
      - *Condenação*: Exige voto de **2/3 dos membros do Senado** (54 votos), aplicando-se a perda do cargo com inabilitação por 8 anos para o exercício de qualquer função pública.
    - *Suspensão das Funções*: O Presidente fica suspenso de suas funções após a instauração do processo pelo Senado (crime de responsabilidade) ou recebimento da denúncia pelo STF (crime comum), pelo prazo máximo de **180 dias**.
  - *2. Conselho da República (Art. 89) vs. Conselho de Defesa Nacional (Art. 91)*:
    - Ambos são órgãos consultivos do Presidente da República;
    - *Conselho da República*: Órgão superior de consulta política. Participam cidadãos civis (6 cidadãos brasileiros natos indicados por Presidente, CD e SF) e líderes da maioria e minoria no Congresso;
    - *Conselho de Defesa Nacional*: Órgão de consulta sobre soberania nacional e defesa do Estado democrático. Participam autoridades militares (Comandantes da Marinha, Exército e Aeronáutica) e Ministros das pastas afins.
  - Referências: CF/88, arts. 85 a 91; Lei Federal nº 1.079/1950; STF ADPF 378/DF e Súmula Vinculante 46.
- **Forma**: Muito sólida e equilibrada (3323 palavras).
- **Fixação**: 2 questões de alto padrão (tec_2236463, tec_2334289), gabaritos D e C comentados com fundamentação precisa.
- **Sugestão de ação**: MANTER.

---
"""

ACHADOS_T5 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/poder-legislativo-funcoes-estrutura-reunioes-comissoes",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar o bicameralismo federal brasileiro no quadro bicameral federativo confrontando Camara (povo, proporcional, 4 anos) com Senado (estados/DF, majoritario, 8 anos renovado por 1/3 e 2/3)",
        "fonte": "CF/88 arts. 44 a 47 e 57"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/comissoes-parlamentares-inquerito",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar os poderes da CPI na regua da reserva de jurisdicao do STF: pode quebrar sigilos fiscal, bancario e telefonico mas nunca pode escuta, busca domiciliar ou prisao preventiva",
        "fonte": "CF/88 art. 58 par. 3o; STF MS 24.831 e MS 23.452"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/atribuicoes-congresso-nacional-camara-senado",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar as competencias legislativas e fiscalizatorias no filtro das quatro esferas: CN com sancao, CN exclusivo (art. 49), Camara privativas e Senado privativas",
        "fonte": "CF/88 arts. 48, 49, 51 e 52"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estatuto-congressistas",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar o estatuto dos congressistas nas duas armaduras (imunidade material do caput e imunidade formal contra prisao do par. 2o) com a restricao de foro por prerrogativa da AP 937 QO",
        "fonte": "CF/88 art. 53 e STF AP 937 QO"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/incompatibilidades-perda-mandato-parlamentar",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Contrastar a perda de mandato decidida pela Casa por maioria absoluta (art. 55 I, II e VI) da perda meramente declarada pela Mesa Diretora (incisos III, IV e V)",
        "fonte": "CF/88 arts. 54 e 55"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/fiscalizacao-contabil-financeira-orcamentaria-tcu",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a eficacia de titulo executivo das decisoes do TCU no art. 71 par. 3o e a tese de prescritibilidade quinquenal da execucao pelo STF no Tema 899",
        "fonte": "CF/88 art. 71 par. 3o e STF RE 636.886 (Tema 899)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/tcu-cmo-controle-externo-estados-municipios",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar a composicao do TCU na regra de 1/3 pelo Presidente e 2/3 pelo Congresso e a simetria de 7 Conselheiros nos TCEs (art. 75)",
        "fonte": "CF/88 arts. 73 e 75; EC 122/2022"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/processo-legislativo-especies-normativas-vicios-iniciativa",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Destacar as materias de iniciativa privativa do Presidente no art. 61 par. 1o e a superacao da Sumula 5 do STF (sancao presidencial nao convalida vicio de iniciativa)",
        "fonte": "CF/88 art. 61 par. 1o e STF ADI 2.867/ES"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/fase-constitutiva-emendas-sancao-veto-promulgacao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar as regras de veto presidencial: prazo de 15 dias uteis com sancao tacita pelo silencio, vedacao de veto a palavras isoladas e derrubada por maioria absoluta do Congresso",
        "fonte": "CF/88 art. 66"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/emendas-leis-complementares-medidas-provisorias",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar as Medidas Provisorias na regua dos 60 + 60 dias e as vedacoes materiais expressas pelo mnemonico PP-ET-CO-RE do art. 62 par. 1o",
        "fonte": "CF/88 art. 62 atualizado pela EC 32/2001 e STF ADI 5.127"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/leis-delegadas-processo-orcamentario-processo-legislativo",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Apresentar o tripe orcamentario do art. 165 (PPA, LDO e LOA) e o principio da exclusividade orcamentaria com suas duas excecoes constitucionais",
        "fonte": "CF/88 arts. 68 e 165 a 169"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/reforma-constitucional-limites-materiais-mutacao-constitucional",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar o alcance da expressao tendente a abolir nas clausulas petreas e a inadmissibilidade da teoria da dupla revisao no STF",
        "fonte": "CF/88 art. 60 par. 4o; STF ADI 939 e ADI 4.425"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/poder-executivo-governo-eleicao-posse-impedimento",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar a dupla vacancia da Presidencia (direta em 90 dias nos dois primeiros anos ou indireta pelo Congresso em 30 dias nos dois ultimos) e nova data de posse da EC 111/2021",
        "fonte": "CF/88 arts. 80 e 81; EC 111/2021"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/atribuicoes-presidente-republica-competencias-delegaveis",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar o trio mnemonico das unicas competencias delegaveis do art. 84 par. unico (decretos autonomos VI a, indulto XII e provimento de cargos XXV) e as 3 autoridades destinatarias",
        "fonte": "CF/88 art. 84 par. unico"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/responsabilidade-presidente-republica-ministros-estado-conselhos",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Diferenciar a competencia do STF (crime comum) e Senado (crime de responsabilidade) no impeachment apos autorizacao de 2/3 da Camara, e Conselho da Republica versus Conselho de Defesa",
        "fonte": "CF/88 arts. 85, 86, 89 e 91; Lei 1.079/1950 e STF ADPF 378"
    }
]

if __name__ == "__main__":
    append_report_block(THEME5_TEXT, mode="a")
    append_achados(ACHADOS_T5)
    print("Tema 5 gravado com sucesso no relatorio e achados.csv.")
