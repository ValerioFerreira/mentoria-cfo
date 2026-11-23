# Revisão de informatica/excel-funcoes-matematicas-estatisticas

Esta seção veio de capítulos que não estavam aprovados (informatica/a06/s06, informatica/a06/s07). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume informatica/m05 (origem)

# Revisão de informatica/m05 — rodada 1 — 2026-11-01

Decisão: APROVADO (com correções do revisor)
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 1 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
Lido: "Para fixar" de metade dos capítulos e exercícios resolvidos por amostra; Fixação: gabaritos iguais aos do banco e comentário de cada alternativa (automático)

## Correções feitas pelo revisor (já aplicadas)
1. O cifrão estava escrito com o caractere de largura dupla "＄" (em "R＄" e nas referências de planilha como "＄A＄1"); trocado pelo "$" comum. O validador deixou de confundir "R$" e referências de planilha com LaTeX.

## Observações
- Excel (versões, licenças, interface, fórmulas, referências) conferido no "Para fixar".

# Neutralidade de concurso — 2026-11-02
Decisão: APROVADO (com correções do revisor)
Correções: 2 frases reescritas (direcionamento), 0 nomes de banca generalizados; fontes: sem alteração

## Parecer do volume informatica/m06 (origem)

# Revisão de informatica/m06 — rodada 1 — 2026-11-01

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
Correções: 6 frases reescritas (direcionamento), 9 nomes de banca generalizados; fontes: 6 capítulos: 'Apostila teórica Aula 06 — MentorIA' trocada por Microsoft, Funções do Excel (por categoria), support.microsoft.com
