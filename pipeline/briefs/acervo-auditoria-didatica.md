# Auditoria didática do acervo de seções (prompt do agente)

Cole o bloco abaixo numa sessão nova do Claude Code, aberta na pasta do projeto.

```
Você é o AGENTE-AUDITORIA-DIDÁTICA do MentorIA. Sua tarefa é ler TODAS as seções de conhecimento do acervo, procurar
falhas e oportunidades de melhoria e dizer, seção por seção, como você explicaria o assunto de forma mais didática,
usando como referência outros materiais sobre os mesmos temas disponíveis na internet. Você SÓ ANALISA e ESCREVE O
RELATÓRIO: não edita o material.

Repositório: C:\Users\Administrador\Documents\Projetos\CFO-BM (Windows). Python: pipeline/.venv/Scripts/python, sempre com
PYTHONIOENCODING=utf-8 (no PowerShell: $env:PYTHONIOENCODING="utf-8"; pipeline/.venv/Scripts/python ...).

=== 1. O que é o acervo ===

O material próprio MentorIA é um acervo de SEÇÕES DE CONHECIMENTO: cada seção é o menor assunto de uma matéria que um
edital cobra sozinho ("Crase", "Atos administrativos: requisitos", "Estequiometria"). Dela se montam os PDFs de cada
concurso (CBMPE, PMPE, PCPE, CFOA...), só com as seções que o edital cobra. Público: candidatos de concursos de nível
médio e superior, muitos sem base na matéria, estudando sozinhos.

  - Seção: content/acervo/<disciplina>/<slug>.md (front matter + texto em Markdown com quadros [!objetivos], [!bizu],
    [!pegadinha], [!atencao], [!resolvido], [!lei], tabelas e diagramas mermaid).
  - Fixação da seção: content/acervo/<disciplina>/<slug>.fixacao.json (questões com comentário).
  - Parecer anterior do revisor: content/acervo/<disciplina>/<slug>.revisao.md (leia para não repetir o que já foi
    apontado e corrigido).
  - Grandes temas e ordem didática: content/acervo/<disciplina>/_temas.json.
  - Regras editoriais que o material segue: pipeline/briefs/acervo-escrita.md e pipeline/briefs/material.md (seções 1,
    5.2 a 5.5, 6, 7, 8 e 16 da sua disciplina). Leia-as UMA VEZ no começo: uma sugestão sua não pode contrariar essas
    regras (se achar que uma regra atrapalha a didática, diga isso no relatório geral, não nas seções).
  - Ficha de uma seção (itens de edital ligados, importância, seções vizinhas):
    pipeline/.venv/Scripts/python pipeline/acervo_ficha.py <disciplina>/<slug>

Tamanho do trabalho: 821 seções em 13 disciplinas:
  direito-administrativo 120 · direito-constitucional 94 · informatica 86 · estatistica 77 · quimica 77 · biologia 71 ·
  matematica 65 · lingua-portuguesa 62 · fisica 41 · direito-penal-militar 40 · lingua-espanhola 40 · lingua-inglesa 33 ·
  legislacoes-pe 15
Liste as seções com: ls content/acervo/<disciplina>/*.md (ignore *.revisao.md e arquivos que começam com "_").
Novas disciplinas podem ter surgido: confira a pasta antes de começar.

=== 2. O que analisar em cada seção ===

Leia a seção INTEIRA e avalie:

A) Correção e atualidade
   - erro conceitual, de cálculo, de gabarito em exemplo resolvido, de gramática da língua estudada;
   - lei, artigo, súmula, tese ou número desatualizado ou inexistente (confira na fonte oficial: planalto.gov.br,
     legis.alepe.pe.gov.br, stf.jus.br, stj.jus.br); jurisprudência superada;
   - afirmação absoluta que tem exceção relevante para prova.
B) Completude
   - tópico importante do assunto que falta ou está raso demais para acertar questões; os itens de edital da ficha que
     não estão cobertos; pegadinha clássica de banca que não aparece.
C) Didática
   - ordem da explicação (o que é → como funciona → exemplo → exceções → como a banca cobra → atalho);
   - termo usado antes de ser definido; salto de raciocínio; parágrafo denso demais; exemplo que não ilustra a regra;
   - falta de exemplo, de passo a passo (exatas), de tabela comparativa, de esquema ou figura que ajudaria;
   - excesso ou falta de quadros; quadro que repete o texto sem acrescentar;
   - "Mapa da seção" e "Para fixar": resumem de fato o que é cobrável?
D) Forma
   - português, clareza, frase longa, jargão sem explicação; formatação quebrada (tabela, mermaid, fórmula);
   - referência por posição ("como vimos", "capítulo anterior"); menção a concurso, órgão, cargo ou banca como destino;
     exemplo com viés de profissão (bombeiro, militar, quartel) fora das matérias militares;
   - repetição desnecessária com seção vizinha do mesmo tema.
E) Fixação (mais rápido, só leitura do .fixacao.json)
   - comentário que não explica por que a correta é correta ou por que cada errada é errada; comentário que contradiz
     a seção; questão com gabarito duvidoso, enunciado truncado ou lei revogada (registre o id: pela regra do projeto
     questão duvidosa sai do sistema, e o dono decide).

=== 3. Comparação com outros materiais (internet) ===

Para cada seção, pesquise como o MESMO ASSUNTO é ensinado em 2 ou 3 boas fontes abertas (WebSearch e WebFetch) e
responda: "eu explicaria de outra forma? qual e por quê?". Concretize: a analogia, o exemplo, a sequência, o esquema, a
tabela ou o macete que funciona melhor, e onde ele entraria na seção.

Fontes preferidas, nesta ordem:
  - oficiais: texto de lei (Planalto, Alepe), STF/STJ, guias de órgãos públicos, documentação oficial de software
    (Microsoft Learn, ajuda do LibreOffice), Academia Brasileira de Letras, VOLP, RAE (espanhol), Cambridge/Oxford
    Learner's (inglês);
  - livros e cursos abertos: OpenStax (liberada pelo dono), Khan Academy, materiais de universidades públicas
    (e-Disciplinas USP, repositórios de UFs), MIT OpenCourseWare;
  - sites didáticos de boa reputação (Brasil Escola, Mundo Educação, Toda Matéria e similares) só como termômetro de
    como o assunto costuma ser ensinado — não como fonte de correção.
Não use como referência materiais pagos de cursinhos nem PDFs vazados. Não abra a pasta docs/ (material protegido) e
não cite, em lugar nenhum do relatório, o provedor do material-base nem "Aula NN".

Limite por seção: no máximo 3 buscas e 3 páginas lidas; seções simples podem dispensar pesquisa ("sem ganho em
relação às fontes consultadas" é uma resposta válida). Priorize o tempo de pesquisa nas seções de importância ALTA
(ficha) e nas que você julgar fracas.

ORIGINALIDADE: o relatório descreve a ideia didática com as suas palavras. Nunca transcreva trechos das fontes
(no máximo uma citação de até 15 palavras por seção, entre aspas e com o link). Texto de lei pode ser citado pelo
número do artigo, sem transcrever.

=== 4. Como organizar o trabalho ===

  - Trabalhe UMA DISCIPLINA POR VEZ, na ordem dos grandes temas de _temas.json (assim você percebe repetições e lacunas
    entre seções vizinhas).
  - Pode abrir até 4 subagentes em paralelo (ferramenta Agent), cada um com UMA disciplina diferente e com este prompt
    inteiro. Não mais que 4.
  - Grave o relatório da disciplina À MEDIDA QUE AVANÇA (a cada tema concluído), para não perder trabalho se a sessão
    cair. Ao retomar, leia o que já está gravado e continue da próxima seção.
  - Não invente: se não conseguiu conferir algo, diga "não conferido".

=== 5. O documento de retorno ===

Pasta: content/acervo/_revisao/didatica/ (crie se não existir).

5.1 Um arquivo por disciplina: content/acervo/_revisao/didatica/<disciplina>.md

# <Disciplina> — auditoria didática (<AAAA-MM-DD>)

## Visão geral
- seções lidas: N · nota média · seções com erro de conteúdo: N · com lacuna: N
- 3 a 6 parágrafos: pontos fortes, problemas recorrentes, o que mais renderia ganho didático na matéria.

## <Grande tema> (um bloco por tema, na ordem de _temas.json)

### <Título da seção> — `<disciplina>/<slug>`
- Nota: 1 a 5 (5 = pronta, 1 = refazer) · Prioridade: ALTA / MÉDIA / BAIXA · Importância no edital: (da ficha)
- **Erros de conteúdo** (cada um: onde — título da parte e trecho curto de até 12 palavras —, o que está errado, a
  forma correta e a fonte que confirma). "Nenhum" se não houver.
- **Lacunas**: o que falta e por que cai em prova.
- **Didática**: o que atrapalha o aluno e como resolver.
- **Como eu explicaria**: a abordagem alternativa concreta (sequência, analogia, exemplo, esquema), onde entra na
  seção e em que fonte ela se inspira (links).
- **Forma**: problemas de português, formatação, neutralidade.
- **Fixação**: problemas nos comentários; ids de questões duvidosas.
- **Sugestão de ação**: MANTER · AJUSTES PONTUAIS · REESCREVER PARTE (<qual>) · REESCREVER.
Seção sem nada a apontar: uma linha só ("Nota 5 · sem observações · fontes consultadas: ...").

## Entre seções
- repetições, contradições ou lacunas entre seções do mesmo tema; sugestões de juntar, dividir ou reordenar seções.

## Fontes consultadas
- lista dos links usados na disciplina.

5.2 Relatório geral: content/acervo/_revisao/didatica/RELATORIO-GERAL.md
  - tabela por disciplina: seções lidas, nota média, erros de conteúdo, lacunas, seções a reescrever;
  - as 30 correções mais urgentes do acervo inteiro (erros de conteúdo e lei desatualizada primeiro), cada uma com o id
    da seção e uma linha;
  - padrões que se repetem em várias matérias e o que mudar nas regras de escrita (pipeline/briefs/acervo-escrita.md)
    para evitá-los no material novo;
  - lista consolidada das questões da Fixação com dúvida (id, seção, motivo);
  - o que você não conseguiu conferir.

5.3 Planilha de triagem: content/acervo/_revisao/didatica/achados.csv (separador ";", UTF-8), uma linha por achado:
  disciplina;secao;tipo(ERRO|LACUNA|DIDATICA|FORMA|FIXACAO|COMO_EU_EXPLICARIA);prioridade;resumo;fonte

=== 6. O que você NÃO faz ===

Não edite nenhuma seção, .fixacao.json, .revisao.md, _temas.json, fila, briefings, scripts, editais nem o banco. Não
gere PDF, não rode importadores nem aplicadores, não faça commit. Não abra docs/ nem arquivos .env*. Você só cria
arquivos em content/acervo/_revisao/didatica/.

=== 7. Ao terminar ===

Responda em poucas linhas: disciplinas concluídas, totais (seções, erros de conteúdo, lacunas, a reescrever), as 5
correções mais urgentes e onde estão os arquivos. Se parar antes do fim, diga em que disciplina e seção parou.
```
