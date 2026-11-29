---
id: "matematica/simetrias"
titulo: "Simetrias de figuras planas e espaciais"
objetivo: "Reconhecer simetrias axial, central, rotacional e de translação em figuras planas, sólidos e gráficos."
materias: ["matematica"]
base: [{"complemento": "mat-complementos-edital.md", "parte": "1. Simetrias de figuras planas e espaciais (item 2.6)"}]
edital: ["geral:2.6"]
prerequisitos: ["matematica/quadrilateros-poligonos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["MentorIA, complemento autoral de Matemática: simetrias — content/complements/mat-complementos-edital.md — consultado em 2026-11-25"]
notas: "7 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. RASCUNHO só por ERRO da Fixação: nenhuma candidata do banco trata de simetria; 3 inéditas excedem o limite de 25% que o validador calcula sobre candidatas de outros assuntos."
---
Um brasão, um piso de repartição, uma hélice e uma parábola podem se repetir quando são dobrados, girados ou deslocados. Essa repetição é a simetria. As provas pedem para contar eixos, dizer se há centro de simetria e achar a imagem de um ponto. Quase todas as armadilhas envolvem o paralelogramo, o retângulo, o losango e os polígonos regulares.

> [!objetivos]
> - Diferenciar simetria axial, central, rotacional e de translação.
> - Contar eixos e identificar centro de simetria em figuras planas.
> - Reconhecer planos de simetria em sólidos.
> - Obter pontos simétricos no plano cartesiano e simetrias de gráficos.

## Os tipos de simetria

Uma **simetria** de uma figura é um movimento que a leva exatamente sobre si mesma, sem deformá-la. O quadro compara os quatro movimentos.

| Tipo | Movimento | Como testar |
| --- | --- | --- |
| Axial | reflexão em uma reta (eixo) | ao dobrar no eixo, as metades coincidem |
| Central | giro de 180° em um ponto | o centro é o ponto médio entre cada ponto e seu par |
| Rotacional | giro menor que 360° | a figura reaparece antes da volta completa |
| Translação | deslocamento sem girar | o padrão se repete em intervalos iguais |

Na **reflexão**, cada ponto e sua imagem estão à mesma distância do eixo, e o segmento que os une é perpendicular a ele. A **ordem de rotação** n é o número de posições em que a figura coincide consigo mesma numa volta, contando a inicial; o menor giro é 360°/n. A **translação** aparece em frisos e pisos; a rigor, só uma figura sem fim volta exatamente sobre si ao ser deslocada.

Os movimentos que preservam distâncias podem ser compostos. Dobrar duas vezes em eixos **perpendiculares** equivale a girar 180° em torno do ponto de cruzamento. Logo, figura com dois eixos perpendiculares tem centro de simetria. A recíproca é falsa.

## Figuras planas

A tabela mostra os casos que mais caem.

| Figura | Eixos | Centro | Menor rotação |
| --- | --- | --- | --- |
| Triângulo equilátero | 3 | não | 120° |
| Triângulo isósceles (só dois lados iguais) | 1 | não | nenhuma |
| Triângulo escaleno | 0 | não | nenhuma |
| Quadrado | 4 | sim | 90° |
| Retângulo não quadrado | 2 | sim | 180° |
| Losango não quadrado | 2 | sim | 180° |
| Paralelogramo comum | 0 | sim | 180° |
| Trapézio isósceles (um par de lados paralelos) | 1 | não | nenhuma |
| Círculo | infinitos | sim | qualquer ângulo |

Os eixos do **retângulo** são as retas que ligam os pontos médios dos lados opostos. Os do **losango** são as próprias **diagonais**. No quadrado, valem os dois conjuntos, num total de quatro. O segmento de reta tem dois eixos (a sua mediatriz e a reta que o contém), e a elipse não circular, também dois.

> [!pegadinha] Diagonal do retângulo
> A diagonal do retângulo não quadrado não é eixo: dobrando nela, os dois triângulos são iguais, mas não se sobrepõem. O paralelogramo comum não tem eixo algum, mas tem centro.

### Polígonos regulares

O polígono regular de n lados tem **n eixos** e se repete a cada **360°/n**. Com n ímpar, cada eixo liga um vértice ao ponto médio do lado oposto. Com n par, metade dos eixos liga vértices opostos e metade liga pontos médios de lados opostos. Há **centro de simetria só quando n é par**.

> [!resolvido] Hexágono e pentágono
> **Enunciado:** um emblema hexagonal regular e um pentagonal regular: quantos eixos, qual o menor giro e há centro de simetria?
>
> **Hexágono (n = 6):** 6 eixos, giro de 60°, com centro.
>
> **Pentágono (n = 5):** 5 eixos, giro de 72°, sem centro.

### Letras como figuras

Em letras de forma desenhadas de maneira regular, A, M, T, U, V, W e Y têm só eixo vertical. B, C, D, E e K têm só eixo horizontal. H, I, O e X têm os dois eixos e centro. N, S e Z têm **centro, mas nenhum eixo**. O resultado depende do desenho da letra.

> [!resolvido] Placa de identificação
> **Enunciado:** que simetrias tem a palavra OXO, com letras de forma regulares, vista como uma única figura?
>
> **Raciocínio:** cada letra tem os dois eixos e a ordem se lê igual de trás para frente.
>
> **Resposta:** eixo vertical, eixo horizontal e, por consequência, centro de simetria.

> [!bizu] Meia volta
> Para testar o centro de simetria, vire o papel de cabeça para baixo. Se o desenho não mudar, há centro.

## Simetria no plano cartesiano e em gráficos

Em coordenadas, o simétrico de P(a, b) muda sinais ou troca as posições, conforme a referência.

| Em relação a | Imagem de (a, b) |
| --- | --- |
| eixo x | (a, −b) |
| eixo y | (−a, b) |
| origem | (−a, −b) |
| reta y = x | (b, a) |
| ponto C(p, q) | (2p − a, 2q − b) |
| reta x = k | (2k − a, b) |

> [!resolvido] Imagens de um ponto
> **Enunciado:** ache o simétrico de P(3, −2) em relação ao eixo y, ao ponto C(1, 1) e à reta x = 5.
>
> **Eixo y:** (−3, −2).
>
> **Ponto C:** (2 − 3, 2 + 2) = (−1, 4). O ponto médio entre (3, −2) e (−1, 4) é mesmo (1, 1).
>
> **Reta x = 5:** (10 − 3, −2) = (7, −2).

Nos gráficos, f(−x) reflete no eixo y, e −f(x) reflete no eixo x. A função **par**, com f(−x) = f(x), tem gráfico simétrico ao eixo y. A função **ímpar**, com f(−x) = −f(x), é simétrica à origem. Uma função e sua inversa são refletidas na reta y = x. A parábola y = ax² + bx + c tem eixo vertical x = −b/(2a).

> [!resolvido] Eixo da parábola
> **Enunciado:** qual é o eixo de simetria de y = x² − 4x + 3 e como as raízes se situam?
>
> **Eixo:** x = −(−4)/2 = 2. **Raízes:** 1 e 3, ambas a uma unidade do eixo. O vértice é (2, −1).

## Simetria em sólidos

No espaço, a simetria pode ser em relação a um **plano** (cada metade é a imagem da outra no espelho), a um **eixo** (rotação em torno de uma reta) ou a um **ponto** (centro).

O quadro resume sólidos frequentes.

| Sólido | Planos de simetria | Centro |
| --- | --- | --- |
| Cubo | 9 | sim |
| Paralelepípedo com três arestas diferentes | 3 | sim |
| Prisma reto de base quadrada, não cubo | 5 | sim |
| Pirâmide regular de base quadrada | 4 | não |
| Cilindro reto | infinitos | sim |
| Cone reto | infinitos | não |
| Esfera | infinitos | sim |

No cubo, três planos são paralelos às faces e seis contêm um par de arestas opostas. Ele tem ainda 13 eixos de rotação. No cilindro, infinitos planos contêm o eixo, e há mais um, perpendicular a ele, na metade da altura. O cone só tem os que contêm o eixo.

> [!pegadinha] Cone sem centro
> Cilindro e esfera têm centro de simetria; o cone não, porque a base não tem par do lado do vértice.

## Mapa da seção

O esquema ajuda a analisar uma figura.

```mermaid Roteiro para analisar a simetria de uma figura
flowchart TD
  A[Figura] --> B[Dobra e coincide?]
  A --> C[Gira 180 graus e coincide?]
  A --> D[Gira menos de 360 graus?]
  B --> E[Eixo ou plano]
  C --> F[Centro]
  D --> G[Rotacional]
```

### Para fixar

- Na reflexão, ponto e imagem equidistam do eixo.
- Polígono regular de n lados tem n eixos e giro de 360°/n.
- Só há centro em polígono regular com n par.
- O paralelogramo comum tem centro e nenhum eixo.
- Os eixos do losango são as diagonais; os do retângulo ligam pontos médios.
- Função par é simétrica ao eixo y; ímpar, à origem.
- O cubo tem 9 planos de simetria.
