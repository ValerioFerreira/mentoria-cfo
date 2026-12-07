# Segunda fila (FIXACAO ALTA e DUVIDA MEDIA) — Estatística

## `estatistica/distribuicao-exponencial`
- CORRIGIDO [FIXACAO ALTA] tec_1430100: comentário e notas eram de outra questão (média e variância) — prova: enunciado no _pdf.json; OpenStax Introductory Statistics 2e cap. 5 e 11 (exponencial e Poisson; F como razão de qui-quadrados) — comentário e notas refeitos sobre Weibull/F/Poisson/normal/exponencial (gabarito A).
- CORRIGIDO [FIXACAO ALTA] tec_624619: comentado como sobrevivência quando pede a acumulada — prova: enunciado e fórmulas das alternativas (imagens) no _pdf.json; F(x) = 1 − e^(−λx) (OpenStax 2e §5.3) — comentário e notas refeitos (B = 1 − e^(−λx)).
- RETIRADA [FIXACAO ALTA] tec_1420213: alternativas A e E corrompidas na extração e densidade partida no enunciado (conta conferida: mediana 10 ⇒ média 10/ln 2, gabarito D coerente, mas o texto servido é defeituoso). Seção ficou com 2 questões (validador avisa: menos de 3).

## `estatistica/anova-regressao-linear-coeficientes-determinacao`
- RETIRADA [FIXACAO ALTA] tec_3104091: tabela ANOVA incoerente (g.l. 2 + 3 ≠ 6) e valor p impresso 0,299 não confere com F = 2,57 em (2, 3) g.l. (scipy: p ≈ 0,224); com p ≈ 0,224 a alternativa C (gabarito) é falsa.
- RETIRADA [FIXACAO ALTA] tec_1014371: conta refeita (scipy: F = 2,499 com (2, 2) g.l., p = 0,286, confere com a tabela); a alternativa E (gabarito) diz que H₀ não é rejeitada para qualquer nível < 30%, mas é rejeitada entre 28,6% e 30%; as demais são falsas, então não há resposta correta. Seção ficou com 1 questão (validador avisa).

## `estatistica/composicao-exponenciais-familias-relacionadas`
- RETIRADA [FIXACAO ALTA] tec_2018776: se Y = ln(X) é normal, X é lognormal (https://en.wikipedia.org/wiki/Log-normal_distribution; NIST e-Handbook §1.3.6.6.9), mas o gabarito C rotula a densidade lognormal como "Weibull" e a B ("Lognormal") traz o expoente 2 impresso como fator; nenhuma alternativa correta como servida. Seção ficou com 2 questões (validador avisa).

## `estatistica/distribuicao-frequencias-classes`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_001_09cecd: comentário e notas de outra questão (amplitude 8) contradiziam o gabarito B — prova: enunciado no _pdf.json; conta refeita (h = 10, AT = 60 − 20 = 40, PM da 3ª classe = 45) — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_002_db7ec4: comentário e notas de outra questão (ponto médio 25) — prova: enunciado no _pdf.json; conta refeita (45 ± 5 = 40 e 50; classe seguinte com PM 55) — comentário e notas refeitos.

## `estatistica/distribuicao-normal-normal-padrao`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_284_fa89c0: comentário e notas de outra pergunta (área 0,4772) — prova: enunciado no _pdf.json; z = (86 − 70)/8 = 2 — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_286_23d18e: comentário e notas de outra pergunta (área entre −1 e 1) — prova: enunciado no _pdf.json; P(Z > 1) = 0,5 − 0,3413 = 0,1587 (scipy: 0,15866) — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] tec_2632018: comentário e notas alheios ao nível mínimo — prova: enunciado no _pdf.json; 141 + 1,28 × 10 = 153,8 (scipy: 153,82) — comentário e notas refeitos (gabarito D confere).

## `estatistica/distribuicao-uniforme-continua`
- CORRIGIDO [FIXACAO ALTA] tec_1014372: comentário e notas de outra questão (uniforme fora da família exponencial) — prova: enunciado e fórmulas (imagens) no _pdf.json; normal na forma exponencial com θ = μ, φ = σ², a(φ) = φ, b(θ) = θ²/2 (McCullagh e Nelder; E[Y] = b′(θ), Var = a(φ)b″(θ)) — comentário e notas refeitos (gabarito C confere).
- RETIRADA [FIXACAO ALTA] tec_2173655: enunciado com fórmulas partidas no meio do texto e probabilidades 0,20/0,60/0,20 incompatíveis com a uniforme em [10, 12] (0,25/0,65/0,10); a conta multinomial com os valores dados dá 0,00232, mas o item é incoerente. Seção ficou com 2 questões (validador avisa).

## `estatistica/outros-graficos-representacoes-estatisticas`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_084_d2d247: comentário e notas sobre amplitude interquartil em questão de gráfico polar — prova: enunciado no _pdf.json + a própria seção (gráfico polar para fenômenos cíclicos) — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_085_237d29: comentário e notas sobre barreiras de Tukey em questão de ângulo de setor — prova: enunciado no _pdf.json; (50/200) × 360 = 90 — comentário e notas refeitos.

## `estatistica/transformacao-propriedades-entre-distribuicoes-normais`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_290_43605e: comentário tratava Y = 3X + 5 (média 35) quando o enunciado é 3X − 2 — prova: enunciado no _pdf.json; E(Y) = 28, Var(Y) = 36 — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] tec_1423190: comentário de outro cálculo (peso mínimo/refugo) — prova: enunciado no _pdf.json; 1,0 + 1,28 × 0,05 = 1,064 — comentário e notas refeitos (gabarito A confere).
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_291_d0d692: notas C e E erradas (5 é o desvio-padrão, não "4 − 3"; E não fala em distribuição t) — prova: enunciado no _pdf.json; Var(X − Y) = 16 + 9 = 25 — notas refeitas, comentário mantido.

## `estatistica/conceitos-fundamentais-somas-quadrados-anova`
- RETIRADA [FIXACAO ALTA] tec_788433: gabarito A dá como falsa a 5ª afirmação ("observações independentes entre as amostras"), que é pressuposto do Kruskal-Wallis (independência mútua dentro e entre as amostras) — prova: https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/kruskwal.htm; o próprio comentário admitia "a banca julgou a 5ª falsa". Seção ficou com 2 questões (validador avisa).
- FALSO [DUVIDA MEDIA] tendenciosidade como violação da independência e independência como covariância nula — o texto atual já está certo (corrigido na primeira fila, ver r2/_correcoes/estatistica.md): autocorrelação viola a independência, tendenciosidade afeta a aleatoriedade, e a tabela diz que ausência de autocorrelação é necessária, não suficiente. Nada mudou.

## `estatistica/distribuicoes-amostrais-qui-quadrado-t-student`
- FALSO [FIXACAO ALTA] tec_3037364 e tec_1014348 com comentário de outras questões — já tratado na primeira fila: tec_3037364 tem comentário e notas corretos (conta refeita: 5 + 0,4 = 5,4 e 10 + 0,08 = 10,08, gabarito B; com β como escala a soma daria 15 e 60, fora das alternativas) e tec_1014348 já está em descartes. Nada mudou.
- FALSO [DUVIDA MEDIA] tec_1014348 divide por σ sem índice e repete a fórmula em V e L — questão já retirada na primeira fila. Nada mudou.

## `estatistica/mediana-classes`
- FALSO [DUVIDA MEDIA] transformação linear com ordem ambígua entre somar 3 e acrescer 10% — o exemplo atual já fixa a ordem ("acréscimo de 10% … e, em seguida, aumentou mais 3 minutos"; Y = 1,10 · X + 3) e a conta confere (1,10 × 12 + 3 = 16,2). Nada mudou.
- ADIADO [FIXACAO ALTA] cobertura — nenhuma das seis questões usa mediana em classes ou as propriedades da mediana; escolher questões novas exige o banco.

## `estatistica/variancia-desvio-padrao-variaveis-discretas`
- RETIRADA [FIXACAO ALTA] tec_2987554: conta refeita (soma 677, média 56,42, mediana (56 + 57)/2 = 56,5, amplitude 12, desvio 3,15 populacional / 3,29 amostral); o gabarito C registra mediana 56, e nenhuma alternativa traz todos os valores corretos. Seção ficou com 6 questões.
- CORRIGIDO [DUVIDA MEDIA] menor desvio padrão = maior homogeneidade sem condição — prova: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/coefvari.htm (CV para comparar conjuntos com escalas ou médias muito diferentes) — acrescentada frase na subseção "O Desvio Padrão como Medida de Homogeneidade" e ressalva no item do "Para fixar".

## `estatistica/box-plot`
- CORRIGIDO [FIXACAO ALTA] tec_2903422: comentário e notas de outra questão marcavam C (3 verdadeiras) contra o gabarito A — prova: enunciado no _pdf.json + a própria seção (DIQ = Q3 − Q1, medida de dispersão) — comentário e notas refeitos: só a II é verdadeira.

## `estatistica/comparacao-medias-teste-t-amostras-pareadas`
- CORRIGIDO [FIXACAO ALTA] tec_2920146: comentado como variâncias iguais (variância combinada) contra o enunciado de Aspin-Welch — prova: enunciado e quadro (imagem) no _pdf.json; conta refeita: EP = √(0,55²/20 + 0,40²/30) = 0,14303, t = −13,9828 (com variância combinada daria −14,89); NIST e-Handbook §1.3.5.3 — comentário e notas refeitos (gabarito A confere).
- CORRIGIDO [FIXACAO ALTA] tec_1421140: notas A, B, D e E trocadas (falavam de outras afirmações) — prova: alternativas (imagens) no _pdf.json; NIST e-Handbook §1.3.5.3 (variância conjunta com n₁ + n₂ − 2; Welch com Satterthwaite) — comentário e notas refeitos (gabarito C confere).

## `estatistica/distribuicao-binomial`
- CORRIGIDO [FIXACAO ALTA] tec_2173644: notas C e E genéricas, sem o cálculo do item — prova: enunciado no _pdf.json; C(4, 2) · 0,3² · 0,7² = 0,2646 — notas refeitas (comentário já estava certo; gabarito Certo confere).

## `estatistica/distribuicao-hipergeometrica`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_239_390869: notas B (8/15 é exatamente uma vermelha, não "ao menos uma", que seria 2/3) e E (1/45 é um par específico; C(4, 2)/C(10, 2) é a própria resposta) erradas e A vazia — prova: enunciado no _pdf.json; conta refeita com frações exatas — notas A, B, D e E refeitas (comentário certo; gabarito D confere).

## `estatistica/distribuicao-poisson-eventos-raros-taxa-media`
- RETIRADA [FIXACAO ALTA] tec_2919672: enunciado corrompido ("com parâmetro = 2" sem o símbolo; "aθ média"); a conta confere com o gabarito C (1 − 3e⁻² = 0,593994; σ = √2 = 1,41421), mas o texto servido é defeituoso (regra de 26/11/2026). Seção ficou com 2 questões (validador avisa).

## `estatistica/funcao-distribuicao-acumulada-mediana-moda`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_255_b00583: comentário e notas tratavam da mediana (F(Md) = 0,5) em questão que pede P(1 < X < 3) — prova: enunciado no _pdf.json; conta refeita com frações: F(3) − F(1) = 9/16 − 1/16 = 0,50 (gabarito C confere) — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_254_5f3339 (conferência de todas as questões): nota E dizia que 0,72 é densidade × acumulada (1,2 × 0,36 = 0,432); 0,72 = 2 × 0,36 (esquecer o 1/2 da primitiva) — nota E refeita. As demais (257, 258) e as contas do texto (4x³: 0,0625 e 0,4080; 6x(1 − x): F(0,5) = 0,5) conferem.

## `estatistica/media-dados-classes-media-geometrica`
- RETIRADA [FIXACAO ALTA] tec_3599021: dado impossível no enunciado (0,7 gol/partida em 8 partidas = 5,6 gols; segundo turno 8,96 gols); a conta formal confere com o gabarito A (14,56/16 = 0,91), mas o enunciado é defeituoso (regra de 26/11/2026). Seção ficou com 1 questão (validador avisa).
- Conferência das contas: tec_3611913 (4 × 65 − 185 = 75 min, gabarito A; notas conferem) e texto (940/40 = 23,5; mudança de variável −6/40 → 23,5; 4,67³ × 100 ≈ 10 160; 4 · 32² = 4 096 = 16³; 1,25 · 1,80 = 2,25 = 1,5²) sem erro.

## `estatistica/medidas-tendencia-central-esperanca-matematica`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_198_076347: nota C atribuía 11 a "subtrair a constante antes de multiplicar", que dá 3 · (5 − 2) = 9 — prova: enunciado no _pdf.json; E(3X − 2) = 3 · 5 − 2 = 13 (gabarito D confere) — notas B e C refeitas sem inventar origem para 12 e 11.
- Conferência das contas: mentoria_mcn_estatistica_197_ef4e1c (0,3 + 0,8 + 0,6 = 1,7, gabarito E) e texto (dado 21/6 = 3,5; tabela 1,35; jogo 18 − 16 = 2; decisões 70 × 74; k = 0,40 e E(X) = 2,60; E(W) = 13) sem erro.

## `estatistica/quartis`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_103_8644ad: nota C dizia que 14 abriga a mediana — prova: enunciado no _pdf.json + convenção da própria seção (acumulada igual ao corte → média com o valor seguinte); conta refeita (numpy): 20ª = 12, 21ª = 14, mediana 13; Q1 (posição 10) = 12, gabarito B confere; Q3 (posição 30) = 14 — nota C refeita.
- Conferência das contas: tec_624616 (F-V-F-V) e tec_3616113 (C) conferem; texto (rol de 16: 19,5 / 21,5 / 24,5; filhos 0,5 / 1 / 2; classes 55 / 68,57 / 82 kg) sem erro. Convenção da seção para dados pontuais: corte k·n/4 e média com o valor seguinte quando a acumulada coincide (o texto já avisa que há outras convenções).

## `estatistica/representacao-grafica-distribuicoes-frequencias`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_007_8ff071: comentário e notas tratavam da ogiva e de outros gráficos (nota E "ogiva de Galton" na alternativa sobre o histograma) — prova: enunciado no _pdf.json + a própria seção (retângulos contíguos com base na amplitude da classe) — comentário e notas refeitos (gabarito E confere).
- Conferência das contas: tec_3407064 (histograma, E) confere; texto (densidade 30/1000 = 0,03, área 30; fr = 30/150 = 0,2, densidade relativa 2 · 10⁻⁴) sem erro.

## `estatistica/soma-variaveis-teorema-central-limite-correcao`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_298_54e7d0: notas falavam de outras afirmações (A "variância 50", C "aproximação inválida", E "uniforme") — prova: enunciado no _pdf.json; média 100 · 0,5 = 50, variância 100 · 0,5 · 0,5 = 25 (gabarito B confere) — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_301_ccb931: notas e comentário tratavam da correção de continuidade e de "n menor que dez", fora das alternativas — prova: enunciado no _pdf.json; OpenStax Introductory Statistics 2e §7.4 (n·p e n·q ≥ 5) — comentário e notas refeitos (gabarito B confere).
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_302_82972a: notas B, C e E de outras afirmações (Poisson, variância crescente, só contínuas) — prova: enunciado no _pdf.json; OpenStax §7.2 (média μ, desvio σ/√n) — notas refeitas (gabarito D confere).
- CORRIGIDO (conferência do texto): o quadro "atenção" dizia que somar variâncias "requer independência estrita", contra a tabela da própria seção (basta covariância nula) — frase ajustada. Contas refeitas (scipy): P(Z > 1,19) = 0,1170 (binomial exata 0,1184); 64 binomiais: P(Z > 1,29) = 0,0985, exata 0,0990, sem correção 0,1056; tabela de aproximações (25, 32, 75) confere.
- CORRIGIDO (neutralidade): exemplo da blitz citava a corporação; trocado por "uma equipe de fiscalização rodoviária".

## `estatistica/testes-hipoteses-media-teste-t-student`
- CORRIGIDO [FIXACAO ALTA] tec_1420217: comentário genérico sobre teste t de "salários" e notas sem relação com as alternativas — prova: enunciado no _pdf.json; z = (14 − 13)/(10/√400) = 2 > 1,64 (scipy: p = 0,0228) — comentário e notas refeitos (gabarito D confere).
- CORRIGIDO [FIXACAO ALTA] tec_1423239: comentário e notas de um teste de conformidade, em questão que pede σ a partir do erro-padrão — prova: enunciado no _pdf.json; σ = 2 × √64 = 16 (gabarito A confere) — comentário e notas refeitos.
- CORRIGIDO [FIXACAO ALTA] tec_2990169: notas A ("usa Z") e C ("20 graus de liberdade") não descreviam as alternativas — prova: enunciado no _pdf.json; t = 9/(2/√20) = 20,1246, gl = 19, p ≈ 1,4 · 10⁻¹⁴ (gabarito B confere) — notas refeitas (valor de t e conclusões contraditórias de C, D e E).
- Conferência das contas do texto: z críticos (1,282/1,645/1,960/2,326/2,576), intervalo 980,4 a 1 019,6, z = 16,25, t(10) = 2,228, exemplo dos projéteis (t = −2,00; t crítico −1,753 com 15 gl) conferem (scipy).

## `estatistica/testes-hipoteses-proporcoes-distribuicao-binomial`
- RETIRADA [FIXACAO ALTA] tec_1422118: o enunciado traz P(Z ≤ 2,4) = 0,0082 (o correto é 0,9918; 0,0082 é a cauda superior — scipy) e não fixa o nível de significância; com valor-p 2 × 0,0082 = 0,0164, a alternativa B (gabarito) só vale para alfa > 0,0164 e a A seria a resposta a 1% (regra de 26/11/2026). Seção ficou com 1 questão (validador avisa).
- Conferência das contas: tec_1422020 (α = 1/256 = 0,0039; β = 175/256 = 0,6836; gabarito C) e texto (z = 2,04 com EP 0,0245; EP 0,00626; moeda α = 1/8; válvulas α = 13/256 ≈ 0,0508, poder 189/256 ≈ 0,7383, β = 67/256) sem erro.

## `estatistica/tipos-erros-funcao-potencia-distribuicoes-uniformes`
- RETIRADA [FIXACAO ALTA] tec_480608: duas respostas — a D (gabarito, dualidade intervalo de confiança × teste bilateral) está certa, e a E ("os erros tipo I e II são minimizados simultaneamente conforme se expande a amostra") é afirmada por Walpole e Myers (Probability and Statistics for Engineers and Scientists, citado em https://communities.sas.com/t5/Statistical-Procedures/Statistics/td-p/268472) e pela própria seção (linha "A única maneira técnica de reduzir simultaneamente alfa e beta…"); a nota E não a refutava (regra de 26/11/2026). Seção ficou com 2 questões (validador avisa).
- Conferência das contas: tec_3844077 (C) e tec_3638414 (E) conferem; exemplo das uniformes (α = 2/10 = 0,20; β = 4/10 = 0,40; poder 6/10 = 0,60) sem erro.

## `estatistica/variancia`
- RETIRADA [FIXACAO ALTA] tec_2629340: duas respostas — média 7 e soma dos quadrados dos desvios 58 (numpy); o enunciado não diz se os tempos são amostra ou população e traz 58/5 (populacional, B) e 58/4 (amostral, C, gabarito); Bussab & Morettin (cap. 3) usam divisor n na variância descritiva, outros autores n − 1 (regra de 26/11/2026). Seção ficou com 2 questões (validador avisa).
- Conferência das contas (numpy): mentoria 113 (40/5 = 8) e 116 (20 − 16 = 4) conferem; texto (oito tempos 794 → 99,25 e 113,43; 10–18 → 8 e 10; tabela 24 → 1,2 e 1,263; classes 6 000 → 120 e 122,45; filhos 64 → 1,6 e 1,64; estaturas 960 → 24 e 24,62; 9 × 99,25 = 893,25) sem erro. A seção apresenta as duas convenções (N e n − 1).

## `estatistica/variancia-soma-covariancia`
- CORRIGIDO [FIXACAO ALTA] mentoria_mcn_estatistica_218_706c4a: notas A ("não elevar ao quadrado", que daria 2 · 4 + 3 · 5 = 23) e D ("subtrair variâncias", que daria 16 − 45 = −29) não geravam 19 e 31 — prova: enunciado no _pdf.json; Var(2X − 3Y) = 4 · 4 + 9 · 5 = 61 (gabarito C confere); 19 = 4 + 3 · 5, 41 = 16 + 5², 31 = 16 + 3 · 5, 29 = 45 − 16 — notas A, B, D e E refeitas.
- Conferência das contas: mentoria 219 (9 + 16 − 6 = 19, notas conferem) e texto (37, 13, 108; Cov = −3 e ρ = −0,25; 21 e 61; Var(T) = 10; CVs 0,20/0,50 e 0,20/0,40) sem erro.

## `estatistica/analise-variancia-anova-regressao-multipla`
- CORRIGIDO [DUVIDA MEDIA] EQM com divisor n e QMT com sentido diferente do de outra seção — prova: https://openstax.org/books/introductory-statistics-2e/pages/13-2-the-f-distribution-and-the-f-ratio (quadrado médio = soma de quadrados / graus de liberdade) (MS_within = SS_within/(n − k), aberto nesta execução) — divergência de nomes: a pegadinha e o "Para fixar" passam a chamar SQR/n de estimativa de máxima verossimilhança ("alguns autores a chamam de EQM") e avisam que nas tabelas de ANOVA o quadrado médio do erro (QME, MSE) é o QMR; frase após a tabela avisa que QMT aqui é total e, na ANOVA de grupos, costuma ser de tratamentos. Diagrama do mapa: "Modelo Válido" e "Regressores Conjuntamente Nulos" trocados por "modelo significativo" e "sem evidência de que os regressores expliquem Y" (não rejeitar H₀ não prova coeficientes nulos).
- CORRIGIDO (didática, ligado ao achado): apagado o parágrafo ininteligível de "nomenclaturas" (yiyi, sqtsqr, glequacao, fcritico) e o "(ou fcritico)" da regra de decisão; neutralizada a frase "cobradas em concursos".
- CORRIGIDO (conferência das questões) mentoria_mcn_estatistica_322_84b44b: notas A e B não descreviam os valores (2,86 = 63/22 esquece o intercepto) e E usava "EQM" — notas A, B, D e E refeitas (gabarito C: 63/21 = 3,00).
- Conferência das contas (scipy): exemplo SQR 8, SQM 52, QMR 2,67, R² 0,867, F = 9,75 contra F(0,05; 2, 3) = 9,552 (p = 0,0487); tec_2775133 (gl 3 e 17, E) e mentoria 323 (30 − 5 = 25, D) conferem.

## `estatistica/correlacao-parcial-autocorrelacao`
- CORRIGIDO [DUVIDA MEDIA] generalizações sobre Gauss-Markov, efeito na variância, relação espúria e independência dos resíduos — prova: https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class07-prep-b.pdf (covariância nula sem independência, fonte da auditoria) e o próprio raciocínio de MQO (o viés dos erros-padrão sob autocorrelação depende da autocorrelação do regressor) — tabela: "subestima/superestima variância dos erros" virou "erros-padrão de MQO tendem a ficar subestimados (sobretudo se o regressor também for autocorrelacionado)/podem ficar superestimados (depende do regressor)"; linha "Nula" ressalva que as demais premissas de Gauss-Markov são verificadas à parte; quadro "atenção" passa a dizer que a premissa é dos erros (não correlacionados; independentes no modelo normal) e que os resíduos só a verificam; "Redução acentuada" e o item do "Para fixar" admitem relação espúria ou mediada por Z; nó do mapa "Testa independência" → "Verifica autocorrelação".
- CORRIGIDO (conferência das questões) mentoria_mcn_estatistica_316_4a138c: nota C atribuía 0,08 a erro na raiz; 0,08 = 0,68 − 0,6 — nota refeita (gabarito B: 0,32/0,64 = 0,50). mentoria 315 (E) confere.
- Conferência das contas (numpy): parcial do exemplo 0,22/0,48 = 0,458; U e V com somas 16, 17, 81, 74, 91 e r = 26,6/√(22,8 · 33,2) = 0,967; exercício 0,50/0,6928 = 0,722 — sem erro. Neutralizada a frase "As bancas de concurso… o candidato experiente".

## `estatistica/regressao-linear-simples-minimos-quadrados-ordinarios`
- CORRIGIDO [DUVIDA MEDIA] rótulo "exogeneidade estrita" para Cov(X, ε) = 0, autocorrelação "sempre subestima" a variância dos coeficientes, mapa "resíduos NÃO somam zero" e itens do "Para fixar" sem a condição do intercepto — prova: https://www.stat.cmu.edu/~cshalizi/mreg/15/lectures/05/lecture-05.pdf (soma nula dos resíduos vem da equação do intercepto; fonte da auditoria) e a própria seção (Σei = n(Ȳ − bX̄) sem intercepto) — pressuposto 4 renomeado "Exogeneidade (X não correlacionada com o erro)" com uma frase sobre a exogeneidade estrita E(εi | X1, …, Xn) = 0; tabela: "MQO perde eficiência e os erros-padrão usuais ficam viesados (em geral subestimados com autocorrelação positiva)"; quadro-resumo: "resíduos não somam, necessariamente, zero"; item do "Para fixar" sobre Ȳ̂ = Ȳ passa a dizer "no modelo com intercepto" (o da soma nula já dizia; ortogonalidade com X e Ŷ vale também sem intercepto).
- Neutralidade: "Quando a banca já fornece" → "Quando o enunciado já fornece"; "indispensável para aprovação" retirado.
- Conferência das contas (numpy): exercício b = 2,10, a = 0,70, Ŷ(6) = 13,30, e3 = 0; exemplo 357 + 0,643 · 200 = 485,6 e resíduo 13,4. Questões tec_674168 (C), tec_674169 (D), tec_1417762 (C) e tec_1420192 (E) conferem com comentários e notas.

## `estatistica/testes-variancia-teste-f-p-valor`
- CORRIGIDO [DUVIDA MEDIA] teste F dado como prévio obrigatório e p-valor como indicador supremo — prova: https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf (princípios 2, 3 e 4: o p-valor sozinho não basta; relatar tudo; testes repetidos invalidam a interpretação) e a própria disciplina (Welch, pareadas e variâncias conhecidas dispensam o F) — o teste F passou a ser "costuma ser usado para decidir entre t combinado e Welch; não é obrigatório", com a observação de que muitos autores preferem Welch direto; regra de decisão sem "terminantemente"/"forte evidência"; "perfeitamente compatíveis" → "compatíveis com H0, o que não prova H0"; tabela de leitura do p-valor sem "rejeição enfática"/"avassaladora"; p-valor limítrofe: em vez de "colher amostras suplementares para confirmação", avisa que repetir o teste com mais dados infla o erro tipo I e que a confirmação deve vir de nova amostra planejada.
- Neutralidade: "explorada com frequência por bancas avaliadoras" → "aparece com frequência em exercícios".
- Conferência das contas (scipy): χ² = 24 × 6,5/4 = 39,0 contra 36,415 (p = 0,0273); F = 3,00 com (10, 15) gl, críticos 2,544/3,060/3,805, p = 0,0270 (entre 0,025 e 0,05); F(0,025; 9, 4) = 8,905 e 1/8,90 = 0,112 — sem erro. Questão tec_1421141 (C, teste F da razão de variâncias) confere com comentário e notas.

## `estatistica/variaveis-aleatorias-discretas-funcao-probabilidade`
- PARCIAL [DUVIDA MEDIA] estimador tratado como valor calculado e estimativas como variáveis aleatórias — prova: OpenStax Introductory Statistics 2e, cap. 8 (https://openstax.org/books/introductory-statistics-2e/pages/8-introduction: estatística amostral como estimador pontual, o valor obtido é a estimativa) e Bussab & Morettin, cap. 11 (estimador é função da amostra, variável aleatória; estimativa é o valor observado) — o item 2 e a tabela já tinham sido corrigidos na primeira fila (regra × valor); faltava a frase "as estimativas amostrais são tratadas como variáveis aleatórias", trocada por "o estimador, visto antes do sorteio da amostra, é uma variável aleatória; cada estimativa é um dos valores que ele pode assumir". O nó do diagrama ("Estimativa Calculada") já estava certo.
- Neutralidade: "Em questões de concurso" → "Em muitos exercícios".
- Conferência das contas: 35/50 = 0,70; k = 10 (0,1 + 0,2 + 0,3 + 0,4 = 1); PG (1/2)/(1 − 1/2) = 1; c = 4/7 com 4/7 + 2/7 + 1/7 = 1 — sem erro. Questões tec_1420405 (C) e mentoria 190 (k = 0,1; 0,3 + 0,4 = 0,7; C) conferem.
