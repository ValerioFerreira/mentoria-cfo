---
id: "matematica/piramides"
titulo: "Princípio de Cavalieri, pirâmides e troncos de pirâmide"
objetivo: "Usar o princípio de Cavalieri e calcular apótemas, áreas e volumes de pirâmides, tetraedros e troncos de pirâmide."
materias: ["matematica"]
base: [{"aula": "matematica/a16", "paginas": "18-28"}]
edital: ["geral:2.1", "geral:2.3"]
prerequisitos: ["matematica/poliedros-prismas", "matematica/triangulo-retangulo-pitagoras"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Calculus Volume 2, 2.2 Determining Volumes by Slicing (volume da pirâmide) — https://openstax.org/books/calculus-volume-2/pages/2-2-determining-volumes-by-slicing — consultado em 2026-11-25"]
notas: "10 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Cobertura 0.58: os termos ausentes vistos são sobretudo de fala, enunciados de questões e símbolos colados da fonte. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Pirâmides aparecem em telhados de torres, tendas, funis de silos e monumentos. Cortadas por um plano paralelo à base, dão origem a troncos, forma de muitas caixas e reservatórios. As provas pedem volumes, áreas laterais e a relação entre a pirâmide original e a menor obtida pelo corte. Antes delas vem o princípio de Cavalieri, que justifica várias fórmulas de volume.

> [!objetivos]
> - Enunciar e aplicar o princípio de Cavalieri.
> - Distinguir os apótemas e as arestas de uma pirâmide regular.
> - Calcular áreas e volumes de pirâmides e do tetraedro regular.
> - Calcular volumes e razões em troncos de pirâmide.

## Princípio de Cavalieri

Considere dois sólidos apoiados num mesmo plano. Se **todo** plano paralelo a ele determina nos dois **seções de mesma área**, então os sólidos têm o **mesmo volume**.

A ideia é a de uma pilha de fichas. Empurrar a pilha para o lado a deixa torta, mas não muda a quantidade de material. As fichas, em cada altura, continuam com a mesma área.

Duas consequências: um prisma oblíquo tem o mesmo volume de um reto com igual área de base e igual altura; e duas pirâmides com bases de mesma área e mesma altura têm o mesmo volume, ainda que as bases tenham formas diferentes ou o vértice esteja deslocado.

> [!resolvido] Pilha inclinada
> **Enunciado:** uma pilha de 40 placas retangulares de 30 cm por 20 cm e 0,5 cm de espessura foi inclinada. Qual é o volume?
>
> **Raciocínio:** cada corte horizontal continua com 600 cm², e a altura vertical segue 20 cm.
>
> **Volume:** 600 · 20 = 12.000 cm³.

> [!pegadinha] Áreas iguais em todos os níveis
> Ter a mesma área da base e a mesma altura não basta para sólidos quaisquer. As seções precisam ser iguais em todas as alturas.

## Elementos da pirâmide

**Pirâmide** é o sólido formado por uma base poligonal e por triângulos que ligam os lados da base a um ponto fora dela, o **vértice**. A **altura** (h) é a distância do vértice ao plano da base. Com base de n lados, há n + 1 vértices, 2n arestas e n + 1 faces.

A pirâmide é **regular** quando a base é um polígono regular e o pé da altura é o centro da base. Nela, as arestas laterais são iguais e as faces laterais são triângulos isósceles congruentes. Quatro medidas importam:

- **apótema da base** (m): do centro ao meio de um lado;
- **raio da base** (R): do centro a um vértice;
- **apótema da pirâmide** (g): altura de uma face lateral;
- **aresta lateral** (l): do vértice da pirâmide a um vértice da base.

O esquema indica os dois triângulos retângulos que ligam essas medidas.

```svg Altura, apótemas e aresta lateral numa pirâmide regular de base quadrada
<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg">
  <polygon points="100,220 330,220 420,160 190,160" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="260" y1="30" x2="100" y2="220" stroke="#0e1b2e" stroke-width="2" fill="none"/>
  <line x1="260" y1="30" x2="330" y2="220" stroke="#2563eb" stroke-width="3" fill="none"/>
  <line x1="260" y1="30" x2="420" y2="160" stroke="#0e1b2e" stroke-width="2" fill="none"/>
  <line x1="260" y1="30" x2="260" y2="190" stroke="#d4301f" stroke-width="2" fill="none"/>
  <line x1="260" y1="30" x2="375" y2="190" stroke="#059669" stroke-width="3" fill="none"/>
  <line x1="260" y1="190" x2="375" y2="190" stroke="#d9640f" stroke-width="2" fill="none"/>
  <line x1="260" y1="190" x2="330" y2="220" stroke="#7c3aed" stroke-width="2" fill="none"/>
  <text x="440" y="70" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">h: altura</text>
  <text x="440" y="95" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#059669">g: apótema lateral</text>
  <text x="440" y="120" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d9640f">m: apótema da base</text>
  <text x="440" y="195" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#2563eb">l: aresta lateral</text>
  <text x="440" y="220" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#7c3aed">R: raio da base</text>
</svg>
```

    g² = h² + m²
    l² = h² + R²
    l² = g² + (lado/2)²

## Área e volume da pirâmide

    área lateral = n · (lado · g/2) = semiperímetro · g
    área total = lateral + base
    volume = área da base · altura / 3

O volume da pirâmide é **um terço** do volume do prisma de mesma base e mesma altura. Um prisma triangular pode ser repartido em três pirâmides de volumes iguais.

> [!resolvido] Telhado de base quadrada
> **Enunciado:** uma pirâmide regular tem base quadrada de lado 6 m e altura 4 m. Calcule g, as áreas, o volume e a aresta lateral.
>
> **Apótema da base:** 3. **Apótema lateral:** √(16 + 9) = 5 m.
>
> **Lateral:** 4 · 6 · 5/2 = 60 m². **Total:** 60 + 36 = 96 m².
>
> **Volume:** 36 · 4/3 = 48 m³. **Aresta:** √(5² + 3²) = √34 m.

> [!pegadinha] Altura ou apótema
> No volume entra a altura h; na área das faces entra o apótema g. A questão costuma dar um para pedir algo que usa o outro.

> [!bizu] Um terço
> Pontudo tem terço: pirâmide e cone dividem o produto base vezes altura por 3.

## Tetraedro regular

O **tetraedro regular** é a pirâmide triangular com quatro faces equiláteras. Com aresta a:

    altura h = a·√6/3
    área total = a²·√3
    volume = a³·√2/12

A altura sai do triângulo retângulo formado pela aresta, pela altura e pelo raio da base, a√3/3.

> [!resolvido] Tetraedro de aresta 6
> **Altura:** 6√6/3 = 2√6. **Área total:** 36√3.
>
> **Volume:** 216√2/12 = 18√2. Conferindo: base 9√3, vezes 2√6, dividido por 3, dá 6√18 = 18√2.

Esse sólido é também um poliedro de Platão: tem 4 faces, 4 vértices e 6 arestas, e obedece à relação de Euler, pois 4 − 6 + 4 = 2. Qualquer pirâmide a respeita. Com base de n lados, a conta é (n + 1) − 2n + (n + 1) = 2. Os segmentos que ligam o vértice a cada vértice da base são as arestas laterais (altura e apótema também partem do vértice, mas não são arestas), e as faces laterais são triângulos.

Em um tetraedro regular, as quatro alturas se encontram no mesmo ponto, que divide cada uma na razão 3 para 1 a partir do vértice. Esse ponto é o centro das superfícies esféricas que tocam as faces e os vértices.

## Tronco de pirâmide

Um plano paralelo à base divide a pirâmide em duas partes: uma **pirâmide menor**, semelhante à original, e um **tronco**. Se a razão de semelhança (menor sobre maior) é k:

- alturas, arestas e apótemas ficam na razão **k**;
- áreas de bases e laterais, na razão **k²**;
- volumes, na razão **k³**.

Com bases de áreas B e b e altura do tronco t:

    volume do tronco = t·(B + b + √(B·b))/3

A área lateral do tronco regular é a soma de trapézios iguais.

> [!resolvido] Volume do tronco
> **Enunciado:** uma caixa tem forma de tronco com bases quadradas de lados 6 dm e 3 dm e altura 4 dm. Qual é o volume?
>
> **Áreas:** B = 36, b = 9 e √(B·b) = 18.
>
> **Volume:** 4 · (36 + 9 + 18)/3 = 84 dm³.
>
> **Conferência:** a pirâmide completa teria 8 dm de altura (96 dm³) e a retirada, 4 dm (12 dm³).

> [!resolvido] Onde cortar
> **Enunciado:** uma pirâmide de altura 30 cm é cortada de modo que o tronco tenha volume igual a 7 vezes o da pirâmide menor. Qual é a altura do tronco?
>
> **Razão:** total = 8 vezes a menor, logo k³ = 1/8 e k = 1/2.
>
> **Resposta:** a pirâmide menor tem 15 cm, e o tronco também, 15 cm.

Por que a fórmula do tronco funciona? Ela é a diferença entre os volumes da pirâmide maior e da menor. Quando o enunciado dá as alturas das duas pirâmides, muitas vezes é mais rápido calcular essa diferença diretamente. O teorema de Tales ajuda a achar as alturas: um plano paralelo à base divide todas as arestas laterais e a altura na mesma proporção. Já a área total do tronco soma a lateral, formada por trapézios, às duas bases. Se o plano secante não for paralelo à base, essas relações deixam de valer.

> [!resolvido] Área do tronco regular
> **Enunciado:** um tronco regular tem bases quadradas de lados 10 e 4 e apótema lateral 5. Qual é a área total?
>
> **Lateral:** quatro trapézios: 4 · (10 + 4) · 5/2 = 140.
>
> **Total:** 140 + 100 + 16 = 256.

> [!pegadinha] Metade da altura
> Cortar a meia altura não divide o volume ao meio. A parte de cima fica com apenas um oitavo.

## Mapa da seção

A tabela reúne as relações.

| Item | Relação |
| --- | --- |
| Cavalieri | seções iguais, volumes iguais |
| Pirâmide | V = base · h/3 |
| Lateral regular | semiperímetro · g |
| Tronco | t(B + b + √Bb)/3 |
| Semelhança | k, k², k³ |

### Para fixar

- Seções de áreas iguais em todas as alturas implicam volumes iguais.
- A pirâmide tem um terço do volume do prisma correspondente.
- g² = h² + m² na pirâmide regular.
- A área lateral usa o apótema lateral; o volume, a altura.
- O tetraedro regular tem área a²√3.
- Na semelhança, o volume varia com k³.
- A meia altura sobra um oitavo do volume no topo.
