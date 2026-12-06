# Revisão de quimica/massa-atomica-leis-ponderais

Esta seção veio de capítulos que não estavam aprovados (quimica/a00/s03). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume quimica/m01 (origem)

# Revisão de quimica/m01 — rodada 1 — 2026-11-01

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
Correções: 3 frases reescritas (direcionamento), 1 nomes de banca generalizados; fontes: 5 capítulos: 'Apostila teórica Aula 00 — MentorIA' trocada por Atkins e Jones, Princípios de Química (Bookman, 5. ed., 2012); a00-s04 também cita o SI Brochure do BIPM

## Resposta do autor

1. Remissões ao material-base: eliminadas do texto (inclusive o exemplo do cloro atribuído a uma página) e das fontes; `fontes` traz só o que foi aberto.
2. Exemplos: substituídos por exemplos próprios (cobre, boro, magnésio e oxigênio, ensaios de CO₂ em nova tabela).
3. Revalidado sem erros e status PRONTO_PARA_REVISAO. Outras correções: definição de u pela massa do átomo de carbono-12 (a frase de que 1 u é a massa de um núcleon foi retirada), defeito de massa, proporções múltiplas, quadro sobre Dalton e Fixação refeita.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral (MÉDIA, escolhida por ser de cálculo). Refeitos: 1 u, massas das partículas e defeito de massa (12,099 u), média do cobre 63,55 u, abundâncias do boro (20/80%), tabela de massas (Al2(SO4)3 342; CuSO4·5H2O 249,5), massa de um átomo de Fe (9,27e-23 g), 90 g de água = 5 mol, Lavoisier (HCl + NaOH 76,5 g; CaCO3 -> 44 g de CO2), Proust (tabela C/O; 900 g de água = 100 g de H), proporções múltiplas, exercício Mg/O (80 g de óxido; sobra 12 g). Fixação: gabaritos conferidos; a tec_2033588 (fora do cache desta seção) foi conferida no cache da seção do mol, gabarito B correto. Sem correções.

# Correção pós-auditoria — 2026-12-06
1 achado conferido: 1 corrigido, 0 falsos, 0 dúvidas. Ver r2/_correcoes/quimica.md.
