---
tema: "estatistica/variaveis-distribuicoes~5df3b9"
titulo: "Variáveis aleatórias e distribuições"
disciplina: "estatistica"
paginas: 1.6
secoes: ["estatistica/variaveis-aleatorias-discretas-funcao-probabilidade", "estatistica/distribuicao-uniforme-continua"]
---
```mapa
Variáveis aleatórias
- Conceito → 1
  - regra: resultado → número real
  - discreta conta; contínua mede !cai
  - discreta pode ser infinita !pegadinha
- Função de probabilidade → 2, 3
  - P(x) ≥ 0 e soma 1 !decorar
  - constante k: imponha soma 1 !cai
  - E(X) = Σ x·P(x)
  - uniforme discreta: 1/n cada
- Amostra e i.i.d. → 4
  - estimador × parâmetro
  - mesmos valores e mesmas chances
- Uniforme contínua → 5
  - f(x) = 1/(b − a)
  - P = comprimento/(b − a) !cai
  - Var = (b − a)²/12 !decorar
```

### Variável aleatória: discreta × contínua !cai !wide
**Variável aleatória** (X, Y, Z) é a regra que transforma cada resultado do espaço amostral (conjunto de todos os resultados possíveis) num **número real**: no lançamento de duas moedas, X = número de caras vale 0, 1 ou 2, com P(X = 0) = 1/4, P(X = 1) = 1/2, P(X = 2) = 1/4. P(X = x), ou P(x), é a **probabilidade pontual** de X assumir o valor x.

| Critério | Discreta | Contínua |
|---|---|---|
| Origem | grandeza **contada** (viaturas, chamadas, nascimentos) | grandeza **medida** (tempo, peso, pressão) |
| Valores | **enumeráveis**: finitos ou **infinitos contáveis** (tentativas até o sucesso: 1, 2, 3, …) | um intervalo real inteiro, não enumerável |
| Ponto isolado | P(X = x) pode ser maior que 0 | P(X = x) = 0 sempre; só intervalos têm probabilidade (área sob a curva) |
| Gráfico típico | **barras separadas** por espaços | **histograma**, barras coladas, em classes (dado discreto também pode aparecer em histograma: confira o eixo) |

### Função de probabilidade (discreta)
Associa a cada valor x a sua probabilidade P(X = x). **Suporte** é o conjunto dos valores que X pode assumir com probabilidade maior que zero. Só é válida com os dois axiomas: **P(x) ≥ 0** para todo x e **Σ P(x) = 1** (soma de todos os valores possíveis). Por tabela, probabilidade de faixa é soma: com P(0) = 0,10, P(1) = 0,25, P(2) = 0,35, P(3) = 0,20, P(4) = 0,10, tem-se P(X ≥ 2) = 0,35 + 0,20 + 0,10 = 0,65. **Uniforme discreta**: cada um dos n valores do suporte tem probabilidade **1/n**; com valores 1, 2, …, n, `E(X) = (n + 1)/2` e `Var(X) = (n² − 1)/12`. Dado honesto (n = 6): P(cada face) = 1/6, E = 3,5, Var = 35/12 ≈ 2,92.

### Constante desconhecida e esperança !cai
**Constante k**: some todas as probabilidades e iguale a 1. Exemplo: P(x) = x/k para x = 1, 2, 3, 4 → (1 + 2 + 3 + 4)/k = 1 → **k = 10**; P(4) = 0,4. Exemplo: P(x) = c/x para x ∈ {1, 2, 4} → c·(1 + 1/2 + 1/4) = c·7/4 = 1 → c = 4/7; P(1 ≤ X ≤ 2) = 4/7 + 2/7 = 6/7. Suporte infinito (valores 1, 2, 3, … sem fim): use a soma da progressão geométrica, `S = a₁/(1 − q)` (a₁ primeiro termo, q razão, com ∣q∣ < 1): P(x) = (1/2)ˣ, x = 1, 2, … soma (1/2)/(1/2) = 1, válida. **Esperança** (média da variável): `E(X) = Σ x·P(x)`; **variância**: `Var(X) = E(X²) − [E(X)]²`. Exemplo: P(0) = 0,2, P(1) = 0,5, P(2) = 0,3 → E = 1,1; E(X²) = 1,7; Var = 1,7 − 1,21 = 0,49.

### Inferência e variáveis i.i.d.
**Parâmetro** é a medida fixa (e quase sempre desconhecida) da população, como a média real μ; **estimador** é a regra de cálculo aplicada à amostra (média amostral x̄), e o número que ele dá é a **estimativa**; **inferência estatística** estende o resultado da amostra à população. Variáveis **i.i.d.** são **independentes** (o resultado de uma não muda as chances das outras) e **identicamente distribuídas** (mesmos valores possíveis e mesma função de probabilidade): lançamentos sucessivos de um dado honesto. Y₁ = ±1 e Y₂ = ±2, ambas com 50%, **não** são identicamente distribuídas (valores diferentes). Antes do sorteio, o estimador é uma variável aleatória. Retiradas **sem reposição** de um lote não são i.i.d., porque a proporção muda a cada retirada; com reposição, são.

### Uniforme contínua em (a, b) !cai !wide
Todos os subintervalos de mesmo comprimento têm a mesma probabilidade. A densidade é constante dentro de (a, b) e zero fora; o gráfico é um retângulo de base (b − a) e área 1, logo a altura é `f(x) = 1/(b − a)`. A densidade **não** é probabilidade (pode passar de 1 se b − a < 1).

| Fórmula | Uso |
|---|---|
| `P(m < X < n) = (n − m)/(b − a)` | probabilidade = comprimento do trecho ÷ comprimento total; P(X > c) = (b − c)/(b − a); P(X < c) = (c − a)/(b − a) |
| `P(X = c) = 0` | por isso < e ≤ dão o mesmo valor |
| `F(x) = (x − a)/(b − a)` | acumulada P(X ≤ x): 0 antes de a, cresce em **linha reta** de 0 a 1 entre a e b, 1 depois de b |
| `E(X) = (a + b)/2` | média no ponto médio do intervalo |
| `Var(X) = (b − a)²/12` | divisor **12**; desvio padrão = (b − a)/√12 |
| `a + b = 2m` e `b − a = √(12V)` | acha a e b a partir da média m e da variância V |

Gráfico da densidade: retângulo; da acumulada: rampa reta de 0 a 1. Exemplos: em (2, 10), E = (2 + 10)/2 = 6; Var = 8²/12 = 64/12 ≈ 5,33; P(4 < X < 7) = 3/8 = 0,375. Tempo de resposta uniforme entre 10 e 30 min: P(menos de 18 min) = (18 − 10)/20 = 0,40. Em (4, 16): Var = 144/12 = 12 e desvio padrão √12 ≈ 3,46. Média 10 e variância 12: a + b = 20 e b − a = √144 = 12 → b = 16, a = 4.

### Não confunda
- **Discreta × finita**: discreta é enumerável e pode ter infinitos valores (1, 2, 3, …); finita é só um caso dela.
- **Densidade × probabilidade**: f(x) é a altura da curva e pode passar de 1; probabilidade é área e fica entre 0 e 1.
- **P(X = c) na discreta × na contínua**: na discreta pode ser positiva; na contínua é sempre zero.
- **Mesmas probabilidades × identicamente distribuídas**: também os valores possíveis têm de ser os mesmos.
- **Uniforme discreta × contínua**: a discreta dá 1/n a cada um dos n valores (soma de pontos); a contínua dá probabilidade por comprimento do intervalo (área), com ponto isolado valendo zero.
- **Variância da uniforme × média**: a média divide a soma (a + b) por 2; a variância divide o quadrado de (b − a) por 12.
