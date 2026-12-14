---
tema: "matematica/sequencias"
titulo: "Sequências e progressões"
disciplina: "matematica"
paginas: 0.9
secoes: ["matematica/progressao-geometrica", "matematica/progressao-aritmetica", "matematica/sequencias-numericas"]
---
```mapa
Sequências e progressões
- Sequências → 1
  - recorrência: iniciais + regra
  - ciclo: resto pelo período !cai
- PA → 2
  - aₙ = a₁ + (n − 1)r
  - Sₙ = (a₁ + aₙ)·n/2 !cai
- PG → 3
  - aₙ = a₁·qⁿ⁻¹ !cai
  - soma infinita só com │q│ < 1 !pegadinha
- Meios → 2, 3
  - k meios = k + 1 saltos !pegadinha
  - central: média (PA) ou y² = x·z (PG)
```

### Sequências numéricas
`aₙ` é o termo da posição n (o índice dá a ordem). **Termo geral**: substitua n na lei (aₙ = 3n + 1: a₅ = 16); um número pertence à sequência se aₙ = número tiver solução natural (100 = 3n + 1 → n = 33, pertence). **Recorrência**: termos iniciais + regra que gera o seguinte. **Fibonacci**: a partir do terceiro, cada termo é a soma dos dois anteriores (1, 1, 2, 3, 5, 8, 13). Começar a lista em 0 desloca as posições. **Periódica**: o resto da divisão pela duração do ciclo localiza o termo (ciclo de 4 cores, 50ª posição: 50 = 4·12 + 2, segunda cor). **Padrão oculto**: teste diferenças, razões e sequências intercaladas.

### Progressão aritmética (PA) !cai
Diferença constante, a **razão** `r = aₙ − aₙ₋₁`: r > 0 crescente, r < 0 decrescente, r = 0 constante. **Termo geral** `aₙ = a₁ + (n − 1)·r` (n − 1 saltos); entre dois termos, `aₙ = aₖ + (n − k)·r`. Três termos: o central é a média, `(x + z)/2`. **Interpolar k meios** gera k + 2 termos e k + 1 saltos: r = diferença/(k + 1). **Soma** `Sₙ = (a₁ + aₙ)·n/2`; termos equidistantes dos extremos têm a mesma soma. Ex.: 1 + 2 + … + 100 = 101·100/2 = 5.050; a soma dos n primeiros ímpares é n². **Truque**: três termos de soma conhecida, escreva x − r, x, x + r (a soma 3x dá x na hora). Ex.: a₁ = 5, r = 3: a₂₀ = 5 + 19·3 = 62.

### Progressão geométrica (PG) !wide
Quociente constante, a **razão** `q = aₙ/aₙ₋₁`. q negativa alterna sinais; q > 1 com a₁ negativo dá PG decrescente. **Termo geral** `aₙ = a₁·qⁿ⁻¹` (2, 6, 18…: a₅ = 2·3⁴ = 162). Três termos x, y, z: `y² = x·z`. **Interpolar k meios**: `q^(k+1) = último/primeiro` (3 meios entre 2 e 162: q⁴ = 81, q = 3). **Soma finita** `Sₙ = a₁·(qⁿ − 1)/(q − 1)`, com q ≠ 1 (com q = 1, Sₙ = n·a₁): 2 + 6 + 18 + 54 = 2·80/2 = 80. **Soma infinita** `S = a₁/(1 − q)`, só se **│q│ < 1**: 8 + 4 + 2 + … = 8/(1 − 1/2) = 16. **Produto** dos n primeiros termos: `Pₙ = a₁ⁿ·q^(n(n−1)/2)`. **Truque**: três termos de produto conhecido, escreva x/q, x, x·q (o produto x³ dá x na hora). Crescimento a taxa fixa i forma PG de razão q = 1 + i (população que cresce 10% ao ano: q = 1,1).

> [!foco] Conte os saltos
> Do termo 1 ao termo n há n − 1 saltos de razão: quase todo erro de PA e PG está em usar n no lugar de n − 1.

### Não confunda
- **PA × PG**: PA soma a razão a cada passo; PG multiplica.
- **Termo central da PA × da PG**: média aritmética (x + z)/2 × y² = x·z.
- **k meios × k saltos**: interpolar k meios gera k + 1 saltos e k + 2 termos.
- **Soma finita × infinita da PG**: a infinita só existe com │q│ < 1.
- **aₙ × Sₙ**: o termo de posição n não é a soma dos n primeiros.
