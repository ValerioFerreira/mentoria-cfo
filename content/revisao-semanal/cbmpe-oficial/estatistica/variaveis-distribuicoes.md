---
tema: "estatistica/variaveis-distribuicoes"
titulo: "Variáveis aleatórias e distribuições de probabilidade"
disciplina: "estatistica"
paginas: 3.9
secoes: ["estatistica/esperanca-matematica-variancia-covariancia-correlacao", "estatistica/conceitos-fundamentais-funcao-densidade-probabilidade", "estatistica/funcao-distribuicao-acumulada-mediana-moda", "estatistica/propriedades-variancia-covariancia-correlacao", "estatistica/distribuicoes-amostrais-qui-quadrado-t-student", "estatistica/variancia-soma-covariancia", "estatistica/distribuicao-poisson-eventos-raros-taxa-media", "estatistica/variaveis-aleatorias-discretas-funcao-probabilidade", "estatistica/distribuicao-exponencial", "estatistica/soma-variaveis-teorema-central-limite-correcao", "estatistica/distribuicao-bernoulli-introducao-distribuicao-binomial", "estatistica/distribuicao-binomial", "estatistica/distribuicao-geometrica-definicao-propriedades-falta-memoria", "estatistica/distribuicao-hipergeometrica", "estatistica/variancia-desvio-padrao-variaveis-discretas", "estatistica/teoremas-desigualdade-chebyshev-cantelli", "estatistica/distribuicao-normal-normal-padrao", "estatistica/medidas-tendencia-central-esperanca-matematica", "estatistica/moda-mediana-assimetria-distribuicao", "estatistica/distribuicao-uniforme-continua", "estatistica/transformacao-propriedades-entre-distribuicoes-normais", "estatistica/composicao-exponenciais-familias-relacionadas", "estatistica/distribuicao-binomial-negativa"]
---
```mapa
Variáveis aleatórias e distribuições
- Variável aleatória → 1, 2
  - discreta conta; contínua mede
  - E(X) = Σ x·P(x) !decorar
- Dispersão → 3
  - Var = E(X²) − [E(X)]² !cai
  - Var(X − Y) também soma !pegadinha
- Contínuas → 4
  - probabilidade = área
  - ponto isolado tem probabilidade 0 !pegadinha
- Discretas famosas → 5, 6
  - binomial: n fixo, E = n·p !cai
  - geométrica: até o 1º sucesso
  - sem reposição: hipergeométrica
- Poisson e exponencial → 7
  - Poisson: E = Var = λ !cai
  - exponencial: média 1/λ, sem memória
- Normal e TCL → 8, 9
  - Z = (X − μ)/σ !decorar
  - correção de continuidade ±0,5 !pegadinha
- Amostrais → 10
  - qui-quadrado, t e F
```

### Variável aleatória e função de probabilidade
**Variável aleatória** é a regra que transforma cada resultado do espaço amostral (conjunto de todos os resultados) num número real. **Discreta**: grandeza **contada**, valores enumeráveis, finitos ou infinitos (número de acidentes). **Contínua**: grandeza **medida**, valores num intervalo real (tempo, peso), e cada ponto isolado tem probabilidade zero. A **função de probabilidade** P(X = x) dá a chance de cada valor; exige P(x) ≥ 0 e soma 1. Constante desconhecida sai de impor soma 1: se P(x) = k·x para x = 1, 2, 3, então 6k = 1, k = 1/6. Gráfico típico da discreta: **barras separadas**; da contínua agrupada em classes, **histograma** (barras coladas). Variáveis **i.i.d.** são independentes e identicamente distribuídas (mesma lei de probabilidade). Inferência estatística usa **estimadores** calculados na amostra para concluir sobre **parâmetros** da população.

### Esperança, moda e mediana
**Esperança** (média da variável): `E(X) = Σ xᵢ·P(xᵢ)`, média ponderada pelas probabilidades e "centro de massa" da distribuição; não precisa ser um valor possível (dado: 3,5); com valores equiprováveis é a média simples. Em decisões, ganho esperado = Σ (ganho ou perda, com sinal) × chance: aposta de R$ 10 que paga R$ 50 com chance 0,1 tem E = 0,1·40 + 0,9·(−10) = −5 reais por jogada. Propriedades: E(k) = k; `E(aX + b) = a·E(X) + b`; `E(X ± Y) = E(X) ± E(Y)` **sempre**; total em n unidades = n·E(X); `E(XY) = E(X)·E(Y)` vale quando Cov = 0 (por exemplo, se forem independentes; Cov = 0 **não** prova independência). **Moda**: o **valor** de x com maior probabilidade (não a probabilidade); pode haver uma, duas, várias ou nenhuma (amodal, todos equiprováveis). **Mediana**: deixa pelo menos 50% de probabilidade de cada lado; na tabela, é o primeiro valor em que a acumulada alcança 0,50 (P(1) = 0,3, P(2) = 0,25, P(3) = 0,45: acumuladas 0,30, 0,55, 1 → Md = 2; moda 3). Moda e mediana seguem `Md(aX + b) = a·Md(X) + b`. Simétrica e unimodal: média = mediana = moda. **Assimetria positiva** (cauda à direita): moda < mediana < média; **negativa**: média < mediana < moda.

### Variância, covariância e correlação !cai !wide
| Fórmula | Variáveis e uso |
|---|---|
| `Var(X) = E(X²) − [E(X)]²` | média dos quadrados menos o quadrado da média; desvio padrão `σ = √Var` (mesma unidade de X) |
| `Var(aX + b) = a²·Var(X)`; `DP(aX + b) = ∣a∣·DP(X)` | somar constante não muda a dispersão; Var(k) = 0 |
| `Var(X ± Y) = Var(X) + Var(Y) ± 2·Cov(X, Y)` | independentes: Var(X + Y) = Var(X − Y) = Var(X) + Var(Y); desvios padrão **não** se somam |
| `Cov(X, Y) = E(XY) − E(X)·E(Y)` | variação conjunta; Cov(X, X) = Var(X); Cov(k, X) = 0; Cov(aX, cY) = a·c·Cov(X, Y) |
| `ρ = Cov(X, Y)/(σX·σY)` | correlação, sem unidade, de −1 a +1; ±1 = reta exata (Y = c + kX: +1 se k > 0, −1 se k < 0) |
| `CV = σ/μ`; `VR = CV² = Var/μ²` | coeficiente de variação e variância relativa, sem unidade: comparam dispersões com médias ou unidades diferentes |

Exemplo: P(0) = 0,2, P(1) = 0,5, P(2) = 0,3 → E(X) = 1,1; E(X²) = 0,5 + 1,2 = 1,7; Var = 1,7 − 1,21 = 0,49; σ = 0,7. Com Var(X) = 4, Var(Y) = 9 e Cov = 1: Var(X − Y) = 4 + 9 − 2 = 11. Com E(XY) = 10, E(X) = 2, E(Y) = 3, σX = 2 e σY = 4: Cov = 10 − 6 = 4 e ρ = 4/(2·4) = 0,5. Covariância negativa diminui a variância da soma. CV: tropa A com média 80 kg e σ = 8 (CV = 10%) é mais homogênea que B com média 60 e σ = 9 (CV = 15%), embora o σ de B pareça próximo. Independência implica Cov = ρ = 0; a volta só vale em casos especiais (variáveis binárias, normal bivariada). A variância populacional divide por N; a amostral, por n − 1 (estimador não viesado). A soma dos desvios em relação à média é sempre zero, por isso se elevam ao quadrado. **Chebyshev** (qualquer distribuição): `P(|X − μ| ≥ δ) ≤ σ²/δ²`, ou `P(|X − μ| < z·σ) ≥ 1 − 1/z²` (com z = 2, pelo menos 75% ficam a menos de 2 desvios; problema inverso: para garantir 96%, 1 − 1/z² = 0,96 → z = 5).

### Variáveis contínuas !cai
A **função densidade** f(x) satisfaz f(x) ≥ 0 e **área total sob a curva = 1**; probabilidade é **área**: `P(a ≤ X ≤ b) = F(b) − F(a)`, por geometria (retângulos, triângulos, trapézios) ou integral; < e ≤ dão o mesmo valor. A **acumulada** `F(x) = P(X ≤ x)` vai de 0 a 1, e `f(x) = F'(x)`. **Mediana**: F(Md) = 0,5 (quartis e percentis: 0,25, 0,75 etc.). **Moda**: ponto de máximo de f (f' = 0 e f'' < 0; em retas e parábolas, olhe os extremos e o vértice). `E(X) = ∫ x·f(x) dx`; em curva simétrica a média é o centro. Função por partes: integre trecho a trecho. Densidade em triângulo de base 0 a 4 e pico em 2 (altura 0,5, pois a área 4·h/2 = 1): P(X ≤ 1) = 1·0,25/2 = 0,125 (triângulo menor de base 1 e altura 0,25). Exemplo: f(x) = k·x em [0, 2]: área 2k = 1, k = 0,5; F(x) = x²/4; mediana √2 ≈ 1,41; E(X) = 4/3; E(X²) = ∫ x²·0,5x dx = 2, logo Var = 2 − 16/9 = 2/9 (o atalho E(X²) − [E(X)]² vale também no contínuo). **Uniforme** em (a, b): `f(x) = 1/(b − a)`; `P(m < X < n) = (n − m)/(b − a)`; `F(x) = (x − a)/(b − a)`; `E = (a + b)/2`; `Var = (b − a)²/12`. Em (2, 10): E = 6, Var ≈ 5,33, P(4 < X < 7) = 3/8. Dadas média m e variância V: a + b = 2m e b − a = √(12V).

### Bernoulli e binomial
**Bernoulli**: um ensaio com sucesso (1, probabilidade p) ou fracasso (0, q = 1 − p): `P(X = x) = pˣ·q¹⁻ˣ`, E = p, Var = p·q (máxima, 0,25, em p = 0,5). **Binomial** Bin(n, p): número de sucessos em **n ensaios independentes** com p constante (soma de n Bernoullis): `P(X = k) = C(n, k)·pᵏ·qⁿ⁻ᵏ`, em que C(n, k) conta as ordens dos k sucessos. `E = n·p`; `Var = n·p·q` (sempre menor que a média). Exemplo: n = 4, p = 0,5: P(X = 2) = 6/16 = 0,375; E = 2; Var = 1. **Pelo menos um**: 1 − qⁿ (aqui 15/16). "No máximo m" soma de 0 a m; "pelo menos m" = 1 − P(X ≤ m − 1); "entre a e b" = P(X ≤ b) − P(X ≤ a − 1). Com n = 4 e p = 0,5: P(X ≥ 3) = 1 − P(X ≤ 2) = 1 − 11/16 = 5/16. **Problema inverso**: `q = Var/E`, p = 1 − q, `n = E/p` (E = 12, Var = 3 → q = 0,25, p = 0,75, n = 16). Forma: p = 0,5 simétrica em n/2; p < 0,5 assimetria positiva; p > 0,5 negativa; P(X = k com p) = P(X = n − k com 1 − p). Moda: parte inteira de (n + 1)·p, quando não inteiro.

### Geométrica, binomial negativa e hipergeométrica !cai !wide
| Modelo | Quando usar | Fórmula | Média e variância |
|---|---|---|---|
| **geométrica** | ensaios até o **1º sucesso** (X = 1, 2, …) | `P(X = k) = qᵏ⁻¹·p` | E = 1/p; Var = q/p² |
| **binomial negativa** (Pascal) | ensaios até o **k-ésimo sucesso** (x = k, k + 1, …) | `C(x − 1, k − 1)·pᵏ·qˣ⁻ᵏ` (o último ensaio é o k-ésimo sucesso) | E = k/p; Var = k·q/p² |
| **hipergeométrica** | amostra de n **sem reposição** de população N com S sucessos | `C(S, k)·C(N − S, n − k)/C(N, n)` | E = n·S/N; Var = n·p·q·(N − n)/(N − 1), p = S/N |

**Geométrica**: contando os **fracassos** antes do sucesso (Y = 0, 1, …), E = q/p e a variância continua q/p². Desvio padrão < média. Atalho `P(X ≥ k) = qᵏ⁻¹`; **falta de memória**: P(X > s + t | X > s) = P(X > t) (o passado não muda o futuro; única discreta assim). Exemplo p = 0,2: E = 5, Var = 20, P(X ≥ 4) = 0,8³ = 0,512. **Binomial negativa** com k = 1 é a geométrica; é a soma de k geométricas independentes; contando fracassos, E = k·q/p. **Hipergeométrica**: retiradas dependentes; k vai de máx(0, n − (N − S)) a mín(n, S); o fator (N − n)/(N − 1) < 1 reduz a variância; com N muito grande vira binomial. Lote finito sem modalidade declarada: presuma sem reposição. Exemplo N = 10, S = 4, n = 3: P(X = 2) = 6·6/120 = 0,3; E = 1,2. **Diagnóstico**: n fixo, binomial (com reposição) ou hipergeométrica (sem); até o 1º sucesso, geométrica; até k sucessos, binomial negativa; contagem num intervalo com taxa λ, Poisson.

### Poisson e exponencial !wide
**Poisson** Po(λ): número de ocorrências raras e independentes num intervalo contínuo de tempo ou espaço, com taxa média λ. `P(X = k) = e^(−λ)·λᵏ/k!`, k = 0, 1, 2, … **E = Var = λ** (equidispersão), DP = √λ, assimetria positiva 1/√λ. Atalhos: P(0) = e^(−λ); P(1) = λ·e^(−λ); pelo menos um = 1 − e^(−λ). Moda: parte inteira de λ (λ inteiro: duas modas, λ e λ − 1). Mudou o intervalo, mude a taxa na proporção: 2 chamadas por hora = 1 por meia hora. Soma de Poisson independentes é Poisson com λ somado. Aproxima a binomial com n grande e p pequeno, `λ = n·p` (1.000 peças com defeito de 0,2% → λ = 2). Exemplo λ = 2: P(0) = e⁻² ≈ 0,135; P(≥ 1) ≈ 0,865. **Exponencial** (taxa λ por unidade de tempo): tempo de espera até a ocorrência ou falha; é a contrapartida contínua da Poisson. `f(x) = λ·e^(−λx)`; `P(X ≤ x) = 1 − e^(−λx)`; sobrevivência `P(X > x) = e^(−λx)`; **média = DP = 1/λ**, Var = 1/λ², **CV = 1**; falta de memória P(X > s + t | X > s) = P(X > t); o mínimo de exponenciais independentes é exponencial com as taxas somadas (duas lâmpadas com λ = 0,1 e 0,2 por hora: a primeira falha tem λ = 0,3, média 3,3 h). Sem memória: um equipamento que já funcionou 100 h tem a mesma chance de durar mais 20 h que um novo. Exemplo: vida média 10 h (λ = 0,1): P(durar mais de 20 h) = e⁻² ≈ 0,135. **Famílias**: mistura de lotes = probabilidade total ponderada (λ de cada lote = 1/média do lote); soma de n exponenciais de taxa λ = **Erlang** (CV = 1/√n); **gama** (α, β): E = α/β, Var = α/β², com α = 1 é a exponencial.

### Normal e padronização
A normal N(μ, σ²) é um sino **simétrico** em torno de μ: média = mediana = moda; área total 1; a curva se aproxima do eixo sem tocá-lo; pontos de inflexão em μ − σ e μ + σ; ponto isolado tem probabilidade 0. **Padronização** `Z = (X − μ)/σ` leva à normal padrão N(0, 1) (média 0, desvio 1) e mede a distância à média em desvios padrão; volta: `x = μ + z·σ` (percentil 95 de μ = 70, σ = 10: 70 + 1,645·10 ≈ 86,5). A tabela comum dá a área de 0 a z: `P(Z > z) = 0,5 − área`; extremos em lados opostos da média: **some** as áreas; do mesmo lado: **subtraia**. Exemplo: μ = 70, σ = 10, P(X > 85): z = 1,5, área 0,4332, resposta 0,0668. Inverso: se μ = 70 e 2,5% passam de 89,6, então z = 1,96 e σ = 19,6/1,96 = 10. Entre dois valores: P(60 < X < 85) = área até z = 1 (0,3413) + área até z = 1,5 (0,4332) = 0,7745, pois estão em lados opostos. Referências: ±1,96 encerra 95% (2,5% em cada cauda); de 0 a 3 a área é 0,4987. **Regra empírica**: cerca de 68% em μ ± σ (16% em cada cauda), 95% em μ ± 2σ, 99,7% em μ ± 3σ. Soma de normais independentes é normal: médias somam e variâncias somam; na diferença as médias se subtraem e as variâncias **ainda somam** (N(10, 9) e N(20, 16): soma N(30, 25), diferença N(−10, 25)).

### Teorema central do limite e correção de continuidade
**Teorema central do limite (TCL)**: a soma Sₙ de n variáveis i.i.d. com média μ e variância σ² finitas, padronizada, tende à normal padrão, **qualquer que seja a distribuição original**; para n grande, `Sₙ ≈ N(n·μ, n·σ²)` e a média amostral ≈ N(μ, σ²/n). Exemplo: σ = 20 e n = 100 → a média amostral tem desvio (erro padrão) 20/10 = 2; vale mesmo que a população não seja normal. Soma: 50 caixas i.i.d. de média 20 kg e σ = 4 kg pesam juntas ≈ N(1.000, 800), desvio √800 ≈ 28,3 kg. **Binomial pela normal**: μ = n·p e σ² = n·p·q, se n·mín(p, q) > 5. **Correção de continuidade** (discreta aproximada por contínua): alargue cada limite inteiro em 0,5: `P(a ≤ X ≤ b) ≈ P(a − 0,5 < Y < b + 0,5)`; P(X ≥ k) vira P(Y > k − 0,5); P(X ≤ k), P(Y < k + 0,5). Exemplo: n = 100, p = 0,5 → μ = 50, σ = 5; P(X ≥ 55) ≈ P(Y > 54,5), z = 0,9.

### Distribuições amostrais: qui-quadrado, t e F
Todas nascem de normais padrão Z independentes e dependem de graus de liberdade (gl). **Qui-quadrado** com k gl: soma de k quadrados `Z₁² + … + Zₖ²`; só valores ≥ 0, assimétrica à direita; média k, variância 2k; com k = 2 é a exponencial de média 2. **t de Student** com k gl: `T = Z/√(Q/k)` (Q qui-quadrado independente de Z); simétrica em 0, caudas mais pesadas que a normal, Var = k/(k − 2) para k > 2; com k = 1 é a Cauchy (sem média nem variância); tende à normal quando k cresce. **F de Snedecor**: `F = (Q₁/k₁)/(Q₂/k₂)`, razão de qui-quadrados independentes sobre seus gl; média k₂/(k₂ − 2), que só depende do gl do denominador; se F ~ F(k₁, k₂), 1/F ~ F(k₂, k₁); e **T² ~ F(1, k)**. Exemplo: qui-quadrado com 10 gl tem média 10 e variância 20; t com 5 gl tem variância 5/3 ≈ 1,67 (maior que a 1 da normal padrão); F(4, 12) tem média 12/10 = 1,2.

### Quadro: distribuições, médias e variâncias
| Distribuição | Quando usar | E(X) | Var(X) |
|---|---|---|---|
| Bernoulli | um ensaio, sucesso ou fracasso | p | p·q |
| binomial | sucessos em n ensaios com reposição | n·p | n·p·q |
| hipergeométrica | sucessos em n retiradas sem reposição | n·S/N | n·p·q·(N − n)/(N − 1) |
| geométrica | ensaios até o 1º sucesso | 1/p | q/p² |
| binomial negativa | ensaios até o k-ésimo sucesso | k/p | k·q/p² |
| Poisson | ocorrências num intervalo, taxa λ | λ | λ |
| uniforme contínua | qualquer ponto de (a, b) igualmente provável | (a + b)/2 | (b − a)²/12 |
| exponencial | tempo de espera, taxa λ | 1/λ | 1/λ² |
| normal | sino simétrico; somas grandes (TCL) | μ | σ² |
| qui-quadrado com k gl | soma de k normais padrão ao quadrado | k | 2k |

> [!foco] Primeiro o modelo, depois a fórmula
> Pergunte: conto sucessos em n fixo (binomial ou hipergeométrica), espero o 1º ou o k-ésimo sucesso (geométrica ou binomial negativa), conto eventos numa taxa (Poisson), meço tempo de espera (exponencial) ou somo muitas parcelas (normal pelo TCL)?

### Não confunda
- **E(X²) × Var(X)**: a variância é E(X²) menos [E(X)]²; não pare em E(X²).
- **Var(X + Y) × Var(X − Y)**: independentes, as duas são Var(X) + Var(Y); a diferença não subtrai variâncias.
- **Somar × multiplicar constante**: somar desloca a média e não muda a variância; multiplicar por a multiplica a variância por a².
- **Moda × probabilidade da moda**: a moda é o valor de x, não o P(x).
- **Covariância zero × independência**: independentes têm Cov = 0; Cov = 0 não garante independência.
- **Binomial × hipergeométrica**: com reposição (p constante) × sem reposição (variância com fator (N − n)/(N − 1)).
- **Geométrica (ensaios) × (fracassos)**: médias 1/p e q/p; a variância q/p² é a mesma.
- **Poisson × exponencial**: Poisson conta ocorrências (E = Var = λ); exponencial mede o tempo entre elas (média 1/λ).
- **P(X ≥ k) × P(Y > k − 0,5)**: na correção de continuidade, "pelo menos k" recua meia unidade.
- **Normal × t**: a t tem caudas mais pesadas e usa gl; com muitos gl vira a normal.
