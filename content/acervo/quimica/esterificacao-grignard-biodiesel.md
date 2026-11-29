---
id: "quimica/esterificacao-grignard-biodiesel"
titulo: "Esterificação, compostos de Grignard e transesterificação"
objetivo: "Prever os produtos da esterificação, da saponificação, dos reagentes de Grignard e da transesterificação do biodiesel."
materias: ["quimica"]
base: [{"aula": "quimica/a22", "paginas": "94-102"}]
edital: ["geral:3.5a", "geral:3.1c"]
prerequisitos: ["quimica/classificacao-reacoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-20"
fontes: ["ANP, Biodiesel (definição, transesterificação e mistura obrigatória) — https://www.gov.br/anp/pt-br/assuntos/producao-e-fornecimento-de-biocombustiveis/biodiesel — consultado em 2026-11-25", "W. Reusch, Virtual Textbook of Organic Chemistry (Michigan State University), Carboxylic Acid Reactivity (resumo da busca) — https://www2.chemistry.msu.edu/faculty/reusch/virttxtjml/crbacid1.htm — consultado em 2026-11-25", "W. Reusch, Virtual Textbook of Organic Chemistry, Reactions with Metals e Organometallic Chemistry (resumo da busca) — https://organicchemistrydata.org/reusch/virtualtext/alkyl-halide-reactivity-4/ — consultado em 2026-11-25"]
notas: ""
---

Ácidos e álcoois se unem em ésteres, que dão aroma a frutas e formam óleos e gorduras. Quando esses óleos reagem com uma base, viram sabão; quando reagem com um álcool, viram biodiesel. Há ainda um grupo de reagentes com magnésio, os de Grignard, usados para construir cadeias maiores. As provas pedem para reconhecer essas reações e escrever os produtos.

> [!objetivos]
> - Escrever a esterificação e a hidrólise de um éster.
> - Reconhecer a saponificação e a transesterificação.
> - Identificar reações que aumentam ou diminuem a cadeia carbônica.
> - Prever os produtos de um reagente de Grignard.

## Esterificação e hidrólise

### A reação de Fischer

Um ácido carboxílico e um álcool, em meio ácido e com calor, formam um **éster** e água. É a **esterificação de Fischer**.

    R–COOH + R'–OH → R–COO–R' + H₂O   (H⁺, calor)

O produto tem o grupo –COO– entre duas cadeias: a que veio do ácido, ligada ao carbono, e a que veio do álcool, ligada ao oxigênio. Na formação, o **OH sai do ácido** e o H sai do álcool. O oxigênio que fica no éster é o do álcool. Fenóis também podem formar ésteres, mas reagem pior que os álcoois e costumam exigir derivados mais reativos do ácido.

A reação é um **equilíbrio**, indicado por seta de ida e volta. O sentido direto forma éster; o inverso é a hidrólise. Para aumentar o rendimento, usa-se um reagente em excesso ou retira-se a água, o que desloca o equilíbrio para os produtos. O ácido apenas acelera, sem ser consumido.

```molecula Esterificação do ácido etanoico com etanol
[{"smiles": "CC(=O)O", "rotulo": "ácido etanoico"}, {"smiles": "CCO", "rotulo": "etanol"}, {"smiles": "CC(=O)OCC", "rotulo": "etanoato de etila"}]
```

### Mecanismo e facilidade

O ácido protona o oxigênio da carbonila, o carbono fica mais positivo e o álcool, como nucleófilo, ataca. Formam-se um intermediário com dois OH no mesmo carbono, instável, e depois a perda de água. O catalisador H⁺ volta ao meio.

Como o álcool precisa chegar ao carbono da carboxila, grupos volumosos atrapalham. A facilidade segue a ordem **álcool primário > secundário > terciário**.

> [!resolvido] Nome do éster
> Enunciado: que éster resulta do ácido propanoico com metanol, em meio ácido?
> Passo 1: a parte do ácido dá o nome propanoato.
> Passo 2: o grupo do álcool é metila.
> Passo 3: junte os dois.
> Resposta: propanoato de metila e água.

### Hidrólise e saponificação

A água pode quebrar o éster. O produto depende do meio.

| Meio | Nome | Produtos | Reversível? |
| --- | --- | --- | --- |
| Ácido | hidrólise ácida | ácido carboxílico e álcool | sim |
| Básico | saponificação | sal do ácido e álcool | na prática, não |

    R–COO–R' + H₂O → R–COOH + R'–OH   (H⁺)

    R–COO–R' + NaOH → R–COO⁻Na⁺ + R'–OH

A saponificação não volta porque o ácido formado é convertido no íon carboxilato, que não reage com o álcool. Quando os sais vêm de ácidos de cadeia longa (ácidos graxos), são os **sabões**.

Óleos e gorduras são **triglicerídeos**, ésteres do glicerol (propano-1,2,3-triol) com três ácidos graxos. Com base forte, formam três moléculas de sabão e uma de glicerol.

    triglicerídeo + 3 NaOH → 3 sabão + glicerol

> [!pegadinha] Sal, não ácido
> Na saponificação, o produto é o **sal** do ácido carboxílico, e não o ácido. Para obtê-lo livre, é preciso acidificar o meio depois.

## Reações que mudam o tamanho da cadeia

Algumas reações encurtam a cadeia e outras a alongam. O **craqueamento** do petróleo quebra alcanos grandes em moléculas menores, como as da gasolina e os alcenos, usando calor e catalisador. A **polimerização** faz o contrário: une muitas moléculas pequenas, os monômeros, em uma molécula enorme.

    C₁₆H₃₄ → C₈H₁₈ + C₈H₁₆   (calor, catalisador)

    n CH₂=CH–CH₃ → –(CH₂–CH(CH₃))ₙ–

A segunda equação é a formação do polipropileno, por adição das duplas ligações.

A cadeia também pode perder um carbono. Na **descarboxilação**, o sal de um ácido carboxílico é aquecido com NaOH misturado a cal (cal sodada). Sai um alcano com um carbono a menos, e o carbono retirado vira carbonato.

    CH₃COONa + NaOH → CH₄ + Na₂CO₃   (calor)

Para alongar cadeias em laboratório, há reações clássicas.

| Reação | Reagentes | Ligação formada |
| --- | --- | --- |
| Síntese de Wurtz | 2 R–X e sódio | alquil com alquil |
| Wurtz e Fittig | Ar–X, R–X e sódio | arila com alquil |
| Friedel e Crafts | ArH, R–X, AlCl₃ | arila com alquil |
| Grignard com carbonila | RMgX e aldeído ou cetona | C–C com álcool |

    2 CH₃CH₂Br + 2 Na → CH₃CH₂CH₂CH₃ + 2 NaBr

Nas sínteses de Wurtz, o sódio metálico passa de NOX 0 a +1, ou seja, se oxida, e o carbono do haleto se reduz. A mistura de dois haletos diferentes dá vários produtos, o que limita o uso.

> [!resolvido] Produto de Wurtz
> Enunciado: que alcano se forma na reação de bromoetano com sódio?
> Passo 1: retire o bromo de duas moléculas de bromoetano.
> Passo 2: una os dois grupos etila.
> Resposta: butano, com 2 NaBr.

## Reagentes de Grignard

### Preparo e reatividade

O **reagente de Grignard** é um composto organometálico de fórmula R–MgX ou Ar–MgX, em que R é um grupo alquila, Ar um grupo aromático e X um halogênio. É preparado com o haleto orgânico e magnésio metálico em **éter seco**.

    R–Br + Mg → R–MgBr   (éter seco)

A ligação C–Mg é muito polar. O carbono fica com carga parcial negativa e age quase como um carbânion: é um nucleófilo e uma base muito forte. Ataca centros com falta de elétrons.

A água destrói o reagente, porque o carbono captura um H. Por isso o meio precisa estar seco.

    R–MgBr + H₂O → R–H + Mg(OH)Br

Álcoois, ácidos e outros compostos com H ligado a O ou N fazem o mesmo: formam o hidrocarboneto R–H e o sal de magnésio. Com um ácido carboxílico, ocorre primeiro essa reação ácido-base.

    R–COOH + R'–MgX → R–COOMgX + R'–H

### Com carbonilas e CO₂

O carbono nucleofílico ataca o carbono da carbonila, e o MgX se liga ao oxigênio. Depois, água em meio ácido libera o produto.

| Substrato | Produto após hidrólise |
| --- | --- |
| Metanal | álcool primário |
| Outro aldeído | álcool secundário |
| Cetona | álcool terciário |
| Éster (excesso de RMgX) | álcool terciário |
| CO₂ | ácido carboxílico |
| Nitrila | cetona |

Com **éster**, há duas etapas. Na primeira, o reagente ataca o carbono e a parte do álcool sai, formando uma cetona. Como a cetona é mais reativa que o éster, ela reage com uma segunda molécula antes de ser isolada. O produto é um álcool terciário, com dois grupos iguais vindos do Grignard.

> [!atencao] Ésteres consomem dois
> Um mol de éster consome dois mols de reagente de Grignard e dá álcool terciário. Não se para na cetona.

> [!resolvido] Álcool a partir de Grignard
> Enunciado: o brometo de metilmagnésio reage com o etanoato de metila em excesso do reagente e depois com água ácida. Qual é o produto orgânico principal?
> Passo 1: o primeiro CH₃ ataca o carbono do éster; sai metóxido e forma-se propanona.
> Passo 2: um segundo CH₃ ataca a propanona.
> Passo 3: a água protona o oxigênio.
> Resposta: 2-metilpropan-2-ol, com liberação de metanol.

Cada ligação C–C feita com Grignard soma o grupo R. Com CO₂, a cadeia ganha um carbono na forma de –COOH.

## Transesterificação e biodiesel

### Troca de grupos no éster

Na **transesterificação**, um éster vira outro éster pela troca de uma das partes. Ela é um equilíbrio. Há três variantes:

- **alcoólise**: o éster reage com um álcool e troca o grupo do álcool (a mais cobrada);
- **acidólise**: o éster reage com um ácido e troca o grupo do ácido;
- **interesterificação**: dois ésteres trocam partes entre si.

    éster 1 + álcool 1 → éster 2 + álcool 2

A reação precisa de catalisador ácido ou básico e acontece em condições brandas.

### Produção de biodiesel

O **biodiesel** é um combustível renovável, obtido pela transesterificação de óleos vegetais ou gorduras animais com um álcool de cadeia curta, metanol ou etanol. Os produtos são ésteres metílicos ou etílicos de ácidos graxos e **glicerina** (glicerol) como subproduto.

    triglicerídeo + 3 CH₃OH → 3 ésteres metílicos + glicerol   (base)

```mermaid Etapas da produção de biodiesel por transesterificação
flowchart LR
  A[Óleo ou gordura] --> C[Reator com catalisador]
  B[Metanol ou etanol] --> C
  C --> D[Ésteres e glicerina]
  D --> E[Separação das fases]
  E --> F[Purificação do biodiesel]
  E --> G[Glicerina]
```

Como a razão é de três mols de álcool por mol de triglicerídeo, usa-se excesso de álcool para deslocar o equilíbrio. A base, como NaOH ou metóxido de sódio, é o catalisador mais comum. Óleos com muito ácido graxo livre são problema, porque o catalisador básico os transforma em sabão. A água também favorece a formação de sabão.

Entre as vantagens, o biodiesel é praticamente sem enxofre, o que reduz o SO₂ que causa chuva ácida. É renovável, e o CO₂ liberado na queima foi antes absorvido pelas plantas. A produção, porém, gasta energia e fertilizantes, e o balanço de gases do efeito estufa não é nulo. No Brasil, o biodiesel é misturado ao diesel em proporção obrigatória fixada pelo Conselho Nacional de Política Energética. Em agosto de 2025, passou a 15%.

Biodiesel não é o óleo vegetal adicionado ao diesel. É o éster obtido na transesterificação, depois de separado da glicerina e purificado.

> [!resolvido] Massa de produtos por mols
> Enunciado: quantos mols de metanol e quantos de éster correspondem a 2 mols de um triglicerídeo?
> Passo 1: a proporção é 1 : 3 : 3 : 1.
> Passo 2: 2 mols de triglicerídeo pedem 6 mols de metanol.
> Passo 3: formam-se 6 mols de ésteres e 2 mols de glicerol.
> Resposta: 6 mols de metanol, 6 de ésteres.

## Mapa da seção

A tabela reúne cada reação e seus produtos.

| Reação | Reagentes | Produtos |
| --- | --- | --- |
| Esterificação | ácido e álcool, H⁺ | éster e água |
| Hidrólise ácida | éster e água, H⁺ | ácido e álcool |
| Saponificação | éster e base | sal e álcool |
| Transesterificação | éster e álcool | outro éster e álcool |
| Wurtz | haleto e Na | alcano maior |
| Grignard | RMgX e carbonila | álcool |
| Grignard e água | RMgX e H₂O | hidrocarboneto |

### Para fixar
- Ácido e álcool em meio ácido formam éster e água num equilíbrio.
- Na esterificação, o OH sai do ácido e o H sai do álcool.
- Saponificação é a hidrólise básica de éster e produz sal e álcool.
- Sabão é sal de ácido graxo de cadeia longa.
- Reagente de Grignard é nucleófilo forte, preparado em éter seco e destruído pela água.
- Metanal, outros aldeídos e cetonas dão, com Grignard, álcoois primário, secundário e terciário.
- Éster com excesso de Grignard dá álcool terciário, e CO₂ dá ácido carboxílico.
- Biodiesel vem da transesterificação de triglicerídeos com metanol ou etanol e tem glicerina como subproduto.
