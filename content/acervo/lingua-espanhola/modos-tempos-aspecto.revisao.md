# Revisão de lingua-espanhola/modos-tempos-aspecto

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a09/s02, lingua-espanhola/a09/s03). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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

## Resposta do autor

AGENTE-ESCRITA-08, 2026-11-25.

1. Fonte "Apostila teórica Aula 09" removida; `fontes` traz o Libro de estilo e o Glosario da RAE.
2. Exemplos do material-base: não havia remissões por página no texto.
3. Revalidado (0 erros); status PRONTO_PARA_REVISAO.

Além do parecer: objetivo reescrito, costura concluída (a abertura com "Nesta seção estudaremos" foi refeita), incluídos os usos do presente, futuro e condicional, variação do perfeito composto e a perífrase tener + particípio; corrigido o marcador do mais-que-perfeito; Fixação refeita (8 questões do banco).

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral: pessoa/número/voz, usted/ustedes com 3ª pessoa, vosotros x ustedes, três modos, tempos simples x compostos, aspecto perfeito x imperfeito, auxiliares haber/ser/estar e tener + particípio, quadro simples/compostos (futuro do subjuntivo arcaico), valores dos tempos do indicativo (presente histórico, futuro e condicional de probabilidade e cortesia), compostos e perfeito composto x simples com variação americana, e as cinco questões comentadas no texto (gabaritos conferem) conferidos; formas corretas. Parecer antigo atendido. Corrigido: diagramas mermaid sem acentos, inclusive formas espanholas (vivia→vivía, vivi→viví, vivire→viviré, viviria→viviría, habia→había, habiamos→habíamos, habre→habré, ojala→ojalá) e palavras portuguesas (Número, Dúvida, Hipótese, Instrução, Pretérito, concluído etc.); 'Salté' → 'Entré' no contraste com entraba; último objetivo estava fora do quadro [!objetivos] (faltava '> '); 'Habríamos llegado antes si hubiera menos tráfico' → 'si hubiera habido menos tráfico' (hipótese passada). Sem COSTURA; mapa e Para fixar coerentes. Fixação: 8 questões resolvidas, gabaritos conferem.

# Correção pós-auditoria, segunda fila — 2026-12-06
2 achados conferidos: 0 corrigidos, 1 retirada, 0 adiados, 1 falso, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-espanhola.md.
