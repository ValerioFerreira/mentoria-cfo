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
