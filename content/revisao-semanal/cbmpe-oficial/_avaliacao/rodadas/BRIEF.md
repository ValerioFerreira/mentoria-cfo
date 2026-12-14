# Avaliação do PDF de revisão semanal do CFO BM: briefing comum aos 3 revisores

**Objeto.** `C:/Users/Administrador/Documents/Projetos/CFO-BM/material-pdf/revisao/cfo-bm.pdf` (276 páginas). Ele cobre o edital inteiro do concurso de 2º Tenente do Corpo de Bombeiros Militar de Pernambuco (banca Instituto AOCP, prova em 28/02/2027) em mapas mentais e cartões. O aluno lê tudo em 7 dias (~32 páginas por dia, ~1 h 45 min) e relê toda semana. Inglês e Espanhol são alternativos.

**Regras do produto:**
- Neutro: não cita banca, curso, "aula", material-base nem plano.
- Sem emoji e sem remissão a outro material.
- Português correto.
- Cada tema tem: um mapa com ramos que apontam para cartões ("→ cartão N"), cartões numerados com selo "CAI MUITO" quando é o caso, quadros, "Não confunda" e no máximo um "foco".
- A fonte de cada tema é `content/revisao-semanal/cbmpe-oficial/<disciplina>/<tema>.md`. Corrija o .md, não o PDF.

**Como ler:**
- Texto: `pipeline/.venv/Scripts/python` com `import pymupdf; d=pymupdf.open(...); d[i].get_text()`. Defina `PYTHONIOENCODING=utf-8`.
- Imagem, para conferir o layout: `d[i].get_pixmap(dpi=70).save(...)`, depois abra a imagem com a ferramenta Read.
- Leis: `pipeline/.venv/Scripts/python pipeline/leis.py art <chave> <num>` mostra o texto oficial em cache. `pipeline/check_citations.py <arquivo.md>` confere se os artigos citados existem.
- **Não leia nada em `docs/`**: são PDFs protegidos.

**O que procurar:**
1. Erro de conteúdo: fato, número, artigo, fórmula, regra gramatical ou tradução.
2. Ambiguidade ou frase que um aluno leria errado.
3. Omissão grave de assunto que costuma cair.
4. Problema didático: mapa que não ajuda, cartão denso demais, ordem ruim, falta de exemplo.
5. Layout: corte feio de página, tabela quebrada, caractere estranho, espaço desperdiçado, hierarquia visual.
6. Coerência entre partes: mesma coisa dita de dois jeitos, contradição entre disciplinas.
7. Melhorias de alto impacto e baixo custo.

**Classificação de cada achado:**
- severidade **CRÍTICO** (erro que faz errar questão), **IMPORTANTE** ou **MENOR**;
- página do PDF;
- trecho curto citado, até 15 palavras;
- correção proposta;
- grau de certeza: alto, médio ou baixo.

Sem certeza, não invente: marque "verificar". Prefira poucos achados sólidos a muitos fracos.

**Proibido:**
- alterar qualquer arquivo do projeto (só leitura);
- publicar qualquer coisa;
- usar a internet para baixar arquivos.

Grave a saída só na pasta `C:/Users/Administrador/AppData/Local/Temp/claude/s/630409861241/scratchpad/avaliacao/`.
