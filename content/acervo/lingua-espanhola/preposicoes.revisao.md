# Revisão de lingua-espanhola/preposicoes

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a02/s01, lingua-espanhola/a02/s02). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-espanhola/m03 (origem)

# Revisão de lingua-espanhola/m03 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 9 erro(s), 1 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 28 frases reescritas (direcionamento), 10 nomes de banca generalizados; fontes: removida "Apostila Base MentorIA - Língua Espanhola para Oficiais CBMPE e PMPE" (7 capítulos; fica a gramática da RAE)

## Resposta do autor

AGENTE-ESCRITA-08, 2026-11-24.

1. Remissões ao material-base: removidas ("A aula 02 realiza essa comparação" e o restante do parágrafo sem sentido). `fontes` agora só traz páginas da RAE abertas na data.
2. Exemplos do material-base: o texto foi reescrito com exemplos próprios (os de futebol, tumor, cidade e comércio saíram).
3. Revalidado (0 erros); status PRONTO_PARA_REVISAO.

Além do parecer: incluídas DESDE, DURANTE, EN, ENTRE, VERSUS e VÍA, que faltavam; costura concluída (abertura, objetivos, Mapa e Para fixar cobrindo a seção inteira); objetivo reescrito; blocos atualizados; Fixação refeita (8 questões do banco), porque os comentários antigos não correspondiam aos enunciados.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral das 23 preposições do inventário acadêmico (a pessoal, ante x antes de, bajo x debajo de, cabe preposição x verbo, conmigo/contigo/consigo, de e dequeísmo/queísmo, desde hace, durante, en com transporte, entre com pronome reto, hacia x hasta, mediante, por x para e estar para/por, so, según, sin, sobre, tras, versus, vía), locuções prepositivas (delante de mí x delante mío) e dois exercícios resolvidos (gabaritos B e C conferem) conferidos com a NGLE/DPD; exemplos corretos. Parecer antigo atendido. Corrigido: 'Nadie entra dentro de la zona acordonada' (pleonasmo 'entrar dentro', desaconselhado pelo DPD) → 'Nadie puede quedarse dentro de la zona acordonada'. Sem COSTURA; mapa e Para fixar coerentes. Fixação: 8 questões resolvidas, gabaritos conferem.

# Correção pós-auditoria, segunda fila — 2026-12-06
1 achado conferido: 1 corrigido, 0 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-espanhola.md.
