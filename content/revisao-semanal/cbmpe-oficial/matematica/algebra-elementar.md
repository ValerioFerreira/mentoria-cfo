---
tema: "matematica/algebra-elementar"
titulo: "Álgebra elementar: expressões, equações e inequações"
disciplina: "matematica"
paginas: 1.15
secoes: ["matematica/equacao-1-grau-sistemas", "matematica/inequacoes", "matematica/equacao-2-grau", "matematica/expressoes-algebricas-produtos-notaveis"]
---
```mapa
Álgebra elementar
- 1º grau e sistemas → 1, 2
  - raiz x = −b/a
  - D = 0: infinitas ou nenhuma !cai
- 2º grau → 3
  - Δ = b² − 4ac !decorar
  - S = −b/a, P = c/a !cai
- Inequações → 4
  - dividiu por negativo, inverte !pegadinha
  - denominador nunca zera
- Produtos notáveis → 5
  - (a + b)² tem o 2ab !pegadinha
  - a² − b² = (a + b)(a − b)
```

### Equação do 1º grau !cai
`ax + b = 0`, com a ≠ 0, tem a única raiz `x = −b/a`. A mesma operação nos dois lados mantém a solução, salvo multiplicar ou dividir por zero. Se a incógnita **desaparece**, sobra uma **identidade** (0 = 0: todo número é solução) ou uma **falsidade** (0 = 5: equação impossível). Ex.: 3x − 7 = 2x + 5 → x = 12.

### Sistemas lineares
Em regra, são precisas tantas equações independentes quanto incógnitas. **Substituição** (isole e troque), **adição** (coeficientes opostos, some) e **comparação** dão o mesmo resultado. x + y = 10 e x − y = 4: somando, 2x = 14, x = 7, y = 3. Para a₁x + b₁y = c₁ e a₂x + b₂y = c₂, o determinante dos coeficientes é `D = a₁b₂ − a₂b₁`: D ≠ 0 → **SPD** (sistema possível e determinado: solução única; retas concorrentes); D = 0 → **SPI** (possível e indeterminado: infinitas; retas coincidentes) ou **SI** (impossível: nenhuma; retas paralelas).

### Equação do 2º grau !wide
`ax² + bx + c = 0`, com **a ≠ 0**. **Incompletas**: b = 0, isole x² (x² − 9 = 0: x = ±3); c = 0, fatore x (x² − 5x = 0: x·(x − 5) = 0, raízes 0 e 5); nunca divida pela incógnita, perde-se o zero. **Completa**: `x = (−b ± √Δ)/(2a)`, com `Δ = b² − 4ac` (discriminante). Δ > 0: duas raízes reais distintas; Δ = 0: uma raiz dupla; Δ < 0: nenhuma real. **Girard**: soma `S = −b/a`, produto `P = c/a`; a equação de raízes com soma S e produto P é `x² − Sx + P = 0`. Ex.: x² − 5x + 6 = 0: S = 5, P = 6, raízes 2 e 3. **Biquadrada** (x⁴ e x²): faça y = x², resolva em y e volte. Com radical ou incógnita no denominador, **teste** as raízes.

### Inequações !cai !wide
**1º grau**: isole x; multiplicar ou dividir por **negativo inverte** o sentido (−2x > 6 → x < −3). Extremo incluído: colchete para dentro, [2, 5]; infinito sempre aberto, ]3, +∞[. **2º grau**: fora das raízes, o trinômio tem o sinal de a; entre elas, o oposto; com Δ < 0, tem o sinal de a em todos os reais. x² − 5x + 6 < 0 → 2 < x < 3. **Produto e quociente**: estude o sinal de cada fator no **quadro de sinais** e multiplique os sinais; raízes do **denominador nunca entram**; não multiplique em cruz sem saber o sinal do denominador. **Modular** (k > 0): `│x│ < k` ⇔ −k < x < k; `│x│ > k` ⇔ x < −k ou x > k; com k < 0, │x│ < k não tem solução e │x│ > k vale para todo x. **Domínio**: raiz quadrada exige radicando ≥ 0; denominador ≠ 0.

### Expressões e produtos notáveis !wide
Só se somam **termos semelhantes**, os de mesma parte literal (mesmas letras, mesmos expoentes): 4n + 9n = 13n. **Grau** do polinômio = maior grau de seus termos. **Quadrado da soma ou diferença** (três termos, dois quadrados): `(a ± b)² = a² ± 2ab + b²`. **Diferença de quadrados**: `a² − b² = (a + b)(a − b)`. **Cubo da soma ou diferença** (quatro termos): `(a ± b)³ = a³ ± 3a²b + 3ab² ± b³`. **Soma ou diferença de cubos**: `a³ ± b³ = (a ± b)(a² ∓ ab + b²)`. **Trinômio**: `x² + bx + c = (x + r)(x + s)`, com r + s = b e r·s = c; as raízes são −r e −s (x² + 7x + 10 = (x + 2)(x + 5), raízes −2 e −5). **Fatorar**: comece pelo fator comum e continue até não sobrar fator redutível (2x² − 8 = 2(x + 2)(x − 2)). Soma de quadrados (a² + b²) **não** se fatora nos reais. Em **fração algébrica**, cancele só **fatores** e anote a restrição: (x² − 9)/(x − 3) = x + 3, com x ≠ 3.

### Não confunda
- **(a + b)² × a² + b²**: o quadrado da soma tem o termo do meio 2ab.
- **Diferença × soma de quadrados**: a² − b² fatora em (a + b)(a − b); a² + b² não fatora nos reais.
- **Identidade × impossível**: 0 = 0 aceita todo número; 0 = 5, nenhum.
- **Média aritmética × geométrica**: (a + b)/2 × √(a·b) (de 4 e 9: 6,5 × 6).
- **SPD × SPI × SI**: solução única (D ≠ 0); infinitas ou nenhuma (D = 0).
- **Raiz do numerador × do denominador**: a do numerador pode entrar (≥, ≤); a do denominador nunca entra.
- **Soma × produto das raízes**: S = −b/a (com sinal trocado); P = c/a (sem troca).
