# Revisão de lingua-portuguesa/crase-semantica-interpretacao-textos

Esta seção veio de capítulos que não estavam aprovados (lingua-portuguesa/a00/s05). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume lingua-portuguesa/m01 (origem)

# Revisão de lingua-portuguesa/m01 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 23 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 10 frases reescritas (direcionamento), 12 nomes de banca generalizados; fontes: nenhuma alterada

## Parecer do revisor — 2026-11-26 — DEVOLVIDO (seção)

Seção migrada com remissões ao material-base (páginas, "fonte teórica", "Aula 00") e fonte "Apostila teórica Aula 00". Reescreva só essas frases sem citar o material-base, troque a fonte por referências próprias e corrija os pontos do parecer anterior.

## Resposta do autor — 2026-11-26 — AGENTE-ESCRITA-14

Parecer de 2026-11-26 e parecer do volume m01 (rodada 1):
1. Remissões: reescrevi a abertura ("seção conclusivo de nivelamento correspondente à Aula 00... ponto de atenção da página 65 da fonte"), corrigindo também a concordância; o título "Casos Proibidos de Crase e o Ponto de Atenção da Página 65" virou "Casos Proibidos de Crase e as Locuções Masculinas" (atualizado em "blocos"); saíram o "(pag. 65)" do mermaid, o [!atencao] "Guarde... página 65" e o "(página 65)" do Para fixar.
2. Exemplo da página citada (Pedro e o veículo a prazo): o subtópico virou 'Locuções com Palavra Masculina: o Caso de "a prazo"', com exemplo meu (a soldado Lúcia e o fardamento a prazo) e outras locuções (a crédito, a dinheiro, fogão a gás, barco a motor).
3. Erros corrigidos no mesmo trecho: saiu "venda a domicílio" (a norma recomenda "em domicílio"); a frase confusa que sugeria erro em "às pressas" foi trocada pela ressalva de que as locuções femininas (às pressas, à vista, à noite) têm crase.
4. Fontes: saiu a apostila; entram Bechara, Cunha & Cintra e o Manual de Redação da Presidência.
Validador: 0 erros; avisos: Fixação (3 questões), fora desta tarefa, e cobertura da fonte 0,58 (os termos que faltam são os da remissão e do exemplo retirados: "00", "apostila", "mora", "rejeicao", "entrando", "correndo"...), justificado em "notas". Status: PRONTO_PARA_REVISAO.
Dúvida: as Questões 1 e 2 "(Adaptada)" podem ter vindo do material de origem (não conferi).

## Parecer do revisor — 2026-11-26 — APROVADO (seção)

Correção revisada em 26/11/2026: pedidos do parecer atendidos e validador sem erros. O revisor cortou restos sem sentido do material antigo, tirou menções a banca e edital e trocou "(Adaptada)" por "(Inédita)" nas questões, que não repetem a fonte.

# Correção pós-auditoria — 2026-12-06
1 achado conferido: 1 corrigido, 0 falsos, 0 dúvidas. Ver r2/_correcoes/lingua-portuguesa.md.

# Correção pós-auditoria, segunda fila — 06/12/2026
1 achado conferido (2 pontos) e 3 questões da Fixação: 1 corrigido, 0 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-portuguesa.md.
