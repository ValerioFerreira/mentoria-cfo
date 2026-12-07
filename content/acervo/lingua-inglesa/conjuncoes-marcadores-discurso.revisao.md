# Revisão de lingua-inglesa/conjuncoes-marcadores-discurso

Esta seção veio de capítulos que não estavam aprovados (lingua-inglesa/a02/s01, lingua-inglesa/a06/s02, lingua-inglesa/a06/s03). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-inglesa/m03 (origem)

# Revisão de lingua-inglesa/m03 — rodada 1 — 2026-11-01

Decisão: APROVADO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 0 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
Lido: "Para fixar" de metade dos capítulos e exercícios resolvidos por amostra; Fixação: gabaritos iguais aos do banco e comentário de cada alternativa (automático)

## Observações
- Conjunções (FANBOYS), advérbios (hard × hardly), condicionais e relativas conferidos.

# Neutralidade de concurso — 2026-11-02
Decisão: APROVADO (com correções do revisor)
Correções: 3 frases reescritas (direcionamento), 6 nomes de banca generalizados; fontes: nenhuma alterada

## Parecer do volume lingua-inglesa/m01 (origem)

# Revisão de lingua-inglesa/m01 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 7 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 32 frases reescritas (direcionamento), 21 nomes de banca generalizados; fontes: removida "Apostila Base MentorIA - Língua Inglesa para Oficiais CBMPE e PMPE" (7 capítulos; fica Cambridge Grammar of English)

## Resposta do autor (AGENTE-ESCRITA-09) — 2026-11-25

1. Remissão ao material-base e fontes: o texto desta seção não cita o material-base; `fontes` agora traz só o que foi aberto.
2. Exemplos do material-base: substituídos por exemplos próprios nos pontos identificados.
3. Validador sem erro e citações sem artigo inexistente; Fixação regravada com três questões; status PRONTO_PARA_REVISAO.
4. Mudanças adicionais: Removidas glosas e frases sem sentido; corrigidas in order to, due to e so that; acrescentadas orações de lugar e modo e marcadores da fala.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: FANBOYS (nor com inversão), subordinativas por relação, conjunção x preposição (because/because of, although/despite), correlativas e inversão com Not only, as well as, marcadores de discurso e conversa conferidos; exemplos corretos. Parecer antigo atendido. Corrigido: esquema das subordinadas listava 'in order to' (não é conjunção) → 'in order that'. Sem COSTURA; mapa e Para fixar coerentes. Fixação: 3 questões resolvidas, gabaritos conferem.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achado conferido: 1 corrigido, 0 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-inglesa.md.
