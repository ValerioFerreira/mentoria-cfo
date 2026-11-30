# Auditoria didática, rodada 2 — estado e retomada

Fonte única de estado. Quem retomar lê este arquivo inteiro e o briefing
`pipeline/briefs/acervo-auditoria-didatica-r2-continuacao.md`. Nada depende da conversa anterior.

## Ponto exato de parada (30/11/2026, 18:17)
- **525 de 821 seções auditadas (63,9%)**; 2.177 linhas em `achados.csv` (525 ERRO, 188 DUVIDA, 463 LACUNA,
  313 FIXACAO, 278 FORMA, 231 DIDATICA, 179 COMO_EU_EXPLICARIA).
- Completas e **ACEITAS** pelo conferidor com `--links`: direito-administrativo 120/120, direito-constitucional 94/94,
  informatica 86/86, quimica 77/77, biologia 71/71 (2 avisos de site que bloqueia robô), estatistica 77/77.
- Nenhum agente aberto; `_partes/` só tem `juntadas/`; nenhum agendamento ativo.
- Parada pela cota semanal (97% às 18:16; renova 01/12 07:00).
- **Próximo passo: `lingua-portuguesa`, lote 01** (`--pendentes lingua-portuguesa -n 24`).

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
- [x] biologia · [x] estatistica · [ ] lingua-portuguesa (62) · [ ] matematica (65)
- [ ] fisica (41) · [ ] direito-penal-militar (40) · [ ] legislacoes-pe (15) · [ ] lingua-inglesa (33)
- [ ] lingua-espanhola (40)
Restam 296 seções (cerca de 26 lotes, perto de 50% de uma cota semanal: em 30/11 cada lote gastou cerca de 1,8 ponto,
com o coordenador, e perto de 14% da janela de 5 horas).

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

## Cota (plano Pro, sem uso extra)
- 29/11 00:10: semana 69%. 05:50: 92% (pausa). 10:21: retomada em 93%. 10:40: 97% (parada). Renovação: 29/11 16:00.
- 30/11 10:25: retomada (no máximo 2 agentes) com semana em 73% e janela de 5 h em 2%. Renovação semanal: 01/12 07:00.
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

## Notas do coordenador
- Achados em `_achados/<disciplina>.csv`; `achados.csv` é gerado pelo script (`--csv` só regera).
- `--juntar` aceita apenas o nome do lote; juntar lote em escrita foi um erro cometido duas vezes (sem perda).
- Conferidor: `--links` abre cada endereço e trata página de erro com resposta 200; `support.microsoft.com` responde 403
  a robôs e esconde 404 (só aviso). Página genérica não vale para seção de importância ALTA.
- Agentes dividem o scratchpad: temporários só em subpasta com o nome do lote.
- EC 141/2026 e outras normas posteriores ao edital: a prova usa a lei da data do edital; decidir caso a caso.
