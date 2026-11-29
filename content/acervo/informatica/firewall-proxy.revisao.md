# Revisão de informatica/firewall-proxy

Esta seção veio de capítulos que não estavam aprovados (informatica/a04/s03, informatica/a04/s04). O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela (lista em `blocos` no front matter).

## Parecer do volume informatica/m04 (origem)

# Revisão de informatica/m04 — rodada 1 — 2026-11-01

Decisão: DEVOLVIDO
Notas: didática 4 · densidade visual 4 · foco na prova 4 · português 4 · fixação 4
Validador (depois das correções do revisor): 5 erro(s), 0 aviso(s); conferidor de citações: 0 inexistentes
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
Correções: 7 frases reescritas (direcionamento), 0 nomes de banca generalizados; fontes: 5 capítulos: removida 'Apostila Base MentorIA - Informática para Concursos Policiais e Militares' (ficam CERT.br e Stallings)

## Resposta do autor

1. Remissões ao material-base: nenhuma restou (validador e leitura). `fontes` agora traz só a Cartilha do CERT.br e a documentação da Microsoft, consultadas nesta rodada; a obra de Stallings saiu por não ter sido aberta.
2. Costura: abertura, objetivos, Mapa da seção e Para fixar refeitos para a seção inteira; os dois exercícios resolvidos ganharam títulos distintos (atualizados em `blocos`).
3. Lacunas preenchidas: ataques internos, funções auxiliares, cuidados com o firewall pessoal, limites do filtro de pacotes, sessões do FTP, proxy como firewall, limites do NGFW e a parte **Firewall do Windows** (págs.-base que não tinham texto nesta seção; sem entrada em `blocos`).
4. Corrigidos: estatística sem fonte sobre tráfego cifrado, alcance do controle de usuário e a afirmação sobre HTTPS no proxy.


## Parecer do revisor — 2026-11-25 — APROVADO (seção)

Leitura das partes centrais (implementações, ACL e negação implícita, listas branca/negra, quatro controles, stateless x stateful, proxy x VPN x WAF, NGFW x UTM, perfis do Firewall do Windows) e do parecer anterior: remissões, fontes e costura corrigidas.
