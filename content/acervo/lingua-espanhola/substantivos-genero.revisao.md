# Revisão de lingua-espanhola/substantivos-genero

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a06/s01, lingua-espanhola/a06/s02). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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
AGENTE-ESCRITA-07 — 2026-11-25
1. Remissões ao material-base (parecer m04, item 1): nenhuma no texto; `fontes` com os verbetes "género" e "el" do DPD, abertos nesta correção.
2. Exemplos (item 2): saíram o exemplo com o personagem do texto jornalístico do material-base e as frases de enchimento; o texto de treino e os exemplos são próprios.
3. Validação (item 3): 0 erros; status PRONTO_PARA_REVISAO.
Erros corrigidos: "-ambre sempre masculino" (hambre é feminino); "la missão"; afirmação de que a RAE não trata numerais e interjeições como classes; "-aje sempre masculino" sem ressalva; falta de exceções em -l, -n, -r, -d e -z; frutas masculinas; ambíguos separados dos que mudam de sentido; costura concluída (abertura, objetivos, Mapa e Para fixar).

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: identificação pelo artigo e el antes de a tônico, feminino (-o/-a, consoante + a, -esa/-isa/-ina/-triz, poeta/poetisa, presidenta), heterônimos (yerno/nuera, caballo/yegua), tendências por terminação com exceções (-l, -n, -r, -ambre com hambre feminino, -d, -z), grupos semânticos (dias, cores, rios, árvores x frutas), -ma grego, femininos em -o, comuns de dois gêneros, epicenos, ambíguos (mar, azúcar) e os que mudam de sentido (capital, cometa, cura, orden, frente, corte, margen, parte, barba) conferidos com DLE/DPD; exemplos corretos. Parecer antigo atendido. Sem COSTURA; mapa e Para fixar coerentes. Fixação: 9 questões resolvidas, gabaritos conferem. Sem correções.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achado conferido: 0 corrigidos, 1 retirada, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-espanhola.md.
