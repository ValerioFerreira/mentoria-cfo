---
id: "quimica/hibridizacao-carbono"
titulo: "Hibridização e geometria do carbono"
objetivo: "Determinar a hibridização, a geometria, os ângulos e o tipo de ligação dos átomos em moléculas orgânicas."
materias: ["quimica"]
base: [{"aula": "quimica/a16", "paginas": "13-29"}]
edital: ["geral:3.1a", "geral:3.3"]
prerequisitos: ["quimica/introducao-quimica-organica"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["OpenStax, Organic Chemistry, 1.9 sp Hybrid Orbitals and the Structure of Acetylene — https://openstax.org/books/organic-chemistry/pages/1-9-sp-hybrid-orbitals-and-the-structure-of-acetylene — consultado em 2026-11-25", "OpenStax, Organic Chemistry, 1.10 Hybridization of Nitrogen, Oxygen, Phosphorus, and Sulfur — https://openstax.org/books/organic-chemistry/pages/1-10-hybridization-of-nitrogen-oxygen-phosphorus-and-sulfur — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 20.1 Hydrocarbons — https://openstax.org/books/chemistry-2e/pages/20-1-hydrocarbons — consultado em 2026-11-25"]
notas: "Comprimentos e energias de ligação seguem a tabela 1.2 do OpenStax. O comprimento da ligação C-C no benzeno (cerca de 139 pm) é dado escolar consolidado, sem fonte aberta nesta rodada. Fonte traz C=O na linha da ligação dupla carbono-carbono; a seção usa C=C. Aviso de cobertura 0,53: os termos ausentes são grafias e verbos do material-base (180o, s1p3, ilustrar, resumir); os assuntos estão cobertos."
---

Um carbono pode ocupar o centro de um tetraedro, o meio de um triângulo plano ou uma posição em linha reta. A explicação está na **hibridização**, a combinação de orbitais do próprio átomo. Com ela se preveem ângulos, forma das moléculas e tipos de ligação. As provas costumam pedir que se classifique cada carbono de uma estrutura e se contem ligações σ e π.

> [!objetivos]
> - Explicar por que o carbono faz quatro ligações a partir da hibridização.
> - Diferenciar ligações σ e π pela forma de sobreposição dos orbitais.
> - Determinar a hibridização, a geometria e o ângulo de carbono, nitrogênio e oxigênio.
> - Comparar comprimento e força de ligações simples, duplas e triplas.
> - Relacionar a polaridade das ligações covalentes com o comportamento das moléculas.

## Orbitais e a necessidade da hibridização

### O que é um orbital

**Orbital** é a região em torno do núcleo onde a probabilidade de encontrar o elétron é alta. Cada orbital comporta até dois elétrons, de spins opostos. Interessam aqui dois formatos: o orbital **s**, esférico, e o orbital **p**, em forma de haltere, com três orientações perpendiculares (px, py e pz).

Uma **ligação covalente** surge quando dois orbitais, cada um com um elétron, se sobrepõem. O par fica entre os dois núcleos e é compartilhado.

### O problema do carbono

No estado fundamental, o carbono é 1s² 2s² 2p². Na camada de valência há o 2s cheio e apenas dois orbitais p com um elétron cada. Por essa distribuição, o carbono faria duas ligações. No metano, porém, ele faz quatro ligações C−H idênticas.

O modelo resolve o impasse em duas etapas. Primeiro, um elétron do 2s é promovido ao orbital 2p vazio, o que deixa quatro orbitais com um elétron. Depois, orbitais s e p se **misturam** e geram orbitais **híbridos**, todos com a mesma forma e energia, orientados para ficarem o mais distantes possível.

A figura abaixo compara os três tipos de mistura do carbono.

```svg Orbitais disponíveis em cada tipo de hibridização
<svg viewBox="0 0 600 230" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="600" height="230" fill="#ffffff"/>
<text x="20" y="30" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">Hibridização</text>
<text x="190" y="30" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">Orbitais híbridos</text>
<text x="420" y="30" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">Orbitais p puros</text>
<text x="20" y="75" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e">sp³</text>
<rect x="190" y="55" width="40" height="30" fill="#e9a90c"/><rect x="236" y="55" width="40" height="30" fill="#e9a90c"/><rect x="282" y="55" width="40" height="30" fill="#e9a90c"/><rect x="328" y="55" width="40" height="30" fill="#e9a90c"/>
<text x="420" y="75" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778">nenhum</text>
<text x="20" y="135" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e">sp²</text>
<rect x="190" y="115" width="40" height="30" fill="#e9a90c"/><rect x="236" y="115" width="40" height="30" fill="#e9a90c"/><rect x="282" y="115" width="40" height="30" fill="#e9a90c"/>
<rect x="420" y="115" width="40" height="30" fill="#2563eb"/>
<text x="470" y="135" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">1 ligação π</text>
<text x="20" y="195" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e">sp</text>
<rect x="190" y="175" width="40" height="30" fill="#e9a90c"/><rect x="236" y="175" width="40" height="30" fill="#e9a90c"/>
<rect x="420" y="175" width="40" height="30" fill="#2563eb"/><rect x="466" y="175" width="40" height="30" fill="#2563eb"/>
<text x="515" y="195" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">2 π</text>
</svg>
```

A soma é sempre quatro: a hibridização não cria nem destrói orbitais. Se três híbridos são usados, resta um p; se dois, restam dois.

> [!bizu] O expoente conta os orbitais p
> Em sp³ entram um s e **três** p; em sp², um s e **dois** p; em sp, um s e **um** p. Os p que ficam de fora são os que fazem as ligações π.

## Ligações σ e π

A **ligação σ** resulta da sobreposição **frontal** de orbitais, ao longo do eixo que une os dois núcleos. A densidade eletrônica fica concentrada entre eles. A **ligação π** resulta da sobreposição **lateral** de dois orbitais p paralelos, com a densidade acima e abaixo do eixo.

A tabela compara as duas.

| Aspecto | Ligação σ | Ligação π |
| --- | --- | --- |
| Sobreposição | Frontal | Lateral |
| Orbitais | Híbridos, s ou p no eixo | p puros paralelos |
| Força | Maior | Menor |
| Rotação em torno da ligação | Permitida | Bloqueada |
| Quantas entre dois átomos | Uma | Nenhuma, uma ou duas |

Entre dois átomos há sempre uma e apenas uma ligação σ. A segunda e a terceira ligações são π. A ligação π, por sobrepor menos, é a que se rompe primeiro nas reações de adição, mas a dupla inteira (σ + π) é mais forte que uma simples.

> [!pegadinha] Mais fraca não quer dizer que a dupla é fraca
> A ligação π é mais fraca que a σ. A **dupla** C=C, contudo, é mais forte que a simples C−C, pois soma as duas ligações. Um item que diga que a dupla é mais fraca que a simples está errado.

## Hibridização sp³

Quando o carbono se liga a **quatro** átomos, usa quatro orbitais **sp³**, cada um com 25% de caráter s e 75% de caráter p. Todas as ligações são σ. Para ficarem afastados ao máximo, os orbitais apontam para os vértices de um **tetraedro**, com ângulo de **109,5°** entre si.

No metano, CH₄, cada híbrido sp³ se sobrepõe ao orbital 1s de um hidrogênio. No etano, H₃C−CH₃, um sp³ de cada carbono forma a ligação C−C, e a molécula pode girar em torno dela. Cadeias longas de carbonos sp³ adotam forma em **zigue-zague**, daí o desenho de linha.

A geometria é explicada pelo modelo **VSEPR**, que trata da repulsão entre os pares de elétrons mais externos: eles se afastam o máximo possível, e uma ligação múltipla conta como uma só região. Com quatro regiões, o arranjo é tetraédrico.

> [!exemplo] Representação no espaço
> Em desenho de perspectiva, o traço comum fica no plano do papel, a cunha cheia vem na direção do observador e a cunha tracejada vai para trás. No gás de cozinha, o propano tem três carbonos sp³ e nenhum átomo em dupla ou tripla ligação.

## Hibridização sp²

Quando o carbono se liga a **três** átomos, um deles por dupla ligação, mistura um orbital s com dois p. Resultam três híbridos **sp²**, com cerca de 33% de caráter s, e um **p puro**. Os híbridos ficam no mesmo plano, a **120°**: geometria **trigonal plana**. O p puro é perpendicular a esse plano.

No eteno, H₂C=CH₂, a dupla é composta por uma σ (sp²-sp²) e uma π (p-p). Para a sobreposição lateral, os p precisam ficar paralelos. Por isso, todos os seis átomos do eteno estão no mesmo plano, e não há rotação livre em torno da dupla.

O carbono da **carbonila** (C=O) também é sp², como no propanal e na acetona. No **benzeno**, os seis carbonos são sp²; os seis orbitais p se sobrepõem em todo o anel e formam uma nuvem π **deslocalizada**. Por isso as seis ligações C−C têm o mesmo comprimento, intermediário entre simples e dupla.

> [!atencao] Planaridade
> Anel aromático é plano. Um anel de seis carbonos sp³, como o ciclo-hexano, não é plano: assume formas dobradas, como a conformação em cadeira.

## Hibridização sp

Quando o carbono se liga a **dois** átomos, mistura um s e um p, formando dois híbridos **sp** (50% de caráter s) e sobrando dois p puros. Os híbridos apontam em sentidos opostos, a **180°**: geometria **linear**. Há duas situações:

1. uma ligação tripla e uma simples (−C≡), como no etino, HC≡CH;
2. duas ligações duplas no mesmo carbono (=C=), como no carbono central do propadieno, H₂C=C=CH₂, e no CO₂.

No propadieno, o carbono central é sp e os das pontas são sp². Os dois planos das duplas ficam perpendiculares entre si, porque o carbono central usa um p diferente para cada ligação π.

> [!resolvido] Hibridização de cada carbono
> **Enunciado:** indique a hibridização dos carbonos de CH₃−CH=CH−C≡N.
>
> **Raciocínio:** conte os vizinhos de cada carbono e olhe as ligações múltiplas. O C do CH₃ tem quatro ligantes, só simples: sp³. Os dois carbonos da dupla têm três ligantes cada: sp². O carbono da tripla com N tem dois ligantes: sp.
>
> **Resposta:** sp³, sp², sp², sp.

## Comparando as três hibridizações

Quanto **maior o caráter s**, mais perto do núcleo ficam os elétrons e mais **curta e forte** é a ligação. E quanto mais ligações entre os mesmos carbonos, menor a distância. A tabela traz valores de referência para moléculas simples.

| Molécula | Ligação | C−C (pm) | C−H (pm) |
| --- | --- | --- | --- |
| Etano | C−C (sp³) | 153 | 109 |
| Eteno | C=C (sp²) | 134 | 109 |
| Etino | C≡C (sp) | 120 | 106 |

A força da ligação entre carbonos cresce na mesma ordem: cerca de 377 kJ/mol no etano, 728 no eteno e 965 no etino. Observe que a dupla não vale o dobro da simples, pois a π contribui menos. No benzeno, cada ligação C−C mede cerca de 139 pm, entre a simples e a dupla.

O gráfico abaixo mostra que o comprimento cai à medida que a força cresce.

```grafico Força da ligação entre dois carbonos
{"tipo": "barras", "titulo": "Ligação entre carbonos: força em três moléculas", "eixoY": "energia (kJ/mol)", "categorias": ["etano (C−C)", "eteno (C=C)", "etino (C≡C)"], "series": [{"rotulo": "energia de ligação", "valores": [377, 728, 965]}]}
```

Na tabela seguinte estão as informações que mais se pedem.

| Característica | sp³ | sp² | sp |
| --- | --- | --- | --- |
| Ligantes no carbono | 4 | 3 | 2 |
| Ligações σ e π | 4 σ | 3 σ e 1 π | 2 σ e 2 π |
| Geometria | Tetraédrica | Trigonal plana | Linear |
| Ângulo | 109,5° | 120° | 180° |
| Caráter s | 25% | 33% | 50% |

> [!resolvido] Contagem de ligações σ e π
> **Enunciado:** quantas ligações σ e π existem na propenal, CH₂=CH−CHO?
>
> **Raciocínio:** liste as ligações. Há quatro C−H (duas no primeiro carbono, uma no segundo, uma no terceiro). Entre os átomos pesados há C=C, C−C e C=O. Cada uma dessas três tem uma σ. As duas duplas acrescentam duas π.
>
> **Resposta:** 7 σ (4 + 3) e 2 π.

## Hibridização de outros átomos

Nitrogênio, oxigênio e enxofre também usam híbridos. A diferença é que os **pares de elétrons não ligantes** ocupam orbitais híbridos. Por isso conta-se o número de **regiões** ao redor do átomo: ligantes mais pares livres.

| Regiões | Hibridização | Exemplos |
| --- | --- | --- |
| 4 | sp³ | N da metilamina, O do etanol e da água |
| 3 | sp² | N de uma imina (C=N), O da carbonila |
| 2 | sp | N de uma nitrila (C≡N) |

No átomo com quatro regiões, a **geometria molecular** descreve só a posição dos átomos. A amônia, com um par livre, é **piramidal**, com ângulos próximos de 107°; a água, com dois, é **angular**, próxima de 104,5°. Na metilamina, os ângulos em torno do N ficam perto de 107° a 110°, e no metanol o ângulo C−O−H é de cerca de 108,5°. Pares livres repelem mais que pares ligantes e, por isso, fecham o ângulo em relação a 109,5°.

> [!atencao] Heteroátomo vizinho de ligação π
> Quando um N ou O com par livre está ligado a um carbono de dupla ligação, como no grupo amida, o par pode se deslocar para a vizinhança. O nitrogênio da amida é praticamente plano e costuma ser descrito como sp². Questões elementares, porém, costumam aplicar a contagem simples de regiões. Leia o que o enunciado pretende.

Um exemplo reúne as três hibridizações do carbono: a acrilonitrila, usada na fabricação de fibras sintéticas.

```molecula Acrilonitrila com carbonos sp² e sp
{"smiles": "C=CC#N", "rotulo": "acrilonitrila (propenonitrila)"}
```

Os dois carbonos da dupla são sp², o carbono ligado ao nitrogênio é sp e o próprio nitrogênio também é sp, com um par livre no outro híbrido.

> [!resolvido] Hibridização com heteroátomos
> **Enunciado:** na molécula de ácido acético, CH₃−COOH, indique a hibridização dos carbonos e dos oxigênios.
>
> **Raciocínio:** o carbono do CH₃ tem quatro ligantes (sp³). O da carboxila tem três (sp²). O oxigênio da dupla tem um ligante e dois pares livres, três regiões (sp²). O oxigênio do OH tem dois ligantes e dois pares livres, quatro regiões; pela contagem simples, é sp³.
>
> **Resposta:** C sp³ e sp²; O da dupla sp²; O da hidroxila sp³.

O esquema resume o caminho de decisão para um carbono neutro.

```mermaid Como achar a hibridização do carbono
flowchart TD
  A[Quantos átomos ligados] -->|quatro| B[sp³ tetraédrico]
  A -->|três| C[sp² trigonal plano]
  A -->|dois| D[sp linear]
```

## Diamante e grafite

O carbono puro aparece em formas diferentes, chamadas **alótropos**: substâncias simples do mesmo elemento com arranjos distintos de átomos. A hibridização explica boa parte da diferença de propriedades.

No **diamante**, cada carbono se liga a quatro outros por ligações σ, é sp³ e fica no centro de um tetraedro. A rede covalente se estende nas três direções, sem elétrons livres. O resultado é um sólido muito duro, de ponto de fusão altíssimo e mau condutor de eletricidade.

No **grafite**, cada carbono se liga a três outros e é sp². Os átomos formam camadas planas de hexágonos. O quarto elétron de cada um fica em um orbital p, deslocalizado por toda a camada, o que permite conduzir corrente. Entre as camadas há apenas interações fracas, por isso elas deslizam: o grafite é macio, serve em lápis e como lubrificante sólido. O **grafeno** é uma única dessas camadas, e os fulerenos, como o C₆₀, também têm carbonos aproximadamente sp².

A tabela resume o contraste.

| Propriedade | Diamante | Grafite |
| --- | --- | --- |
| Hibridização | sp³ | sp² |
| Ligantes de cada carbono | 4 | 3 |
| Estrutura | Rede tridimensional | Camadas planas |
| Condução elétrica | Não conduz | Conduz |
| Dureza | Muito alta | Baixa |

> [!pegadinha] Mesmo elemento, hibridização diferente
> Diamante e grafite são feitos só de carbono, mas não têm a mesma hibridização. É sp³ no diamante e sp² no grafite.

## Ligações químicas nos compostos orgânicos

Nas moléculas orgânicas predomina a ligação **covalente**, em que os átomos compartilham elétrons. Entre átomos iguais, como C−C, a ligação é apolar. Entre átomos de eletronegatividades diferentes, o par fica mais perto do mais eletronegativo, e a ligação é **polar**. A ordem F > O > N ≈ Cl > C > H guia a análise.

A ligação C−H é pouco polar, por isso os hidrocarbonetos são apolares. Já C−O, O−H, N−H e C=O são polares. A ligação **O−H** e a **N−H** permitem **ligações de hidrogênio** entre moléculas, que elevam pontos de ebulição: o etanol ferve bem acima do éter de mesma fórmula, o metoximetano. Alguns compostos orgânicos têm também ligações **iônicas**, como o acetato de sódio, CH₃COO⁻Na⁺, um sal de ácido orgânico.

Como a polaridade da molécula soma os dipolos no espaço, a geometria pesa no resultado. O tetraclorometano, CCl₄, tem quatro ligações polares, mas a simetria tetraédrica as cancela, e a molécula é apolar. O clorofórmio, CHCl₃, é polar.

> [!pegadinha] Ligação polar em molécula apolar
> Ligação polar não garante molécula polar. Compare a soma dos dipolos: moléculas simétricas, como CCl₄ e CO₂, são apolares.

## Mapa da seção

A tabela concentra o roteiro de resolução.

| Se o carbono tem | Hibridização | Geometria e ângulo | Ligações π |
| --- | --- | --- | --- |
| Quatro simples | sp³ | Tetraédrica, 109,5° | 0 |
| Uma dupla | sp² | Trigonal plana, 120° | 1 |
| Uma tripla ou duas duplas | sp | Linear, 180° | 2 |

Para os alótropos, vale a mesma leitura: diamante sp³, grafite sp².

### Para fixar

- O expoente da hibridização indica quantos orbitais p entram na mistura; os que sobram formam ligações π.
- Toda ligação simples é σ; a dupla tem uma σ e uma π; a tripla, uma σ e duas π.
- Carbono com quatro ligantes é sp³, com três é sp² e com dois é sp.
- Quanto maior o caráter s, mais curta e forte é a ligação.
- Para N e O, some ligantes e pares não ligantes para achar a hibridização.
- Eteno e benzeno são planos; o etino é linear; o metano é tetraédrico.
- No diamante o carbono é sp³; no grafite é sp², e por isso o grafite conduz corrente.
- Ligações polares podem se cancelar em moléculas simétricas.
