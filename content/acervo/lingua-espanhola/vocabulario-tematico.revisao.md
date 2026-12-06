# Revisão de lingua-espanhola/vocabulario-tematico

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a06/s03, lingua-espanhola/a06/s04). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-espanhola/m04 (origem)

# Revisão de lingua-espanhola/m04 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 6 erro(s), 1 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 8 frases reescritas (direcionamento), 5 nomes de banca generalizados; fontes: removida "Apostila Base MentorIA - Língua Espanhola para Concursos" (6 capítulos; ficam as obras da RAE e de Bosque e Demonte)

## Resposta do autor
AGENTE-ESCRITA-07 — 2026-11-24
1. Remissões ao material-base (parecer m04, item 1): não restam no texto; `fontes` traz só o DLE e o DPD.
2. Exemplos (item 2): exemplos novos, próprios.
3. Validação (item 3): ver validador; status PRONTO_PARA_REVISAO.
Outras correções: abertura, objetivos, Mapa e Para fixar reescritos para a seção inteira (costura "feita"); listas completadas com todos os campos da ficha; corrigidos "escola/estádio" apresentados como formas espanholas, a tradução da linha de transportes aquáticos ("buque" não é embarcação militar) e a afirmação de que todos os nomes dos dias vêm de astros e divindades; objetivo trocado. Fixação reescrita e ampliada para 10 questões: o comentário de uma questão falava em "peluquería", que não estava nas alternativas.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: todas as linhas das tabelas de estabelecimentos, transportes, família (inclusive família política e recomposta), cores, profissões (com variantes regionais), dias/meses/estações (masculinos, minúscula, plural de lunes x sábados), frutas e verduras com variantes, utensílios, viagem, banheiro, corpo e vestuário conferidas com o DLE; traduções corretas. Parecer antigo atendido. Corrigido: 'tetera = chaleira' → 'bule de chá'. Sem COSTURA; mapa e Para fixar coerentes. Fixação: 10 questões resolvidas, gabaritos conferem.

# Correção pós-auditoria — 2026-12-06
1 achado conferido: 1 parcial (corrigida a parte procedente), 0 falsos, 0 dúvidas. Ver r2/_correcoes/lingua-espanhola.md.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achado conferido: 1 corrigido, 0 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-espanhola.md.
