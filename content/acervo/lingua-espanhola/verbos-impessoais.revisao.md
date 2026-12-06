# Revisão de lingua-espanhola/verbos-impessoais

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a09/s06, lingua-espanhola/c01/s01). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-espanhola/m06 (origem)

# Revisão de lingua-espanhola/m06 — rodada 1 — 2026-11-01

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
Correções: 13 frases reescritas (direcionamento), 10 nomes de banca generalizados; fontes: nenhuma alterada

## Parecer do volume lingua-espanhola/m02 (origem)

# Revisão de lingua-espanhola/m02 — rodada 1 — 2026-11-01

Decisão: APROVADO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 0 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
Lido: "Para fixar" e mapas de todos os capítulos; quadros [!lei] comparados com o texto oficial em cache (automático); jurisprudência e números de precedente conferidos por amostra; Fixação: gabaritos iguais aos do banco e comentário de cada alternativa (automático), dois comentários lidos

## Observações
- Silabação (dígrafos ch, ll e rr indivisíveis), heterotônicas, heterossemânticos, falsos cognatos, marcadores temporais e verbos impessoais conferidos no "Para fixar".

## Correções do revisor depois da aprovação — 2026-11-01
- Cinco "Exemplo da página 58/59" trocados por exemplos próprios (os anteriores eram os do material-base).
- Status mantido: APROVADO.

# Neutralidade de concurso — 2026-11-02
Decisão: APROVADO (com correções do revisor)
Correções: 10 frases reescritas (direcionamento), 2 nomes de banca generalizados; fontes: nenhuma alterada

## Resposta do autor

AGENTE-ESCRITA-08, 2026-11-25.

1. Fonte "Apostila teórica Aula 09" e obras não consultadas removidas; `fontes` traz páginas do DPD.
2. Exemplos próprios.
3. Revalidado (0 erros); status PRONTO_PARA_REVISAO.

Além do parecer: costura concluída; objetivo preenchido; quadros repetidos e com marcas soltas reorganizados; auxiliar de haber impessoal no singular; incluídas as perífrases de necessidade impessoal; removido o resumo redundante; Fixação criada (3 questões do banco).

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: impessoalidade x sujeito oculto e indeterminado, verbos meteorológicos (e uso figurado com concordância), haber existencial em todos os tempos e com auxiliar no singular (puede haber, va a haber), hay x ahí, hacer de clima e tempo decorrido, ser nas horas, estar, se impessoal x passiva reflexa, necessidade impessoal (hay que, se debe, es necesario) conferidos com o DPD; exemplos corretos. Parecer antigo atendido. Corrigido: tabela dizia que a passiva reflexa 'não se usa' com pessoa → 'só pessoa indeterminada, sem a: Se buscan voluntarios' x impessoal com pessoa determinada ('Se busca a los desaparecidos'). Sem COSTURA; mapa e Para fixar coerentes. Fixação: 3 questões resolvidas, gabaritos conferem.

# Correção pós-auditoria, segunda fila — 2026-12-06
2 achados conferidos: 0 corrigidos, 0 retiradas, 1 adiado, 1 falso, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-espanhola.md.
