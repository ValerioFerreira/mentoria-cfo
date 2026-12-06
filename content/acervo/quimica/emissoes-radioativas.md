---
id: "quimica/emissoes-radioativas"
titulo: "Emissões radioativas e leis da radioatividade"
objetivo: "Caracterizar as emissões alfa, beta e gama, seus efeitos e aplicar as leis da radioatividade em equações nucleares."
materias: ["quimica"]
base: [{"aula": "quimica/a15", "paginas": "3-16"}]
edital: ["geral:1.9a"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-18"
fontes: ["OpenStax, Chemistry 2e, 21.2 Nuclear Equations — https://openstax.org/books/chemistry-2e/pages/21-2-nuclear-equations — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 21.3 Radioactive Decay — https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 21.6 Biological Effects of Radiation — https://openstax.org/books/chemistry-2e/pages/21-6-biological-effects-of-radiation — consultado em 2026-11-25"]
notas: ""
---

Radioatividade é a emissão espontânea de partículas ou de radiação eletromagnética por núcleos instáveis. Ao emitir, o núcleo passa a um estado de menor energia e, muitas vezes, vira o núcleo de outro elemento. O assunto aparece em provas por meio das propriedades de alfa, beta e gama, dos efeitos que elas produzem na matéria e de contas simples sobre número de massa e número atômico.

> [!objetivos]
> - Distinguir reação nuclear de reação química e radioatividade natural de artificial.
> - Comparar alfa, beta e gama quanto a natureza, carga, massa, penetração e ionização.
> - Descrever os efeitos térmicos, de ionização e químicos das radiações.
> - Aplicar as leis da radioatividade para escrever equações de decaimento.

## Núcleo, instabilidade e radioatividade

O núcleo atômico reúne **prótons** (carga +1) e **nêutrons** (sem carga), chamados em conjunto de núcleons. O **número atômico** (Z) é a quantidade de prótons e identifica o elemento. O **número de massa** (A) é a soma de prótons e nêutrons:

    A = Z + N

Um núcleo específico, definido por A e Z, é um **nuclídeo**. Escreve-se, por exemplo, ²³⁸₉₂U (urânio-238), com A em cima e Z embaixo. **Isótopos** têm o mesmo Z, **isóbaros** têm o mesmo A, e **isótonos** têm o mesmo número de nêutrons.

### Por que alguns núcleos se desintegram

Os prótons se repelem eletricamente. O que mantém o núcleo unido é a **força nuclear forte**, de alcance muito curto, que atrai próton com próton, nêutron com nêutron e próton com nêutron. Os nêutrons reforçam essa atração sem acrescentar repulsão.

A estabilidade depende da razão **N/Z**. Nos elementos leves, núcleos estáveis têm N/Z próximo de 1. Nos pesados, são necessários mais nêutrons, e a razão sobe até cerca de 1,5. Núcleos com razão muito distante dessa faixa tendem a decair. Acima de Z = 83 não existe isótopo estável.

Compare dois carbonos. O ¹²C tem 6 prótons e 6 nêutrons e é estável. O ¹⁴C tem 6 prótons e 8 nêutrons: tem nêutrons em excesso e se desintegra.

### Que tipo de decaimento esperar

Em um gráfico de nêutrons contra prótons, os núcleos estáveis ocupam uma faixa estreita, chamada **faixa de estabilidade**. A posição do nuclídeo em relação a ela indica o processo mais provável:

- **excesso de nêutrons** (acima da faixa): emite beta negativa, e um nêutron vira próton;
- **falta de nêutrons** (abaixo da faixa): emite pósitron ou captura um elétron, e um próton vira nêutron;
- **núcleo muito pesado** (Z acima de 83): tende a emitir alfa, que retira prótons e nêutrons de uma vez.

O resultado é sempre um núcleo de energia menor, mais próximo da faixa. O núcleo que decai é chamado **núcleo pai**; o que se forma, **núcleo filho**. Os termos **decaimento**, **desintegração** e **transmutação radioativa** descrevem esse mesmo processo. Se o filho ainda for instável, ele volta a emitir.

### Fenômeno nuclear e fenômeno químico

A radioatividade acontece no **núcleo**. Reações químicas mexem apenas na eletrosfera. A comparação abaixo resume as diferenças.

| Aspecto | Reação química | Reação nuclear |
| --- | --- | --- |
| Onde ocorre | eletrosfera | núcleo |
| Elementos | permanecem os mesmos | podem mudar |
| Energia envolvida | pequena | muito maior |
| Efeito de temperatura e pressão | altera a velocidade | em regra não altera o decaimento |
| Ligação química do átomo | importa | não importa |

Por isso, um átomo de césio radioativo continua radioativo no metal puro ou dentro de um sal. Mudar a substância não "desliga" o núcleo.

> [!pegadinha] Radioatividade não é reação química
> Uma questão que afirme que o decaimento é uma reação química, ou que aquecer a amostra interrompe a emissão, está errada. O que se transforma é o núcleo.

### Natural e artificial

Na **radioatividade natural**, o núcleo instável já existe na natureza e decai por conta própria, como o urânio, o tório, o rádio e o radônio. Na **radioatividade artificial**, o núcleo instável é **produzido** pelo ser humano, bombardeando outros núcleos com partículas, em reatores ou aceleradores. Depois de formado, ele decai pelas mesmas leis.

Um pouco de história ajuda a memorizar. Em 1896, Henri Becquerel percebeu que sais de urânio emitiam uma radiação capaz de marcar filmes fotográficos. Marie e Pierre Curie estudaram o fenômeno, deram-lhe o nome de radioatividade e descobriram o polônio e o rádio. Rutherford distinguiu os raios alfa e beta, e Villard identificou os raios gama.

## Alfa, beta e gama

Quando um feixe de radiação passa entre duas placas com cargas opostas, ele se separa em três partes. A que se desvia para a placa **negativa** é positiva (alfa). A que se desvia para a placa **positiva** é negativa (beta). A que segue em linha reta não tem carga (gama).

A figura esquematiza esse experimento.

```svg Desvio das radiações entre placas eletrizadas
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif" font-size="13">
<rect x="0" y="0" width="600" height="260" fill="#ffffff"/>
<rect x="30" y="100" width="70" height="60" fill="#5b6778"/>
<text x="65" y="180" text-anchor="middle" fill="#0e1b2e">fonte</text>
<rect x="190" y="30" width="260" height="14" fill="#d4301f"/>
<text x="320" y="22" text-anchor="middle" fill="#d4301f">placa positiva (+)</text>
<rect x="190" y="216" width="260" height="14" fill="#2563eb"/>
<text x="320" y="248" text-anchor="middle" fill="#2563eb">placa negativa (−)</text>
<path d="M100 130 L560 130" fill="none" stroke="#7c3aed" stroke-width="3"/>
<text x="572" y="134" fill="#7c3aed">γ</text>
<path d="M100 130 Q300 130 540 58" fill="none" stroke="#059669" stroke-width="3"/>
<text x="552" y="56" fill="#059669">β⁻</text>
<path d="M100 130 Q330 132 540 170" fill="none" stroke="#d9640f" stroke-width="3"/>
<text x="552" y="176" fill="#d9640f">α</text>
</svg>
```

O desvio de beta é maior que o de alfa porque a partícula beta é muito mais leve.

### Partícula alfa

A partícula **alfa** (α) é um núcleo de hélio, ⁴₂He: dois prótons e dois nêutrons, carga +2 e massa 4 u. É emitida em alta velocidade, mas é a mais lenta das três, da ordem de poucos centésimos da velocidade da luz. Como tem carga alta e massa grande, **ioniza intensamente** o meio e perde energia depressa: **penetra pouco**. Uma folha de papel ou a camada morta da pele a detém.

Sua emissão é típica de núcleos pesados.

### Partícula beta

A partícula **beta** (β⁻) é um **elétron** criado no núcleo, representado por ⁰₋₁e. Tem massa desprezível diante do próton (cerca de 1/1836) e carga −1. Ela não estava "guardada" no núcleo: surge quando um nêutron se converte em próton:

    ¹₀n → ¹₁p + ⁰₋₁e + antineutrino

O antineutrino não tem carga, tem massa quase nula e praticamente não interage com a matéria. Ele foi proposto por Wolfgang Pauli, em 1930, para explicar a energia do decaimento beta, e incorporado à teoria de Enrico Fermi em 1934. A beta é muito mais veloz que a alfa, ioniza menos e **penetra mais**: atravessa papel e é detida por uma lâmina fina de alumínio ou por plástico.

Existe ainda a **beta positiva**, o **pósitron** (⁰₊₁e), emitido quando um próton se converte em nêutron. Ele tem a massa do elétron e carga oposta. Ao encontrar um elétron, os dois se aniquilam e produzem radiação gama, princípio usado em exames de tomografia.

### Radiação gama

A radiação **gama** (γ) é **onda eletromagnética** de altíssima energia, como os raios X, porém de origem nuclear. Não tem massa nem carga, viaja à velocidade da luz e ioniza pouco por trecho percorrido. Por isso é a de **maior penetração**, reduzida apenas por espessuras grandes de chumbo ou concreto.

Em geral a emissão gama acompanha o decaimento alfa ou beta, quando o núcleo filho fica em estado excitado e libera o excesso de energia. Ela não altera A nem Z.

A emissão gama aparece, por exemplo, quando o cobalto-60 decai por beta e forma o níquel-60 em estado excitado: em seguida o núcleo libera raios gama de alta energia e chega ao estado fundamental. O número de massa e o número de prótons só se alteraram na etapa beta.

Para a radiação gama, os efeitos no corpo são graves porque ela o atravessa e deposita energia em órgãos internos. Pode causar **mutações genéticas** e outros danos de difícil reparo. Em doses controladas e dirigidas, porém, destrói células de tumores (radioterapia) e esteriliza materiais.

A tabela reúne as propriedades.

| Propriedade | Alfa | Beta | Gama |
| --- | --- | --- | --- |
| Natureza | núcleo de He | elétron | onda |
| Carga e massa | +2; 4 u | −1; quase nula | zero; zero |
| Ionização | alta | média | baixa |
| Penetração | baixa | média | alta |
| Barreira típica | papel | alumínio | chumbo ou concreto |

> [!bizu] Ordens opostas
> Em ionização, α > β > γ. Em penetração, a ordem se inverte: γ > β > α.

> [!pegadinha] Gama não é partícula
> Alfa e beta são partículas, com massa e carga. A gama é energia em forma de onda. Também é falsa a ideia de que a alfa, por ser pesada, penetra mais.

## Efeitos das radiações na matéria

### Ionização

As três radiações são **ionizantes**: têm energia suficiente para arrancar elétrons de átomos e moléculas, formando íons e radicais livres. Radiações como ondas de rádio, micro-ondas, infravermelho e luz visível são **não ionizantes**: aquecem ou excitam, mas não arrancam elétrons. O ultravioleta de maior energia e os raios X já ionizam.

O **contador Geiger-Müller** aproveita a ionização. Um tubo com gás, sob tensão elétrica, recebe a radiação; os íons formados geram um pulso de corrente, contado pelo aparelho. Ele indica a presença e a intensidade da radiação, mas não identifica sozinho a energia de cada emissão.

### Efeitos químicos

A radiação ionizante **rompe ligações** e provoca reações. Na água, produz radicais como o hidroxila, muito reativos, que atacam o DNA. Ela também sensibiliza filmes fotográficos, escurece certos vidros e é usada para esterilizar materiais hospitalares e conservar alimentos.

Irradiar um alimento não o torna radioativo, porque a radiação gama não transforma os núcleos de seus átomos nas doses empregadas.

### Danos aos seres vivos

Quando atravessa um tecido, a radiação ionizante pode romper o DNA ou criar radicais livres que o atacam. Uma dose elevada mata células; uma lesão mal reparada pode originar mutação e, mais tarde, câncer. O risco depende da dose, do tipo de radiação e da parte do corpo atingida. A tabela de propriedades explica por que, fora do corpo, a gama é a mais temida, enquanto a alfa se torna perigosa quando a substância emissora é inalada ou engolida.

### Efeitos térmicos e luminosos

A energia das partículas, ao ser absorvida, vira **calor**. Fontes intensas ficam quentes sozinhas: sondas espaciais usam o calor do decaimento do plutônio-238 para gerar eletricidade. Alguns materiais, ao receber radiação, emitem luz (**fluorescência ou cintilação**), princípio de outros detectores.

## Leis da radioatividade e equações

Em toda equação nuclear, conservam-se **a soma dos números de massa** e **a soma das cargas nucleares** (números atômicos) dos dois lados. Essa é a ferramenta que resolve quase todas as questões.

### Primeira lei: decaimento alfa

Ao emitir uma partícula alfa, o núcleo perde 4 unidades de A e 2 de Z. É a primeira lei de Soddy:

    ᴬ_Z X → ᴬ⁻⁴_(Z−2) Y + ⁴₂α

O elemento filho está **duas casas antes** na tabela periódica.

> [!resolvido] Decaimento alfa
> O rádio-226 (Z = 88) emite uma partícula alfa. Qual é o produto?
>
> A: 226 = A + 4, logo A = 222. Z: 88 = Z + 2, logo Z = 86. O elemento 86 é o radônio.
>
>     ²²⁶₈₈Ra → ²²²₈₆Rn + ⁴₂He

Observe que o produto continua radioativo em muitos casos. O urânio-238, ao emitir alfa, vira tório-234, que depois emite beta:

    ²³⁸₉₂U → ²³⁴₉₀Th + ⁴₂α
    ²³⁴₉₀Th → ²³⁴₉₁Pa + ⁰₋₁β

### Segunda lei: decaimento beta

Ao emitir uma beta negativa, o núcleo ganha uma unidade de Z e mantém A. É a lei de Soddy-Fajans-Russell:

    ᴬ_Z X → ᴬ_(Z+1) Y + ⁰₋₁β

O filho está **uma casa depois** e é **isóbaro** do pai.

> [!resolvido] Decaimento beta
> O carbono-14 (Z = 6) emite beta. Qual é o produto?
>
> A permanece 14. Z: 6 = Z + (−1), logo Z = 7. O produto é o nitrogênio-14:
>
>     ¹⁴₆C → ¹⁴₇N + ⁰₋₁β

> [!resolvido] Descobrir a partícula
> No decaimento do césio-137 (Z = 55) forma-se bário-137 (Z = 56). Que partícula X foi emitida?
>
> Massa: 137 = 137 + A, logo A = 0. Carga: 55 = 56 + Z, logo Z = −1. A partícula com A = 0 e Z = −1 é a beta negativa.
>
>     ¹³⁷₅₅Cs → ¹³⁷₅₆Ba + ⁰₋₁β

### Gama, pósitron e partículas emitidas

A emissão gama não muda A nem Z. A de pósitron **diminui** Z em 1 e mantém A. Existe ainda a **captura eletrônica**: o núcleo absorve um elétron das camadas internas, um próton vira nêutron e Z diminui em 1.

| Processo | Variação de A | Variação de Z |
| --- | --- | --- |
| Alfa | −4 | −2 |
| Beta negativa | 0 | +1 |
| Pósitron | 0 | −1 |
| Captura eletrônica | 0 | −1 |
| Gama | 0 | 0 |

> [!resolvido] Duas emissões em sequência
> O polônio-218 (Z = 84) emite uma alfa e depois uma beta. Determine o nuclídeo final.
>
> Após a alfa: A = 214 e Z = 82 (chumbo). Após a beta: A continua 214 e Z passa a 83 (bismuto).
>
>     ²¹⁸Po → ²¹⁴Pb → ²¹⁴Bi
>
> Para contar nêutrons, basta fazer A − Z: o ²¹⁴Pb tem 132 e o ²¹⁴Bi, 131.

Em resumo, conhecer a natureza de cada emissão permite prever três coisas: o que acontece com o núcleo, quão longe a radiação chega e o quanto ela altera a matéria atravessada. Essas três respostas são interligadas pela carga e pela massa do que é emitido.

## Mapa da seção

O fluxo resume como identificar a emissão a partir da variação do núcleo.

```mermaid Como descobrir qual partícula foi emitida
flowchart TD
  A[Compare pai e filho] --> B{A mudou?}
  B -->|caiu 4| C[Emissão alfa]
  B -->|não| D{Z mudou?}
  D -->|subiu 1| E[Beta negativa]
  D -->|caiu 1| F[Pósitron ou captura]
  D -->|não| G[Gama]
```

### Para fixar

- Radioatividade é fenômeno do núcleo e não depende da ligação química nem, em regra, da temperatura.
- Alfa é núcleo de hélio; beta é elétron de origem nuclear; gama é onda eletromagnética.
- Penetração cresce de alfa para gama; ionização cresce no sentido inverso.
- Emissão alfa reduz A em 4 e Z em 2.
- Emissão beta negativa aumenta Z em 1 e mantém A.
- Gama não altera A nem Z.
- Em equações nucleares, conservam-se a soma dos A e a soma dos Z.
- Radiações ionizantes quebram ligações, geram calor e podem ser detectadas por contadores Geiger.
