# Auditoria didática, rodada 2 — estado e retomada

Fonte única de estado. Quem retomar lê este arquivo inteiro e o briefing
`pipeline/briefs/acervo-auditoria-didatica-r2-continuacao.md`. Nada depende da conversa anterior.

## Ponto exato de parada (29/11/2026, 10:40)
- **377 de 821 seções auditadas (45,9%)**; 1.303 achados em `achados.csv` (317 ERRO, 95 DUVIDA, 304 LACUNA,
  201 FIXACAO, 162 FORMA, 123 DIDATICA, 102 COMO_EU_EXPLICARIA).
- Completas e **ACEITAS** pelo conferidor com `--links`: direito-administrativo 120/120, direito-constitucional 94/94,
  informatica 86/86, quimica 77/77.
- Nenhum agente aberto; `_partes/` só tem `juntadas/`; nenhum agendamento ativo.
- **Próximo passo: `biologia`, lote 01** (`biologia__01`).
- Parada pela cota semanal do plano (97%; renova 29/11 às 16:00).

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
- [ ] biologia (71) · [ ] estatistica (77) · [ ] lingua-portuguesa (62) · [ ] matematica (65)
- [ ] fisica (41) · [ ] direito-penal-militar (40) · [ ] legislacoes-pe (15) · [ ] lingua-inglesa (33)
- [ ] lingua-espanhola (40)
Restam 444 seções (cerca de 37 lotes, perto de 40% de uma cota semanal).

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

## Cota (plano Pro, sem uso extra)
- 29/11 00:10: semana 69%. 05:50: 92% (pausa). 10:21: retomada em 93%. 10:40: 97% (parada). Renovação: 29/11 16:00.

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

## Notas do coordenador
- Achados em `_achados/<disciplina>.csv`; `achados.csv` é gerado pelo script (`--csv` só regera).
- `--juntar` aceita apenas o nome do lote; juntar lote em escrita foi um erro cometido duas vezes (sem perda).
- Conferidor: `--links` abre cada endereço e trata página de erro com resposta 200; `support.microsoft.com` responde 403
  a robôs e esconde 404 (só aviso). Página genérica não vale para seção de importância ALTA.
- Agentes dividem o scratchpad: temporários só em subpasta com o nome do lote.
- EC 141/2026 e outras normas posteriores ao edital: a prova usa a lei da data do edital; decidir caso a caso.
