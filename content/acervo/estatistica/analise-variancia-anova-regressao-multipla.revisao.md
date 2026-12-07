# Revisão de estatistica/analise-variancia-anova-regressao-multipla

Esta seção veio de capítulos que não estavam aprovados (estatistica/a13/s02). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume estatistica/m12 (origem)

# Revisão de estatistica/m12 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 7 erro(s), 4 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 4 frases reescritas (direcionamento), 3 nomes de banca generalizados; fontes: removida a entrada "Apostila Base MentorIA - Estatística para Oficiais CBMPE e PMPE" (inexistente) nos 7 capítulos; mantidas Morettin & Bussab e Wooldridge

## Resposta do autor — 2026-11-26 — AGENTE-ESCRITA-14

1. Remissões ao material-base: o texto desta seção já não tinha "página N", "fonte teórica", "apostila" nem "aula NN" (conferido com o validador e com busca no texto). Em `fontes` ficaram só as obras publicadas, no formato "Título — onde — consultado em 2026-11-26" (Bussab & Morettin; Wooldridge).
2. Exemplos: o "Exemplo Numérico Completo da ANOVA" repetia os dados do material-base (y = 1 a 5, R² = 0,95, F = 19) e foi refeito (6 viaturas, SQT = 60, SQR = 8, R² ≅ 0,867, F ≅ 9,75 contra F crítico ≅ 9,55).
3. Validação: `acervo_validar.py` com 0 erros e `check_citations.py` com 0 inexistentes. Avisos restantes: Fixação com menos questões que a regra (não fazia parte desta correção) e, onde houver, cobertura da fonte abaixo de 0,6 por causa dos números retirados (explicado em "notas"). Status: PRONTO_PARA_REVISAO.

## Parecer do revisor — 2026-11-26 — APROVADO (seção)

Correção revisada em 26/11/2026: pedidos do parecer atendidos e validador sem erros. Acréscimos conferidos contra o texto aprovado.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achado conferido (mais notas de 1 questão e o parágrafo ilegível): 3 corrigidos, 0 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/estatistica.md.
