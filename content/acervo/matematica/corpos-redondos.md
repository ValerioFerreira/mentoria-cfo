---
id: "matematica/corpos-redondos"
titulo: "Cilindro, cone e esfera"
objetivo: "Calcular elementos, áreas, volumes e capacidades de cilindros, cones, troncos de cone e esferas."
materias: ["matematica"]
base: [{"aula": "matematica/a16", "paginas": "29-42"}]
edital: ["geral:2.1", "geral:2.3"]
prerequisitos: ["matematica/circunferencia-circulo", "matematica/triangulo-retangulo-pitagoras"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.7 Volume and Surface Area — https://openstax.org/books/contemporary-mathematics/pages/10-7-volume-and-surface-area — consultado em 2026-11-25"]
notas: "9 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Cobertura 0.54: os termos ausentes vistos são sobretudo de fala, enunciados de questões e símbolos colados da fonte. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Reservatórios, mangueiras, extintores, cones de sinalização e tanques esféricos são corpos redondos. Eles têm superfícies curvas e surgem quando uma figura plana gira em torno de um eixo. As provas pedem volume e capacidade, área de material necessário e comparações entre recipientes. O cuidado central é usar o raio, e não o diâmetro.

> [!objetivos]
> - Reconhecer raio, altura, geratriz e eixo de cilindros e cones.
> - Calcular áreas e volumes de cilindro, cone e tronco de cone.
> - Calcular área e volume da esfera e o raio de uma seção.
> - Converter volumes em capacidades.

## Cilindro

O **cilindro circular** tem duas bases circulares paralelas e congruentes, ligadas por uma superfície curva. Cada segmento dessa superfície paralelo ao eixo é uma **geratriz**. No cilindro **reto**, a geratriz é perpendicular às bases e mede a altura h; no **oblíquo**, é inclinada. O cilindro reto nasce do giro de um retângulo em torno de um lado.

Planificada, a superfície lateral é um retângulo de base 2πr (o contorno do círculo) e altura h.

    área lateral = 2·π·r·h
    área total = 2·π·r·(r + h)
    volume = π·r²·h

A **seção meridiana**, corte que contém o eixo, é um retângulo de lados 2r e h. O cilindro **equilátero** tem h = 2r, e sua seção meridiana é um quadrado.

> [!resolvido] Reservatório cilíndrico
> **Enunciado:** um reservatório tem 2 m de diâmetro e 3 m de altura. Quantos litros comporta? Use π = 3,14.
>
> **Raio:** 1 m. **Volume:** 3,14 · 1 · 3 = 9,42 m³.
>
> **Capacidade:** 9.420 L.

> [!resolvido] Rótulo e material
> **Enunciado:** uma lata de 10 cm de diâmetro e 12 cm de altura recebe um rótulo em toda a lateral. Qual é a área do rótulo e a área total de metal? Use π = 3.
>
> **Lateral:** 2 · 3 · 5 · 12 = 360 cm².
>
> **Total:** 360 + 2 · 3 · 25 = 510 cm².

Numa mangueira, o volume de água é o de um cilindro muito comprido: área da seção vezes comprimento.

> [!pegadinha] Diâmetro no volume
> Usar o diâmetro como raio multiplica o volume por quatro. Divida por 2 antes de elevar ao quadrado.

## Cone

O **cone circular** tem uma base circular e um vértice fora do seu plano. No cone **reto**, a altura cai no centro da base. Ele resulta do giro de um triângulo retângulo em torno de um cateto: o outro cateto é o raio, e a hipotenusa é a **geratriz** g.

    g² = r² + h²
    área lateral = π·r·g
    área total = π·r·(r + g)
    volume = π·r²·h/3

Planificada, a lateral é um **setor circular** de raio g e arco 2πr. Seu ângulo central é θ = 360°·r/g. O cone **equilátero** tem g = 2r, altura r√3 e planificação de 180°.

> [!resolvido] Cone completo
> **Enunciado:** um cone reto tem raio 6 cm e altura 8 cm. Calcule geratriz, áreas, volume e ângulo da planificação.
>
> **Geratriz:** √(36 + 64) = 10 cm.
>
> **Lateral:** 60π cm². **Total:** 96π cm².
>
> **Volume:** π · 36 · 8/3 = 96π cm³. **Ângulo:** 360 · 6/10 = 216°.

Cone e cilindro de mesma base e altura guardam a razão 1 para 3: são precisos três cones cheios para encher o cilindro.

## Tronco de cone

Cortando o cone por um plano paralelo à base, obtêm-se um cone menor e um **tronco**, com raios R e r, altura t e geratriz g.

    g² = t² + (R − r)²
    área lateral = π·(R + r)·g
    volume = π·t·(R² + R·r + r²)/3

> [!resolvido] Balde em forma de tronco
> **Enunciado:** um tronco de cone tem raios 5 dm e 2 dm e altura 4 dm. Calcule geratriz, área lateral e volume.
>
> **Geratriz:** √(16 + 9) = 5 dm. **Lateral:** π · 7 · 5 = 35π dm².
>
> **Volume:** π · 4 · (25 + 10 + 4)/3 = 52π dm³.

Como na pirâmide, o cone menor é semelhante ao original: se a razão das alturas é k, a razão das áreas é k² e a dos volumes, k³. Num cone com o vértice para baixo, cheio até metade da altura, o líquido ocupa apenas um oitavo da capacidade.

> [!resolvido] Nível num funil
> **Enunciado:** um funil cônico tem capacidade de 5,4 L. Com água até dois terços da altura, a partir do vértice, quantos litros há?
>
> **Razão dos volumes:** (2/3)³ = 8/27.
>
> **Volume:** 5,4 · 8/27 = 1,6 L.

## Esfera

A **esfera** de raio r é o sólido formado pelos pontos cuja distância ao centro não passa de r. Surge do giro de um semicírculo em torno do diâmetro.

    área da superfície = 4·π·r²
    volume = π·r³·4/3

> [!resolvido] Tanque esférico
> **Enunciado:** um tanque esférico tem 12 m de diâmetro. Calcule a área externa e o volume. Use π = 3.
>
> **Raio:** 6 m. **Área:** 4 · 3 · 36 = 432 m².
>
> **Volume:** (4 · 3 · 216)/3 = 864 m³.

### Seções, fusos e cunhas

Todo corte plano de uma esfera é um círculo. Se o plano passa a uma distância d do centro, o raio s da seção satisfaz r² = d² + s². Com d = 0, obtém-se o **círculo máximo**. Numa esfera de raio 10, um plano a 6 do centro produz um círculo de raio 8 e área 64π.

O **fuso** é a parte da superfície entre dois semiplanos que partem de um mesmo diâmetro, como a casca de um gomo. A **cunha** é o gomo sólido. Com ângulo α em graus, cada um é a fração α/360 da área ou do volume. A **hemisfera** tem metade do volume; maciça, sua superfície é 2πr² mais a base πr², total 3πr².

> [!resolvido] Fusão de metal
> **Enunciado:** uma esfera maciça de raio 3 cm é derretida e vira um cilindro de raio 3 cm. Qual é a altura?
>
> **Volume da esfera:** 4π · 27/3 = 36π.
>
> **Cilindro:** 9πh = 36π, logo h = 4 cm. O volume se conserva, a área não.

> [!bizu] Expoente indica a grandeza
> Área da esfera leva r²; volume leva r³. Se a conta de volume só tem raio ao quadrado, falta uma dimensão.

## Mapa da seção

O quadro compara os três corpos.

| Corpo | Área total | Volume |
| --- | --- | --- |
| Cilindro | 2πr(r + h) | πr²h |
| Cone | πr(r + g) | πr²h/3 |
| Tronco de cone | π(R + r)g + bases | πt(R² + Rr + r²)/3 |
| Esfera | 4πr² | 4πr³/3 |

### Para fixar

- A lateral do cilindro planificado é um retângulo de base 2πr.
- No cone reto, g² = r² + h².
- O cone tem um terço do volume do cilindro de mesma base e altura.
- O setor da planificação do cone mede 360°·r/g.
- No cone, volumes semelhantes variam com o cubo da razão.
- A esfera tem área 4πr² e volume igual a quatro terços de πr³.
- Na seção da esfera, r² = d² + s².
