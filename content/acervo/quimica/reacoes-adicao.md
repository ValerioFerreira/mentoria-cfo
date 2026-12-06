---
id: "quimica/reacoes-adicao"
titulo: "Reações de adição"
objetivo: "Prever os produtos das adições a alcenos, alcinos, dienos, anéis pequenos e compostos carbonílicos."
materias: ["quimica"]
base: [{"aula": "quimica/a21", "paginas": "3-24"}]
edital: ["geral:3.5a", "geral:3.1c"]
prerequisitos: ["quimica/classificacao-reacoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-20"
fontes: ["OpenStax Organic Chemistry, 6.1 Kinds of Organic Reactions — https://openstax.org/books/organic-chemistry/pages/6-1-kinds-of-organic-reactions — consultado em 2026-11-25", "OpenStax Organic Chemistry, 8.2 Halogenation of Alkenes — https://openstax.org/books/organic-chemistry/pages/8-2-halogenation-of-alkenes-addition-of-x2 — consultado em 2026-11-25", "OpenStax Organic Chemistry, 8.4 Hydration of Alkenes — https://openstax.org/books/organic-chemistry/pages/8-4-hydration-of-alkenes-addition-of-h2o-by-oxymercuration — consultado em 2026-11-25", "OpenStax Organic Chemistry, 8.6 Reduction of Alkenes: Hydrogenation — https://openstax.org/books/organic-chemistry/pages/8-6-reduction-of-alkenes-hydrogenation — consultado em 2026-11-25", "OpenStax Organic Chemistry, 9.3 Reactions of Alkynes: Addition of HX and X2 — https://openstax.org/books/organic-chemistry/pages/9-3-reactions-of-alkynes-addition-of-hx-and-x2 — consultado em 2026-11-25", "OpenStax Organic Chemistry, 9.4 Hydration of Alkynes — https://openstax.org/books/organic-chemistry/pages/9-4-hydration-of-alkynes — consultado em 2026-11-25", "OpenStax Organic Chemistry, 14.2 Electrophilic Additions to Conjugated Dienes — https://openstax.org/books/organic-chemistry/pages/14-2-electrophilic-additions-to-conjugated-dienes-allylic-carbocations — consultado em 2026-11-25", "OpenStax Organic Chemistry, 14.3 Kinetic versus Thermodynamic Control — https://openstax.org/books/organic-chemistry/pages/14-3-kinetic-versus-thermodynamic-control-of-reactions — consultado em 2026-11-25", "OpenStax Organic Chemistry, 19.4 Nucleophilic Addition Reactions of Aldehydes and Ketones — https://openstax.org/books/organic-chemistry/pages/19-4-nucleophilic-addition-reactions-of-aldehydes-and-ketones — consultado em 2026-11-25", "OpenStax Organic Chemistry, 19.10 Nucleophilic Addition of Alcohols: Acetal Formation — https://openstax.org/books/organic-chemistry/pages/19-10-nucleophilic-addition-of-alcohols-acetal-formation — consultado em 2026-11-25", "JoVE, Regioselectivity of Electrophilic Additions: Peroxide Effect (resumo da busca) — https://jove.com/11772 — consultado em 2026-11-25"]
notas: ""
---

Numa reação de adição, uma molécula se une a um composto orgânico e nada é descartado. É assim que óleos vegetais viram gordura sólida, que o eteno vira etanol e que um alceno descora a água de bromo. As provas pedem o produto principal e o nome da reação. Pedem também a exceção que muda a posição dos átomos. Com poucas regras, é possível deduzir quase todos os produtos sem decorar equações.

> [!objetivos]
> - Prever o produto das adições de H₂, halogênios, HX, água e álcool a alcenos e alcinos.
> - Aplicar a regra de Markovnikov e reconhecer o efeito Kharasch.
> - Distinguir as adições 1,2 e 1,4 em dienos conjugados.
> - Reconhecer as principais adições nucleofílicas a aldeídos e cetonas.

## Quem sofre adição

Para receber novos átomos, o substrato precisa ter onde quebrar uma ligação sem se partir. Servem a isso a ligação π de duplas e triplas e as ligações de anéis muito tensionados. O esquema geral é:

    C=C + X–Y → X–C–C–Y

Cada carbono da antiga dupla recebe uma parte do reagente. A tabela abaixo organiza os grupos de substratos.

| Substrato | Ligação rompida | Tipo de adição mais comum |
| --- | --- | --- |
| Alceno | π da dupla | eletrofílica |
| Alcino | uma ou duas π | eletrofílica |
| Dieno conjugado | π de duplas alternadas | eletrofílica, 1,2 ou 1,4 |
| Ciclopropano e ciclobutano | σ do anel | abertura de anel |
| Aldeído e cetona | π da ligação C=O | nucleofílica |

O **tipo** de adição indica quem dá o primeiro passo. A ligação π entre carbonos é uma nuvem de elétrons exposta, por isso atrai **eletrófilos**, espécies com falta de elétrons. Já na carbonila, o oxigênio puxa os elétrons e deixa o carbono com carga parcial positiva, o alvo de um **nucleófilo**, espécie com par de elétrons para doar.

```mermaid Como escolher entre adição eletrofílica e nucleofílica
flowchart TD
  A[Há ligação múltipla] --> B{Entre quais átomos?}
  B -->|Carbono e carbono| C[Eletrófilo ataca primeiro]
  B -->|Carbono e oxigênio| D[Nucleófilo ataca o carbono]
  C --> E[Intermediário carbocátion ou íon cíclico]
  D --> F[Intermediário alcóxido ou carbonila protonada]
```

### Reagentes e nomes

O nome da reação costuma vir do reagente que entra.

| Reagente | Nome da adição | Produto a partir de um alceno |
| --- | --- | --- |
| H₂ | hidrogenação | alcano |
| Cl₂ ou Br₂ | halogenação | di-haleto vicinal |
| HCl, HBr, HI | hidro-halogenação | haleto de alquila |
| H₂O | hidratação | álcool |
| R–OH | adição de álcool | éter |

## Hidrogenação

A **hidrogenação** soma H₂ a uma ligação múltipla. Também é chamada de hidrogenação catalítica ou reação de Sabatier e Senderens. Exige um metal catalisador, como níquel, paládio ou platina, em geral com aquecimento ou pressão.

    CH₃–CH=CH–CH₃ + H₂ → CH₃–CH₂–CH₂–CH₃   (Ni, calor)

O catalisador é necessário porque a ligação H–H é forte. No processo heterogêneo, o H₂ se adsorve na superfície do metal e os átomos de hidrogênio se separam. O alceno encosta na mesma superfície e recebe os dois hidrogênios **do mesmo lado** da molécula. Chama-se isso **adição sin**. O níquel é o mais usado na indústria por ser mais barato que a platina e o paládio.

A reação é também uma **redução**. No eteno, cada carbono tem NOX −2. No etano, passa a −3.

### Alcinos e aromáticos

Um alcino pode receber um ou dois mols de H₂:

    HC≡CH + H₂ → H₂C=CH₂   (parcial)

    HC≡CH + 2 H₂ → H₃C–CH₃   (total)

Com catalisador envenenado, como o de Lindlar (paládio com atividade reduzida), a reação para no alceno, com os hidrogênios do mesmo lado (isômero *cis*). Anéis aromáticos resistem muito mais. O benzeno só se hidrogena em condições enérgicas, recebendo três mols de H₂ e formando o cicloexano.

    C₆H₆ + 3 H₂ → C₆H₁₂   (Ni, calor e pressão altos)

### Gorduras hidrogenadas

Óleos vegetais são líquidos porque têm várias duplas ligações *cis* nas cadeias dos ácidos graxos. A hidrogenação parcial ou total reduz as insaturações e eleva o ponto de fusão. O produto, mais firme, serve para margarinas e gorduras vegetais. A hidrogenação **parcial** pode converter duplas *cis* em *trans*, e as gorduras *trans* estão ligadas ao aumento do colesterol e do risco cardíaco.

> [!resolvido] Volume de hidrogênio para um alcino
> Enunciado: quantos mols de H₂ são necessários para hidrogenar completamente 0,50 mol de but-2-ino?
> Passo 1: a ligação tripla tem duas ligações π, e cada uma consome 1 mol de H₂.
> Passo 2: por mol de but-2-ino, gastam-se 2 mols de H₂.
> Passo 3: 0,50 mol × 2 = 1,0 mol.
> Resposta: 1,0 mol de H₂, com formação de butano.

## Adição de haletos de hidrogênio

Os haletos HCl, HBr e HI somam H a um carbono da dupla e o halogênio ao outro. O mecanismo tem duas etapas.

1. O par de elétrons π ataca o hidrogênio do HX. A ligação H–X se rompe, os elétrons ficam com o halogênio e surge um **carbocátion**.
2. O íon X⁻, agora nucleófilo, doa um par ao carbono positivo e forma a ligação C–X.

A primeira etapa é a lenta e define a velocidade. O carbocátion é um **intermediário**: é formado numa etapa e consumido na outra, e não aparece na equação global.

### Regra de Markovnikov

Num alceno assimétrico, há dois carbonos possíveis para o hidrogênio. A **regra de Markovnikov** diz que o H entra no carbono da dupla que **já tem mais hidrogênios**, e o halogênio vai para o mais substituído. A explicação está na estabilidade do intermediário: terciário > secundário > primário. O caminho principal passa pelo carbocátion mais estável.

    CH₃–CH=CH₂ + HBr → CH₃–CHBr–CH₃   (principal)

O produto 1-bromopropano também se forma, mas em pequena quantidade, porque exige um carbocátion primário. Num alceno simétrico, como o but-2-eno, os dois caminhos dão o mesmo produto.

```molecula Adição de HBr ao propeno sem peróxido
[{"smiles": "CC=C", "rotulo": "propeno"}, {"smiles": "CC(Br)C", "rotulo": "2-bromopropano"}]
```

> [!pegadinha] Mais hidrogenado
> O carbono mais hidrogenado é o que tem mais H **antes** da reação. No 2-metilpropeno, é o CH₂. O halogênio vai para o carbono com os dois grupos metila e forma o 2-bromo-2-metilpropano, e não o 1-bromo-2-metilpropano.

> [!resolvido] Produto da adição de HCl
> Enunciado: qual é o produto principal entre o 2-metilbut-2-eno, (CH₃)₂C=CH–CH₃, e o HCl?
> Passo 1: na dupla, um carbono tem dois grupos metila e nenhum H; o outro tem um H.
> Passo 2: o H do HCl entra no carbono que já tem H.
> Passo 3: o carbocátion formado é terciário, o mais estável possível.
> Passo 4: o Cl⁻ ataca esse carbono.
> Resposta: 2-cloro-2-metilbutano.

A ordem de estabilidade vem do **efeito indutivo**. Grupos alquila cedem um pouco de densidade eletrônica ao carbono positivo e espalham a carga. Quanto mais grupos alquila ligados a ele, mais estável é o cátion e menor é a barreira de energia para formá-lo. Por isso o caminho que passa pelo carbocátion terciário é mais rápido que o do primário. Outro fator é a ressonância: um cátion vizinho a uma dupla (alílico) ou a um anel benzênico (benzílico) divide a carga por vários carbonos e é bem mais estável.

Com um alceno assimétrico como o 3-metilbut-1-eno, o cátion secundário formado pode ainda se rearranjar: um hidrogênio migra do carbono vizinho e cria um cátion terciário. O produto final então mistura o haleto esperado e o haleto do cátion rearranjado. Em questões de nível básico, o rearranjo costuma ser ignorado.

### Efeito Kharasch

Na presença de **peróxidos** (R–O–O–R), o HBr se adiciona ao contrário: o bromo vai para o carbono **mais hidrogenado**. É o **efeito Kharasch**, também chamado adição anti-Markovnikov.

    CH₃–CH=CH₂ + HBr → CH₃–CH₂–CH₂Br   (peróxido)

O mecanismo deixa de ser iônico e passa a ser **radicalar**:

1. o peróxido se rompe por homólise e gera radicais RO·;
2. o RO· retira o H do HBr e libera um radical Br·;
3. o Br· ataca primeiro a dupla, no carbono menos substituído, deixando o radical no carbono mais estável;
4. esse radical retira um H de outro HBr e gera um novo Br·, que mantém a cadeia.

A inversão se explica pela ordem de entrada. Quem chega primeiro é o bromo, e não o hidrogênio. O efeito vale só para o **HBr**. Com HCl e HI, uma das etapas da cadeia radicalar não é favorável, e a adição segue Markovnikov mesmo com peróxido.

> [!atencao] Duas condições juntas
> O efeito Kharasch exige HBr **e** peróxido. Peróxido com HCl não inverte a orientação.

### Alcinos com HX

Com um mol de HX, o alcino dá um haleto vinílico, isto é, com o halogênio ligado a um carbono de dupla. Com dois mols, os dois halogênios param no mesmo carbono e formam um di-haleto geminal. A orientação segue Markovnikov.

    CH₃–C≡CH + 2 HBr → CH₃–CBr₂–CH₃

## Hidratação e adição de álcoois

A **hidratação** soma água a um alceno com catalisador ácido, como H₂SO₄ ou H₃PO₄. Sem o ácido, a água é um eletrófilo muito fraco e a reação praticamente não ocorre. O produto é um álcool, e a orientação segue Markovnikov.

    CH₂=CH₂ + H₂O → CH₃–CH₂–OH   (H⁺, calor e pressão)

O mecanismo tem três passos: o alceno recebe um H⁺ e forma o carbocátion; a água ataca o carbono positivo com um par do oxigênio; o oxigênio perde um H⁺ e o catalisador é regenerado.

A reação é **reversível**. O sentido inverso é a desidratação do álcool. Excesso de água e temperaturas mais baixas favorecem o álcool. Ácido concentrado, calor alto e retirada de água favorecem o alceno. Trata-se do princípio de Le Chatelier: o equilíbrio responde à perturbação.

> [!resolvido] Hidratação de um alceno assimétrico
> Enunciado: que álcool principal se forma na hidratação ácida do but-1-eno?
> Passo 1: o H⁺ vai ao CH₂ terminal, que tem mais hidrogênios.
> Passo 2: o carbocátion fica no carbono 2, que é secundário.
> Passo 3: a água ataca o carbono 2.
> Resposta: butan-2-ol.

Há também a rota anti-Markovnikov, em duas etapas: **hidroboração** com borano (BH₃) e oxidação com água oxigenada em meio básico. O OH acaba no carbono menos substituído, e a adição é sin.

### Hidratação de alcinos

Nos alcinos, a água se soma com H₂SO₄ e sal de mercúrio (HgSO₄). Forma-se primeiro um **enol**, composto com OH ligado a carbono de dupla. O enol é instável e se converte em aldeído ou cetona, num equilíbrio chamado **tautomeria**. O etino dá etanal. Os demais alcinos terminais dão metilcetonas.

    HC≡CH + H₂O → CH₃–CHO

    CH₃–C≡CH + H₂O → CH₃–CO–CH₃

### Adição de álcool

Um álcool pode agir como a água, também com ácido e seguindo Markovnikov. O resultado é um **éter**. O metanol somado ao 2-metilpropeno, por exemplo, forma o éter metil-terc-butílico, (CH₃)₃C–O–CH₃.

## Halogenação

O Cl₂ e o Br₂ somam-se a duplas e formam **di-haletos vicinais**, com um halogênio em cada carbono vizinho. O flúor reage de modo violento e o iodo reage pouco, por isso a prática usa cloro e bromo.

    CH₂=CH₂ + Br₂ → BrCH₂–CH₂Br

O mecanismo é próprio. A dupla ataca um átomo de Br e forma um **íon bromônio**, um anel de três membros com carga positiva. O brometo, Br⁻, ataca pelo lado oposto. Os dois bromos entram em **faces opostas**: é a **adição anti**, às vezes chamada antiperiplanar. Em ciclopenteno, por exemplo, obtém-se o isômero *trans*.

A descoloração da solução de bromo é um teste clássico para identificar insaturação. A solução alaranjada perde a cor quando o Br₂ é consumido por alcenos ou alcinos.

Em **água**, o nucleófilo que abre o íon bromônio é a própria água, presente em excesso. Forma-se uma **haloidrina**, com Br e OH em carbonos vizinhos e em faces opostas.

    CH₂=CH₂ + Br₂ + H₂O → BrCH₂–CH₂OH + HBr

> [!pegadinha] Sin ou anti
> A hidrogenação catalítica é sin, com os dois H na mesma face. A halogenação com Br₂ é anti, com os bromos em faces opostas. Provas trocam essas duas orientações.

## Dienos conjugados

Um **dieno conjugado** tem duas duplas separadas por uma única ligação simples, como o buta-1,3-dieno. Os elétrons π se deslocam pelos quatro carbonos, efeito chamado **ressonância**. Com excesso de reagente, as duas duplas se rompem:

    CH₂=CH–CH=CH₂ + 2 Br₂ → BrCH₂–CHBr–CHBr–CH₂Br

Com **um mol** de reagente, há dois produtos possíveis. O H⁺ forma um carbocátion **alílico**, cuja carga positiva se divide entre os carbonos 2 e 4. O ânion pode atacar qualquer um deles.

| Adição | Posições que recebem H e Br | Produto com HBr | Favorecida |
| --- | --- | --- | --- |
| 1,2 | carbonos 1 e 2 | 3-bromobut-1-eno | a frio (controle cinético) |
| 1,4 | carbonos 1 e 4 | 1-bromobut-2-eno | a quente (controle termodinâmico) |

> [!resolvido] Dieno com um mol de HBr
> Enunciado: o buta-1,3-dieno recebe 1 mol de HBr a 40 °C. Qual produto predomina?
> Passo 1: o H⁺ entra no carbono 1 e forma o cátion alílico.
> Passo 2: a carga se divide entre os carbonos 2 e 4.
> Passo 3: a 40 °C há equilíbrio, e vence o produto mais estável.
> Resposta: 1-bromobut-2-eno, resultado da adição 1,4.

A 0 °C, o produto 1,2 predomina (cerca de 71%), pois se forma mais depressa e a reação quase não volta. A 40 °C, a reação se torna reversível e o equilíbrio favorece o produto 1,4 (cerca de 85%), mais estável, com a dupla no meio da cadeia.

> [!atencao] Temperatura manda
> Não há produto principal fixo em dieno conjugado. Sem a temperatura, muitas provas assumem a adição 1,4 como a mais estável.

## Anéis pequenos

O ciclopropano e, em menor grau, o ciclobutano têm **tensão angular**: os ângulos de ligação são forçados. Eles abrem o anel e reagem por adição.

    ciclopropano + H₂ → propano   (Ni, calor)

    ciclopropano + Br₂ → BrCH₂–CH₂–CH₂Br

O cicloexano, sem tensão relevante, prefere reações de substituição. O anel de cinco carbonos também resiste à abertura nas condições comuns.

A tensão explica essa diferença. No ciclopropano, os três carbonos formam um triângulo, e os ângulos internos de 60° ficam longe dos 109,5° que o carbono sp³ prefere. Há cerca de 115 kJ/mol de energia acumulada no anel. Ao abrir, essa energia é liberada. O ciclobutano é menos tensionado e exige condições mais enérgicas para se abrir. Já o cicloexano adota uma forma dobrada, chamada cadeira, praticamente sem tensão.

> [!exemplo] Anel que abre e anel que não abre
> Ao receber Br₂ no escuro, o ciclopropano forma 1,3-dibromopropano. O cicloexano, nas mesmas condições, não reage; só sob luz ocorre substituição de um H por Br.

## Adição nucleofílica à carbonila

A carbonila, C=O, é polar: o carbono é δ+ e o oxigênio δ−. O nucleófilo ataca o carbono, a ligação π se rompe e os elétrons vão para o oxigênio. Regra geral: o fragmento nucleofílico vai ao carbono, e o hidrogênio vai ao oxigênio.

Há dois caminhos:

- **em meio ácido**, o oxigênio é protonado primeiro, o que deixa o carbono mais positivo e facilita o ataque de um nucleófilo fraco;
- **em meio básico ou neutro**, um nucleófilo forte ataca primeiro, forma-se um alcóxido (C–O⁻) e a protonação vem depois, pela água ou por um álcool.

Compare os mecanismos com a mesma molécula. Na adição de HCN ao etanal em meio básico, o CN⁻ ataca o carbono, o oxigênio fica negativo e depois recebe um H⁺. Na formação do hemiacetal em meio ácido, o oxigênio ganha um H⁺ primeiro e só então o álcool ataca o carbono. Nos dois casos o grupo novo termina no carbono e o hidrogênio no oxigênio. As etapas são reversíveis, e o equilíbrio depende do reagente e das condições.

### Aldeído ou cetona

Aldeídos reagem mais que cetonas. Há duas razões. A cetona tem dois grupos no carbono, que atrapalham a aproximação do nucleófilo. Além disso, cada grupo alquila doa elétrons ao carbono e reduz a carga positiva. Anéis aromáticos ligados à carbonila também a estabilizam por ressonância e a tornam menos reativa.

### As adições mais cobradas

| Reagente | Produto | Observação |
| --- | --- | --- |
| H₂ (com catalisador) | álcool | aldeído dá primário; cetona dá secundário |
| H₂O | diol geminal | equilíbrio, produto pouco estável |
| HCN | cianidrina | grupos OH e CN no mesmo carbono |
| NaHSO₃ | composto bissulfítico | sólido útil para separar e identificar |
| Álcool (H⁺) | hemiacetal e acetal | reversível |
| RMgX, depois água | álcool | cria ligação C–C |

Na redução, usa-se H₂ com metal ou hidretos, como o NaBH₄ e o LiAlH₄.

    CH₃CHO + H₂ → CH₃CH₂OH

    CH₃COCH₃ + H₂ → CH₃CH(OH)CH₃

> [!resolvido] Cianidrina da propanona
> Enunciado: que produto resulta da adição de HCN à propanona?
> Passo 1: o CN⁻ ataca o carbono da carbonila, que tem duas metilas.
> Passo 2: o oxigênio recebe o H⁺.
> Passo 3: o carbono passa a ter quatro ligantes: duas metilas, OH e CN.
> Resposta: 2-hidroxi-2-metilpropanonitrila, uma cetocianidrina.

**Cianidrinas.** O HCN soma-se à carbonila e coloca OH e CN no mesmo carbono. A cadeia ganha um carbono. Se o substrato é aldeído, o produto pode ser chamado aldocianidrina; se é cetona, cetocianidrina.

**Hemiacetal e acetal.** Um álcool se adiciona e forma o **hemiacetal**, com OH e OR no mesmo carbono. Com mais álcool e ácido, o OH é trocado por outro OR e se obtém o **acetal**; essa segunda etapa é uma substituição. Retirar a água desloca o equilíbrio para o acetal. A glicose, em solução, está sobretudo na forma de hemiacetal cíclico.

### Compostos de Grignard

O **reagente de Grignard**, RMgX, é um composto organometálico obtido da reação de um haleto orgânico com magnésio em éter seco. O carbono ligado ao magnésio é δ− e age como nucleófilo. Ele se liga ao carbono da carbonila, e o grupo MgX vai ao oxigênio. Depois, a água ácida libera o álcool.

| Substrato | Álcool obtido |
| --- | --- |
| Metanal | primário |
| Outros aldeídos | secundário |
| Cetona | terciário |

> [!resolvido] Álcool formado com Grignard
> Enunciado: que álcool resulta do brometo de etilmagnésio (C₂H₅MgBr) com propanona, seguido de hidrólise?
> Passo 1: o grupo etil se liga ao carbono da carbonila.
> Passo 2: esse carbono já tinha duas metilas, e o oxigênio recebe MgBr e depois H.
> Passo 3: o carbono com OH fica ligado a três carbonos.
> Resposta: 2-metilbutan-2-ol, um álcool terciário.

> [!bizu] Contagem de carbonos
> Metanal mais Grignard: um carbono a mais, álcool primário. Quanto mais grupos já estiverem na carbonila, mais substituído fica o álcool.

## Mapa da seção

A tabela resume orientação e condições de cada adição.

| Reação | Condição | Orientação | Produto |
| --- | --- | --- | --- |
| Hidrogenação | Ni, Pt ou Pd | sin | alcano ou alceno |
| HX | sem peróxido | Markovnikov | haleto |
| HBr | com peróxido | anti-Markovnikov | haleto com Br no carbono menos substituído |
| X₂ | solvente inerte | anti | di-haleto vicinal |
| X₂ em água | água | anti | haloidrina |
| H₂O | H⁺ | Markovnikov | álcool |
| Água em alcino | H⁺ e Hg²⁺ | Markovnikov | aldeído ou cetona |
| Dieno com HBr | frio ou quente | 1,2 ou 1,4 | bromoalceno |
| Carbonila | nucleófilo | Nu no carbono | álcool e derivados |

### Para fixar
- Na adição, o substrato ganha átomos e perde ligação π ou abre um anel tensionado.
- Alcenos e alcinos sofrem adição eletrofílica; aldeídos e cetonas, adição nucleofílica.
- Na hidrogenação catalítica os dois hidrogênios entram do mesmo lado.
- Pela regra de Markovnikov, o H vai para o carbono da dupla que já tem mais hidrogênios.
- O efeito Kharasch ocorre só com HBr e peróxido, por mecanismo radicalar.
- A halogenação é anti, e em água produz haloidrina.
- A água em alcino forma enol, que vira aldeído (etino) ou cetona.
- Em dienos conjugados, o frio favorece a adição 1,2 e o calor, a 1,4.
- Aldeídos são mais reativos que cetonas na adição nucleofílica.
- Com Grignard, metanal dá álcool primário, outros aldeídos dão secundário e cetonas dão terciário.
