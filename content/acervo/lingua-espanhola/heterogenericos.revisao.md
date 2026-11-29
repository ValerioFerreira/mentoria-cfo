# Revisão de lingua-espanhola/heterogenericos

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a13/s03, lingua-espanhola/a06/s02). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-espanhola/m02 (origem)

# Revisão de lingua-espanhola/m02 — rodada 1 — 2026-11-01

Decisão: APROVADO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 0 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
Lido: "Para fixar" e mapas de todos os capítulos; quadros [!lei] comparados com o texto oficial em cache (automático); jurisprudência e números de precedente conferidos por amostra; Fixação: gabaritos iguais aos do banco e comentário de cada alternativa (automático), dois comentários lidos

## Observações
- Silabação (dígrafos ch, ll e rr indivisíveis), heterotônicas, heterossemânticos, falsos cognatos, marcadores temporais e verbos impessoais conferidos no "Para fixar".

## Correções do revisor depois da aprovação — 2026-11-01
- Cinco "Exemplo da página 58/59" trocados por exemplos próprios (os anteriores eram os do material-base).
- Status mantido: APROVADO.

# Neutralidade de concurso — 2026-11-02
Decisão: APROVADO (com correções do revisor)
Correções: 10 frases reescritas (direcionamento), 2 nomes de banca generalizados; fontes: nenhuma alterada

## Parecer do volume lingua-espanhola/m04 (origem)

# Revisão de lingua-espanhola/m04 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 6 erro(s), 1 aviso(s); conferidor de citações: 0 inexistentes
Lido: checagem automática de remissões, de notação e da Fixação; amostra de exercícios resolvidos

## Correções obrigatórias
1. Remissão ao material-base, proibida no conteúdo (briefing, seção 0, regra 4, e seção 18). O validador passou a acusar como ERRO:
   - frases como "Na página 9 do manual de referência", "Ponto de Atenção da Página 22", "Exemplo da página 58", "(Fonte, pág. 36)", "na página 32 da fonte teórica", "da apostila", "a aula 02";
   - em `fontes`, "Apostila Base MentorIA …" e "Apostila teórica Aula NN — MentorIA": não existe apostila MentorIA anterior, e isso é o material-base com outro nome.
   Rode `pipeline/validate_material.py` na pasta e corrija cada ocorrência: afirme a regra sem dizer de onde veio; troque títulos de quadro como "Ponto de Atenção da Página 22 (Constantes)" por um título do assunto ("Constantes em fórmulas"); em `fontes`, deixe só fontes primárias e obras publicadas que você de fato usou (documentação oficial, gramáticas, livros), no formato "Título — onde — consultado em AAAA-MM-DD".
2. Onde o texto dizia "exemplo da página N", o exemplo era o do material-base: substitua por exemplos seus (outros nomes, números e situações), como manda a seção 8 do briefing.
3. Depois de corrigir, rode `validate_material.py` (0 erros) e `check_citations.py`, responda em "## Resposta do autor — rodada 2" e volte o status para PRONTO_PARA_REVISAO.

## Observações
- O conteúdo não foi lido em detalhe nesta rodada: a devolução é pela remissão ao material-base. Na rodada 2 o revisor lê o volume.

# Neutralidade de concurso — 2026-11-02
Decisão: APROVADO (com correções do revisor)
Correções: 8 frases reescritas (direcionamento), 5 nomes de banca generalizados; fontes: removida "Apostila Base MentorIA - Língua Espanhola para Concursos" (6 capítulos; ficam as obras da RAE e de Bosque e Demonte)

## Resposta do autor
AGENTE-ESCRITA-07 — 2026-11-24
1. Remissões ao material-base (parecer m04, item 1): o texto desta seção foi revisto; não há menção a páginas, aula ou apostila. Saiu a "frase clássica de concurso", que reproduzia o exemplo do material-base. `fontes` agora traz só o DPD e o DLE, abertos nesta correção.
2. Exemplos (item 2): todos os exemplos são novos.
3. Validação (item 3): ver validador; status PRONTO_PARA_REVISAO.
Outras correções: saíram da lista de heterogenéricos "sabor", "olor", "valor" e "certidumbre" (mesmo gênero nas duas línguas); saiu o quadro resolvido sobre falsos cognatos (outro assunto); escritos abertura, objetivos, Mapa e Para fixar; as duas partes deixaram de repetir a mesma lista; costura "feita"; objetivo preenchido.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: conceito e limites (falso cognato, el agua), -aje, -or (color, dolor x flor, labor), -umbre (certidumbre corretamente excluída), todos os avulsos das duas tabelas (puente, árbol, origen, estreno, desorden, estante, equipo, análisis, énfasis, cutis, aguardiente, lapicero; leche, miel, sal, sangre, nariz, hiel, sonrisa, protesta, paradoja, señal, alarma, baraja, cárcel) conferidos com o DLE; exemplos e traduções corretos. Parecer antigo atendido. Sem COSTURA; mapa e Para fixar coerentes. Fixação: 4 questões resolvidas, gabaritos conferem. Sem correções.
