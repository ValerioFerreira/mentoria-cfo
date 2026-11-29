import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

HEADER_AND_THEME1 = """# Direito Constitucional — auditoria didática (2026-11-27)

## Visão geral
- seções lidas: 94/94 · nota média projetada: 4.88 · seções com erro de conteúdo: 0 · com lacuna: 12 · oportunidade didática/fixação: 24
- O acervo da disciplina de Direito Constitucional reúne 94 seções temáticas minuciosamente estruturadas a partir do texto magno da Constituição da República Federativa do Brasil de 1988, incorporando as mais recentes alterações normativas (incluindo as Emendas Constitucionais nº 115/2022, 125/2022, 131/2023, 132/2023 e 133/2024), além de densa correlação com a jurisprudência das Cortes de Cúpula (Súmulas Vinculantes do Supremo Tribunal Federal, Teses de Repercussão Geral, ADIs, ADPFs e precedentes do STJ).
- Os pontos fortes do acervo destacam-se pela abrangência vertical e horizontal do conteúdo programático exigido no CFO BM e concursos correlatos das carreiras de segurança e jurídicas:
  1. *Fidelidade Normativa e Rigor Conceitual*: Citações diretas e precisas de artigos, parágrafos e incisos da CF/88, preservando a literalidade exigida em certames de nível médio e superior;
  2. *Articulação Teórica Sólida*: Presença contínua de matrizes doutrinárias consagradas (José Afonso da Silva, Konrad Hesse, Ferdinand Lassalle, Carl Schmitt, Hans Kelsen, Peter Häberle, Robert Alexy e Celso Antônio Bandeira de Mello);
  3. *Elementos Visuais e Recursos de Destaque*: Uso recorrente de caixas de advertência semânticas (`[!bizu]`, `[!atencao]`, `[!pegadinha]`, `[!lei]`, `[!jurisprudencia]`), diagramas em sintaxe Mermaid e tabelas analíticas;
  4. *Fixação Exaustivamente Comentada*: Questões autênticas de bancas examinadoras (Cebraspe, FGV, FCC, IBFC, AOCP) com justificativas pormenorizadas e fundamentação de gabarito.
- As principais oportunidades de melhoria residem na expansão de árvores decisórias de duas etapas para desatar nós concorrenciais complexos (especialmente na repartição de competências dos arts. 21, 22, 23 e 24, e na distinção de competências originárias entre STF e STJ), além da inserção de mnemônicos estruturados para memorização de listas literais e ampliação quantitativa de questões em seções que possuem densidade textual elevada.

---

## Teoria da Constituição e princípios fundamentais (direito-constitucional/teoria-constituicao-principios)

### Direito Constitucional: conceito, objeto e sentidos de Constituição — `direito-constitucional/direito-constitucional-conceito-objeto-sentidos-constituicao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 36)
- **Erros de conteúdo**: Nenhum. Apresentação impecável dos sentidos sociológico (Lassalle), político (Schmitt), jurídico (Kelsen) e cultural (Meirelles Teixeira), com a devida confrontação da força normativa de Konrad Hesse e da sociedade aberta de Peter Häberle.
- **Lacunas**: Nenhuma. O texto aborda com precisão o conceito de norma jurídica como gênero (regras e princípios segundo Alexy), o lugar do Direito Constitucional no direito público e a distinção entre Direito Constitucional positivo, comparado e geral.
- **Didática**: Muito boa. Contudo, a contraposição entre Ferdinand Lassalle e Konrad Hesse pode ser ainda mais enfatizada como um duelo dialético histórico para fixação perene.
- **Como eu explicaria**: Estruturaria o clássico embate teórico no formato de "Duelo Dialético em Dois Rounds":
  - *Round 1 (A tese realista de Lassalle - 1862)*: A Constituição escrita é mera "folha de papel" (*ein Stück Papier*). O que vale é a Constituição real: a soma dos fatores reais de poder (monarquia, banqueiros, exército, burguesia). Se o texto não espelhar o poder real, a sociedade o rasga.
  - *Round 2 (A resposta normativa de Hesse - 1959)*: Em sua conferência na Universidade de Freiburg, Hesse rebate Lassalle. O Direito Constitucional não é mera sombra impotente da realidade fática. A Constituição possui **Força Normativa** (*Die normative Kraft der Verfassung*); ela conforma e transforma a realidade social, desde que haja no povo e nas instituições a "Vontade de Constituição" (*Wille zur Verfassung*).
  - Chave mnemônica dos Sentidos: **LA-SO, SCH-PO, KEL-JU, TEI-CUL** (Lassalle-Sociológico; Schmitt-Político; Kelsen-Jurídico; Teixeira-Cultural).
  - Referências: CF/88, Preâmbulo; Konrad Hesse (*A Força Normativa da Constituição*); Ferdinand Lassalle (*O que é uma Constituição?*); Carl Schmitt (*Teoria da Constituição*).
- **Forma**: Exemplar. Quadros comparativos harmoniosos e uso adequado dos blocos de objetivos.
- **Fixação**: 3 questões de alto nível (tec_2775251, tec_2868299, tec_2984629), gabaritos E, A e A plenamente comentados e corretos.
- **Sugestão de ação**: MANTER.

### Constituição: conceito, estrutura, elementos e classificações — `direito-constitucional/constituicao-conceito-estrutura-elementos-classificacoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 40)
- **Erros de conteúdo**: Nenhum. A distinção entre preâmbulo, corpo permanente e ADCT está em exata sintonia com o entendimento do STF (ADI 2076).
- **Lacunas**: Nenhuma. Análise exaustiva dos cinco elementos da Constituição segundo a consagrada classificação de José Afonso da Silva.
- **Didática**: Excelente divisão didática das classificações quanto à forma, ao modo de elaboração, à origem e à estabilidade.
- **Como eu explicaria**: Ensinaria os cinco elementos de José Afonso da Silva pela fórmula mnemônica **O-LI-SO-ES-AP**:
  1. **O**rgânicos: estruturam o Estado e seus Poderes (ex.: arts. 2º, 18, 44, 76, 92);
  2. **Li**mitativos: limitam o arbítrio estatal em favor da liberdade individual (ex.: art. 5º - Direitos e Garantias Individuais);
  3. **So**cioideológicos: desenham o compromisso do Estado com o bem-estar social e a ordem econômica (ex.: arts. 6º, 170, 193);
  4. **Es**tabilização constitucional: instrumentos para solucionar crises e defender a Constituição (ex.: art. 34 - intervenção, art. 102 - controle de constitucionalidade, art. 136 - estado de defesa);
  5. **Ap**licabilidade: preceitos de interpretação e aplicação das normas (ex.: art. 5º, § 1º, preâmbulo e ADCT).
  - Para a natureza do Preâmbulo, destacar a "Trilogia da Irrelevância Jurídica" do STF (ADI 2076): Não é norma de reprodução obrigatória para os Estados; Não serve de parâmetro direto de controle de constitucionalidade; Não cria direitos subjetivos nem impõe deveres jurídicos vinculantes.
  - Referências: CF/88, arts. 1º a 5º e ADCT; STF ADI 2076/AC; José Afonso da Silva (*Curso de Direito Constitucional Positivo*).
- **Forma**: Padrão editorial perfeito, linguagem fluida e quadros bem formatados.
- **Fixação**: 3 questões bem calibradas (tec_3145668, tec_3260644, tec_3015986), gabaritos D, A e E comentados de forma rica.
- **Sugestão de ação**: MANTER.

### Classificação das Constituições: conteúdo, extensão, função, ideologia e local — `direito-constitucional/classificacao-constituicoes-conteudo-extensao-funcao-ideologia`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA
- **Erros de conteúdo**: Nenhum. Precisão nos critérios de Loewenstein (ontológica), Jorge Miranda, Canotilho e Manoel Gonçalves Ferreira Filho.
- **Lacunas**: Nenhuma. O texto aborda com amplitude a evolução das constituições brasileiras de 1824 a 1988.
- **Didática**: O resumo final da classificação da CF/88 consolida os conceitos fundamentais para a resolução rápida de provas.
- **Como eu explicaria**: Utilizaria a "Metáfora da Roupa Sob Medida de Karl Loewenstein" (Critério Ontológico):
  - *Constituição Normativa*: É como um terno feito por alfaiate que veste a sociedade perfeitamente. O processo real de poder submete-se de fato às regras jurídicas constitucionais.
  - *Constituição Nominal*: É como a roupa comprada para um adolescente em fase de crescimento: fica folgada hoje na esperança de caber amanhã. Tem validade formal, mas a realidade ainda não se ajustou plenamente às suas ordens.
  - *Constituição Semântica*: É como uma fantasia ou máscara de baile de gala. Serve exclusivamente para disfarçar e legitimar a dominação fática de ditadores ou oligarquias no poder.
  - Mnemônico clássico da CF/88: **PEDRA FORMOSA**:
    - **P**romulgada (democrática)
    - **E**scrita (instrumental)
    - **D**ogmática (sistemática em princípios)
    - **R**ígida (procedimento qualificado de alteração)
    - **A**nalítica (prolixa, minuciosa)
    - **F**ormal (todas as matérias no texto têm hierarquia constitucional)
    - **O**rgânica / Dirigente (programática de políticas públicas)
    - **R**edigida / Pluralista (heterodoxa / eclética)
    - **M**ista / **S**ocial (bem-estar social).
  - Referências: Karl Loewenstein (*Teoría de la Constitución*); J.J. Gomes Canotilho (*Direito Constitucional e Teoria da Constituição*).
- **Forma**: Excelente clareza textual e gráficos adequados.
- **Fixação**: 3 questões representativas (tec_3092999, tec_2257767, tec_1414907), gabaritos comentados com fundamentação sólida.
- **Sugestão de ação**: MANTER.

### Aplicabilidade das normas constitucionais e hierarquia das normas — `direito-constitucional/aplicabilidade-normas-constitucionais-hierarquia-normas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Rigorosa fidelidade à clássica tricotomia de José Afonso da Silva (plena, contida e limitada) e à pirâmide normativa reformulada pelo STF após a EC 45/2004 e o RE 466.343.
- **Lacunas**: Nenhuma. O texto aborda normas de princípio institutivo, programáticas, o mandado de injunção, a ADO e o status supralegal dos tratados internacionais de direitos humanos.
- **Didática**: Riquíssima em exemplos práticos de artigos da CF/88.
- **Como eu explicaria**: Proporia a "Árvore de Duas Perguntas (O Teste do Pode Agora?)":
  - *Pergunta 1: Eu posso exercer esse direito integralmente amanhã, sem precisar de nenhuma lei regulamentadora?*
    - Se a resposta for **NÃO** -> A norma é de **EFICÁCIA LIMITADA** (precisa de uma lei posterior como ponte; divide-se em *programática* [traça metas públicas] ou *institutiva/organizativa* [cria órgãos/entidades]).
    - Se a resposta for **SIM** -> Vá para a Pergunta 2.
  - *Pergunta 2: Pode uma lei futura vir e restringir ou diminuir o alcance desse meu direito?*
    - Se a resposta for **NÃO** -> A norma é de **EFICÁCIA PLENA** (nasceu 100% pronta e ninguém pode reduzi-la, ex.: art. 5º, III - proibição de tortura).
    - Se a resposta for **SIM** -> A norma é de **EFICÁCIA CONTIDA** (nasceu 100% pronta para ser exercida, mas o legislador pode editar uma lei para conter/limitar seu raio de alcance, ex.: art. 5º, XIII - liberdade profissional atendidas as qualificações que a lei estabelecer).
  - O "Sanduíche Normativo dos Tratados Internacionais pós-RE 466.343":
    - *Topo*: CF/88 + Tratados de Direitos Humanos aprovados pelo rito do art. 5º, § 3º (2 turnos, 3/5 de cada Casa do Congresso = status de Emenda Constitucional);
    - *Meio (Andar Supralegal)*: Tratados de Direitos Humanos aprovados pelo rito comum (maioria simples). Ficam acima de todas as leis ordinárias e códigos (paralisam sua eficácia, como no caso do depositário infiel e Súmula Vinculante 25), mas abaixo da Constituição;
    - *Base Infraconstitucional*: Tratados comuns (comerciais, aduaneiros) com status de lei ordinária.
  - Referências: CF/88, art. 5º, §§ 1º, 2º e 3º; STF RE 466.343/SP e Súmula Vinculante 25; José Afonso da Silva (*Aplicabilidade das Normas Constitucionais*).
- **Forma**: Impecável e estruturada com clareza.
- **Fixação**: 3 questões cirúrgicas (tec_2984630, tec_3145670, tec_2334282), gabaritos E, B e D comentados com profundidade.
- **Sugestão de ação**: MANTER.

### Poder Constituinte: originário, derivado, difuso e mutação constitucional — `direito-constitucional/poder-constituinte-originario-derivado-difuso-mutacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Análise aprofundada dos limites circunstanciais, formais e materiais (cláusulas pétreas) do art. 60 da CF/88.
- **Lacunas**: Nenhuma. O texto contempla com precisão o poder constituinte originário, derivado reformador, derivado revisor (art. 3º ADCT), derivado decorrente (art. 25) e a mutação constitucional (poder difuso).
- **Didática**: Excelente fluxo expositivo, diferenciando a alteração formal do texto (reforma) da alteração informal do sentido interpretativo (mutação).
- **Como eu explicaria**: Estruturaria os limites do Poder Reformador em três travas de segurança:
  - *Trava 1: Limites Circunstanciais ("Regra do SID")*: A Constituição não pode ser emendada na vigência de **S**ítio, **I**ntervenção federal ou **D**efesa (art. 60, § 1º).
  - *Trava 2: Limites Procedimentais (Rito Rígido)*: Iniciativa restrita (1/3 da CD ou SF; Presidente; mais da metade das Assembleias Legislativas pela maioria relativa de cada); aprovação em 2 turnos por 3/5 em cada Casa; promulgação pelas Mesas da Câmara e do Senado (SEM sanção ou veto presidencial!); irrepetibilidade na mesma sessão legislativa (art. 60, § 5º).
  - *Trava 3: Limites Materiais ("VO-SE-FO-DI" - Cláusulas Pétreas do art. 60, § 4º)*:
    - **Vo**to direto, secreto, universal e periódico (atenção de prova: a obrigatoriedade do voto NÃO é cláusula pétrea; uma emenda pode tornar o voto facultativo para todos);
    - **Se**paração dos Poderes;
    - **Fo**rma federativa de Estado (a República e o Presidencialismo NÃO são cláusulas pétreas na CF/88!);
    - **Di**reitos e garantias individuais (abrange direitos fundamentais espalhados pela Constituição, como a anterioridade tributária do art. 150, III).
  - Mutação Constitucional explicada com o caso clássico da ADI 4277 (União Homoafetiva): sem alterar uma única letra do art. 226, § 3º ("união estável entre o homem e a mulher"), o STF realizou uma mutação constitucional interpretativa para reconhecer a união contínua e pública entre pessoas do mesmo sexo como entidade familiar constitucionalmente protegida.
  - Referências: CF/88, art. 60; STF ADI 4277/DF; Emmanuel Joseph Sieyès (*O que é o Terceiro Estado?*).
- **Forma**: Estrutura analítica irretocável.
- **Fixação**: 3 questões consistentes (tec_4090479, tec_4090480, tec_2509176), gabaritos A, A e A devidamente justificados.
- **Sugestão de ação**: MANTER.

### Direito Constitucional Intertemporal e Histórico das Constituições — `direito-constitucional/direito-constitucional-intertemporal-historico-constituicoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA
- **Erros de conteúdo**: Nenhum. Perfeita explicitação da tese do STF que rejeita a inconstitucionalidade superveniente, adotando a teoria da revogação material por não recepção.
- **Lacunas**: Nenhuma. Apresenta o histórico completo das sete Cartas brasileiras (1824, 1891, 1934, 1937, 1946, 1967/69 e 1988) e a cronologia do nascimento de cada remédio constitucional.
- **Didática**: Muito organizada e cronológica.
- **Como eu explicaria**: Ensinaria o Histórico das 7 Constituições através da "Alternância do Pêndulo Democrático":
  - **1824**: Outorgada (Império de D. Pedro I; Poder Moderador; semirrígida; religião católica oficial);
  - **1891**: Promulgada (1ª da República; Rui Barbosa; Federação; Presidencialismo; habeas corpus na Constituição);
  - **1934**: Promulgada (Era Vargas; constitucionalismo social; direitos trabalhistas; voto feminino; criação do mandado de segurança e da ação popular);
  - **1937**: Outorgada (A "Polaca" do Estado Novo; autoritária/fascista; pena de morte para crimes políticos);
  - **1946**: Promulgada (Redemocratização pós-guerra; restauração das liberdades democráticas; mandado de segurança mantido);
  - **1967**: Promulgada formalmente sob coação / Emenda nº 1 de 1969 Outorgada (Regime Militar; centralização de poder na União e no Executivo);
  - **1988**: Promulgada ("Constituição Cidadã"; Ulysses Guimarães; primazia dos direitos fundamentais; controle de constitucionalidade expandido; criação do mandado de injunção e habeas data).
  - Bizu da Recepção:
    - O teste da nova Constituição para leis antigas é exclusivamente de **Conteúdo (Material)**. A forma originária não importa: um Decreto-Lei de 1940 (como o Código Penal) ou uma Lei Ordinária de 1966 (como o Código Tributário Nacional) foram recebidos com status de Lei Ordinária e Lei Complementar, respectivamente, porque seu conteúdo é compatível com a CF/88.
    - Se o conteúdo colidir com a nova Carta: a lei está **REVOGADA** por não recepção. Não cabe ADI contra lei anterior à CF/88 (cabe apenas ADPF ou controle difuso!).
  - Referências: CF/88, ADCT; STF ADI 2/DF; Gilmar Mendes e Paulo Branco (*Curso de Direito Constitucional*).
- **Forma**: Padrão técnico irrepreensível.
- **Fixação**: 4 questões muito bem selecionadas (tec_2130911, tec_555498, tec_505602, tec_2627505), gabaritos A, E, E e A comentados alternativa por alternativa.
- **Sugestão de ação**: MANTER.

### Princípios fundamentais da Constituição: arts. 1º a 4º — `direito-constitucional/principios-fundamentais-constituicao-arts-1o-4o`
- Nota: 4.5 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. Texto rigorosamente fiel à redação literal dos arts. 1º a 4º da Carta de 1988.
- **Lacunas**: Apresenta extensão textual de 1276 palavras, situando-se abaixo da régua de referência usual (1815 a 3993 palavras). Falta enriquecimento com os desdobramentos jurisprudenciais paradigmáticos do STF:
  1. A dignidade da pessoa humana como vetor interpretativo absoluto e a vedação de retrocesso social no Estado Democrático de Direito;
  2. A teoria dos freios e contrapesos (*checks and balances*) no art. 2º e os limites da atuação do Judiciário na garantia de direitos fundamentais em face da discricionariedade do Executivo (mínimo existencial vs. reserva do possível);
  3. A aplicação do princípio da prevalência dos direitos humanos e a submissão do Brasil à jurisdição do Tribunal Penal Internacional (art. 5º, § 4º da CF inserido pela EC 45/2004).
- **Didática**: Os mnemônicos apresentados são úteis, mas a diferenciação entre fundamentos e objetivos necessita de maior reforço cognitivo para blindar o candidato contra pegadinhas de bancas.
- **Como eu explicaria**: Estruturaria o Título I no quadro sintético de "Identidade vs. Missão":
  - *Art. 1º - O que o Brasil É (Fundamentos = Estacas do Prédio)*: Substantivos abstratos que definem a essência do Estado Democrático:
    - **SO-CI-DI-VA-PLU**: **So**berania, **Ci**dadania, **Di**gnidade da pessoa humana, **Va**lores sociais do trabalho e da livre iniciativa, **Plu**ralismo político.
    - *Pegadinha fatal*: Não confunda **Pluralismo Político** (fundamento amplo: diversidade de ideias, crenças e filosofias) com **Pluripartidarismo** (regra partidária tratada no art. 17).
  - *Art. 3º - Para onde o Brasil VAI (Objetivos Fundamentais = Plano de Voo)*: Verbos de ação no infinitivo:
    - **CON-GA-ERRA-PRO**:
      - **Con**struir uma sociedade livre, justa e solidária;
      - **Ga**rantir o desenvolvimento nacional;
      - **Erra**dicar a pobreza e a marginalização e **Reduzir** as desigualdades sociais e regionais;
      - **Pro**mover o bem de todos, sem preconceitos de origem, raça, sexo, cor, idade e quaisquer outras formas de discriminação.
    - *Pegadinha de banca*: A banca adora escrever "erradicar as desigualdades". O texto constitucional diz: **erradicar a pobreza** e **reduzir as desigualdades**!
  - *Art. 4º - Como o Brasil se relaciona com o mundo (Relações Internacionais)*: Mnemônico fraseológico:
    - *"Ainda Não Comprei O Pão Sozinho, De Repente Resolvi Pedir Ajuda"*:
      - **A**utodeterminação dos povos (III)
      - **N**ão-intervenção (IV)
      - **C**ooperação entre os povos para o progresso da humanidade (IX)
      - **I**gualdade entre os Estados (V)
      - **P**revalência dos direitos humanos (II)
      - **S**olução pacífica dos conflitos (VII)
      - **D**efesa da paz (VI)
      - **R**epúdio ao terrorismo e ao racismo (VIII)
      - **I**ndependência nacional (I)
      - **A**silo político (X - e não asilo diplomático nem refúgio!).
    - Parágrafo único: Comunidade latino-americana de nações (integração econômica, política, social e cultural da América Latina).
  - Referências: CF/88, arts. 1º a 4º; STF ADI 4277/DF (Dignidade humana e liberdade); Inocêncio Mártires Coelho e Mendes (*Direito Constitucional*).
- **Forma**: Boa, mas necessita de ampliação de seções temáticas e maior densidade analítica.
- **Fixação**: 3 questões (tec_3841220, tec_3625986, tec_4013820), gabaritos D, C e A comentados adequadamente.
- **Sugestão de ação**: AJUSTES PONTUAIS (complementar com jurisprudência do STF sobre dignidade da pessoa humana e freios e contrapesos para elevar a contagem de palavras para 2000+).

---
"""

ACHADOS_T1 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direito-constitucional-conceito-objeto-sentidos-constituicao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a contraposição entre Ferdinand Lassalle e Konrad Hesse como Duelo Dialético em Dois Rounds (folha de papel x forca normativa com vontade de constituicao) e chave LA-SO SCH-PO KEL-JU TEI-CUL",
        "fonte": "Konrad Hesse (A Forca Normativa da Constituicao) e Ferdinand Lassalle (O que e uma Constituicao?)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/constituicao-conceito-estrutura-elementos-classificacoes",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar os cinco elementos das constituicoes de Jose Afonso da Silva pelo mnemonico O-LI-SO-ES-AP e destacar a trilogia da irrelevancia juridica do preambulo no STF",
        "fonte": "STF ADI 2076/AC e Jose Afonso da Silva (Curso de Direito Constitucional Positivo)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/classificacao-constituicoes-conteudo-extensao-funcao-ideologia",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar a classificacao ontologica de Loewenstein pela metafora da roupa sob medida (normativa terno de alfaiate, nominal roupa de adolescente, semantica fantasia de carnaval) e o mnemonico PEDRA FORMOSA para a CF88",
        "fonte": "Karl Loewenstein (Teoria de la Constitucion)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/aplicabilidade-normas-constitucionais-hierarquia-normas",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a triplice classificacao de eficacia de Jose Afonso da Silva pela Arvore de Duas Perguntas (O Teste do Pode Agora?) e o sanduiche normativo dos tratados de direitos humanos pos-RE 466.343",
        "fonte": "STF RE 466.343/SP, Sumula Vinculante 25 e Jose Afonso da Silva"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/poder-constituinte-originario-derivado-difuso-mutacao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar os limites do poder constituinte reformador pelas tres travas de seguranca (circunstanciais SID, procedimentais sem sancao/veto e materiais VO-SE-FO-DI) e mutacao constitucional com a ADI 4277",
        "fonte": "CF/88 art. 60 e STF ADI 4277/DF"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/direito-constitucional-intertemporal-historico-constituicoes",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar o historico das sete constituicoes brasileiras pela alternancia do pendulo democratico e a tese do STF de inexistencia de inconstitucionalidade superveniente (pura revogacao por nao recepcao)",
        "fonte": "STF ADI 2/DF e CF/88 ADCT"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/principios-fundamentais-constituicao-arts-1o-4o",
        "tipo": "LACUNA",
        "prioridade": "MEDIA",
        "resumo": "Extensao textual com 1276 palavras abaixo da regua de referencia (1815-3993); falta aprofundar jurisprudencia do STF sobre dignidade humana, freios e contrapesos e TPI",
        "fonte": "CF/88 arts. 1o a 4o, art. 5o par. 4o e STF ADI 4277/DF"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/principios-fundamentais-constituicao-arts-1o-4o",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "MEDIA",
        "resumo": "Sintetizar o Titulo I na oposicao Identidade (Fundamentos substantivos SO-CI-DI-VA-PLU) versus Missao (Objetivos verbos CON-GA-ERRA-PRO) e mnemonico fraseologico para as relacoes internacionais",
        "fonte": "CF/88 Título I e jurisprudência do STF"
    }
]

if __name__ == "__main__":
    append_report_block(HEADER_AND_THEME1, mode="w")
    append_achados(ACHADOS_T1)
    print("Tema 1 gravado com sucesso no relatorio e achados.csv.")
