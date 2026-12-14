---
tema: "estatistica/inferencia"
titulo: "Testes de hipóteses"
disciplina: "estatistica"
paginas: 1.4
secoes: ["estatistica/comparacao-medias-teste-t-amostras-pareadas", "estatistica/testes-variancia-teste-f-p-valor", "estatistica/tipos-erros-funcao-potencia-distribuicoes-uniformes", "estatistica/testes-hipoteses-media-teste-t-student", "estatistica/testes-hipoteses-proporcoes-distribuicao-binomial", "estatistica/conceitos-fundamentais-teste-hipoteses"]
---
```mapa
Testes de hipóteses
- Fundamentos → 1
  - H0 tem a igualdade !cai
  - bilateral: α/2 em cada cauda
- Erros e poder → 2
  - tipo I = α; tipo II = β !decorar
  - poder = 1 − β
- Média e proporção → 3
  - σ conhecido: Z; desconhecido: t !cai
  - críticos 1,96 e 1,645 !decorar
- Duas médias → 4
  - pareadas: t sobre as diferenças !pegadinha
  - combinada: gl = n₁ + n₂ − 2
- Variância e p-valor → 5
  - qui-quadrado (uma) e F (duas)
  - rejeita se p-valor < α !cai
```

### Fundamentos do teste
O teste decide, com uma amostra, entre duas afirmações sobre um parâmetro da população (média μ, proporção p, variância σ²). A **hipótese nula H0** expressa ausência de efeito e contém a **igualdade** (=, ≤ ou ≥); a **alternativa H1**, hipótese do pesquisador, só **desigualdades** (≠, < ou >). **Nível de significância α** = probabilidade de rejeitar H0 verdadeira; 1 − α = nível de confiança. **Região crítica** = valores extremos da estatística que levam a rejeitar H0. **Bilateral** (H1 com ≠): α/2 em cada cauda; **unilateral** (< ou >): α inteiro na cauda apontada por H1. Hipótese **simples** fixa um só valor do parâmetro; **composta** abrange um intervalo. O teste bilateral rejeita H0 ao nível α exatamente quando o valor de H0 fica **fora** do intervalo de confiança de nível 1 − α.

### Erros e poder !cai
**Erro tipo I**: rejeitar H0 verdadeira (falso positivo), probabilidade **α**, também chamada tamanho do teste. **Erro tipo II**: não rejeitar H0 falsa, probabilidade **β**. **Poder** = 1 − β = chance de rejeitar H0 falsa. α e β **não somam 1**: α supõe H0 verdadeira, β supõe H1 verdadeira. Com n fixo, baixar α sobe β; só **aumentar a amostra n** reduz os dois. A função potência (chance de rejeitar para cada valor θ do parâmetro) tem, no bilateral, mínimo igual a α no valor θ₀ de H0. **Uniforme** (densidade `1/(b − a)` em [a, b]): probabilidade = comprimento ÷ comprimento. H0: X uniforme em [0, 10]; H1: em [4, 14]; rejeita se X > 8 → α = 2/10 = 0,20; β = (8 − 4)/10 = 0,40; poder 0,60.

### Teste para a média e para a proporção !cai !wide
| Situação | Estatística | Variáveis |
|---|---|---|
| média, σ da população **conhecido** (Z, normal padrão) | `z = (x̄ − μ₀)/(σ/√n)` | x̄: média da amostra; μ₀: média de H0; n: tamanho da amostra; `σ/√n` = erro padrão |
| média, σ **desconhecido** (t de Student) | `t = (x̄ − μ₀)/(s/√n)` | s: desvio padrão da amostra; graus de liberdade gl = n − 1 |
| proporção (amostra grande) | `z = (p̂ − p₀)/√(p₀·q₀/n)` | p̂: proporção da amostra; p₀ de H0; q₀ = 1 − p₀; exige n·p₀ ≥ 5 e n·q₀ ≥ 5 |

Críticos de Z: **±1,96** (5% bilateral) e **1,645** (5% unilateral ou ±1,645 a 10% bilateral). Unilateral: só rejeita se a estatística passar do crítico na cauda de H1. A t tem caudas mais pesadas e tende à Z com n grande. Rejeitar a 1% garante rejeitar a 5% e a 10%. Exemplo: x̄ = 52, μ₀ = 50, σ = 6, n = 36 → z = 2/1 = 2 > 1,96: rejeita a 5% bilateral. Duas proporções: proporção combinada `p̄ = (X₁ + X₂)/(n₁ + n₂)` (X = sucessos). Sem reposição com n/N > 5% (N: população), multiplique o erro padrão por `√((N − n)/(N − 1))`. **Binomial exato** (amostra pequena): α = soma de `C(n,k)·p₀ᵏ·q₀ⁿ⁻ᵏ` nos k da região crítica; o poder é a mesma soma com o p₁ de H1; C(n,0) = C(n,n) = 1 e C(n,1) = C(n,n−1) = n.

### Comparação de duas médias !wide
H0: μ₁ − μ₂ = 0. Mesmas unidades (antes e depois) = **pareadas**; grupos diferentes = **independentes**.

| Caso | Erro padrão | gl |
|---|---|---|
| independentes, σ₁ e σ₂ conhecidos (Z) | `√(σ₁²/n₁ + σ₂²/n₂)`: as variâncias somam | — |
| independentes, variâncias desconhecidas e iguais | `√(sp²·(1/n₁ + 1/n₂))`; `sp² = [(n₁ − 1)s₁² + (n₂ − 1)s₂²]/(n₁ + n₂ − 2)` | n₁ + n₂ − 2 |
| independentes, variâncias diferentes (Welch) | `√(s₁²/n₁ + s₂²/n₂)` | aproximado (Satterthwaite) |
| **pareadas**: `dᵢ = x₁ᵢ − x₂ᵢ` | `sd/√n`; `t = d̄/(sd/√n)` | n − 1 (n = pares) |

sp² (variância combinada) é a média de s₁² e s₂² ponderada pelos gl. d̄ e sd: média e desvio padrão das diferenças. Exemplo: 10 pares, d̄ = 6, sd ≈ 1,63 → t ≈ 6/0,516 ≈ 11,6. Tratar pares como independentes ignora a covariância positiva e reduz o poder.

### Variância e p-valor
**Uma variância** (população normal): `χ² = (n − 1)·s²/σ₀²`, gl = n − 1 (s²: variância da amostra; σ₀²: de H0). A qui-quadrado só tem valores ≥ 0 e é assimétrica à direita: os dois críticos são positivos e diferentes. Ex.: n = 25, s² = 6,5, σ₀² = 4 → χ² = 39. **Duas variâncias**: `F = s₁²/s₂²` (F de Snedecor), gl (n₁ − 1, n₂ − 1); recebendo soma de quadrados, divida por n − 1 antes. Cauda inferior: `F(α; gl₁, gl₂) = 1/F(1 − α; gl₂, gl₁)`. **P-valor** = probabilidade, com H0 verdadeira, de resultado igual ou mais extremo que o observado. **Rejeita H0 se p-valor < α**. Em curva simétrica, p bilateral = 2 × p unilateral.

### Não confunda
- **α × β**: α é rejeitar H0 verdadeira (tipo I); β é manter H0 falsa (tipo II); não somam 1.
- **Z × t**: Z com σ da população conhecido; t (gl = n − 1) com s da amostra.
- **Bilateral × unilateral**: bilateral divide α em duas caudas (1,96 a 5%); unilateral põe α numa só (1,645 a 5%).
- **Pareado × independente**: pareado usa as diferenças, gl = n − 1 pares; combinado usa gl = n₁ + n₂ − 2.
- **Var(X₁ − X₂)**: para independentes é Var(X₁) + Var(X₂); nunca se subtrai.
- **Qui-quadrado × F**: qui-quadrado testa uma variância; F compara duas.
