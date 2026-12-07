# Revisão de quimica/materia-substancias-misturas

Esta seção veio de capítulos que não estavam aprovados (quimica/a00/s01). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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

1. Remissões ao material-base: não há mais nenhuma no texto nem em `fontes`; a referência antiga (livro não aberto nesta rodada) foi trocada pelas fontes consultadas em 25/11/2026.
2. Exemplos: o exercício resolvido antigo foi substituído por dois novos, autorais. O antigo tratava o óleo vegetal como uma substância só, o que é errado.
3. Erros corrigidos de passagem: bizu das "letras maiúsculas" (agora conta elementos), granito tratado como polifásico com quatro fases, ouro 24 quilates como 100%, gases nobres como incapazes de se ligar, diagramas sem acentos.
4. Acréscimos: distinção entre substância pura, simples e composta; misturas eutéticas e azeotrópicas (menção); soluções, coloides e suspensões; roteiro de contagem de fases.
5. Fixação refeita com quatro questões reais (AOCP) das candidatas. validador sem erros.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura parcial (MÉDIA): tabelas, quadros e Para fixar. Conferidos: fórmulas e usos das substâncias do cotidiano, matéria/corpo/objeto, tabela de pureza x simples/composta, alotropia, tabela de sistemas e fases, misturas gasosas monofásicas, solução/coloide/suspensão, pegadinhas (leite, água com gelo, ouro 18 e 24 quilates), exercícios (4 fases e 4 substâncias; 3 simples, 1 composta, 3 elementos, 1 fase). Fixação: gabaritos conferidos com o banco. Corrigido para neutralidade: objetivo que citava 'serviço de bombeiros' passou a 'segurança contra incêndios'. Observação de forma: fórmulas entre crases.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achados conferidos: 0 corrigidos, 1 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/quimica.md.
