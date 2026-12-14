# Revisor C · rodada 2 (discussão)

Li `r1_A.md` e `r1_B.md`. Cada veredito abaixo foi conferido no PDF (texto ou imagem) ou na fonte. Nenhum arquivo do projeto foi alterado.

Fontes consultadas:
- `content/revisao-semanal/cbmpe-oficial/**`;
- `content/edital/*.json`;
- `content/importance/segments.json`;
- `leis.py`;
- `design/revisao/*`;
- fontes de `design/material/prontidao/fonts`.

## Achados do Revisor A

**A1, IMPORTANTE (omissão do repouso de 2 dias, EC 141/2026): CONCORDO.**
- **O que verifiquei:** `leis.py art cf 7` mostra o XV com "Vide Emenda Constitucional nº 141, de 2026 (Vigência)". Mostra também o novo § 2º: "regime compensatório que assegure, na média, 2 (dois) dias de repouso semanal remunerado". O § 3º também é novo.
- **Busca no PDF:** "repouso semanal" não aparece em nenhum `.md` da revisão.
- **Ressalva:** o cache não traz a redação nova do XV. Fico com certeza alta na omissão e média na redação exata. A transição de 42 h não conferi.

**A2, IMPORTANTE (título promete o Código de Ética): AJUSTO para MENOR.**
- **O descompasso é real.** O título vem do frontmatter de `legislacoes-pe/codigo-disciplinar-etica~cdcfcb.md`: "Código Disciplinar e Código de Ética dos militares de Pernambuco".
- **Mas não há omissão.** O edital estruturado (`content/edital/legislacoes-pe.json`) não tem item de Código de Ética nem do Decreto 22.114. Tem a Lei 11.817/2000 (itens 1.1 a 1.6), o Decreto 50.014/2020 (item 2) e a "ética" do Estatuto (item 3.3), que já está em outro tema.
- **Consequência:** o aluno não perde conteúdo cobrado; só procura algo que não está lá.
- **Correção:** renomear para "Código Disciplinar dos militares de Pernambuco (Lei 11.817/2000 e Decreto 50.014/2020)".

**A3, IMPORTANTE (densidade de Direito Administrativo): AJUSTO para MENOR, restrito a dois cartões.**
- **Contagem de palavras por cartão (`### …` nos `.md`):**

  | Escopo | Mediana (palavras por cartão) |
  |---|---|
  | PDF inteiro | 144 (p90 = 236) |
  | Direito Administrativo | 139 |
  | Direito Constitucional | 139 |
  | Física | 138,5 |
  | Biologia | 157 |
  | **Estatística** | **181,5** (a disciplina mais densa) |

- **Direito Administrativo está na média.** Só três cartões passam do p90: em `fundamentos-principios.md`, "Especialidade e segurança jurídica" (257), "Fontes, costume e sistemas administrativos" (260) e "Noções, critérios e sentidos" (238).
- **Correção:** dividir o cartão 9 e o 12, como A propõe. O resto de Direito Administrativo não pede intervenção.
- **Prioridade:** a densidade que mais pesa está em Estatística (ver B7).

**A4, MENOR ("de 35 a 70 anos" para o STF): CONCORDO.**
- Está na fonte, `direito-constitucional/judiciario-funcoes-essenciais.md`, l. 64. Certeza alta.

**A5, MENOR (tabela sem cabeçalho na quebra): CONCORDO.**
- É o mesmo fenômeno do meu M-7, com outros exemplos: págs. 178, 206, 259 e 275 sem cabeçalho; págs. 268 e 270 com cabeçalho.
- **Causa no motor:** o `thead` só se repete nas tabelas que o têm. Em `.card table` a primeira linha costuma ser `th` dentro de `tbody`. A correção de CSS está na seção do motor.

**A6, MENOR (fita sobre "Espanhola."): CONCORDO, impacto baixo.**
- A 200 dpi, a fita encosta só no ponto final da linha; a palavra fica legível.
- **Correção:** `.disc-hd .note{max-width:62%}`, em vez de 75%, porque a fita tem 62 mm sobre cerca de 182 mm úteis.

**A7, MENOR (cabeçalho corrido com o tema ou a disciplina anterior): CONCORDO, e achei a causa.**
- Junta-se ao meu M-1 e ao B16.
- **Causa:** em `template.html.j2`, `afterPageLayout` usa `els[0]`, o primeiro elemento `[data-runner]` da página. Esse elemento é o fragmento que continua da página anterior. A correção está na seção do motor.

**A8 a A11:** fora da minha lente; não verifiquei. Nada a opor a A10 nem a A11, que são coerentes com os cartões que li.

## Achados do Revisor B

**B1, CRÍTICO (acumulação do militar estadual): CONCORDO.**
- **O que a lei diz:** `leis.py art cf 42` traz o § 3º: "Aplica-se aos militares dos Estados… o disposto no art. 37, inciso XVI, com prevalência da atividade militar (Incluído pela EC 101/2019)". Já o art. 142, § 3º, II, ressalva só a alínea "c" (saúde) para as Forças Armadas.
- **O que a fonte diz:** `defesa-estado-ordem-social.md`, l. 57, afirma "salvo acumulação na saúde" e depois estende as regras aos militares dos Estados ("Essas regras valem também para os militares dos Estados").
- **Conclusão:** erro que derruba questão. Mantenho CRÍTICO; a correção de B está certa.

**B2, IMPORTANTE (hífen de pré-, pós-, pró-): AJUSTO a justificativa e mantenho a severidade.**
- **O que a fonte diz:** `ortografia-acentuacao.md`, l. 54, traz "*pós-*, *pré-*, *pró-* | sempre hífen".
- **A linha não está errada:** pela Base XVI, 1º, f, do Acordo de 1990, as formas **tônicas, acentuadas graficamente**, pós-, pré- e pró-, levam hífen quando o segundo elemento tem vida à parte (pós-graduação, pré-escolar, pró-reitor).
- **O problema é a omissão:** o quadro cala sobre as formas **átonas** pos-, pre- e pro-, que se aglutinam (pospor, preestabelecer, preexistente, promover). A questão-tipo da prova é justamente "pré-estabelecido × preestabelecido", e o quadro induz o erro.
- **Correção:** "pós-, pré-, pró- **tônicos** (com acento) | hífen | pós-graduação, pré-escolar; átonos juntam: pospor, preestabelecer, promover".
- **Certeza:** alta.

**B3, IMPORTANTE (E(XY) e "exatamente quando Cov = 0"): CONCORDO com a correção e AJUSTO a severidade para MENOR.**
- É o meu M-6.
- **Por que MENOR:** o mesmo tema desfaz a leitura errada duas vezes, na pág. 178 ("a volta só vale em casos especiais") e no "Não confunda" da pág. 180. A frase isolada não leva a errar quem lê o tema inteiro.
- Se o coordenador preferir IMPORTANTE, não me oponho; a correção é a mesma.

**B4, IMPORTANTE (páginas físicas × páginas lidas): CONCORDO. É coerente com o meu I-3 e o explica.**
- **Os números:** o caderno tem 257 páginas físicas de conteúdo sem a outra língua, contra 224 páginas lidas. A diferença é de cerca de 33 páginas. Medi cerca de 26 páginas-equivalentes de branco no pé de páginas (I-3); o restante são mapas e cabeçalhos.
- **Conclusão:** as "páginas lidas" de `_roteiro.json` são altura ocupada, e o branco é justamente o que separa os dois números.
- **Corrigir o I-3 encurta a distância, mas não a zera.** Por isso a correção de B também é necessária: o roteiro deve mostrar o intervalo físico ("Dia 1: págs. 6 a 42").
- **Lacuna do roteiro:** a coluna "COMEÇA NA PÁG." já existe na pág. 3, mas falta o fim de cada dia.

**B5, IMPORTANTE (CAI MUITO em metade dos cartões): CONCORDO.**
- **Contagem:** recontei 418 de 839 cabeçalhos `###` com `!cai` (49,8%).
- **Critério sugerido:** usar a nota de `importance/segments.json` (por exemplo, nota ≥ 60 no concurso, nos trechos das seções do cartão), com teto de cerca de 1/3 dos cartões por tema.

**B6, IMPORTANTE (títulos de Processo administrativo e Licitações): CONCORDO e AJUSTO o diagnóstico. A decisão cabe ao dono.**
- **O que o edital diz:** o edital estruturado do CBMPE Oficial (`content/edital/direito-administrativo.json`) lista o item 10, "Processo administrativo (Lei Estadual nº 11.781/2000 e Lei Federal nº 9.784/1999)", e o item 11.1, "Licitações públicas (Lei nº 14.133/2021)", com modalidades, fases e contratação direta.
- **O que a incidência diz:** `importance/segments.json` marca `appears: false` para o CBMPE_OFICIAL em todos os trechos dessas aulas (a20 a a24). O `_ajustes.json` registra "incidência zero" e reserva 0,1 página a cada tema. Isso bate com o `skip` das questões descrito no CLAUDE.md.
- **Conclusão:** o tema está mínimo por decisão de incidência, não por esquecimento. Mesmo assim, o título promete o que o conteúdo não entrega.
- **Correção:** renomear para "Processo administrativo em Pernambuco (Lei 11.781/2000)" e "Contratos administrativos (Lei 14.133/2021)". Também registrar no `HISTORICO.md` a divergência entre o edital (o item existe) e a importância (incidência zero), para o dono confirmar.

**B7, IMPORTANTE (Estatística densa demais): CONCORDO, com a lista de corte apoiada na incidência.**
- **Peso da disciplina:** no CBMPE_OFICIAL, Estatística soma cerca de **5,0 questões esperadas** (soma de `expected` dos trechos). É a disciplina com cartões mais longos (mediana de 181,5 palavras).
- **Nota de cada tópico citado, por trecho (`score` de 1 a 100):**

  | Tópico | Trecho | Nota | Decisão |
  |---|---|---|---|
  | Problema da especificação, onde ficam Cp de Mallows e omitir × incluir variável | a13/s03 | **1** | cortar |
  | Binomial negativa | a08/s06 | **3** | reduzir a uma linha da tabela |
  | "Considerando duas ou mais variáveis", onde entram gama, Erlang, Weibull, Laplace e beta | a10/s03 | **5** | cortar; nenhuma delas tem trecho próprio |
  | Uniforme | a10/s01 | 15 | reduzir a uma linha da tabela |
  | Regressão múltipla, onde entram a forma matricial, a matriz chapéu e BLUE / Gauss-Markov | a13/s01 | 20 | cortar ou pôr em "se sobrar tempo" |
  | Teoremas de desigualdade (Chebyshev, Cantelli) | a09/s04 | 22 | manter Chebyshev em uma linha; tirar Cantelli |
  | Correlação parcial e autocorrelação | a12/s02 | 42 | manter |
  | Máxima verossimilhança | a12/s04 | 65 | manter |
  | Correlação e regressão simples | a12/s01, a12/s03 | 68 | manter |
  | Graus de liberdade e ANOVA da regressão | a14/s02, a14/s03 | 57 | manter |

- **Destino do espaço ganho:** exemplos curtos como os das págs. 181 e 184, que funcionam bem.
- **Certeza:** alta nos números; média no corte exato, que é juízo de quem escreve.

**B8, MENOR ("mal-" antes de l): CONCORDO.**
- A Base XVI, 1º, g, do Acordo manda hífen em mal- antes de vogal, h ou l (mal-limpo).
- A fonte, `ortografia-acentuacao.md`, l. 56, diz só "vogal ou h".

**B9, MENOR (ênclise ao infinitivo na locução): CONCORDO.** "Não posso dizer-lhe" é forma correta e corrente.

**B11 e B19: CONCORDO, sem mais a acrescentar.** B19 vale sobretudo para "REGRA QUE A BANCA COBRA", na pág. 171.

**B12, MENOR ("Ŷᵢsomam", espaço faltando): DISCORDO.**
- **Na fonte há espaço:** `regressao-anova.md`, l. 40, traz "`eᵢ = Yᵢ − Ŷᵢ` **somam zero**".
- **No PDF também:** a imagem a 200 dpi mostra o quadro de código seguido de espaço antes de "somam".
- **Conclusão:** a colagem é só da extração de texto (o pymupdf junta o fim do quadro à palavra seguinte). Não há o que corrigir.
- **Mas o mesmo recorte confirma o meu I-4:** "ponto médio (X̄, Ȳ)" sai como "(X¯ Ȳ)". Ȳ é pré-composto e sai certo; X̄ tem a barra solta.

**B15, MENOR (linhas órfãs, "Não confunda" partido): CONCORDO.**
- O caso da pág. 185 é o mesmo mecanismo do meu I-2: `.nc{break-inside:auto}`, sem controle de quantas linhas podem ficar sozinhas.

**B16, MENOR (cabeçalho truncado ou com o tema anterior): CONCORDO.** A causa é a mesma de A7.
- **Truncamento:** o "…" vem de `max-width:55%;margin-right:30mm` em `.xhd .r`.
- **Correção:** usar um título curto por tema (campo `curto` no frontmatter) para o cabeçalho corrido.

**B10, B13, B14, B17, B18, B20 e B21:** fora da minha lente ou sem verificação própria. B13 e B14 são coerentes com o que vi nas folhas de contato.

## Correção proposta no motor para os meus I-1, I-2 e I-4

Só sugestões. Arquivos lidos: `design/revisao/revisao.css`, `design/revisao/template.html.j2` e `pipeline/build_revisao.py`.

### I-1. Faixa de abertura órfã no pé da página

**Causa:**
- `.disc.cont{break-before:auto}` deixa a parte de disciplina que continua o dia começar no meio da página.
- A faixa `.disc-hd` não tem `break-after:avoid`. Já `.tema-h` tem, e por isso ele e o mapa (`break-inside:avoid`) pulam juntos, deixando a faixa sozinha.

**Prova de que o Paged.js respeita `break-after:avoid` aqui:** nas sete ocorrências nunca ficou um `.tema-h` órfão, só a faixa.

```css
/* revisao.css, bloco "abertura da disciplina" */
.disc-hd{break-after:avoid}
.disc-hd + .tema > .tema-h{break-after:avoid}   /* já vale por .tema-h; explicita a cadeia faixa → título → mapa */
.disc-hd + .tema > .mapa{break-before:avoid}
```

**Rede de segurança:** se o Paged.js ignorar o `avoid` na quebra entre a faixa e o filho do `.tema` seguinte, que é um irmão de outro nível, há uma saída barata.
- No `measure()` do template, a montagem já percorre as páginas. Ela pode marcar a faixa que for o último bloco com altura na página (`window.__orfas = [...]`).
- O `build_revisao.py` então refaz a montagem com a classe `np` nessas disciplinas:

```css
.disc.cont.np{break-before:page}
```

Custa no máximo o pé de página que hoje já fica vazio abaixo da faixa.

### I-2. Páginas quase vazias por transbordo do "Não confunda" (págs. 203 e 239)

**Causa:**
- `.nc{break-inside:auto}` deixa passar 1 ou 2 itens para a página seguinte.
- O dia seguinte começa com `.disc{break-before:page}`, então essas 2 ou 3 linhas ocupam uma página inteira.

**CSS, para impedir que um ou dois itens fiquem sozinhos:**

```css
.nc li:nth-last-child(-n+2){break-before:avoid}   /* os 2 últimos itens não ficam sozinhos na página seguinte */
.nc li:nth-child(-n+2){break-after:avoid}         /* nem os 2 primeiros sozinhos no pé */
```

**Compressão automática:** só o CSS acima empurraria 3 ou 4 itens, e a página seguinte ainda ficaria quase vazia. O ganho real vem de apertar o tema que transborda pouco:

```css
/* aplicada pelo build ao último tema do dia quando a última página do dia ficar < 15% ocupada */
.tema.aperta{font-size:.965em}
.tema.aperta .card{padding:.35em .55em .4em}
.tema.aperta .cards{gap:.45em .5em}
.tema.aperta .nc{padding:.4em .65em;margin-bottom:.6em}
.tema.aperta p{margin-bottom:.35em}
```

- **Detecção:** o `measure()` já calcula a fração ocupada de cada página (`window.__pages.partes`). O build marca a classe e remonta.
- **Alternativa sem motor:** cortar 2 ou 3 linhas nos `.md` `fisica/topicos-complementares` e `quimica/quimica-aplicada`, por exemplo fundir os itens do "Não confunda" que repetem o cartão.

### I-4. Barra e circunflexo deslocados (x̄, X̄, p̂, β̂)

**Diagnóstico, verificado com fontTools nas fontes de `design/material/prontidao/fonts`:**
- **Public Sans VF**, a fonte do corpo, **tem** os glifos U+0304 (barra) e U+0302 (circunflexo). Por isso o navegador não troca de fonte e usa o acento dela.
- O acento sai solto à direita, sem se encaixar sobre a letra. A causa mais provável é que a Public Sans não tem pontos de ancoragem (tabela GPOS) para essas combinações; o β, que ela não tem, ainda vem de outra fonte.
- **Public Sans não tem** U+033F (barra dupla). Por isso o x̿ inteiro cai para a **Noto Sans VF**, que tem as âncoras, e sai **correto**. É a prova do diagnóstico.
- A **Noto Sans Math** tem U+0304, U+0302, U+033F e U+20D7 (seta).

**Correção, em duas partes.**

1. **No `build_revisao.py`, ao gerar o HTML:** envolver cada letra seguida de marca combinante num span.

```python
re.sub(r'([^\W\d_]|[Α-ω])([̀-ͯ⃐-⃿]+)', r'<span class="cmb">\1\2</span>', html)
```

  O regex deve rodar fora de tags e atributos, ou seja, só nos nós de texto.

2. **No `revisao.css`:**

```css
.cmb{font-family:"Noto Sans","Noto Sans Math",sans-serif;font-weight:inherit}
code .cmb,strong .cmb{font-weight:700}
```

**Riscos:**
- A Noto Sans tem desenho próximo ao da Public Sans; a diferença numa letra isolada é imperceptível.
- Se a Noto Sans também falhar em algum caso, trocar a ordem para `"Noto Sans Math","Noto Sans"`.
- Conferir depois a 400 dpi as págs. 15, 181, 183 e 184.

**Bônus (A7, M-1 e B16, cabeçalho corrido):** em `afterPageLayout`, usar o último tema que **começa** na página, quando houver um.

```js
const starts = pageEl.querySelectorAll(".pagedjs_page_content .tema[id] > .tema-h, .pagedjs_page_content .disc-hd");
const host = starts.length ? starts[starts.length - 1].closest("[data-runner]") : els[0];
```

Se o tema da página anterior ainda ocupar mais da metade da página, pode-se mostrar "A / B". O padrão sugerido é o último tema iniciado, o que corrige os casos das págs. 14, 23, 32, 61, 69, 74, 90 e 197.

## Resumo dos vereditos

| Veredito | Achados |
|---|---|
| CONCORDO | A1, A4, A5, A6, A7, B1, B4, B5, B8, B9, B11, B15, B16, B19 |
| CONCORDO com dados novos | B7 (lista de corte pela incidência) e B6 (o edital lista os itens, a importância marca incidência zero; o dono decide) |
| AJUSTO | A2 → MENOR (o edital não cobra o Código de Ética; só renomear) |
| AJUSTO | A3 → MENOR (Direito Administrativo está na mediana; só 3 cartões acima do p90) |
| AJUSTO | B2 (a linha é correta para as formas tônicas; o erro é omitir as átonas; segue IMPORTANTE) |
| AJUSTO | B3 → MENOR (o próprio tema corrige duas vezes) |
| DISCORDO | B12 (há espaço na fonte e no PDF; é artefato da extração) |
