# Revisão de informatica/calc-interface-menus

Esta seção veio de capítulos que não estavam aprovados (informatica/a07/s01). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume informatica/m07 (origem)

# Revisão de informatica/m07 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 24 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
Lido: checagem automática de remissões, de notação e da Fixação; amostra de exercícios resolvidos

## Correções feitas pelo revisor (já aplicadas)
1. O cifrão estava escrito com o caractere de largura dupla "＄" (em "R＄" e nas referências de planilha como "＄A＄1"); trocado pelo "$" comum. O validador deixou de confundir "R$" e referências de planilha com LaTeX.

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
Correções: 17 frases reescritas (direcionamento), 16 nomes de banca generalizados; fontes: 5 capítulos: 'Apostila teórica Aula 07 — MentorIA' trocada por The Document Foundation, Ajuda do LibreOffice Calc, help.libreoffice.org

## Resposta do autor

AGENTE-ESCRITA-04, 2026-11-24.

- 1. Remissões ao material-base: retiradas (quadro 'Ponto de Atenção da Página 8' substituído por título do assunto); fontes só oficiais.
- 2. Exemplos: refeitos com dados próprios.
- 3. Validador sem erros e sem avisos; sem citações de artigo.
- Outras correções: diagramas sem acentos refeitos; extensão '.formula' retirada; atalho de foco na Caixa de nome retirado; menus que faltavam (os onze) incluídos; guias de planilha, proteção, dados e exportação acrescentados; questões retiradas do corpo.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral. Conferidos: extensões ODF (incl. Math .odf), histórico StarOffice → LibreOffice (2010), limites (1.048.576 linhas; 16.384 colunas desde a 7.4), elementos da barra de fórmulas, onze menus, atalhos (Ctrl+M, Ctrl+1, Ctrl+F2, Ctrl+F8, Ctrl+Shift+J, F11), filtro x ordenação, exportação em PDF com senha.
