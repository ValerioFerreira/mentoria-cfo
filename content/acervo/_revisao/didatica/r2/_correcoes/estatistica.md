# Correções pós-auditoria — estatística

## `estatistica/distribuicao-poisson-eventos-raros-taxa-media`
- CORRIGIDO [ALTA] tabela chamava p · X de Poisson — prova: https://www.probabilitycourse.com/chapter11/11_1_3_merging_and_splitting_poisson_processes.php (filtragem: a contagem dos retidos é Poisson(pλ); p · X tem suporte em múltiplos de p) — linha da tabela passou a falar da contagem dos eventos retidos.
- CORRIGIDO [ALTA] n · p < 10 como condição suficiente — prova: https://openstax.org/books/introductory-statistics-2e/pages/4-6-poisson-distribution ("probability of success is small" e n grande) — regra exige n grande e p pequeno juntos; tirado "de concursos".
- CORRIGIDO [ALTA] abertura chamava as contagens de contínuas — prova: mesma página OpenStax ("The Poisson distribution is discrete") — "contagens (variáveis discretas) ao longo de um intervalo contínuo".
- DUVIDA [BAIXA] eventos simultâneos/identificação por média e variância — prioridade baixa, não tratada.

## `estatistica/moda-mediana-assimetria-distribuicao`
- CORRIGIDO [ALTA] "média e mediana sempre únicas" — prova: https://www.probabilitycourse.com/chapter3/3_3_0_chapter3_problems.php (mediana discreta pode ser um intervalo) — mediana única só com a convenção do ponto médio.
- CORRIGIDO [ALTA] média = mediana = moda em toda simétrica — prova: https://openstax.org/books/introductory-statistics-2e/pages/2-6-skewness-and-the-mean-median-and-mode e conta (Bin(3; 0,5): P(1) = P(2) = 0,375) — restrito a simétrica unimodal no texto, diagrama, tabela e "Para fixar"; exemplos da Bin(3; 0,5) bimodal e do dado amodal.
- CORRIGIDO [MEDIA] mediana como "duas metades exatas de 0,50" — prova: mesma página do probabilitycourse — "pelo menos metade de cada lado"; metades exatas só no caso contínuo (texto e "Para fixar").
- DUVIDA [BAIXA] ordem das medidas na assimetria sem ressalva — baixa prioridade, não tratada.

## `estatistica/tamanho-amostra-assimetria-curtose`
- CORRIGIDO [ALTA] nível de confiança como probabilidade de o intervalo já construído conter o parâmetro — prova: https://www.itl.nist.gov/div898/handbook/prc/section1/prc14.htm — redefinido como proporção dos intervalos que conteriam o parâmetro em amostragens repetidas.
- CORRIGIDO [ALTA] platicúrtica "mais dispersa" — prova: https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm (curtose = caudas pesadas ou leves em relação à normal) — coluna de interpretação passou a falar de caudas, com frase "curtose não é dispersão".
- CORRIGIDO [MEDIA] n cresce "ao quadrado" também com p(1 − p) — prova: conta n = z²p(1 − p)/E² (linear em p(1 − p)) — linha da tabela separa σ² (média) e p(1 − p) (proporção).
- DUVIDA [BAIXA] ordem moda/mediana/média como regra sem exceção — baixa prioridade, não tratada.

## `estatistica/distribuicao-binomial`
- CORRIGIDO [ALTA] valores 0,729/0,648/0,432/0,665 atribuídos a Bin(6; 0,10) — prova: https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm + conta (P(0) ≈ 0,5314, P(1) ≈ 0,3543) — frase trocada pelos valores corretos.
- CORRIGIDO [ALTA] 0,2772/0,9422/0,972 como acumuladas de Bin(6; 0,6) — prova: mesma página + conta (P(X = 4) ≈ 0,3110; P(X ≤ 4) ≈ 0,7667) — frase trocada pelos valores corretos.

## `estatistica/mediana-classes`
- CORRIGIDO [ALTA] quadro dos 40 pesos escolhia a 3ª classe contra a regra da 1ª classe com fac ≥ n/2 — prova: https://cin.ufpe.br/~cin0142/download/MONITORIA_04.pdf + conta (Md = 60 + (20 − 8)/12 · 10 = 70) — classe mediana passa a ser a 2ª; mostrado que pela 3ª (facant = 20) também dá 70 kg.
- CORRIGIDO [ALTA] parágrafo ininteligível ligando Md = linf à tabela biométrica (163,76 ≠ 162) e a "29, 38, 49 ou 74 observações" — prova: conta da própria seção — frase removida; tirada também a menção a "bancas de concursos".
- CORRIGIDO [MEDIA] ordem ambígua "somar 3 e acrescer 10%" — prova: conta (Y = 1,10 · X + 3 exige multiplicar primeiro) — enunciado reescrito na ordem da fórmula.

## `estatistica/particoes-conjuntos-lemas-kaplansky`
- CORRIGIDO [ALTA] 4 pessoas em 10 cadeiras sem vizinhas = 35 — prova: https://courses.cs.washington.edu/courses/cse312/20su/files/student_drive/1.2.pdf + conta (C(7, 4) = 35 conjuntos de cadeiras; pessoas distintas: 35 · 4! = 840) — exemplo agora separa escolha de cadeiras (35) e resposta com pessoas distintas (840).
- CORRIGIDO [ALTA] "Para fixar" dizia contagem nula se p passa da metade — prova: conta da própria seção (f(5, 3) = 1) — limite corrigido para (n + 1)/2, como já dizia o corpo do texto.

## `estatistica/regressao-linear-simples-minimos-quadrados-ordinarios`
- CORRIGIDO [ALTA] reta pela origem: "Σei = 0 quando X̄ = 0" — prova: https://www.stat.cmu.edu/~cshalizi/mreg/15/lectures/05/lecture-05.pdf + conta (sem intercepto a equação normal dá só ΣXiei = 0; Σei = n(Ȳ − bX̄), com X̄ = 0 vale nȲ) — pegadinha reescrita; tiradas as menções a concurso/bancas no quadro.
- CORRIGIDO [ALTA] exemplo ilegível ("yiabxi", unidade de 836 milhões sem X "confirma" a anulação) — prova: https://openstax.org/books/introductory-statistics-2e/pages/12-3-the-regression-equation — frase trocada: um resíduo isolado não prova nada; Σei = 0 vale somando todos os resíduos da amostra.
- DUVIDA [MEDIA] rótulo "exogeneidade estrita" para Cov(X, ε) = 0 — não tratado (prioridade média; a rigor, exogeneidade estrita é E(ε | X) = 0, mais forte); decisão do revisor.

## `estatistica/teoremas-desigualdade-chebyshev-cantelli`
- CORRIGIDO [ALTA] "Cantelli é mais precisa que metade de Chebyshev" — prova: https://en.wikipedia.org/wiki/Chebyshev%27s_inequality (seção Cantelli) + conta (σ²/(σ² + δ²) < σ²/(2δ²) só quando δ < σ) — texto: Cantelli é sempre menor que σ²/δ²; dividir por dois só vale com simetria. Nota da alternativa B da questão mentoria_mcn_estatistica_270_86d05a ajustada (0,5 não é metade de nada).
- CORRIGIDO [ALTA] roteiro direto com δ = limite superior − μ sem exigir intervalo centrado — prova: mesma página (a desigualdade é sobre |X − μ|) + conta — passo 2 exige intervalo centrado e, se assimétrico, o menor afastamento.

## `estatistica/testes-hipoteses-media-teste-t-student`
- CORRIGIDO [ALTA] escore z em "desvios padrão amostrais" — prova: https://openstax.org/books/introductory-statistics-2e/pages/7-1-the-central-limit-theorem-for-sample-means-averages (desvio padrão de x̄ = σ/√n) — unidade passou a ser o erro padrão da média.
- CORRIGIDO [ALTA] mapa com |estatística| > crítico como regra geral — prova: https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm (região crítica por tipo de H1) — nó do mapa separa bilateral e unilateral (o corpo já separava).

## `estatistica/anova-regressao-linear-coeficientes-determinacao`
- CORRIGIDO [ALTA] rejeitar H0 como prova de que o modelo linear é adequado; "nível de confiança" no lugar de significância — prova: https://online.stat.psu.edu/stat462/node/102/ — H1, fluxograma, mapa e "Para fixar" falam em relação linear significativa; adequação da forma linear se confere nos resíduos.
- CORRIGIDO [MEDIA] "R̄² ≤ R² (exceto se R² = 1)" — prova: https://online.stat.psu.edu/stat462/node/197/ + conta (R² = 1 dá R̄² = 1) — "igual quando R² = 1".
- CORRIGIDO [MEDIA] regressor inútil sempre reduz o R̄² — prova: mesma página + conta (R̄² sobe se e só se QMErro cai, isto é, |t| > 1 do novo coeficiente) — frase reescrita. Exemplo numérico (R² 26,49%, R̄² 22,52%) refeito e conferido.

## `estatistica/composicao-exponenciais-familias-relacionadas`
- CORRIGIDO [ALTA] diferença de exponenciais com taxas distintas chamada de Laplace — prova: https://en.wikipedia.org/wiki/Exponential_distribution (X1 − X2 ~ Laplace só com taxas iguais) + conta da densidade (com taxas distintas, Laplace assimétrica) — texto, pegadinha, mapa, objetivo e "Para fixar" distinguem os dois casos.
- CORRIGIDO [MEDIA] Erlang como sinônimo de hipoexponencial e CV < 1 sem n ≥ 2 — prova: mesma página + conta (CV = 1/√n) — Erlang é caso particular da hipoexponencial; CV < 1 só para n ≥ 2 (tabela, texto, diagramas, "Para fixar").
- CORRIGIDO [MEDIA] Weibull na família exponencial sem exigir forma conhecida — prova: https://en.wikipedia.org/wiki/Exponential_family (Weibull só com k fixo) — frase reescrita.

## `estatistica/soma-variaveis-teorema-central-limite-correcao`
- CORRIGIDO [ALTA] soma de 64 binomiais sem correção de continuidade (0,106) — prova: https://en.wikipedia.org/wiki/Continuity_correction + conta (S ~ Bin(768; 0,25); P(S ≥ 208) exata ≈ 0,0990; com correção z = 15,5/12 ≈ 1,29 → 0,0985; sem correção 0,106) — exemplo refeito com correção; retirada a frase sem sentido sobre "0,9846, 0,9664 e 0,9222". Também corrigidos os erros de digitação "min"/"mi_Y" (μn, μ_Y).
- CORRIGIDO [MEDIA] TCL com soma e média convergindo a normais de parâmetros dependentes de n — prova: https://en.wikipedia.org/wiki/Central_limit_theorem — enunciado pela soma/média padronizada → N(0, 1), com N(nμ, nσ²) como aproximação para n grande (texto, mapa, "Para fixar").
- CORRIGIDO [MEDIA] soma de variâncias "exige independência" — prova: https://www.stat.cmu.edu/~cshalizi/uADA/12/reminders/uncorrelated-vs-independent.pdf (Var(X + Y) = Var X + Var Y + 2Cov) — linha da tabela: basta covariância nula.
- Aviso antigo do validador ("PMPE") não é desta correção.
