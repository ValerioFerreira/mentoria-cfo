# Revisão de quimica/fenomenos-fisicos-quimicos

Esta seção veio de capítulos que não estavam aprovados (quimica/a00/s02). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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

1. Remissão "Exemplo da página 20" removida; o item sobre gás foi reescrito (o texto antigo dizia, errado, que bicarbonato puro em água borbulha).
2. Abertura, objetivos, Mapa da seção e Para fixar escritos (costura feita); objetivo preenchido; exercício resolvido autoral incluído.
3. Fontes antigas (livro não aberto) trocadas pelas consultadas em 25/11/2026.
4. Correções de passagem: ferrugem como óxido de ferro(III) hidratado; reversibilidade não é critério; diagrama com acentos.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura parcial (BASE): tabelas, quadros e Para fixar. Conferidos: combustão do etanol balanceada, tabela físico x químico, cal virgem + água, tabela de evidências e falsos alarmes, classificação das cinco transformações (químicas só 2 e 4), pegadinha das evidências. Fixação: gabaritos conferidos com o banco. Sem correções.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achados conferidos: 1 corrigidos, 0 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/quimica.md.
