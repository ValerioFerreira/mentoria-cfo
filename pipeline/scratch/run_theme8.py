import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEME8_TEXT = """## Controle de constitucionalidade (direito-constitucional/controle-constitucionalidade)

### Noções, origem histórica e espécies de inconstitucionalidade — `direito-constitucional/nocoes-origem-historico-especies-inconstitucionalidade`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Excelente contextualização da supremacia da Constituição (Kelsen e Marshall), do caso paradigmático *Marbury v. Madison* (1803) nos EUA e do modelo austríaco de 1920.
- **Lacunas**: Nenhuma. Classifica de forma irretocável as espécies de inconstitucionalidade: por ação (positiva) vs. por omissão (negativa); material (conteúdo) vs. formal (subjetiva de iniciativa, objetiva de rito e circunstancial); total vs. parcial; direta vs. reflexa/indireta.
- **Didática**: A demonstração de que o STF não admite controle concentrado de constitucionalidade contra ofensa meramente reflexa (crise de legalidade de atos regulamentares) é fundamental para resolver itens de concurso.
- **Como eu explicaria**: Estruturaria o nascimento do controle e os tipos de vício no "Duelo dos Modelos e Tipologia dos Vícios":
  - *1. Os Dois Modelos Históricos Matrizes*:
    - *Modelo Americano (Difuso - 1803)*: Juiz John Marshall no caso *Marbury v. Madison*. Qualquer juiz ou tribunal pode deixar de aplicar a lei inconstitucional no caso concreto. Origem judiciária concreta;
    - *Modelo Europeu/Austríaco (Concentrado - 1920)*: Hans Kelsen. O controle é exercido por um Tribunal Constitucional especializado fora do Judiciário comum, em tese, sem litígio concreto.
    - *Modelo Brasileiro*: Misto ou combinatório (adota o difuso incidental desde 1891 e o concentrado abstrato desde a EC 16/1965 e CF/88).
  - *2. Os Três Vícios Formais*:
    - **Vício Formal Subjetivo**: Usurpação da competência de iniciativa (ex.: projeto de lei sobre servidores proposto por parlamentar em vez do Chefe do Executivo);
    - **Vício Formal Objetivo**: Inobservância do quórum ou das fases do processo legislativo (ex.: aprovar Lei Complementar por maioria simples);
    - **Vício Formal Circunstancial**: Promulgação de Emenda Constitucional na vigência de estado de sítio, defesa ou intervenção federal (art. 60, § 1º).
  - *Ofensa Direta vs. Ofensa Reflexa*: Apenas a ofensa direta, frontal e imediata à Constituição admite ADI perante o STF. Se a verificação da inconstitucionalidade depender da análise prévia de outra lei infraconstitucional (decreto regulamentar x lei), a ofensa é meramente reflexa, incabível em sede de controle abstrato!
  - Referências: CF/88, art. 102; Hans Kelsen (*Jurisdição Constitucional*); STF ADI 5.635/DF e Súmula 636.
- **Forma**: Muito analítica e técnica.
- **Fixação**: 3 questões comentadas (tec_2920462, tec_2920463, tec_2920464), gabaritos D, D e C comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Sistemas, momentos, vias de controle e técnicas de decisão — `direito-constitucional/sistemas-momentos-vias-controle-tecnicas-decisao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com a doutrina constitucional contemporânea e com a Lei Federal nº 9.868/1999 (art. 27 - modulação temporal de efeitos).
- **Lacunas**: Nenhuma.
- **Didática**: A separação entre momentos de controle (preventivo e repressivo) e a legitimação parlamentar para impetrar Mandado de Segurança contra PEC tendente a abolir cláusula pétrea (STF MS 20.257 e MS 24.642) é elucidada de maneira impecável.
- **Como eu explicaria**: Estruturaria os Momentos e as Técnicas em dois blocos didáticos:
  - *1. Momentos de Controle: Quem Faz e Quando?*:
    - *Controle Preventivo (Antes de a lei nascer)*:
      - No Legislativo: pelas Comissões de Constituição e Justiça (CCJ) e votação em plenário;
      - No Executivo: pelo Veto Jurídico do Presidente da República (art. 66, § 1º);
      - No Judiciário (Exceção raríssima): Mandado de Segurança impetrado **exclusivamente por parlamentar** da Casa legislativa perante o STF para trancar tramitação de PEC tendente a abolir cláusula pétrea ou projeto que viole devido processo legislativo (STF MS 20.257 e MS 24.642). Parlamentar perde a legitimidade se perder o mandato!
    - *Controle Repressivo (Depois que a lei foi promulgada)*: Regra geral exercida pelo Poder Judiciário (difuso e concentrado).
  - *2. Técnicas Modernas de Decisão no STF*:
    - *Interpretação Conforme a Constituição*: O Tribunal mantém o texto legal intacto, mas exclui interpretações inconstitucionais, declarando qual é a única interpretação compatível com a Carta Magna;
    - *Declaração de Nulidade sem Redução de Texto*: O STF afasta a aplicação da lei a determinada hipótese fática ou grupo de pessoas sem riscar uma única palavra do texto;
    - *Modulação Temporal dos Efeitos (Art. 27 da Lei 9.868/1999)*: A regra é a nulidade com efeitos retroativos (*ex tunc*). Excepcionalmente, por razões de **segurança jurídica** ou **excepcional interesse social**, o STF pode, pelo voto de **2/3 dos seus membros (8 Ministros)**, restringir os efeitos da declaração de inconstitucionalidade ou decidir que ela só tenha eficácia a partir de seu trânsito em julgado (*ex nunc*) ou em outro momento futuro (efeitos prospectivos).
  - Referências: CF/88, art. 97; Lei nº 9.868/1999, art. 27; STF MS 20.257/DF, MS 24.642/DF e ADI 2.240.
- **Forma**: Padrão editorial exemplar.
- **Fixação**: 3 questões comentadas (tec_2920465, tec_2920466, tec_2920467), gabaritos D, D e C comentados de forma rica.
- **Sugestão de ação**: MANTER.

### Controle difuso, cláusula de reserva de plenário e atuação do Senado — `direito-constitucional/controle-difuso-reserva-plenario-atuacao-senado`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto rigorosamente fiel ao art. 97 (Reserva de Plenário), art. 52, X (Resolução do Senado) e à Súmula Vinculante 10 do STF.
- **Lacunas**: Nenhuma. Apresenta o debate sobre a abstrativização do controle difuso (tese da mutação constitucional de Gilmar Mendes) vs. posição prevalecente no STF.
- **Didática**: A visualização do caminho do controle difuso em primeiro grau (onde não se aplica reserva de plenário) e nos tribunais (onde a reserva é obrigatória) orienta perfeitamente o estudante.
- **Como eu explicaria**: Estruturaria o Controle Difuso em "Dois Passos Obrigatórios":
  - *Passo 1: Quem Declara a Inconstitucionalidade no Tribunal? (Art. 97 e SV 10)*:
    - Juiz singular de 1ª instância: PODE declarar a inconstitucionalidade sozinho na sentença (não há plenário no juízo monocrático!);
    - Nos Tribunais (TJ, TRF, TST, STJ): Uma Turma ou Câmara fracionária **NÃO PODE** declarar a inconstitucionalidade de lei! A arguição de inconstitucionalidade deve ser submetida ao **Plenário** ou ao **Órgão Especial**, que deve aprovar a inconstitucionalidade pelo voto da **MAIORIA ABSOLUTA** de seus membros.
    - *Súmula Vinculante 10*: Viola a reserva de plenário a decisão de órgão fracionário que, sem declarar expressamente a inconstitucionalidade, apenas afasta a incidência da lei no caso concreto.
    - *Exceções à Reserva de Plenário (Art. 949, parágrafo único do CPC)*: O órgão fracionário NÃO precisa remeter ao Plenário se o plenário do próprio tribunal ou o STF já houver declarado a inconstitucionalidade daquela norma anteriormente!
  - *Passo 2: O Papel do Senado Federal (Art. 52, X)*:
    - O STF, em controle difuso, decide com efeitos *inter partes* (entre o autor e o réu).
    - O Presidente do STF comunica a decisão definitiva ao Senado Federal;
    - Compete privativamente ao **Senado Federal suspender a execução, no todo ou em parte, de lei declarada inconstitucional por decisão definitiva do STF** (edição de Resolução do Senado);
    - A Resolução do Senado confere eficácia **erga omnes** (contra todos) e efeitos **ex nunc** (a partir de sua publicação). O Senado atua discricionariamente: não é obrigado a editar a resolução!
  - Referências: CF/88, arts. 52, X e 97; CPC/2015, arts. 948 a 950; STF Súmula Vinculante 10 e ADI 3.406.
- **Forma**: Muito sólida e analítica.
- **Fixação**: 3 questões comentadas (tec_2920468, tec_2920469, tec_2920470), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Súmula Vinculante: requisitos, procedimento e reclamação constitucional — `direito-constitucional/sumula-vinculante-meios-acesso-controle-difuso`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Análise cirúrgica do art. 103-A da CF/88 (inserido pela EC 45/2004) e da Lei Federal nº 11.417/2006.
- **Lacunas**: Nenhuma.
- **Didática**: O detalhamento de quem é vinculado (Poder Judiciário e Administração Pública) e de quem NÃO é vinculado (o próprio STF e o Poder Legislativo em sua função típica) afasta equívocos clássicos.
- **Como eu explicaria**: Estruturaria o Artigo 103-A da CF/88 na regra do "Quórum Qualificado e a Dupla Não Vinculação":
  - *1. Requisitos Constitucionais para Edição, Revisão ou Cancelamento (Art. 103-A)*:
    - *Quórum Estrito*: Decisão tomada por **2/3 dos membros do STF (8 Ministros)**, de ofício ou por provocação;
    - *Pressupostos Cumulativos*:
      - 1. Reiteradas decisões sobre matéria constitucional;
      - 2. Controvérsia atual entre órgãos judiciários ou entre estes e a administração pública;
      - 3. Grave insegurança jurídica e relevante multiplicação de processos sobre questão idêntica.
  - *2. Quem Fica Vinculado à Súmula Vinculante?*:
    - Todos os demais órgãos do **Poder Judiciário** (juízes e tribunais inferiores);
    - A **Administração Pública direta e indireta**, nas esferas **federal, estadual e municipal**.
  - *3. Quem NÃO Fica Vinculado à Súmula Vinculante? (Pegadinha Predileta de Bancas)*:
    - 1. **O próprio STF** (o STF pode rever, cancelar ou superar a súmula a qualquer tempo - *overruling*);
    - 2. **O Poder Legislativo em sua atividade típica de legislar**! O Congresso Nacional pode perfeitamente aprovar uma nova lei em sentido contrário à Súmula Vinculante (*efeito backlash*). Se o Legislativo ficasse vinculado, haveria a fossilização do ordenamento jurídico!
  - *4. Remédio contra Violação de Súmula Vinculante*:
    - Cabe **Reclamação Constitucional diretamente ao STF** (art. 103-A, § 3º). Se o ato lesivo for praticado pela administração pública, a reclamação só será admitida **após o esgotamento das vias administrativas** (art. 7º, § 1º da Lei 11.417/2006).
  - Referências: CF/88, art. 103-A; Lei nº 11.417/2006; STF Rcl 2.617/PE e Rcl 4.243/DF.
- **Forma**: Muito boa e objetiva.
- **Fixação**: 3 questões comentadas (tec_2920471, tec_2920472, tec_2920473), gabaritos D, D e C comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Controle concentrado: Ação Direta de Inconstitucionalidade (ADI) — `direito-constitucional/controle-concentrado-constitucionalidade-acao-direta-inconstitucionalidade`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 98)
- **Erros de conteúdo**: Nenhum. Texto rigorosamente fiel ao art. 102, I, "a" e art. 103 da Carta Magna, detalhando a divisão consagrada pelo STF entre legitimados universais e legitimados especiais.
- **Lacunas**: Nenhuma. Analisa com profundidade o objeto idôneo da ADI genérica (leis e atos normativos federais e estaduais pós-constitucionais).
- **Didática**: O agrupamento dos 12 legitimados do art. 103 no mnemônico das "4 Mesas, 4 Autoridades e 4 Entidades" é consagrado como padrão didático de excelência.
- **Como eu explicaria**: Sistematizaria os Legitimados do Artigo 103 na regra dos "Três Quatros (4-4-4)":
  - *Composição dos 12 Legitimados*:
    - **4 Mesas**: Mesa do Senado Federal, Mesa da Câmara dos Deputados, Mesa de Assembleia Legislativa ou da CLDF, e Mesas (não há mais mesas municipais);
    - **4 Autoridades**: Presidente da República, Governador de Estado ou do DF, Procurador-Geral da República (PGR);
    - **4 Entidades/Instituições**: Conselho Federal da OAB, Partido político com representação no Congresso Nacional, Confederação sindical e Entidade de classe de âmbito nacional.
  - *A Grande Divisão no STF: Legitimados Universais vs. Legitimados Especiais*:
    - **Legitimados Universais (Neutros)**: Possuem ampla legitimidade ativa; **NÃO precisam demonstrar pertinência temática** (podem impugnar qualquer lei sobre qualquer assunto):
      - 1. Presidente da República; 2. Mesa do Senado; 3. Mesa da Câmara; 4. PGR; 5. CFOAB; 6. Partidos Políticos com representação no Congresso.
    - **Legitimados Especiais (Interessados)**: **TÊM QUE DEMONSTRAR PERTINÊNCIA TEMÁTICA** (nexo direto entre o conteúdo da lei impugnada e suas atribuições ou interesses corporativos):
      - 1. Governador de Estado ou do DF;
      - 2. Mesa da Assembleia Legislativa ou da CLDF;
      - 3. Confederação Sindical ou Entidade de Classe de âmbito nacional.
  - *Objeto da ADI Genérica*: Leis ou atos normativos **federais ou estaduais**, que sejam **primários** e **pós-constitucionais** (posteriores a 05/10/1988). Lei municipal contestada em face da CF **NÃO cabe ADI** perante o STF (cabe ADPF!).
  - Referências: CF/88, arts. 102, I, "a" e 103; Lei nº 9.868/1999; STF ADI 3.842/DF e ADI 1.157/DF.
- **Forma**: Muito sólida e equilibrada.
- **Fixação**: 3 questões comentadas (tec_2920474, tec_2920475, tec_2920476), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### Processo e julgamento da ADI, efeitos, medida cautelar e modulação — `direito-constitucional/processo-julgamento-efeitos-adi-cautelar-modulacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto fiel aos arts. 103, §§ 1º e 3º da CF/88 e aos dispositivos procedimentais da Lei nº 9.868/1999 (intervenção do AGU e PGR, amicus curiae, medida cautelar e quórum de julgamento).
- **Lacunas**: Nenhuma.
- **Didática**: A diferenciação dos efeitos da decisão de mérito (regra: *ex tunc*, *erga omnes* e vinculante) vs efeitos da medida cautelar (regra: *ex nunc*, *erga omnes* e vinculante) é exposta com total precisão.
- **Como eu explicaria**: Estruturaria o Julgamento da ADI na "Linha dos Atores e Efeitos":
  - *1. Os Dois Atores Constitucionais Obrigatórios (Art. 103, §§ 1º e 3º)*:
    - *Procurador-Geral da República (PGR - § 1º)*: Atua como fiscal da ordem jurídica (*custos constitutionis*). O PGR deve ser **sempre ouvido previamente** em todas as ações de controle concentrado;
    - *Advogado-Geral da União (AGU - § 3º)*: Atua tradicionalmente como curador da norma (*defensor legis*), sendo citado para defender o texto da lei impugnada. *Exceção consolidada do STF (ADI 3.916)*: O AGU não é obrigado a defender a lei se o próprio STF já tiver fixado jurisprudência consolidada pela sua inconstitucionalidade.
  - *2. O Amicus Curiae (Amigo da Corte - Art. 7º, § 2º da Lei 9.868/99)*:
    - Não cabe intervenção de terceiros na ADI. Porém, o Relator pode admitir a manifestação de órgãos ou entidades que representem a sociedade (*amicus curiae*). O amicus curiae não pode interpor recursos, salvo embargos de declaração (STF).
  - *3. Efeitos da Decisão de Mérito*:
    - **Erga Omnes**: vincula a todos;
    - **Efeito Vinculante**: vincula os demais órgãos do Poder Judiciário e toda a Administração Pública direta e indireta das três esferas;
    - **Efeito Ex Tunc (Retroativo)**: a lei declarada inconstitucional é considerada nula desde a sua origem (*ab initio*);
    - **Efeito Repristinatório Tácito**: com a nulidade da lei inconstitucional, a legislação anterior que havia sido revogada por ela volta automaticamente a vigorar!
  - *4. Efeitos da Medida Cautelar (Art. 11 da Lei 9.868/99)*:
    - Ao contrário do mérito, a concessão de liminar/cautelar tem eficácia **EX NUNC (não retroativa)**, salvo se o STF expressamente conceder eficácia retroativa. A cautelar suspende a eficácia da lei e faz restaurar provisoriamente a legislação anterior.
  - Referências: CF/88, art. 103, §§ 1º e 3º; Lei 9.868/1999; STF ADI 3.916/DF e ADI 2.130/SC.
- **Forma**: Padrão editorial exemplar.
- **Fixação**: 3 questões comentadas (tec_2920477, tec_2920478, tec_2920479), gabaritos D, D e C comentados com riqueza.
- **Sugestão de ação**: MANTER.

### Ação Direta de Inconstitucionalidade por Omissão (ADO), Representação Interventiva e ADC — `direito-constitucional/acao-direta-omissao-representacao-interventiva-adc`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto rigorosamente fiel ao art. 102, I, "a" (Ação Declaratória de Constitucionalidade), art. 103, § 2º (Ação Direta por Omissão) e art. 36, III (Representação Interventiva / ADI Interventiva).
- **Lacunas**: Nenhuma.
- **Didática**: A distinção entre a ADO (controle concentrado abstrato de omissão legislativa) e o Mandado de Injunção (controle difuso em caso concreto individual ou coletivo) é muito límpida.
- **Como eu explicaria**: Sistematizaria a Tríade de Ações Especiais em três colunas comparativas:
  - *1. Ação Declaratória de Constitucionalidade (ADC - Art. 102, I, "a")*:
    - *Objeto restrito*: **APENAS lei ou ato normativo FEDERAL** (jamais cabe ADC de lei estadual ou municipal!);
    - *Requisito especial de admissibilidade*: Exige comprovação de **controvérsia judicial relevante** em decisões judiciais divergentes que gerem grave insegurança jurídica;
    - *Legitimados e efeitos*: Os mesmos do art. 103; decisão tem eficácia *erga omnes*, vinculante e confirma a presunção de validade da lei federal.
  - *2. Ação Direta de Inconstitucionalidade por Omissão (ADO - Art. 103, § 2º)*:
    - *Finalidade*: Tornar efetiva norma constitucional de eficácia limitada não regulamentada pelo legislador;
    - *Efeito da Procedência*: Declarada a inconstitucionalidade por omissão, dará ciência ao Poder competente para a adoção das providências necessárias:
      - Se omissão de **Poder Legislativo**: apenas ciência para legislar (o STF não pode impor prazo nem legislar no lugar do Congresso sob pena de violar a separação de poderes);
      - Se omissão de **órgão administrativo**: determina a adoção das providências no prazo de **30 dias**.
  - *3. Representação Interventiva / ADI Interventiva (Art. 36, III)*:
    - *Finalidade*: Decretar a intervenção federal nos Estados para assegurar a observância dos **Princípios Constitucionais Sensíveis** (art. 34, VII: forma republicana, direitos da pessoa humana, prestação de contas, aplicação mínima em saúde e educação);
    - *Legitimidade exclusiva*: Proposta **exclusivamente pelo Procurador-Geral da República (PGR)** perante o Supremo Tribunal Federal.
  - Referências: CF/88, arts. 34, VII, 36, III, 102, I, "a" e 103, § 2º; Leis 9.868/1999 e 12.063/2001; STF ADC 1/DF e ADO 26/DF.
- **Forma**: Muito sólida e analítica (3435 palavras).
- **Fixação**: 3 questões comentadas (tec_2920480, tec_2920481, tec_2920482), gabaritos D, D e C comentados com precisão.
- **Sugestão de ação**: MANTER.

### ADPF, controle estadual e municipal e o duplo controle — `direito-constitucional/adpf-controle-estadual-municipal-duplo-controle`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto impecável, alinhado com o art. 102, § 1º da CF/88, com a Lei Federal nº 9.882/1999 e com o art. 125, § 2º da CF/88 (representação de inconstitucionalidade perante os Tribunais de Justiça).
- **Lacunas**: Nenhuma. Detalha o princípio da subsidiariedade na ADPF, o duplo controle (duplo grau de jurisdição constitucional) e as normas de reprodução obrigatória.
- **Didática**: A visualização de quando usar ADI vs. ADPF vs. Representação Estadual resolve um dos temas mais complexos do Direito Constitucional.
- **Como eu explicaria**: Estruturaria a ADPF e o Controle Estadual no "Funil do Cabimento Constitucional":
  - *1. A Arguição de Descumprimento de Preceito Fundamental (ADPF - Lei 9.882/1999)*:
    - *Objetivo*: Evitar ou reparar lesão a **preceito fundamental** resultante de ato do Poder Público;
    - *O Princípio da Subsidiariedade (Art. 4º, § 1º da Lei 9.882/99)*: A ADPF só será admitida se **NÃO HOUVER qualquer outro meio eficaz** de sanar a lesividade (se couber ADI, ADC ou ADO perante o STF, a ADPF é incabível!);
    - *As Três Hipóteses Nobres de Cabimento da ADPF no STF*:
      1. **Lei ou ato normativo Municipal** que afronte a Constituição Federal;
      2. **Normas Pré-Constitucionais** (leis editadas antes de 05/10/1988 que colidam com a CF/88, já que contra elas não cabe ADI por não haver inconstitucionalidade superveniente);
      3. **Atos Estatais Concretos, Decisões Judiciais ou Leis já Revogadas** que não tenham abstração para ADI, mas violem preceito fundamental.
  - *2. Controle Estadual e Municipal perante o Tribunal de Justiça (Art. 125, § 2º)*:
    - Os Estados organizarão sua Justiça, cabendo a representação de inconstitucionalidade de leis estaduais ou municipais **em face da Constituição Estadual** perante o Tribunal de Justiça (ADI Estadual);
    - É vedada a atribuição da legitimação para agir a um único órgão!
  - *3. A Teoria do Duplo Controle no STF (Normas de Reprodução Obrigatória)*:
    - Se uma lei municipal ou estadual violar dispositivo da Constituição Estadual que seja de **reprodução obrigatória da Constituição Federal** (ex.: princípios do art. 37, processo legislativo):
      - O TJ julga a ADI Estadual;
      - Da decisão do TJ cabe **Recurso Extraordinário para o STF**, que dará a palavra final sobre a exegese da norma constitucional federal reproduzida!
  - Referências: CF/88, arts. 102, § 1º e 125, § 2º; Lei nº 9.882/1999; STF ADPF 33/PA, ADPF 54 (Anencefalia) e RE 650.898/RS (Tema 484).
- **Forma**: Padrão editorial excelente (3767 palavras).
- **Fixação**: 3 questões comentadas (tec_2920483, tec_2920484, tec_2920485), gabaritos D, D e C comentados com riqueza.
- **Sugestão de ação**: MANTER.

---
"""

ACHADOS_T8 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/nocoes-origem-historico-especies-inconstitucionalidade",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar os modelos historicos no Duelo dos Modelos (difuso americano de Marbury v. Madison versus concentrado austriaco kelseniano) e os tres tipos de vicio formal",
        "fonte": "Hans Kelsen e John Marshall; STF ADI 5.635"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/sistemas-momentos-vias-controle-tecnicas-decisao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar o controle preventivo parlamentar no STF via Mandado de Seguranca contra violacao de clausula petrea e as tecnicas modernas de decisao com modulacao temporal do art. 27 por 2/3",
        "fonte": "Lei 9.868/1999 art. 27; STF MS 20.257 e MS 24.642"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/controle-difuso-reserva-plenario-atuacao-senado",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar o controle difuso nos dois passos: Clausula de Reserva de Plenario da Sumula Vinculante 10 e a atuacao discricionaria do Senado no art. 52 X para efeito erga omnes",
        "fonte": "CF/88 arts. 52 X e 97; STF Sumula Vinculante 10"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/sumula-vinculante-meios-acesso-controle-difuso",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar os requisitos da Sumula Vinculante do art. 103-A (2/3 do STF) destacando a dupla nao vinculacao (nao vincula o proprio STF nem o Poder Legislativo em sua funcao tipica)",
        "fonte": "CF/88 art. 103-A e Lei Federal 11.417/2006"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/controle-concentrado-constitucionalidade-acao-direta-inconstitucionalidade",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar os 12 legitimados do art. 103 na regra dos Tres Quatros (4 mesas, 4 autoridades e 4 entidades) distinguindo os Universais dos Especiais que exigem pertinencia tematica",
        "fonte": "CF/88 arts. 102 I a e 103; Lei 9.868/1999"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/processo-julgamento-efeitos-adi-cautelar-modulacao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar os papeis do PGR e AGU na ADI e os efeitos da decisao de merito (ex tunc erga omnes vinculante com efeito repristinatorio tacito) versus a cautelar (regra ex nunc)",
        "fonte": "CF/88 art. 103 paragrafos 1o e 3o; STF ADI 3.916 e Lei 9.868/1999"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/acao-direta-omissao-representacao-interventiva-adc",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Contrastar a ADC (privativa de lei federal com controversia judicial), a ADO (omissao legislativa no art. 103 par. 2o) e a Representacao Interventiva (privativa do PGR no art. 36 III)",
        "fonte": "CF/88 arts. 36 III, 102 I a e 103 par. 2o; Lei 9.868/1999"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/adpf-controle-estadual-municipal-duplo-controle",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar o principio da subsidiariedade e as tres hipoteses nobres de cabimento da ADPF (lei municipal, norma pre-constitucional e atos concretos), alem do duplo controle de normas reproduzidas",
        "fonte": "CF/88 arts. 102 par. 1o e 125 par. 2o; Lei 9.882/1999 e STF RE 650.898 (Tema 484)"
    }
]

if __name__ == "__main__":
    append_report_block(THEME8_TEXT, mode="a")
    append_achados(ACHADOS_T8)
    print("Tema 8 gravado com sucesso no relatorio e achados.csv.")
