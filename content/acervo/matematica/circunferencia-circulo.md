---
id: "matematica/circunferencia-circulo"
titulo: "Circunferência e círculo"
objetivo: "Calcular comprimentos, arcos, áreas de círculos, setores e coroas e aplicar as relações de ângulos na circunferência."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "15-26"}]
edital: ["geral:2.10", "geral:2.3", "pcpe:15"]
prerequisitos: ["matematica/geometria-ponto-reta-angulos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.4 Polygons, Perimeter, and Circumference — https://openstax.org/books/contemporary-mathematics/pages/10-4-polygons-perimeter-and-circumference — consultado em 2026-11-25", "OpenStax, Contemporary Mathematics, 10.6 Area — https://openstax.org/books/contemporary-mathematics/pages/10-6-area — consultado em 2026-11-25"]
notas: "10 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Cobertura 0.55: os termos ausentes vistos são sobretudo de fala, enunciados de questões e símbolos colados da fonte. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Rodas, mangueiras enroladas, praças redondas e relógios levam à mesma figura. As provas pedem o comprimento de uma volta, a área de uma região circular ou um pedaço delas, quase sempre dentro de uma situação prática. O cálculo é curto, mas há armadilhas: trocar raio por diâmetro, usar grau numa fórmula feita para radiano e confundir comprimento com área.

> [!objetivos]
> - Distinguir circunferência de círculo e reconhecer raio, corda, diâmetro e arco.
> - Calcular comprimento da circunferência e de um arco.
> - Calcular áreas de círculo, setor, segmento circular e coroa.
> - Usar as posições de retas e os ângulos ligados à circunferência.

## Elementos da circunferência

**Circunferência** é o conjunto dos pontos de um plano que estão à mesma distância r de um ponto fixo, o **centro**. É só a linha. **Círculo**, ou disco, é a linha junto com toda a região interna. O comprimento se refere à circunferência; a área, ao círculo.

- **Raio (r):** segmento do centro a um ponto da circunferência.
- **Corda:** segmento que liga dois pontos da circunferência.
- **Diâmetro (d):** corda que passa pelo centro; é a maior das cordas e vale d = 2r.
- **Arco:** parte da circunferência entre dois pontos. Dois pontos determinam um arco menor e um maior.

O desenho abaixo identifica esses elementos.

```svg Raio, diâmetro, corda e arco de uma circunferência
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
  <circle cx="200" cy="130" r="100" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
  <circle cx="200" cy="130" r="4" fill="#0e1b2e"/>
  <line x1="100" y1="130" x2="300" y2="130" stroke="#2563eb" stroke-width="3" fill="none"/>
  <line x1="200" y1="130" x2="250" y2="43" stroke="#d4301f" stroke-width="3" fill="none"/>
  <line x1="130" y1="201" x2="271" y2="201" stroke="#059669" stroke-width="3" fill="none"/>
  <path d="M 250 43 A 100 100 0 0 1 300 130" fill="none" stroke="#e9a90c" stroke-width="6"/>
  <text x="330" y="60" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">arco (dourado)</text>
  <text x="330" y="100" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">raio r</text>
  <text x="330" y="135" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#2563eb">diâmetro 2r</text>
  <text x="330" y="205" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#059669">corda</text>
  <text x="183" y="152" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">O</text>
</svg>
```

## Comprimento da circunferência e do arco

A razão entre o comprimento de qualquer circunferência e o seu diâmetro é sempre a mesma: o número **π** (pi), aproximadamente 3,14. Daí:

    C = 2·π·r = π·d

Use o valor de π que a questão indicar (3, 3,1 ou 3,14). Se ela não indicar nada, deixe π na resposta.

Uma roda que gira sem escorregar avança um comprimento C a cada volta. Assim, o número de voltas é a distância percorrida dividida por C.

> [!resolvido] Voltas de uma roda
> **Enunciado:** a roda de uma viatura tem 60 cm de diâmetro. Quantas voltas completas ela dá em 942 m? Use π = 3,14.
>
> **Comprimento:** C = 3,14 · 0,60 = 1,884 m.
>
> **Voltas:** 942 / 1,884 = 500.
>
> **Resposta:** 500 voltas. Repare na conversão de centímetros para metros antes de dividir.

### Comprimento de arco

O arco é proporcional ao **ângulo central** α que o determina, aquele com vértice no centro. A volta inteira (360°) corresponde a 2πr.

    ℓ = 2·π·r·α/360   (α em graus)
    ℓ = α·r           (α em radianos)

A segunda forma traduz a definição de radiano: um ângulo de 1 rad determina um arco igual ao raio.

> [!resolvido] Arco e raio
> **Enunciado:** um jato d'água varre um arco de 120° num círculo de raio 15 m. Qual é o comprimento do arco? Use π = 3.
>
> **Cálculo:** 120/360 = 1/3 da volta. A volta mede 2 · 3 · 15 = 90 m.
>
> **Resposta:** 90/3 = 30 m. O perímetro da região varrida, porém, soma os dois raios: 30 + 15 + 15 = 60 m.

> [!pegadinha] Arco não é perímetro do setor
> O contorno de um setor tem três partes: o arco e dois raios. Para cercar a região, some as três.

## Áreas de regiões circulares

A área do círculo é:

    A = π·r²

Dobrar o raio dobra o comprimento, mas **quadruplica** a área, porque o raio aparece ao quadrado. Se o diâmetro de um reservatório circular passa de 2 m para 6 m, a base fica 9 vezes maior.

> [!resolvido] Área a partir do diâmetro
> **Enunciado:** uma lona de proteção circular tem 8 m de diâmetro. Qual é a área? Use π = 3,14.
>
> **Raio:** r = 4 m. **Área:** 3,14 · 16 = 50,24 m².
>
> **Resposta:** 50,24 m². Quem usa o diâmetro no lugar do raio obtém 200,96 m², quatro vezes mais.

### Setor circular

**Setor** é a fatia limitada por dois raios e um arco. Sua área é a fração α/360 da área do círculo:

    A = π·r²·α/360   (graus)
    A = α·r²/2       (radianos)
    A = ℓ·r/2        (conhecido o arco)

Dividir o disco em n fatias iguais dá ângulo central 360°/n. Com 9 fatias, cada uma tem 40°.

> [!resolvido] Setor de um hidrante giratório
> **Enunciado:** um aspersor alcança 10 m e gira 72°. Que área ele molha? Use π = 3,14.
>
> **Fração:** 72/360 = 1/5. **Área:** (3,14 · 100)/5 = 62,8 m².

Os setores lembram fatias de pizza: a borda de cada fatia é o arco, e os cortes são os raios. Imagine uma praça redonda dividida em setores iguais para brinquedos, bancos e árvores. Para saber quanto de piso cada parte recebe, calcule a área do setor; para saber quanto de borda ela ocupa, calcule o arco. A praça com 100 m de diâmetro, dividida em quatro setores, dá a cada um 3,14 · 50²/4 = 1.962,5 m² e um arco externo de 3,14 · 100/4 = 78,5 m. Se o enunciado pedir a área em outra unidade, converta o raio antes de elevar ao quadrado.

Para achar o ângulo a partir da área, compare as frações: um setor com 3/4 da área do círculo tem 3/4 de 360°, isto é, 270°.

### Segmento circular

**Segmento circular** é a região entre uma corda e o arco que ela determina. Calcule o setor e subtraia o triângulo formado pelos dois raios e pela corda.

> [!resolvido] Segmento de 90°
> **Enunciado:** num círculo de raio 6 cm, uma corda determina um ângulo central de 90°. Qual é a área do menor segmento? Use π = 3,14.
>
> **Setor:** um quarto do círculo: 3,14 · 36/4 = 28,26 cm².
>
> **Triângulo retângulo de catetos 6 e 6:** 18 cm².
>
> **Resposta:** 28,26 − 18 = 10,26 cm².

### Coroa circular

A **coroa** é a região entre dois círculos de mesmo centro, com raios R (maior) e r (menor):

    A = π·(R² − r²)

> [!resolvido] Passeio em volta de uma fonte
> **Enunciado:** uma fonte circular de 4 m de raio é cercada por um passeio de 1 m de largura. Qual é a área do passeio? Use π = 3.
>
> **Raios:** r = 4 e R = 4 + 1 = 5.
>
> **Área:** 3 · (25 − 16) = 27 m².

> [!pegadinha] Diferença de quadrados
> π(R² − r²) não é π(R − r)². No exemplo do passeio, a conta errada daria 3 m².

Em figuras combinadas, decomponha: some as partes cheias e subtraia os recortes. Um quadrado de lado 10 com um círculo encostado nos quatro lados deixa, nos cantos, a área 100 − 25π, pois o raio é 5.

## Retas e ângulos na circunferência

Uma reta pode ser **exterior** (nenhum ponto comum, distância ao centro maior que r), **tangente** (um ponto, distância igual a r) ou **secante** (dois pontos, distância menor que r).

A tangente é **perpendicular ao raio** no ponto de contato. De um ponto externo P saem duas tangentes de **mesmo comprimento**. Já o raio perpendicular a uma corda passa pelo **ponto médio** dela. Com isso, o triângulo formado pelo raio, pela metade da corda e pela distância ao centro é retângulo: uma corda de 16 cm num círculo de raio 10 cm fica a 6 cm do centro, pois 6² + 8² = 10².

### Ângulo central e ângulo inscrito

O **ângulo central** tem a mesma medida angular do arco que enxerga. O **ângulo inscrito**, com vértice na circunferência e lados em cordas, mede **a metade** do arco, ou metade do ângulo central correspondente.

Duas consequências caem muito:

- Ângulos inscritos que enxergam o mesmo arco são iguais.
- Todo ângulo inscrito que enxerga um diâmetro é reto, porque o arco é de 180°.

> [!resolvido] Ângulo inscrito
> **Enunciado:** A, B e C estão numa circunferência de centro O. O ângulo central AOB mede 104°, e C está no arco maior. Quanto mede o ângulo ACB?
>
> **Regra:** o inscrito é metade do central do mesmo arco: 104/2 = 52°.
>
> **Atenção:** se C estivesse no arco menor, ele enxergaria o outro arco, de 256°, e mediria 128°.

### Relações entre cordas

Se duas cordas se cruzam num ponto interno P, os produtos das partes são iguais: PA · PB = PC · PD. Se uma corda é dividida em 3 e 8 e a outra tem uma parte de 4, a segunda parte é 6, pois 3 · 8 = 4 · 6.

Para um ponto externo P, com tangente de comprimento t e uma secante que corta o círculo em A e depois em B, vale t² = PA · PB. Com PA = 4 e PB = 9, a tangente mede 6.

> [!bizu] Linha e região
> Comprimento usa r uma vez (2πr) e sai em metros. Área usa r duas vezes (πr²) e sai em metros quadrados.

## Mapa da seção

A tabela junta as fórmulas e o que cada uma mede.

| Grandeza | Fórmula |
| --- | --- |
| Circunferência | 2πr |
| Arco | 2πr·α/360 ou α·r |
| Círculo | πr² |
| Setor | πr²·α/360 ou ℓr/2 |
| Segmento | setor menos triângulo |
| Coroa | π(R² − r²) |
| Ângulo inscrito | metade do arco |

### Para fixar

- Circunferência é a linha; círculo inclui o interior.
- O diâmetro é a maior corda e mede 2r.
- Uma volta de roda percorre 2πr.
- Dobrar o raio quadruplica a área do círculo.
- O contorno do setor soma o arco e dois raios.
- A tangente é perpendicular ao raio no ponto de contato.
- O ângulo inscrito vale metade do central do mesmo arco.
- Todo ângulo inscrito sobre um diâmetro é reto.
