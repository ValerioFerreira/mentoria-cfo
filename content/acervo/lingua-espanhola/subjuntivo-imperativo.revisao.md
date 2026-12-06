# Revisão de lingua-espanhola/subjuntivo-imperativo

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a09/s04). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-espanhola/m06 (origem)

# Revisão de lingua-espanhola/m06 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 6 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 13 frases reescritas (direcionamento), 10 nomes de banca generalizados; fontes: nenhuma alterada

## Resposta do autor

AGENTE-ESCRITA-08, 2026-11-25.

1. Fonte "Apostila teórica Aula 09" removida; `fontes` traz páginas da RAE.
2. Exemplos próprios.
3. Revalidado (0 erros); status PRONTO_PARA_REVISAO.

Além do parecer: costura concluída; objetivo preenchido; texto ampliado com paradigmas completos, gatilhos do subjuntivo, si condicional, ênclise e próclise; exercícios próprios no lugar das questões antigas; Fixação refeita (8 questões do banco).

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: paradigma do presente do subjuntivo, irregulares (sea, vaya, haya, sepa, esté, dé), demais tempos (-ra/-se a partir do perfeito, futuro arcaico), gatilhos (creer x no creer, quizás, si sem presente do subjuntivo), imperativo afirmativo e negativo por pessoa, oito irregulares de tú, ênclise/próclise, levantémonos/sentaos/idos, le→se, e os dois itens resolvidos (gabaritos C e A conferem) conferidos; formas corretas. Parecer antigo atendido. Corrigido: na tabela em português 'hubiera o hubiese saltado' → 'hubiera ou hubiese saltado'. Sem COSTURA; mapa e Para fixar coerentes. Fixação: 8 questões resolvidas, gabaritos conferem.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achado conferido: 0 corrigidos, 0 retiradas, 0 adiados, 1 falso, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-espanhola.md.
