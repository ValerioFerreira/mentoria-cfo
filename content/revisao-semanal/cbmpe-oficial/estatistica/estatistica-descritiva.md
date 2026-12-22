---
tema: "estatistica/estatistica-descritiva"
titulo: "Estatística descritiva"
disciplina: "estatistica"
paginas: 6.65
secoes: ["estatistica/probabilidade-geometrica-normas-amostragem", "estatistica/moda-pearson-moda-czuber", "estatistica/moda-king-propriedades", "estatistica/media-aritmetica-simples-propriedades", "estatistica/mediana-classes", "estatistica/moda-dados-simples-agrupados-classes", "estatistica/distribuicao-frequencias-classes", "estatistica/amplitude-total-interquartilica", "estatistica/mediana-dados-simples-agrupados", "estatistica/percentis", "estatistica/introducao-estatistica-variaveis", "estatistica/outros-graficos-representacoes-estatisticas", "estatistica/media-ponderada-media-dados-agrupados", "estatistica/medidas-posicao-notacao-somatorio", "estatistica/desvio-absoluto-medio", "estatistica/desvio-padrao", "estatistica/box-plot", "estatistica/representacao-grafica-distribuicoes-frequencias", "estatistica/media-dados-classes-media-geometrica", "estatistica/variancia", "estatistica/coeficiente-variacao-variancia-relativa", "estatistica/quartis", "estatistica/media-harmonica-desigualdade-medias", "estatistica/desvios-relacao-media-mediana", "estatistica/decis", "estatistica/series-estatisticas-apresentacao-tabular", "estatistica/tamanho-amostra-assimetria-curtose"]
---
```mapa
Estatística descritiva
- Fundamentos e coleta → 1, 2, 3
  - parâmetro (população) × estatística (amostra)
  - estratos: sorteia em todos !cai
  - traço = zero verdadeiro !pegadinha
- Organização e gráficos → 4, 5, 6
  - densidade = fᵢ/h em classes desiguais !cai
  - histograma colado; colunas separadas
- Médias → 7, 8, 9
  - Σ(xᵢ − x̄) = 0 !decorar
  - média geral: soma total ÷ total !pegadinha
  - A ≥ G ≥ H
- Mediana, moda e separatrizes → 10, 11, 12, 13
  - Md = l + [(n/2 − Fant)/fᵢ]·h !cai
  - Czuber: Δ é diferença de frequências !pegadinha
  - box plot: cercas a 1,5·DIQ
- Dispersão → 14, 15, 16
  - somar c não muda a dispersão !cai
  - menor CV = mais homogêneo !cai
- Exemplos e probabilidade geométrica → 17, 18, 19
  - tudo calculado na mesma tabela
  - encontro: 1 − ((T − t)/T)² !decorar
```

### Conceitos básicos e variáveis !cai
**Estatística** é o conjunto de técnicas para coletar, organizar, analisar e interpretar dados sob incerteza. Ramos: **descritiva** resume os dados observados; **probabilidade** modela o acaso; **inferencial** generaliza da amostra para a população. **População**: todos os elementos com a característica estudada (finita ou infinita); **amostra**: subconjunto representativo. **Censo**: exame de toda a população; **amostragem**: extração da amostra. **Parâmetro**: medida fixa da população (μ, σ); **estatística** (estimador): medida da amostra, que varia de amostra para amostra (x̄, s). **Método experimental** fixa todos os fatores menos um (laboratório); **método estatístico** observa todas as causas no ambiente real. Exemplo: pesquisa com 500 eleitores de uma cidade de 100 mil: população = os 100 mil; amostra = os 500; a proporção de votos na cidade é parâmetro, a dos 500 é estatística. **Dados brutos**: lista desordenada da coleta; **rol**: os dados em ordem crescente ou decrescente.

| Variável | Tipo | Exemplo |
|---|---|---|
| qualitativa **nominal** | categorias sem ordem | sexo, tipo sanguíneo; **códigos** como CEP e telefone |
| qualitativa **ordinal** | categorias com ordem | escolaridade, patente |
| quantitativa **discreta** | contagem | número de filhos |
| quantitativa **contínua** | medição | altura, tempo |

### Amostragem e tamanho da amostra
**Probabilísticas** (todo elemento tem chance conhecida de ser sorteado): **aleatória simples** (sorteio geral); **sistemática** (um a cada k, com `k = N/n`: N = 1.000 e n = 50 → um a cada 20); **estratificada** (estratos **homogêneos por dentro**, sorteio **em todos**; alocação proporcional `nₕ = n·Nₕ/N` ou de Neyman `nₕ = n·Nₕσₕ/Σ(Nₖσₖ)`, que dá mais unidades ao estrato mais variável: estratos de 400 (σ = 5) e 600 (σ = 10) com n = 100 recebem 40 e 60 na proporcional, 25 e 75 na de Neyman); **por conglomerados** (grupos **heterogêneos por dentro**, como bairros; sorteiam-se **alguns** grupos inteiros). **Não probabilística** (conveniência, cotas, julgamento): sem sorteio, não permite medir o erro amostral. Aumentar n reduz o erro amostral, mas **não corrige o viés** (erro sistemático da coleta: pesquisa só por telefone fixo exclui quem não tem, e entrevistar mais gente não resolve). Tamanho para estimar média: `n = (z·σ/E)²` (z: valor da normal para a confiança, 1,96 a 95%; σ: desvio padrão; E: erro máximo); para proporção: `n = z²·p·(1 − p)/E²`, com p = 0,5 sem informação prévia. Arredonde **para cima**: z = 1,96, E = 0,05, p = 0,5 → 384,16 → 385. Erro pela metade = amostra quatro vezes maior; mais confiança exige amostra maior; população finita permite reduzir n: `n = n₀/[1 + (n₀ − 1)/N]` (n₀: tamanho para população infinita; com n₀ = 384,16 e N = 2.000, n ≈ 322,4 → 323).

### Tabelas e séries estatísticas !cai !wide
Tabela tem **título** (o quê, onde, quando), **cabeçalho**, **coluna indicadora**, **corpo** e **fonte** no rodapé; é fechada em cima e embaixo por traços horizontais e **aberta nas laterais** (norma do Instituto Brasileiro de Geografia e Estatística, IBGE); quadro, ao contrário, tem bordas laterais. Traços verticais entre colunas do corpo são facultativos; a unidade de medida vai no cabeçalho ou na coluna indicadora; tabela em mais de uma página leva "Continua" e, no fim, "Conclusão". **Nenhuma casa fica em branco**: usa-se um sinal convencional.

| Sinal | Significado |
|---|---|
| traço (–) | **zero verdadeiro**: o fenômeno não ocorreu (não é dado desconhecido) |
| três pontos (...) | dado existe, mas **não está disponível** |
| x | dado **omitido por sigilo** (evita identificar o informante) |
| 0; 0,0 | valor positivo pequeno **arredondado** para zero |
| −0; −0,0 | valor negativo pequeno arredondado para zero |

**Séries** pelos três elementos (tempo, espaço e espécie, isto é, o fato investigado): **temporal** (varia o tempo; fixos local e fato), **geográfica** (varia o local), **específica** (varia a categoria). **Mista**: variam dois elementos ao mesmo tempo, em tabela de **dupla entrada** (ex.: específico-temporal). Distribuição de frequências **pontual**: cada valor com sua frequência; **por classes**: intervalos.

### Distribuição de frequências em classes
Número de classes k: `k ≈ √n` ou Sturges `k = 1 + 3,322·log n` (n = 100: 10 ou cerca de 7,6). Amplitude da classe ≈ AT/k, arredondada para cima: dados de 21 a 68 em 5 classes → 47/5 = 9,4 → h = 10 (classes 20 ⊢ 30 … 60 ⊢ 70). Convenção `a ⊢ b`: **fechado à esquerda e aberto à direita** (inclui a, exclui b, sem contar dados duas vezes). **Amplitude da classe** `h = l_sup − l_inf`; **amplitude total** `AT = x_máx − x_mín` (com classes iguais, AT = k·h). **Ponto médio** `PM = (l_inf + l_sup)/2`, que representa a classe; os PM crescem de h em h. Frequências: **absoluta** fᵢ (soma n); **relativa** `frᵢ = fᵢ/n` (soma 1 ou 100%); **acumulada crescente** (Fac: de cima para baixo até n, dados abaixo do limite superior); **acumulada decrescente** (de baixo para cima, começa em n, dados a partir do limite inferior). **Densidade** `dᵢ = fᵢ/h`: concentração por unidade de largura; é ela que compara classes de **larguras diferentes**: 0 ⊢ 10 com f = 20 (d = 2) concentra mais dados que 10 ⊢ 30 com f = 30 (d = 1,5), embora tenha frequência menor.

### Gráficos das distribuições
**Hastes** (bastões): dados discretos sem classes, uma haste por valor, sem perder informação. **Histograma**: retângulos **colados**, base na classe e **área** proporcional à frequência; com classes desiguais, a altura é a densidade fᵢ/h (classe 10 ⊢ 30 com f = 30 tem altura 1,5, não 30). **Gráfico de colunas** tem barras **separadas** (categorias). **Polígono de frequências**: une os pontos médios do topo dos retângulos e fecha no eixo com classes fictícias de frequência zero. **Curva polida**: suaviza com `fc = (f_ant + 2·f + f_post)/4`; mostra a forma (sino simétrico, assimetria positiva com cauda à direita, negativa com cauda à esquerda). **Ogiva** (de Galton): frequências **acumuladas** sobre os **limites** de classe (não os pontos médios); a crescente sai de 0 e chega a 100%; o cruzamento das ogivas crescente e decrescente, em 50%, projeta a **mediana**. Leitura: o valor em que a ogiva crescente marca 25% é Q1; 50%, a mediana; 90%, P90.

### Outros gráficos !wide
Todo gráfico deve ter simplicidade, clareza e veracidade.

| Gráfico | Para quê | Detalhe que cai |
|---|---|---|
| linhas | evolução no tempo (série temporal) | tempo no eixo horizontal |
| barras e colunas | comparar categorias | barras horizontais (rótulos longos); colunas verticais (rótulos curtos); **agrupadas** comparam subgrupos lado a lado; **empilhadas** mostram as partes de um total |
| setores (pizza) | partes de um todo | ângulo = `frᵢ·360°` (25% → 90°) |
| polar | séries cíclicas (meses, horas) | raios a partir do centro |
| cartograma | dados por região | sobre mapa, com cores ou hachuras |
| pictograma | divulgação ao público | ícones proporcionais com legenda |
| dispersão | relação entre duas variáveis | pares (x, y); mostra correlação |
| ramos e folhas | ver a forma sem perder os dados | ramo à esquerda (dezenas), folha à direita (unidades), com chave; **preserva os dados originais** (ramo 3, folhas 2 e 7 = 32 e 37) |

### Somatório e medidas de posição
Medidas de **posição** dividem-se em **tendência central** (média, mediana, moda) e **separatrizes** (quartis, decis, percentis, que não são de centralidade). A média pode ser aritmética, ponderada, geométrica ou harmônica. Regras do **somatório** Σ (soma de parcelas indexadas): `Σc = n·c`; `Σ c·xᵢ = c·Σxᵢ` (a constante sai); `Σ(xᵢ + yᵢ) = Σxᵢ + Σyᵢ`; `Σ(xᵢ + c) = Σxᵢ + n·c`. Exemplo: n = 5 e Σxᵢ = 20 → Σ(2xᵢ + 3) = 2·20 + 5·3 = 55. Atenção: `Σxᵢ²` ≠ `(Σxᵢ)²` (com 1, 2, 3: 14 × 36) e `Σxᵢyᵢ` ≠ Σxᵢ·Σyᵢ. Média resume bem dados homogêneos; com um valor extremo, a mediana é mais representativa.

### Média aritmética e ponderada !cai !wide
| Fórmula | Variáveis | Quando usar e exemplo |
|---|---|---|
| `x̄ = Σxᵢ/n` | xᵢ: dados; n: quantidade | só dados quantitativos |
| `x̄ = Σ(pᵢ·xᵢ)/Σpᵢ` | pᵢ: peso de cada valor | notas 6 (peso 2) e 8 (peso 3): 36/5 = 7,2 |
| `x̄ = Σ(xᵢ·fᵢ)/Σfᵢ` = `Σ xᵢ·frᵢ` | fᵢ: frequência (o peso); frᵢ: frequência relativa | tabela: divida pelo total de dados, **nunca pelo número de linhas** |
| `x̄ = Σ(PMᵢ·fᵢ)/Σfᵢ` | PM: ponto médio da classe | dados em classes (valor aproximado) |

Propriedades: a média fica entre o menor e o maior dado (pode não ser um deles); **Σ(xᵢ − x̄) = 0** (vale também ponderado: Σfᵢ(xᵢ − x̄) = 0, e só para a média aritmética); somar c a todos soma c à média; multiplicar por c multiplica a média por c; a média **minimiza a soma dos quadrados** dos desvios; um extremo a altera muito; incluir um valor igual à média não a altera. Pesos iguais dão a média simples; multiplicar todos os pesos pelo mesmo número não muda a média, que se aproxima do valor de maior peso. **Grupos**: converta médias em somas: turma A, 20 alunos com média 6; B, 30 com média 8 → (120 + 240)/50 = 7,2 (não 7); a média das médias só vale com grupos de mesmo tamanho ou médias iguais. **Nota que falta**: soma exigida − soma obtida, dividida pelo peso que falta (média 7 com pesos 2, 3 e 5, já tendo 6 e 8: 70 − 36 = 34, 34/5 = 6,8). **Mudança de variável** em classes: `yᵢ = (PMᵢ − a)/h`, calcule ȳ e volte com `x̄ = a + h·ȳ` (a = 25, h = 10 e ȳ = 0,05 → x̄ = 25,5; o erro comum é esquecer de multiplicar por h e somar a). **Dado que falta** pela soma nula dos desvios: 3, 5 e x com média 6 → −3 − 1 + (x − 6) = 0 → x = 10.

### Médias geométrica e harmônica
**Geométrica**: `G = ⁿ√(x₁·x₂·…·xₙ)`, só para positivos (2 e 8 → 4); o log de G é a média dos logs. Taxas acumuladas pedem a geométrica dos **fatores**, não das taxas: +10% e +20% → √(1,1·1,2) = √1,32 ≈ 1,149, média de 14,9% por período. Ponderada: pesos viram expoentes e a raiz tem ordem Σpᵢ (2 com peso 1 e 8 com peso 2: ³√(2·8²) = ³√128 ≈ 5,04). **Harmônica**: `H = n/Σ(1/xᵢ)`, inverso da média dos inversos; dois números: `H = 2ab/(a + b)`; ponderada `H = Σpᵢ/Σ(pᵢ/xᵢ)` (pesos = distâncias: 100 km a 50 km/h e 200 km a 100 km/h → 300/(2 + 2) = 75 km/h). Trechos de **mesma distância**: velocidade média = harmônica (60 e 40 km/h → 48 km/h); **mesmo tempo**: aritmética (50 km/h). Para positivos, **A ≥ G ≥ H**, iguais só se todos os valores forem iguais; para dois números, `G² = A·H` (50·48 = 2.400 = G², G ≈ 49).

### Mediana !cai
Valor central do **rol** (ordene antes!): metade dos dados abaixo, metade acima. n ímpar: termo de ordem `(n + 1)/2` ({3, 5, 7, 9, 20} → 7); n par: média dos termos `n/2` e `n/2 + 1` ({3, 5, 7, 9} → 6). **Tabela sem classes**: primeiro valor cuja frequência acumulada alcança a posição central; se a acumulada for **exatamente n/2**, a mediana é a média entre esse valor e o seguinte (valores 1, 2, 3 com frequências 5, 3, 2: Fac = 5 = n/2 → Md = 1,5). **Em classes** (supõe dados uniformes na classe): `Md = l_inf + [(n/2 − Fac_ant)/fᵢ]·h` (l_inf: limite inferior da classe mediana, a primeira com Fac ≥ n/2; Fac_ant: acumulada anterior; fᵢ: frequência da classe; h: amplitude); se Fac_ant = n/2, Md = l_inf. Exemplo: classes 0 ⊢ 4, 4 ⊢ 8, 8 ⊢ 12 com f = 3, 5, 12 (n = 20, Fac 3, 8, 20): n/2 = 10 cai em 8 ⊢ 12 → Md = 8 + [(10 − 8)/12]·4 ≈ 8,67. Propriedades: **robusta** a extremos; minimiza a **soma dos módulos** dos desvios; `Md(aX + b) = a·Md + b`. Simétrica: média = mediana; assimetria à direita: média > mediana.

### Moda !cai !wide
A moda é o **valor** de maior frequência (nunca a frequência, nem o maior valor). Conjunto **amodal** (nenhum repetido: {1, 3, 5}), unimodal ({2, 2, 5}), bimodal ({1, 1, 4, 4, 6}) ou multimodal. Única medida para qualitativa **nominal**; na **ordinal**, cabe também a mediana. Ignora extremos; somar c soma c; multiplicar por k multiplica por k. Em classes, a **classe modal** é a de maior frequência (com amplitudes diferentes, a de maior **densidade** fᵢ/hᵢ, e as densidades entram nas fórmulas). Exemplo: 0 ⊢ 10 com f = 10 (d = 1), 10 ⊢ 15 com f = 8 (d = 1,6), 15 ⊢ 30 com f = 12 (d = 0,8): a modal é 10 ⊢ 15, não a de maior f; Czuber com densidades: Δ₁ = 0,6, Δ₂ = 0,8 → Mo = 10 + 5·0,6/1,4 ≈ 12,1.

| Estimativa | Fórmula | Variáveis |
|---|---|---|
| moda bruta | ponto médio da classe modal | — |
| **Czuber** | `Mo = l + h·Δ₁/(Δ₁ + Δ₂)` | l: limite inferior da classe modal; h: amplitude; **Δ₁ = f_modal − f_anterior**; **Δ₂ = f_modal − f_posterior** (diferenças, não frequências) |
| **King** | `Mo = l + h·f_post/(f_ant + f_post)` | só as frequências das vizinhas, com a **posterior no numerador** |
| **Pearson** | `Mo ≈ 3·Md − 2·x̄` | usa mediana e média; vale para assimetria moderada |

Nenhuma é exata; são estimativas diferentes. Pearson: x̄ = 30 e Md = 28 → Mo ≈ 3·28 − 2·30 = 24 (trocar o 3 e o 2 é a armadilha). Czuber: errar usando a frequência da vizinha no lugar da diferença Δ. **Assimetria**: simétrica unimodal, x̄ = Md = Mo (na simétrica bimodal, só média e mediana coincidem); **positiva** (cauda à direita): **x̄ > Md > Mo**; **negativa** (cauda à esquerda): x̄ < Md < Mo.

### Quartis, decis e percentis
Separatrizes dividem o rol em partes iguais: **3 quartis** (4 partes de 25%), **9 decis** (10 de 10%), **99 percentis** (100 de 1%). Equivalências: `Q1 = P25`; `Q2 = Md = D5 = P50`; `Q3 = P75`. Posição: k·n/4 (quartil k), k·n/10 (decil), k·n/100 (percentil); em tabela sem classes, se a acumulada coincidir com a posição, faça a média com o valor seguinte; no rol, posição inteira leva à média desse termo com o seguinte (n = 20: Q1 = média do 5º e do 6º termos; Q3 = média do 15º e do 16º; P90 = média do 18º e do 19º). **Fórmula geral em classes** (interpolação linear, dados uniformes na classe): `Pₖ = l_inf + [(k·n/100 − Fac_ant)/fᵢ]·h`, trocando 100 por 4 (quartis) ou 10 (decis). O resultado tem de cair **dentro da classe** encontrada; se não cair, a conta errou.

### Box plot (gráfico de caixa)
Resume **cinco números**: mínimo, Q1, mediana, Q3 e máximo (não mostra a média nem o total de dados). A **caixa** vai de Q1 a Q3 e guarda cerca de 50% centrais; sua largura é a distância interquartílica `DIQ = Q3 − Q1`; cada haste (bigode) guarda cerca de 25%. **Desvio quartílico** = DIQ/2. **Outliers** (valores discrepantes) ficam além das cercas `Q1 − 1,5·DIQ` e `Q3 + 1,5·DIQ`, marcados à parte; valor **igual** à cerca não é outlier. Q1 = 10, Q3 = 20: DIQ = 10, cercas −5 e 35; 36 é outlier, 35 não. Simetria: mediana no meio da caixa e hastes iguais; mediana perto de Q1 e haste direita longa indicam assimetria positiva. Caixas de mesmo comprimento têm a mesma DIQ; separatrizes coincidentes suprimem partes do desenho (se Q1 = mínimo, some a haste esquerda). Comparando dois grupos, a caixa mais longa indica maior dispersão central; a linha da mediana mais alta, maior valor típico.

### Amplitudes, desvios e desvio médio !wide
Medidas de **dispersão** dizem quanto os dados se espalham (posição diz onde estão). **Amplitude total** `AT = x_máx − x_mín`: simples e instável (só os extremos). Em classes: limite superior da última − limite inferior da primeira, ou PM da última − PM da primeira (dão valores diferentes: classes de 0 ⊢ 10 a 40 ⊢ 50 dão 50 pelos limites e 45 − 5 = 40 pelos pontos médios). **Amplitude interquartílica** `AIQ = Q3 − Q1`: dispersão dos 50% centrais, **resistente** a extremos; semiamplitude = (Q3 − Q1)/2. **Desvio** `dᵢ = xᵢ − referência` (tem sinal): somar c aos dados não muda os desvios; multiplicar por c multiplica-os por c. Σ dos desvios em relação à média = 0; Σ dos **quadrados** é mínima em torno da **média** (base da variância); Σ dos **módulos** é mínima em torno da **mediana** (base do desvio médio). **Desvio médio absoluto** `DM = Σ|xᵢ − x̄|/n` (o módulo impede que os desvios se anulem; mesma unidade dos dados): {2, 4, 6} → (2 + 0 + 2)/3 ≈ 1,33. Agrupados: `Σfᵢ·|xᵢ − x̄|/Σfᵢ`; em classes, use os pontos médios. Tabela com valores 1, 2, 3 e frequências 1, 2, 1: média 2, DM = (1·1 + 2·0 + 1·1)/4 = 0,5 (divida pelo total de frequências, 4). O DM em relação à mediana nunca é maior que em relação à média.

### Variância e desvio padrão !cai
**Variância** = média dos quadrados dos desvios: população `σ² = Σ(xᵢ − μ)²/N`; amostra `s² = Σ(xᵢ − x̄)²/(n − 1)` (o n − 1 corrige o viés; s² sai um pouco maior). Atalho populacional: `σ² = Σxᵢ²/N − μ²` (média dos quadrados menos quadrado da média). Unidade **ao quadrado**; nunca negativa; zero só com todos os dados iguais. Agrupados: pondere os quadrados dos desvios por fᵢ; em classes, use os PM. **Desvio padrão** = raiz positiva da variância, na **unidade dos dados**; em dados agrupados, extraia a raiz só no fim. Exemplo {2, 4, 6}: média 4, Σ desvios² = 8; σ² = 8/3 ≈ 2,67; s² = 8/2 = 4, s = 2. Com somas dadas (n = 5, Σx = 20, Σx² = 100): média 4; σ² = 100/5 − 16 = 4; s² = (100 − 5·16)/4 = 5. Dada a variância 25, o desvio padrão é 5; dado o desvio 3, a variância é 9. Somar c: não muda; multiplicar por c: variância × c², desvio padrão × |c| (y = a·x + b → DP(y) = |a|·DP(x)). **Regra empírica** (dados aproximadamente normais): cerca de 68%, 95% e 99,7% dos dados a 1, 2 e 3 desvios padrão da média (média 50 e σ = 5: cerca de 68% entre 45 e 55, 95% entre 40 e 60).

### Coeficiente de variação, assimetria e curtose
**Coeficiente de variação** `CV = σ/x̄` (×100 em %): número puro (sem unidade), só para média positiva; compara a dispersão de conjuntos com médias ou unidades diferentes: **menor CV = mais homogêneo**. Ex.: média 50 e σ = 10 → CV = 20% e VR = 0,04. A: média 80, σ = 8 (CV 10%); B: média 20, σ = 4 (CV 20%): A é mais homogêneo, embora tenha o maior σ. Faixas usuais: até 15% baixa dispersão, 15% a 30% média, acima de 30% alta (convenção; o enunciado costuma dar). **Variância relativa** `VR = σ²/x̄² = CV²`. Multiplicar os dados por c > 0 não muda o CV; somar c muda (só a média muda). **Assimetria** de Pearson: `(x̄ − Mo)/s` ou `3·(x̄ − Md)/s`; positiva, cauda à direita (Mo < Md < x̄); negativa, cauda à esquerda; zero, simétrica. **Bowley** (pelos quartis): `(Q3 + Q1 − 2·Md)/(Q3 − Q1)`, entre −1 e +1, mesmo critério de sinal. **Curtose** (achatamento), coeficiente percentílico `K = (Q3 − Q1)/[2·(P90 − P10)]`: K = 0,263 é a **mesocúrtica** (normal); K < 0,263 **leptocúrtica** (afunilada); K > 0,263 **platicúrtica** (achatada).

### Exemplo completo em uma tabela de classes !wide
| Classe | fᵢ | PM | Fac |
|---|---|---|---|
| 0 ⊢ 10 | 1 | 5 | 1 |
| 10 ⊢ 20 | 5 | 15 | 6 |
| 20 ⊢ 30 | 8 | 25 | 14 |
| 30 ⊢ 40 | 4 | 35 | 18 |
| 40 ⊢ 50 | 2 | 45 | 20 |

n = 20, h = 10. **Média**: Σ PM·f = 5 + 75 + 200 + 140 + 90 = 510 → x̄ = 25,5. **Mediana**: n/2 = 10 cai na classe 20 ⊢ 30 (Fac 14 ≥ 10), Fac_ant = 6 → Md = 20 + (4/8)·10 = 25. **Moda bruta** 25; **Czuber**: Δ₁ = 8 − 5 = 3, Δ₂ = 8 − 4 = 4 → 20 + 10·3/7 ≈ 24,3; **King**: 20 + 10·4/(5 + 4) ≈ 24,4; **Pearson**: 3·25 − 2·25,5 = 24. Como x̄ > Md > Mo, a assimetria é positiva. **Q1**: posição 5, classe 10 ⊢ 20 → 10 + (4/5)·10 = 18; **Q3**: posição 15, classe 30 ⊢ 40 → 30 + (1/4)·10 = 32,5; AIQ = 14,5. **D1** (= P10): posição 2 → 10 + (1/5)·10 = 12. **P80**: posição 16, classe 30 ⊢ 40 → 30 + (2/4)·10 = 35; **P90**: posição 18 → 30 + (4/4)·10 = 40. **Box plot**: DIQ = 14,5; cercas 18 − 21,75 = −3,75 e 32,5 + 21,75 = 54,25. **Curtose**: K = 14,5/[2·(40 − 12)] ≈ 0,259, levemente leptocúrtica (< 0,263). **Variância** (populacional): Σ f·PM² = 15.100; 15.100/20 − 25,5² = 755 − 650,25 = 104,75; σ ≈ 10,2; CV ≈ 40%. **Desvio médio**: Σ f·|PM − 25,5| = 20,5 + 52,5 + 4 + 38 + 39 = 154 → DM = 7,7.

### Exemplo completo com dados brutos !wide
Rol (dados ordenados) de n = 10: 2, 4, 4, 5, 7, 8, 9, 10, 11, 20. **Média** = 80/10 = 8. **Mediana**: n par, média do 5º e do 6º termos = (7 + 8)/2 = 7,5. **Moda** = 4 (unimodal). **Amplitude total** = 20 − 2 = 18. **Desvios** em relação à média: −6, −4, −4, −3, −1, 0, 1, 2, 3, 12 (somam 0). **Desvio médio** = 36/10 = 3,6. **Variância**: Σ desvios² = 36 + 16 + 16 + 9 + 1 + 0 + 1 + 4 + 9 + 144 = 236; populacional 236/10 = 23,6 (σ ≈ 4,86); amostral 236/9 ≈ 26,2. **CV** ≈ 4,86/8 ≈ 61% (alta dispersão). Mo < Md < x̄: assimetria positiva, puxada pelo 20. **Sem o 20**: média 60/9 ≈ 6,67 e mediana 7: a média mudou muito, a mediana quase nada. **Transformação** y = 2x + 3: média 19, mediana 18, moda 11, amplitude 36, desvio médio 7,2, variância populacional 4·23,6 = 94,4.

### Probabilidade geométrica
Quando os resultados formam um contínuo (segmento, área, intervalo de tempo), `P(A) = medida de A / medida do espaço amostral` (comprimento, área ou tempo). Em uma dimensão é a distribuição uniforme contínua: ponto sorteado em [0, 10] cai entre 2 e 5 com P = 3/10. Em área: dardo que atinge ao acaso um alvo circular de raio 10 cai no centro de raio 2 com P = π·2²/(π·10²) = 4%. Figuras semelhantes com razão de lados k têm razão de áreas k² (lado pela metade, área 1/4). Ponto sorteado num quadrado de lado 2 cai no círculo inscrito (raio 1) com P = π/4 ≈ 78,5%. Probabilidade **zero não é impossibilidade**: acertar exatamente o ponto 4 tem P = 0, mas pode ocorrer. **Problema do encontro**: duas pessoas chegam ao acaso num intervalo de duração T e cada uma espera t: `P(encontro) = 1 − ((T − t)/T)²`. T = 60 min e t = 15 min → 1 − (45/60)² = 1 − 0,5625 = 0,4375.

### Quadro: tipos de amostragem
| Técnica | Como sorteia | Como aparece no enunciado |
|---|---|---|
| aleatória simples | sorteio entre todos | lista completa, todos com a mesma chance |
| sistemática | um a cada k = N/n, a partir de um início sorteado | "a cada 20 fichas da fila" |
| estratificada | sorteio **dentro de todos** os estratos (homogêneos) | divide por sexo, faixa etária, região e sorteia em cada |
| conglomerados | sorteio de **alguns grupos inteiros** (heterogêneos) | sorteia quarteirões e pesquisa todas as casas deles |
| não probabilística | sem sorteio (conveniência, cotas, julgamento) | "os primeiros que chegaram"; não mede o erro amostral |

### Quadro: medidas de posição e extremos
| Medida | Afetada por valor extremo? | Serve para qualitativa? |
|---|---|---|
| média aritmética | sim, muito | não |
| mediana | não (robusta) | só ordinal |
| moda | não | sim, inclusive nominal |
| amplitude total | sim (depende só dos extremos) | não |
| amplitude interquartílica | não | não |
| desvio padrão e variância | sim (desvios ao quadrado) | não |

### Quadro: efeito de somar ou multiplicar uma constante c
| Medida | Somar c a todos os dados | Multiplicar todos os dados por c |
|---|---|---|
| média, mediana, moda, quartis, decis, percentis | somam c | ficam multiplicadas por c |
| amplitude total, AIQ, desvio médio, desvio padrão | não mudam | ficam multiplicados por ∣c∣ |
| variância | não muda | fica multiplicada por c² |
| coeficiente de variação | muda (a média muda) | não muda (c > 0) |

> [!foco] Organize antes de calcular
> Ponha os dados em rol ou monte a coluna de frequência acumulada antes de qualquer conta: mediana, quartis, decis e percentis saem dela, e a média sai de Σ PM·f ÷ n. Em classes de larguras diferentes, troque frequência por densidade.

### Não confunda
- **Parâmetro × estatística**: parâmetro é fixo e da população; estatística é calculada na amostra e varia.
- **Estratificada × conglomerados**: estratos homogêneos, sorteio em todos; conglomerados heterogêneos, sorteio de alguns grupos inteiros.
- **Traço × três pontos × x**: traço é zero verdadeiro; três pontos, dado indisponível; x, dado sob sigilo.
- **Histograma × colunas**: histograma tem barras coladas (classes contínuas); colunas são separadas (categorias).
- **Polígono × ogiva**: polígono usa frequências simples nos pontos médios; ogiva, frequências acumuladas nos limites.
- **Moda × frequência da moda**: a moda é o valor que mais aparece, não quantas vezes aparece.
- **Czuber × King**: Czuber usa as diferenças Δ₁ e Δ₂ para a classe modal; King usa só as frequências vizinhas, com a posterior no numerador.
- **Média × mediana diante de extremos**: o extremo puxa a média; a mediana resiste.
- **Soma dos quadrados × soma dos módulos**: a dos quadrados é mínima na média; a dos módulos, na mediana.
- **Variância populacional × amostral**: divisor N × divisor n − 1.
- **Desvio padrão × CV**: com médias diferentes, compare a homogeneidade pelo CV, não pelo desvio padrão.
- **Velocidade média em mesma distância × mesmo tempo**: harmônica × aritmética.
