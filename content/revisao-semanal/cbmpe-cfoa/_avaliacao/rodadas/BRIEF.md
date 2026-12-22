# Avaliação do PDF de revisão semanal do CFOA: briefing comum aos 3 revisores

**Objeto.** `C:/Users/Administrador/Documents/Projetos/CFO-BM/material-pdf/revisao/cfoa.pdf` (138 páginas no arquivo, 116,6 de leitura). Cobre o edital inteiro da seleção interna para 2º Tenente do Quadro de Oficiais de Administração (CFOA) do Corpo de Bombeiros Militar de Pernambuco: 100 questões, edital-base de 2023, sem data de prova e sem banca definida. O público é de praças já em serviço. O aluno lê tudo em 7 dias (~17 páginas por dia, cerca de 1 h) e relê toda semana. É o mesmo produto do PDF do CFO BM (`material-pdf/revisao/cfo-bm.pdf`), que já passou por esta avaliação em 14/12/2026 (relatório em `content/revisao-semanal/cbmpe-oficial/_avaliacao/2026-12-14.md`: leia-o antes, para não repetir achados já tratados e para conhecer o padrão).

**Mapa do PDF (páginas):** 1–4 capa, como usar, roteiro e sumário · Dia 1: Direito Administrativo 5–12, Língua Portuguesa 13–23 · Dia 2: Direito Constitucional 24–32, Língua Portuguesa 33–41 · Dia 3: Direito Penal Militar 42–53, Direitos Humanos 54–59 · Dia 4: Legislações PE 60–69, Direito Processual Penal Militar 70–79 · Dia 5: Direito Administrativo 80–91, Legislações PE 92–97 · Dia 6: Direito Constitucional 98–105, Administração 106–117 · Dia 7: Direito Administrativo 118–132, Raciocínio Lógico 133–138.

**Temas reaproveitados do CFO BM** (lista em `content/revisao-semanal/cbmpe-cfoa/_reuso.json`; a fonte deles está em `content/revisao-semanal/cbmpe-oficial/`): podem ser avaliados, mas marque o achado como "REUSO", porque a correção passa pelo fluxo do CFO BM e vale para os dois PDFs. Os demais 30 temas são novos (fonte em `content/revisao-semanal/cbmpe-cfoa/<disciplina>/<tema>.md`, com a decisão de cada seção no `.ficha.json`).

**Regras do produto:**
- Neutro: não cita banca, curso, "aula", material-base nem plano.
- Sem emoji e sem remissão a outro material.
- Português correto.
- Cada tema tem: um mapa com ramos que apontam para cartões ("→ cartão N"), cartões numerados com selo "CAI MUITO" quando é o caso, quadros, "Não confunda" e no máximo um "foco".
- Orçamento de páginas por tema aprovado pelo dono (`content/revisao-semanal/cbmpe-cfoa/_orcamento.json`); cada tema ocupa 95–110% do seu. Sugestão que exige mais espaço deve dizer de onde sai o espaço (ou que precisaria de OK do dono).
- O conteúdo de cada tema só pode vir das seções do acervo listadas no front matter (`content/acervo/<disciplina>/<seção>.md`). Assunto que falta no acervo é achado do tipo "lacuna do acervo", não do PDF.
- Corrija o .md, não o PDF (mas nesta avaliação ninguém corrige nada: só propõe).

**Como ler:**
- Texto: `pipeline/.venv/Scripts/python` com `import pymupdf; d=pymupdf.open(...); d[i].get_text()`. Defina `PYTHONIOENCODING=utf-8`.
- Imagem, para conferir o layout: `d[i].get_pixmap(dpi=70).save(...)` numa pasta sua do scratchpad, depois abra a imagem com a ferramenta Read.
- Leis: `pipeline/.venv/Scripts/python pipeline/leis.py art <chave> <num>` mostra o texto oficial em cache (rode `pipeline/leis.py` sem argumentos para ver as chaves). `pipeline/check_citations.py <arquivo.md> --lista` confere se os artigos citados existem.
- Dúvidas já registradas para revisão humana: `HISTORICO.md` §22 ("Dúvidas de conteúdo para revisão humana (CFOA)"). Não as repita; confirme ou derrube, se puder.
- **Não leia nada em `docs/`**: são PDFs protegidos.

**O que procurar:**
1. Erro de conteúdo: fato, número, artigo, prazo, quórum, pena, regra gramatical, conta.
2. Ambiguidade ou frase que um aluno leria errado.
3. Omissão grave de assunto que costuma cair.
4. Problema didático: mapa que não ajuda, cartão denso demais, ordem ruim, falta de exemplo, repetição entre temas.
5. Layout: corte feio de página, tabela quebrada, caractere estranho, espaço desperdiçado, hierarquia visual.
6. Coerência: mesma coisa dita de dois jeitos, contradição entre temas ou entre disciplinas (inclusive com o PDF do CFO BM).
7. Melhorias de alto impacto e baixo custo, inclusive no produto (capa, como usar, roteiro, sumário).

**Classificação de cada achado:**
- identificador (A1, A2…; B1…; C1…);
- severidade **CRÍTICO** (erro que faz errar questão), **IMPORTANTE** ou **MENOR**;
- página do PDF e arquivo `.md` (com "REUSO" quando for o caso);
- trecho curto citado, até 15 palavras;
- correção proposta (texto pronto, quando couber);
- grau de certeza: alto, médio ou baixo, e a fonte da conferência (artigo no cache, conta refeita…).

Sem certeza, não invente: marque "verificar". Prefira poucos achados sólidos a muitos fracos. Termine com notas de 0 a 10 para Conteúdo, Didática e Layout e com as 3 melhorias que você faria primeiro.

**Rodada 2 (debate).** Depois que os três entregarem, cada um recebe os relatórios dos outros dois, confere cada achado no PDF, na lei ou nos dados e dá um veredito: CONCORDO, DISCORDO ou AJUSTO (com o motivo e a fonte). Pode trazer achado novo que o debate revelou.

**Proibido:**
- alterar qualquer arquivo do projeto, exceto gravar o seu relatório nesta pasta (`content/revisao-semanal/cbmpe-cfoa/_avaliacao/rodadas/`);
- publicar qualquer coisa;
- usar a internet para baixar arquivos.
