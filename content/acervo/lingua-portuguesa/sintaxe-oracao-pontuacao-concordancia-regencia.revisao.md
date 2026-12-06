# Revisão de lingua-portuguesa/sintaxe-oracao-pontuacao-concordancia-regencia

Esta seção veio de capítulos que não estavam aprovados (lingua-portuguesa/a00/s04). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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
1. Remissões: reescrevi sem citar a origem a abertura, o objetivo de pontuação, o título "Pontuação: O Exemplo Canônico de Pedro..." (agora "Pontuação: Vírgulas aos Pares e a Quebra da Ordem Direta", atualizado em "blocos"), "Nas páginas 45, 47, 48 e 57 da fonte teórica", "Modelo de intercalação analisado na página 57", "No exemplo de Pedro (página 57)", o mapa e o Para fixar.
2. Exemplo da página citada (Pedro e o carro a prazo): substituído por frase-modelo minha ("A tenente Marta, com toda a calma, revisou, linha por linha, o relatório da vistoria, que chegara com atraso, na sexta-feira."), no texto, no [!exemplo] e no mermaid. A alternativa B da Questão 1, que reaproveitava a frase, virou "O cabo Rui, sem hesitar, entregou, a mochila de resgate ao colega." (o erro é o mesmo: vírgula entre verbo e objeto).
3. Erros de conteúdo corrigidos: a Questão 2 tinha duas corretas (D e E; "Precisa-se de novos instrumentos" está certa, e o comentário admitia isso). A E virou "Precisam-se de..." e o comentário explica o erro. No mapa, "Visar ao alvo" (errado: no sentido de mirar, o verbo é transitivo direto) virou "Visar ao bem-estar".
4. Fontes: saiu a apostila; entram Bechara, Cunha & Cintra e o Manual de Redação da Presidência.
Validador: 0 erros; 1 aviso de Fixação (3 questões), fora desta tarefa. Status: PRONTO_PARA_REVISAO.
Dúvidas para o revisor: a parte "Exemplos Práticos de Sintaxe e Termos Médicos em Textos" é uma lista de frases sem análise (TDAH, menina que joga xadrez, banheiro da delegacia, frases inglesas, chocolates) com cara de restos dos textos de questões do material de origem; recomendo cortar ou reescrever, mas não mexi porque não foi apontado. Na Questão 3, a D ("visa o bem-estar") só está errada pela regência tradicional (a seção de regência nominal admite a variante direta). Na Questão 1, a D ("avançou, pela rodovia") depende de considerar indevida a vírgula antes de adjunto adverbial curto.

## Parecer do revisor — 2026-11-26 — APROVADO (seção)

Correção revisada em 26/11/2026: pedidos do parecer atendidos e validador sem erros. O revisor cortou restos sem sentido do material antigo, tirou menções a banca e edital e trocou "(Adaptada)" por "(Inédita)" nas questões, que não repetem a fonte.

# Correção pós-auditoria, segunda fila — 06/12/2026
1 achado conferido e 3 questões da Fixação: 3 corrigidos, 0 retiradas, 0 adiados, 0 falsos, 0 dúvidas. Ver r2/_correcoes/fila2/lingua-portuguesa.md.
