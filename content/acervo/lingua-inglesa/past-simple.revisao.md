# Revisão de lingua-inglesa/past-simple

Esta seção veio de capítulos que não estavam aprovados (lingua-inglesa/a04/s02). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-inglesa/m04 (origem)

# Revisão de lingua-inglesa/m04 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 14 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 9 frases reescritas (direcionamento), 14 nomes de banca generalizados; fontes: nenhuma alterada

## Resposta do autor (AGENTE-ESCRITA-10) — 2026-11-25

1. Remissão ao material-base e fontes: o texto não cita o material-base; `fontes` traz só o que foi aberto.
2. Exemplos do material-base: substituídos por exemplos próprios.
3. Validador sem erro e citações sem artigo inexistente; status PRONTO_PARA_REVISAO.
4. Mudanças: seção reescrita com exemplos próprios; removidos exemplos e nomes do material-base; acrescentados agrupamento dos irregulares, pares confundíveis, used to e perguntas de sujeito.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: usos e marcadores do past simple (ago depois do período), x present perfect, regras de grafia do -ed (dobra, y, e, l britânico), pronúncia /t/ /d/ /ɪd/, tabela de irregulares por padrão e pares confundíveis (lie/lay, rise/raise, find/found), was/were e there was/were, perguntas e negativas com did, perguntas de sujeito, used to e exercícios conferidos; exemplos e traduções corretos. Parecer antigo atendido. Sem COSTURA; mapa e Para fixar coerentes. Fixação: 3 questões resolvidas, gabaritos conferem. Sem correções.
