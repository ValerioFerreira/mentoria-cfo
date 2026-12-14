---
tema: "matematica/geometria-plana"
titulo: "Geometria plana"
disciplina: "matematica"
paginas: 1.4
secoes: ["matematica/geometria-ponto-reta-angulos", "matematica/simetrias", "matematica/quadrilateros-poligonos", "matematica/circunferencia-circulo", "matematica/triangulos-congruencia-semelhanca", "matematica/pontos-notaveis-triangulo", "matematica/inscricao-circunscricao-poligonos", "matematica/tales-area-triangulo", "matematica/triangulo-retangulo-pitagoras"]
---
```mapa
Geometria plana
- Retas e ângulos → 1
  - paralelas: alternos iguais, colaterais 180° !cai
  - relógio: horas 0,5° por minuto
- Simetrias → 2
  - n lados: n eixos, giro 360°/n
  - paralelogramo: centro, sem eixo !pegadinha
- Triângulos → 3, 4, 5
  - semelhança: lados k, áreas k² !cai
  - baricentro divide 2:1
- Polígonos e círculo → 6, 7
  - diagonais n(n − 3)/2 !decorar
  - inscrito vale metade do central
- Inscrição → 8
  - hexágono: lado = raio !cai
  - quadrado inscrito: diagonal = diâmetro
```

### Retas e ângulos !cai
Retas sem ponto comum: **paralelas** (no mesmo plano) ou **reversas** (em planos diferentes). Três pontos não colineares determinam um único plano. Reta perpendicular a duas concorrentes de um plano é perpendicular a ele. **180° = π rad** (1 rad ≈ 57,3°); 1° = 60′ e 1′ = 60″. **Complementares** somam 90°, **suplementares** 180°, **replementares** 360°; opostos pelo vértice são iguais. Transversal cortando **paralelas**: alternos e correspondentes iguais, **colaterais somam 180°**. **Relógio**: ângulo = │(30H + 0,5M) − 6M│ (H horas, M minutos; o ponteiro das horas anda 0,5° por minuto): 3 h 20 min → │100 − 120│ = 20°.

### Simetrias
**Eixo** (reflexão): dobrando no eixo, as metades coincidem; ponto e imagem equidistam do eixo. **Centro**: girando 180°, coincide. **Rotacional**: coincide num giro menor que 360°. Polígono regular de n lados tem **n eixos** e giro de **360°/n**; só tem centro com n par. Paralelogramo comum: centro e nenhum eixo; losango: eixos nas diagonais; retângulo: eixos pelos pontos médios dos lados. Função par tem eixo y; ímpar, centro na origem. Cubo: 9 planos de simetria.

### Triângulos: soma, congruência e semelhança !cai
Existência: o maior lado é menor que a soma dos outros dois. Internos somam **180°**, externos **360°**; o **externo** é a soma dos dois internos não adjacentes. **Congruentes** (mesma forma e tamanho, razão k = 1): LLL, LAL, ALA ou LAAo (L lado, A ângulo, Ao ângulo oposto). **Semelhantes** (mesma forma): basta **dois ângulos iguais**; paralela a um lado forma triângulo semelhante; lados na razão k, **áreas em k²** (lados dobram, área quadruplica). **Base média** (liga pontos médios de dois lados) mede metade do terceiro.

### Pontos notáveis
**Mediana** liga o vértice ao ponto médio do lado oposto; **bissetriz** divide o ângulo ao meio; **mediatriz** é a perpendicular ao lado pelo seu ponto médio; **altura** é a perpendicular do vértice ao lado oposto. **Baricentro** (medianas; centro de gravidade): divide cada mediana em 2 : 1 a partir do vértice, sempre interno. **Incentro** (bissetrizes): equidista dos lados, centro da circunferência inscrita; área = p·r (p semiperímetro, r raio inscrito). **Circuncentro** (mediatrizes): equidista dos vértices, centro da circunscrita; no triângulo retângulo, ponto médio da hipotenusa. **Ortocentro** (alturas): no retângulo, vértice do ângulo reto. No equilátero os quatro coincidem; R = 2r.

### Tales, Pitágoras e áreas de triângulo !cai !wide
**Tales**: paralelas cortadas por transversais dão segmentos proporcionais (compare sempre na mesma ordem: a/b = c/d). **Bissetriz interna** divide o lado oposto na razão dos lados vizinhos. **Pitágoras** (triângulo retângulo, hipotenusa a, catetos b e c): `a² = b² + c²`; ternos 3-4-5 e 5-12-13. Relações métricas (h altura relativa à hipotenusa, m e n projeções dos catetos): `b·c = a·h` e `h² = m·n`; a mediana da hipotenusa mede a/2. Razões: sen = oposto/hipotenusa, cos = adjacente/hipotenusa, tg = oposto/adjacente. Sem ângulo reto: **lei dos senos** (com um lado e o ângulo oposto) e **lei dos cossenos**, `a² = b² + c² − 2bc·cos A`, que generaliza Pitágoras. **Áreas**: `b·h/2` (altura relativa à base); equilátero `L²√3/4`; **Heron** `√[p(p − a)(p − b)(p − c)]`, p semiperímetro (3-4-5: √(6·3·2·1) = 6). A mediana divide o triângulo em duas áreas iguais.

### Polígonos e quadriláteros
Soma dos internos `(n − 2)·180°` (quadrilátero 360°); externos de convexo somam **360°**; **diagonais** `n(n − 3)/2` (hexágono: 9). Paralelogramo: diagonais se cortam ao meio; retângulo: diagonais iguais; losango: perpendiculares. Áreas: retângulo b·h; paralelogramo b·h (altura perpendicular); **losango D·d/2**; **trapézio (B + b)·h/2**; base média do trapézio = (B + b)/2.

### Circunferência e círculo
**Circunferência** é a linha; **círculo** inclui o interior. Diâmetro (2r) é a maior corda. Comprimento `2πr` (uma volta de roda); arco `2πr·α/360°` ou `α·r` (α em rad). Área `πr²` (dobrar o raio quadruplica); **setor** `πr²·α/360°` ou `ℓ·r/2` (ℓ arco), contorno = arco + 2 raios; **segmento** = setor − triângulo; **coroa** `π(R² − r²)`. Tangente ⊥ raio no ponto de contato. **Ângulo inscrito** = metade do central do mesmo arco; sobre um diâmetro, é reto.

### Inscrição e circunscrição !wide
**Inscrito**: vértices na circunferência; **circunscrito**: lados tangentes a ela. Quadrado inscrito: diagonal = diâmetro, área 2R²; quadrado circunscrito: lado = diâmetro, área 4r². **Hexágono regular inscrito: lado = raio**. Equilátero inscrito: lado R√3, com R = 2r. Polígono regular: área = semiperímetro × **apótema** (distância do centro ao lado). Quadrilátero **inscritível**: ângulos opostos somam 180°; **circunscritível**: somas dos lados opostos iguais.

### Não confunda
- **Paralelas × reversas**: ambas sem ponto comum; paralelas no mesmo plano, reversas não.
- **Congruência × semelhança**: congruência exige k = 1; semelhança basta dois ângulos iguais.
- **Razão dos lados × das áreas**: k × k².
- **Inscrito × central**: o inscrito vale metade do central do mesmo arco.
- **Incentro × circuncentro**: bissetrizes, equidista dos lados × mediatrizes, equidista dos vértices.
