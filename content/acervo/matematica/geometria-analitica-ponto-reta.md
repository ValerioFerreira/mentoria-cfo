---
id: "matematica/geometria-analitica-ponto-reta"
titulo: "Geometria analítica: ponto, reta, paralelismo e perpendicularidade"
objetivo: "Calcular distâncias e pontos notáveis no plano, obter equações de retas e decidir posições, ângulos e distâncias entre elas."
materias: ["matematica"]
base: [{"complemento": "mat-geometria-analitica.md", "parte": "2. Distância entre dois pontos, ponto médio e baricentro"}, {"complemento": "mat-geometria-analitica.md", "parte": "4. Equações da reta"}, {"complemento": "mat-geometria-analitica.md", "parte": "5. Posição relativa de duas retas, paralelismo e perpendicularidade"}, {"complemento": "mat-geometria-analitica.md", "parte": "6. Distância de ponto a reta"}]
edital: ["geral:5.2", "geral:5.4"]
prerequisitos: ["matematica/triangulo-retangulo-pitagoras"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["MentorIA, complemento autoral de Geometria analítica — content/complements/mat-geometria-analitica.md — consultado em 2026-11-25", "OpenStax, Intermediate Algebra 2e, 11.1 Distance and Midpoint Formulas; Circles — https://openstax.org/books/intermediate-algebra-2e/pages/11-1-distance-and-midpoint-formulas-circles — consultado em 2026-11-25", "OpenStax, Precalculus 2e, 2.2 Graphs of Linear Functions — https://openstax.org/books/precalculus-2e/pages/2-2-graphs-of-linear-functions — consultado em 2026-11-25"]
notas: "13 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método."
---
A geometria analítica descreve figuras por números. Cada ponto vira um par de coordenadas e cada reta vira uma equação, de modo que perguntas sobre distância, alinhamento ou ângulo se resolvem com álgebra. As provas pedem a equação de uma via ou de uma tubulação, a condição para duas retas serem paralelas ou perpendiculares e a distância de um ponto a uma reta.

> [!objetivos]
> - Calcular distância, ponto médio, baricentro e área de triângulo pelas coordenadas.
> - Escrever a equação de uma reta nas formas geral, reduzida e segmentária.
> - Reconhecer retas paralelas, coincidentes, concorrentes e perpendiculares.
> - Calcular o ângulo entre retas e a distância de um ponto a uma reta.

## Pontos no plano cartesiano

O plano tem o eixo x (das **abscissas**) e o eixo y (das **ordenadas**), que se cruzam na origem. Um ponto P(x, y) é lido nessa ordem. Os eixos separam quatro **quadrantes**, numerados no sentido anti-horário a partir daquele em que x e y são positivos.

### Distância e ponto médio

A distância entre A(x₁, y₁) e B(x₂, y₂) vem do teorema de Pitágoras:

    d = √((x₂ − x₁)² + (y₂ − y₁)²)

O **ponto médio** tem por coordenadas as médias: M = ((x₁ + x₂)/2, (y₁ + y₂)/2). Para recuperar um extremo, use B = 2M − A, coordenada por coordenada.

> [!resolvido] Distância e extremo
> **Enunciado:** ache a distância de A(2, 1) a B(14, 6). Depois, sabendo que M(1, 3) é o meio de CD e que C(−3, 5), ache D.
>
> **Distância:** √(12² + 5²) = √169 = 13.
>
> **Extremo:** D = (2·1 + 3, 2·3 − 5) = (5, 1).

> [!resolvido] Ponto equidistante
> **Enunciado:** que ponto do eixo y dista o mesmo de A(2, 1) e de B(4, 5)?
>
> **Equação:** P(0, y). Iguale os quadrados: 4 + (y − 1)² = 16 + (y − 5)².
>
> **Contas:** −2y + 5 = −10y + 41, logo y = 4,5. **Resposta:** (0; 4,5).

> [!bizu] Quadrados primeiro
> Para comparar distâncias ou testar um ângulo reto, compare os quadrados e evite raízes.

### Baricentro, área e alinhamento

O **baricentro** de um triângulo é a média dos três vértices. Com A(0, 0), B(9, 3) e C(3, 6), G = (4, 3).

A **área** do triângulo de vértices A, B e C é metade do módulo do determinante:

    D = x_A(y_B − y_C) + x_B(y_C − y_A) + x_C(y_A − y_B)
    área = |D|/2

Se D = 0, os três pontos são **colineares**.

> [!resolvido] Área pelo determinante
> **Enunciado:** calcule a área do triângulo A(1, 1), B(5, 2), C(3, 6).
>
> **D:** 1·(2 − 6) + 5·(6 − 1) + 3·(1 − 2) = −4 + 25 − 3 = 18.
>
> **Área:** 9.

## Equações da reta

O **coeficiente angular** m mede a inclinação: m = (y₂ − y₁)/(x₂ − x₁). Ele é a tangente do ângulo que a reta forma com o eixo x, medido no sentido anti-horário. Reta crescente tem m > 0; decrescente, m < 0; horizontal, m = 0; a **vertical não tem** coeficiente angular.

A tabela compara as formas da equação.

| Forma | Equação | O que mostra |
| --- | --- | --- |
| Geral | ax + by + c = 0 | serve para qualquer reta |
| Reduzida | y = mx + n | inclinação m e corte n no eixo y |
| Ponto e inclinação | y − y₀ = m(x − x₀) | parte de um ponto |
| Segmentária | x/p + y/q = 1 | cortes (p, 0) e (0, q) |
| Paramétrica | x = x₀ + ut; y = y₀ + vt | ponto e direção (u, v) |

Da geral para a reduzida, com b ≠ 0, obtêm-se m = −a/b e n = −c/b. Retas especiais: y = k é horizontal, x = k é vertical e, se c = 0, a reta passa pela origem.

> [!resolvido] Reta por dois pontos
> **Enunciado:** escreva a reta que passa por A(2, 3) e B(6, 11).
>
> **Inclinação:** (11 − 3)/(6 − 2) = 2.
>
> **Equação:** y − 3 = 2(x − 2), isto é, y = 2x − 1, ou 2x − y − 1 = 0.
>
> **Conferência:** em B, 12 − 11 − 1 = 0.

> [!resolvido] Cortes nos eixos
> **Enunciado:** que área a reta 3x + 4y − 24 = 0 forma com os eixos?
>
> **Segmentária:** x/8 + y/6 = 1. **Área:** 8 · 6/2 = 24.

O ponto comum a duas retas é a solução do **sistema**. Para x + 2y = 8 e 3x − y = 3, substitui-se y = 3x − 3 na primeira: 7x = 14, e o ponto é (2, 3).

Na forma paramétrica, elimine o parâmetro t. De x = 1 + 2t e y = 4 − t vem t = 4 − y, logo x = 9 − 2y, ou x + 2y − 9 = 0.

> [!pegadinha] Coeficiente lido na forma geral
> Em 4x + 2y − 10 = 0, o coeficiente angular não é 4. Isolando y, temos y = −2x + 5, e m = −2.

## Paralelismo e perpendicularidade

Compare duas retas pelas inclinações ou pelos coeficientes gerais.

| Posição | Forma reduzida | Forma geral |
| --- | --- | --- |
| Paralelas distintas | m iguais, n diferentes | a/a' = b/b' ≠ c/c' |
| Coincidentes | m e n iguais | a/a' = b/b' = c/c' |
| Concorrentes | m diferentes | ab' − a'b ≠ 0 |
| Perpendiculares | m·m' = −1 | aa' + bb' = 0 |

As razões valem quando os denominadores não são nulos. A condição m·m' = −1 **não se aplica** a uma reta vertical: a perpendicular a x = k é horizontal, y = k'.

Para a **paralela** por um ponto, mantenha ax + by e ache o novo termo constante. Para a **perpendicular**, troque a e b de lugar, inverta um sinal e ache a constante.

> [!resolvido] Paralela e perpendicular por um ponto
> **Enunciado:** dadas a reta 3x − 4y + 2 = 0 e o ponto P(2, −1), escreva a paralela e a perpendicular por P.
>
> **Paralela:** 3x − 4y + c = 0, e 6 + 4 + c = 0: 3x − 4y − 10 = 0.
>
> **Perpendicular:** 4x + 3y + c = 0, e 8 − 3 + c = 0: 4x + 3y − 5 = 0.

> [!resolvido] Parâmetro
> **Enunciado:** para quais k as retas kx + 3y − 1 = 0 e 2x + 6y + 5 = 0 são paralelas? E perpendiculares?
>
> **Paralelas:** k/2 = 3/6, k = 1 (constantes em outra razão: distintas).
>
> **Perpendiculares:** 2k + 18 = 0, k = −9.

A **mediatriz** de um segmento é a perpendicular pelo ponto médio. Para A(−1, 2) e B(3, 4), o meio é (1, 3) e a inclinação de AB é 1/2. A mediatriz tem m = −2: 2x + y − 5 = 0.

> [!pegadinha] Inverso e oposto
> A inclinação perpendicular a 2 é −1/2: inverte e troca o sinal. Só trocar o sinal ou só inverter está errado.

## Ângulos e distâncias

O ângulo agudo θ entre duas retas não perpendiculares nem verticais satisfaz:

    tg θ = |(m₁ − m₂)/(1 + m₁·m₂)|

> [!resolvido] Ângulo
> **Enunciado:** que ângulo formam y = 3x + 1 e y = x/2?
>
> **Cálculo:** (3 − 0,5)/(1 + 1,5) = 1. **Resposta:** 45°.

A **distância de um ponto a uma reta**, escrita na forma geral, é:

    d = |a·x₀ + b·y₀ + c| / √(a² + b²)

Entre duas paralelas com os mesmos a e b, vale |c₁ − c₂|/√(a² + b²). Essa distância também fornece a altura de um triângulo.

> [!resolvido] Distâncias
> **Enunciado:** calcule a distância de P(5, 1) à reta 3x + 4y − 4 = 0 e entre 5x + 12y − 10 = 0 e 5x + 12y + 16 = 0.
>
> **Ponto:** |15 + 4 − 4|/5 = 3.
>
> **Paralelas:** |−10 − 16|/13 = 2.

> [!pegadinha] Forma geral e módulo
> Antes de usar a fórmula, passe tudo para um lado. A distância nunca é negativa; se o ponto está na reta, ela é zero.

## Mapa da seção

O quadro resume o que calcular.

| Pergunta | Ferramenta |
| --- | --- |
| comprimento e meio | distância e médias |
| alinhamento e área | determinante |
| equação | inclinação e um ponto |
| posição relativa | m ou coeficientes |
| afastamento | distância ponto-reta |

### Para fixar

- A distância entre pontos vem do teorema de Pitágoras.
- O baricentro é a média dos vértices.
- Determinante nulo indica pontos colineares.
- Na forma geral, m = −a/b.
- Paralelas têm inclinações iguais e cortes diferentes.
- Perpendiculares têm m·m' = −1 ou aa' + bb' = 0.
- A distância ponto-reta exige a equação geral.
