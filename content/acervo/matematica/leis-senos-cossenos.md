---
id: "matematica/leis-senos-cossenos"
titulo: "Leis dos senos e dos cossenos"
objetivo: "Resolver triângulos quaisquer com as leis dos senos e dos cossenos e calcular áreas a partir de dois lados e do ângulo entre eles."
materias: ["matematica"]
base: [{"aula": "matematica/a17", "paginas": "44-48"}]
edital: ["geral:2.9"]
prerequisitos: ["matematica/razoes-trigonometricas", "matematica/ciclo-trigonometrico"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-14"
fontes: ["OpenStax, Algebra and Trigonometry 2e, seções 10.1 (Non-right Triangles: Law of Sines) e 10.2 (Law of Cosines) — https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-1-non-right-triangles-law-of-sines e https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-2-non-right-triangles-law-of-cosines — consultado em 2026-11-25"]
notas: "Tamanho acima de 110% da referência: o item de edital (relações métricas nos triângulos) exigiu a parte de relações métricas no triângulo retângulo e classificação, que as páginas-base não trazem. Cobertura da fonte: a página 44 começa com a resolução de uma questão de identidades, cujos termos não pertencem a esta seção."
---
As razões do triângulo retângulo não bastam quando nenhum ângulo mede 90°. Para esses casos, a trigonometria oferece à geometria plana a lei dos cossenos e a lei dos senos, que valem em qualquer triângulo. As provas as usam para achar distâncias inacessíveis, diagonais e áreas. Nesta seção, lembre que o cosseno de um ângulo obtuso é negativo: cos (180° − x) = −cos x, e sen (180° − x) = sen x.

> [!objetivos]
> - Escolher entre a lei dos senos e a lei dos cossenos a partir dos dados.
> - Calcular lados, ângulos e o raio da circunferência circunscrita.
> - Obter a área de triângulos e paralelogramos usando o seno.

Em todo o texto, o triângulo ABC tem lados a, b e c, **opostos** aos ângulos A, B e C, nessa ordem.

## Lei dos cossenos

Em qualquer triângulo, o quadrado de um lado é a soma dos quadrados dos outros dois, menos o dobro do produto deles pelo cosseno do ângulo que formam:

    a² = b² + c² − 2·b·c·cos A
    b² = a² + c² − 2·a·c·cos B
    c² = a² + b² − 2·a·b·cos C

Ela é uma generalização de Pitágoras. Se A = 90°, o cosseno é zero e sobra a² = b² + c². Se A é agudo, subtrai-se algo. Se A é obtuso, o cosseno é negativo e o termo passa a somar.

Use essa lei quando conhecer **dois lados e o ângulo entre eles**, ou os **três lados** e quiser um ângulo.

> [!resolvido] Distância entre duas viaturas
> **Enunciado:** duas viaturas partem do mesmo ponto em ruas retas que formam 120°. Uma percorre 3 km e a outra, 5 km. Qual é a distância entre elas?
> **Raciocínio:** são dois lados e o ângulo entre eles: d² = 3² + 5² − 2·3·5·cos 120°. Como cos 120° = −1/2, d² = 9 + 25 + 15 = 49.
> **Resposta:** d = 7 km.

Com os três lados, isole o cosseno. Num terreno triangular de lados 7 m, 8 m e 13 m, o maior ângulo θ se opõe ao lado de 13 m. Então 13² = 7² + 8² − 2·7·8·cos θ, ou seja, 169 = 113 − 112·cos θ. Resulta cos θ = −1/2 e θ = 120°.

> [!pegadinha] Ângulo errado na fórmula
> O ângulo da fórmula é o **oposto ao lado do primeiro membro** e formado pelos outros dois. Confundir isso, ou esquecer que cos 120° = −1/2, troca o sinal e leva a uma alternativa preparada para o erro.

## Lei dos senos

A razão entre um lado e o seno do ângulo oposto é a mesma para os três lados. Esse valor comum é o diâmetro da **circunferência circunscrita**, aquela que passa pelos três vértices, de raio R:

    a / sen A = b / sen B = c / sen C = 2R

Use essa lei quando conhecer **um lado e o ângulo oposto** a ele, além de outro lado ou outro ângulo. Lembre também que A + B + C = 180°.

> [!resolvido] Lado a partir de dois ângulos
> **Enunciado:** de dois pontos B e C, distantes 30 m, observa-se um alvo A. Os ângulos do triângulo são B = 105° e C = 45°. Calcule a distância AB.
> **Raciocínio:** o terceiro ângulo é A = 180° − 150° = 30°. O lado BC é oposto a A, e AB é oposto a C: AB / sen 45° = 30 / sen 30°. Como 30 / (1/2) = 60, AB = 60·√2/2.
> **Resposta:** AB = 30√2 m, cerca de 42,4 m.

A mesma relação dá o raio. Um lado de 12 m oposto a um ângulo de 150° produz 2R = 12 / sen 150° = 24. Logo, o raio da circunferência que passa pelos vértices é 12 m.

Quando os dados são dois lados e um ângulo que **não** está entre eles, pode haver zero, um ou dois triângulos. Isso porque sen x = k, com 0 < k < 1, admite um ângulo agudo e o seu suplementar. Descarte o valor que fizer a soma dos ângulos passar de 180°.

## Áreas com o seno

Dados dois lados a e b e o ângulo α entre eles, a altura em relação ao lado a mede b·sen α. Daí saem as fórmulas:

    área do triângulo     = (1/2)·a·b·sen α
    área do paralelogramo = a·b·sen α

Os dois lados são os segmentos cujas extremidades se encontram no vértice do ângulo α. O paralelogramo é formado por dois triângulos iguais, separados por uma diagonal. Como ângulos suplementares têm o mesmo seno, tanto faz usar o ângulo agudo ou o obtuso do paralelogramo.

> [!resolvido] Terreno em forma de paralelogramo
> **Enunciado:** um pátio tem lados de 8 m e 15 m, com um ângulo de 60°. Calcule a área e a menor diagonal.
> **Raciocínio:** área = 8·15·√3/2 = 60√3. A menor diagonal opõe-se ao ângulo agudo: d² = 8² + 15² − 2·8·15·(1/2) = 289 − 120 = 169.
> **Resposta:** área de 60√3 m² e diagonal de 13 m.

## Relações métricas nos triângulos

A geometria plana chama de **relações métricas** as igualdades que ligam os comprimentos dos elementos de um triângulo. As leis acima são relações métricas válidas em qualquer triângulo. No triângulo retângulo há outras, obtidas por semelhança quando se traça a altura h relativa à hipotenusa a. Essa altura divide a hipotenusa em dois segmentos, m e n, chamados projeções dos catetos b e c:

    b² = a·m        c² = a·n
    h² = m·n        a·h = b·c

Se uma hipotenusa é dividida em projeções que medem 9 cm e 16 cm, então a = 25 cm. A altura mede √(9·16) = 12 cm, e os catetos medem √(25·9) = 15 cm e √(25·16) = 20 cm.

A lei dos cossenos também **classifica** um triângulo pelo maior lado c. A tabela abaixo compara c² com a soma dos quadrados dos outros dois.

| Comparação | Maior ângulo | Triângulo |
| --- | --- | --- |
| c² menor que a² + b² | agudo | acutângulo |
| c² igual a a² + b² | reto | retângulo |
| c² maior que a² + b² | obtuso | obtusângulo |

Antes de classificar, confira se o triângulo existe: cada lado precisa ser menor que a soma dos outros dois. Os comprimentos 2, 3 e 7 não formam triângulo.

## Mapa da seção

A tabela abaixo ajuda a escolher a fórmula.

| Dados | Procurado | Fórmula |
| --- | --- | --- |
| Dois lados e o ângulo entre eles | terceiro lado | lei dos cossenos |
| Três lados | um ângulo | lei dos cossenos |
| Um lado e dois ângulos | outro lado | lei dos senos |
| Lado e ângulo oposto | raio circunscrito | a / sen A = 2R |
| Dois lados e o ângulo entre eles | área | (1/2)·a·b·sen α |

### Para fixar

- Cada lado é oposto ao ângulo de mesma letra.
- A lei dos cossenos usa dois lados e o ângulo formado entre eles.
- Com ângulo de 90°, a lei dos cossenos se reduz ao teorema de Pitágoras.
- Na lei dos senos, a razão entre lado e seno do ângulo oposto vale 2R.
- A área do triângulo é metade do produto de dois lados pelo seno do ângulo entre eles.
- Sen 120° = sen 60°, mas cos 120° = −cos 60°.
