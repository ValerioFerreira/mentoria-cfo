---
id: "matematica/inscricao-circunscricao-poligonos"
titulo: "Inscrição e circunscrição de polígonos"
objetivo: "Relacionar lado, apótema, perímetro e área de polígonos inscritos e circunscritos com o raio da circunferência."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "77-87"}]
edital: ["geral:2.10", "geral:2.3", "pcpe:15"]
prerequisitos: ["matematica/triangulo-retangulo-pitagoras", "matematica/circunferencia-circulo"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.6 Area — https://openstax.org/books/contemporary-mathematics/pages/10-6-area — consultado em 2026-11-25", "OpenStax, Contemporary Mathematics, 10.8 Right Triangle Trigonometry — https://openstax.org/books/contemporary-mathematics/pages/10-8-right-triangle-trigonometry — consultado em 2026-11-25"]
notas: "9 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Cobertura 0.58: os termos ausentes vistos são sobretudo de fala, enunciados de questões e símbolos colados da fonte. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Uma peça quadrada cortada de um disco, um canteiro hexagonal dentro de uma praça redonda, um círculo desenhado dentro de um triângulo. Esses problemas misturam polígonos e circunferências. A chave é achar o triângulo retângulo que liga o raio, o apótema e metade do lado. Com ele, as fórmulas deixam de ser decoradas e passam a ser deduzidas.

> [!objetivos]
> - Diferenciar polígono inscrito de polígono circunscrito.
> - Calcular lado, apótema e área do triângulo equilátero, do quadrado e do hexágono regular.
> - Comparar figuras inscritas e circunscritas no mesmo círculo.
> - Reconhecer quadriláteros inscritíveis e circunscritíveis.

## Inscrito e circunscrito

Um polígono está **inscrito** numa circunferência quando todos os seus **vértices** estão nela; a circunferência é circunscrita a ele e tem raio R. Está **circunscrito** quando todos os seus **lados** são tangentes à circunferência, que fica dentro dele, com raio r.

Todo polígono regular admite as duas circunferências, com o mesmo centro. O **apótema** é a distância do centro ao ponto médio de um lado, medida na perpendicular. No polígono regular, o apótema é justamente o raio da circunferência inscrita.

### O triângulo que resolve tudo

Ligue o centro a um vértice e ao ponto médio de um lado vizinho. Forma-se um triângulo retângulo com hipotenusa R, catetos a (apótema) e L/2, e ângulo central 180°/n. Daí:

    L = 2·R·sen(180°/n)
    a = R·cos(180°/n)
    R² = a² + (L/2)²

Quando a circunferência dada é a inscrita, de raio r, tem-se L = 2·r·tg(180°/n).

A área de qualquer polígono regular é o semiperímetro vezes o apótema:

    A = (n·L/2)·a

> [!bizu] Comece pelo desenho
> Pergunte primeiro: o raio dado toca os vértices (R, hipotenusa) ou os lados (r, apótema)? A resposta define a figura.

## Triângulo equilátero

No triângulo equilátero, a altura h vale L√3/2, o centro a divide na razão 2 para 1, e então R = 2h/3 e r = h/3.

- Inscrito num círculo de raio R: L = R√3 e apótema R/2.
- Circunscrito a um círculo de raio r: L = 2r√3 e altura 3r.

> [!resolvido] Equilátero circunscrito
> **Enunciado:** um chafariz circular de raio 2 m toca os três lados de um canteiro equilátero. Qual é a área do canteiro?
>
> **Lado:** 2 · 2 · √3 = 4√3 m.
>
> **Área:** L²√3/4 = 48√3/4 = 12√3 m², cerca de 20,8 m².

## Quadrado

No quadrado, a diagonal vale L√2.

- **Inscrito:** a diagonal é o diâmetro, logo L = R√2, apótema R√2/2 e área 2R².
- **Circunscrito:** o lado é o diâmetro, logo L = 2r, apótema r e área 4r².

Com o mesmo raio, a área do quadrado circunscrito é o **dobro** da área do inscrito.

> [!resolvido] Maior viga de um tronco
> **Enunciado:** de um tronco circular de 40 cm de diâmetro corta-se a maior seção quadrada possível. Qual é a área dessa seção?
>
> **Raciocínio:** a diagonal do quadrado é o diâmetro, 40 cm.
>
> **Área:** diagonal²/2 = 1.600/2 = 800 cm².

> [!resolvido] Quadrado entre dois círculos
> **Enunciado:** um quadrado de lado 6 está inscrito num círculo de raio R e circunscrito a outro de raio r. Quais são os raios e a área da coroa entre eles?
>
> **Raios:** r = 3 e R = 6√2/2 = 3√2.
>
> **Coroa:** π(18 − 9) = 9π.

> [!pegadinha] Diagonal ou lado
> No quadrado inscrito, o diâmetro é a diagonal; no circunscrito, é o lado. Trocar os dois dobra ou divide a área por 2.

## Hexágono regular

O hexágono regular se divide em **seis triângulos equiláteros** com vértice no centro. Por isso, o lado do hexágono inscrito é igual ao raio: L = R. O apótema é a altura de um desses triângulos, R√3/2. A área é seis vezes a do equilátero:

    A = 3·L²·√3/2

No hexágono circunscrito a um círculo de raio r, o apótema é r, e L = 2r√3/3.

> [!resolvido] Hexágono em uma praça
> **Enunciado:** um piso hexagonal regular é inscrito numa praça circular de 10 m de raio. Que área da praça fica fora do piso? Use π = 3,14 e √3 = 1,73.
>
> **Círculo:** 314 m². **Hexágono:** 3 · 100 · 1,73/2 = 259,5 m².
>
> **Sobra:** 314 − 259,5 = 54,5 m².

## Comparando os três

A tabela resume os valores em função de R, para figuras inscritas.

| Polígono | Lado | Apótema | Área |
| --- | --- | --- | --- |
| Triângulo | R√3 | R/2 | 3√3R²/4 |
| Quadrado | R√2 | R√2/2 | 2R² |
| Hexágono | R | R√3/2 | 3√3R²/2 |

Quanto mais lados, mais o polígono se aproxima do círculo: a área cresce em direção a πR², e o apótema, em direção a R. A área do hexágono inscrito é o dobro da do triângulo inscrito.

> [!pegadinha] Lado menor com mais lados
> No mesmo círculo, o lado diminui quando n aumenta, mas o perímetro e a área aumentam.

Para outros polígonos regulares, como o pentágono, o octógono ou o dodecágono, o caminho é o mesmo. Primeiro, ache o ângulo central, 360°/n. Depois, divida a figura em n triângulos isósceles iguais, cada um com dois lados R. A área de cada triângulo é metade de R² vezes o seno do ângulo central. Somando os n triângulos, resulta A = n·R²·sen(360°/n)/2. O resultado serve de conferência: com n = 4, dá 2R²; com n = 6, dá 3√3R²/2.

Nas questões, atenção à unidade pedida e ao detalhe do enunciado: ele pode dar o diâmetro, o perímetro ou a diagonal no lugar do raio. Visualize a figura, marque o centro, o vértice e o ponto de tangência, e só então escolha as relações.

> [!resolvido] Octógono regular
> **Enunciado:** qual é a área de um tampo octogonal regular inscrito num círculo de raio 10 dm? Use √2 = 1,41.
>
> **Ângulo central:** 360/8 = 45°.
>
> **Área:** 8 · 100 · (√2/2)/2 = 200√2 ≈ 282 dm².

## Quadriláteros e a circunferência

Nem todo quadrilátero admite circunferência. As condições são:

- **Inscritível:** os ângulos opostos somam **180°**. Assim, todo retângulo e todo trapézio isósceles são inscritíveis.
- **Circunscritível:** as somas dos lados opostos são **iguais** (teorema de Pitot). Assim, todo losango e todo quadrado são circunscritíveis.

> [!resolvido] Condições
> **Enunciado:** num quadrilátero inscrito, Â mede 72°. Quanto mede o ângulo oposto? Num quadrilátero circunscrito, três lados consecutivos medem 7, 9 e 12. Quanto mede o quarto?
>
> **Ângulo:** 180 − 72 = 108°.
>
> **Lado:** os opostos são 7 com 12 e 9 com x. Logo 7 + 12 = 9 + x, e x = 10.

O triângulo retângulo inscrito tem a hipotenusa como diâmetro, o que dá R igual à metade dela.

## Mapa da seção

O quadro indica o primeiro passo em cada caso.

| Situação | Ideia-chave |
| --- | --- |
| quadrado inscrito | diagonal é o diâmetro |
| quadrado circunscrito | lado é o diâmetro |
| hexágono inscrito | lado é o raio |
| equilátero | R é o dobro de r |

### Para fixar

- Inscrito tem os vértices na circunferência; circunscrito tem os lados tangentes.
- A área do polígono regular é o semiperímetro vezes o apótema.
- No hexágono regular inscrito, o lado é igual ao raio.
- O triângulo equilátero inscrito tem lado R√3.
- O quadrado inscrito tem área 2R²; o circunscrito, 4r².
- No quadrilátero inscrito, ângulos opostos somam 180°.
- No circunscrito, as somas dos lados opostos são iguais.
