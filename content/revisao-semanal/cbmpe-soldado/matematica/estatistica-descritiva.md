---
tema: "matematica/estatistica-descritiva"
titulo: "Estatística descritiva"
disciplina: "matematica"
paginas: 3.3
secoes: ["estatistica/media-aritmetica-simples-propriedades", "estatistica/mediana-classes", "estatistica/moda-dados-simples-agrupados-classes", "estatistica/distribuicao-frequencias-classes", "estatistica/amplitude-total-interquartilica", "estatistica/mediana-dados-simples-agrupados", "estatistica/introducao-estatistica-variaveis", "estatistica/outros-graficos-representacoes-estatisticas", "estatistica/media-ponderada-media-dados-agrupados", "estatistica/medidas-posicao-notacao-somatorio", "estatistica/desvio-absoluto-medio", "estatistica/desvio-padrao", "estatistica/box-plot", "estatistica/representacao-grafica-distribuicoes-frequencias", "estatistica/variancia", "estatistica/coeficiente-variacao-variancia-relativa", "estatistica/quartis", "estatistica/desvios-relacao-media-mediana", "estatistica/series-estatisticas-apresentacao-tabular"]
---
```mapa
Estatística descritiva
- Dados e tabelas → 1, 2, 3
  - parâmetro (população) × estatística (amostra)
  - CEP e telefone: qualitativa nominal !pegadinha
  - densidade = f/h em classes desiguais !cai
- Gráficos → 4, 5
  - histograma colado; colunas separadas
  - setor: ângulo = fr·360°
- Médias → 6, 7
  - Σ(xᵢ − x̄) = 0 !decorar
  - média geral: soma total ÷ total !pegadinha
- Mediana e moda → 8, 9
  - ordene antes de achar a mediana !cai
  - moda é o valor, não a frequência !pegadinha
- Quartis e box plot → 10, 11
  - Q2 = mediana
  - outlier além de 1,5·DIQ das bordas da caixa
- Dispersão e exemplo → 12, 13, 14
  - somar c não muda a dispersão !cai
  - menor CV = mais homogêneo !cai
  - todas as medidas no mesmo rol
```

### Conceitos básicos e variáveis !cai
**Estatística**: técnicas para coletar, organizar, analisar e interpretar dados; a **descritiva** resume os dados observados, a **inferencial** generaliza da amostra para a população. **População**: todos os elementos com a característica estudada; **amostra**: parte representativa dela. **Censo** examina a população inteira; **amostragem** extrai a amostra (na aleatória simples, por sorteio entre todos). **Parâmetro** é medida fixa da população (média μ, desvio padrão σ); **estatística** é medida da amostra e varia de amostra para amostra (x̄, s). O **método experimental** fixa todos os fatores menos um; o **estatístico** observa todas as causas no ambiente real. **Dados brutos**: lista desordenada da coleta; **rol**: dados em ordem crescente ou decrescente.

| Variável | Tipo | Exemplo |
|---|---|---|
| qualitativa **nominal** | categorias sem ordem | sexo, tipo sanguíneo; **códigos** como CEP e telefone |
| qualitativa **ordinal** | categorias com ordem | escolaridade, patente |
| quantitativa **discreta** | contagem | número de filhos |
| quantitativa **contínua** | medição | altura, tempo |

### Tabelas e séries estatísticas
Tabela: **título** (o quê, onde, quando), **cabeçalho**, **coluna indicadora**, **corpo** e **fonte**. A **série** se classifica pelo elemento que varia (tempo, local ou espécie, isto é, o fato): **temporal** (varia o tempo), **geográfica** (varia o local), **específica** (varia a categoria); na **mista** variam dois, em tabela de **dupla entrada**. Distribuição de frequências **pontual**: cada valor com sua frequência; **por classes**: intervalos.

### Distribuição de frequências em classes !wide
Número de classes k ≈ `√n` (n = 100 → 10). Amplitude da classe ≈ amplitude total ÷ k, arredondada para cima (dados de 21 a 68 em 5 classes: 47/5 = 9,4 → h = 10). `a ⊢ b` é **fechado à esquerda e aberto à direita** (inclui a, exclui b). **Amplitude da classe** `h = L − l` (L limite superior, l limite inferior); **amplitude total** `AT = maior valor − menor valor` (= k·h com classes iguais); **ponto médio** `PM = (l + L)/2` representa a classe e cresce de h em h. Frequência **absoluta** fᵢ (soma n); **relativa** `frᵢ = fᵢ/n` (soma 100%); **acumulada crescente** Fac (de cima para baixo até n: dados abaixo do limite superior); **acumulada decrescente** (de baixo para cima, começa em n). **Densidade** `dᵢ = fᵢ/h` (dados por unidade de largura) compara classes de **larguras diferentes**: 0 ⊢ 10 com f = 20 (d = 2) concentra mais que 10 ⊢ 30 com f = 30 (d = 1,5).

### Gráficos das distribuições
**Hastes**: dados discretos sem classes, uma haste por valor. **Histograma**: retângulos **colados**, base na classe, **área** proporcional à frequência; com classes desiguais, altura = densidade f/h. **Colunas**: barras **separadas** (categorias). **Polígono de frequências**: une os pontos médios do topo dos retângulos e fecha no eixo com classes de frequência zero. Forma: sino simétrico; assimetria positiva (cauda à direita) ou negativa (à esquerda). **Ogiva**: frequências **acumuladas** sobre os **limites** das classes; a crescente vai de 0 a 100%, e o cruzamento com a decrescente, em 50%, dá a **mediana**.

### Outros gráficos
Todo gráfico deve ter simplicidade, clareza e veracidade. **Linhas**: evolução no tempo, com o tempo no eixo horizontal. **Barras** (horizontais, rótulos longos) e **colunas** (verticais, rótulos curtos) comparam categorias; **agrupadas** põem subgrupos lado a lado, **empilhadas** mostram as partes de um total. **Setores**: partes de um todo, ângulo = `frᵢ·360°` (25% → 90°). **Polar**: séries cíclicas (meses, horas). **Cartograma**: dados sobre mapa. **Pictograma**: ícones proporcionais com legenda. **Dispersão**: pares (x, y), mostra correlação. **Ramos e folhas**: ramo = dezena, folha = unidade, e **preserva os dados** (ramo 3, folhas 2 e 7 = 32 e 37).

### Somatório e medidas de posição
Medidas de **posição**: de **tendência central** (média, mediana, moda) e **separatrizes** (quartis, decis, percentis, que não são de centralidade). A média pode ser aritmética, ponderada, geométrica ou harmônica. **Somatório** Σ (soma das parcelas xᵢ, i de 1 a n): `Σc = n·c`; `Σ c·xᵢ = c·Σxᵢ`; `Σ(xᵢ + yᵢ) = Σxᵢ + Σyᵢ`; `Σ(xᵢ + c) = Σxᵢ + n·c` (n = 5 e Σxᵢ = 20 → Σ(2xᵢ + 3) = 40 + 15 = 55). `Σxᵢ²` ≠ `(Σxᵢ)²` (com 1, 2, 3: 14 × 36) e `Σxᵢyᵢ` ≠ Σxᵢ·Σyᵢ. Com um valor extremo, a mediana representa melhor que a média.

### Média aritmética e ponderada !cai !wide
| Fórmula | Variáveis | Quando usar e exemplo |
|---|---|---|
| `x̄ = Σxᵢ/n` | xᵢ: dados; n: quantidade | só dados quantitativos |
| `x̄ = Σ(pᵢ·xᵢ)/Σpᵢ` | pᵢ: peso de cada valor | notas 6 (peso 2) e 8 (peso 3): 36/5 = 7,2 |
| `x̄ = Σ(xᵢ·fᵢ)/Σfᵢ` = `Σ xᵢ·frᵢ` | fᵢ: frequência (o peso); frᵢ: relativa | tabela: divida pelo total de dados, **nunca pelo número de linhas** |
| `x̄ = Σ(PMᵢ·fᵢ)/Σfᵢ` | PMᵢ: ponto médio | dados em classes (valor aproximado) |

A média fica entre o menor e o maior dado (pode não ser um deles); **Σ(xᵢ − x̄) = 0**; somar c soma c à média; multiplicar por c multiplica a média por c; ela **minimiza a soma dos quadrados** dos desvios; um extremo a altera muito, e um valor igual à média não a altera. Pesos iguais dão a média simples; multiplicar todos os pesos pelo mesmo número não muda a média, que fica mais perto do valor de maior peso. **Grupos**: converta médias em somas (20 alunos com média 6 e 30 com média 8 → (120 + 240)/50 = 7,2, não 7); a média das médias só vale com grupos do mesmo tamanho ou médias iguais. **Nota que falta**: (soma exigida − soma obtida) ÷ peso que falta (média 7 com pesos 2, 3 e 5, já tendo 6 e 8: (70 − 36)/5 = 6,8).

### Mediana !cai !wide
Valor central do **rol** (ordene antes!). n ímpar: termo de ordem `(n + 1)/2` ({3, 5, 7, 9, 20} → 7); n par: média dos termos `n/2` e `n/2 + 1` ({3, 5, 7, 9} → 6). **Tabela sem classes**: primeiro valor cuja acumulada alcança a posição central; se ela for **exatamente n/2**, faça a média com o valor seguinte (valores 1, 2, 3 com frequências 5, 3, 2: Fac = 5 = n/2 → Md = 1,5). **Em classes**: `Md = l + [(n/2 − Fa)/f]·h` (l: limite inferior da classe mediana, a primeira com Fac ≥ n/2; Fa: acumulada até a classe anterior; f: frequência da classe; h: amplitude); se Fa = n/2, Md = l. Classes 0 ⊢ 4, 4 ⊢ 8, 8 ⊢ 12 com f = 3, 5, 12 (Fac 3, 8, 20): n/2 = 10 → Md = 8 + (2/12)·4 ≈ 8,67. É **robusta** a extremos, minimiza a **soma dos módulos** dos desvios e `Md(aX + b) = a·Md + b`. Simétrica: média = mediana; assimetria à direita: média > mediana.

### Moda !cai
É o **valor** de maior frequência (nunca a frequência, nem o maior valor). Conjunto **amodal** ({1, 3, 5}), unimodal ({2, 2, 5}), bimodal ({1, 1, 4, 4, 6}) ou multimodal. Única medida para qualitativa **nominal**; na **ordinal** cabe também a mediana. Em classes, a **classe modal** é a de maior frequência e a **moda bruta** é o seu ponto médio (20 ⊢ 30 → 25). Ignora extremos; somar c soma c; multiplicar por k multiplica por k. Assimetria positiva: x̄ > Md > Mo; negativa: x̄ < Md < Mo; simétrica unimodal: iguais.

### Quartis
Os **3 quartis** dividem o rol em 4 partes de 25%; **Q2 é a mediana**. Decis dividem em 10 e percentis em 100: `Q1 = P25`, `Q2 = Md = D5 = P50`, `Q3 = P75`. Posição do quartil k: `k·n/4`; posição inteira no rol leva à média com o termo seguinte (n = 20: Q1 = média do 5º e do 6º); em tabela, acumulada igual à posição pede a média com o valor seguinte. **Em classes**: `Qk = l + [(k·n/4 − Fa)/f]·h`, e o resultado tem de cair **dentro da classe**.

### Box plot (gráfico de caixa)
Mostra **cinco números**: mínimo, Q1, mediana, Q3 e máximo (não mostra a média nem o total de dados). A **caixa** vai de Q1 a Q3 (cerca de 50% centrais) e mede `DIQ = Q3 − Q1`; cada haste guarda cerca de 25%; **desvio quartílico** = DIQ/2. **Outliers** (discrepantes) ficam além de `Q1 − 1,5·DIQ` e `Q3 + 1,5·DIQ`; valor **igual** à cerca não é outlier (Q1 = 10, Q3 = 20: cercas −5 e 35; 36 é outlier). Mediana no meio e hastes iguais indicam simetria; caixas iguais, mesma DIQ; separatrizes coincidentes apagam partes do desenho.

### Amplitudes, desvios e desvio médio !wide
**Dispersão** diz quanto os dados se espalham (posição diz onde estão). **Amplitude total** `AT = maior − menor valor`: instável, depende só dos extremos; em classes, pelos limites ou pelos pontos médios, que dão valores diferentes. **Amplitude interquartílica** `AIQ = Q3 − Q1`: 50% centrais, **resistente** a extremos; semiamplitude = (Q3 − Q1)/2. **Desvio** `dᵢ = xᵢ − x̄` (tem sinal); somar c não o muda, multiplicar por c o multiplica por c. A soma dos desvios é 0 (também ponderada: Σfᵢ(xᵢ − x̄) = 0); a soma dos **quadrados** é mínima em torno da **média** (base da variância), a dos **módulos**, em torno da **mediana**. **Desvio médio** `DM = Σ|xᵢ − x̄|/n` (o módulo impede a soma zero; mesma unidade dos dados): {2, 4, 6} → (2 + 0 + 2)/3 ≈ 1,33. Agrupados: `Σfᵢ·|xᵢ − x̄|/Σfᵢ` (em classes, com os PM). Somar c não muda o DM; multiplicar por c o multiplica por ∣c∣. O DM em torno da mediana nunca supera o DM em torno da média.

### Variância, desvio padrão e coeficiente de variação !cai !wide
**Variância** = média dos quadrados dos desvios: população `σ² = Σ(xᵢ − μ)²/N` (μ: média, N: tamanho da população); amostra `s² = Σ(xᵢ − x̄)²/(n − 1)` (sai um pouco maior). Atalho: `σ² = Σxᵢ²/N − μ²` (média dos quadrados menos quadrado da média). Unidade **ao quadrado**; nunca negativa; zero só com dados iguais; agrupados: pondere por fᵢ (em classes, com os PM). **Desvio padrão** = raiz positiva da variância, na **unidade dos dados** (agrupados: raiz só no fim). {2, 4, 6}: média 4, Σ desvios² = 8; σ² = 8/3 ≈ 2,67; s² = 8/2 = 4, s = 2. Com n = 5, Σx = 20, Σx² = 100: σ² = 100/5 − 4² = 4; s² = (100 − 5·16)/4 = 5. Somar c: nada muda; multiplicar por c: variância × c², desvio padrão × ∣c∣ (y = a·x + b → DP(y) = ∣a∣·DP(x)). **Regra empírica** (dados quase normais): cerca de 68%, 95% e 99,7% dos dados a 1, 2 e 3 desvios padrão da média. **Coeficiente de variação** `CV = σ/x̄` (×100 em %): sem unidade, só com média positiva; compara conjuntos de médias ou unidades diferentes: **menor CV = mais homogêneo** (A: média 80, σ = 8, CV 10%; B: média 20, σ = 4, CV 20%: A é mais homogêneo apesar do σ maior). Faixas usuais: até 15% baixa, 15% a 30% média, acima de 30% alta dispersão. **Variância relativa** `VR = σ²/x̄² = CV²`. Multiplicar os dados por c > 0 não muda o CV; somar c muda.

### Exemplo completo com dados brutos !wide
Rol (dados ordenados) de n = 10: 2, 4, 4, 5, 7, 8, 9, 10, 11, 20. **Média** = 80/10 = 8. **Mediana**: n par, média do 5º e do 6º termos = (7 + 8)/2 = 7,5. **Moda** = 4 (unimodal). **Amplitude total** = 20 − 2 = 18. **Desvios** em relação à média: −6, −4, −4, −3, −1, 0, 1, 2, 3, 12 (somam 0). **Desvio médio** = (6 + 4 + 4 + 3 + 1 + 0 + 1 + 2 + 3 + 12)/10 = 36/10 = 3,6. **Variância**: Σ desvios² = 36 + 16 + 16 + 9 + 1 + 0 + 1 + 4 + 9 + 144 = 236; populacional 236/10 = 23,6 (σ ≈ 4,86); amostral 236/9 ≈ 26,2. **CV** ≈ 4,86/8 ≈ 61% (alta dispersão). Mo < Md < x̄: assimetria positiva, puxada pelo 20. **Sem o 20**: média 60/9 ≈ 6,67 e mediana 7 (a média muda muito, a mediana quase nada). **Transformação** y = 2x + 3: média 19, mediana 18, moda 11, amplitude 36, desvio médio 7,2, variância populacional 4·23,6 = 94,4.

### Quadro: efeito de somar ou multiplicar uma constante c
| Medida | Somar c a todos os dados | Multiplicar todos os dados por c |
|---|---|---|
| média, mediana, moda e quartis | somam c | ficam multiplicados por c |
| amplitudes, desvio médio e desvio padrão | não mudam | ficam multiplicados por ∣c∣ |
| variância | não muda | fica multiplicada por c² |
| CV | muda (a média muda) | não muda (c > 0) |

> [!foco] Organize antes de calcular
> Ponha os dados em rol ou monte a coluna de frequência acumulada antes de qualquer conta: mediana e quartis saem dela, e a média de uma tabela sai de Σ x·f ÷ n (em classes, Σ PM·f ÷ n). Em classes de larguras diferentes, troque frequência por densidade.

### Não confunda
- **Parâmetro × estatística**: parâmetro é fixo e da população; estatística é calculada na amostra e varia de amostra para amostra.
- **Histograma × colunas**: histograma tem barras coladas (classes contínuas); colunas são separadas (categorias).
- **Moda × frequência da moda**: a moda é o valor que mais aparece, não quantas vezes ele aparece.
- **Média × mediana diante de extremos**: o extremo puxa a média; a mediana resiste.
- **Amplitude total × interquartílica**: a total usa só o maior e o menor valor e sofre com extremos; a interquartílica (Q3 − Q1) mede os 50% centrais e resiste a eles.
- **Variância populacional × amostral**: divisor N × divisor n − 1.
- **Desvio padrão × CV**: com médias diferentes, compare a homogeneidade pelo CV, não pelo desvio padrão.
