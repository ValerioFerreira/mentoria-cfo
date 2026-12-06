---
id: "quimica/funcoes-organicas"
titulo: "Funções orgânicas oxigenadas, nitrogenadas e halogenadas"
objetivo: "Reconhecer os grupos funcionais e identificar as funções orgânicas presentes em uma molécula."
materias: ["quimica"]
base: [{"aula": "quimica/a18", "paginas": "3-14"}]
edital: ["geral:3.1b"]
prerequisitos: ["quimica/classificacao-cadeias"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["IUPAC, Recommendations 2013 (Blue Book), capítulo P-4, ordem de preferência das classes — https://iupac.qmul.ac.uk/BlueBook/P4.html — consultado em 2026-11-25", "UFSC, Química para Ciências Biológicas (material de curso, PDF) — https://uab.ufsc.br/biologia/files/2020/08/Qu%C3%ADmica-para-Ci%C3%AAncias-Biol%C3%B3gicas.pdf — consultado em 2026-11-25"]
notas: "SMILES e fórmulas conferidos com RDKit. A fonte descreve o primeiro passo da formação de amida como reação ácido-base de Lewis; a transferência de próton é de Brønsted."
---

Uma mesma cadeia de carbonos pode ser um combustível, um remédio ou um veneno conforme os átomos que carrega. Os agrupamentos que definem esse comportamento são os **grupos funcionais**. As provas pedem, com frequência, que se identifiquem todas as funções presentes em um desenho de fármaco, aditivo ou produto químico.

> [!objetivos]
> - Definir função orgânica e grupo funcional.
> - Reconhecer as funções oxigenadas, inclusive derivados de ácidos carboxílicos.
> - Reconhecer as funções nitrogenadas e halogenadas.
> - Identificar várias funções em uma mesma molécula.

## Grupos funcionais

Uma **função orgânica** reúne compostos com propriedades químicas parecidas. O **grupo funcional** é o átomo ou conjunto de átomos que a caracteriza. Nas fórmulas gerais, **R** representa um grupo carbônico qualquer e **Ar** um grupo aromático. Quando há dois grupos diferentes, usam-se R e R'.

O método de identificação é direto: procure os heteroátomos (O, N, halogênios) e olhe **a que eles estão ligados** e como. O oxigênio, por exemplo, pode aparecer em oito situações diferentes só neste texto.

A tabela abaixo dá uma visão de conjunto das grandes famílias antes do detalhamento.

| Família | Heteroátomo presente | Exemplos de funções |
| --- | --- | --- |
| Oxigenadas | O | álcool, fenol, éter, aldeído, cetona, ácido, éster |
| Nitrogenadas | N | amina, amida, nitrila, nitrocomposto |
| Halogenadas | F, Cl, Br, I | haletos orgânicos |

Algumas funções entram em duas famílias: o nitrocomposto e a amida têm N e O. Hidrocarbonetos, formados só por C e H, são a base sobre a qual os grupos funcionais são colocados.

## Funções oxigenadas

### Grupo hidroxila

O grupo **hidroxila** (−OH) aparece em três funções, que se distinguem pelo carbono em que está preso.

| Função | Onde está o OH | Exemplo |
| --- | --- | --- |
| Álcool | Carbono saturado | etanol, CH₃CH₂OH |
| Enol | Carbono de dupla C=C | etenol, CH₂=CHOH |
| Fenol | Diretamente no anel aromático | fenol, C₆H₅OH |

Os álcoois classificam-se pelo carbono que leva o OH: **primário** (etanol), **secundário** (propan-2-ol) ou **terciário** (2-metilpropan-2-ol). Pelo número de hidroxilas, são monoálcoois, diálcoois ou poliálcoois, como a glicerina (propano-1,2,3-triol). O enol é instável e costuma converter-se no aldeído ou na cetona correspondente.

As estruturas mostram a diferença entre os três.

```molecula Hidroxila em carbono saturado, em dupla e no anel
[{"smiles": "OCc1ccccc1", "rotulo": "álcool benzílico (álcool)"}, {"smiles": "C=CO", "rotulo": "etenol (enol)"}, {"smiles": "Oc1ccccc1", "rotulo": "fenol"}]
```

> [!pegadinha] OH perto do anel não é fenol
> O álcool benzílico, C₆H₅CH₂OH, tem anel aromático, mas o OH está em um CH₂. É **álcool**. Fenol exige o OH ligado ao próprio anel.

### Éteres

No **éter**, o oxigênio fica entre dois grupos carbônicos: R−O−R'. O etoxietano, CH₃CH₂OCH₂CH₃, é o antigo "éter" usado como solvente. Muito inflamável, ele pode formar peróxidos explosivos quando exposto ao ar e à luz.

### Carbonila: aldeídos e cetonas

A **carbonila** é o grupo C=O. No **aldeído**, ela está na ponta da cadeia, com pelo menos um H (−CHO), como no etanal. Na **cetona**, fica entre dois carbonos, como na propanona (acetona). Com o mesmo número de carbonos, aldeído e cetona podem ter a mesma fórmula molecular: propanal e propanona são C₃H₆O, ou seja, **isômeros de função**.

### Ácidos carboxílicos

A **carboxila**, −COOH, reúne carbonila e hidroxila no mesmo carbono. Exemplos: ácido metanoico (fórmico), etanoico (acético, no vinagre) e benzoico. A carboxila não deve ser lida como álcool mais cetona: é uma função única.

## Derivados de ácidos carboxílicos

São compostos em que o OH da carboxila foi substituído por outro grupo. A tabela resume os principais.

| Derivado | Grupo | Exemplo |
| --- | --- | --- |
| Éster | R−COO−R' | etanoato de etila |
| Anidrido | R−CO−O−CO−R' | anidrido etanoico |
| Haleto de acila | R−COCl (ou Br) | cloreto de etanoíla |
| Amida | R−CO−N | etanamida |
| Sal de ácido | R−COO⁻ com cátion | benzoato de amônio |

O **éster** surge da reação de um ácido com um álcool, chamada **esterificação**, que também forma água. A reação é reversível: o sentido contrário é a **hidrólise** do éster. Os ésteres de baixa massa molar têm cheiro agradável e aromatizam alimentos.

    ácido + álcool → éster + água (reversível, com catalisador ácido)

O **anidrido** resulta da perda de uma molécula de água entre duas moléculas de ácido. O **sal** surge da neutralização do ácido por uma base: o hidrogênio da carboxila sai, o ânion carboxilato recebe um cátion (Na⁺, K⁺ ou NH₄⁺). O estearato de sódio é um exemplo, presente em sabões.

A **amida** tem o nitrogênio ligado diretamente à carbonila. Pode ser formada por um ácido e amônia ou amina sob aquecimento. É **simples** se o N tem dois hidrogênios, **monossubstituída** se um deles foi trocado por grupo carbônico e **dissubstituída** se os dois.

> [!pegadinha] Éster ou éter
> No éter, o O está ligado a dois grupos sem carbonila vizinha. No éster, há **C=O** ao lado do O ligado a outro carbono. Um item que troque os dois explora a semelhança dos nomes.

## Funções nitrogenadas

### Aminas

As **aminas** derivam da amônia pela troca de um ou mais H por grupos carbônicos. A classificação conta quantos grupos o nitrogênio tem: **primária** (um, como a etanamina), **secundária** (dois, como a dimetilamina) ou **terciária** (três, como a trimetilamina).

> [!atencao] Primária, secundária e terciária não contam igual
> Em álcoois, conta-se o **carbono** que leva o OH. Em aminas, contam-se os **grupos presos ao N**. A terc-butilamina, apesar do nome, é amina primária.

### Nitrilas, isonitrilas e nitrocompostos

A **nitrila** tem o grupo −C≡N ligado pelo carbono, como a etanonitrila (acetonitrila). Na **isonitrila**, a ligação ao grupo carbônico é feita pelo nitrogênio, R−N≡C. O **nitrocomposto** tem o grupo −NO₂ ligado a carbono, como o nitrobenzeno. Muitos nitrocompostos são explosivos, caso do trinitrotolueno (TNT).

## Haletos orgânicos

Nos **haletos orgânicos**, um ou mais halogênios (F, Cl, Br, I) substituem hidrogênios de um hidrocarboneto, como no clorometano e no clorobenzeno. Há **haletos de alquila**, com halogênio em carbono saturado, e **haletos de arila**, com o halogênio no anel. Pelo número de halogênios, fala-se em mono, di ou tri-haletos, e há classificação primária, secundária e terciária conforme o carbono portador. O triclorometano (clorofórmio) é um tri-haleto.

Os haletos são, em geral, mais densos que os hidrocarbonetos correspondentes e pouco solúveis em água. Muitos serviram como solventes e agentes de refrigeração; os clorofluorcarbonetos (CFC) foram restringidos porque degradam a camada de ozônio. Na identificação, basta que haja ligação direta entre carbono e halogênio. Atenção: no cloreto de acila, o cloro está ligado à carbonila, e a função é a de **haleto de acila**, um derivado de ácido, e não um haleto de alquila.

```molecula Funções nitrogenadas e halogenadas
[{"smiles": "CCN", "rotulo": "etanamina"}, {"smiles": "CC(N)=O", "rotulo": "etanamida"}, {"smiles": "CC#N", "rotulo": "etanonitrila"}, {"smiles": "O=[N+]([O-])c1ccccc1", "rotulo": "nitrobenzeno"}, {"smiles": "ClC(Cl)Cl", "rotulo": "triclorometano"}]
```

## Várias funções na mesma molécula

Compostos reais costumam ter mais de um grupo funcional. Analise cada heteroátomo separadamente.

> [!resolvido] Identificando as funções de um fármaco
> **Enunciado:** o paracetamol tem um anel benzênico com um OH e, na posição oposta, o grupo NH−CO−CH₃. Quais funções ele tem?
>
> **Raciocínio:** o OH ligado direto ao anel é fenol. O nitrogênio ligado à carbonila é amida (não amina).
>
> **Resposta:** fenol e amida.

> [!resolvido] Analisando um composto de cheiro adocicado
> **Enunciado:** que funções há na vanilina, anel com −CHO, −OH e −O−CH₃?
>
> **Raciocínio:** −CHO na ponta é aldeído. O OH no anel é fenol. O oxigênio entre o anel e o metila é éter.
>
> **Resposta:** aldeído, fenol e éter.

```molecula Duas substâncias com várias funções
[{"smiles": "CC(=O)Nc1ccc(O)cc1", "rotulo": "paracetamol"}, {"smiles": "COc1cc(C=O)ccc1O", "rotulo": "vanilina"}]
```

O fluxograma ajuda a decidir sobre o oxigênio.

```mermaid Roteiro para um oxigênio da molécula
flowchart TD
  A{Este O está em C=O?} -->|sim| B{Vizinho da carbonila}
  A -->|não| C{Este O tem H?}
  B --> D[H aldeído, C cetona]
  B --> E[OH ácido, O-C éster, N amida]
  C -->|sim| F[Álcool, enol ou fenol]
  C -->|não| H{Está ligado a N?}
  H -->|sim, em NO₂| I[Nitrocomposto]
  H -->|não, entre dois C| G[Éter, se nenhum C for de carbonila; senão, éster]
```

## Nomes que ajudam a reconhecer

A terminação do nome revela a função: **ol** (álcool), **al** (aldeído), **ona** (cetona), **oico** (ácido), **oato** (éster ou sal), **amida**, **amina** e **nitrila**. Éteres costumam ser nomeados com **óxi**, como em metoxietano. Essas pistas confirmam o que o desenho mostra.

Alguns nomes usuais também são cobrados: **acetona** (propanona), **formol** (solução aquosa de metanal), **vinagre** (solução de ácido acético), **glicerina** (propanotriol), **éter** (etoxietano) e **anilina** (fenilamina, uma amina aromática). O nome usual não segue sempre a terminação sistemática, por isso confira a estrutura antes de responder. A palavra formol, por exemplo, termina como álcool, mas designa um aldeído em água, e a palavra glicerina designa um poliálcool apesar do final ina.

Os prefixos também orientam: **hidroxi** indica um OH tratado como ramo, **amino** um NH₂ como ramo e **oxo** um oxigênio de carbonila.

## Mapa da seção

A tabela concentra os grupos funcionais.

| Função | Grupo característico |
| --- | --- |
| Álcool, enol, fenol | OH em C saturado, em C=C, no anel |
| Éter | C−O−C |
| Aldeído e cetona | C=O na ponta e no meio |
| Ácido e éster | COOH e COO−C |
| Amida e amina | CO−N e N ligado a C sem carbonila |
| Nitrila e nitro | C≡N e NO₂ |
| Haleto | C−halogênio |

### Para fixar

- Álcool tem OH em carbono saturado; fenol, no anel aromático; enol, em carbono de dupla.
- Aldeído tem carbonila na ponta; cetona, entre dois carbonos.
- Éter é C−O−C; éster tem carbonila ao lado do oxigênio.
- Ácidos carboxílicos originam ésteres, anidridos, haletos de acila, amidas e sais.
- Amina tem N sem carbonila vizinha; amida tem N ligado à carbonila.
- Haletos orgânicos têm halogênio ligado a carbono.
- Uma molécula pode apresentar várias funções ao mesmo tempo.
