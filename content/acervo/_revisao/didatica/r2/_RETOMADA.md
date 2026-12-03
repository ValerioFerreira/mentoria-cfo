# Auditoria didática, rodada 2 — estado e retomada

Fonte única de estado. Quem retomar lê este arquivo inteiro e o briefing
`pipeline/briefs/acervo-auditoria-didatica-r2-continuacao.md`. Nada depende da conversa anterior.

## Ponto exato de parada (03/12/2026, 00:35) — FASE B CONCLUÍDA
- **821 de 821 seções auditadas e juntadas (100%)**; 4.167 linhas em `achados.csv` (719 ERRO, 619 DUVIDA,
  831 LACUNA, 588 FIXACAO, 553 FORMA, 506 DIDATICA, 351 COMO_EU_EXPLICARIA). ERRO por disciplina: direito-administrativo
  120, biologia 117, direito-constitucional 116, lingua-portuguesa 102, estatistica 91, quimica 56, lingua-espanhola 29,
  direito-penal-militar 28, informatica 25, legislacoes-pe 12, fisica 11, matematica 7, lingua-inglesa 5. Prioridade dos
  ERRO: ALTA 344, MEDIA 294, BAIXA 81.
- Conferidor com `--links`: **ACEITO em 12 matérias**; `lingua-inglesa` fica RECUSADO só por 28 erros de link
  ("link quebrado (000)" em learnenglish.britishcouncil.org, que o WebFetch abre, e "importância ALTA sem link que abra" em
  `perfect-continuous` e `verbos-modais`): o curl do conferidor não alcança o host nesta máquina; reconferir em outra rede.
- Nenhum agente aberto; `_partes/` só tem `juntadas/`; nenhum agendamento ativo. Cota: semana em 65% (renova 08/12 07:00).
- O último commit é `9ead8a3` (30/11); o trabalho de 01 a 03/12 ainda **não** foi commitado (≈ 66 arquivos, todos em `r2/`).
- **Próximo passo: Fase C** (abaixo). Cuidados: a leitura de lei em Direito Penal Militar e Legislações de PE foi por
  resumo do WebFetch; as provas de Espanhol vêm de fontes secundárias (RAE e DLE deram 403); nada foi corrigido no acervo.

## Pedido do dono (29/11/2026)
Verificar o que o agente externo fez e concluir o restante; poucos agentes em paralelo; documentação em dia e progresso
salvo; retomar sozinho quando o limite de 5 horas renovar; ao faltar cerca de 2% da cota semanal, documentar, salvar e
commitar tudo para outra sessão continuar daqui.

## Como retomar (passo a passo)
1. `pipeline/.venv/Scripts/python pipeline/acervo_auditoria_lotes.py --status` (com `PYTHONIOENCODING=utf-8`).
2. Para cada lote: `... acervo_auditoria_lotes.py --pendentes biologia -n 12` → abrir um agente `general-purpose` com o
   prompt-modelo abaixo (no máximo 3, preferência 2; dar listas de seções disjuntas quando houver dois na mesma matéria:
   o segundo recebe os itens 13 a 24 de `-n 24`).
3. Quando o agente terminar: `... acervo_auditoria_lotes.py --juntar biologia__01` (só lote terminado) e
   `... acervo_auditoria_check.py content/acervo/_revisao/didatica/r2 --disciplina biologia --links`.
4. Anotar aqui (tabela "Agentes" e "Ponto exato de parada").
5. Retomada automática dentro de uma sessão: `CronCreate` de hora em hora (apagar ao terminar). Ver a cota com
   `get_usage` antes de abrir agentes. Custo medido: cerca de 25 a 40 mil tokens de agente por seção; um lote de 11 ou 12
   seções gasta perto de 1 ponto da cota semanal e leva de 10 a 20 minutos.

### Prompt-modelo do auditor
> Projeto: C:\Users\Administrador\Documents\Projetos\CFO-BM. Você é o AUDITOR (Papel B) da rodada 2 da auditoria
> didática: só analisa e escreve o relatório; nunca edita o material. Leia uma vez e siga:
> pipeline/briefs/acervo-auditoria-didatica-r2-continuacao.md (principal), acervo-auditoria-didatica-v2.md (seções 3 e
> 4) e acervo-auditoria-didatica.md (seções 2, 3 e 6). Seu lote é `<disc>__<NN>`: <lista de seções>. Saída:
> content/acervo/_revisao/didatica/r2/_partes/<disc>__<NN>.md e .csv, gravados seção a seção. <Cuidados da matéria.>
> No máximo 2 buscas e 2 páginas por seção. Resposta final em até 8 linhas (seções, erros, dúvidas, 3 erros mais
> graves, questões da Fixação duvidosas, resultado do conferidor).

## O que falta
Fase B — auditoria (ordem):
- [x] direito-administrativo · [x] direito-constitucional · [x] informatica · [x] quimica
- [x] biologia · [x] estatistica · [x] lingua-portuguesa · [x] matematica
- [x] fisica · [x] direito-penal-militar · [x] legislacoes-pe · [x] lingua-inglesa · [x] lingua-espanhola
Nada falta na Fase B.

Fase C — fechamento:
1. Conferidor com `--links` sem erros nas 13 matérias.
2. Atualizar a "Visão geral" de cada relatório (as das 4 completas ainda refletem o começo) e acrescentar
   "Entre seções" e "Fontes consultadas".
3. `RELATORIO-GERAL.md` (v2, seção 4), com a tabela "o que mudou em relação à rodada 1" e os vereditos de
   `_verificacao/`.
4. Reconferir os ERRO da fase B antes de qualquer correção (como na fase A) e perguntar ao dono sobre aplicar as
   correções confirmadas e retirar as questões listadas abaixo. **O dono ainda não respondeu quando aplicar.**

## Fase A (concluída): entrega do agente externo
196 seções; formato e trechos corretos; 48 citações com link inexistente (trocadas ou removidas). Os 63 ERRO dele:
47 confirmados, 15 parciais, 1 não confirmado, 0 falsos (`_verificacao/<disciplina>.md`, com os pares
"trecho atual → trecho novo" prontos para aplicar). Cópia intacta da entrega dele: `_backup-antigravity/`.

## Agentes
| Agente | Tarefa | Início | Situação |
|---|---|---|---|
| V-DA | verificar direito-administrativo | 29/11 00:25 | concluído 00:35 (262 mil tokens) |
| V-INF | verificar informatica | 29/11 00:12 | concluído (354 mil tokens) |
| V-DC | verificar direito-constitucional | 29/11 00:36 | concluído (333 mil tokens) |
| A-INF01 | auditar informatica, Windows (13) | 29/11 00:30 | concluído e juntado: 3 erros, 4 dúvidas (379 mil tokens) |
| A-INF02 | auditar informatica, Hardware (8) | 29/11 00:39 | concluído e juntado: 2 erros, 2 dúvidas (269 mil tokens) |
| A-DA01 | auditar direito-administrativo, 12 seções | 29/11 00:45 | concluído e juntado: 15 erros, 9 dúvidas (366 mil tokens) |
| A-DC01 | auditar direito-constitucional, 13 seções | 29/11 00:46 | concluído e juntado: 38 erros, 13 dúvidas (460 mil tokens) |
| A-DA02 | auditar direito-administrativo, 12 seções | 29/11 01:00 | cortado pelo limite depois de gravar os 12 blocos; juntado: 24 erros, 4 dúvidas |
| A-DC02 | auditar direito-constitucional, 12 seções | 29/11 01:01 | concluído e juntado: 22 erros, 10 dúvidas (435 mil tokens) |
| A-DA03 | auditar direito-administrativo, 12 seções | 29/11 05:03 | concluído e juntado: 34 erros, 8 dúvidas (418 mil tokens) |
| A-DC03 | auditar direito-constitucional, 11 seções | 29/11 05:03 | concluído e juntado: 34 erros, 5 dúvidas (456 mil tokens) |
| A-DA04 | auditar direito-administrativo, 11 seções | 29/11 05:23 | concluído e juntado: 26 erros, 11 dúvidas (459 mil tokens) |
| A-QUI01 | auditar quimica, 12 seções | 29/11 05:23 | concluído e juntado: 23 erros, 6 dúvidas (374 mil tokens) |
| A-QUI02 | auditar quimica, 12 seções | 29/11 05:38 | concluído e juntado: 13 erros, 7 dúvidas (346 mil tokens) |
| A-QUI03 | auditar quimica, 10 seções | 29/11 05:43 | concluído e juntado: 5 erros, 3 dúvidas (278 mil tokens) |
| A-QUI04 | auditar quimica, 11 seções | 29/11 10:21 | concluído e juntado: 0 erros, 2 dúvidas |
| A-QUI05 | auditar quimica, 11 seções | 29/11 10:21 | concluído e juntado: 5 erros, 1 dúvida |
| A-QUI06 | auditar quimica, 11 seções | 29/11 10:29 | concluído e juntado: 7 erros, 1 dúvida |
| A-QUI07 | auditar quimica, 10 seções | 29/11 10:31 | concluído e juntado: 3 erros, 4 dúvidas |
| A-BIO01 | auditar biologia, lote 01 (12) | 30/11 10:27 | concluído e juntado: 24 erros, 8 dúvidas (407 mil tokens) |
| A-BIO02 | auditar biologia, lote 02 (12) | 30/11 10:27 | concluído e juntado: 19 erros, 10 dúvidas (414 mil tokens) |
| A-BIO03 | auditar biologia, lote 03 (12) | 30/11 10:40 | concluído e juntado: 20 erros, 10 dúvidas (343 mil tokens) |
| A-BIO04 | auditar biologia, lote 04 (12) | 30/11 10:42 | concluído e juntado: 12 erros, 8 dúvidas (341 mil tokens) |
| A-BIO05 | auditar biologia, lote 05 (12) | 30/11 10:53 | concluído e juntado: 22 erros, 15 dúvidas (456 mil tokens) |
| A-BIO06 | auditar biologia, lote 06 (11) | 30/11 10:53 | concluído e juntado: 20 erros, 10 dúvidas (423 mil tokens) |
| A-EST01 | auditar estatistica, lote 01 (12) | 30/11 11:08 | concluído e juntado: 9 erros, 6 dúvidas (371 mil tokens) |
| A-EST02 | auditar estatistica, lote 02 (12) | 30/11 15:24 | concluído e juntado: 11 erros, 7 dúvidas (336 mil tokens) |
| A-EST03 | auditar estatistica, lote 03 (12) | 30/11 15:24 | concluído e juntado: 11 erros, 2 dúvidas (375 mil tokens) |
| A-EST04 | auditar estatistica, lote 04 (12) | 30/11 15:35 | concluído e juntado: 15 erros, 7 dúvidas (413 mil tokens) |
| A-EST05 | auditar estatistica, lote 05 (12) | 30/11 15:35 | concluído e juntado: 22 erros (383 mil tokens) |
| A-EST06 | auditar estatistica, lote 06 (12) | 30/11 15:47 | concluído e juntado: 14 erros, 7 dúvidas (409 mil tokens) |
| A-EST07 | auditar estatistica, lote 07 (5) | 30/11 18:02 | concluído e juntado: 9 erros, 2 dúvidas (294 mil tokens) |
| A-LP01 | auditar lingua-portuguesa, lote 01 (12) | 01/12 20:28 | concluído e juntado: 36 erros, 14 dúvidas |
| A-LP02 | auditar lingua-portuguesa, lote 02 (12) | 01/12 20:28 | concluído e juntado: 9 erros, 28 dúvidas (482 mil tokens) |
| A-LP03 | auditar lingua-portuguesa, lote 03 (12) | 01/12 20:54 | concluído e juntado: 33 erros, 25 dúvidas (553 mil tokens) |
| A-LP04 | auditar lingua-portuguesa, lote 04 (13) | 01/12 21:05 | concluído e juntado: 11 erros, 19 dúvidas (459 mil tokens) |
| A-LP05 | auditar lingua-portuguesa, lote 05 (13) | 01/12 21:19 | cortado pelo limite de 5 h após 3 seções, juntado (3 seções); as 10 restantes foram para `lingua-portuguesa__06` |
| A-LP06 | auditar lingua-portuguesa, lote 06 (10) | 02/12 01:23 | concluído e juntado: 9 erros, 13 dúvidas (459 mil tokens); link do Manual inserido em `nocoes-redacao-oficial-atributos` pelo coordenador; português 62/62 aceito |
| A-MAT01 | auditar matematica, lote 01 (12) | 02/12 01:23 | concluído e juntado: 2 erros, 12 dúvidas (400 mil tokens) |
| A-MAT02 | auditar matematica, lote 02 (13) | 02/12 01:39 | concluído e juntado: 2 erros, 6 dúvidas (347 mil tokens) |
| A-MAT03 | auditar matematica, lote 03 (13) | 02/12 01:50 | concluído e juntado: 1 erro, 8 dúvidas (356 mil tokens) |
| A-MAT04 | auditar matematica, lote 04 (13) | 02/12 01:54 | concluído e juntado: 1 erro, 6 dúvidas (305 mil tokens) |
| A-MAT05 | auditar matematica, lote 05 (14) | 02/12 02:07 | concluído e juntado: 1 erro, 10 dúvidas (323 mil tokens) |
| A-FIS01 | auditar fisica, lote 01 (14: itens 1 a 14) | 02/12 06:27 | concluído e juntado: 8 erros, 14 dúvidas (370 mil tokens) |
| A-FIS02 | auditar fisica, lote 02 (14: itens 15 a 28) | 02/12 06:27 | concluído e juntado: 2 erros, 12 dúvidas (380 mil tokens) |
| A-DPM01 | auditar direito-penal-militar, lote 01 (10: itens 1 a 10) | 02/12 06:53 | concluído e juntado: 6 erros, 30 dúvidas (419 mil tokens). Lotes seguintes: 02 = itens 11-20 (em execução), 03 = itens 21-30, 04 = itens 31-40 da lista de `--pendentes direito-penal-militar -n 40` (nomes na tabela do início: use os nomes, não as posições, porque a fila encolhe) |
| A-FIS03 | auditar fisica, lote 03 (13: itens 29 a 41) | 02/12 06:43 | concluído e juntado: 3 erros, 31 questões conferidas (460 mil tokens); física 41/41 aceita |
| A-DPM02 | auditar direito-penal-militar, lote 02 (10: itens 11 a 20) | 02/12 07:17 | concluído e juntado: 3 erros, 20 dúvidas (363 mil tokens) |
| A-DPM03 | auditar direito-penal-militar, lote 03 (10: itens 21 a 30) | 02/12 14:34 | concluído e juntado: 8 erros, cerca de 40 dúvidas (403 mil tokens); direito-penal-militar 40/40 aceito |
| A-ING01 | auditar lingua-inglesa, lote 01 (11: itens 1 a 11, de estrategias-leitura a artigos) | 02/12 15:18 | concluído e juntado: 3 erros, aviso de link 429 da Wikipedia (343 mil tokens). A-ING02 (itens 12 a 22) cortado pelo limite, retomado e concluído: 1 erro, 10 dúvidas (392 mil tokens), juntado; a conferência acusa 7 "link quebrado (000)" em learnenglish.britishcouncil.org, que o WebFetch abre mas o curl do conferidor não alcança (bloqueio de host; aceitar ou conferir em outra rede). A-ING03 (itens 23 a 33) concluído e juntado: nenhum erro provado, 17 dúvidas (304 mil tokens); lingua-inglesa 33/33 juntadas, mas o conferidor ainda acusa 28 erros só de links (000 do British Council; "ALTA sem link que abra"), a conferir em máquina com acesso. A-ESP01 (itens 1 a 13) concluído e juntado: 22 erros, 28 dúvidas (455 mil tokens; as páginas da RAE e o DLE deram 403, as provas vêm de Priberam, Wikcionário, manuais abertos). A-ESP02 (itens 14 a 26) concluído e juntado: 1 erro, cerca de 15 dúvidas (RAE e DPD deram 403; provas de Instituto Cervantes, Wikilengua, Fundéu, Castellano Actual); A-ESP03 (itens 27 a 40) em execução desde 02/12 20:37; lote restante (já em andamento): 02 = pronomes ... adverbios [itens 12 a 22: pronomes, pronomes-indefinidos, numerais-quantificadores, preposicoes, adjetivos-comparativo-superlativo, adverbios, verbos-auxiliares, present-simple, past-simple, future-simple, continuous-tenses]; 03 = perfect-tenses ... discurso-direto-indireto [itens 23 a 33]) |
| A-DPM04 | auditar direito-penal-militar, lote 04 (10: itens 31 a 40) | 02/12 14:34 | concluído e juntado: 10 erros, 21 dúvidas (406 mil tokens) |
| A-LPE01 | auditar legislacoes-pe, lote 01 (15) | 02/12 15:02 | cortado pelo limite com 14 de 15 blocos, retomado e concluído: 9 seções com erros (641 mil tokens); juntado; legislacoes-pe 15/15 aceito |
| A-ESP01 | auditar lingua-espanhola, lote 01 (13: itens 1 a 13, de alfabeto-primeiros-passos a vocabulario-tematico) | 02/12 20:13 | em execução (lotes seguintes: 02 = itens 14 a 26, de artigos a numerais-cardinais; 03 = itens 27 a 40, de numerais-ordinais-outros a verbos-impessoais, pela lista de `--pendentes lingua-espanhola -n 40`) |

## Cota (plano Pro, sem uso extra)
- 29/11 00:10: semana 69%. 05:50: 92% (pausa). 10:21: retomada em 93%. 10:40: 97% (parada). Renovação: 29/11 16:00.
- 30/11 10:25: retomada (no máximo 2 agentes) com semana em 73% e janela de 5 h em 2%. Renovação semanal: 01/12 07:00.
- 01/12 20:26: retomada (nova semana: 0%; janela de 5 h em 4%).
- 30/11 11:19: pausa (janela 95%, semana 85%). 15:23: retomada com a janela renovada. 18:10: semana 96%, sem novos
  agentes; commit de checkpoint.

## Pendências para o dono
- Química (lotes 5 a 7): `tec_610224` (enunciado impreciso sobre C-14), `tec_2906787` (setas corrompidas no enunciado) — pelo AXIOMA, avaliar retirada; `tec_870139` (comentário da D errado); `tec_1408618` (questão na seção errada); `mentoria_mcn_quimica_300_75c019` (repete exemplo resolvido); `mentoria_mcn_quimica_531_3be41a` (cobra calorimetria não ensinada); `tec_3140400` (comentário usa 35,5 g/mol, enunciado dá 35).
- Gasolina comum: Resolução CNPE 9/2026 fixou 32% de etanol desde 01/08/2026, em caráter temporário; o material diz 30%. Decidir como ensinar.
- Conferir se várias Fixações podem usar as inéditas MentorIA (um auditor levantou a dúvida sobre a restrição de uso no acervo).
- Enunciados ilegíveis ou truncados em Química (AXIOMA): `tec_1719420`, `tec_531194`, `tec_3538213`. Notas com conta errada: `tec_3596313`, `tec_2920275` (B), `tec_3851339` (D).
- `tec_505627` (Química): gabarito E duvidoso; `tec_1223358`: alternativa E corrompida; avaliar retirada. `mentoria_mcn_quimica_148_5789a3`: notas B, C e D trocadas.
- Comentários de Fixação errados em Direito Administrativo (`..._546_7a363e`, `..._328_2ae9f9`, `..._316_f470ca`, `..._024_7fe46d`): detalhes no relatório.
- `tec_3558550` (Química): alternativa C também defensável; avaliar retirada. `tec_718686` (equação quebrada), `tec_1408521`, `tec_1408522` (marcação quebrada): enunciado defeituoso, pelo AXIOMA saem. `tec_3557395`: nota da alternativa E errada.
- 8 seções de Química (de separacao-misturas a ligacao-ionica) estão APROVADO sem arquivo `.revisao.md`.
- `tec_3075142` (ADPF): gabarito trata agravo em 15 dias como incorreto, mas o art. 1.070 do CPC fixa 15 dias; avaliar retirada.
- Normas de 2026 apontadas pelos auditores (Leis 15.384 e 15.411 na Maria da Penha, ECA, Lei PE 19.184 no processo administrativo estadual): conferir o texto oficial antes de corrigir.
- Fixação de `clausulas-exorbitantes-fiscalizacao-garantias`: questão 124 com gabarito que o art. 137, § 2º, desmente (ver o bloco no relatório).
- `tec_2236107` (segurança pública): Ministério Público como investigador "subsidiário" (STF: concorrente, 2024); avaliar retirada. `tec_3179505`: comentário geral errado sobre doença mental.
- `tec_3569508` (D. Constitucional, magistratura): gabarito de 2/3 contra maioria absoluta do art. 93, VIII; avaliar retirada. `tec_3529225`: comentário da alternativa A errado.
- Aposentadoria compulsória de magistrado: o auditor aponta decisão da 1ª Turma do STF (AO 2870, 26/05/2026); confirmar o alcance antes de corrigir.
- Antes de aplicar qualquer correção de erro apontado pelos auditores do coordenador (fase B), reconferir na fonte (como na fase A).
- `mentoria_mcn_direito-administrativo_080_aeb094`: marca como errada a vedação de contrato de programa em saneamento (vedado para contratos novos); avaliar retirada.
- `mentoria_mcn_direito-administrativo_070_df9e6f`: gabarito com limites antigos de dispensa; avaliar retirada.
- `tec_607295` (Informática): trata 4 GB como limite inerente a todo 32 bits (ignora PAE); decidir se sai.
- Datas de vigência a confrontar com os editais: EC 141/2026 (42 h a partir de meados de dez/2026, 40 h um ano depois), Lei 15.371/2026 (vigora em 1/1/2027), Lei 15.230/2025 (idade mínima; ADI 7991 pendente).
- `tec_2775537` (Informática, administração e segurança do Windows): pode ter duas respostas (D e E); avaliar retirada.
- `tec_2775243` (Informática): comentário de outra alternativa e gabarito suspeito; pelo AXIOMA, avaliar retirada.
- EC 141/2026: o material ensina 44 h; decidir se explica a regra nova e a transição.
- Links de support.microsoft.com respondem 403 a robôs e escondem páginas inexistentes: o conferidor só avisa.

- `tec_3140921` (Biologia): gabarito C, mas a B também é verdadeira; pelo AXIOMA, avaliar retirada. `tec_2178038`: notas fora da convenção "Correta/Errada".

- Biologia (lote 02), para avaliar pelo AXIOMA: `tec_3100287` (insulina com 50 ligações), `tec_2031746` (enunciado parece truncado), `tec_1225160` (Lucy datada de 1978; foi 1974), `tec_1407221` (gabarito põe a hipoderme como camada da pele), `tec_2119446` (mesma premissa; resposta ainda única).
- Biologia: Lei 15.295/2025 mudou a coleta de DNA (seção de genética forense ensina a regra anterior); conferir no texto oficial.

- Biologia (lote 04), notas de Fixação marcando "Correta" letra diferente do gabarito (reconferir com prioridade): `tec_2119442`, `tec_701558`, `tec_2189343`, `tec_1902633`, `tec_739957`. Pelo AXIOMA, avaliar retirada: `tec_701558` (válvulas nas veias pulmonares), `tec_1902633` (B e E defensáveis), `tec_1429640` (todas as alternativas omitem o estômago).

- `mentoria_mcn_biologia_023_5a08b8`: gabarito certo, mas as notas de D e E não correspondem às alternativas.

- Biologia (lote 06): Fixação com dúvida de protocolo (dono decide): `tec_1092368` (desmaio, cabeça entre os joelhos), `mentoria_mcn_biologia_110_2c22f6` (curativo de três pontas). Comentários errados: `mentoria_mcn_biologia_108_7af13c`, `_110_2c22f6`, `_126_0741a3`, `_091_580d3e`, `_094_a5cbba`, `_129_595ce7`.
- Primeiros socorros (risco prático, priorizar a correção): engasgo ensinado só com compressão abdominal (AHA 2025 alterna golpes nas costas), regra dos nove infantil somando 101%, choque neurogênico com taquicardia.

- Biologia (lote 05), Fixação duvidosa: `tec_3449724`, `tec_3449736`, `tec_3262093`, `tec_1902627`, `tec_3449745`, `tec_3536083`. Antes de corrigir, verificar: "só o Pampa é subtropical", Araucárias como ecótono e manguezal "integralmente protegido".

- **Estatística, prioridade:** `mentoria_mcn_estatistica_001_09cecd`, `_002_db7ec4`, `_007_8ff071`, `_084_d2d247` e `_085_237d29` têm gabarito certo, mas comentário e notas de outra questão; varrer as demais `mentoria_mcn_estatistica_*` (pedir aos próximos auditores e conferir no fechamento; ver também se o banco está igual).
- Estatística (lote 01), AXIOMA: `tec_3599021` (média 0,7 em 8 jogos daria 5,6 gols); menores: `tec_520589`, `tec_3548902`.

- Estatística (lote 02): `tec_2903422` (gabarito A certo; comentário e notas de outra questão marcam C). Notas erradas: `mentoria_mcn_estatistica_107_9445fe` (A, C), `_103_8644ad` (C), `_072_1bee6c` (A). AXIOMA: `tec_2629340`, `tec_3101199`, `tec_1674170`.

- Estatística (lote 03): duvidosa `tec_3037092` (premissa de médias diferentes). Texto de comentário ou nota com defeito: `mentoria_mcn_estatistica_117_89a944` (nota C), `tec_3625973`, `tec_3167523`. Neutralidade: seções de combinatória/amostra citam o edital da Polícia Civil e o CFO-BM.

- Estatística (lote 04), AXIOMA: `tec_2987554` (mediana 56,5; gabarito 56), `tec_2919672` (enunciado corrompido). Notas erradas: `tec_2173644`, `tec_1674233` (E), `mentoria_mcn_estatistica_198_076347` (C), `_218_706c4a` (A, D), `_239_390869` (A, B, E), `_230_fcfb49` (E), `_234_42d418` (C).

- **Estatística (lote 05), prioridade:** comentário e/ou notas de OUTRA questão em `tec_1014372`, `tec_1430100`, `tec_624619`, `tec_1420213`, `tec_2018776`, `tec_2632018`, `tec_1423190`, `tec_3037364`, `tec_1014348` e `mentoria_mcn_estatistica_255_b00583`, `_284_fa89c0`, `_286_23d18e`, `_290_43605e`. Só notas erradas: `tec_2173655`, `tec_2990177`, `mentoria_mcn_estatistica_` `244_5f24db`, `253_971b38`, `254_5f3339`, `261_01855d`, `269_122dfd`, `270_86d05a`, `274_7635b9`, `279_80dc85`, `291_d0d692`, `298_54e7d0`, `301_ccb931`, `302_82972a`. Conferir se o banco (local e produção) tem os mesmos textos do `.fixacao.json`.
- Estatística (lote 05), AXIOMA: `tec_2018776`, `tec_2173655`, `tec_1420213`, `tec_1014348` (menor).

- Estatística (lote 07), AXIOMA: `tec_788433` (item verdadeiro dado como falso), `tec_3104091` (graus 2+3 com total 6; p 0,299 em vez de cerca de 0,22), `tec_1014371` (alternativa E falsa). O auditor viu o órgão no arquivo diferente do banco em questões `tec_*`. Neutralidade: as 5 seções têm viés de profissão ou menção a prova/banca (também no lote 05, com citação à PMPE).

- Estatística (lote 06): comentário ou notas trocados em `tec_1420217` e `tec_1423239` (inteiros), `tec_2990169` (A, C), `tec_2920146` (Welch comentado como variâncias iguais), `tec_1421140` (A, B, E). AXIOMA: `tec_480608`, `tec_1422118`, `tec_1420240`, `tec_2919682`. Ao verificar: o erro do posto completo se apoia num artigo do arXiv e o da reta pela origem em álgebra mais notas da CMU que não tratam explicitamente do caso sem intercepto.

- Língua Portuguesa (lote 02): erros de conjugação nas tabelas (`tu cumpris` → `cumpres`; imperativo negativo de vós) e conceito de derivação sufixal; "assisti ao filme" tratado como eufonia contra a própria seção. Fixação: `tec_3451895` (nota D e comentário chamam "suas" de artigo), `tec_3839535` (nota C contradiz a frase; também fora do tema), `tec_2509009` (convenção Correta/Errada invertida), `tec_706631` e `tec_3259857` (fora do tema); `mentoria_mcn_lingua-portuguesa_031_601137` e `_032_dee2d8` sem enunciado no acervo. Neutralidade: vocabulário de segurança pública e menção a concurso/banca em quase todas as seções; resíduos de texto sem função (caixa de 13 frases em correlação verbal, notícias em conjunções).

- Língua Portuguesa (lote 01), erros de grafia em exemplos: *escritório* sem acento, *dezesseis* acentuado, *chefe/chefes* em plurais -ães, *coordenador* como comum de dois gêneros, "Traremos-vo-la" com ênclise. Dúvida principal: *mal-lavado* (Base XV do Acordo) e maiúsculas facultativas apresentadas como regra. Fixação: `tec_3791402` (notas B e D rotuladas "Incorreta" com texto de regra verdadeira), `tec_3451265` (gabarito "inclusive" × denotativa); fora do tema: `tec_3451928`, `tec_3840819`, `tec_3840838`. Os `.fixacao.json` não trazem enunciado: enunciado truncado ficou "não conferido" em todas as seções (conferir no banco).

- Língua Portuguesa (lote 04): erros em regência nominal ("perguntei o colega"; "aludiu a ela"), exemplo resolvido de assertiva julgada Certa por troca de sujeito (intertextualidade), "sairia" → "Saio" (discurso direto), patente/latente e infligir/infringir como "sentidos que se aproximam". Fixação: `tec_1770796` (comentário e nota da D tratam norma culta × padrão contra a própria seção; pode comprometer o gabarito), `tec_3212839` (depende de figura); fora do tema: `tec_3564440`, `tec_3626989`, `tec_2578335`, `tec_3738337`, `tec_1932308`, `tec_960749`. Convenção "Correta./Incorreta." difere da do projeto em todas as seções. Enunciados e textos-base não conferidos (não estão no `.fixacao.json`).

- Língua Portuguesa (lote 03): erros de concordância e exemplos (`verbo-ser`: "Estavam organizados a lista e a planilha"; `concordancia-pronomes`: antecedente de "que"; `sujeito-composto`: título "Os Lusíadas" no plural tratado como erro, mas é facultativo; `aspas`: ponto fora das aspas contra a regra). Fixação duvidosa: `tec_2177375` (se + ter; objeto indireto), `tec_1429064` (vírgula após "Em 2007", gabarito B contradiz a seção), `tec_702578`, `tec_3789410` (silepse); classificadas na seção errada: `tec_3841176`, `tec_1224974`. Quase todas as Fixações trazem notas "Incorreta." sem o prefixo "Errada:".
- Língua Portuguesa (lote 05, 3 seções): `coesao-sequencial-coerencia-reescrita-frases` traz "pois (depois do verbo)" como explicação (é conclusivo) e omite o "pois" em conclusão; `coesao-textual-referenciacao-retomada-antecipacao` diz que "os animais" não retoma "as tartarugas" e tem frase truncada. Fixação: `tec_3448286` e `tec_3912044` fora do tema; `tec_3564444` (nota da A fala em concordância, mas o erro é de regência). A seção `nocoes-redacao-oficial-atributos` (ALTA) ainda não tem link: o conferidor acusa até o link do Manual ser inserido.

- Matemática (lote 01): erros em `dizimas-periodicas` (638859/99000 dado como simplificado; o MDC é 3: 212953/33000) e `potenciacao-radiciacao` (raiz enésima "se e somente se xⁿ = b" falha para índice par). Fixação: `tec_4111446` (comentário e notas de outra questão), `mentoria_mcn_matematica_013_e806e5` (notas A, B, E incoerentes), `_014_a1f3a4` (nota C errada), `tec_4045946` (só tem resposta única supondo que nenhum número seja igual a 100), `tec_1124998` (pede porcentagem; alternativas sem %; frações são imagens), `tec_4048916` (nota A). Fixação fora do assunto: 3 questões em dízimas e 4 em potenciação-radiciação (só potenciação). Resíduos de questão colada em frações. Nome "Produtos de Warring" sem fonte.

- Língua Portuguesa (lote 06): `fecho-assinatura-...` cita o Decreto 9.191/2017 como vigente (revogado pelo Decreto 12.002/2024, que traz sete regras de siglas no art. 11, II, f); `atestado-certidao-...` diz que o edital sai em três veículos cumulativos (a Lei 14.133/2021, art. 54, exige PNCP e extrato no Diário Oficial); `conjuncoes-...-verbos` apresenta "cair" como regular; "Petrobras dispensa explicação" contradiz o Manual 10.6; `nocoes-redacao-oficial-atributos` trata "cumpre-me informar" como natural, contra o Manual 5.1.6. Fixação com notas de outra questão: `mentoria_mcn_lingua-portuguesa_013_a33eb9` (B a E), `_014_b6bda6` (A, B, D, E), `_016_a467a0` (A a D), `_010_b9a8f6` (C, E); fora do assunto: `mentoria_lingua-portuguesa_024_8b4796`, `mentoria_mcn_lingua-portuguesa_001_da13fd`, `_002_c110b4`.

- Matemática (lote 02): `juros-simples` diz que taxas proporcionais são "exclusivas do regime simples" (só a coincidência com a equivalente é exclusiva; contradiz a seção de taxas e o comentário de `mentoria_mcn_matematica_244_20af53`); a regra Ms > Mc para t < 1 vale só na convenção exponencial (nenhuma seção diz isso); resíduos de texto colado em `velocidade-media-vazao` e `porcentagem`. Fixação: `tec_1454283` repetida em duas Fixações; `tec_3839578` é mistura, não regra de três; notas vagas em `mentoria_mcn_matematica_252_e63bb8`, `_256_d56a4a`, `_258_f1c7db`, `_259_817c43`, `_262_6f0cf3`, `_273_442b15`; `tec_2631959` com `<sup>` nas alternativas (renderização a conferir). Sem gabarito errado nem comentário trocado.

- Matemática (lote 03): erro de rótulos nos diagramas de `unidades-de-medida` (×/÷ na mesma direção, contra o texto). Fixação fora do assunto em `unidades-de-medida` (4 de 6) e `funcao-quadratica-sinal` (nenhuma cobra sinal; o front matter diz ter 1 inédita de inequação e não há). AXIOMA: `tec_2097588` (símbolos corrompidos "0≤≤x 4"), `tec_2251558` (ambiguidade "300.2^(0,5x)"), `tec_1424132` (fórmula em imagem). Notas vagas: `tec_3334256`, `tec_4005783`, `tec_2017034`, `tec_3754344`, `tec_1901201`, `mentoria_mcn_matematica_041_8bb96e`. A SVG de `funcao-afim` está fora de escala; blocos `grafico` não renderizados (conferir no site). Link do Inmetro trocado por PDF de terceiro (professorpetry.com.br) porque o do gov.br dá 404 ao conferidor.

- Matemática (lote 04): figura SVG de `triangulo-retangulo-pitagoras` desenha o ângulo "reto" com cerca de 108° (h² = 24.025 contra m·n = 46.656); `geometria-ponto-reta-angulos`, `pontos-notaveis-triangulo` e `inscricao-circunscricao-poligonos` sem figura. Fixação: nenhum gabarito errado; notas erradas em `tec_4005763` (C), `tec_3625978` (E), `tec_3732354` (E), `tec_4161112` (D); notas vagas em `tec_1901230`, `tec_2251437`, `tec_4162236`, `tec_4263150`, `mentoria_mcn_matematica_130_cff695`. Viés de profissão e referências a Recife em quatro seções.

- Matemática (lote 05): erro leve em `piramides` ("todos os segmentos do vértice até a base são arestas" é falso). Lacunas: `geometria-analitica-circunferencia` (3 questões, sem duas circunferências nem tangente; falta circunferência por três pontos), `ciclo-trigonometrico` (redução com arcos que diferem de 90° ausente), `funcoes-trigonometricas` (período de soma de funções e domínio de tg(bx+c)). Fixação, notas erradas: `tec_3679308` (B), `tec_4101357` (comentário confuso), `mentoria_mcn_matematica_382_87dc22` (D; B e D se contradizem), `_323_dd6822` (D); contexto de profissão específica: `tec_2703064`, `tec_4005735`. Nenhum gabarito ou enunciado duvidoso.

- Física (lote 01): erros em `forca-atrito-resultante-centripeta` (dobrar a desaceleração dobra a distância; por Torricelli reduz à metade), `estudo-vetores` ("ponto de aplicação" como quarta característica; as outras seções usam só módulo, direção e sentido), `forca-tres-leis-newton` (figura de "par ação e reação" mostra normal e peso), bizu de MRUV ("em MRU ou MRUV" para e inverte), 108 km/h como máxima de rodovia (o CTB, art. 61, § 1º, fixa 110, 100 e 90). Fixação duvidosa (AXIOMA): `tec_2627336` (enunciado corrompido), `tec_1407963` (8,56 × 8,57), `tec_1772486` (não diz a função horária), `tec_1387526` (g sem quadrado, "1 m" ambíguo), `tec_2703208` (símbolo trocado), `tec_1407970`; `tec_1772484` em seção errada. Notas que não fecham: `mentoria_mcn_fisica_022_ff15d7`, `_023_222b04`, `_029_bf3267`, `_017_050fca`, `_018_b55962`. Figuras SVG fora de escala ou com seta virada em vetores, lançamento oblíquo e Newton (conferir renderizadas). Título "Como a banca cobra este assunto" em 7 seções.

- Física (lote 02): `estatica-corpo-extenso-torque-estabilidade` (bizu "Barra com Fio" só vale com fio vertical), `gases-ideais-...` (abertura diz que as moléculas "só colidem com as paredes"; tabela troca Charles e Gay-Lussac), comentário de `mentoria_mcn_fisica_065_bb7013` (80 N é do fio horizontal; o inclinado tem 100 N). Notas erradas: `tec_3141006` (A), `tec_1408218` (D), `mentoria_mcn_fisica_087_7fc4f4` (D), `_086_df746d` (C). Ressalvas: `tec_960617`, `tec_3629752`, `tec_1453348`, `tec_1741841`. Resíduos de texto nos enunciados: `tec_3555419` (alternativa E com "2,5 m/s. 39"), `tec_3629907` (expoente perdido), `tec_1718987` (densidade "13, 6 x 103"). Faltam os diagramas p×V e o ciclo de Carnot; a seção de colisões não ensina e = √(h'/h), que a Fixação cobra; a constante de Stefan-Boltzmann não aparece.

- Física (lote 03): `pulsos-ondas-...` ("frequência alta de radiação eletromagnética demanda mais energia da fonte" é falso), `frequencias-naturais-...` (ponte de Tacoma Narrows atribuída à ressonância; foi flutter torcional), `circuitos-eletricos-...` ("motor parado (i = 0): U = ε'" é falso). A última seção junta 8 assuntos em cerca de 7,5 mil palavras e repete trechos de outras; a óptica geométrica não tem figura de raios e abre dizendo "o curso principal só trata de reflexão e refração do som" (menção proibida ao material-base); faltam espira, solenoide e força de Lorentz (`tec_2562425` cobra). AXIOMA: `tec_3452107` (gabarito "ressonância" discutível), `tec_2031971` (enunciado ambíguo, `<sup>` crus). Notas erradas: `mentoria_mcn_fisica_106_2bfcba` (A e E trocadas), `_104_8d034a` (E), `_126_6bc190` (B), `_312_8ccc07` (E); marcação crua em `tec_3508367`. Sem `.revisao.md`: `cinematica-movimento-harmonico-simples`.

- Direito Penal Militar (lote 01), **reconferir no texto literal do Planalto antes de qualquer correção** (o auditor leu a lei só por resumo do WebFetch, com a rede do shell bloqueada): `aplicacao-pena-dosimetria` (art. 80, parágrafo único: "até o triplo" condicionado a vetores "favoráveis"; faltam arts. 74, 75 e 81, limite de 30 anos de reclusão e 15 de detenção), `tempo-guerra` (art. 28 e "Lei 7.710/1983", que não abriu; art. 19 sobre contravenção e multa), `crimes-dolosos-contra-vida` (art. 125, § 4º, da CF: "ressalvada a competência do júri", e vítima militar da ativa "sempre" da Justiça Militar contra a divergência da própria seção), `crimes-militares-inativo-civil` (posição "pacificada" sobre GLO, RHC 124.755/RJ, sem fonte aberta; HC 112.936 em sentido contrário). Súmulas 231, 241, 269 e 545 do STJ, CC 88.600/RJ, arts. 59 e 202 do CPM e a lista de leis do art. 9º, § 2º, III não conferidos. Fixação: `tec_2524021` (alternativa B com a redação antiga do art. 2º, alterado pela Lei 14.688/2023; art. 88 I × II; notas "Correta:" nas assertivas verdadeiras de questão INCORRETA), `tec_2130980` (art. 135 × 134, § 3º; "forças armadas" em redação antiga do art. 11), `tec_2775345` (nota B com aspas de texto que não é do art. 29, § 2º), `mentoria_mcn_direito-penal-militar_028` (nota E: art. 54) e `_040` (nota D pouco clara).

- Direito Penal Militar (lote 02), reconferir no texto literal: `suspensao-condicional-pena-livramento-condicional-cpm` (nomes e artigos do art. 88, II, "b": art. 160 é desrespeito a superior, não desacato; art. 161, símbolo nacional; art. 235, ato de libidinagem; art. 290 tráfico, art. 291 receita ilegal; exceção do STM sem julgado; STF HC 119567), `extincao-punibilidade-codigo-penal-militar` (art. 129: as idades se medem ao tempo do crime, não na sentença), `penas-acessorias-efeitos-condenacao-cpm` (rol do art. 100: 240, 242-245, 251 e 252; Tema 1200 do STF não conferido). Fixação: AXIOMA `mentoria_mcn_direito-penal-militar_091_93b097` (gabarito duvidoso: § 2º do art. 177 pela Lei 14.688/2023); notas deslocadas em `mentoria_mcn_direito-penal-militar_052_e19061`; `tec_2189575` com redação anterior à Lei 14.688/2023 do art. 150.

- Direito Penal Militar (lote 04), reconferir: `prevaricacao-...` (art. 310 sem o objeto; art. 322 sem a forma por negligência; art. 334 é "patrocínio indébito", não advocacia administrativa; exemplo do art. 337 deveria ser art. 321), `sumulas-parte-especial-complementar-cpm` (dano em aeronave e instalação militar é art. 264, não 263; ressalva inexistente no art. 281), `crimes-abuso-autoridade-especie-procedimento` (penas "sempre" de 1 a 4 anos ou 6 meses a 2 anos, mas o art. 15-A tem 3 meses a 1 ano; ANPP com violência), `seguranca-externa-dever-militar-tempo-guerra` (cobardia no art. 362 × 363). Fixação: `mentoria_mcn_direito-penal-militar_179_6ab553` (comentário e notas B e E inventam caput do art. 390), `_169_a58ff1` (art. 357 × 362), `tec_2775343` e `_168_a30851` ("obstar" no art. 349; o texto é "retardar ou fraudar"), `tec_3035434` (E omite o "não" do art. 20-C), `tec_3447899` (dúvida baixa). Divergências entre seções: art. 408 do CPM (seções 4 e 6), Súmula 172 do STJ ("superada" × "reexaminar"), arts. 340 a 354 duplicados. A seção de licitações é o item 6.1 do edital do CFOA e falta ligá-la aos arts. 327, 328 e 339 do CPM. Não conferidos: enunciados literais das Súmulas do STM, CC 88.600/RJ, STF 298, STJ 47 e 172, arts. 15, 20, 56 e 57 do CPM.

- Direito Penal Militar (lote 03), reconferir: `crimes-sexuais-...` (parágrafo único do art. 219 diz "imprensa, televisão ou redes digitais"; é "imprensa, rádio ou televisão"; Tema 1202 do STJ generalizado), `crimes-contra-pessoa-genocidio` (Lei 14.688/2023 não "introduziu" o § 2º do art. 207, só elevou a pena para 1 a 4; "automutilação" no título), `crimes-contra-servico-militar-desercao` e `crimes-contra-patrimonio` (prescrição da insubmissão no art. 131, não 132; o 132 é deserção, 45 anos ou 60 se oficial, e falta; pena da extorsão do art. 243: 4 a 10 × 4 a 15; art. 63; art. 269; art. 225 § 1º). Fixação: `mentoria_mcn_direito-penal-militar_119_f637ad` (comentário e notas de outra questão), `_118_4c65dc` (notas D e E), `tec_2782484` (gabarito contestável), comentários com artigo errado em `tec_3093035`, `mentoria_mcn_direito-penal-militar_146_d9b45e`, `_111_f2dc9a`, `_149_053ab8`. Não conferidos: Súmula 14 do STM, HC 103.684 e 97.261, CPPM art. 452, CF art. 5º XI, art. 9º e arts. 248, 251 e 315 do CPM.

- Inglês (lote 01): erros em `afixos` (in- vira im- antes de b, p **e m**: immoral; falta priceless, que a Fixação cobra), `estrutura-frase-substantivos` (plurais irregulares "por mutação da vogal" com oxen, people, children na lista), `estrategias-leitura` ("versar" deveria ser "verter"), `expressoes-idiomaticas` (off the hook com imagem do telefone). Fixação: `funcoes-comunicativas-registro` tem a Fixação inteira de outra matéria (`tec_520270`, `mentoria_mcn_lingua-inglesa_041_55e988`, `_043_d5abbc`, de prefixos e sufixos; revisor a devolveu em 27/11); `tec_520270` também em `afixos` com comentário diferente; gabarito duvidoso em `mentoria_mcn_lingua-inglesa_015_7c3de9` (C defensável) e `_160_c20c07` (B "a ten minutes' walk"); `_179_6bd840` (comentário termina com frase diferente do enunciado) e `_153_807ba2` (menciona "quartel"). Dicionários Cambridge, Merriam-Webster e Oxford respondem 403; o conferidor não abre TeachingEnglish nem British Council.

- Legislações de PE (lote 01), reconferir no texto oficial: Lei Orgânica Nacional 14.751/2023 (intro diz que ela alterou o art. 42 da Lei 13.675, mas é o art. 42 dela que altera; art. 29: o CCEM é exigência, não "recomendado", §§ 5º e 6º), LAI (art. 32, § 1º, I vale para as Forças Armadas, estendido ao militar estadual; prorrogação "por igual período"), Código Disciplinar (art. 23 × 32 § 1º; "Mau" × "Insuficiente"; Decreto 50.014/2020 apresentado como vigente sem a ADI 6595 de 20/05/2022), sindicância (acareação: arts. 365 a 367 do CPPM, não 300 § 3º), estatuto (art. 72 × 68 p.u. c; 70 anos no art. 94), código de ética (princípios no art. 3º do Decreto 22.114; § 5º do art. 7º). Dúvidas: Portaria SDS 395/2015 e Provimento 21/2021 sem texto oficial aberto; estabilidade de 3 anos (Lei 14.751) × 10 anos (Estatuto) contraditória entre seções; LC 505/2022 altera a LC 470/2021 e não foi aberta. Fixação (AXIOMA): `mentoria_mcn_legislacoes-pe_246_57132d`, `_265_613335`, `tec_644345`, duplicadas `_266_21ade3` e `_266_bbd572`, e as questões sem norma verificada (`_317`, `_319`, `_320`, `_322` da Portaria 395/2015; `_323`, `_326`, `_329`, `_330` do Provimento 21/2021). Comentários com citação trocada: `_023_ae2f3f` (art. 18 XIV, é XVI), `_247_75d69d`, `_244_ca07bd`, `_007_5d67da`, `_020_1d3fc7`. Os campos Fontes (seção 8) e Fixação (seção 11) foram reescritos à mão no .md final.

- Inglês (lote 02): erro em `adjetivos-comparativo-superlativo` (substantivo modificador "rigorosamente no singular": há exceções como sales department e systems analyst); dúvida de `numerais` (five → fifth como "alteração vocálica"); `adverbios` não ensina a posição dos advérbios; `verbos-auxiliares` tem cerca de um terço de texto de phrasal verbs repetido; `preposicoes` não traz on foot, by + agente nem on Christmas Eve, que a Fixação cobra; restos de enunciados de prova (tirinha do pinguim, Manhattan, OpenAI truncado). Fixação (AXIOMA): `mentoria_mcn_lingua-inglesa_227_0223a1` (D também gramatical), `_204_71cf72` (enunciado sem lacuna de presente), `_203_b16b47` (C trata evitar "going to go" como regra); notas fora da convenção em `tec_4048891`, `tec_1419178`, `tec_520271`.

- Inglês (lote 03), Fixação: `oracoes-adverbiais` (`mentoria_mcn_lingua-inglesa_100_0898a3`: notas de B, C e D descrevem outras alternativas), `perfect-continuous` (as 3 questões são de outro assunto: `tec_2568098`, `mentoria_mcn_lingua-inglesa_101_6d97f2`, `_104_6c603e`; o id 104 também aparece em `question-tags-perguntas` com outro comentário e nota de D trocada), `oracoes-condicionais` (`_137_2e1793`: nota de D diz que "would melt" é passado), `tec_2568106` (dúvida de gabarito: could e might sublinhados), `_223_d501a4` (gabarito mantém must not, mas a seção ensina must → had to). Lacunas: `imperativo-subjuntivo` sem wish com passado, if only e would rather; `oracoes-adverbiais` não avisa que as, since e while mudam de sentido; `discurso-direto-indireto` com `edital: []` vazio.

- Espanhol (lote 01), reconferir (provas fracas, sem RAE/DLE): `heterotonicos` (Fixação `205_84fa9e`: comentário inverte proparoxítona/paroxítona de oxigênio/oxígeno; `210_b2fdcd`: "-el é sufixo grego", "líquidos são femininos"; "alguien" como aguda), `acentuacao` (ditongo definido só como aberta + fechada; "policia" sem tilde entre as llanas; "rékords" por "récord"), `heterossemanticos` (gratificação dada como "agradecimento verbal", mas é recompensa em dinheiro; cancelar também significa anular; vídeo e toalla não são falsos amigos), `tipologia-coesao` (português dentro do texto em espanhol, "imindividual", aspas angulares aninhadas), `alfabeto` ("territoriais"), `vocabulario-tematico` ("salvidas"). Fixação: notas erradas em `tec_2632171` (A), `tec_4005294`, `tec_2774942`, `tec_2279282`, `tec_2279345`; defeito de extração em `tec_3627113` e `tec_3627164`; Fixação de outro assunto em `heterograficos` (3 questões) e `heterotonicos`; questão repetida `003_33fd8d` (alfabeto e pontuação, comentários diferentes).

- Espanhol (lote 02): erro em `colocacao-pronominal` ("comunicárselo" chamado de sobresdrújula; é esdrújula) e exemplo de gerúndio que não ilustra a regra; dúvidas em `substantivos-grau` (-cito só para bissílabas), `pronomes-reflexivos-...` (algún alma admitido contra a pegadinha), `numerais-cardinais` (veintiuna mil também ocorre). Sem `.revisao.md` apesar de APROVADO: `substantivos-grau`, `pronomes-pessoais-possessivos`, `pronomes-reflexivos-demonstrativos-indefinidos`, `pronomes-relativos`, `colocacao-pronominal`, `numerais-cardinais` (esta com `costura: pendente`). Fixação: AXIOMA `mentoria_mcn_lingua-espanhola_069_9a96f8` (duas respostas defensáveis: el radio) e `tec_4005280` (enunciado contaminado por outra questão, grafia inexistente "algúnos", "pesqueiros" em português). Comentário e notas trocados ou genéricos: `mentoria_mcn_lingua-espanhola_150_b2b9e3`, `152_8d8350`, `153_43b17a`, `157_500b14` (notas A a D deslocadas), `158_5f622f`, `161_6c8b13`, `111_af9762`, `112_19137c`. Mesmo id em duas seções com comentários diferentes: `_118_e832b4` (pronomes-reflexivos e pronomes-relativos), `_226_923772` (substantivos-grau e heterograficos). Notas "Correta./Incorreta." em `tec_4005299`, `tec_520185`, `tec_520199` e outras. Lacunas: voseo, leísmo e laísmo, relativos sem antecedente, valores de "se", ordem de dois clíticos.

- Espanhol (lote 03; RAE e DPD deram 403, provas de Wikcionário e Wikipédia em espanhol): `numerais-ordinais-outros` (645.302.078.540 decomposto como "645 mil + 302 milhões + 78 mil + 540": o primeiro bloco vale 645 mil milhões), `adverbios` ("si no perderemos" com futuro depois de "si", contra `conjuncoes-subordinativas`; "muitas" por "muchas"; "a lo melhor" por "a lo mejor"), `verbos-compostos-perifrases-passiva` ("empezamos a las seis" como perífrase de começo), `marcadores-temporais` ("hace trinta años"; "desvio severo" contra `modos-tempos-aspecto`), `preposicoes` (23 preposições × 22 da ASALE). Fixação: ids duplicados com comentário diferente (`tec_4005279` e `mentoria_mcn_lingua-espanhola_121`; `tec_4005355`, `135`, `136`; `148`, `149`), notas trocadas ou de outra questão em `164`, `170`, `055`, `058`, `059`, `062`, `065`, `066`; gabarito duvidoso em `219` (tres días atrás) e `164` (nono); enunciado contaminado em `tec_4005284` (texto da `tec_4005279`) e `tec_2279351`; comentário da `139` cita "poner" onde a questão cobra "poder".

## Notas do coordenador
- Achados em `_achados/<disciplina>.csv`; `achados.csv` é gerado pelo script (`--csv` só regera).
- `--juntar` aceita apenas o nome do lote; juntar lote em escrita foi um erro cometido duas vezes (sem perda).
- Conferidor: `--links` abre cada endereço e trata página de erro com resposta 200; `support.microsoft.com` responde 403
  a robôs e esconde 404 (só aviso). Página genérica não vale para seção de importância ALTA.
- Agentes dividem o scratchpad: temporários só em subpasta com o nome do lote.
- EC 141/2026 e outras normas posteriores ao edital: a prova usa a lei da data do edital; decidir caso a caso.
