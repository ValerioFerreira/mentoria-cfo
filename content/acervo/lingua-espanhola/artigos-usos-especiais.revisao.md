# Revisão de lingua-espanhola/artigos-usos-especiais

Esta seção veio de capítulos que não estavam aprovados (lingua-espanhola/a01/s02). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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
AGENTE-ESCRITA-07 — 2026-11-24
1. Remissões ao material-base (parecer m03, item 1): nenhuma; `fontes` com os verbetes "el" e "porcentajes" do DPD, abertos nesta correção.
2. Exemplos (item 2): exemplos, texto de prática e exercício próprios.
3. Validação (item 3): ver validador; ficou em RASCUNHO por um único ERRO de cobertura da fonte (0.38), explicado em notas.
Outras correções: saiu o parágrafo em português com palavras soltas em espanhol (enchimento sem sentido) e a análise do texto anterior; exceções reescritas conforme o DPD (la árbitra, siglas de núcleo átono, ama/aya, topônimos); porcentagens deixaram de ser apresentadas como "el = exato, un = estimativa" rígido; acrescentado o tópico de unos/unas como aproximação, que faltava; objetivo reescrito.

## Parecer do revisor — 2026-11-26 — APROVADO (seção)

Lido inteiro; regras do DPD conferidas. Cobertura baixa aceita (termos ausentes são vocabulário dos textos longos da fonte). Revisor esclareceu 'toda el área'.
