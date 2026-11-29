---
id: "matematica/pontos-notaveis-triangulo"
titulo: "Pontos notáveis do triângulo"
objetivo: "Identificar baricentro, incentro, circuncentro e ortocentro e usar suas propriedades no cálculo de medidas."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "52-62"}]
edital: ["geral:2.1", "pcpe:15"]
prerequisitos: ["matematica/triangulos-congruencia-semelhanca", "matematica/triangulo-retangulo-pitagoras"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.3 Triangles — https://openstax.org/books/contemporary-mathematics/pages/10-3-triangles — consultado em 2026-11-25"]
notas: "7 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Todo triângulo tem quatro centros muito cobrados: baricentro, incentro, circuncentro e ortocentro. Cada um nasce do encontro de três linhas especiais e resolve um problema diferente, como equilibrar uma placa ou achar o ponto à mesma distância de três locais. As questões trocam os nomes de propósito, e quem associa cada ponto à sua linha acerta sem conta.

> [!objetivos]
> - Distinguir mediana, bissetriz, mediatriz e altura.
> - Associar cada ponto notável à linha que o define e à sua propriedade.
> - Calcular distâncias e raios ligados a esses pontos.
> - Localizar os pontos conforme o tipo de triângulo.

## As quatro linhas especiais

Antes dos pontos, é preciso separar as linhas. O quadro compara o que cada uma faz.

| Linha | Parte de um vértice | O que garante |
| --- | --- | --- |
| Mediana | sim | chega ao ponto médio do lado oposto |
| Bissetriz interna | sim | divide o ângulo ao meio |
| Altura | sim | é perpendicular à reta do lado oposto |
| Mediatriz | nem sempre | é perpendicular ao lado no ponto médio |

A **mediatriz** é uma reta definida pelo lado, não pelo vértice. Seus pontos estão à mesma distância das duas extremidades desse lado. Os pontos da **bissetriz** estão à mesma distância dos dois lados do ângulo.

> [!pegadinha] Mediana não é bissetriz
> A mediana divide o **lado** em partes iguais; a bissetriz divide o **ângulo**. Elas só coincidem em casos especiais, como a que parte do vértice de um isósceles entre os lados iguais.

## Baricentro

O **baricentro** (G) é o encontro das três **medianas**. É o centro de gravidade de uma chapa triangular uniforme: apoiada nele, ela fica em equilíbrio.

Ele divide cada mediana na razão **2 para 1**, a contar do vértice. Se AM é mediana, então AG = 2·GM, AG = 2·AM/3 e GM = AM/3. As três medianas repartem o triângulo em seis triângulos de **mesma área**.

Em coordenadas, o baricentro é a média dos vértices: soma das abscissas dividida por 3, e o mesmo para as ordenadas.

> [!resolvido] Razão 2 para 1
> **Enunciado:** num triângulo retângulo, os catetos medem 6 e 8. Qual é a distância do baricentro ao vértice do ângulo reto?
>
> **Hipotenusa:** 10. A mediana relativa a ela mede metade: 5.
>
> **Distância ao vértice:** 2/3 de 5 = 10/3. A distância ao ponto médio da hipotenusa é 5/3.

## Incentro

O **incentro** (I) é o encontro das três **bissetrizes internas**. Por estar à mesma distância dos três lados, é o centro da **circunferência inscrita**, a que toca os lados por dentro. Fica sempre no interior do triângulo.

O raio r relaciona-se com a área A e o semiperímetro p:

    A = p·r

A igualdade vem de dividir o triângulo em três partes com vértice em I, todas de altura r.

O ângulo formado por duas bissetrizes vale 90° mais metade do terceiro ângulo: com Â = 70°, o ângulo BIC mede 125°.

> [!resolvido] Raio da inscrita
> **Enunciado:** um canteiro triangular tem lados 13 m, 13 m e 10 m. Qual é o raio do maior espelho d'água circular que cabe nele?
>
> **Altura relativa à base 10:** √(169 − 25) = 12. **Área:** 10 · 12/2 = 60.
>
> **Semiperímetro:** 18. **Raio:** 60/18 = 10/3 m, cerca de 3,33 m.

## Circuncentro

O **circuncentro** (O) é o encontro das três **mediatrizes**. Está à mesma distância dos três vértices e é, por isso, o centro da **circunferência circunscrita**, a que passa pelos vértices. O ponto onde instalar uma base à mesma distância de três povoados é o circuncentro do triângulo que eles formam.

O raio R pode ser calculado por:

    R = a·b·c/(4·A)

Sua posição depende do triângulo: **dentro** no acutângulo, no **ponto médio da hipotenusa** no retângulo e **fora** no obtusângulo.

> [!resolvido] Raio da circunscrita
> **Enunciado:** no triângulo de lados 13, 13 e 10, de área 60, qual é o raio da circunscrita?
>
> **Cálculo:** R = 13 · 13 · 10/(4 · 60) = 1.690/240 = 169/24, cerca de 7,04.
>
> **Comparação:** num triângulo retângulo bastaria tomar a metade da hipotenusa.

## Ortocentro

O **ortocentro** (H) é o encontro das três **alturas**, ou, mais exatamente, das retas que as contêm. No acutângulo fica **dentro**. No retângulo é o **próprio vértice do ângulo reto**, pois os catetos são duas alturas. No obtusângulo fica **fora**, e é preciso prolongar as alturas para que se encontrem.

> [!pegadinha] Sempre dentro?
> Só baricentro e incentro são sempre internos. Ortocentro e circuncentro podem ficar no contorno ou fora.

Para achar H, bastam duas alturas, pois a terceira passa obrigatoriamente pelo mesmo ponto. O mesmo vale para os outros três pontos: duas linhas do mesmo tipo já os determinam. Em coordenadas, num triângulo retângulo com vértices (0, 0), (8, 0) e (0, 6), o ortocentro é a origem, o circuncentro é (4, 3) e o baricentro é (8/3, 2).

## Casos especiais

No triângulo **equilátero**, os quatro pontos coincidem. Com lado L e altura h = L√3/2, valem r = h/3 e R = 2h/3, logo R = 2r.

> [!resolvido] Equilátero de lado 12
> **Altura:** 12·√3/2 = 6√3.
>
> **Raios:** r = 6√3/3 = 2√3 e R = 2 · 2√3 = 4√3.

No **isósceles**, os quatro pontos ficam sobre o eixo de simetria, a linha que parte do vértice entre os lados iguais. Um isósceles pode ser obtusângulo, como o de ângulos 120°, 30° e 30°; então H e O ficam fora.

Em um triângulo não equilátero, H, G e O são colineares, na chamada **reta de Euler**, com G entre os outros dois e HG = 2·GO. O incentro, em geral, não está nela.

> [!bizu] Quem faz o quê
> Medianas dão o baricentro (gravidade). Bissetrizes dão o incentro (inscrita). Mediatrizes dão o circuncentro (circunscrita). Alturas dão o ortocentro.

## Mapa da seção

A tabela resume linha, propriedade e posição.

| Ponto | Linhas | Propriedade | Posição |
| --- | --- | --- | --- |
| Baricentro | medianas | divide em 2:1 | sempre dentro |
| Incentro | bissetrizes | equidista dos lados | sempre dentro |
| Circuncentro | mediatrizes | equidista dos vértices | varia |
| Ortocentro | alturas | concorrência das alturas | varia |

### Para fixar

- O baricentro divide a mediana em 2 para 1 a partir do vértice.
- O incentro é o centro da circunferência inscrita.
- A área do triângulo é p·r.
- O circuncentro é o centro da circunferência circunscrita.
- No triângulo retângulo, o circuncentro é o ponto médio da hipotenusa.
- No triângulo retângulo, o ortocentro é o vértice do ângulo reto.
- No equilátero, R = 2r e os quatro pontos coincidem.
