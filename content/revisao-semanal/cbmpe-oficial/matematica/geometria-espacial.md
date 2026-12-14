---
tema: "matematica/geometria-espacial"
titulo: "Geometria espacial"
disciplina: "matematica"
paginas: 0.9
secoes: ["matematica/poliedros-prismas", "matematica/corpos-redondos", "matematica/inscricao-circunscricao-solidos", "matematica/piramides"]
---
```mapa
Geometria espacial
- Poliedros → 1
  - V − A + F = 2 !decorar
  - cubo: diagonal a√3
- Prismas e pirâmides → 1, 2
  - pirâmide = 1/3 do prisma !cai
  - semelhança: volume em k³ !pegadinha
- Corpos redondos → 3
  - cone = 1/3 do cilindro
  - esfera: 4πr² e 4πr³/3 !cai
- Inscrição → 4
  - esfera no cubo: 2R = a
  - esfera em volta do cubo: 2R = a√3
```

### Poliedros e prismas !cai !wide
**Euler** (poliedro convexo): `V − A + F = 2` (V vértices, A arestas, F faces); a soma dos lados de todas as faces é 2A. Há **cinco poliedros de Platão**: tetraedro, cubo, octaedro, dodecaedro e icosaedro. **Prisma** de base com n lados: 2n vértices, 3n arestas, n + 2 faces. Área total = perímetro da base·h + 2·base; volume `V = área da base·h` (h altura). **Paralelepípedo** a × b × c: área 2(ab + ac + bc), volume abc, diagonal √(a² + b² + c²). **Cubo** de aresta a: área 6a², volume a³, diagonal **a√3** (da face, a√2). 1 m³ = 1.000 L. Arestas multiplicadas por k: área por k², **volume por k³**.

### Pirâmides e Cavalieri !wide
**Cavalieri**: sólidos com seções de mesma área em todas as alturas têm o mesmo volume. **Pirâmide**: `V = área da base·h/3` (1/3 do prisma). Regular: **apótema lateral** g (altura de uma face lateral) com `g² = h² + m²` (m apótema da base: do centro ao meio de um lado; no quadrado de lado l, m = l/2); área lateral = semiperímetro da base·g. **Tronco**: `V = t·(B + b + √(B·b))/3` (t altura, B e b áreas das bases). **Semelhança** com razão k: comprimentos k, áreas k², volumes k³: cortando a pirâmide a meia altura, o topo tem 1/8 do volume. Tetraedro regular: área total a²√3.

### Cilindro, cone e esfera !wide
| Sólido | Área | Volume | Detalhe |
|---|---|---|---|
| cilindro | `2πr(r + h)` | `πr²h` | lateral planificada: retângulo 2πr × h |
| cone reto | `πr(r + g)` | `πr²h/3` | geratriz `g² = r² + h²`; setor da planificação de 360°·r/g |
| tronco de cone | `π(R + r)g` + bases | `πt(R² + Rr + r²)/3` | R e r raios das bases, t altura |
| esfera | `4πr²` | `4πr³/3` | seção a distância d do centro tem raio s: `r² = d² + s²` |

r raio, h altura, g geratriz (do vértice à borda da base). O cone tem 1/3 do volume do cilindro de mesma base e altura; cones semelhantes têm volumes na razão k³. Ex.: cone r = 3 cm, h = 4 cm: g = 5 cm, V = π·9·4/3 = 12π cm³.

### Inscrição e circunscrição de sólidos !wide
Esfera inscrita toca as faces; poliedro inscrito toca a esfera pelos vértices. **Cubo** de aresta a: esfera inscrita `2R = a`; circunscrita `2R = a√3`. **Cilindro na esfera**: a diagonal da seção do cilindro é o diâmetro, `(2R)² = (2r)² + h²`. **Cubo no cilindro**: a diagonal da face é o diâmetro da base. **Esfera no cone**: `R = r·H/(r + g)` (H altura do cone). **Esfera inscrita em poliedro**: `R = 3V/área total`. **Tetraedro regular** de altura H: raio inscrito H/4, circunscrito 3H/4. Esfera no cilindro equilátero (h = 2r) ocupa **2/3** do volume dele.

### Não confunda
- **Altura × apótema lateral**: volume usa a altura h; área lateral usa o apótema g.
- **Prisma × pirâmide**: base·h × base·h/3 (o mesmo vale para cilindro × cone).
- **Esfera inscrita × circunscrita no cubo**: diâmetro a × a√3.
- **Razão linear × de volume**: k × k³ (meia altura deixa 1/8 no topo).
