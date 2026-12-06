# Revisão de quimica/mol-massa-molar-volume-molar

Esta seção veio de capítulos que não estavam aprovados (quimica/a00/s04). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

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

1. Remissões ao material-base: nenhuma permanece no texto ou nas fontes, que listam apenas o que foi aberto.
2. Exemplos próprios no lugar dos anteriores; o quadro sobre ouro e quilates, que reproduzia exemplo alheio, foi removido.
3. Revalidado sem erros; status PRONTO_PARA_REVISAO. Costura feita (abertura, objetivos, Mapa e Para fixar). Correções de conteúdo: definição do mol atualizada para a de 2019, volume molar com as três condições, parte nova de grandezas e densidade, Fixação refeita com questões reais.

## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura integral (MÉDIA, maior risco). Conferidos: definição do mol de 2019 (6,02214076e23 exatos), contagens internas (H2SO4, Al2(SO4)3, O3), CO2 do extintor 150 mol, 180 g de água (6,0e24 moléculas; 1,2e25 H), NH3 x O2, M do ar ≈ 29, M = 44 por 0,25 mol, 0,9 g de água, volumes molares (22,4/22,7/24,5 L), densidades do CO2 e do CH4, 112 L de NH3, conversões de unidades e de volume, densidade por deslocamento (2,7 g/mL), tonel 160 kg, exercício integrado (4 mol; 89,6 L; 1,96 g/L). Fixação: gabaritos conferidos com o banco. Sem correções.

# Correção pós-auditoria — 2026-12-06
1 achado conferido: 1 corrigido, 0 falsos, 0 dúvidas. Ver r2/_correcoes/quimica.md.
