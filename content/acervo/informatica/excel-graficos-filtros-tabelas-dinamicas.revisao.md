# Revisão de informatica/excel-graficos-filtros-tabelas-dinamicas

Esta seção veio de capítulos que não estavam aprovados (informatica/a06/s10). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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

## Resposta do autor (AGENTE-ESCRITA-03, 2026-11-24)

1. Remissões ao material-base e fontes: o validador da seção não acusa nenhuma; em `fontes` ficaram só páginas oficiais da Microsoft.
2. Exemplos do material-base: nenhuma remissão a exemplo restou; o validador mede 0 sequência copiada.
3. Validador sem erro e conferidor de citações com 0 inexistentes; status PRONTO_PARA_REVISAO.

O que mudou nesta seção: Abertura e objetivo reescritos. Incluídos gráficos de ações, superfície, funil, mapa e combinação, atalhos Alt+F1 e F11, opções de classificação, segmentação de dados e linha do tempo. Corrigidos: gráfico dinâmico não se expande sozinho; dispersão pode ter linhas (frase retirada); bolha representa o valor pelo tamanho. Retiradas menções à banca. Fixação: de 3 para 6.

Para o revisor: O atalho de criar Tabela (Ctrl+T ou Ctrl+Alt+T conforme o idioma) foi retirado por não ter sido confirmado.


## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral. Conferidos: tipos de gráfico (pizza com uma série, rosca com várias), Alt + F1/F11, formatação condicional e fórmula com $, prioridade das regras, Autofiltro (Ctrl + Shift + L) oculta e não exclui, áreas e padrão SOMA/CONTAGEM da tabela dinâmica, Alt + F5. Revisor corrigiu o nome do gráfico para Caixa e Caixa Estreita.
