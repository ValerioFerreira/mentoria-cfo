---
tema: "estatistica/regressao-anova"
titulo: "Correlação, regressão e análise de variância"
disciplina: "estatistica"
paginas: 2.65
secoes: ["estatistica/correlacao-linear-pearson", "estatistica/regressao-linear-simples-minimos-quadrados-ordinarios", "estatistica/maxima-verossimilhanca-anova-coeficiente-determinacao", "estatistica/graus-liberdade-estatistica-f-comparacoes-multiplas", "estatistica/anova-regressao-linear-coeficientes-determinacao", "estatistica/correlacao-parcial-autocorrelacao", "estatistica/intervalos-confianca-regressao", "estatistica/analise-variancia-anova-regressao-multipla", "estatistica/conceitos-fundamentais-somas-quadrados-anova", "estatistica/regressao-linear-multipla-formulacao-matricial", "estatistica/problema-especificacao-modelos-regressao"]
---
```mapa
Correlação, regressão e ANOVA
- Correlação → 1
  - −1 ≤ r ≤ 1; r = 0 só nega reta !cai
  - somar constante não muda r !pegadinha
- Reta de mínimos quadrados → 2
  - b = r·sY/sX; a = Ȳ − b·X̄ !decorar
  - passa por (X̄, Ȳ); resíduos somam 0
- Tabela da regressão → 3, 4
  - SQT = SQM + SQR !cai
  - R² = r² e F = t² na simples !cai
- Regressão múltipla → 5, 6
  - gl: k, n − k − 1, n − 1
  - R² ajustado compara modelos
- ANOVA de um fator → 7
  - gl k − 1 e N − k !decorar
  - rejeitou: Tukey diz qual par
```

### Correlação linear de Pearson !cai !wide
O **diagrama de dispersão** (pontos (X, Y) no plano) mostra a forma da relação. O coeficiente de Pearson mede força e sentido da relação **linear**: `r = Cov(X, Y)/(sX·sY)` (Cov: covariância, `Σ(X − X̄)(Y − Ȳ)/(n − 1)`; sX e sY: desvios padrão), sem unidade, sempre entre **−1 e +1** (fora disso, a conta errou). r > 0: crescem juntas; r < 0: uma sobe e a outra desce; perto de ±1, forte; **r = 0 só diz que não há relação linear** (pode haver curva, como Y = X² em X simétrico). É simétrico: r(X, Y) = r(Y, X). **Mudança de origem e escala**: somar ou subtrair constantes não muda r; multiplicar X e Y por constantes de **mesmo sinal** (a·c > 0) preserva r; de **sinais opostos** (a·c < 0) só inverte o sinal (em Fahrenheit ou Celsius, r é o mesmo; com r(X, Y) = 0,7, U = −2X + 3 e V = 5Y dão r(U, V) = −0,7). Correlação **não prova causa**: pode ser espúria, efeito de uma variável oculta. **Correlação parcial** (associação entre X e Y descontada uma terceira Z): `r_XY·Z = (r_XY − r_XZ·r_YZ)/√[(1 − r_XZ²)(1 − r_YZ²)]`; com r_XY = 0,6 e r_XZ = r_YZ = 0,5: (0,6 − 0,25)/0,75 ≈ 0,47. Se cai muito em relação à simples, a relação era espúria ou mediada por Z; se Z não se correlaciona com X nem com Y, a parcial é igual à simples. **Autocorrelação** de defasagem k: correlação da série temporal com ela mesma k períodos atrás, `r_k = Σ(Yₜ − Ȳ)(Yₜ₋ₖ − Ȳ)/Σ(Yₜ − Ȳ)²`; resíduos sem autocorrelação são pressuposto dos testes da regressão.

### Reta de mínimos quadrados (regressão simples) !wide
Modelo da população: `Yᵢ = α + β·Xᵢ + εᵢ` (Y: resposta; X: explicativa; α intercepto, β inclinação; ε: erro aleatório). Reta estimada: `Ŷ = a + b·X`. O método dos **mínimos quadrados ordinários (MQO)** escolhe a e b que minimizam a soma dos quadrados das distâncias **verticais** dos pontos à reta; sob as hipóteses de Gauss-Markov, os estimadores são **BLUE** (melhores estimadores lineares não viesados). Essas hipóteses: erros com média zero, mesma variância e não correlacionados entre si.

| Fórmula | Significado | Quando usar |
|---|---|---|
| `b = (ΣXY − n·X̄·Ȳ)/(ΣX² − n·X̄²)` | inclinação = covariância ÷ variância de X | com as somas dadas na questão |
| `b = r·sY/sX` | mesmo sinal de r | com r e os desvios padrão |
| `a = Ȳ − b·X̄` | intercepto: Ŷ quando X = 0 | sempre depois de b |
| `b = ΣXY/ΣX²` | reta pela origem (sem intercepto, Ŷ = b·X) | só quando o modelo não tem a |

Exemplo 1: X̄ = 4, Ȳ = 10, r = 0,8, sY = 5, sX = 2 → b = 0,8·5/2 = 2; a = 10 − 2·4 = 2; Ŷ = 2 + 2X; para X = 6, Ŷ = 14. Exemplo 2: n = 5, ΣX = 20, ΣY = 50, ΣXY = 230, ΣX² = 90 → X̄ = 4, Ȳ = 10, b = (230 − 200)/(90 − 80) = 3 e a = 10 − 3·4 = −2. Propriedades com intercepto: a reta passa pelo **ponto médio (X̄, Ȳ)**; os resíduos `eᵢ = Yᵢ − Ŷᵢ` **somam zero**; a média dos Ŷ é Ȳ; os resíduos são ortogonais a X e a Ŷ (ΣXᵢ·eᵢ = 0). Na reta pela origem os resíduos não precisam somar zero. A variância do erro é estimada por `s² = SQR/(n − 2)` (dois parâmetros estimados).

### Tabela da regressão, R² e teste F
A variação total de Y se decompõe: `SQT = SQM + SQR`. SQT (total) = Σ(Y − Ȳ)²; SQM (do modelo, explicada) = Σ(Ŷ − Ȳ)²; SQR (dos resíduos, não explicada) = Σ(Y − Ŷ)². Graus de liberdade (gl) na simples: modelo 1, resíduos n − 2, total n − 1 (logo n = gl total + 1). Quadrado médio QM = SQ ÷ gl. **Coeficiente de determinação** `R² = SQM/SQT`, entre 0 e 1: fração da variação explicada pela reta (equivale a `1 − SQR/SQT`); na simples com intercepto, **R² = r²** e |r| = √R², com o sinal de b (R² = 0,64 com b < 0 → r = −0,8). Teste global: H0: β = 0 (X não tem efeito linear); `F = QMM/QMR`, com gl (1, n − 2); na simples **F = t²** (t do teste de b). Exemplo: n = 12, SQT = 200, SQR = 40 → SQM = 160, R² = 0,8, QMR = 40/10 = 4, F = 160/4 = 40. Rejeitar H0 mostra que o modelo é significativo, não que a forma linear é a certa. **Máxima verossimilhança** (erros normais) dá os mesmos a e b do MQO, mas estima a variância por SQR/n (viesada em amostra pequena); o QMR, que divide por n − 2, é o não viesado.

### Inferência nos coeficientes
Os coeficientes variam de amostra para amostra: usa-se a t de Student com o gl do erro (n − 2 na simples; n − k − 1 com k explicativas). **Erro padrão da inclinação**: `s_b = √(QMR/Σ(Xᵢ − X̄)²)`: diminui quando X é mais espalhado. O erro padrão do intercepto cresce quando X̄ se afasta de zero. **Intervalo de confiança** de β: `b ± t·s_b`; se contém o zero, não há efeito linear comprovado. **Teste individual**: `t = b/s_b`, com o sinal de b. Exemplo: b = 2, s_b = 0,5, t crítico 2,2 → intervalo 2 ± 1,1 = [0,9; 3,1], sem o zero; t = 4 > 2,2: X tem efeito. Para um valor X₀: o intervalo da **resposta média** é `Ŷ₀ ± t·√(QMR·[1/n + (X₀ − X̄)²/Σ(Xᵢ − X̄)²])`; o de **predição** de uma observação individual futura tem um "1 +" a mais dentro dos colchetes e por isso é mais largo. Os dois são mais estreitos em X₀ = X̄ (a parcela (X₀ − X̄)² zera) e se alargam à medida que X₀ se afasta da média. P-valor unilateral = metade do bilateral quando o sinal de t concorda com H1 (senão, 1 menos essa metade).

### Regressão múltipla !cai !wide
Uma resposta Y e k ≥ 2 explicativas: cada coeficiente mede o efeito de sua variável **mantidas as outras constantes** (ceteris paribus). Com p = k + 1 parâmetros (incluindo o intercepto): gl do modelo **k = p − 1**, dos resíduos **n − k − 1 = n − p**, total n − 1; `QMM = SQM/k`, `QMR = SQR/(n − p)` (estimador não viesado de σ², a variância do erro); `F = QMM/QMR` com gl (k, n − k − 1) testa H0: β₁ = … = βₖ = 0 contra H1: ao menos um ≠ 0. O F avalia o conjunto; o t, cada variável. Exige n ≥ k + 2. **R²** nunca diminui ao incluir variáveis; o **R² ajustado** `1 − [(n − 1)/(n − k − 1)]·(1 − R²)` = `1 − QMR/QMT` penaliza variáveis e é ≤ R² (n = 20, k = 2, R² = 0,8 → 1 − (19/17)·0,2 ≈ 0,78). **Forma matricial**: `y = Xβ + ε`, X de dimensão n × (k + 1) com a 1ª coluna de uns; `β̂ = (X'X)⁻¹X'y`; `Cov(β̂) = σ²(X'X)⁻¹` (variâncias na diagonal). X'X só se inverte com det ≠ 0, isto é, sem dependência linear entre as colunas. **Multicolinearidade**: correlação forte entre as explicativas; estimativas instáveis. **Especificação**: omitir variável relevante (correlacionada com as incluídas) **vicia** os estimadores, mesmo com amostra grande; incluir variável supérflua mantém-nos não viesados, mas aumenta a variância; omitir é pior. Modelos exponencial e potência linearizam com logaritmo; os intrinsecamente não lineares, não.

### Tabela incompleta: exemplo resolvido
Regressão com n = 25 observações e k = 3 explicativas; a questão dá SQM = 120 e SQT = 180. (1) SQR = SQT − SQM = 60. (2) gl: modelo 3, resíduos 25 − 3 − 1 = 21, total 24. (3) QMM = 120/3 = 40; QMR = 60/21 ≈ 2,86 (estimativa de σ²). (4) F = 40/2,86 ≈ 14, comparado com o F tabelado de gl (3, 21). (5) R² = 120/180 ≈ 0,67. (6) R² ajustado = 1 − (24/21)·(60/180) ≈ 1 − 0,38 = 0,62, menor que o R². Se a questão der só o R² e pedir F, use `F = [R²/k]/[(1 − R²)/(n − k − 1)]`: (0,667/3)/(0,333/21) ≈ 14, o mesmo valor.

### ANOVA de um fator (comparação de médias)
A **análise de variância (ANOVA)** compara as médias de **três ou mais** populações: H0: μ₁ = μ₂ = … = μₖ; H1: ao menos uma difere. Modelo `yᵢⱼ = μ + αᵢ + εᵢⱼ` (μ média geral, αᵢ efeito do tratamento i, ε erro). Pressupostos: erros **independentes, normais e de variância igual** (homocedasticidade); 30 observações não é exigência. `SQTotal = SQTrat + SQErro`: SQTrat (entre grupos) = `Σ nᵢ·(x̄ᵢ − x̿)²` (nᵢ: observações do grupo i; x̿: média geral; com grupos iguais, n·Σ(x̄ᵢ − x̿)²: não esqueça o n); SQErro (dentro dos grupos) = `ΣΣ(xᵢⱼ − x̄ᵢ)²`. Atalho: correção `C = (Σx)²/N`. Com k grupos e N observações: gl tratamento **k − 1**, erro **N − k**, total N − 1 (vale com grupos desiguais). `F = QMTrat/QMErro`, gl (k − 1, N − k); QMErro estima σ². Rejeita se F > F tabelado ou p-valor < α. Exemplo: 3 grupos de 5, SQTrat = 60, SQErro = 48 → QMTrat = 30, QMErro = 4, F = 7,5. Rejeitar só diz que **alguma** média difere: **Tukey** compara todos os pares (diferença mínima significativa `DMS = q·√(QMErro/n)`, q tabelado); **Dunnett**, cada tratamento contra o controle. Em **blocos casualizados** (k tratamentos em b blocos), a variação se divide em tratamento (gl k − 1), blocos (gl b − 1) e erro (gl (k − 1)(b − 1)), e as médias se decidem pelo F do tratamento. Sem normalidade: **Kruskal-Wallis** (usa postos, isto é, a ordem dos valores; supõe distribuições de mesma forma; qui-quadrado com k − 1 gl); para dois grupos, **Mann-Whitney**.

### Quadro: tabelas de ANOVA
| Fonte | Regressão simples | Regressão múltipla (k explicativas) | ANOVA de um fator (k grupos, N observações) |
|---|---|---|---|
| modelo ou tratamento | gl 1 | gl k | gl k − 1 |
| resíduo ou erro | gl n − 2 | gl n − k − 1 | gl N − k |
| total | gl n − 1 | gl n − 1 | gl N − 1 |
| estatística | F = QMM/QMR = t² | F = QMM/QMR | F = QMTrat/QMErro |

> [!foco] Comece pelos graus de liberdade
> Quase toda tabela de ANOVA incompleta se resolve com gl total = n − 1, SQT = SQM + SQR e QM = SQ ÷ gl. Preencha as lacunas nessa ordem e só então calcule F e R².

### Não confunda
- **r × R²**: r (−1 a 1) tem sinal e mede a reta; R² (0 a 1) é a fração explicada; na simples, R² = r².
- **r = 0 × independência**: r = 0 nega só a relação linear; pode haver relação curva.
- **Somar × multiplicar por constante**: somar não muda r; multiplicar por negativo inverte o sinal.
- **Correlação × causalidade**: associação pode vir de variável oculta.
- **QMR × SQR/n**: QMR divide pelos gl dos resíduos (não viesado); SQR/n é a máxima verossimilhança (viesada).
- **R² × R² ajustado**: o R² nunca cai ao incluir variável; o ajustado penaliza e é ≤ R².
- **Teste F × teste t**: F avalia o modelo inteiro; t, cada coeficiente; na simples, F = t².
- **Intervalo de confiança × de predição**: o de predição (valor individual) é mais largo.
- **Omitir × incluir variável demais**: omitir causa viés; incluir supérflua só aumenta a variância.
- **ANOVA rejeitada × qual média difere**: a ANOVA não diz qual; Tukey (todos os pares) ou Dunnett (contra o controle).
