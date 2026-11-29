# Escrita de 26/11/2026: correções do CFO BM (AGENTE-ESCRITA-14)

São 34 itens CORRECAO (32 do CFO BM, mais as duas seções de DA acrescentadas depois), todos reservados para AGENTE-ESCRITA-14. Cada seção passa no `acervo_validar.py` com 0 erros e no `check_citations.py` com 0 artigos inexistentes, e está com status PRONTO_PARA_REVISAO. Cada `.revisao.md` termina com "## Resposta do autor — 2026-11-26 — AGENTE-ESCRITA-14".

Seguindo a seção 7 do briefing, mudei só o que os pareceres pedem. Nenhuma Fixação foi tocada. Nada foi commitado nem gravado no banco. O trabalho foi dividido com dois subagentes (Língua Portuguesa e Direito Constitucional m03), como o briefing permite.

## 1. Estatística (7): parecer antigo do volume m12

Não restava, no texto, nenhuma remissão ao material-base ("página N", "fonte teórica", "apostila", "aula NN"). As `fontes` foram reescritas no formato "Título — onde — consultado em". Conferi os dados de todos os exemplos e exercícios contra o texto-fonte e refiz com números e cenários próprios os que repetiam o material-base.

| Seção | O que foi trocado | Palavras | Avisos restantes |
|---|---|---|---|
| correlacao-linear-pearson | Tabela do exemplo prático (5 alunos, r ≅ 0,943) | 2.963 | Fixação com 3 questões |
| correlacao-parcial-autocorrelacao | [!exemplo] da correlação parcial (rXY,Z ≅ 0,46) e exemplo da mudança de origem (r ≅ 0,967); 2 parágrafos novos (regressões auxiliares; autocorrelação em série horária) | 1.778 | Cobertura 0,55 (os termos que faltam são os números retirados); Fixação |
| regressao-linear-simples-minimos-quadrados-ordinarios | Nada: sem dados coincidentes | 3.012 | — |
| maxima-verossimilhanca-anova-coeficiente-determinacao | [!exemplo] do R², que reproduzia uma questão do material-base (R² = 0,60, F ≅ 27) | 2.837 | Fixação |
| regressao-linear-multipla-formulacao-matricial | Nada: sem dados coincidentes | 1.868 | Fixação |
| analise-variancia-anova-regressao-multipla | Exercício completo da ANOVA (n = 6, R² ≅ 0,867, F ≅ 9,75) | 1.795 | — |
| problema-especificacao-modelos-regressao | Exercício resolvido (frota: termo quadrático omitido, viés para cima) | 1.087 | Tamanho acima da faixa (justificado em `notas`); cobertura 0,51; Fixação |

## 2. Elementos visuais e quadros que faltavam (11)

Só acrescentei tabelas, e uma [!pegadinha] onde faltava quadro. Elas foram montadas com o que o texto aprovado já afirma, e os artigos foram conferidos no texto oficial em cache (CPM, Lei 12.527/2011).

| Seção | Acréscimo | Visuais ou quadros (mín.) |
|---|---|---|
| dc/constituicao-pernambuco-poderes-controle-funcoes-essenciais | Tabela: posse, ausência, substituição, sucessão e vacância no Executivo | 9 visuais (9) |
| dc/constituicao-pernambuco-municipios-administracao-ordem-social | Tabela: hipóteses de intervenção do art. 91 | 3 visuais (3) |
| da/principios-expressos-impessoalidade-moralidade-publicidade-eficiencia | Tabela: graus de sigilo da LAI e prazos | 4 visuais (4) |
| da/controle-legislativo-tribunal-contas | 2 tabelas: sustação de ato × contrato; Cortes de Contas | 5 visuais (5) |
| da/controle-judicial-acoes-protecao | Tabela: súmulas do STF sobre mandado de segurança | 5 visuais (5) |
| da/sistemas-administrativos-intervencao-estatal-desapropriacao-compras | [!pegadinha]: limites da contestação e prazo da urgência | 8 quadros (8) |
| dpm/aplicacao-lei-penal-militar-crimes-militares | 2 tabelas: lei penal no tempo; lei penal no espaço e detração | 6 visuais (6) |
| dpm/crimes-contra-incolumidade-publica | Tabela: caput e §§ 1º a 5º do art. 290 | 3 visuais (3) |
| dpm/crimes-funcionais-contra-administracao-militar | Tabela: arts. 298 a 302 (desacato, desobediência, ingresso) | 4 visuais (4) |
| da/clausulas-exorbitantes-fiscalizacao-garantias | Tabela: exceção do contrato não cumprido (atraso de 2 meses, vedações, concessões) | 6 visuais (6) |
| da/conselho-disciplina-conselho-justificacao | 2 tabelas comparativas (hipóteses do art. 2º; decisões do art. 13), 1 tabela de prazos e 1 esquema mermaid do rito | 6 visuais (6) |

Em controle-legislativo e em aplicacao-lei-penal, a primeira tabela fez a seção passar de mais um múltiplo de 700 palavras e elevou o mínimo. Por isso essas duas receberam uma segunda tabela. Em conselho-disciplina-conselho-justificacao, as tabelas levaram a seção a 4.623 palavras, e com isso a Fixação, que tem 5 questões, ficou uma abaixo da regra (6).

## 3. Língua Portuguesa (8)

- **Faltavam visuais (3)**:
  - regencia-verbal-relacoes-sentido: 1 tabela de verbos com regência variável;
  - regencia-nominal-verbos-uso-frequente: 2 tabelas, com as construções de informar/avisar e com os nomes por preposição;
  - crase-identificacao-usos-restricoes: 1 tabela dos casos proibidos.
- **Nivelamento com remissões (5)**: comunicacao, classes-palavras, conjuncoes, sintaxe e crase-semantica.
  - As frases com "página N", "fonte teórica" e "Aula 00" foram reescritas. Os títulos que citavam página mudaram, e o novo título também foi trocado em `blocos`.
  - Os exemplos que vinham do material-base foram trocados por exemplos próprios.
  - Nas `fontes`, a "Apostila teórica Aula 00 — MentorIA" saiu. Entraram Bechara, Cunha & Cintra, VOLP/ABL, o Decreto 6.583/2008 e o Manual de Redação da Presidência, conforme a seção.
- **Erros corrigidos de passagem**:
  - divisão silábica "ob-rigatório";
  - critério verbo × interjeição;
  - Questão 2 de sintaxe com duas alternativas corretas;
  - "visar ao alvo";
  - "venda a domicílio".
- **Avisos restantes**: Fixação com poucas questões e, em crase-semantica, cobertura 0,58 (explicada em `notas`).

## 4. Direito Constitucional, volume m03 (8)

Em cada seção, a versão ampliada ficou como base e recebeu o que só a curta trazia. Saíram as repetições e o "## Mapa da versão anterior". Cada uma ficou com um único "## Mapa da seção" e um único "### Para fixar" de 10 itens. A abertura, o [!objetivos] e os campos `origem` e `costura` foram mantidos. Os títulos removidos saíram também de `blocos`, nenhum título mantido foi renomeado, e todos os títulos de `blocos` existem no texto. As 8 dão 0 erros e 0 avisos no validador e 0 artigos inexistentes no `check_citations.py`.

### direitos-fundamentais-informacao-seguranca-juridica: 3.270 → 2.725 palavras (ref. 4.590)
- **Incorporado da curta:** art. 5º, XXXII; inciso XXXIII com o [!lei] e o exemplo da candidata; acesso à informação × habeas data, com [!pegadinha]; [!bizu] dos quatro instrumentos; [!atencao] "segurança jurídica não congela a lei"; parágrafo sobre a gratuidade do inciso XXXIV; prazo de 60 dias da Justiça Desportiva e "jurisdição una"; itens do Para fixar.
- **Apagado como repetição:** as 3 partes da versão curta, já cobertas pela ampliada, e o mapa antigo. Os 3 títulos curtos saíram de `blocos`.

### juiz-natural-juri-garantias-penais: 3.089 → 2.328 palavras (ref. 4.400)
- **Incorporado da curta:**
  - incisos XXXVII e LIII, com o [!lei] do LIII;
  - [!pegadinha] da soberania dos veredictos;
  - exemplo da lei mais grave;
  - [!bizu];
  - mandantes, executores e omissos (XLIII) e o XLIV;
  - tabela fiança × graça/anistia × prescrição;
  - "fiança não é prisão" e "graça/anistia não é indulto";
  - citação dos incisos XXXIX e XL.
- **Apagado como repetição:**
  - as 3 partes curtas;
  - 2 mapas antigos;
  - 1 dos 6 parágrafos soltos que estavam depois do último Para fixar, por repetir outro; os outros 5 foram redistribuídos nas partes.
- **Reescrito e unificado:** a frase do XLIII/XLIV foi reescrita porque coincidia com o texto da Constituição. O Mapa da seção passou a juntar o fluxograma antigo e a tabela de 6 linhas.

### penas-crimes-inafiancaveis-individualizacao: 2.611 → 2.501 palavras (ref. 4.030)
- **Incorporado da curta:** aqui as partes curtas tratam de assuntos que a ampliada não repete (pessoalidade, penas proibidas, regimes rigorosos), por isso as 5 partes foram mantidas. Os 8 trechos soltos depois do Para fixar foram levados às partes de extradição e de execução. O fluxograma antigo passou para o Mapa da seção.
- **Apagado como repetição:** o mapa antigo e o parágrafo repetido sobre 30 × 40 anos. Só o mapa antigo saiu de `blocos`.

### processo-justo-prova-prisao: 2.920 → 2.411 palavras (ref. 4.050)
- **Incorporado da curta:** inciso LIV (dimensões formal e material); LV e "participar não é vencer"; LXI a LXIV com o [!lei] do LXI; LVII e trânsito em julgado; linha "Prisão (LXI/LXV)" no mapa.
- **Apagado como repetição:** as 3 partes curtas, mais um exemplo e uma [!pegadinha] que se repetiam e faziam o validador acusar excesso de quadros (11). Os 3 títulos curtos saíram de `blocos`.
- **Outra mudança:** os trechos soltos depois do Para fixar foram redistribuídos. Na abertura, "O capítulo" virou "A seção".

### garantias-preso-gratuidade-protecao-dados: 2.873 → 2.260 palavras (ref. 4.480; piso da faixa 2.240)
- **Incorporado da curta:** exemplo da pensão; [!pegadinha] do LXVII; [!lei] do § 1º e [!atencao] "aplicação imediata não é eficácia plena"; incisos LXII a LXVI, LXXIV, LXXV, LXXVII e LXXVIII; indenização × revisão criminal; linha "Indenização" na tabela; linha "Dispositivos do art. 5º" no mapa.
- **Apagado como repetição:** as 3 partes curtas e a lista repetida de tratados, que foi enxugada. Os 3 títulos curtos saíram de `blocos`.
- **Outra mudança:** os parágrafos fora do lugar no fim da parte de tratados foram realocados.

### habeas-corpus-habeas-data: 2.779 → 2.069 palavras (ref. 3.700)
- **Incorporado da curta:** LXVIII com [!lei]; exemplo do HC preventivo; [!pegadinha] impetrante × paciente; frase do LXXII; exemplo da servidora; linha "Advogado" na comparação final.
- **Apagado como repetição:** as 3 partes curtas e 2 mapas antigos. Os 3 títulos curtos saíram de `blocos`.
- **Outra mudança:** os trechos soltos depois do Para fixar foram redistribuídos. A curta deformava o LXXII ("salvo quando a lei permitir"), e a frase foi reescrita: o processo sigiloso é opção do titular.

### mandado-seguranca-individual-coletivo: 2.287 → 1.928 palavras (ref. 3.230)
- **Incorporado da curta:** a parte "Cabimento e prova pré-constituída" foi mantida, porque só ela define direito líquido e certo e traz o LXIX; dela saíram as frases repetidas. Vieram também o [!lei] do art. 23, a notificação da autoridade, substituição × representação processual, a tabela dos legitimados coletivos e a citação do LXX.
- **Apagado como repetição:** as partes curtas "Prazo, liminar e limites" e "Mandado de segurança coletivo", que também saíram de `blocos`, e o mapa antigo.

### mandado-injuncao-tutela-coletiva: 3.938 → 2.490 palavras (ref. 4.970; piso da faixa 2.485)
- **Incorporado da curta:**
  - tabela comparativa com a coluna de gratuidade;
  - citações de LXXI e LXXIII;
  - o que só a parte duplicada tinha, levado às partes de mandado de injunção, ação popular, ação civil pública e "Como escolher".
- **Acrescentado:** a Súmula 365 do STF e o art. 5º da Lei 7.347/1985.
- **Apagado como repetição:**
  - as duas cópias da parte "Procedimento, efeitos e limites da tutela coletiva", que estava duplicada palavra por palavra;
  - as 3 partes curtas;
  - o mapa antigo.
  
  Os 3 títulos curtos e "Procedimento…" saíram de `blocos`.

A Lei 13.445/2017 (penas) e a Lei 7.347/1985 não estão no cache de normas, por isso o `check_citations.py` não conferiu essas citações.

## Para o revisor

- **Fixações abaixo da quantidade**: a maior parte das seções de Estatística, LP e DPM tem Fixação com menos questões que a regra. Não faziam parte desta rodada.
- **Referências por posição que o validador não acusa**:
  - crase-identificacao-usos-restricoes: "dos capítulos anteriores", na abertura;
  - constituicao-pernambuco-municipios: "ver a seção sobre militares", em Disposições finais.
- **Neutralidade**:
  - sistemas-administrativos: "os itens 10.5 e 10.6 do edital";
  - comunicacao (LP): "Fique atento à banca do seu concurso";
  - Estatística: rótulos "Questão (Banca Examinadora Militar - Inédita)" nos [!resolvido].
- **Restos do material de origem em LP**, que recomendo cortar:
  - parágrafos soltos antes do "## Mapa da seção" em regencia-verbal e regencia-nominal;
  - "Em questão 08", "Cutty Sark" etc. em crase-identificacao;
  - a lista "Exemplos Práticos de Sintaxe e Termos Médicos em Textos" em sintaxe.
- **Questões "(Adaptada)" em LP**: nas 5 seções de nivelamento, as Questões marcadas assim podem ter vindo do material de origem. O subagente não conseguiu ler a fonte para conferir.
- **Campo `edital` vazio**: comunicacao e sintaxe (LP).
- **Objetivo longo**: o de sistemas-administrativos tem 166 caracteres, e o aviso já existia antes desta rodada.
