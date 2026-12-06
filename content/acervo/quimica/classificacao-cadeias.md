---
id: "quimica/classificacao-cadeias"
titulo: "Classificação do carbono e das cadeias carbônicas"
objetivo: "Classificar carbonos e cadeias carbônicas quanto a ligantes, saturação, fechamento, ramificação, natureza e aromaticidade."
materias: ["quimica"]
base: [{"aula": "quimica/a16", "paginas": "30-35"}]
edital: ["geral:3.1a"]
prerequisitos: ["quimica/introducao-quimica-organica"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["OpenStax, Chemistry 2e, 20.1 Hydrocarbons — https://openstax.org/books/chemistry-2e/pages/20-1-hydrocarbons — consultado em 2026-11-25"]
notas: "Convenções de classificação (primário a quaternário, cadeias) seguem o ensino médio brasileiro; não há norma IUPAC para elas. SMILES e fórmulas conferidos com RDKit. A fonte restringe a classificação primário-quaternário a carbono sp³; a seção a aplica a qualquer carbono, como na prática escolar."
---

Antes de nomear ou prever o comportamento de um composto orgânico, é preciso descrever o esqueleto de carbonos. Cada carbono recebe um nome conforme os vizinhos, e a cadeia inteira é descrita por um conjunto de adjetivos. Nas provas, um desenho vem com várias alternativas do tipo "aberta, saturada e heterogênea", e basta uma palavra errada para descartar a opção.

> [!objetivos]
> - Classificar carbonos como primários, secundários, terciários ou quaternários.
> - Distinguir carbonos saturados, insaturados e quirais.
> - Classificar cadeias quanto a fechamento, saturação, natureza e ramificação.
> - Diferenciar cadeias aromáticas de alicíclicas.

## Classificação do átomo de carbono

### Pelo número de carbonos vizinhos

Conte **quantos carbonos** estão ligados diretamente ao carbono analisado. Hidrogênio e outros elementos não entram na conta.

| Carbonos vizinhos | Classificação |
| --- | --- |
| 0 | Nulário (metílico, no metano) |
| 1 | Primário |
| 2 | Secundário |
| 3 | Terciário |
| 4 | Quaternário |

O número de ligações com o vizinho não importa: no eteno, cada carbono está ligado a **um** carbono e é primário, mesmo com a dupla. No etanol, CH₃CH₂OH, ambos os carbonos são primários, porque o oxigênio não conta.

> [!resolvido] Classificação em uma cadeia ramificada
> **Enunciado:** classifique os carbonos do 2,2,3-trimetilpentano, CH₃−C(CH₃)₂−CH(CH₃)−CH₂−CH₃.
>
> **Raciocínio:** marque cada carbono e conte os vizinhos de carbono. O C1 e os dois metilas presos ao C2 têm um vizinho; o metil do C3 e o C5 também. O C2 liga-se a C1, C3 e dois metilas: quatro. O C3 liga-se a C2, C4 e um metil: três. O C4 liga-se a C3 e C5: dois.
>
> **Resposta:** cinco primários, um secundário, um terciário e um quaternário, total de oito carbonos.

> [!pegadinha] Contar ligações em vez de vizinhos
> A classificação conta **átomos de carbono** vizinhos, e não o número de ligações. Um carbono com dupla para outro carbono não vira secundário por isso.

### Saturação e quiralidade

Um carbono é **saturado** quando faz apenas ligações simples. É **insaturado** quando participa de ligação dupla ou tripla com outro carbono. Na classificação de cadeias, ligação dupla com O ou N, como em C=O, não torna a cadeia insaturada. Por exemplo, na propanona, CH₃COCH₃, a cadeia é saturada.

O carbono **quiral**, ou assimétrico, está ligado a **quatro grupos diferentes**. No butan-2-ol, o C2 liga-se a H, OH, CH₃ e CH₂CH₃, logo é quiral. No propan-2-ol, o C2 tem dois grupos CH₃ iguais e não é quiral. Carbono com dupla ou tripla nunca é quiral, pois tem menos de quatro ligantes.

```molecula Carbono quiral e carbono não quiral
[{"smiles": "CC[C@H](C)O", "rotulo": "butan-2-ol: C2 quiral"}, {"smiles": "CC(C)O", "rotulo": "propan-2-ol: sem quiral"}]
```

## Classificação das cadeias

Uma **cadeia carbônica** é o conjunto de átomos de carbono ligados entre si, mais os heteroátomos que ficam entre eles. Classifica-se por critérios independentes, e cada um responde a uma pergunta.

O esquema reúne os critérios.

```mermaid Critérios para classificar uma cadeia
flowchart LR
  C[Cadeia carbônica] --> F[Tem anel]
  C --> S[Dupla ou tripla entre C]
  C --> H[Heteroátomo entre C]
  C --> R[Tem ramos]
```

### Aberta, fechada e mista

A cadeia **aberta** (acíclica ou alifática) tem extremidades livres. A **fechada** (cíclica) forma um anel sem extremidades. A **mista** tem um anel e uma parte aberta, como o etilbenzeno.

### Saturada e insaturada

A **saturada** tem só ligações simples entre carbonos. A **insaturada** tem ao menos uma dupla ou tripla entre dois carbonos. No benzeno, as ligações π ficam deslocalizadas no anel, e o composto é classificado como aromático.

### Homogênea e heterogênea

**Heteroátomo** é um átomo diferente de carbono, como O, N, S ou P, que fica **entre dois carbonos** da cadeia. Se há heteroátomo nessa posição, a cadeia é **heterogênea**; caso contrário, **homogênea**.

No metoximetano, CH₃−O−CH₃, o oxigênio está entre carbonos: cadeia heterogênea. No etanol, o O está na ponta, ligado a um só carbono: cadeia homogênea. Em anéis, um heteroátomo no ciclo forma um **heterociclo**, como a piridina.

> [!pegadinha] Heteroátomo precisa estar no meio
> Oxigênio ou nitrogênio ligado a apenas um carbono não torna a cadeia heterogênea. O ácido acético e a etanamina têm cadeia homogênea, apesar de conterem O ou N.

### Normal e ramificada

A cadeia **normal**, ou reta, tem só duas extremidades. A **ramificada** tem mais de duas extremidades. Em cadeia homogênea, isso equivale a ter pelo menos um carbono terciário ou quaternário; em cadeia heterogênea, o heteroátomo também conta como átomo da cadeia, então um carbono ligado a dois carbonos e a um heteroátomo já cria a terceira ponta. Em compostos cíclicos, fala-se em anel ramificado quando há grupos ligados ao ciclo.

### Cadeias cíclicas: aromáticas e alicíclicas

Entre as fechadas, a **aromática** contém um anel com nuvem de elétrons π deslocalizada, como o benzeno. A **alicíclica** é um anel sem essa característica, como o ciclo-hexano. Com dois ou mais anéis aromáticos, a cadeia é **polinuclear**: **condensada** se os anéis compartilham carbonos (naftaleno), ou **isolada** se não os compartilham (bifenilo).

```molecula Anéis alicíclico, aromáticos condensados e isolados
[{"smiles": "C1CCCCC1", "rotulo": "ciclo-hexano"}, {"smiles": "c1ccc2ccccc2c1", "rotulo": "naftaleno (condensado)"}, {"smiles": "c1ccc(cc1)c1ccccc1", "rotulo": "bifenilo (isolado)"}]
```

> [!resolvido] Classificação completa de uma cadeia
> **Enunciado:** classifique a cadeia do CH₃−CH=CH−O−CH(CH₃)₂.
>
> **Raciocínio:** não há anel (aberta). Há uma dupla entre carbonos (insaturada). O oxigênio está entre dois carbonos (heterogênea). O CH do grupo isopropil liga-se a dois metilas e ao O; para a classificação de carbonos, ele tem dois vizinhos de carbono (secundário), mas, com o O, liga-se a três átomos da cadeia e cria uma terceira extremidade (ramificada).
>
> **Resposta:** aberta, insaturada, heterogênea e ramificada.

Quando o carbono ramificado fica junto ao heteroátomo, conte as extremidades da cadeia: três ou mais pontas indicam ramificação.

## Mapa da seção

A tabela resume os critérios.

| Pergunta | Respostas possíveis |
| --- | --- |
| Há anel? | Aberta, fechada ou mista |
| Dupla ou tripla entre C? | Saturada ou insaturada |
| Heteroátomo entre C? | Homogênea ou heterogênea |
| Há ramo? | Normal ou ramificada |
| Anel com π deslocalizado? | Aromática ou alicíclica |

### Para fixar

- O carbono primário liga-se a um carbono; o secundário, a dois; o terciário, a três; o quaternário, a quatro.
- Só ligações dupla ou tripla entre carbonos tornam a cadeia insaturada.
- A cadeia é heterogênea apenas quando o heteroátomo está entre dois carbonos.
- Carbono quiral liga-se a quatro grupos diferentes.
- Anel com π deslocalizado é aromático; anel saturado é alicíclico.
- Anéis que compartilham carbonos são condensados.
