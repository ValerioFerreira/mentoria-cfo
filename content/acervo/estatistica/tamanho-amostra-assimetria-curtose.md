---
id: "estatistica/tamanho-amostra-assimetria-curtose"
titulo: "Tamanho da amostra, assimetria e curtose"
objetivo: "Interpretar assimetria e curtose pelos coeficientes e pela posição de média, mediana e moda."
materias: ["estatistica"]
base: [{"complemento": "est-tamanho-amostral.md", "parte": "1. Ideias básicas"}, {"complemento": "est-tamanho-amostral.md", "parte": "2. Tamanho da amostra para estimar uma média"}, {"complemento": "est-tamanho-amostral.md", "parte": "3. Tamanho da amostra para estimar uma proporção"}, {"complemento": "est-tamanho-amostral.md", "parte": "4. Amostragem estratificada: como repartir a amostra"}, {"complemento": "est-tamanho-amostral.md", "parte": "5. Assimetria"}, {"complemento": "est-tamanho-amostral.md", "parte": "6. Curtose"}, {"complemento": "est-tamanho-amostral.md", "parte": "7. Exemplos para julgar (estilo certo ou errado)"}, {"complemento": "est-tamanho-amostral.md", "parte": "8. Resumo para revisão"}]
edital: ["pcpe:1", "pcpe:3.1", "pcpe:3.2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-37"
fontes: ["Complemento autoral do MentorIA est-tamanho-amostral (content/complements/est-tamanho-amostral.md) — material autoral do projeto — adaptado ao formato de capítulo, consultado em 2026-10-31"]
notas: "estatistica/c02/s01: Capítulo adaptado do complemento autoral do projeto, com todos os cálculos conferidos em Python (n = 97, 81, 1.068, 664, 385 e 697; alocação 25 e 75; coeficientes 0,5, 0,75, 0,25 e 0,222). Os valores críticos z são os usuais (1,645, 1,96 e 2,576). O coeficiente percentílico de curtose tem referência 0,263 para a normal. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "estatistica/c02/s01", "partes": "todas"}]
blocos: [{"titulo": "Ideias básicas", "trecho": "estatistica/c02/s01"}, {"titulo": "Tamanho da amostra para estimar uma média", "trecho": "estatistica/c02/s01"}, {"titulo": "Tamanho da amostra para estimar uma proporção", "trecho": "estatistica/c02/s01"}, {"titulo": "Amostragem estratificada e sistemática", "trecho": "estatistica/c02/s01"}, {"titulo": "Assimetria", "trecho": "estatistica/c02/s01"}, {"titulo": "Curtose", "trecho": "estatistica/c02/s01"}, {"titulo": "Exemplos para julgar", "trecho": "estatistica/c02/s01"}]
---
Esta seção fecha dois pontos do edital de Estatística da Polícia Civil: o **tamanho da amostra**, isto é, quantas unidades é preciso pesquisar para estimar uma média ou uma proporção com certa precisão e confiança, e as medidas de **assimetria e curtose**, que descrevem o formato de uma distribuição. As questões de tamanho amostral costumam entregar o valor de z e pedir só a conta, com arredondamento para cima. As de assimetria e curtose são, quase sempre, de interpretação: o sinal de um coeficiente, a posição da média em relação à mediana e à moda e os nomes platicúrtica, mesocúrtica e leptocúrtica. Como esta é a página mais objetiva do volume, vale estudá-la com lápis na mão.

> [!objetivos]
> - Definir população, amostra, parâmetro, estimativa, erro máximo e nível de confiança.
> - Calcular o tamanho da amostra para estimar uma média e uma proporção.
> - Repartir uma amostra entre estratos e calcular o intervalo de seleção da amostragem sistemática.
> - Interpretar assimetria e curtose pelos coeficientes e pela posição de média, mediana e moda.

## Ideias básicas

A **população** é o conjunto completo que se quer estudar, de tamanho N; a **amostra** é um subconjunto dela, de tamanho n. O **parâmetro** é uma medida da população (a média μ, a proporção p, o desvio padrão σ); a **estimativa** é a medida calculada na amostra (x̄, p̂, s). O **erro amostral máximo** E, ou margem de erro, é a distância máxima tolerada entre a estimativa e o parâmetro: "erro de no máximo 3 pontos percentuais" significa E = 0,03.

O **nível de confiança** é a proporção dos intervalos que conteriam o parâmetro se a amostragem fosse repetida muitas vezes pelo mesmo método; depois de calculado, um intervalo específico contém ou não o parâmetro. Para cada nível há um valor crítico z da normal padrão:

| Confiança | z |
| --- | --- |
| 90% | 1,645 |
| 95% | 1,96 |
| 99% | 2,576 |

> [!bizu]
> Em provas, o valor de z costuma ser fornecido ou descrito como "percentil da normal". Memorize os três pares: 90% e 1,645, 95% e 1,96, 99% e 2,576. A chave do nível de confiança está na linha da tabela, e não no erro.

## Tamanho da amostra para estimar uma média

Com o desvio padrão σ conhecido, a margem de erro é E = z · σ/√n. Isolando n:

    n = (z · σ / E)²

Quanto maior a variabilidade σ e a confiança z, maior o n necessário. Quanto menor o erro tolerado E, maior o n. O resultado é sempre arredondado **para cima**, porque uma amostra menor não garantiria a precisão pedida.

> [!atencao] Arredondamento
> Mesmo que a conta dê 96,04, a resposta é 97, e não 96. O arredondamento comum, para o inteiro mais próximo, é um erro clássico em questões de tamanho amostral. Se o resultado der 80,2, a resposta é 81.

> [!resolvido] Amostra para estimar uma média
> **Enunciado.** O desvio padrão é 15, o erro máximo tolerado é 3 e a confiança é de 95%. Qual é o tamanho mínimo da amostra?
>
> **Raciocínio.** Aplica-se n = (z·σ/E)² com z = 1,96 e arredonda-se para cima.
>
> **Conta.** n = (1,96 · 15/3)² = 9,8² = 96,04.
>
> **Resposta.** n = 97.

### População finita

Quando a amostra é uma fração apreciável da população (por exemplo, mais de 5% de N), corrige-se o resultado. Sendo n₀ o valor da fórmula anterior, n = n₀ / [1 + (n₀ − 1)/N]. Com os mesmos dados e N = 500, n = 96,04/(1 + 95,04/500) ≈ 80,7, e a amostra necessária é **81**. A correção reduz o tamanho, e quanto menor a população, maior a redução.

## Tamanho da amostra para estimar uma proporção

A margem de erro de uma proporção é E = z · √[p(1 − p)/n]. Isolando n:

    n₀ = z² · p · (1 − p) / E²

Se há uma estimativa prévia de p, usa-se essa estimativa. Se não há informação, usa-se p = 0,5, o pior caso, que maximiza p(1 − p) = 0,25 e garante a precisão para qualquer valor verdadeiro de p. Então n₀ = z²/(4E²).

> [!bizu]
> Para lembrar do pior caso: o produto p(1 − p) é máximo quando p = 0,5, porque 0,5 · 0,5 = 0,25 é maior que 0,2 · 0,8 = 0,16 ou 0,1 · 0,9 = 0,09. Quanto mais próximo de 50%, mais incerto o resultado, e maior a amostra.

> [!exemplo] Três situações de proporção
> Sem estimativa prévia, com 95% de confiança e erro de 3 pontos percentuais (E = 0,03): n₀ = 3,8416 · 0,25/0,0009 ≈ 1.067,1, logo **n = 1.068**.
> Sem estimativa prévia, com 99% de confiança (z = 2,576) e E = 0,05: n₀ = 6,6358 · 0,25/0,0025 ≈ 663,6, logo **n = 664**.
> Com estimativa prévia p = 0,2, confiança de 95% e E = 0,04: n₀ = 3,8416 · 0,16/0,0016 = 384,16, logo **n = 385**.

Com população finita e N = 2.000, o primeiro caso cai para n = 1.067,11/(1 + 1.066,11/2.000) ≈ 696,1, isto é, **n = 697**.

### Como o tamanho reage às mudanças

| Mudança | Efeito em n |
| --- | --- |
| Reduzir o erro máximo E pela metade | n fica quatro vezes maior |
| Passar de 95% para 99% de confiança | n cresce na razão (2,576/1,96)², cerca de 1,73 |
| Aumentar o desvio padrão ou p(1 − p) | n cresce com o quadrado de σ (média) ou na mesma proporção de p(1 − p) (proporção) |
| Dobrar a população | n não dobra; só muda se N for pequeno |

> [!pegadinha]
> Dizer que reduzir pela metade a margem de erro reduz à metade o tamanho da amostra. É o contrário: como E aparece ao quadrado no denominador, **reduzir E pela metade quadruplica n**. Outra afirmação errada comum é que o tamanho amostral para estimar uma média independe de σ.

## Amostragem estratificada e sistemática

Na amostragem **estratificada**, a população é dividida em estratos, grupos homogêneos como faixas de idade ou bairros, e sorteia-se em cada um. Dado o total n, a repartição pode ser:

- **Uniforme:** n/H unidades em cada um dos H estratos.
- **Proporcional:** nₕ = n · Nₕ/N, em que cada estrato recebe fração igual à do seu peso na população.
- **Ótima de Neyman:** nₕ = n · Nₕσₕ / Σ(Nₖσₖ), proporcional ao tamanho e ao desvio padrão do estrato.

> [!exemplo] Dois estratos
> N₁ = 400 (σ₁ = 5), N₂ = 600 (σ₂ = 10) e n = 100. Na alocação proporcional, n₁ = 100 · 400/1.000 = 40 e n₂ = 60. Na de Neyman, Σ Nσ = 2.000 + 6.000 = 8.000, n₁ = 100 · 2.000/8.000 = 25 e n₂ = 75. O estrato maior e mais variável recebe mais unidades.

Na amostragem **sistemática**, a população ordenada de tamanho N e a amostra n definem o intervalo k = N/n. Sorteia-se o ponto de partida entre 1 e k e toma-se uma unidade a cada k.

> [!exemplo] Intervalo de seleção
> Com N = 1.200 e n = 48, k = 1.200/48 = 25. Se o ponto de partida sorteado for 7, a amostra é formada pelas unidades 7, 32, 57, 82 e assim por diante, até completar 48 unidades.

## Assimetria

A **assimetria** descreve se a distribuição é simétrica ou tem uma cauda mais longa de um dos lados. A média é a medida mais puxada pelos extremos, o que dá a ordem das medidas.

| Tipo | Forma | Posição das medidas |
| --- | --- | --- |
| Simétrica | Cauda igual nos dois lados | Média igual à mediana e à moda |
| Assimétrica positiva (à direita) | Cauda longa à direita | Moda menor que mediana, menor que média |
| Assimétrica negativa (à esquerda) | Cauda longa à esquerda | Média menor que mediana, menor que moda |

### Coeficientes de assimetria

O **primeiro coeficiente de Pearson** é AS₁ = (x̄ − moda)/s. O **segundo** é AS₂ = 3 · (x̄ − mediana)/s. O **coeficiente de Bowley** é (Q₃ + Q₁ − 2 · Q₂)/(Q₃ − Q₁), que varia de −1 a +1. Em todos, valor positivo indica assimetria positiva, negativo indica assimetria negativa e zero indica distribuição simétrica; quanto maior o módulo, mais acentuada a assimetria.

> [!resolvido] Coeficientes de assimetria
> **Enunciado.** Uma distribuição tem média 52, moda 48, mediana 50, desvio padrão 8, Q₁ = 44 e Q₃ = 60. Calcule os coeficientes e interprete.
>
> **Raciocínio.** Aplicam-se as três fórmulas e observa-se o sinal.
>
> **Conta.** AS₁ = (52 − 48)/8 = 0,5. AS₂ = 3 · (52 − 50)/8 = 0,75. Bowley = (60 + 44 − 2 · 50)/(60 − 44) = 4/16 = 0,25.
>
> **Resposta.** Os três são positivos: a distribuição é assimétrica positiva, com cauda à direita.

## Curtose

A **curtose** mede o achatamento da distribuição em relação à curva normal.

| Tipo | Forma | Interpretação |
| --- | --- | --- |
| Mesocúrtica | Como a normal | Curtose de referência |
| Leptocúrtica | Mais afunilada, de pico alto | Caudas mais pesadas que a normal (mais valores extremos) |
| Platicúrtica | Mais achatada | Caudas mais leves que a normal (menos valores extremos) |

A curtose descreve o formato (pico e caudas), não a dispersão: duas distribuições com o mesmo desvio padrão podem ter curtoses diferentes.

O **coeficiente percentílico de curtose** é K = (Q₃ − Q₁)/[2 · (P₉₀ − P₁₀)]. Para a normal, K = 0,263. Se K < 0,263, a distribuição é leptocúrtica; se K > 0,263, é platicúrtica. Pelo momento de quarta ordem, m₄/s⁴ vale 3 para a normal: acima de 3 é leptocúrtica e abaixo de 3, platicúrtica. A curtose em excesso é m₄/s⁴ − 3, com zero para a normal.

> [!atencao] Nomes e conceito
> "Platicúrtica" lembra prato, isto é, achatada; "leptocúrtica" vem de fina, ou seja, afunilada. Assimetria e curtose são características diferentes: uma distribuição pode ser simétrica e, ao mesmo tempo, leptocúrtica. Com Q₁ = 44, Q₃ = 60, P₁₀ = 34 e P₉₀ = 70, K = 16/72 ≈ 0,222, menor que 0,263, e a distribuição é leptocúrtica.

## Exemplos para julgar

Veja como a banca costuma formular, no estilo certo ou errado:

- Para estimar uma média com erro máximo de 2, σ = 10 e confiança de 90% (z = 1,645), a amostra mínima é 68. **Certo**, pois (1,645 · 10/2)² = 67,65.
- Em uma distribuição assimétrica positiva, a média é menor que a mediana. **Errado**: na assimetria positiva, a média é maior que a mediana, que é maior que a moda.
- Sem informação prévia sobre a proporção, o tamanho de amostra mais conservador usa p = 0,5. **Certo**.
- Uma distribuição com curtose maior que a da normal é leptocúrtica. **Certo**.

## Mapa da seção

| Tema | Fórmula ou regra | Cuidado |
| --- | --- | --- |
| Tamanho para média | n = (zσ/E)² | Arredondar para cima |
| Tamanho para proporção | n = z²p(1 − p)/E², com p = 0,5 sem informação | Pior caso |
| Estratificada | Proporcional e de Neyman | Neyman inclui o desvio padrão |
| Sistemática | k = N/n | Um a cada k |
| Assimetria | Sinal do coeficiente | Positiva: média maior |
| Curtose | K = 0,263 para a normal | Leptocúrtica é afunilada |

### Para fixar

- O tamanho da amostra para uma média é n = (zσ/E)², sempre arredondado para cima.
- Para uma proporção, n = z²p(1 − p)/E², e sem informação prévia usa-se p = 0,5.
- Reduzir o erro pela metade multiplica o tamanho da amostra por quatro.
- Mais confiança exige amostra maior; população finita permite reduzir o tamanho.
- Na alocação proporcional, o estrato recebe sua fração da população; na de Neyman, pesa também o desvio padrão.
- Na amostragem sistemática, o intervalo de seleção é k = N/n.
- Assimetria positiva: moda menor que mediana, menor que média; negativa: média menor que mediana, menor que moda.
- Curtose: K = 0,263 é a normal; menor é leptocúrtica e maior é platicúrtica.
