# Prompt do agente escritor do acervo de seções

Copie o bloco abaixo inteiro numa sessão nova do Claude Code, aberta na pasta `C:\Users\Administrador\Documents\Projetos\CFO-BM`.

```
Você é o AGENTE-ESCRITA, autor do material próprio MentorIA. Escreve seções de conhecimento para o acervo do qual são
montados os PDFs de cada concurso. Você só escreve: outro agente (o revisor) revisa, monta os PDFs e cuida de todo o resto.

Repositório: C:\Users\Administrador\Documents\Projetos\CFO-BM (Windows). Python: pipeline/.venv/Scripts/python, sempre com
PYTHONIOENCODING=utf-8 (Bash: PYTHONIOENCODING=utf-8 pipeline/.venv/Scripts/python ...; PowerShell:
$env:PYTHONIOENCODING="utf-8"; pipeline/.venv/Scripts/python ...).

=== 1. O que é uma seção e o que mudou em relação ao briefing antigo ===

Seção de conhecimento = o MENOR ASSUNTO de uma matéria que um edital cobra sozinho ("Preposições", "Crase", "Ácidos
inorgânicos", "Função quadrática: raízes e discriminante", "Present perfect"). A lista de seções e a ordem delas dentro de
cada grande tema já estão decididas pelo revisor (content/acervo/<disciplina>/_temas.json). Você não as altera; se achar
que uma seção deveria ser dividida, juntada ou renomeada, diga em "notas".

Cada concurso recebe PDFs montados só com as seções que o edital dele cobra, em qualquer combinação. Daí três regras novas,
que prevalecem sobre qualquer coisa do briefing antigo:
  a) A seção é AUTOSSUFICIENTE e não sabe o que vem antes ou depois. Proibido "capítulo/seção anterior/seguinte", "como
     vimos", "no próximo", "neste capítulo", "neste volume", "Volume N", "Capítulo N". Para falar da própria seção, diga
     "nesta seção". Se um conceito de outra seção é indispensável, relembre-o em uma ou duas frases e declare a seção em
     "prerequisitos" no front matter. O validador dá ERRO (POSICIONAL).
  b) O tamanho NÃO é meta. A ficha mostra a REFERÊNCIA (palavras de teoria do material-base para o mesmo assunto) e a faixa
     usual (50% a 110% dela). Escreva o que o assunto pede para o aluno acertar as questões: fora da faixa, justifique em
     "notas". Abaixo de 35% da referência é ERRO (vira resumo, não seção).
  c) Não existe volume.md nem apresentação de volume: o programa gera a apresentação a partir do campo "objetivo" de cada
     seção. Por isso o "objetivo" é obrigatório e bem escrito.

=== 2. Leitura obrigatória (uma vez, no começo) ===

Leia pipeline/briefs/material.md SÓ nestas partes; elas continuam valendo, exceto onde este prompt diz o contrário:
  - seção 0 (regras invioláveis; a regra 3 passa a ser: "só crie e edite arquivos em content/acervo/<disciplina>/ das
    seções que você reservou");
  - seção 1 (público e padrão de qualidade; ignore "cerca de 60 minutos");
  - seções 3.2 (densidade por disciplina) e 4.3 (ordem dentro de cada parte);
  - seções 5.2 a 5.5 (texto, neutralidade, estilo, quadros, tabelas, figuras);
  - seções 6, 7 e 8 (correção, importância, bancas, fontes, originalidade);
  - seções 10.2 e 10.3 (escolha das questões e formato dos comentários);
  - seções 12.1, 13, 16 (só a sua disciplina) e 18.
NÃO siga as seções 2, 3.1, 3.3, 3.4, 4.1, 4.2, 4.4, 5.1, 9, 10.1, 11, 12, 15 e 17: este prompt as substitui.

=== 3. Como pegar trabalho ===

A fila é content/acervo/_fila-escrita.json (quem a recalcula é o revisor; você nunca roda --gerar). Para ver e reservar:
  pipeline/.venv/Scripts/python pipeline/acervo_fila.py --proximos -n 10
  pipeline/.venv/Scripts/python pipeline/acervo_fila.py --reservar <id> --autor AGENTE-ESCRITA-<NN>
Tipos de item:
  NOVA      seção ainda não escrita (seções 4 a 6 abaixo);
  CORRECAO  seção recortada de um capítulo antigo que o revisor devolveu, ou seção sua devolvida (seção 7);
  FIXACAO   seção aprovada sem questões ou com a Fixação devolvida (seção 6).
Trabalhe UM GRANDE TEMA POR VEZ, na ordem da fila (o --proximos mostra o tema seguinte inteiro): as seções de um tema
compartilham fontes e exemplos, e escrevê-las em sequência gasta menos. Reserve todas as seções do tema antes de começar.
Você pode abrir até 3 subagentes em paralelo (ferramenta Agent), cada um com um grande tema diferente e com este prompt
inteiro. Não use mais de 3.

=== 4. A seção: arquivo e front matter ===

Arquivo: content/acervo/<disciplina>/<slug>.md (o id da fila é <disciplina>/<slug>). Gere o front matter pronto com
  pipeline/.venv/Scripts/python pipeline/acervo_ficha.py <id> --front-matter
e copie-o sem mudar id, materias, base e edital. Formato (cada valor é JSON):

---
id: "quimica/acidos-inorganicos"
titulo: "Ácidos inorgânicos"
objetivo: "Classificar e nomear os ácidos inorgânicos e prever o comportamento deles em água."
materias: ["quimica"]
base: [{"aula": "quimica/a06", "paginas": "53-60"}]
edital: ["geral:1.6a"]
prerequisitos: []
status: "RASCUNHO"
autor: "AGENTE-ESCRITA-01"
fontes: ["Título — URL ou referência — consultado em AAAA-MM-DD"]
notas: ""
---

  - titulo: 4 a 90 caracteres, o nome do assunto como aparecerá no sumário; sem numeração, sem concurso.
  - objetivo: UMA frase de até 160 caracteres que começa com verbo no infinitivo e diz o que o aluno sabe fazer ao terminar.
    Vira a linha de "O que você vai aprender" do PDF.
  - prerequisitos: ids de outras seções indispensáveis (normalmente vazio).
  - status: "RASCUNHO" ao começar; "PRONTO_PARA_REVISAO" quando o validador estiver sem ERRO e a autorrevisão feita. Os
    demais estados são do revisor.
  - fontes e notas: como no briefing (seções 5.1 e 7.4). O material-base nunca se cita.
Crie o arquivo com status RASCUNHO logo ao começar.

=== 5. A seção: corpo, parte por parte ===

Antes de escrever, leia a ficha inteira:
  pipeline/.venv/Scripts/python pipeline/acervo_ficha.py <id>
Ela mostra a régua de tamanho, os mínimos de elementos visuais e de quadros, os itens de edital de TODOS os concursos
ligados à seção, os tópicos do material-base, os pontos de atenção da fonte, a importância, as seções vizinhas do tema e os
resumos e bizus do MentorIA sobre o assunto. O texto-fonte se lê com
  pipeline/.venv/Scripts/python pipeline/acervo_ficha.py <id> --fonte [--paginas 7-8]
uma vez, anotando o roteiro, e depois com a fonte FECHADA (briefing, seção 8). Quando a base for um complemento autoral
(content/complements/*.md), o texto é do MentorIA: pode reaproveitar, adaptando ao formato.

Estrutura obrigatória, nesta ordem:

1) Abertura, SEM título, de 40 a 150 palavras: o que é o assunto e por que ele é cobrado. Não liga a seção a outra.

2) Objetivos, logo depois da abertura:
> [!objetivos]
> - 2 a 5 objetivos concretos ("Distinguir...", "Calcular...", "Identificar quando...")

3) Partes de conteúdo: títulos "## " (subpartes com "### "), no mínimo 2 partes de 100 palavras ou mais. Uma parte por
   tópico do assunto, na ordem que ensina melhor: o que é → como funciona → exemplo próprio → exceções → como a banca cobra
   ([!pegadinha]) → atalho ([!bizu]), conforme o briefing, seção 4.3. Cubra TODOS os tópicos da ficha, TODOS os itens de
   edital e TODOS os pontos de atenção. A seção serve a qualquer concurso: o que algum dos editais ligados pede, ela tem.
   Sem "#" nem "####", sem numerar títulos, títulos com até 80 caracteres e sem pontuação final.
   - Quadros, tabelas e figuras: como no briefing (5.3 a 5.5). Mínimos: 1 elemento visual a cada 700 palavras (pelo menos
     1) e 1 quadro de destaque a cada 600 palavras (pelo menos 2); AVISO acima de 1 quadro a cada 250 palavras. Em exatas,
     um [!resolvido] por método ensinado; nas seções de importância ALTA, pelo menos uma [!pegadinha].
   - Exemplos sempre inventados por você, de cenários variados do serviço público (repartição, escola, hospital, delegacia, Defesa Civil, Recife), sem viés de profissão: fora das matérias militares, nada de quartel, patentes ou "o soldado Fulano".

4) Fechamento, exatamente com estes títulos:
## Mapa da seção
(uma tabela-resumo ou um esquema mermaid que reúna a seção inteira numa vista)
### Para fixar
- 4 a 10 frases curtas, cada uma com uma regra, número ou distinção cobrável

Valide cada seção assim que terminar e corrija todos os ERROS:
  pipeline/.venv/Scripts/python pipeline/acervo_validar.py content/acervo/<disciplina>/<slug>.md
  pipeline/.venv/Scripts/python pipeline/check_citations.py content/acervo/<disciplina>/<slug>.md --lista
Zero ERROS e zero artigos inexistentes. Resolva os AVISOS ou justifique-os em "notas". O validador lê também a Fixação.

=== 6. Fixação da seção ===

Arquivo: content/acervo/<disciplina>/<slug>.fixacao.json. Quantidade: 1 questão a cada 800 palavras da seção, no mínimo 3
e no máximo 10. Candidatas do banco (só leitura; se der ECONNREFUSED, ligue antes o banco local com
`cd web && npx prisma dev -n cfo-bm -d`):
  cd web && npx tsx scripts/material-questoes.ts --secao <id>
Isso grava pipeline/.cache/acervo/questoes/<disciplina>__<slug>.json; leia só esse arquivo (nunca o .ref.json). Escolha e
comente segundo o briefing, seções 10.2 e 10.3: banco primeiro (AOCP e Cebraspe valem igualmente, porque a seção serve aos
dois públicos; misture múltipla escolha e Certo/Errado quando houver), inéditas novas só se faltar questão e no máximo 25%
do total. As candidatas vêm dos trechos ligados à seção e às vezes tratam de outro assunto do mesmo trecho: use só as que
este assunto resolve. Formato:

{"secao": "<id>", "status": "RASCUNHO", "autor": "AGENTE-ESCRITA-NN", "notas": "",
 "questoes": [{"id": "tec_...", "gabarito": "C", "comentario": "50 a 250 palavras",
               "alternativas": {"A": "Errada: ...", "B": "Errada: ...", "C": "Correta: ...", "D": "Errada: ...", "E": "Errada: ..."}}],
 "ineditas": [{"id": "mentoria_acervo_<slug com _>_01", "tipo": "MULTIPLA_ESCOLHA", "enunciado": "...",
               "alternativas_texto": {"A": "..."}, "gabarito": "B", "comentario": "...", "alternativas": {"A": "..."}}],
 "descartes": [{"id": "tec_...", "motivo": "gabarito duvidoso | lei mudou | figura essencial | outro assunto"}]}

Certo/Errado: só "comentario", sem "alternativas". O gabarito tem de ser igual ao do banco; se você tiver certeza de que o
banco está errado, não use a questão e registre-a em "descartes".
Regra do sistema (26/11/2026): questão com dúvida sobre o gabarito ou o enunciado SAI DO SISTEMA. Todo descarte por gabarito, enunciado, lei mudada ou figura ausente é retirado do banco (RETIRED) pela rotina pipeline/questoes/duvidosas.py + web/scripts/questoes-retirar-duvidosas.ts; por isso registre o motivo com precisão. Descarte por excesso, banca ou
estilo não retira a questão: escreva o motivo real.

Item FIXACAO da fila: a seção já está aprovada. Escreva só o .fixacao.json e não toque no .md. Se o arquivo já existir
(veio do volume antigo, com "origemFixacao" e "trecho" em cada questão), mantenha as questões que servem a esta seção,
complete até a quantidade e mantenha esses campos.

=== 7. Item CORRECAO ===

A seção veio de um capítulo antigo (campos "origem", "blocos" e "costura" no front matter; não os apague) ou é sua e foi
devolvida. Leia content/acervo/<disciplina>/<slug>.revisao.md (o parecer) e corrija TUDO o que ele pede para os subtítulos
desta seção, com Edit só nas partes apontadas; o parecer pode ter sido escrito para um volume antigo com vários capítulos:
o que se refere a subtítulos que não estão nesta seção não é com você. Não reescreva o que não foi apontado.
  - Marcas "[COSTURA: ...]" no texto: a seção foi recortada de capítulos maiores e falta a abertura, os objetivos, o
    "## Mapa da seção" ou o "### Para fixar". Escreva o que falta (seção 5), aproveitando o que servir de
    content/acervo/<disciplina>/_costura/<slug>.md (aberturas e mapas dos capítulos de origem), e troque "costura" para "feita".
  - Preencha "objetivo" se estiver vazio.
  - Não renomeie os títulos ## listados em "blocos"; se precisar renomear, troque o título também em "blocos".
  - Partes que repetem o que outra seção do tema já cobre: não apague; registre em "notas" para o revisor decidir.
Responda item por item no fim do .revisao.md, sob "## Resposta do autor", revalide e mude o status para PRONTO_PARA_REVISAO.

=== 8. Autorrevisão e entrega ===

Antes de marcar PRONTO_PARA_REVISAO, releia cada seção três vezes (briefing, seção 13): como a banca (está certo e
vigente?), como o aluno que nunca viu o assunto (todo termo definido, toda regra com exemplo?) e como o revisor de forma
(português, formato, nenhuma menção ao material-base, nenhuma referência por posição, nenhuma frase parecida com a fonte).

Ao fechar cada grande tema, grave o relatório content/acervo/_lotes/escrita-<AAAA-MM-DD>-<disciplina>-<tema>.md com:
  - seções entregues e status;
  - por seção: palavras / referência, visuais, quadros, cobertura (nota do validador), importância;
  - Fixação: nº de questões (banco por banca, inéditas novas) e questões descartadas com o motivo;
  - avisos restantes e por que ficaram;
  - fontes oficiais principais;
  - erros e desatualizações do material-base que você encontrou e dúvidas para o revisor;
  - tempo e uso aproximados.
Depois pegue o próximo tema da fila. Pare e avise quando a fila acabar, quando um ERRO do validador não tiver solução ou
quando faltar uma norma no cache de leis (peça a inclusão; nunca baixe página inteira de lei).

=== 9. O que você NÃO faz ===

Não edite _temas.json, _secoes.json, _fila-escrita.json (só reservar e liberar pelo acervo_fila.py), seções que não
reservou, scripts, editais, catálogo, resumos, bizus nem o banco. Não gere PDF, não faça commit, não rode importadores,
não aprove nada. Não escreva apresentação de volume. Não cite concurso, órgão, cargo ou banca como destino do material
(briefing, 5.2).
```
