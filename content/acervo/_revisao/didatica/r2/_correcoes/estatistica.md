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

## `estatistica/tipos-erros-funcao-potencia-distribuicoes-uniformes`
- CORRIGIDO [ALTA] pegadinha definia erro tipo II como "omissão de reter H0 falsa" (= rejeitar) — prova: https://openstax.org/books/introductory-statistics-2e/pages/9-2-outcomes-and-the-type-i-and-type-ii-errors — agora "deixar de rejeitar (reter) H0 falsa".
- CORRIGIDO [MEDIA] potência unilateral "tende a zero para valores negativos" — prova: https://online.stat.psu.edu/stat415/Lesson10.html — "quando theta fica muito abaixo (acima) de theta_0".
- CORRIGIDO [MEDIA] existência de UMP sem restringir a alternativa unilateral — prova: https://stat210a.berkeley.edu/fall-2025/reader/testing-one-parameter.html (Karlin-Rubin) — texto e tabela limitados a hipóteses unilaterais com RVM; bilateral em geral sem UMP; "exponencial unimodal" → "exponencial de um parâmetro".

## `estatistica/box-plot`
- CORRIGIDO [ALTA] exemplo de 15 dados com Q3 = 70/69 — prova: https://www.itl.nist.gov/div898/handbook/prc/section1/prc16.htm + conta (posição 12 = 72) — Q3 = 72, DIQ = 10, cercas 47 e 87; 98 segue outlier, bigode até 78.
- CORRIGIDO [MEDIA] caixa com "exatamente 50%" — prova: o próprio exemplo {4,4,4,6,8,8,8,12} (7 de 8 na caixa) — "cerca de 50%" no texto, tabela, mapa e "Para fixar".
- FALSO [BAIXA] simetria pela mediana centrada e traços parecidos — leitura usual do box-plot; sem mudança.

## `estatistica/distribuicao-normal-normal-padrao`
- CORRIGIDO [ALTA] variância da normal associada a curvas platicúrticas/leptocúrticas — prova: https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm (normal tem curtose 3 qualquer que seja σ) — variância muda só a largura; toda normal é mesocúrtica.
- CORRIGIDO [MEDIA] células erradas na tabela de z (3,2–3,4) — prova: https://www.itl.nist.gov/div898/handbook/eda/section3/eda3671.htm + conta (scipy norm.cdf) — eram 6 células: 3,26 → 0,4994; 3,32 → 0,4995; 3,38 → 0,4996; 3,46 e 3,48 → 0,4997 (3,36 já arredonda a 0,4996).
- Aviso de cobertura da fonte (0,60) é antigo.

## `estatistica/esperanca-matematica-variancia-covariancia-correlacao`
- CORRIGIDO [ALTA] produto das esperanças e soma das variâncias "só com independência" — prova: https://www.stat.cmu.edu/~cshalizi/uADA/12/reminders/uncorrelated-vs-independent.pdf (E(XY) = E(X)E(Y) + Cov; Var(X+Y) = VarX + VarY + 2Cov) — tabelas e pegadinha: basta Cov(X, Y) = 0; independência é caso particular.
- CORRIGIDO [MEDIA] atalho da simetria exigindo unimodalidade para a média — prova: https://en.wikipedia.org/wiki/Symmetric_probability_distribution (simetria + média existente ⇒ média = mediana = centro; o próprio exemplo da uniforme não é unimodal) — texto, mapa e "Para fixar": unimodalidade só para a moda.

## `estatistica/mediana-dados-simples-agrupados`
- CORRIGIDO [ALTA] "50% abaixo ou igual e 50% acima" falha com empates — prova: https://openstax.org/books/introductory-statistics-2e/pages/2-3-measures-of-the-location-of-the-data — "pelo menos metade ≤ Md e pelo menos metade ≥ Md".
- CORRIGIDO [MEDIA] média = mediana dada como prova de simetria — prova: https://jse.amstat.org/v13n2/vonhippel.html + conta (0, 4, 5, 5, 11: média = Md = 5, assimétrica) — lista e diagrama: "compatível com simetria, não prova"; a ida (simétrica ⇒ média = Md) mantida.
- DUVIDA [BAIXA] frase "teoria clássica consolidada desde 1985" sem referente — não mexido; sugerir remoção ao dono.

## `estatistica/permutacoes-especiais-arranjos-combinacoes`
- CORRIGIDO [ALTA] colar contado por (n − 1)! — prova: https://ximera.osu.edu/math/combinatorics/combinatoricsBook/combinatoricsBook/combinatorics/circularPermutations/circularPermutations — colar saiu dos exemplos de (n − 1)!; nova frase: objeto que pode ser virado vale (n − 1)! / 2 (n ≥ 3).
- CORRIGIDO [MEDIA] auditoria com veto a parentes tratada como desarranjo — prova: https://dlmf.nist.gov/26.13 (Dn conta só a ausência de pontos fixos) — exemplo reduzido a "ninguém analisa o próprio relatório", com aviso de que restrições extras mudam a contagem.

## `estatistica/problema-especificacao-modelos-regressao`
- CORRIGIDO [ALTA] "Para fixar": intrinsecamente não lineares "podem ser linearizados" — prova: https://docs.tibco.com/data-science/GUID-62306CFC-BAC7-49A3-87DF-D8C408787C99.html — agora: os intrinsecamente lineares (exponencial, potência) linearizam; os intrinsecamente não lineares não.
- CORRIGIDO [MEDIA] variância maior na superespecificação atribuída só aos graus de liberdade — prova: https://online.stat.psu.edu/stat462/node/180/ (Var(bj) = σ²/[SQTj(1 − Rj²)]) — texto e comentário de mentoria_mcn_estatistica_325_b70b13: inflação vem da correlação com os relevantes; graus de liberdade pesam em σ² e nos testes.
- CORRIGIDO [ALTA, era DUVIDA] exercício: θ1 > 0 tirado de correlação simples positiva, θ chamado de correlação, "subestimaria a idade" sem base — prova: conta (simulação: corr(X1, X2²) = 0,91 com θ1 ≈ 0,002 quando X1 = 5·X2 + ruído) — θ definido como coeficiente da regressão auxiliar; premissa do exercício passa a dar θ1 > 0; nota de que correlação simples não basta; conclusão sobre a idade refeita.
- Aviso antigo: fixação com 2 questões.

## `estatistica/propriedades-variancia-covariancia-correlacao`
- CORRIGIDO [ALTA] "variâncias nunca se subtraem, sempre se somam" sem a condição de covariância nula — prova: https://www.probabilitycourse.com/chapter5/5_3_1_covariance_correlation.php (Var(X ± Y) = VarX + VarY ± 2Cov) — texto, pegadinha, diagrama e mapa condicionados a independência/covariância nula, com a fórmula geral.
- CORRIGIDO [MEDIA] recíproca "só para binárias" — prova: https://www.probabilitycourse.com/chapter5/5_3_2_bivariate_normal_dist.php — quadro, tabela e "Para fixar" incluem a normal bivariada.
- FALSO [BAIXA] faixas de intensidade da correlação e leitura da covariância — convenção didática; sem mudança.
- Aviso antigo: fixação com 2 questões.

## `estatistica/regressao-linear-multipla-formulacao-matricial`
- CORRIGIDO [ALTA] posto completo definido só contra "função linear exata de outra variável" — prova: https://arxiv.org/pdf/1910.14590 (definição de posto: nenhuma coluna é combinação linear das demais) — "combinação linear exata de uma ou várias, incluindo a constante; X tem posto k + 1 e X'X é invertível".
- CORRIGIDO [MEDIA] erros com covariância nula declarados independentes — prova: https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class07-prep-b.pdf — "não correlacionados"; com erros normais coincidem.
- Aviso antigo: fixação com 2 questões.

## `estatistica/probabilidade-geometrica-normas-amostragem`
- CORRIGIDO [ALTA] sinal "?" atribuído ao IBGE e "-0" omitido — prova: https://biblioteca.ibge.gov.br/visualizacao/livros/liv23907.pdf (Normas de apresentação tabular, 1993, p. 18, item 4.8.1: -, .., ..., x, 0/0,0/0,00, -0/-0,0/-0,00) — linha da interrogação retirada; linha do -0 incluída.
- CORRIGIDO [BAIXA] chamadas "para células específicas" — prova: mesmo PDF, item 4.9 ("inscrita em qualquer um de seus espaços") e 4.9.1 — tabela reescrita.
- DUVIDA [BAIXA] distinção tabela × quadro ao lado do IBGE — as normas de 1993 não definem "quadro"; não mexido (a distinção é convenção usual de outras normas).
- Aviso antigo: fixação com 3 questões.

## `estatistica/combinacoes-simples-completas-equacoes-lineares`
- CORRIGIDO [ALTA] pegadinha mandava subtrair 1 de cada variável e ainda aplicar C(p − 1, n − 1) — prova: https://dlmf.nist.gov/26.11 + conta (x + y + z = 8: contagem direta 21 = C(7, 2); dupla correção daria C(4, 2) = 6) — agora: use C(p − 1, n − 1) diretamente ou a substituição, nunca as duas.

## `estatistica/conceitos-fundamentais-somas-quadrados-anova`
- CORRIGIDO [ALTA] Kruskal-Wallis dado como válido com variâncias heterogêneas — prova: https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/kruskwal.htm — texto, tabela, pegadinha e resumo: dispensa normalidade, mas supõe distribuições de mesma forma e dispersão para comparar posição.
- CORRIGIDO [MEDIA, era DUVIDA] tendenciosidade como violação da independência e independência definida como covariância nula (contradiz a própria seção) — prova: coerência interna + https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class07-prep-b.pdf — autocorrelação viola independência; tendenciosidade afeta a aleatoriedade; tabela: ausência de autocorrelação é necessária, não suficiente.

## `estatistica/conceitos-fundamentais-teste-hipoteses`
- CORRIGIDO [ALTA] decisão por IC dizia "probabilidade de obter aquela estimativa pontual sob H0 < alfa" — prova: https://openstax.org/books/introductory-statistics-2e/pages/9-4-rare-events-the-sample-decision-and-conclusion — agora: probabilidade, sob H0, de estimativa tão ou mais afastada que a observada (p-valor bilateral) < alfa. Exemplo resolvido refeito (48,5 ± 0,98 = [47,52; 49,48]) sem erro.

## `estatistica/correlacao-parcial-autocorrelacao`
- CORRIGIDO [ALTA] autocorrelação nula apresentada como independência — prova: https://www.probabilitycourse.com/chapter5/5_3_1_covariance_correlation.php (Pishro-Nik, Introduction to Probability: não correlacionadas podem ser dependentes) — classificação e linha da tabela: ausência de associação linear, não necessariamente independência (equivale só no caso gaussiano); Gauss-Markov pede erros não correlacionados.
- DUVIDA [MEDIA] generalizações sobre Gauss-Markov, efeito na variância e relação espúria — sem fonte primária aberta; o texto está aceitável em linhas gerais (autocorrelação positiva tende a subestimar os erros-padrão do MQO). Não mexido.

## `estatistica/desvio-absoluto-medio`
- CORRIGIDO [ALTA] exemplo das reclamações dizia que o desvio 40 ocorre duas vezes — prova: conta refeita (desvios 40,10,10,0,10,40,10,10,30,40: o 40 aparece 3 vezes; DM = 20) e definição em https://www.itl.nist.gov/div898/handbook/eda/section3/eda356.htm — agora "três vezes: nos dois meses de 100 reclamações e no de 20". Demais exemplos refeitos (885,7; 4 cm; 8) corretos.

## `estatistica/desvios-relacao-media-mediana`
- CORRIGIDO [ALTA] bizu dizia que a soma dos desvios "sem sinal" em relação à média vale zero — prova: https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data + contas refeitas (Σ desvios = 0; módulos 64 × 60; quadrados 794 × 892) — agora "com sinal". Resto da seção conferido.

## `estatistica/distribuicao-geometrica-definicao-propriedades-falta-memoria`
- CORRIGIDO [ALTA] jogo com moeda honesta usava p_B = 1/3 e chegava a 1/18 — prova: conta refeita ((1/2)²·(1/2)²·(1/2) = 1/32; com 1/2 e 1/3 dá 1/18) — agora a moeda honesta dá 1/32 na 3ª jogada de Abel (5º lançamento) e o caso 1/2 × 1/3 fica como variação explícita. Exemplos do rádio (0,1406; 0,4219; 4 e 3,46; 0,5625) e dos teclados conferidos.

## `estatistica/maxima-verossimilhanca-anova-coeficiente-determinacao`
- CORRIGIDO [ALTA] R² ajustado com fator fixo (n − 1)/(n − 2) num contexto de vários regressores e dito subir "só se a variável for relevante" — prova: https://stats.libretexts.org/Bookshelves/Applied_Statistics/Learning_Statistics_with_R_-_A_tutorial_for_Psychology_Students_and_other_Beginners_(Navarro)/15:_Linear_Regression/15.04:_Quantifying_the_Fit_of_the_Regression_Model — fórmula geral com k regressores (n − k − 1), caso simples k = 1 dá n − 2; tabela: pode subir ou cair, sobe só se a nova variável reduzir o QMR (|t| > 1), o que não prova relevância. Exercícios refeitos (F ≅ 27; n = 11, R² = 0,90, F = 81) corretos.
- DUVIDA [BAIXA] verossimilhança como produto de probabilidades, eficiência só assintótica, R² sem condição de intercepto — prioridade baixa, sem fonte aberta; não mexido.

## `estatistica/medidas-posicao-notacao-somatorio`
- CORRIGIDO [ALTA] chamava o σ minúsculo de "letra grega maiúscula" do somatório e usava σ para o símbolo — prova: https://openstax.org/books/precalculus-2e/pages/11-4-series-and-their-notations (notação de somatório com a letra maiúscula Σ) — agora "letra grega Σ (forma maiúscula; σ minúscula é o desvio padrão)" e "Embaixo do Σ". Contas da seção refeitas (40; 350; 1600; 95; 110; 44 × 108; 30) corretas.

## `estatistica/medidas-tendencia-central-esperanca-matematica`
- CORRIGIDO [ALTA] E(XY) = E(X)E(Y) dito exigir independência e valer "exclusivamente" nesse caso — prova: https://www.probabilitycourse.com/chapter5/5_3_1_covariance_correlation.php (Cov = E[XY] − E[X]E[Y]; variáveis dependentes não correlacionadas) — quadro de atenção, tabela, dois nós de diagrama, objetivo e "Para fixar": independência é suficiente; a condição exata é Cov(X, Y) = 0. (https://online.stat.psu.edu/stat414/Lesson18 recusou o certificado.)

## `estatistica/moda-dados-simples-agrupados-classes`
- CORRIGIDO [ALTA] moda dita a única medida de posição para dados qualitativos (a mediana serve aos ordinais) — prova: https://stats.libretexts.org/Bookshelves/Applied_Statistics/Social_Data_Analysis:_Qualitative_and_Quantitative_Approaches_(Arthur_and_Clark)/02:_Quantitative_Data_Analysis/2.02:_Univariate_Analysis — definição, linha do quadro-resumo e "Para fixar": única nos nominais; nos ordinais, também a mediana. O exemplo das ocorrências (nominal) ficou como estava.

## `estatistica/outros-graficos-representacoes-estatisticas`
- CORRIGIDO [ALTA] ramos e folhas: maior concentração dita "no ramo 4", mas os ramos 3 e 4 têm três valores cada — prova: contagem refeita (31, 34, 38 | 42, 42, 47 | 55) e https://openstax.org/books/introductory-statistics-2e/pages/2-1-stem-and-leaf-graphs-stemplots-line-graphs-and-bar-graphs — agora "ramos 3 e 4, com três valores cada", com moda 42, amplitude 24 e mediana 42 explicitadas.
- DUVIDA [BAIXA] atribuição ao IBGE da distinção barras × colunas e espaços "obrigatórios" — sem fonte primária aberta; prioridade baixa, não mexido.

## `estatistica/percentis`
- CORRIGIDO [ALTA] quadro do P77 tratava 41,04 (posição do P76) como "erro de digitação" alternativo e citava 148,66 cm sem dados — prova: conta refeita (77·54/100 = 41,58 → 146,864 cm; 76·54/100 = 41,04 → 146,43 cm) e https://www.itl.nist.gov/div898/handbook/prc/section2/prc262.htm (posição do percentil p·n) — removidos a "digitação" e o 148,66; o 41,04 virou aviso de não trocar o P77 pelo P76.
- DUVIDA [ALTA] uso de P10 e P90 "em avaliações de desempenho de cidades brasileiras" e pelo Iphan (§ após a tabela de decis) — sem fonte que o confirme ou desminta; parece invenção. Não mexido: o dono decide se generaliza a frase ("em relatórios de desempenho, para isolar extremos").

## `estatistica/probabilidade-total-bayes`
- CORRIGIDO [ALTA] "quase metade dos clientes de alto risco são bons pagadores", mas são 9/17 ≈ 52,9% — prova: conta refeita (P(alto) = 0,08 + 0,09 = 0,17; P(inad | alto) = 8/17 ≈ 47,1%; P(bom | alto) = 9/17) — agora "mais da metade (9/17, cerca de 52,9%)". (https://online.stat.psu.edu/stat414/Lesson06.html recusou o certificado; a conta é a prova.)

## `estatistica/representacao-grafica-distribuicoes-frequencias`
- CORRIGIDO [ALTA] densidade 2 · 10⁻⁴ para 30 elementos em largura 1000 contradizia d = fi/h (= 0,03) e usava total 150 não informado — prova: conta refeita e https://www.itl.nist.gov/div898/handbook/eda/section3/histogra.htm (histograma normalizado com área total 1) — agora d = 30/1000 = 0,03 (área 30 = fi) e, à parte, a densidade relativa 0,2/1000 = 2 · 10⁻⁴ com o total de 150 declarado; "Base * Altura" passou a "Base · Altura".
- DUVIDA [BAIXA] relação moda–mediana–média dada como fixa e área do polígono sem a condição de classes iguais — prioridade baixa, sem fonte aberta; não mexido.

## `estatistica/testes-variancia-teste-f-p-valor`
- CORRIGIDO [ALTA] p = 0,0004 lido como "probabilidade de as divergências decorrerem de mera flutuação aleatória" e "solidez inquestionável" — prova: https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf (princípio 2: o p-valor não mede a probabilidade de os dados terem sido produzidos só pelo acaso) — agora: probabilidade, sob H0, de divergências tão ou mais extremas; não é P(acaso) nem P(H0); evidência forte, ao lado do tamanho do efeito. Exercício F refeito (3,60/1,20 = 3,00; 0,025 < p < 0,05) correto.
- PARCIAL [MEDIA, era DUVIDA] p-valor "indicador supremo" e teste F "prévio obrigatório" — prova: mesmo documento da ASA (princípios 3 e 5) — "supremo" virou "mais usado", sem medir efeito nem decidir sozinho; o "teste prévio obrigatório" de homocedasticidade ficou como está (sem fonte primária aberta nesta execução).
- CORRIGIDO [ALTA] (coordenador, 06/12) frase sem fonte sobre P10/P90 em "cidades brasileiras" e no Iphan trocada por descrição genérica das caudas.

## `estatistica/variancia-soma-covariancia`
- CORRIGIDO [ALTA] ρ(k, X) = 0 para constante — prova: definição ρ = Cov/(σk·σX), com σk = 0 dá 0/0 — tirada a linha ρ(k, X) = 0; texto e diagrama dizem "não definida".
- CORRIGIDO [BAIXA, era DUVIDA] CV só com μ ≠ 0 — prova: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/coefvari.htm (escala de razão, zero significativo) — acrescentada uma frase sobre dados positivos com zero absoluto.

## `estatistica/variaveis-aleatorias-discretas-funcao-probabilidade`
- CORRIGIDO [ALTA] colunas coladas = contínua, separadas = discreta como regra — prova: https://openstax.org/books/introductory-statistics-2e/pages/2-2-histograms-frequency-polygons-and-time-series-graphs (exemplo 2.8: histograma de dado discreto) — bizu e "Para fixar" viraram "indício, não regra".
- CORRIGIDO [MEDIA, era DUVIDA] estimador confundido com estimativa — prova: definição (estimador = regra; estimativa = valor) — item da lista e linha da tabela ajustados.

## `estatistica/transformacao-propriedades-entre-distribuicoes-normais`
- CORRIGIDO [MEDIA] 68,26/95,44/99,74% chamados "exatos" — prova: conta (scipy: 2Φ(k) − 1 = 0,6827; 0,9545; 0,9973) — agora "pela tabela … ; valor preciso …".
- CORRIGIDO [MEDIA] fórmula de subtração falha com dois extremos negativos — prova: conta/simetria da normal — fórmula reescrita com módulos para os dois casos.
- CORRIGIDO [BAIXA] Φ(−0,42) = 0,338 — prova: conta (Φ(−0,42) = 0,3372) — 0,337 e resultado 0,163.

## `estatistica/distribuicao-exponencial`
- CORRIGIDO [MEDIA] paralelo "colapsa só com falhas simultâneas" — prova: https://www.itl.nist.gov/div898/handbook/apr/section1/apr183.htm (falha do sistema na última falha; F_S = ΠF_i) — texto diz que as falhas não precisam ser simultâneas.
- CORRIGIDO [MEDIA] potência n supõe taxas iguais sem dizer — prova: mesma página (produto das F_i) — explicitado "se todas tiverem a mesma taxa λ".

## `estatistica/intervalos-confianca-regressao`
- CORRIGIDO [MEDIA] "Para fixar": p unilateral sempre metade do bilateral — prova: conta (t com sinal contrário a H1 dá P = 1 − p_bilateral/2; a página PSU stat462/node/102 falhou por certificado) — item ganhou a condição do sinal (o bizu da linha 176 já a tinha).
- CORRIGIDO [MEDIA] t "rigorosa" só pela estimação da variância — prova: teoria do modelo normal de regressão (mesma falha de acesso) — acrescentadas as hipóteses: erros independentes, normais, variância constante.

## `estatistica/media-aritmetica-simples-propriedades`
- CORRIGIDO [MEDIA] mediana "não se desloca" com valor isolado — prova: conta (10, 11, 12, 15 → 11,5; com 52 → 12) — agora "quase não se altera", com os números do exemplo.
- CORRIGIDO [MEDIA] média das médias "só" com grupos iguais — prova: conta (grupos de tamanhos 2 e 3 com médias iguais a 5 dão média geral 5) — quadro, tabela-resumo e "Para fixar" ganharam "ou médias de grupo iguais".

## `estatistica/conceitos-fundamentais-funcao-densidade-probabilidade`
- CORRIGIDO [MEDIA] P(X = c) = 0 justificado pela não enumerabilidade — prova: https://openstax.org/books/introductory-statistics-2e/pages/5-1-continuous-probability-functions (linha vertical tem largura zero) — justificativa trocada por área de largura zero.
- CORRIGIDO [BAIXA] primitiva de 1/x sem módulo — prova: regra do cálculo (d/dx ln(abs(x)) = 1/x) — célula da tabela: ln(abs(x)), ou ln(x) quando x > 0.

## `estatistica/comparacao-medias-teste-t-amostras-pareadas`
- CORRIGIDO [MEDIA] H1 em mu1/mu2 dada como equivalente à diferença contra Delta_0 ≠ 0 — prova: álgebra (mu1 > mu2 só equivale a mu1 − mu2 > Delta_0 se Delta_0 = 0) — esclarecido que as formas com mu1, mu2 valem para Delta_0 = 0; descrições da rejeição passaram a falar em afastamento de Delta_0.
- CORRIGIDO [BAIXA, era DUVIDA] arredondar k ao inteiro mais próximo "conservador"; t exato 11,62 — prova: conta (6/√(24/9)/√10 = 11,619; k menor ⇒ t crítico maior) — conservador só o truncamento; t = 11,62 com nota sobre 11,63.

## `estatistica/decis`
- CORRIGIDO [MEDIA] diagrama: D5 "separa os 50% centrais" — prova: https://openstax.org/books/introductory-statistics-2e/pages/2-3-measures-of-the-location-of-the-data (mediana divide os dados em metades; os 50% centrais ficam entre Q1 e Q3) — nó do diagrama e nó do Mapa da seção corrigidos.

## `estatistica/desvio-padrao`
- CORRIGIDO [MEDIA] regra empírica de 68% aplicada às estaturas assimétricas — prova: conta (média 166, σ ≈ 4,90; classes 162, 166 e 170 somam 32/40 = 80%) e https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data (regra só para dados em forma de sino) — frase passou a dizer que a regra não se aplica, com o percentual real.

## `estatistica/distribuicao-binomial-negativa`
- CORRIGIDO [MEDIA] "Para fixar": Binomial em toda amostra de tamanho fixo — prova: https://openstax.org/books/introductory-statistics-2e/pages/4-5-hypergeometric-distribution (sem reposição em população finita → Hipergeométrica) — item passou a citar as duas, como já faziam o bizu e o Mapa.

## `estatistica/distribuicoes-amostrais-qui-quadrado-t-student`
- CORRIGIDO [MEDIA] teste F: maior variância em cima sem trocar os graus de liberdade e nível alfa em vez de alfa/2 no bilateral — prova: https://www.itl.nist.gov/div898/handbook/eda/section3/eda359.htm (F = s1²/s2², gl N1−1 e N2−1; bilateral usa alfa/2) — parágrafo reescrito: gl acompanham a amostra do numerador; comparar com o quantil superior alfa/2.
- CORRIGIDO [MEDIA, era DUVIDA] tec_1014348: figura com U dividindo por σ sem índice e V idêntica a L — prova: figura da questão aberta (q-img 780a47ed…) — questão retirada pelo axioma.
- CORRIGIDO [ALTA] comentários das duas questões eram de outras questões — prova: enunciados no cache _pdf.json; conta (qui-quadrado(5): 5 e 10; gama α = 2, taxa 5: 0,4 e 0,08; soma 5,4 e 10,08 = B) — comentário e notas de tec_3037364 reescritos.
- Questão retirada: tec_1014348 — enunciado ambíguo (figura). Seção ficou com 1 questão (menos de 3).

## `estatistica/evento-complementar-axiomas`
- CORRIGIDO [MEDIA] "Para fixar" atribui só à aditividade P(∅) = 0 e 0 ≤ P(A) ≤ 1 — prova: dedução (a tabela da própria seção usa P(A) ≥ 0 e P(A) = 1 − P(A')) — item passou a citar os axiomas envolvidos em cada propriedade.

## `estatistica/funcao-distribuicao-acumulada-mediana-moda`
- CORRIGIDO [MEDIA] método da moda para no máximo local e toma o vértice sem testar suporte e extremos — prova: método do intervalo fechado (OpenStax Calculus 1, seção 4.3: comparar pontos críticos e extremos) — acrescentado o passo de comparação com os extremos; linha da tabela exige vértice dentro do suporte. Exemplo resolvido (Mo = 0,5) conferido.

## `estatistica/graus-liberdade-estatistica-f-comparacoes-multiplas`
- CORRIGIDO [MEDIA] fórmula de testes independentes aplicada aos pares ("mais de 26%" com 4 grupos) — prova: conta (1 − 0,95^6 = 0,265; simulação com 20 000 repetições, 4 grupos de 10: 0,204) e https://onlinestatbook.com/2/tests_of_means/pairwise.html (inflação do erro tipo I) — fórmula apresentada como aproximação sob independência; taxa real perto de 20%.

## `estatistica/media-ponderada-media-dados-agrupados`
- CORRIGIDO [MEDIA] "a disciplina de maior carga teve a melhor nota" (tem 8; a melhor é 9) — prova: conta (ponderada 930/120 = 7,75; simples 23/3 ≈ 7,67) — justificativa: a nota 8 da maior carga está acima da média simples.

## `estatistica/moda-pearson-moda-czuber`
- CORRIGIDO [MEDIA] média = mediana = moda para toda simétrica — prova: https://openstax.org/books/introductory-statistics-2e/pages/2-6-skewness-and-the-mean-median-and-mode (simétrica bimodal: modas diferentes da média e da mediana) — duas tabelas e o "Para fixar" passaram a dizer "unimodal".
- CORRIGIDO [BAIXA, era DUVIDA] ordem média/mediana/moda dada como certa — prova: mesma página (exceções em dados discretos) e https://jse.amstat.org/v13n2/vonhippel.html (não aberto; citado pelo auditor) — uma frase: regra para unimodais de assimetria moderada, com exceções.

## `estatistica/fatorial-permutacoes-simples-restricoes`
- CORRIGIDO [BAIXA] fatorial "cresce de forma exponencial" — prova: conta (aⁿ/n! → 0 para todo a > 0; ex.: 25! ≈ 1,55·10²⁵ > 10²⁵) e https://dlmf.nist.gov/5.11 (Stirling) — agora "mais rápido que qualquer exponencial a partir de certo n".

## Retomada das dúvidas (06/12/2026)
- RESOLVIDO-CORRIGIDO `estatistica/percentis` (linha 156): a frase das "cidades brasileiras"/Iphan já não existe (o § após a tabela fala só de caudas da distribuição); restava afirmação sem fonte na linha 168 ("como nos testes de aptidão física de órgãos estaduais, notas de corte costumam ser fixadas com base em percentis") — prova: conferência do próprio texto (grep P10/P90/Iphan) — generalizada para "uma nota de corte pode ser fixada por um percentil" e "se uma seleção estabelece"; "chamados mais complexos" → "chamados".
- SEGUE-DUVIDA `estatistica/correlacao-parcial-autocorrelacao` (linha 126): não tratada (sem cota) — sem mudança.
