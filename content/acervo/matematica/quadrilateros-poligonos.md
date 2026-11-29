---
id: "matematica/quadrilateros-poligonos"
titulo: "Quadriláteros e polígonos"
objetivo: "Reconhecer quadriláteros notáveis, calcular seus perímetros e áreas e aplicar as fórmulas de ângulos e diagonais de polígonos."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "63-76"}]
edital: ["geral:2.1", "geral:2.3", "pcpe:15"]
prerequisitos: ["matematica/triangulo-retangulo-pitagoras"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.4 Polygons, Perimeter, and Circumference — https://openstax.org/books/contemporary-mathematics/pages/10-4-polygons-perimeter-and-circumference — consultado em 2026-11-25", "OpenStax, Contemporary Mathematics, 10.6 Area — https://openstax.org/books/contemporary-mathematics/pages/10-6-area — consultado em 2026-11-25"]
notas: "11 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Cobertura 0.59: os termos ausentes vistos são sobretudo de fala, enunciados de questões e símbolos colados da fonte. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Pisos, terrenos, quadras e telhados são quase sempre quadriláteros ou outros polígonos. As provas pedem áreas e perímetros em situações de obra, cercamento e revestimento. Pedem também propriedades, como o que acontece com as diagonais de um losango, e contagens de ângulos e diagonais.

> [!objetivos]
> - Distinguir paralelogramo, retângulo, losango, quadrado e trapézio.
> - Calcular perímetros e áreas dos quadriláteros.
> - Aplicar a soma dos ângulos internos e externos de um polígono.
> - Contar as diagonais de um polígono convexo.

## Quadriláteros

**Quadrilátero** é o polígono de quatro lados. Tem duas diagonais, e seus ângulos internos somam **360°**, pois uma diagonal o separa em dois triângulos. O **perímetro** de qualquer polígono é a soma dos lados.

### Paralelogramo e seus casos especiais

O **paralelogramo** tem os dois pares de lados opostos paralelos. Por consequência, os lados opostos são iguais, os ângulos opostos são iguais, os ângulos vizinhos somam 180° e as diagonais **cortam-se ao meio**.

- O **retângulo** é o paralelogramo com quatro ângulos retos. Suas diagonais são iguais.
- O **losango** é o paralelogramo com quatro lados iguais. Suas diagonais são perpendiculares e bissetrizes dos ângulos.
- O **quadrado** é ao mesmo tempo retângulo e losango: reúne todas as propriedades.

O esquema mostra a relação de inclusão.

```mermaid Classificação dos quadriláteros por inclusão
flowchart TD
  Q[Quadrilátero] --> P[Paralelogramo]
  Q --> T[Trapézio]
  P --> R[Retângulo]
  P --> L[Losango]
  R --> S[Quadrado]
  L --> S
```

> [!pegadinha] Todo quadrado é losango
> Todo quadrado é retângulo e losango, mas a recíproca é falsa. Diagonais perpendiculares, sozinhas, não garantem losango; é preciso que elas se cortem ao meio.

### Trapézio

O **trapézio** tem um par de lados paralelos, as **bases** (B maior e b menor). Muitos autores exigem exatamente um par; outros admitem o paralelogramo como caso particular, por isso siga o enunciado. Ele é **isósceles** se os lados não paralelos são iguais (ângulos da base iguais) e **retângulo** se um deles é perpendicular às bases. A **base média**, que une os pontos médios dos lados não paralelos, mede (B + b)/2.

O trapézio de lados não paralelos diferentes é o **escaleno**. Em todo trapézio, os ângulos consecutivos apoiados no mesmo lado não paralelo são suplementares, isto é, somam 180°. Já no paralelogramo, quaisquer dois ângulos consecutivos somam 180°.

Para identificar a figura numa questão, observe as principais características na ordem: lados paralelos, lados iguais, ângulos retos e, por fim, diagonais. Um canteiro com um par de lados paralelos é trapézio; se os dois pares forem paralelos, é paralelogramo. Havendo ângulo reto num paralelogramo, ele é retângulo.

## Áreas dos quadriláteros

A tabela reúne as fórmulas.

| Figura | Área | Observação |
| --- | --- | --- |
| Retângulo | b·h | lados perpendiculares |
| Quadrado | L² | diagonal L√2 |
| Paralelogramo | b·h | h é a distância entre as bases |
| Losango | D·d/2 | D e d são as diagonais |
| Trapézio | (B + b)·h/2 | base média vezes altura |

No paralelogramo, a altura não é o lado inclinado. Com lados a e b e ângulo θ entre eles, a área é a·b·sen θ.

> [!resolvido] Retângulo com perímetro e diagonal
> **Enunciado:** um pátio retangular tem perímetro de 34 m e diagonal de 13 m. Qual é a área?
>
> **Equações:** x + y = 17 e x² + y² = 169.
>
> **Truque:** (x + y)² = x² + y² + 2xy, logo 289 = 169 + 2xy e xy = 60.
>
> **Resposta:** 60 m² (os lados são 5 m e 12 m).

> [!resolvido] Losango
> **Enunciado:** um losango tem diagonais de 12 cm e 16 cm. Calcule a área e o perímetro.
>
> **Área:** 16 · 12/2 = 96 cm².
>
> **Lado:** as metades das diagonais, 6 e 8, são catetos: lado 10. **Perímetro:** 40 cm.

> [!resolvido] Trapézio isósceles
> **Enunciado:** um terreno tem forma de trapézio isósceles com bases de 20 m e 8 m e lados de 10 m. Qual é a área?
>
> **Projeção de cada lado na base maior:** (20 − 8)/2 = 6.
>
> **Altura:** √(100 − 36) = 8. **Área:** (20 + 8) · 8/2 = 112 m².

> [!resolvido] Revestimento
> **Enunciado:** quantas placas quadradas de 40 cm de lado cobrem um piso de 6 m por 4 m?
>
> **Áreas:** piso 24 m²; placa 0,4 · 0,4 = 0,16 m².
>
> **Quantidade:** 24/0,16 = 150 placas. Como 6 e 4 são múltiplos de 0,4, não há recortes.

> [!bizu] Metade no losango e no trapézio
> Losango usa as diagonais e divide por 2. Trapézio soma as bases e divide por 2.

> [!resolvido] Área florestal em trapézio
> **Enunciado:** uma reserva em forma de trapézio retângulo tem bases de 3 km e 5 km e altura de 2 km. Um incêndio atingiu um quarto dela. Que área foi atingida, em hectares?
>
> **Área total:** (5 + 3) · 2/2 = 8 km².
>
> **Atingida:** 2 km². Como 1 km² vale 100 ha, são 200 ha.

## Polígonos

**Polígono** é a figura plana fechada formada por segmentos que só se encontram nas extremidades. É **convexo** quando o segmento que liga dois pontos internos fica todo dentro dele. É **regular** quando tem todos os lados e todos os ângulos iguais.

Os nomes mais usados estão no quadro.

| Lados | Nome | Lados | Nome |
| --- | --- | --- | --- |
| 3 | triângulo | 7 | heptágono |
| 4 | quadrilátero | 8 | octógono |
| 5 | pentágono | 10 | decágono |
| 6 | hexágono | 12 | dodecágono |

Também existem o eneágono (9), o undecágono (11) e o icoságono (20).

### Soma dos ângulos

As diagonais que partem de um vértice dividem o polígono de n lados em n − 2 triângulos. Daí:

    soma dos internos = (n − 2)·180°
    soma dos externos = 360°

A soma dos externos não depende de n. No polígono regular, cada ângulo externo mede 360°/n e cada interno, 180° − 360°/n.

> [!resolvido] Achar o número de lados
> **Enunciado:** cada ângulo interno de um polígono regular mede 140°. Que polígono é?
>
> **Externo:** 180 − 140 = 40°. **Lados:** 360/40 = 9. É o eneágono.

> [!resolvido] Ângulo que falta
> **Enunciado:** quatro ângulos de um pentágono medem 100°, 110°, 120° e 95°. Quanto mede o quinto?
>
> **Soma:** (5 − 2) · 180 = 540°. **Quinto:** 540 − 425 = 115°.

> [!pegadinha] Regular ou não
> A fórmula do ângulo de cada vértice só vale no polígono regular. A soma (n − 2)·180° vale para qualquer polígono simples.

### Diagonais

Cada vértice liga-se a n − 3 vértices por diagonal, excluídos ele e os dois vizinhos. Como cada diagonal seria contada duas vezes:

    d = n·(n − 3)/2

Em polígonos regulares com n **par**, há n/2 diagonais que passam pelo centro; com n ímpar, nenhuma.

> [!resolvido] Diagonais
> **Enunciado:** quantos lados tem o polígono com 35 diagonais? Quantas diagonais tem o octógono?
>
> **Equação:** n(n − 3) = 70, satisfeita por n = 10 (10 · 7 = 70). É o decágono.
>
> **Octógono:** 8 · 5/2 = 20 diagonais, 4 delas pelo centro se for regular.

## Mapa da seção

O quadro resume as perguntas mais comuns.

| Pergunta | Ferramenta |
| --- | --- |
| propriedades das diagonais | classificar o quadrilátero |
| área | fórmula da figura, altura perpendicular |
| ângulos | (n − 2)·180° e 360° |
| diagonais | n(n − 3)/2 |

### Para fixar

- Os ângulos internos de um quadrilátero somam 360°.
- No paralelogramo, as diagonais se cortam ao meio.
- Retângulo tem diagonais iguais; losango, perpendiculares.
- A área do losango é metade do produto das diagonais.
- A base média do trapézio é a média das bases.
- Os ângulos externos de um polígono convexo somam 360°.
- O número de diagonais é n(n − 3)/2.
