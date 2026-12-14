---
tema: "matematica/geometria-analitica"
titulo: "Geometria analítica"
disciplina: "matematica"
paginas: 1.15
secoes: ["matematica/geometria-analitica-ponto-reta", "matematica/geometria-analitica-circunferencia"]
---
```mapa
Geometria analítica
- Ponto → 1
  - distância: Pitágoras nos eixos !cai
  - ponto médio e baricentro: médias
- Alinhamento e área → 2
  - determinante nulo: colineares
  - área = │D│/2
- Reta → 3, 4
  - m = Δy/Δx; geral: m = −a/b !cai
  - perpendiculares: m·m′ = −1 !pegadinha
- Distância ponto-reta → 4
  - exige a equação geral
  - tangente: distância = raio
- Circunferência → 5, 6
  - centro (−D/2, −E/2) !cai
  - r² positivo, senão não é circunferência !pegadinha
```

### Distância, ponto médio e baricentro
Ponto P(x, y): x abscissa, y ordenada. **Distância** entre A(x₁, y₁) e B(x₂, y₂), pelo teorema de Pitágoras: `d = √[(x₂ − x₁)² + (y₂ − y₁)²]`. **Ponto médio**: `M = ((x₁ + x₂)/2, (y₁ + y₂)/2)`. **Baricentro** do triângulo: média dos três vértices, `G = ((x₁ + x₂ + x₃)/3, (y₁ + y₂ + y₃)/3)`. Ex.: A(1, 2) e B(4, 6): d = √(9 + 16) = 5; M = (2,5; 4).

### Alinhamento e área
Com as linhas (x₁, y₁, 1), (x₂, y₂, 1), (x₃, y₃, 1), Sarrus dá `D = x₁y₂ + x₂y₃ + x₃y₁ − x₃y₂ − x₁y₃ − x₂y₁`. **D = 0**: os três pontos são **colineares** (alinhados). D ≠ 0: formam triângulo de área `│D│/2`. Ex.: (0, 0), (4, 0) e (0, 3): D = 0 + 12 + 0 − 0 − 0 − 0 = 12, área 6.

### Equações da reta !cai !wide
**Coeficiente angular** (inclinação) `m = Δy/Δx = (y₂ − y₁)/(x₂ − x₁) = tg θ` (θ ângulo com o eixo x). **Reduzida**: `y = mx + n` (n corte no eixo y). **Por um ponto e a inclinação**: `y − y₀ = m(x − x₀)`. **Geral**: `ax + by + c = 0`, com `m = −a/b` (b ≠ 0); reta vertical x = k não tem m. Ex.: por (1, 2) com m = 3: y − 2 = 3(x − 1), ou y = 3x − 1, ou 3x − y − 1 = 0. **Posições**: **paralelas** têm m iguais e cortes diferentes (coincidentes: m e n iguais); **concorrentes**, m diferentes (o ponto comum sai do sistema das duas equações); **perpendiculares**, `m·m′ = −1` ou, na forma geral, `a·a′ + b·b′ = 0`. Ex.: perpendicular a y = 2x + 1 tem m = −1/2.

### Distância de ponto a reta !cai
Escreva a reta na forma **geral** ax + by + c = 0 e use `d = │a·x₀ + b·y₀ + c│/√(a² + b²)` (P(x₀, y₀) o ponto). Ex.: de (1, 1) à reta 3x + 4y − 2 = 0: │3 + 4 − 2│/5 = 1. Serve para altura de triângulo, distância entre paralelas e tangência.

### Equações da circunferência !wide
**Reduzida**: `(x − a)² + (y − b)² = r²`, centro C(a, b) e raio r; o lado direito é **r²** (para r = 3, escreve-se 9). **Geral**: `x² + y² + Dx + Ey + F = 0`: é circunferência só se os coeficientes de x² e y² forem **iguais** (divida por eles se não forem 1) e **não houver termo xy**; então o centro é `(−D/2, −E/2)` e `r² = D²/4 + E²/4 − F`, que precisa ser **positivo** (r² = 0 é um ponto; r² < 0, nenhum ponto). Ex.: x² + y² − 4x + 6y − 3 = 0: centro (2, −3), r² = 4 + 9 + 3 = 16, r = 4. Completar quadrados dá o mesmo: (x − 2)² + (y + 3)² = 16.

### Posições relativas
Compare **distâncias com o raio**. **Ponto**: distância ao centro menor que r, interior; igual, sobre a circunferência; maior, exterior. **Reta**: distância do centro à reta menor que r, **secante** (dois pontos); igual, **tangente** (um ponto; a tangente é perpendicular ao raio no ponto de contato); maior, **exterior**. **Duas circunferências** (d distância entre centros, R e r raios): **secantes** se R − r < d < R + r; tangentes externas se d = R + r; internas se d = R − r; separadas se d > R + r; uma dentro da outra se d < R − r (concêntricas com d = 0).

> [!foco] Desenhe os pontos
> Um esboço rápido no plano mostra sinal, quadrante e ordem de grandeza da resposta; com ele, a maioria das alternativas cai antes da conta.

### Não confunda
- **Paralelas × perpendiculares**: m iguais × produto dos m igual a −1.
- **Paralelas × coincidentes**: as duas têm o mesmo m; coincidentes têm também o mesmo corte n.
- **r × r²**: na equação reduzida, o lado direito é r²; o raio é a raiz dele.
- **Centro na reduzida × na geral**: (a, b) com sinais trocados no parêntese × (−D/2, −E/2).
- **Secante × tangente × exterior**: distância ao centro menor, igual ou maior que o raio.
