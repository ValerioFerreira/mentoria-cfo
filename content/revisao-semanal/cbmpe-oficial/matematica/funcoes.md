---
tema: "matematica/funcoes"
titulo: "Funções"
disciplina: "matematica"
paginas: 2.75
secoes: ["matematica/funcao-exponencial", "matematica/funcao-afim", "matematica/funcao-quadratica", "matematica/logaritmos", "matematica/funcoes-classificacao-composta-inversa", "matematica/funcao-logaritmica", "matematica/funcoes-conceitos", "matematica/funcao-quadratica-vertice", "matematica/funcao-constante-identidade-linear", "matematica/funcoes-polinomiais-racionais", "matematica/funcao-afim-sinal", "matematica/funcao-quadratica-sinal", "matematica/funcao-quadratica-raizes"]
---
```mapa
Funções
- Conceito → 1, 2
  - todo x com uma só imagem !cai
  - inversa só de bijetora
- Retas → 3, 4
  - a = Δy/Δx; b = f(0) !cai
  - à direita da raiz, sinal de a
- Parábola → 5, 6, 7
  - x_v = −b/(2a) !cai
  - fora das raízes, sinal de a
- Polinômios e racionais → 8
  - resto por (x − a) = P(a)
  - fator cancelado gera furo !pegadinha
- Exponencial → 9, 11
  - passa em (0, 1)
  - base entre 0 e 1 inverte !pegadinha
- Logaritmo → 10, 11
  - logaritmo é expoente !decorar
  - log da soma não abre !pegadinha
- Aplicações → 12
  - equilíbrio: receita = custo
  - meia-vida: (1/2)^(t/T)
```

### Conceito de função
**Par ordenado** (a, b): a é a abscissa e b a ordenada; a ordem importa. Ponto sobre eixo não está em quadrante. **Produto cartesiano** A × B: todos os pares (a de A, b de B), com `n(A × B) = n(A)·n(B)`; **relação** é qualquer subconjunto dele: há `2^(n(A)·n(B))` relações de A em B (com a vazia). **Função** de A em B: **todo** elemento do domínio A tem **uma única** imagem; elementos de B (contradomínio) podem sobrar, e a **imagem** pode ser menor que ele. **Domínio por fórmula**: denominador ≠ 0 e radicando de índice par ≥ 0 (interseção das condições); simplificar não devolve o valor excluído. Ex.: f(x) = √(x − 2)/(x − 5) exige x ≥ 2 e x ≠ 5. **Gráfico** (pontos (x, f(x))) é de função se nenhuma **reta vertical** o corta mais de uma vez.

### Classificação, composta e inversa
**Injetora**: imagens nunca se repetem (f(a) = f(b) só se a = b; reta **horizontal** corta no máximo uma vez); estritamente crescente ou decrescente é injetora. **Sobrejetora**: imagem = contradomínio. **Bijetora**: as duas. **Par**: f(−x) = f(x), simétrica ao eixo y (x²); **ímpar**: f(−x) = −f(x), simétrica à origem (x³); ambas exigem domínio simétrico. **Composta** g(f(x)): aplica-se f primeiro; em geral g(f(x)) ≠ f(g(x)) (f(x) = x + 1 e g(x) = x²: g(f(2)) = 9, f(g(2)) = 5). **Inversa**: só bijetora tem; troque x e y e isole (f(x) = 2x + 3 → f⁻¹(x) = (x − 3)/2); os gráficos são simétricos em relação a y = x; **f⁻¹(x) ≠ 1/f(x)**.

### Retas: constante, linear e afim !cai !wide
| Função | Lei | Gráfico | Imagem |
|---|---|---|---|
| constante | `f(x) = k` | reta horizontal | {k} |
| identidade | `f(x) = x` | bissetriz dos quadrantes ímpares (1º e 3º) | ℝ |
| linear | `f(x) = ax`, a ≠ 0 | reta pela origem; proporcionalidade direta | ℝ |
| afim (1º grau) | `f(x) = ax + b`, a ≠ 0 | reta inclinada que corta o eixo y em (0, b) | ℝ |

Reta vertical x = c não é função. Na afim, **a** = taxa de variação `Δy/Δx` (inclinação), constante em toda a reta: a > 0 crescente, a < 0 decrescente; **b** = f(0), corte no eixo y; com b ≠ 0 não há proporcionalidade. **Zero** (raiz): `x = −b/a`, corte no eixo x. Domínio e imagem são ℝ sem restrição de contexto; bastam dois pontos para traçar e para achar a lei: por (1, 5) e (3, 11), a = 6/2 = 3 e b = 5 − 3 = 2, f(x) = 3x + 2. **Duas retas**: paralelas têm o mesmo a (b diferente); perpendiculares têm `a₁·a₂ = −1`; concorrentes, a diferentes.

### Sinal da função afim
À **direita da raiz** o sinal é o de a; à esquerda, o contrário. f(x) = 2x − 6 (raiz 3): negativa para x < 3, positiva para x > 3. Dividir desigualdade por negativo **inverte** o sentido. Produto ou quociente: quadro de sinais com todas as raízes; zeros do denominador nunca entram: (x − 2)/(x + 1) ≥ 0 → x < −1 ou x ≥ 2. Em problemas, confira se a variável só aceita inteiros ou valores não negativos.

### Quadrática: coeficientes e raízes !cai !wide
`f(x) = ax² + bx + c`, a ≠ 0 (desenvolva produtos antes de ler os coeficientes); gráfico: **parábola** com eixo de simetria `x = −b/(2a)`. **a**: concavidade (a > 0 para cima, a < 0 para baixo; quanto maior │a│, mais fechada). **c**: corta o eixo y em (0, c). **b**: positivo, a curva sobe ao cruzar o eixo y; negativo, desce; vértice à direita do eixo y indica a e b de sinais contrários. **Raízes** (abscissas onde a parábola toca o eixo x): `x = (−b ± √Δ)/(2a)`, `Δ = b² − 4ac`; Δ > 0 duas raízes reais, Δ = 0 raiz dupla (no vértice), Δ < 0 nenhuma real. Sem c, ponha x em evidência (uma raiz é zero); sem b, isole x². **Soma** `S = −b/a`, **produto** `P = c/a`; `x₁² + x₂² = S² − 2P` e `1/x₁ + 1/x₂ = S/P` (P ≠ 0). Ex.: x² − 5x + 6: S = 5, P = 6, x₁² + x₂² = 25 − 12 = 13.

### Vértice, máximo e mínimo !cai
`x_v = −b/(2a)`; `y_v = −Δ/(4a)` ou f(x_v); com duas raízes, x_v é a média delas. **a > 0: mínimo**; **a < 0: máximo**. Imagem: [y_v, +∞) se a > 0; (−∞, y_v] se a < 0. Na forma `a(x − h)² + k`, o vértice é (h, k): 2(x − 3)² + 1 tem mínimo 1 em x = 3. Cresce de um lado de x_v e decresce do outro. Ex.: lucro L(x) = −x² + 40x: x_v = 20, L máx = 400. Confira se o vértice está no domínio do problema; com domínio inteiro, teste os vizinhos.

### Sinal da quadrática
Calcule Δ. **Δ > 0**: sinal de a **fora** das raízes, contrário **entre** elas (x² − 4 < 0 → −2 < x < 2). **Δ = 0**: sinal de a, exceto na raiz (nula). **Δ < 0**: sinal de a em todo x. Forma fatorada `a(x − x₁)(x − x₂)`, sem esquecer a. Ex.: x² − 5x + 6 ≥ 0 (raízes 2 e 3, a > 0) → x ≤ 2 ou x ≥ 3; −x² + 5x − 6 > 0 → 2 < x < 3. `x² > k²` (k > 0) dá x < −k ou x > k. Zeros de denominador nunca entram.

### Polinômios de grau > 2 e funções racionais !wide
**Resto** da divisão de P(x) por (x − a) é **P(a)**; a é raiz ⇔ (x − a) é **fator**. **Briot-Ruffini** divide por (x − a) só com os coeficientes: baixe o primeiro; multiplique por a e some ao seguinte; o último é o resto. **Raízes racionais** p/q possíveis: p divide o termo independente a₀ e q divide o coeficiente líder aₙ. **Girard no grau 3** (ax³ + bx² + cx + d): soma das raízes −b/a, soma dos produtos dois a dois c/a, produto −d/a. Ex.: x³ − 6x² + 11x − 6 por (x − 1): baixa 1; 1·1 − 6 = −5; −5·1 + 11 = 6; 6·1 − 6 = 0 (resto) → quociente x² − 5x + 6; raízes 1, 2 e 3 (soma 6, produto 6). **Multiplicidade** = quantas vezes (x − r) aparece como fator: par **toca** o eixo, ímpar **atravessa**. Raízes complexas (a + bi, com i² = −1) de polinômio real vêm em pares conjugados (a ± bi). **Racional** (quociente de polinômios): domínio exclui os zeros do denominador, **mesmo após simplificar**; fator cancelado gera **furo** (ponto isolado que falta no gráfico), não assíntota vertical; com graus iguais, a assíntota horizontal é a razão dos coeficientes líderes ((2x + 1)/(x − 3): y = 2; assíntota vertical x = 3).

### Função exponencial
`f(x) = aˣ`, com **a > 0 e a ≠ 1**; imagem: reais positivos. Passa por **(0, 1)** e se aproxima do eixo x sem tocá-lo (assíntota y = 0; somar k leva a assíntota a y = k). a > 1 crescente; 0 < a < 1 decrescente. **Equações**: iguale as bases e os expoentes (2ˣ = 32 → x = 5); fator comum ou troca de variável: 4ˣ − 3·2ˣ − 4 = 0 com y = 2ˣ dá y² − 3y − 4 = 0, y = 4 ou y = −1 (descartado, pois y > 0), logo x = 2. **Inequações**: base > 1 mantém o sentido; base entre 0 e 1 **inverte** ((1/2)ˣ > 1/8 → x < 3). **Modelos**: `N = N₀·b^(t/T)` (N₀ valor inicial, b fator a cada período T): bactérias que dobram a cada 3 h, N = N₀·2^(t/3); crescimento de p% por período: fator 1 + p/100.

### Logaritmos !cai
O logaritmo é o **expoente**: `logₐ x = y ⇔ aʸ = x` (log₂ 8 = 3). Existe com **x > 0, a > 0 e a ≠ 1**. logₐ 1 = 0, logₐ a = 1, `a^(logₐ x) = x`. **Produto** vira soma: log(xy) = log x + log y; **quociente** vira diferença; **potência**: log xⁿ = n·log x. **Não há** propriedade para log(x + y). **Mudança de base**: `logₐ x = log_b x/log_b a`; logₐ b e log_b a são recíprocos. Ex.: com log 2 ≈ 0,30 e log 3 ≈ 0,48, log 12 = 2·0,30 + 0,48 = 1,08. Descarte soluções que violem a existência: log₂ x + log₂(x − 2) = 3 → x(x − 2) = 8 → x = 4 ou x = −2; só x = 4 serve.

### Função logarítmica !wide
`f(x) = logₐ x`: domínio **x > 0**, imagem ℝ, raiz x = 1, **eixo y é assíntota vertical** (não é cortado). a > 1 crescente; 0 < a < 1 decrescente. É a **inversa** de aˣ: os gráficos são simétricos em relação a y = x (aˣ passa em (0, 1); logₐ x, em (1, 0)). Inequação com base entre 0 e 1 **inverte** o sentido; a solução final respeita a existência: log₂(x − 1) < 3 exige x > 1 e x − 1 < 8, logo 1 < x < 9.

### Modelos e aplicações !wide
**Custo, receita e lucro** (afim): custo `C(x) = custo fixo + custo unitário·x`, receita `R(x) = preço·x`, lucro `L(x) = R(x) − C(x)`; o **ponto de equilíbrio** é o x com R = C (L = 0). Fixo de R$ 2.000, custo de R$ 30 e preço de R$ 50 por unidade: L(x) = 20x − 2.000, equilíbrio em 100 unidades. **Máximo de quadrática**: área de retângulo com perímetro de 40 m é A(x) = x·(20 − x), vértice em x = 10, área máxima 100 m² (o quadrado). Altura de projétil h(t) = −5t² + 20t: altura máxima em t = 2 s, h = 20 m. **Meia-vida** (exponencial decrescente): `N = N₀·(1/2)^(t/T)` (N₀ quantidade inicial, T meia-vida, t tempo na mesma unidade): 80 g com meia-vida de 5 anos viram 80·(1/2)² = 20 g em 10 anos. **Tempo pelo logaritmo**: se a população cresce 10% ao ano, P = P₀·1,1ᵗ; para dobrar, t = log 2/log 1,1 ≈ 7,3 anos.

### Quadro: exponencial × logarítmica
| Característica | `f(x) = aˣ` | `f(x) = logₐ x` |
|---|---|---|
| domínio | ℝ | x > 0 |
| imagem | y > 0 | ℝ |
| ponto fixo | (0, 1) | (1, 0) |
| assíntota | horizontal, y = 0 (eixo x) | vertical, x = 0 (eixo y) |
| a > 1 | crescente | crescente |
| 0 < a < 1 | decrescente; inequação inverte | decrescente; inequação inverte |

> [!foco] Domínio primeiro
> Antes de resolver qualquer equação ou inequação com fração, raiz ou logaritmo, escreva as condições de existência; muitas alternativas erradas são raízes que violam o domínio.

### Não confunda
- **Função × relação**: função exige uma única imagem para todo x do domínio; relação é qualquer conjunto de pares.
- **Contradomínio × imagem**: o contradomínio é o conjunto de chegada; a imagem, só os valores atingidos.
- **Injetora × sobrejetora**: injetora não repete imagem; sobrejetora atinge todo o contradomínio.
- **f⁻¹(x) × 1/f(x)**: inversa desfaz a função; 1/f(x) é o recíproco do valor.
- **Linear × afim**: linear passa pela origem (b = 0); afim tem b qualquer.
- **Paralelas × perpendiculares**: mesmo a × produto dos a igual a −1.
- **x_v × y_v**: x_v = −b/(2a) diz onde; y_v = −Δ/(4a) diz quanto.
- **Furo × assíntota vertical**: fator cancelado gera furo; zero que sobra no denominador gera assíntota.
- **Base > 1 × base entre 0 e 1**: na segunda, exponencial e logarítmica decrescem e a inequação inverte.
- **log(xy) × log(x + y)**: o primeiro vira log x + log y; o segundo não se abre.
