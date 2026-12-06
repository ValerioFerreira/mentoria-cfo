# Revisão de quimica/estados-fisicos-mudancas

Esta seção veio de capítulos que não estavam aprovados (quimica/a05/s02, quimica/a00/s02, quimica/a00/s04). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume quimica/m03 (origem)

# Revisão de quimica/m03 — rodada 1 — 2026-11-01

Decisão: APROVADO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 0 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
Lido: "Para fixar" de metade dos capítulos e exercícios resolvidos por amostra; Fixação: gabaritos iguais aos do banco e comentário de cada alternativa (automático)

## Observações
- Eletronegatividade, ligações e geometria (RPECV) conferidos.

# Neutralidade de concurso — 2026-11-02
Decisão: APROVADO (com correções do revisor)
Correções: 8 frases reescritas (direcionamento), 1 nomes de banca generalizados; fontes: sem alteração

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

1. Costura feita: abertura (reescrita com menos de 150 palavras), objetivos, Mapa e Para fixar cobrem a seção inteira.
2. Fontes: retirada a referência "material-base" e o livro não aberto; ficaram só fontes consultadas em 25/11/2026.
3. Bloco "Dilatação Anômala da Água e de Outros Materiais" repetia o bloco anterior: o que era novo foi incorporado e o título saiu de `blocos`.
4. Correções: antimônio retirado da lista de materiais que se expandem; azeótropo etanol-água em 95,6% em massa e 78,2 °C; temperatura de ebulição em altitude; frases truncadas ou sem sentido reescritas.
5. Acréscimos: calor sensível e latente (com exercício resolvido), pressão de vapor, curvas de aquecimento e de resfriamento, diagramas da água e do CO₂ (com exercício).
6. Fixação refeita com questões reais das candidatas.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura parcial (MÉDIA): tabelas, quadros e Para fixar. Conferidos: tabela dos estados, calores específicos e latentes da água, densidade máxima a 4 °C e iceberg, mudanças de fase, ebulição de acetona/etanol/água, altitude e panela de pressão, tabela de PF/PE (ferro, cobre, água, N2, metanol, etanol, octano, butano líquido a -4 °C, metano), resolvido das amostras A/B/C, curvas de misturas eutéticas e azeotrópicas (etanol-água 95,6% a 78,2 °C), gelo -> vapor 303 kJ, pontos notáveis da água e do CO2, leitura de caminho no diagrama, gás x vapor. Fixação: gabaritos conferidos com o banco. Sem correções.

# Correção pós-auditoria — 2026-12-06
3 achados conferidos: 2 corrigidos, 1 falso, 0 dúvidas. Ver r2/_correcoes/quimica.md.
