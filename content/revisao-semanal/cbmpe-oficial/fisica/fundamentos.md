---
tema: "fisica/fundamentos"
titulo: "Grandezas, unidades e vetores"
disciplina: "fisica"
paginas: 1.15
secoes: ["fisica/grandezas-fisicas-dimensoes-unidades", "fisica/estudo-vetores"]
---
```mapa
Grandezas e vetores
- Sistema Internacional → 1
  - 7 grandezas de base !decorar
  - área ao quadrado, volume ao cubo !pegadinha
- Notação e medida → 2
  - mantissa (fator antes de 10ʸ) entre 1 e 10
  - ordem de grandeza: corte em 3,16 !cai
- Dimensões → 3
  - [F] = M·L·T⁻²
  - termos somados têm a mesma dimensão
- Vetores → 4, 5
  - módulo, direção e sentido
  - R² = A² + B² + 2AB·cos θ !cai
  - Fx = F·cos θ e Fy = F·sen θ
```

### SI: grandezas, unidades e prefixos !cai
**Grandeza física** é atributo mensurável. O **Sistema Internacional (SI)** tem **sete grandezas de base**: comprimento (metro, m), massa (quilograma, kg, a única com prefixo), tempo (segundo, s), corrente (ampere, A), temperatura (kelvin, K), quantidade de substância (mol) e intensidade luminosa (candela, cd). As demais são **derivadas**: newton (1 N = 1 kg·m/s²), pascal (1 Pa = 1 N/m²), joule (1 J = 1 N·m), watt (1 W = 1 J/s), coulomb (1 C = 1 A·s). Prefixos: G = 10⁹, M = 10⁶, k = 10³, h = 10², da = 10, d = 10⁻¹, c = 10⁻², m = 10⁻³, μ = 10⁻⁶, n = 10⁻⁹. Na **área** o fator vai ao quadrado e no **volume** ao cubo: 1 cm² = 10⁻⁴ m², 1 cm³ = 10⁻⁶ m³; 1 L = 1 dm³ = 10⁻³ m³.

### Notação, significativos e ordem de grandeza
**Notação científica**: `N = x·10ʸ`, em que x, a **mantissa**, é o fator que multiplica a potência de 10 e fica entre 1 e 10 (1 ≤ x < 10), e y é inteiro (0,000028 s = 2,8·10⁻⁵ s). **Algarismos significativos**: os dígitos certos do instrumento **mais um duvidoso**; zero à esquerda não conta (0,0052 tem 2), zero entre dígitos ou final após a vírgula conta (4,080 tem 4). Soma e subtração: resultado com as casas decimais da parcela menos precisa; produto e divisão: com os significativos do fator mais pobre (15,48 × 0,2 → 3). **Ordem de grandeza**: compare a mantissa com **√10 ≈ 3,16**, não com 5: x < 3,16 dá 10ʸ; x ≥ 3,16 dá 10ʸ⁺¹ (2,8·10⁸ → 10⁸; 4·10³ → 10⁴).

### Análise dimensional
Dimensões de base da mecânica: [L], [M], [T]; toda grandeza tem `[G] = Mᵃ·Lᵇ·Tᶜ`. Velocidade L·T⁻¹, aceleração L·T⁻², força M·L·T⁻², energia M·L²·T⁻², pressão M·L⁻¹·T⁻², potência M·L²·T⁻³. **Homogeneidade**: os termos somados e os dois lados de uma equação válida têm a mesma dimensão; números e senos são adimensionais. Serve para achar a unidade de uma constante ou derrubar uma fórmula.

### Vetores: soma e diferença !cai !wide
**Escalar** basta com módulo e unidade (massa, tempo, temperatura, energia, pressão); **vetorial** exige **módulo, direção e sentido** (deslocamento, velocidade, força, impulso). Vetores **iguais** têm os três iguais; mesmo módulo e direção com sentido contrário são **opostos**. **Paralelogramo**: origens juntas, resultante é a diagonal. **Polígono**: ponta de um na origem do seguinte, resultante da origem do primeiro à ponta do último; polígono **fechado** em sequência dá resultante nula.

| Fórmula | Quando usar |
|---|---|
| `R² = A² + B² + 2·A·B·cos θ` (A, B: módulos; θ: ângulo entre eles) | módulo da soma; fica entre │A − B│ (θ = 180°) e A + B (θ = 0°) |
| `R² = A² + B²` | perpendiculares: 300 N e 400 N dão 500 N |
| `D² = A² + B² − 2·A·B·cos θ` | diferença D = A + (−B); 20 m/s norte → 20 m/s leste: │Δv│ = 20√2 m/s |

Dois vetores de mesmo módulo a 120° (cos = −0,5) têm resultante igual a esse módulo.

### Decomposição e produto por escalar
Com θ medido a partir do eixo x: `Fx = F·cos θ`, `Fy = F·sen θ` e `F² = Fx² + Fy²`; o eixo que encosta no ângulo leva cosseno. Exemplo: 200 N a 60° dão Fx = 100 N e Fy ≈ 173 N. No plano inclinado, o peso vira `P·sen θ` ao longo da rampa e `P·cos θ` contra ela. Multiplicar por k: módulo │k│ vezes, **direção igual**, sentido invertido se k < 0.

### Não confunda
- **Ordem de grandeza × arredondamento**: a ordem usa o corte 3,16; o arredondamento usa 5.
- **Escalar × vetorial**: energia e pressão são escalares; força e impulso são vetoriais.
- **Soma × diferença**: na soma o termo cruzado é +2AB·cos θ; na diferença, −2AB·cos θ.
- **Conversão linear × área × volume**: 1 cm = 10⁻² m, 1 cm² = 10⁻⁴ m², 1 cm³ = 10⁻⁶ m³.
