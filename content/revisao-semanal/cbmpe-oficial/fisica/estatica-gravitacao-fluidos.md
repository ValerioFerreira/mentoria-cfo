---
tema: "fisica/estatica-gravitacao-fluidos"
titulo: "Estática, gravitação e hidrostática"
disciplina: "fisica"
paginas: 1.9
secoes: ["fisica/gravitacao-universal-leis-kepler-dinamica-orbital", "fisica/estatica-corpo-extenso-torque-estabilidade", "fisica/estatica-ponto-material-associacao-roldanas", "fisica/teorema-pascal-principio-arquimedes", "fisica/pressao-densidade-teorema-stevin"]
---
```mapa
Estática, gravitação e fluidos
- Gravitação → 1
  - Kepler: elipse, áreas, T²/R³ !decorar
  - F cai com o quadrado da distância !cai
  - escape = √2 × orbital rasante
- Ponto material e polias → 2
  - ΣFx = 0 e ΣFy = 0
  - n conta só as polias móveis !pegadinha
- Corpo extenso → 3
  - ΣF = 0 e ΣM = 0 !cai
  - polo sobre a força desconhecida
  - estabilidade pela altura do CG
- Pressão e Stevin → 4
  - p = p₀ + d·g·h !cai
  - 10 m de água ≈ 1 atm
  - não depende do formato !pegadinha
- Pascal e Arquimedes → 5
  - prensa iguala pressão, não força
  - E = d_líq·V_desl·g !cai
```

### Gravitação universal e leis de Kepler !cai !wide
**Leis de Kepler**: 1ª, as órbitas são **elipses** com o Sol em um dos focos; 2ª, o raio Sol–planeta varre **áreas iguais em tempos iguais**, por isso a velocidade é **máxima no periélio** (mais perto) e **mínima no afélio** (mais longe); 3ª, `T²/R³ = constante` para todos os planetas do mesmo astro (T: período; R: raio médio da órbita).

| Fórmula | Variáveis (SI) | Quando usar e exemplo |
|---|---|---|
| `F = G·M·m/r²` | G ≈ 6,67·10⁻¹¹ N·m²/kg²; M, m em kg; r: distância entre os centros (m) | atração entre massas; dobrar r divide F por 4 |
| `g = G·M/(R + h)²` | R: raio do planeta; h: altitude | gravidade cai com a altitude: em h = R, g fica 1/4 (≈ 2,5 m/s²) |
| `v_orb = √(G·M/r)` | r = R + h | satélite em órbita circular; não depende da massa do satélite; órbita **rasante** (junto à superfície, r ≈ R) na Terra ≈ 8 km/s |
| `Ep = −G·M·m/r` | energia potencial gravitacional, nula no infinito (J) | negativa: o sistema está ligado; na órbita circular, `E_m = E_c + Ep = −G·M·m/(2r)`, constante |
| `v_esc = √(2·g·R) = √2·v_orb rasante` | velocidade mínima para não voltar (E_m inicial = 0) | na Terra ≈ 11,2 km/s, independente da massa e do ângulo |

Em órbita a gravidade **não é zero** (g = G·M/(R + h)² é ela que faz a curva): o astronauta flutua porque ele e a nave caem juntos o tempo todo, em queda livre contínua. Satélite **geoestacionário**: período de 24 h, sobre o equador, girando no sentido da Terra (parece parado no céu). Massa não muda de lugar; peso (`P = m·g`) muda: na Lua, cerca de 1/6.

### Equilíbrio do ponto material e polias
O ponto material está em equilíbrio quando `ΣF = 0`, o que exige **ΣFx = 0 e ΣFy = 0** separadamente (decomponha cada força com seno e cosseno). Três forças em equilíbrio formam um **triângulo fechado**. Exemplo: luminária de 100 N presa por dois fios simétricos a 30° da horizontal: 2·T·sen 30° = 100 → T = 100 N. **Polia fixa** só muda direção e sentido: `F = P`. Cada **polia móvel** ideal divide a força por 2; na talha com n polias móveis, `F = P/2ⁿ` (n conta **só as móveis**). O ganho de força custa corda: para erguer a carga h, puxa-se `d = 2ⁿ·h`. Com 800 N e 3 móveis, F = 100 N e, para subir 1 m, puxam-se 8 m.

### Corpo extenso: torque e estabilidade
**Torque** (momento) `M = F·d·sen θ` (F em N; d: distância do polo ao ponto de aplicação, m; θ: ângulo entre força e braço), em **N·m**; anti-horário positivo por convenção. É máximo com a força perpendicular ao braço e nulo se a linha de ação passa pelo polo. **Equilíbrio do corpo extenso**: `ΣF = 0` **e** `ΣM = 0`. Ponha o polo sobre o ponto com força desconhecida (articulação, apoio) para eliminá-la da equação. Gangorra: 60 kg a 1,5 m equilibram 90 kg a 1 m (60·1,5 = 90·1). **Binário**: duas forças iguais, opostas e paralelas, separadas por d: resultante nula, torque `F·d` igual para qualquer polo (gira sem transladar). Três forças não paralelas em equilíbrio têm linhas de ação que **concorrem num ponto**. **Estabilidade**: estável se um pequeno deslocamento **eleva** o centro de gravidade (CG) e ele volta; instável se **rebaixa** o CG; indiferente se a altura não muda. O corpo apoiado não tomba enquanto a vertical do CG cai dentro da base de apoio; CG baixo e base larga dão estabilidade (joão-bobo).

### Pressão, densidade e Stevin !cai !wide
| Fórmula | Variáveis (SI) | Quando usar e exemplo |
|---|---|---|
| `d = m/V` | d em kg/m³; água ≈ 1000 kg/m³ = 1 g/cm³ | converta g/cm³ × 1000 e cm² × 10⁻⁴ antes de calcular |
| `p = F/A` | F: força perpendicular (N); A em m²; pascal: 1 Pa = 1 N/m² | mesma força em área menor dá pressão maior |
| `Δp = d·g·Δh` (Stevin) | Δh: diferença de profundidade (m) | 30 m de água: 1000·10·30 = 3·10⁵ Pa ≈ 3 atm |
| `p = p₀ + d·g·h` | p₀: pressão atmosférica ≈ 1 atm (atmosfera) = 76 cmHg = 760 mmHg ≈ 1,0·10⁵ Pa | **absoluta**; a manométrica (efetiva, relativa) é só `d·g·h`. A 30 m, absoluta = 4 atm |
| `d₁·h₁ = d₂·h₂` | alturas medidas a partir da superfície de separação | tubo em U com líquidos que não se misturam: 8 cm de água equilibram 10 cm de óleo (800 kg/m³) |

Cada 10 m de água somam cerca de 1 atm. Pontos do mesmo líquido no mesmo nível têm a mesma pressão (vasos comunicantes com um líquido: mesmo nível). A pressão no fundo depende só da **altura** do líquido, não do formato nem da quantidade; a força no fundo (`p·A`) é que muda com a área.

### Pascal e Arquimedes
**Pascal**: o acréscimo de pressão num fluido incompressível se transmite integralmente a todos os pontos. **Prensa hidráulica**: `F₁/A₁ = F₂/A₂` (iguala a **pressão**, não a força); êmbolos de 10 cm² e 200 cm² transformam 50 N em 1000 N. Ela **não multiplica trabalho**: se o êmbolo menor desce 20 cm, o maior sobe 1 cm (`A₁·d₁ = A₂·d₂`). **Empuxo** (Arquimedes): força vertical, para cima, igual ao **peso do fluido deslocado**, `E = d_líq·V_desl·g` (d_líq: densidade do líquido; V_desl: volume submerso, m³). Não depende da profundidade nem do material do corpo. Exemplo: 2 L (2·10⁻³ m³) submersos em água: E = 1000·2·10⁻³·10 = 20 N. **Peso aparente** do corpo submerso preso a um dinamômetro: `P − E` (50 N no ar → 30 N na água). Corpo menos denso que o líquido **flutua**, com `E = P` e **fração submersa** `d_corpo/d_líq` (madeira de 600 kg/m³ fica 60% submersa); na água salgada, mais densa, submerge menos. Se o corpo afunda, E < P.

> [!foco] Comece pelo volume deslocado
> Em empuxo, pergunte primeiro qual volume de líquido o corpo desloca: submerso, é o volume do corpo; flutuando, só a parte submersa, e então E = P. Em estática, pergunte se o corpo pode girar: se pode, além de ΣF = 0, exija ΣM = 0.

### Não confunda
- **Polia fixa × móvel**: a fixa só muda a direção (F = P); cada móvel divide a força por 2, e só elas entram em 2ⁿ.
- **Ponto material × corpo extenso**: o ponto exige só ΣF = 0; o corpo extenso exige ΣF = 0 e ΣM = 0.
- **Pressão absoluta × manométrica**: absoluta soma a atmosférica (p₀ + d·g·h); manométrica é só d·g·h.
- **Pressão × força no fundo**: a pressão depende só da altura; a força depende também da área.
- **Prensa: força × trabalho**: a força se multiplica na razão das áreas; o trabalho é o mesmo, porque o deslocamento diminui na mesma razão.
- **Empuxo × peso do corpo**: empuxo é o peso do fluido deslocado; só se iguala ao peso do corpo quando ele flutua em equilíbrio.
- **Periélio × afélio**: no periélio, mais perto do Sol, a velocidade é máxima; no afélio, mínima.
- **Velocidade orbital × de escape**: orbital mantém o satélite girando (√(GM/r)); escape o livra do planeta (√2 vezes a orbital rasante).
