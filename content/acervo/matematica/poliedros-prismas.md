---
id: "matematica/poliedros-prismas"
titulo: "Poliedros, relação de Euler e prismas"
objetivo: "Contar elementos de poliedros pela relação de Euler e calcular diagonais, áreas, volumes e capacidades de prismas."
materias: ["matematica"]
base: [{"aula": "matematica/a16", "paginas": "3-17"}]
edital: ["geral:2.1", "geral:2.3"]
prerequisitos: ["matematica/quadrilateros-poligonos", "matematica/triangulo-retangulo-pitagoras"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.7 Volume and Surface Area — https://openstax.org/books/contemporary-mathematics/pages/10-7-volume-and-surface-area — consultado em 2026-11-25"]
notas: "11 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Caixas, salas, piscinas, reservatórios e dados são sólidos de faces planas. As provas pedem para contar faces, arestas e vértices, usar a relação de Euler e, com mais frequência, calcular área, volume e capacidade de prismas. Os erros típicos são trocar área por volume, esquecer uma tampa e converter mal metros cúbicos em litros.

> [!objetivos]
> - Identificar faces, arestas e vértices de um poliedro.
> - Aplicar a relação de Euler e reconhecer os poliedros de Platão.
> - Calcular diagonais, áreas e volumes de prismas, paralelepípedos e cubos.
> - Converter unidades de volume e de capacidade.

## Poliedros

**Poliedro** é um sólido limitado por um número finito de polígonos, em que cada lado é compartilhado por exatamente duas faces. Seus elementos são:

- **faces:** os polígonos que o limitam;
- **arestas:** os segmentos onde duas faces se encontram;
- **vértices:** os pontos onde as arestas se encontram.

Um poliedro é **convexo** quando o plano de qualquer face deixa todo o sólido de um mesmo lado. Os nomes costumam indicar o número de faces: tetraedro (4), pentaedro (5), hexaedro (6), octaedro (8), dodecaedro (12) e icosaedro (20).

### Contando arestas

Cada aresta pertence a duas faces. Por isso, somando os lados de todas as faces, cada aresta é contada duas vezes:

    2A = soma dos lados de todas as faces

Também cada aresta liga dois vértices, de modo que 2A é igual à soma das quantidades de arestas que saem de cada vértice.

## Relação de Euler

Em todo poliedro convexo, com V vértices, A arestas e F faces:

    V − A + F = 2

Ela costuma ser escrita como V + F = A + 2. O cubo confirma: 8 − 12 + 6 = 2. Há poliedros não convexos que obedecem à relação, mas ela só é garantida nos convexos; um sólido atravessado por um furo, por exemplo, pode violá-la.

> [!resolvido] Bola de futebol
> **Enunciado:** um poliedro convexo tem 12 faces pentagonais e 20 hexagonais. Quantas arestas e vértices tem?
>
> **Faces:** F = 32.
>
> **Arestas:** 2A = 12·5 + 20·6 = 180, logo A = 90.
>
> **Vértices:** V = 2 + A − F = 2 + 90 − 32 = 60.

> [!resolvido] A partir dos vértices
> **Enunciado:** um poliedro convexo tem 6 vértices, e de cada um saem 4 arestas. Quantas faces ele tem?
>
> **Arestas:** 2A = 6 · 4 = 24, logo A = 12.
>
> **Faces:** F = 2 + 12 − 6 = 8. Trata-se de um octaedro.

A soma dos ângulos de todas as faces de um poliedro convexo é (V − 2)·360°. No cubo, são 6 · 360 = 2.160°, valor igual a 6 faces vezes 360°.

### Poliedros de Platão e regulares

Um poliedro é **de Platão** quando é convexo (e obedece a Euler), todas as faces têm o mesmo número de lados e em todos os vértices chega o mesmo número de arestas. Há só **cinco** classes. Ele é **regular** quando, além disso, as faces são polígonos regulares congruentes.

A tabela apresenta os cinco.

| Poliedro | Faces | Vértices | Arestas |
| --- | --- | --- | --- |
| Tetraedro | 4 triângulos | 4 | 6 |
| Hexaedro | 6 quadriláteros | 8 | 12 |
| Octaedro | 8 triângulos | 6 | 12 |
| Dodecaedro | 12 pentágonos | 20 | 30 |
| Icosaedro | 20 triângulos | 12 | 30 |

> [!pegadinha] Platão ou regular
> Um paralelepípedo é de Platão (faces de quatro lados, três arestas por vértice), mas só o cubo é regular.

> [!bizu] Pares trocados
> Cubo e octaedro trocam faces por vértices (6 e 8), com 12 arestas. Dodecaedro e icosaedro também (12 e 20), com 30.

## Prismas

**Prisma** é o poliedro com duas bases paralelas e congruentes e faces laterais em forma de paralelogramo. É **reto** quando as arestas laterais são perpendiculares às bases, e então as faces laterais são retângulos; caso contrário, é **oblíquo**. É **regular** quando é reto e a base é um polígono regular. A **altura** é a distância entre os planos das bases.

O nome vem da base: triangular, quadrangular, hexagonal. Num prisma de base com n lados:

    V = 2n     A = 3n     F = n + 2

O prisma pentagonal tem 10 vértices, 15 arestas e 7 faces.

### Áreas e volume

Para a área, some as partes da planificação.

    área lateral = perímetro da base · altura   (prisma reto)
    área total = lateral + 2 · área da base
    volume = área da base · altura

O volume vale também para o prisma oblíquo, desde que se use a altura, e não a aresta lateral.

> [!resolvido] Prisma triangular
> **Enunciado:** um prisma reto de altura 10 cm tem por base um triângulo retângulo de lados 3, 4 e 5 cm. Calcule volume e área total.
>
> **Base:** 3 · 4/2 = 6 cm². **Volume:** 6 · 10 = 60 cm³.
>
> **Lateral:** (3 + 4 + 5) · 10 = 120 cm². **Total:** 120 + 12 = 132 cm².

> [!resolvido] Prisma hexagonal regular
> **Enunciado:** um pilar tem base hexagonal regular de lado 2 dm e altura 5 dm. Qual é o volume?
>
> **Base:** seis triângulos equiláteros: 6 · 4√3/4 = 6√3 dm².
>
> **Volume:** 6√3 · 5 = 30√3 dm³.

> [!resolvido] Somando elementos
> **Enunciado:** quantas arestas e quantos vértices têm, juntos, um prisma pentagonal e uma pirâmide hexagonal?
>
> **Prisma:** n = 5: 15 arestas e 10 vértices.
>
> **Pirâmide:** base de 6 lados: 12 arestas e 7 vértices.
>
> **Soma:** 27 arestas e 17 vértices. Ambos têm 7 faces.

## Paralelepípedo e cubo

O **paralelepípedo reto-retângulo** é o prisma em que todas as faces são retângulos. Com dimensões a, b e c:

    diagonal D = √(a² + b² + c²)
    área total = 2·(ab + ac + bc)
    volume = a·b·c

A diagonal sai de duas aplicações do teorema de Pitágoras: primeiro na diagonal da base, depois no triângulo formado com a altura. No **cubo** de aresta a, D = a√3, a diagonal de uma face é a√2, a área total é 6a² e o volume é a³.

> [!resolvido] Haste dentro de um baú
> **Enunciado:** um baú mede 3 dm, 4 dm e 12 dm. Cabe nele uma haste reta de 12,5 dm?
>
> **Diagonal:** √(9 + 16 + 144) = √169 = 13 dm.
>
> **Resposta:** sim, pois 12,5 < 13, colocada ao longo da diagonal.

> [!resolvido] Pintura de uma sala
> **Enunciado:** uma sala de 5 m por 4 m, com 3 m de altura, terá paredes e teto pintados. Descontam-se 6 m² de portas e janelas. Qual é a área?
>
> **Paredes:** 2 · (5 + 4) · 3 = 54 m². **Teto:** 20 m².
>
> **Área:** 54 + 20 − 6 = 68 m². O piso fica de fora.

> [!pegadinha] Quais faces entram
> Uma caixa sem tampa tem cinco faces; paredes internas de uma piscina são quatro. Leia o que será revestido antes de usar 2(ab + ac + bc).

## Volume e capacidade

As relações entre unidades são:

    1 m³ = 1.000 L     1 dm³ = 1 L     1 cm³ = 1 mL

Cada passo entre unidades de volume vale 1.000: 1 m³ = 1.000 dm³ = 1.000.000 cm³.

> [!resolvido] Reservatório de combate a incêndio
> **Enunciado:** um reservatório mede 2,5 m por 2 m, com 1,2 m de profundidade, e está com três quartos de água. Quantos litros há nele? Quanto tempo uma bomba de 500 L por minuto leva para esvaziá-lo?
>
> **Volume total:** 2,5 · 2 · 1,2 = 6 m³ = 6.000 L.
>
> **Água:** 3/4 · 6.000 = 4.500 L. **Tempo:** 4.500/500 = 9 minutos.

Se todas as arestas de um sólido são multiplicadas por k, a área fica multiplicada por k² e o volume por k³. Dobrar a aresta do cubo multiplica a área por 4 e o volume por 8.

Para escolher a conta, identifique o que o enunciado pede. Se a palavra for revestir, pintar, forrar ou embalar, trata-se de área. Se for encher, armazenar, comportar ou escavar, trata-se de volume ou capacidade. Antes de operar, escreva todas as medidas na mesma unidade: uma lâmina de 5 cm de água num piso corresponde a 0,05 m de altura.

## Mapa da seção

O quadro resume as fórmulas.

| Sólido | Área total | Volume |
| --- | --- | --- |
| Prisma reto | p·h + 2·base | base · h |
| Paralelepípedo | 2(ab + ac + bc) | abc |
| Cubo | 6a² | a³ |

### Para fixar

- Em poliedro convexo, V − A + F = 2.
- A soma dos lados das faces é o dobro das arestas.
- Há cinco poliedros de Platão.
- Prisma de base de n lados tem 2n vértices, 3n arestas e n + 2 faces.
- O volume do prisma é área da base vezes altura.
- A diagonal do cubo é a√3.
- 1 m³ equivale a 1.000 litros.
- Multiplicar as arestas por k multiplica o volume por k³.
