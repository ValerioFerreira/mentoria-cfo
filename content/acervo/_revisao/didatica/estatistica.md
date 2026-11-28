# Estatística — auditoria didática (2026-11-27)

## Visão geral
- seções lidas: 77/77 · nota média: 4,1 · seções com erro de conteúdo ou anomalia estrutural: 5 · com lacuna: 46 · com problemas de forma (KaTeX ausente/substituído por unicode): 76 · com pendências de fixação (menos de 3 questões ou sem distratores): 28
- A disciplina de Estatística no acervo MentorIA conta com 77 seções de conhecimento organizadas em 5 grandes temas: Estatística descritiva (27 seções), Análise combinatória e probabilidade (10 seções), Variáveis aleatórias e distribuições de probabilidade (23 seções), Testes de hipóteses (6 seções) e Correlação, regressão e análise de variância (11 seções).
- O acervo apresenta excelente profundidade técnica, exemplos contextualizados na rotina de serviços de emergência e segurança pública (atendimento a ocorrências, frotas de viaturas, tempos de resposta, perícias) e forte embasamento na literatura clássica nacional (Bussab & Morettin, Magalhães & Lima) e internacional (OpenStax, Wooldridge).
- Principais oportunidades de melhoria transversais identificadas:
  1. **Padronização Tipográfica KaTeX ($...$ e $$...$$)**: Em 76 das 77 seções, as equações, somatórios, raízes e frações foram digitadas sem KaTeX, utilizando exclusivamente caracteres unicode (`∑`, `√`, `σ`, `μ`, `²`, `³`, `≠`, `≤`, `≥`, `±`, `×`, `÷`) e frações em texto corrido (`a / b`). Isso prejudica a legibilidade em frações complexas, somatórios duplos, integrais de densidade e raízes fatoradas, devendo ser integralmente convertidas para KaTeX padrão (`$\sum$`, `$\frac{a}{b}$`, `$\sqrt{x}$`, `$\sigma^2$`).
  2. **Subdimensionamento das Baterias de Fixação**: 23 seções possuem apenas 1 ou 2 questões de fixação, descumprindo a régua regulamentar do acervo (mínimo de 3 questões, idealmente 4 a 5). Destaca-se o caso crítico de `testes-variancia-teste-f-p-valor` com apenas 1 questão.
  3. **Fragmentação e Fusão Artificial de Seções**: Algumas seções resultaram de junções forçadas de temas heterogêneos durante a compilação do material (como `probabilidade-geometrica-normas-amostragem`, que funde probabilidade contínua, normas tabulares do IBGE e técnicas de amostragem; `media-dados-classes-media-geometrica`, que une dados em classes a produtos de taxas; e `tamanho-amostra-assimetria-curtose`).
  4. **Pontes de Intuição Didática e Atalhos de Prova**: Necessidade de reforçar metáforas geométricas (como o cabo de guerra no histograma para a moda de Czuber, a gangorra de momentos para a média, a escala de razão para o coeficiente de variação, a matriz de confusão e o esquema visual de caudas em testes de hipóteses).

## Estatística descritiva (estatistica-descritiva)

### Introdução à Estatística e Variáveis — `estatistica/introducao-estatistica-variaveis`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum erro conceitual estrito na distinção entre população, amostra, censo e estatística descritiva versus inferencial. Todavia, a classificação de variáveis discretas é apresentada com foco restrito em conjuntos finitos de contagem, omitindo que variáveis discretas podem assumir infinitos valores enumeráveis (como o número de chamados até o primeiro acidente, com suporte em $\mathbb{N}$).
- **Lacunas**:
  1. Classificação das escalas de mensuração de Stevens (1946): omite as quatro escalas fundamentais frequentemente cobradas por Cebraspe e FGV — Nominal (rótulos sem hierarquia), Ordinal (categorias com ordenação intrínseca), Intervalar (diferenças com significado, zero arbitrário/relativo, como temperatura em Celsius) e Razão (zero absoluto natural, como massa, tempo e salário).
  2. Distinção formal entre estimador e estimativa: falta esclarecer que estimador é uma variável aleatória (regra/fórmula como $\bar{X}$), enquanto estimativa é a realização numérica concreta calculada na amostra (como $\bar{x} = 14,2$).
- **Didática**: Apresentação clara e contextualizada em gestão pública e defesa civil. A narrativa inicial é envolvente, mas carece de um diagrama visual em árvore sintetizando a decisão passo a passo de categorização de qualquer variável de prova.
- **Como eu explicaria**:
  - Utilizaria o "Algoritmo Mental das Três Perguntas":
    1. *Os valores são numéricos e permitem operações aritméticas com sentido físico?* Se NÃO $\to$ Qualitativa. Se SIM $\to$ Quantitativa.
    2. *Se Qualitativa: existe uma hierarquia de precedência natural (como posto militar ou escolaridade)?* Se SIM $\to$ Ordinal. Se NÃO $\to$ Nominal.
    3. *Se Quantitativa: surge de contagem de saltos inteiros ou de medição contínua em uma régua/cronômetro?* Se contagem $\to$ Discreta. Se medição contínua com infinitas subdivisões $\to$ Contínua.
  - Apresentaria a metáfora do "Zero Absoluto": se a temperatura marca $0^\circ\text{C}$, isso não significa ausência total de calor (logo é escala intervalar, e $40^\circ\text{C}$ não é "o dobro de calor" de $20^\circ\text{C}$); já se uma ocorrência demorou 0 minutos, há ausência de tempo (escala de razão, onde 40 min é o dobro de 20 min).
  - Referências: OpenStax *Introductory Statistics* (Chapter 1: Sampling and Data); Bussab & Morettin (*Estatística Básica*, Cap. 2: Variáveis Unidimensionais); Stevens, S. S. (*On the Theory of Scales of Measurement*, 1946).
- **Forma**: Regular. Não utiliza KaTeX; notação matemática redigida em unicode simples (`σ`, `μ`). Recomenda-se conversão integral para KaTeX (`$\sigma$`, `$\mu$`).
- **Fixação**: 6 questões da banca TEC comentadas com distratores bem justificados.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar as 4 escalas de Stevens, distinção estimador x estimativa e conversão para KaTeX).

### Séries Estatísticas e Apresentação Tabular — `estatistica/series-estatisticas-apresentacao-tabular`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Classificação correta em séries temporais/cronológicas, geográficas/territoriais e específicas/qualitativas, além de séries conjugadas/mistas e tabelas de dupla entrada.
- **Lacunas**:
  1. Normas de Apresentação Tabular do IBGE (Resolução 886/1966 e manual de 1993): omite as convenções padronizadas de preenchimento das células — traço (`-`) para dado rigorosamente nulo; reticências (`...`) para dados não disponíveis ou desconhecidos; zero (`0`) para valor numérico não nulo, porém inferior à metade da unidade de medida adotada; e ponto de interrogação (`?`) quando há dúvida quanto à exatidão do dado.
  2. Regra das bordas laterais abertas: não ressalta a regra formal do IBGE de que tabelas estatísticas não devem ter linhas verticais fechando as laterais externas esquerda e direita (distinção formal entre quadro e tabela).
- **Didática**: Boa divisão didática dos elementos obrigatórios de uma tabela (título, cabeçalho, coluna indicadora, corpo e rodapé com notas e fontes).
- **Como eu explicaria**:
  - Apresentaria a regra mnemônica dos "Três Pilares da Realidade: Época, Local e Fenômeno":
    - Se a Época varia e o resto fica fixo: Série Temporal / Histórica.
    - Se o Local varia e o resto fica fixo: Série Geográfica / Territorial.
    - Se o Fenômeno varia e o resto fica fixo: Série Específica / Categórica.
    - Se dois ou três variarem juntos: Série Conjugada ou Mista (ex.: Temporal-Geográfica).
  - Referências: IBGE (*Normas de Apresentação Tabular*, 3ª ed., 1993); Crespo, A. A. (*Estatística Fácil*, Cap. 2).
- **Forma**: Regular. Tabelas markdown limpas, porém ausência de KaTeX em fórmulas.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir as convenções do IBGE para células e a distinção formal entre quadro e tabela, migrando para KaTeX).

### Distribuição de Frequências por Classes — `estatistica/distribuicao-frequencias-classes`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum erro conceitual, mas a fórmula de Sturges aparece grafada genericamente como `k = 1 + 3,3 * log(n)` sem especificar que o logaritmo deve ser obrigatoriamente na base 10 ($\log_{10} n$), o que frequentemente induz o estudante a aplicar o logaritmo natural ($\ln$).
- **Lacunas**:
  1. Origem da constante de Sturges: não esclarece que $3,322 \approx \frac{1}{\log_{10} 2}$, decorrente da expansão binomial $(1+1)^{k-1} = 2^{k-1} = n$.
  2. Ajuste de amplitude e classes abertas: falta explicar como lidar com classes com extremos abertos nas pontas (ex.: "mais de 60 anos"), que impedem o cálculo exato do ponto médio e de médias aritméticas.
- **Didática**: Passo a passo bem esquematizado da construção da tabela (Rol $\to$ Amplitude Total $\to$ Escolha de $k$ $\to$ Amplitude de classe $h = AT/k$ $\to$ Limites dos intervalos). Falta um diagrama conectando a frequência simples ($f_i$) com a densidade de frequência ($d_i = f_i/h$).
- **Como eu explicaria**:
  - Apresentaria o "Método dos 5 Degraus de Organização de Dados":
    1. Amplitude Total: $AT = X_{\max} - X_{\min}$.
    2. Quantidade de classes: se $n \le 50$, use $k \approx \sqrt{n}$; se $n > 50$, use Sturges $k \approx 1 + 3,322 \log_{10} n$. Sempre arredonde $k$ para o inteiro mais próximo.
    3. Amplitude do intervalo: $h = \frac{AT}{k}$, SEMPRE arredondando para cima para garantir que o último dado não fique de fora.
    4. Limites de classe: definir intervalos fechados à esquerda $[a, b[$ (símbolo $a \vdash b$).
    5. Ponto médio: $x_i = \frac{a+b}{2}$, que substitui todos os dados da classe nos cálculos posteriores.
  - Referências: Bussab & Morettin (Cap. 2); OpenStax *Introductory Statistics* (Chapter 2: Descriptive Statistics); Sturges, H. A. (*The Choice of a Class Interval*, 1926).
- **Forma**: Sem KaTeX. Notação de raiz unicode (`√n`) e frações em ascii.
- **Fixação**: Apenas 2 questões! Descumpre o piso de 3 questões mínimas regulamentares do acervo.
- **Sugestão de ação**: AJUSTES PONTUAIS (especificar base 10 na fórmula de Sturges, expandir a bateria para no mínimo 3 a 4 questões e migrar para KaTeX).

### Representação Gráfica das Distribuições de Frequências — `estatistica/representacao-grafica-distribuicoes-frequencias`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum erro conceitual, mas omite o destaque enfático para a regra de ouro do histograma com classes desiguais.
- **Lacunas**:
  1. Classes de amplitudes desiguais: não salienta com a devida ênfase que, no histograma, a ÁREA do retângulo representa a frequência. Quando as classes têm larguras ($h_i$) desiguais, o eixo vertical DEVE obrigatoriamente representar a densidade de frequência ($d_i = f_i / h_i$) e não a frequência simples, sob pena de gerar aberrações e distorções visuais gravíssimas.
  2. Fechamento do polígono de frequências: falta detalhar que o polígono deve ser fechado nas duas pontas ligando-se aos pontos médios das classes fictícias anterior e posterior, com frequência zero, garantindo que a área total sob o polígono seja rigorosamente igual à área total do histograma.
- **Didática**: Bons diagramas em mermaid ilustrando o histograma, o polígono e a ogiva de Galton. A dedução gráfica da mediana pelo cruzamento das ogivas crescente e decrescente é muito boa.
- **Como eu explicaria**:
  - A metáfora da "Massa de Pão e a Densidade": se você tem 20 pessoas em um intervalo de largura 5 e 20 pessoas em um intervalo de largura 10, colocar as duas barras com a mesma altura faria o segundo intervalo parecer duas vezes mais populoso! Como a área total é a quantidade de pessoas, a altura deve ser a densidade ($d_i = f_i / h_i$).
  - O "Teorema do Cruzamento das Ogivas": desenhar a Ogiva Crescente ($F_{asc}$) e a Ogiva Decrescente ($F_{desc}$). O ponto de interseção das duas curvas ocorre exatamente no nível de 50% dos dados; baixando uma perpendicular ao eixo horizontal $X$, encontra-se exatamente o valor da Mediana ($Md$).
  - Referências: OpenStax *Introductory Statistics* (Chapter 2: Displaying Data); Bussab & Morettin (Cap. 2).
- **Forma**: Não adota KaTeX.
- **Fixação**: Apenas 2 questões de fixação. Necessário expandir para no mínimo 3 itens.
- **Sugestão de ação**: AJUSTES PONTUAIS (reforçar a regra da densidade em classes desiguais, ampliar a bateria de fixação e adotar KaTeX).

### Outros Gráficos e Representações Estatísticas — `estatistica/outros-graficos-representacoes-estatisticas`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Gráficos de barras, colunas, pizza (setores), gráficos de dispersão e diagrama de ramos e folhas (*stem-and-leaf*).
- **Lacunas**:
  1. Falácia dos gráficos 3D e corte de eixo (quebra de escala): omitir o alerta crítico sobre gráficos com perspectiva tridimensional (onde fatias da frente parecem falsamente maiores que fatias do fundo) e gráficos com eixo vertical truncado sem passar pela origem (zero baseline), técnica ardilosa de distorção estatística muito cobrada em bancas como FGV e Cebraspe.
  2. Diagrama de ramos e folhas com repetição de dígitos no ramo: falta mostrar a divisão de ramos em submúltiplos (ramos divididos em duas partes: dígitos 0-4 e 5-9) para amostras densas.
- **Didática**: Relação de proporcionalidade angular do gráfico de setores bem explicada por regra de três ($lpha_i = f_r \cdot 360^\circ$).
- **Como eu explicaria**:
  - A "Regra de Integridade Gráfica de Edward Tufte":
    1. Barras e colunas devem SEMPRE partir do zero. Truncar o eixo $Y$ faz uma variação de 2% parecer um abismo de 200%.
    2. No diagrama de ramos e folhas, convidar o aluno a "inclinar a cabeça 90 graus para a esquerda": o diagrama se transforma instantaneamente no histograma da distribuição, com a vantagem insubstituível de preservar o valor numérico exato de cada dado original.
  - Referências: Tufte, E. R. (*The Visual Display of Quantitative Information*); OpenStax Ch. 2.
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões. Insuficiente.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir alertas contra gráficos truncados e 3D, expandir fixação para 3 itens e migrar para KaTeX).

### Probabilidade geométrica, normas de apresentação de dados e amostragem — `estatistica/probabilidade-geometrica-normas-amostragem`
- Nota: 3 · Prioridade: ALTA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum erro conceitual individual nas fórmulas, mas há grave anomalia na composição da seção: foram agregados em um único arquivo de 3.248 palavras três temas com naturezas pedagógicas completamente dissociadas: probabilidade contínua/geométrica, normas regulamentares de tabelas do IBGE e métodos de amostragem populacional.
- **Lacunas**:
  1. Probabilidade geométrica restrita à 1 dimensão: limita-se a comprimentos em retas, omitindo o clássico problema bidimensional de encontro em planos (como o encontro de dois agentes que chegam independentemente entre 12h e 13h, gerando cálculo de áreas poligonais no quadrado $[0, 1] \times [0, 1]$).
  2. Amostragem estratificada: não apresenta a formulação da alocação ótima de Neyman (que pondera pela variância de cada estrato $n_h \propto N_h S_h$), restringindo-se à alocação proporcional.
- **Didática**: O texto salta de integrais geométricas para regras formais de traço e cabeçalho do IBGE e depois para amostragem sistemática com passo $k = N/n$. O aluno perde o fio da meada. Contém ainda um excesso de 17 quadros de destaque (callouts), gerando poluição visual.
- **Como eu explicaria**:
  - Reorganizaria em blocos mentais estanques:
    - *Pilar 1: Probabilidade Geométrica*: A probabilidade como a razão de medidas espaciais $P(A) = \frac{\text{Medida}(A)}{\text{Medida}(\Omega)}$ (comprimento/comprimento, área/área ou volume/volume). Apresentar o problema clássico do encontro no quadrado de tempo.
    - *Pilar 2: A Tríade da Amostragem Probabilística*:
      - Aleatória Simples: sorteio puro tipo loteria (urna com todas as bolas).
      - Sistemática: sorteio de uma partida inicial aleatória $r \in [1, k]$ e saltos regulares de $k = N/n$ elementos (risco: periodicidade oculta).
      - Estratificada: população heterogênea dividida em estratos internamente homogêneos (garante representatividade de minorias).
      - Conglomerados: população dividida em grupos naturalmente heterogêneos (quarteirões, escolas, unidades), sorteando-se os conglomerados inteiros (economia logística).
  - Referências: Morgado et al. (*Análise Combinatória e Probabilidade*, SBM); OpenStax Ch. 1; Bussab & Morettin (Cap. 10).
- **Forma**: Não usa KaTeX. Sobrecarga de callouts (17 caixas).
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: REESCREVER PARTE (reestruturar a segregação dos 3 tópicos, reduzir callouts para o patamar padrão de 5 a 6, incluir probabilidade em áreas 2D e converter para KaTeX).

### Medidas de posição e notação de somatório — `estatistica/medidas-posicao-notacao-somatorio`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Explicação sólida da notação $\sum$, índices inferior e superior e propriedades aditivas e multiplicativas por constante.
- **Lacunas**:
  1. Distributiva em potências e produtos: não enfatiza com letras de alerta a pegadinha universal em provas de que somatório NÃO comuta com produto e potência: $\sum x_i y_i \neq (\sum x_i)(\sum y_i)$ e $\sum x_i^2 \neq (\sum x_i)^2$.
  2. Somatórios duplos: omite a notação $\sum_{i=1}^n \sum_{j=1}^m x_{ij}$, indispensável para tabelas de dupla entrada e ANOVA.
- **Didática**: A analogia do somatório como um "laço de repetição de programação" com acumulador é excelente para iniciantes.
- **Como eu explicaria**:
  - Explicaria o somatório como uma "Esteira Rolante com Carimbo de Índice": cada elemento que passa pela esteira recebe uma etiqueta de 1 a $n$. Mostrar o "Quadrado da Soma vs Soma dos Quadrados": desenhar um quadrado geométrico de lado $(a+b)$ cuja área é $(a+b)^2 = a^2 + b^2 + 2ab$, provando visualmente por que $(\sum x_i)^2$ é sempre maior que $\sum x_i^2$ para dados positivos.
  - Referências: Khan Academy (Notação Sigma); Bussab & Morettin (Cap. 3).
- **Forma**: Sem KaTeX. Notação de somatório em unicode `Σ` sem índices posicionados verticalmente.
- **Fixação**: 3 questões da banca TEC comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar o alerta formal para $\sum x_i^2 \neq (\sum x_i)^2$, somatório duplo e migrar para KaTeX $\sum_{i=1}^n x_i$).

### Média aritmética simples e suas propriedades — `estatistica/media-aritmetica-simples-propriedades`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. As propriedades cardeais da média estão corretas: soma dos desvios igual a zero ($\sum (x_i - \bar{x}) = 0$), minimização dos quadrados dos desvios ($\sum (x_i - c)^2$ é mínimo se $c = \bar{x}$) e linearidade ($\bar{Y} = a\bar{X} + b$).
- **Lacunas**:
  1. Método do desvio provisório e mudança de escala: falta ensinar o método prático da variável reduzida ($u_i = \frac{x_i - x_0}{c}$), técnica clássica de concurso que transforma cálculos com números gigantescos de 4 dígitos em contas com números inteiros de 1 dígito à mão.
  2. Média combinada de subgrupos: falta formalizar $\bar{X}_{global} = \frac{n_1 \bar{X}_1 + n_2 \bar{X}_2}{n_1 + n_2}$.
- **Didática**: O texto destaca bem a vulnerabilidade da média aritmética perante valores extremos (outliers). Contudo, falta uma ilustração visual do ponto de apoio.
- **Como eu explicaria**:
  - A metáfora da "Gangorra em Equilíbrio Físico": a média aritmética é o centro de gravidade (baricentro) da distribuição. Se colocarmos massas unitárias em uma régua graduada sobre cada valor observado, a régua se equilibrará perfeitamente se apoiada sobre a média. Isso explica fisicamente por que a soma dos desvios à esquerda (negativos) anula a soma dos desvios à direita (positivos): $\sum (x_i - \bar{x}) = 0$.
  - O paradoxo de Bill Gates no bar: mostrar como 9 clientes com salário de R$ 2.000 passam a ter renda média de 100 milhões se Bill Gates entrar no bar, demonstrando que a média aritmética NÃO é uma medida de localização resistente.
  - Referências: OpenStax *Introductory Statistics* (Chapter 2); Bussab & Morettin (Cap. 3).
- **Forma**: Sem KaTeX (`x̄ = (Σ xᵢ) / n`). Converter para $\bar{x} = \frac{\sum_{i=1}^n x_i}{n}$.
- **Fixação**: Apenas 2 questões! Necessário expandir para 3 ou 4 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a técnica da variável reduzida, expandir a bateria de fixação e migrar para KaTeX).

### Média ponderada e média para dados agrupados — `estatistica/media-ponderada-media-dados-agrupados`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Fórmulas $\bar{x}_p = \frac{\sum p_i x_i}{\sum p_i}$ e para dados agrupados em tabelas de frequências simples $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$ apresentadas com clareza.
- **Lacunas**: Não explicita a conexão direta entre frequência relativa e peso: demonstrar que $\bar{x} = \sum f_{ri} x_i$, isto é, a média para dados agrupados é a soma do produto de cada valor pela sua frequência relativa (o que pavimenta o caminho conceitual para a Esperança Matemática em probabilidade $E[X] = \sum x_i P(X = x_i)$).
- **Didática**: Boa diferenciação entre peso subjetivo (importância em uma prova) e frequência observada (repetição factual de ocorrências).
- Como eu explicaria:
  - Ensinaria que a média ponderada nada mais é do que uma média simples na qual "preguiçosamente" agrupamos os números repetidos em vez de escrevê-los um por um. A frequência $f_i$ é o número de clones do dado $x_i$.
  - Destacaria a ponte com a probabilidade: "Fixem a fórmula $\bar{x} = \sum x_i f_{ri}$; quando trocarmos a frequência relativa $f_{ri}$ pela probabilidade teórica $P(X=x_i)$, vocês terão acabado de deduzir a Esperança Matemática!".
  - Referências: OpenStax Ch. 2; Khan Academy.
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões bem estruturadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (conectar com esperança matemática e migrar para KaTeX).

### Média para dados em classes e média geométrica — `estatistica/media-dados-classes-media-geometrica`
- Nota: 3 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum erro conceitual, mas ocorre a junção heterogênea de dois assuntos: o cálculo aproximado da média aritmética em intervalos de classes e a média geométrica multiplicativa ($G = \sqrt[n]{x_1 \dots x_n}$).
- **Lacunas**:
  1. Hipótese de distribuição uniforme na classe: não explicita o pressuposto teórico de que a aproximação por ponto médio ($x_i = \frac{l_i + L_i}{2}$) assume que os dados estão uniformemente distribuídos no interior do intervalo ou concentrados simetricamente no ponto central.
  2. Média geométrica em taxas compostas: falta ensinar o cálculo de taxa média de variação acumulada: $\bar{i}_g = \sqrt[n]{(1+i_1)(1+i_2)\dots(1+i_n)} - 1$, item fundamental em finanças e estatística econômica.
- **Didática**: O método da fatoração em números primos para extrair raízes à mão em provas sem calculadora é excelente. Porém, a transição entre o cálculo com pontos médios e a média geométrica é artificial.
- **Como eu explicaria**:
  - Explicaria a Média Geométrica como a "Média Correta para Processos Multiplicativos e Taxas": Se uma ação dobra de valor no ano 1 (+100%, fator 2,0) e cai pela metade no ano 2 (-50%, fator 0,5), a média aritmética dos fatores é $(2,0 + 0,5)/2 = 1,25$ (lucro aparente de 25%). Mas quem investiu R$ 1.000 passou para 2.000 e voltou para 1.000 (ganho real = 0%). A média geométrica dá a resposta exata: $G = \sqrt{2,0 \times 0,5} = \sqrt{1} = 1,0$ (variação real nula!).
  - Propriedade logarítmica: $\log G = \frac{1}{n} \sum \log x_i$ (o logaritmo da média geométrica é a média aritmética dos logaritmos).
  - Referências: Bussab & Morettin (Cap. 3); OpenStax Ch. 2.
- **Forma**: Sem KaTeX. Notação de raiz $n$-ésima rudimentar em ascii.
- **Fixação**: Apenas 2 questões de fixação. Insuficiente.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir taxas acumuladas, hipótese de concentração no ponto médio, ampliar fixação para 3 itens e migrar para KaTeX).

### Média harmônica e desigualdade das médias — `estatistica/media-harmonica-desigualdade-medias`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. A definição formal $H = \frac{n}{\sum \frac{1}{x_i}}$, o caso particular para dois termos $H = \frac{2ab}{a+b}$ e a desigualdade clássica $H \le G \le \bar{x} \le Q$ (com igualdade se e somente se todos os dados forem idênticos) estão corretos.
- **Lacunas**: Falta mostrar o caso em que as distâncias percorridas em velocidades diferentes NÃO são iguais (situação em que a média harmônica simples falha, exigindo média harmônica ponderada pelas distâncias).
- **Didática**: Aplicação intuitiva em velocidade média para ida e volta de viatura com distâncias idênticas.
- **Como eu explicaria**:
  - O "Critério da Posição da Grandeza no Quociente":
    - Se a grandeza constante está no DENOMINADOR da taxa (ex.: km/h com tempo fixo em horas no denominador) $\to$ use Média Aritmética.
    - Se a grandeza constante está no NUMERADOR da taxa (ex.: km/h com distância fixa em km no numerador) $\to$ use Média Harmônica.
  - A demonstração geométrica da desigualdade $H \le G \le \bar{x}$: construir uma semicircunferência de diâmetro $a+b$; o raio é a média aritmética $\frac{a+b}{2}$, a altura perpendicular é a média geométrica $\sqrt{ab}$ e a projeção na hipotenusa é a média harmônica. Fica visualmente evidente que $H \le G \le \bar{x}$!
  - Referências: IMPA (Elon Lages Lima, *Meu Professor de Matemática*); OpenStax Ch. 2.
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a demonstração geométrica na semicircunferência e converter para KaTeX).

### Moda para dados simples, agrupados e em classes — `estatistica/moda-dados-simples-agrupados-classes`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Definição precisa de moda (valor de máxima frequência), classificações em amodal, unimodal, bimodal e multimodal, e definição da moda bruta em classes como o ponto médio da classe modal.
- **Lacunas**: Omissão das armadilhas da moda bruta quando as classes possuem amplitudes desiguais (onde a classe modal NÃO é necessariamente a de maior frequência simples, mas sim a de maior densidade de frequência).
- **Didática**: Excelente contextualização da moda no comércio e em estoques operacionais (tamanho de fardamento mais requisitado).
- **Como eu explicaria**:
  - Explicaria que a Moda é a única medida de tendência central aplicável a variáveis qualitativas nominais (não se pode calcular a média da cor dos olhos, mas pode-se determinar a cor modal).
  - Alerta de prova para classes desiguais: antes de apontar a classe modal, verifique se as amplitudes $h$ são iguais. Se forem diferentes, divida $f_i$ por $h_i$; a classe modal é a de maior quociente (maior densidade).
  - Referências: OpenStax Ch. 2; Bussab & Morettin (Cap. 3).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o alerta de identificação da classe modal por densidade e migrar para KaTeX).

### Moda de Pearson e moda de Czuber — `estatistica/moda-pearson-moda-czuber`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Relação empírica de Pearson $Mo \approx 3Md - 2\bar{x}$ e a fórmula de Czuber $Mo = l_i + h \cdot \frac{\Delta_1}{\Delta_1 + \Delta_2}$ (com $\Delta_1 = f_{mo} - f_{ant}$ e $\Delta_2 = f_{mo} - f_{post}$) formuladas com rigor.
- **Lacunas**: Não explicita o procedimento para casos de borda: se a classe modal for a primeira classe da distribuição, assume-se $f_{ant} = 0$; se for a última classe, assume-se $f_{post} = 0$.
- **Didática**: A dedução geométrica de Czuber no topo das barras do histograma por semelhança de triângulos é um dos pontos mais fortes da didática do acervo.
- **Como eu explicaria**:
  - A metáfora do "Cabo de Guerra entre as Classes Vizinhas": O ponto médio da barra modal é a posição neutra. A barra anterior puxa a moda para a esquerda com força proporcional a $\Delta_1 = f_{mo} - f_{ant}$; a barra posterior puxa a moda para a direita com força $\Delta_2 = f_{mo} - f_{post}$. Se a anterior for mais alta (isto é, $\Delta_1$ menor), a moda se desloca para a esquerda. A razão $\frac{\Delta_1}{\Delta_1 + \Delta_2}$ dá a cota exata desse deslocamento dentro do intervalo de amplitude $h$.
  - Mnemônica da relação empírica de Pearson: "Três Medianas menos Duas Médias" ($Mo = 3Md - 2\bar{x}$). Ordem alfabética inversa dos coeficientes (3 para Mediana, 2 para Média).
  - Referências: Crespo (*Estatística Fácil*); Bussab & Morettin (Cap. 3).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Necessário expandir para 3 itens.
- **Sugestão de ação**: AJUSTES PONTUAIS (tratar casos de borda com $f=0$, ampliar fixação e migrar para KaTeX).

### Moda de King, classes de amplitudes diferentes e propriedades — `estatistica/moda-king-propriedades`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Fórmula de King $Mo = l_i + h \cdot \frac{f_{post}}{f_{ant} + f_{post}}$ e o ajuste por densidades em classes de amplitudes desiguais apresentados de forma consistente.
- **Lacunas**: Falta uma tabela comparativa com os valores numéricos das quatro modas (Bruta, Czuber, King e Pearson) calculadas sobre um mesmo conjunto de dados, ressaltando que King desconsidera o valor da frequência modal $f_{mo}$ (depende estritamente das frequências vizinhas).
- **Didática**: Muito boa a regra de contraste entre Czuber e King.
- **Como eu explicaria**:
  - A Mnemônica do "Rei Egoísta (King)": O Rei está sentado no trono (classe modal), não se importa consigo mesmo ($f_{mo}$ NÃO entra na fórmula) e olha apenas para seus vizinhos. E como todo rei olha para o futuro/sucessão, coloca a classe posterior no numerador: $h \cdot \frac{f_{post}}{f_{ant} + f_{post}}$.
  - Mostrar que se as duas classes vizinhas tiverem frequências idênticas ($f_{ant} = f_{post}$), a fração vira $\frac{f}{2f} = \frac{1}{2}$, e a moda de King coincide exatamente com o ponto médio da classe modal ($l_i + h/2$).
  - Referências: Toledo & Ovalle (*Estatística Básica*); Bussab & Morettin.
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões. Abaixo da régua mínima de 3 itens.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar quadro comparativo das 4 modas, expandir fixação para 3 itens e migrar para KaTeX).

### Mediana: rol e dados agrupados sem classes — `estatistica/mediana-dados-simples-agrupados`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Identificação correta da posição para $n$ ímpar (termo $\frac{n+1}{2}$) e para $n$ par (média dos termos $\frac{n}{2}$ e $\frac{n}{2}+1$).
- **Lacunas**: Poderia antecipar a demonstração da propriedade fundamental da mediana como minimizadora da soma dos desvios absolutos: $\sum |x_i - c|$ é mínimo se $c = Md$.
- **Didática**: Seção densa e completa (3.051 palavras), com 6 diagramas e excelente detalhamento de como usar a coluna de frequência acumulada ($F_i$) para localizar a classe mediana sem abrir o rol.
- **Como eu explicaria**:
  - A analogia da "Fila Indiana Ordenada": a mediana é o elemento posicionado exatamente no meio da fila, que divide o grupo em duas metades com igual número de elementos. A mediana é uma medida de localização *resistente* a perturbações extremas: se a pessoa mais alta do mundo entrar no fim da fila, a média sobe imediatamente, mas a mediana permanece inalterada.
  - Para dados agrupados em tabela: calcular $n/2$; a mediana é o primeiro valor cuja frequência acumulada $F_i$ for maior ou igual a $n/2$.
  - Referências: OpenStax *Introductory Statistics* (Chapter 2); Khan Academy.
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas com alto detalhamento.
- **Sugestão de ação**: MANTER (com conversão pontual para KaTeX).

### Mediana em classes e propriedades — `estatistica/mediana-classes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Fórmula de interpolação linear $Md = l_i + h \cdot \frac{\frac{n}{2} - F_{ant}}{f_{md}}$ e o caso em que $F_{ant} = n/2$ (a mediana recai no próprio limite inferior $l_i$) descritos com precisão.
- **Lacunas**: Nenhuma lacuna conceitual expressiva.
- **Didática**: Excelente. Bateria com 6 questões oficiais comentadas e derivação por semelhança de triângulos na ogiva de Galton.
- **Como eu explicaria**:
  - A fórmula de interpolação explicada como "Regra de Três na Estrada":
    - O intervalo de classe é uma estrada que vai de $l_i$ até $L_i$ (comprimento $h$).
    - Ao longo dessa estrada, estão distribuídas $f_{md}$ pessoas de forma homogênea.
    - Nós já deixamos para trás $F_{ant}$ pessoas antes do início dessa estrada. Para alcançar a pessoa do meio ($n/2$), quantas pessoas precisamos caminhar dentro dessa estrada? Resposta: $\frac{n}{2} - F_{ant}$.
    - Que fração da estrada precisamos percorrer? $\frac{\frac{n}{2} - F_{ant}}{f_{md}}$.
    - Multiplicamos essa fração pelo comprimento da estrada ($h$) e somamos ao ponto de partida ($l_i$). Não é preciso decorar a fórmula: é pura cinemática de deslocamento linear!
  - Referências: Bussab & Morettin (Cap. 3); OpenStax Ch. 2.
- **Forma**: Sem KaTeX.
- **Fixação**: 6 questões excelentes com distratores dissecados.
- **Sugestão de ação**: MANTER (apenas migrar a notação para KaTeX).

### Quartis e medidas separatrizes — `estatistica/quartis`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Divisão em 4 partes de 25% ($Q_1, Q_2 = Md, Q_3$) e interpolação linear em classes $Q_k = l_i + h \cdot \frac{\frac{k \cdot n}{4} - F_{ant}}{f_k}$.
- **Lacunas**: Falta esclarecer as diferentes convenções de cálculo de quartis em pequenas amostras discretas de dados não agrupados (método de Tukey/Moore & McCabe — que exclui ou inclui a mediana na partição inferior e superior — versus a regra de interpolação percentílica adotada pelo R e Excel), divergência que gera dúvidas nos alunos em questões da FCC e Cesgranrio.
- **Didática**: Diagramas de fluxo bem estruturados ilustrando o particionamento em quartis.
- **Como eu explicaria**:
  - A metáfora das "Três Dobras na Folha de Papel": pegue uma fita métrica com todos os dados ordenados. Dobre ao meio $\to$ vinco da Mediana ($Q_2$). Dobre a metade inferior ao meio $\to$ vinco do Primeiro Quartil ($Q_1$, 25% abaixo). Dobre a metade superior ao meio $\to$ vinco do Terceiro Quartil ($Q_3$, 75% abaixo).
  - Regra prática para provas sem classes:
    - Calcule a posição $p = \frac{k \cdot (n+1)}{4}$. Se $p$ for inteiro, o quartil é o termo daquela posição. Se $p$ terminar em $,5$, é a média dos dois termos adjacentes.
  - Referências: OpenStax *Introductory Statistics* (Chapter 2: Quartiles); Bussab & Morettin.
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (esclarecer convenções de cálculo em dados discretos e migrar para KaTeX).

### Decis e interpolação linear — `estatistica/decis`
- Nota: 3 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Fórmulas de interpolação $D_k = l_i + h \cdot \frac{\frac{k \cdot n}{10} - F_{ant}}{f_k}$ corretas.
- **Lacunas**: Texto excessivamente enxuto (1.449 palavras). Falta conectar o conceito de decil às aplicações em indicadores econômicos e sociais de concursos (como a Razão $D_{10}/D_1$ ou $D_9/D_1$ de desigualdade de renda, Curva de Lorenz e índice de Gini).
- **Didática**: A extrapolação da fórmula da mediana para decis é natural, mas a seção é apressada e carece de maior variedade de problemas práticos.
- **Como eu explicaria**:
  - A escala decimal de corte: 9 pontos de corte dividem a distribuição em 10 grupos de 10%.
  - Tabela obrigatória de equivalências imediatas para ganhar tempo de prova:
    - $D_1 = P_{10}$
    - $D_2 = P_{20}$
    - $D_5 = Q_2 = Md = P_{50}$ (O Ponto Central Universal)
    - $D_8 = P_{80}$
  - Explicar como bancas policiais cobram decis: "Os candidatos situados acima do 9º decil ($D_9$) estão dispensados da prova física (isto é, os 10% melhores)".
  - Referências: Bussab & Morettin (Cap. 3); OpenStax Ch. 2.
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões. Abaixo do padrão regulamentar.
- **Sugestão de ação**: AJUSTES PONTUAIS (ampliar com indicadores de desigualdade e notas de corte, adicionar ao menos 1 questão na fixação e converter para KaTeX).

### Percentis e a fórmula geral das separatrizes — `estatistica/percentis`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Fórmula geral unificada $P_k = l_i + h \cdot \frac{\frac{k \cdot n}{100} - F_{ant}}{f_k}$.
- **Lacunas**: Não aborda o conceito inverso: o "posto percentílico" (*percentile rank*), que consiste em determinar, dado um valor $x$, qual a porcentagem da distribuição que se situa abaixo dele.
- **Didática**: Muito boa a correlação com notas de corte em vestibulares/concursos e curvas de crescimento infantil e ganho de massa da OMS.
- **Como eu explicaria**:
  - A régua milimétrica dos 100 pedaços: 99 cortes dividem os dados em 100 partes de 1%.
  - O axioma mental de concurso: "Percentil não é nota; percentil é ultrapassagem!". Se você tirou nota 72 e seu resultado foi $P_{95}$, isso não significa que você acertou 95% da prova, mas sim que a sua nota 72 foi superior ou igual às notas de 95% de todos os candidatos inscritos.
  - A Grande Equação Unificada das Separatrizes: mostrar que Mediana, Quartis e Decis são apenas casos particulares de Percentis trocando $100$ por $2$, $4$ ou $10$ no denominador.
  - Referências: OpenStax Ch. 2; Khan Academy.
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o cálculo de posto percentílico e migrar para KaTeX).

### Gráfico de caixa (box plot) — `estatistica/box-plot`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Os 5 números de Tukey (Mínimo, $Q_1$, Mediana, $Q_3$, Máximo), distância interquartílica ($DIQ = Q_3 - Q_1$), cercas inferior ($Q_1 - 1,5 \cdot DIQ$) e superior ($Q_3 + 1,5 \cdot DIQ$), e caracterização de outliers descritos com perfeição.
- **Lacunas**: Falta destacar com alerta de concurso a convenção técnica de desenho do "bigode" (*whisker*): o bigode NÃO se estende até o valor da cerca teórica $Q_3 + 1,5 DIQ$, mas sim até o maior valor observado na amostra que AINDA ESTÁ contido dentro da cerca (o valor adjacente). Essa é a pegadinha clássica em provas da FGV e FCC.
- **Didática**: Primorosa. Diagramas visuais em mermaid exibindo as regiões de simetria e a comparação entre múltiplos grupos populacionais.
- **Como eu explicaria**:
  - A "Anatomia da Caixa de Sapato":
    - O corpo da caixa abriga os 50% centrais dos dados (o coração da amostra, de $Q_1$ a $Q_3$).
    - A linha da Mediana é o marcador central. Se a linha da mediana estiver colada na borda inferior da caixa ($Q_1$) e o bigode superior for muito longo, a distribuição é assimétrica à direita (positiva).
    - As cercas a 1,5 caixas de distância delimitam a fronteira do comportamento normal. Pontos que caem fora das cercas são marcados com asteriscos e constituem os outliers (valores discrepantes).
  - Referências: Tukey, J. W. (*Exploratory Data Analysis*, 1977); OpenStax Ch. 2; Khan Academy.
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões excelentes com resolução detalhada.
- **Sugestão de ação**: AJUSTES PONTUAIS (ressalvar a regra do limite do bigode no dado adjacente e converter para KaTeX).

### Amplitude total e amplitude interquartílica — `estatistica/amplitude-total-interquartilica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. $AT = X_{\max} - X_{\min}$, $AIQ = Q_3 - Q_1$ e o desvio quartílico semi-interquartílico $DQ = \frac{Q_3 - Q_1}{2}$.
- **Lacunas**:
  1. Instabilidade da amplitude total: omite a demonstração de que $AT$ é uma medida não resistente e matematicamente enviesada em relação ao tamanho da amostra (o valor esperado da amplitude total cresce indefinidamente com o aumento de $n$).
  2. Relação com a dispersão da normal: não menciona que, em uma distribuição perfeitamente normal, $AIQ \approx 1,349 \cdot \sigma$, propriedade frequentemente explorada em questões teóricas de inferência.
- **Didática**: Bom contraste entre a fragilidade de $AT$ e a robustez de $AIQ$.
- **Como eu explicaria**:
  - A analogia do "Espanador versus Escudo Blindado":
    - A Amplitude Total é como um espanador delicado: basta uma única pessoa com idade digitada erroneamente como 200 anos para que a amplitude salte de 40 para 180 anos. Ela é refém dos extremos.
    - A Amplitude Interquartílica é um escudo blindado: ela corta fora os 25% mais baixos e os 25% mais altos e mede a largura do bloco central de 50% dos dados. Mesmo que o homem mais rico do planeta entre na amostra, o $AIQ$ não se altera.
  - Referências: Bussab & Morettin (Cap. 3); OpenStax Ch. 2.
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Abaixo da régua mínima.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a relação $AIQ \approx 1,35\sigma$, ampliar fixação para 3 itens e migrar para KaTeX).

### Desvios em relação à média e à mediana — `estatistica/desvios-relacao-media-mediana`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. As propriedades de $\sum (x_i - \bar{x}) = 0$, da minimização da soma dos quadrados em torno da média e da soma dos módulos em torno da mediana estão demonstradas.
- **Lacunas**: Poderia incluir a dedução algébrica rápida da minimização quadrática completando quadrados: $\sum (x_i - c)^2 = \sum (x_i - \bar{x})^2 + n(\bar{x} - c)^2$, mostrando de imediato que a expressão é mínima quando o termo não negativo $(\bar{x} - c)^2$ se anula ($c = \bar{x}$).
- **Didática**: Boa exposição da diferença geométrica entre distância euclidiana (ao quadrado) e distância de Manhattan (módulo).
- **Como eu explicaria**:
  - A analogia do "Quartel dos Bombeiros e a Minimização de Custos":
    - Se a prefeitura quer construir uma nova estação central de atendimento a ocorrências e deseja minimizar a distância total percorrida pelas viaturas em linha reta (soma das distâncias lineares $\sum |x_i - c|$), o quartel DEVE ser construído na MEDIANA das ocorrências.
    - Se a prefeitura deseja minimizar o desgaste dos motores e o risco de acidentes graves, que crescem com o quadrado da velocidade e da distância ($\sum (x_i - c)^2$), o quartel DEVE ser construído na MÉDIA.
  - Referências: Bussab & Morettin; Khan Academy.
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a dedução algébrica de 3 linhas da minimização quadrática e migrar para KaTeX).

### Desvio absoluto médio — `estatistica/desvio-absoluto-medio`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. $DAM = \frac{\sum |x_i - \bar{x}|}{n}$ para dados simples e com ponderação por frequências para dados agrupados.
- **Lacunas**: Falta apresentar a variante do desvio médio em relação à mediana ($DAM_{Md} = \frac{\sum |x_i - Md|}{n}$), registrando formalmente que $DAM_{Md} \le DAM_{\bar{x}}$ por força da propriedade minimizadora da mediana.
- **Didática**: Tabelas de cálculo claras mostrando a necessidade do módulo para evitar a anulação mútua dos desvios positivos e negativos.
- **Como eu explicaria**:
  - O "Desvio sem Malabarismo Algébrico": o desvio absoluto médio é a resposta mais intuitiva e honesta que uma pessoa comum dá à pergunta: *em média, quanto os dados se afastam do centro?*. Explicar por que a matemática clássica prefere o desvio padrão: a função módulo possui uma ponta aguda (cúspide) no zero, onde não existe derivada, enquanto o quadrado $(x_i - \bar{x})^2$ é uma parábola suave e derivável em todos os pontos, facilitando o cálculo diferencial de máximos e mínimos.
  - Referências: OpenStax Ch. 2; Bussab & Morettin (Cap. 3).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir o desvio médio em torno da mediana e converter notação para KaTeX).

### Variância — `estatistica/variancia`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 55)
- **Erros de conteúdo**: Nenhum erro conceitual. Variância populacional $\sigma^2 = \frac{\sum (x_i - \mu)^2}{N}$ e amostral $S^2 = \frac{\sum (x_i - \bar{x})^2}{n-1}$ com correção de Bessel explicadas com clareza.
- **Lacunas**:
  1. Unidade de medida quadrática: não enfatiza a consequência prática de que a variância carrega a unidade de medida ao quadrado ($m^2$, $kg^2$, $reais^2$), o que inviabiliza somar ou comparar diretamente a variância com a média ou expressar a dispersão na escala do fenômeno.
  2. Variância de combinações lineares de variáveis independentes: omite a propriedade fundamental $Var(aX + bY) = a^2 Var(X) + b^2 Var(Y)$ e $Var(X - Y) = Var(X) + Var(Y)$ (a variância da diferença é a SOMA das variâncias!), pegadinha recorrente em concursos militares.
- **Didática**: A fórmula de atalho $\sigma^2 = \frac{\sum x_i^2}{N} - \mu^2$ ("média dos quadrados menos o quadrado da média") é demonstrada de maneira límpida.
- **Como eu explicaria**:
  - A intuição dos "Graus de Liberdade e o Jantar entre Amigos": Se 5 amigos jantam juntos e a conta média é R$ 50 (total de R$ 250), os 4 primeiros amigos têm total liberdade para escolher pratos de qualquer valor; o 5º amigo não tem liberdade alguma, pois seu prato obrigatoriamente terá que custar o que falta para fechar os 250 reais. Como a média amostral $\bar{x}$ foi calculada com os dados da própria amostra, ela "prende" um grau de liberdade, restando apenas $n-1$ desvios independentes. Dividir por $n$ subestimaria a dispersão; dividir por $n-1$ infla ligeiramente o resultado, tornando o estimador não viesado.
  - Alerta de ouro: $Var(X - Y) = Var(X) + Var(Y)$. A incerteza NUNCA se subtrai; quando você subtrai duas grandezas incertas, a incerteza combinada SEMPRE aumenta!
  - Referências: OpenStax *Introductory Statistics* (Chapter 2: Variance); Bussab & Morettin (Cap. 3).
- **Forma**: Sem KaTeX (`σ² = (Σ x_i²) / N − μ²`). Deve ser convertida para KaTeX formal $\sigma^2 = \frac{1}{N}\sum_{i=1}^N x_i^2 - \mu^2$.
- **Fixação**: 3 questões comentadas da banca TEC.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar o alerta de $Var(X-Y)$, a questão das unidades quadráticas e migrar para KaTeX).

### Desvio padrão — `estatistica/desvio-padrao`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. $\sigma = \sqrt{\sigma^2}$ e $s = \sqrt{S^2}$. Propriedades de transformação linear: se $y = ax + b$, $s_y = |a| \cdot s_x$.
- **Lacunas**:
  1. A Regra Empírica 68-95-99,7%: omite a regra prática de Gauss/Tchebycheff para distribuições em forma de sino (68% dos dados situam-se em $\bar{x} \pm 1s$, 95% em $\bar{x} \pm 2s$ e 99,7% em $\bar{x} \pm 3s$), conceito indispensável para dar significado físico e intuição de prova ao desvio padrão.
  2. Coeficiente de desvio padrão amostral: falta discutir o fato de que, embora $S^2$ seja estimador não viesado de $\sigma^2$, o desvio padrão amostral $S = \sqrt{S^2}$ é ligeiramente viesado para amostras pequenas devido à concavidade da função raiz quadrada (desigualdade de Jensen).
- **Didática**: Muito bom o destaque enfático para o módulo da constante $|a|$ (se $y = -5x + 20$, o desvio padrão é multiplicado por $+5$, pois dispersão é estritamente não negativa).
- **Como eu explicaria**:
  - O Desvio Padrão como a "Trena Elástica Universal da Estatística": extrair a raiz quadrada cura a anomalia da variância e devolve a medida à unidade física real do problema (se medimos altura em centímetros, o desvio padrão está em centímetros).
  - A Trena de Z: o desvio padrão funciona como uma escala graduada: estar a 1 desvio padrão do centro é corriqueiro; estar a 2 desvios padrão é atípico; estar a 3 desvios padrão é raríssimo (menos de 0,3% dos casos na curva normal).
  - Referências: OpenStax Ch. 2; Khan Academy (Desvio Padrão).
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (inserir a regra empírica 68-95-99,7% e converter fórmulas para KaTeX).

### Coeficiente de variação e variância relativa — `estatistica/coeficiente-variacao-variancia-relativa`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. $CV = \frac{\sigma}{\mu}$ (população) e $CV = \frac{s}{\bar{x}}$ (amostra), adimensional, expresso usualmente em porcentagem, e variância relativa $VR = CV^2$.
- **Lacunas**:
  1. Restrição estrita à Escala de Razão: não alerta que o Coeficiente de Variação NÃO TEM sentido matemático nem validade física se a variável estiver em escala intervalar (com zero arbitrário, como temperatura em graus Celsius). Se a temperatura média de uma cidade for $0^\circ\text{C}$, o $CV$ divide por zero e diverge para o infinito; se for $-2^\circ\text{C}$, gera $CV$ negativo sem significado!
  2. Efeito da soma de constante: não explicita que, se somarmos um valor fixo positivo a todos os elementos ($Y = X + c$), o desvio padrão permanece idêntico, mas a média aumenta, fazendo com que o $CV$ DIMINUA (a distribuição torna-se relativamente mais homogênea).
- **Didática**: Excelente a comparação do desvio padrão entre pesos de elefantes e de camundongos para evidenciar a necessidade de uma medida adimensional relativa de dispersão.
- **Como eu explicaria**:
  - A analogia da "Gorjeta do Garçom e a Compra do Carro": errar a conta de um almoço de R$ 50 por R$ 10 é um erro relativo expressivo ($CV = 20\%$); errar o preço de uma viatura de R$ 100.000 por R$ 10 é completamente imperceptível ($CV = 0,01\%$). O desvio padrão absoluto é o mesmo (R$ 10), mas a dispersão relativa retrata a verdadeira relevância do desvio.
  - Alerta de concurso para servidores públicos: Se o governador conceder um reajuste linear em valor fixo de R$ 1.000 a todos os policiais militares, a disparidade salarial relativa entre coronéis e soldados DIMINUI (o $CV$ cai!). Se conceder um reajuste percentual de 10%, o $CV$ permanece rigorosamente o mesmo.
  - Referências: Bussab & Morettin (Cap. 3); OpenStax Ch. 2.
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões detalhadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar a restrição da escala de razão, o efeito de somas lineares no CV e migrar para KaTeX).

### Tamanho da amostra, assimetria e curtose — `estatistica/tamanho-amostra-assimetria-curtose`
- Nota: 3 · Prioridade: ALTA · Importância no edital: MEDIA (nota 50)
- **Erros de conteúdo**: Nenhum erro conceitual individual nas fórmulas, mas há grave colagem temática: aglutina em uma única seção dimensionamento de amostras ($n = (z\sigma/E)^2$ e proporções $n = z^2 pq / E^2$), amostragem estratificada, coeficientes de assimetria de Pearson e coeficiente percentílico de curtose.
- **Lacunas**:
  1. Correção para populações finitas: omite o fator de correção para populações finitas no dimensionamento amostral ($n = \frac{n_0}{1 + \frac{n_0 - 1}{N}}$, exigido quando a fração amostral $n/N > 0,05$).
  2. Coeficientes de momentos padronizados: não apresenta os coeficientes clássicos baseados no 3º e 4º momentos centrais: assimetria de Fisher $\alpha_3 = \frac{m_3}{s^3}$ e curtose de Fisher $\alpha_4 = \frac{m_4}{s^4} - 3$ (onde a normal tem valor zero).
- **Didática**: A classificação em assimétrica positiva (à direita, $\bar{x} > Md > Mo$), simétrica ($\bar{x} = Md = Mo$) e assimétrica negativa (à esquerda, $\bar{x} < Md < Mo$) está correta, mas a passagem súbita de tamanho de amostra para morfologia de curvas é desorientadora.
- **Como eu explicaria**:
  - O "Cabo de Força da Assimetria": desenhar uma curva em sino elástica. Puxar a cauda para o lado direito: a média, por ser sensível aos valores aberrantes, é arrastada com mais força na direção da cauda; a mediana se move moderadamente; e a moda (o ponto mais alto do sino) fica para trás. Logo: na assimetria à direita, $\text{Moda} < \text{Mediana} < \text{Média}$.
  - A Arquitetura da Curtose (achatamento):
    - Leptocúrtica: um arranha-céu agudo e pontiagudo (dados fortemente concentrados no centro).
    - Mesocúrtica: a colina equilibrada padrão da curva normal.
    - Platicúrtica: um platô plano e achatado (dados dispersos uniformemente).
  - Referências: Bussab & Morettin (Cap. 3); OpenStax Ch. 2.
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões, mas as questões 2 e 3 são itens isolados no formato Certo/Errado sem alternativas distratoras dissecadas.
- **Sugestão de ação**: REESCREVER PARTE (organizar a separação didática entre dimensionamento de amostras e momentos de assimetria/curtose, incluir correção de população finita e converter para KaTeX).

## Análise combinatória e probabilidade (contagem-probabilidade)

### Princípios Fundamentais de Contagem e Casa dos Pombos — `estatistica/principios-fundamentais-contagem-casa-pombos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. O Princípio Multiplicativo (decisões sucessivas e independentes com $n_1 \times n_2 \times \dots \times n_k$ possibilidades), o Princípio Aditivo (ações mutuamente exclusivas com união disjunta $n_1 + n_2 + \dots + n_k$), a fórmula da quantidade de divisores positivos de um inteiro $N = p_1^{e_1} \dots p_k^{e_k} \implies d(N) = (e_1+1)\dots(e_k+1)$ e a contagem de partidas em torneios $\binom{n}{2}$ estão corretos.
- **Lacunas**:
  1. Versão generalizada do Princípio da Casa dos Pombos (Teorema de Dirichlet): apresenta apenas a versão elementar ($n+1$ pombos em $n$ casas $\implies$ pelo menos uma com $\ge 2$), omitindo a forma geral: se $n$ objetos são distribuídos em $k$ caixas, pelo menos uma caixa conterá no mínimo $\lceil n/k \rceil$ objetos.
  2. Número de divisores inteiros totais: não ressalva que, se a questão pedir "divisores inteiros" (e não apenas positivos), a quantidade dobra ($2 \times d(N)$ por incluir os divisores negativos).
- **Didática**: A analogia das casas de pombos é clara, e os exemplos de senhas, placas e cardápios ilustram com perfeição a regra do "E" (multiplicação) versus regra do "OU" (adição).
- **Como eu explicaria**:
  - A metáfora dos "Semáforos Decisórios": cada etapa da tomada de decisão é um semáforo com $k$ vias possíveis. Se você precisa passar por todos os semáforos consecutivamente (Etapa 1 E Etapa 2 E Etapa 3), as opções se multiplicam. Se você está em uma bifurcação onde deve escolher apenas um dos caminhos (Caminho A OU Caminho B), as opções se somam.
  - Para a Casa dos Pombos: a "Tática do Pior Cenário Possível" (Princípio do Azarado Máximo). Se você tem meias pretas e brancas na gaveta no escuro e quer garantir 1 par da mesma cor, imagine que você é a pessoa mais azarada do mundo: tira 1 preta, depois 1 branca; a 3ª meia, obrigatoriamente, formará par com uma das anteriores ($2+1=3$).
  - Referências: Morgado, Carvalho, Aquino & Pinto (*Análise Combinatória e Probabilidade*, SBM); OpenStax Ch. 3; Khan Academy (Princípios de Contagem).
- **Forma**: Não adota KaTeX. Utiliza unicode simples.
- **Fixação**: Apenas 2 questões! Descumpre o piso regulamentar de 3 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o Princípio de Dirichlet generalizado, expandir a fixação para 3 ou 4 itens e migrar para KaTeX).

### Fatorial e Permutações Simples com Restrições — `estatistica/fatorial-permutacoes-simples-restricoes`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Definição $n! = n(n-1)\dots 1$, permutações simples $P_n = n!$, técnica do bloco para elementos que devem ficar juntos e técnica dos espaços (intercalação) para elementos que devem ficar separados.
- **Lacunas**:
  1. Justificativa formal de $0! = 1$: não explica logicamente por que zero fatorial é igual a 1 pela relação recursiva $(n-1)! = \frac{n!}{n}$ para $n=1$, deixando o estudante com a sensação de mera imposição arbitrária.
  2. Simplificação algébrica de fatoriais literais: omite exercícios com equações literais do tipo $\frac{(n+2)!}{n!} = 56 \implies (n+2)(n+1) = 56$, muito recorrentes em provas de nível médio e carreiras militares.
- **Didática**: Excelente a nomenclatura operacional: "Método do Bloco ou do Abraço" (amarra os elementos juntos e trata o bloco como 1 único super-elemento, multiplicando depois pela permutação interna do bloco) e "Método das Lacunas/Gaps" para elementos proibidos de ficarem juntos.
- **Como eu explicaria**:
  - O "Prédio dos Fatoriais em Queda Livre": para passar de $4!$ (24) para $3!$ (6), divide-se por 4. Para passar de $3!$ (6) para $2!$ (2), divide-se por 3. Para passar de $2!$ (2) para $1!$ (1), divide-se por 2. Para passar de $1!$ (1) para $0!$, a única operação logicamente consistente é dividir por 1: $\frac{1}{1} = 1$. Logo, $0!$ DEVE ser 1 para não destruir toda a estrutura aritmética da combinatória!
  - Para elementos separados: primeiro disponha os elementos livres na mesa criando "vagas de estacionamento" antes, entre e depois deles (para $k$ livres há $k+1$ vagas); em seguida, acomode os elementos restritos escolhendo as vagas sem repetição.
  - Referências: Morgado et al. (Cap. 2); Khan Academy (Permutações e Fatorial).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões de fixação. Necessário expandir para no mínimo 3.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a dedução de $0!=1$, simplificação literal de fatoriais, ampliar fixação e converter para KaTeX).

### Permutações especiais, desarranjos, arranjos e combinações — `estatistica/permutacoes-especiais-arranjos-combinacoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Permutações com repetição $P_n^{\alpha, \beta, \dots} = \frac{n!}{\alpha! \beta! \dots}$, permutações circulares $PC_n = (n-1)!$, permutações caóticas (desarranjos) $D_n = n! \sum_{k=0}^n \frac{(-1)^k}{k!} \approx [n!/e]$, arranjos $A_n^k = \frac{n!}{(n-k)!}$ e combinações $C_n^k = \frac{n!}{k!(n-k)!}$.
- **Lacunas**: Nenhuma lacuna expressiva. A cobertura é ampla e contempla até mesmo permutações caóticas com aproximação por arredondamento de $n!/e$.
- **Didática**: A distinção fundamental entre Arranjo ("a ordem importa, gera cargos distintos: Presidente e Secretário") e Combinação ("a ordem não importa, gera comissão ou grupo de trabalho sem hierarquia") está explicada com maestria pedagógica. Bateria de fixação exemplar com 5 questões.
- **Como eu explicaria**:
  - A metáfora da "Fotografia vs Comitê de Resgate": Se você escolhe 3 bombeiros para tirar uma foto em fila (quem fica à esquerda, no centro e à direita), trocar de posição gera uma foto diferente $\to$ Arranjo (a ordem importa!). Se você escolhe 3 bombeiros para entrar em uma viatura de salvamento, trocar a ordem da chamada não altera o grupo que vai salvar vidas $\to$ Combinação (a ordem não importa, divide por $k!$ para eliminar as repetições ilusórias).
  - A Roda de Ciranda (Permutação Circular): em uma mesa redonda, girar todos os convidados 1 cadeira não cria uma nova disposição relativa. Para quebrar a rotação, fixe a primeira pessoa como âncora; sobram $(n-1)$ pessoas para permutar livremente em linha: $PC_n = (n-1)!$.
  - Referências: Morgado et al. (Cap. 2 e 3); OpenStax Ch. 3.
- **Forma**: Sem KaTeX. Deve ser convertida para KaTeX formal.
- **Fixação**: 5 questões excelentes e amplamente justificadas.
- **Sugestão de ação**: MANTER (com conversão pontual para KaTeX).

### Combinações Simples, Completas e Equações Lineares — `estatistica/combinacoes-simples-completas-equacoes-lineares`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Combinações completas (com repetição) $CR_n^p = \binom{n+p-1}{p}$, número de soluções inteiras não negativas de $x_1 + \dots + x_n = k$ (método dos traços e bolas), soluções estritamente positivas e Triângulo de Pascal com a relação de Stifel e o Teorema das Linhas/Colunas.
- **Lacunas**: Poderia enfatizar o Binômio de Newton e a soma dos coeficientes binomiais $\sum_{k=0}^n \binom{n}{k} = 2^n$ obtida fazendo $x=1$ e $y=1$ em $(x+y)^n$.
- **Didática**: Excelente. A didática do "Método dos Traços e Bolinhas" para soluções inteiras de equações lineares é impecável.
- **Como eu explicaria**:
  - O "Método dos Pauzinhos e Laranjas de Einstein": Para distribuir 10 laranjas idênticas para 3 crianças ($x_1 + x_2 + x_3 = 10$), coloque as 10 laranjas em linha ($\circ \circ \dots \circ$) e use 2 separadores verticais ($|$) para delimitar as três partes. Qualquer arranjo de 10 bolinhas e 2 pauzinhos gera uma solução única! O total de símbolos é $10 + 2 = 12$. A resposta é simplesmente escolher onde colocar os 2 pauzinhos entre as 12 posições: $\binom{12}{2} = 66$.
  - E se cada criança tiver que receber pelo menos 1 laranja ($x_i \ge 1$)? Dê logo 1 laranja para cada uma antes de começar! Sobram 7 laranjas para distribuir livremente: $\binom{7 + 3 - 1}{3 - 1} = \binom{9}{2} = 36$.
  - Referências: Morgado et al. (Cap. 4); Portal da Matemática OBMEP (Combinações com Repetição).
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões bem resolvidas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Partições de Conjuntos e Lemas de Kaplansky — `estatistica/particoes-conjuntos-lemas-kaplansky`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: BAIXA (nota 20)
- **Erros de conteúdo**: Nenhum. O conceito formal de partição ordenada e não ordenada (números de Stirling de 2ª espécie), o 1º Lema de Kaplansky (subconjuntos de $k$ elementos sem elementos consecutivos em uma linha de $n$ elementos: $K_1(n, k) = \binom{n-k+1}{k}$) e o 2º Lema de Kaplansky (em círculo: $K_2(n, k) = \frac{n}{n-k}\binom{n-k}{k}$) formulados com absoluto rigor.
- **Lacunas**:
  1. Alinhamento com o perfil de concurso: o conteúdo possui complexidade olímpica e matemática superior pura (nível ITA/IME/Profmat), figurando com probabilidade quase nula no perfil do CFO BM ou PCPE. Falta sinalizar no texto que se trata de matéria de aprofundamento extremo.
  2. Falta demonstrar a transformação bijetiva elementar do 1º Lema de Kaplansky usando traços e bolinhas (escolher $k$ elementos e colocar $k-1$ elementos de bloqueio obrigatórios entre eles, restando permutar as escolhas e os não escolhidos).
- **Didática**: O rigor algébrico é alto, mas a transição intuitiva é pesada para o candidato típico de carreiras de segurança pública.
- **Como eu explicaria**:
  - A metáfora das "Vagas de Estacionamento Não Consecutivas": Imagine que você tem $n$ vagas em fila e quer estacionar $k$ viaturas sem que nenhuma fique colada na outra. Pense ao contrário: retire da fila as $k$ viaturas. Sobram $n-k$ vagas vazias. Essas $n-k$ vagas vazias criam entre si e nas pontas exatamente $(n-k) + 1$ espaços possíveis para encaixar as viaturas. Como cada viatura deve ocupar um espaço diferente para nunca haver duas juntas, o problema se reduz simplesmente a escolher $k$ espaços dentre os $n-k+1$ disponíveis: $\binom{n-k+1}{k}$. Pronto: o temido 1º Lema de Kaplansky deduzido em 20 segundos sem nenhuma equação diferencial ou recorrência!
  - Referências: Morgado et al. (Cap. 3 e 4); Revista do Professor de Matemática (RPM - SBM).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (inserir aviso de aprofundamento/edital, incluir a dedução intuitiva das vagas e converter para KaTeX).

### Espaço amostral, eventos e probabilidade clássica — `estatistica/probabilidade-classica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Conceitos de experimento aleatório, espaço amostral discreto $\Omega$, evento simples, composto, certo e impossível, e a clássica Razão de Laplace $P(A) = \frac{n(A)}{n(\Omega)}$.
- **Lacunas**: Não enfatiza com a devida gravidade o pressuposto mandatório da equiprobabilidade dos pontos amostrais elementares para aplicação de Laplace (ex.: a falácia clássica: "ou chove ou não chove amanhã, logo a probabilidade de chover é 50%").
- **Didática**: A progressão pedagógica é limpa e intuitiva, conectando a análise combinatória direta ao cálculo das probabilidades.
- **Como eu explicaria**:
  - O "Axioma da Moeda Justa e a Trapaça de Laplace": A fórmula $P = \frac{\text{casos favoráveis}}{\text{casos possíveis}}$ SÓ funciona se todos os casos possíveis tiverem EXATAMENTE a mesma chance de ocorrer. Ao lançar dois dados e somar as faces, os resultados possíveis vão de 2 a 12 (11 resultados). Mas a probabilidade de obter soma 7 NÃO é $1/11$, porque a soma 7 pode ser formada de 6 maneiras diferentes ($(1,6), (2,5), \dots$), enquanto a soma 2 só pode ser formada de 1 maneira ($(1,1)$). Para aplicar Laplace, você DEVE descer até os eventos elementares equiprováveis ($6 \times 6 = 36$ pares ordenados).
  - Referências: OpenStax *Introductory Statistics* (Chapter 3: Probability Topics); Bussab & Morettin (Cap. 5).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o alerta contra a falácia da não equiprobabilidade e migrar para KaTeX).

### Frequência relativa e probabilidade da união de eventos — `estatistica/frequencia-relativa-probabilidade-uniao-eventos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. A Lei Empírica dos Grandes Números ($f_r \to P$), probabilidade da união de dois eventos $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, eventos mutuamente exclusivos ($A \cap B = \emptyset \implies P(A \cup B) = P(A) + P(B)$) e a união de 3 eventos formulada corretamente.
- **Lacunas**: Falta um diagrama de Venn visual formal com as 8 regiões disjuntas identificadas para a união de 3 eventos ($P(A \cup B \cup C) = \sum P(A) - \sum P(A \cap B) + P(A \cap B \cap C)$), ferramenta indispensável para evitar confusão aritmética na resolução de problemas de conjuntos e pesquisas de opinião.
- **Didática**: O conceito de evento mutuamente exclusivo é bem articulado, mas a fórmula de 3 eventos surge de forma mecânica sem dissecação visual.
- **Como eu explicaria**:
  - A metáfora do "Tapete com Sobreposição (Princípio da Inclusão-Exclusão)": Se você tem dois tapetes no chão que se sobrepõem parcialmente, a área total coberta NÃO é a soma das duas áreas; ao somar a área do tapete A e a do tapete B, a região de sobreposição (interseção) foi contada DUAS vezes. Para corrigir, devemos subtrair uma vez a área da interseção: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Para três tapetes, a região central compartilhada pelos três foi somada 3 vezes, subtraída 3 vezes nas duplas, e sumiu do cálculo; por isso, temos que somá-la de volta no final!
  - Referências: OpenStax Ch. 3; Khan Academy (Regra da Adição de Probabilidade).
- **Forma**: Não adota KaTeX. Utiliza unicode `∪`, `∩`, `∅`.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a diagramação visual de Venn para 3 eventos e converter para KaTeX formal).

### Evento complementar, leis de De Morgan e axiomas — `estatistica/evento-complementar-axiomas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Teorema do evento complementar $P(A^c) = 1 - P(A)$, Leis de De Morgan $(A \cup B)^c = A^c \cap B^c$ e $(A \cap B)^c = A^c \cup B^c$, e os três axiomas de Kolmogorov (não negatividade $P(A) \ge 0$, certeza $P(\Omega) = 1$ e $\sigma$-aditividade para conjuntos disjuntos).
- **Lacunas**: Nenhuma lacuna expressiva. A seção aborda com precisão a estratégia de inverter a contagem em enunciados com a locução "pelo menos um".
- **Didática**: Excelente. A demonstração de que a negação de "pelo menos um acerto" é "nenhum acerto" ($P(\ge 1) = 1 - P(0)$) é o atalho mais poderoso de toda a probabilidade em concursos públicos.
- **Como eu explicaria**:
  - O "Atalho do Pelo Menos Um": Sempre que a questão de prova disser *qual a probabilidade de acertar pelo menos um alvo em 10 tiros?*, acenda o sinal de alerta máximo. Calcular diretamente exigiria somar a probabilidade de 1 acerto + 2 acertos + ... + 10 acertos (9 contas gigantescas!). O complementar de "acertar pelo menos um" é a única coisa que sobrou de fora: "ERRAR TODOS OS TIROS". Calcula-se a probabilidade de errar tudo em uma única linha e faz-se $1 - P(\text{errar tudo})$.
  - As Leis de De Morgan em linguagem policial:
    - Negar que "o suspeito roubou OU fugiu" equivale a afirmar que "o suspeito NÃO roubou E NÃO fugiu" ($(A \cup B)^c = A^c \cap B^c$).
  - Referências: Kolmogorov, A. N. (*Foundations of the Theory of Probability*, 1933); OpenStax Ch. 3; Bussab & Morettin (Cap. 5).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões com excelente profundidade analítica.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Probabilidade condicional, regra da multiplicação e independência — `estatistica/probabilidade-condicional`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Definição $P(A|B) = \frac{P(A \cap B)}{P(B)}$, regra do produto $P(A \cap B) = P(B) \cdot P(A|B)$ e o critério formal de independência estatística ($P(A \cap B) = P(A)P(B) \iff P(A|B) = P(A)$).
- **Lacunas**: Falta enfatizar com letras maiúsculas a confusão perigosa entre eventos mutuamente exclusivos e eventos independentes: Se $A$ e $B$ são mutuamente exclusivos com $P(A) > 0$ e $P(B) > 0$, eles NUNCA podem ser independentes! Com efeito, saber que $B$ ocorreu garante que $A$ é impossível ($P(A|B) = 0 \neq P(A)$). Essa pegadinha derruba milhares de candidatos em bancas como Cebraspe.
- **Didática**: A interpretação da probabilidade condicional como um "encolhimento ou zoom do espaço amostral" original $\Omega$ para o novo espaço amostral restrito $B$ é didaticamente impecável.
- **Como eu explicaria**:
  - A metáfora do "Novo Universo Restrito": Se sorteamos uma pessoa ao acaso e sabemos previamente a informação de que *ela é mulher* (evento $B$), todos os homens são eliminados da sala. O universo já não tem mais 100 pessoas, mas apenas as 40 mulheres. Qualquer probabilidade agora será dividida por 40. A probabilidade condicional é simplesmente colocar a condição $B$ como o novo denominador: $P(A|B) = \frac{n(A \cap B)}{n(B)}$.
  - A analogia da Independência: dois eventos são independentes quando a ocorrência de um NÃO altera em nada a chance do outro ocorrer. Saber que choveu em Londres altera a probabilidade de você passar no concurso do CFO em Pernambuco? Não. Então os eventos são independentes: $P(\text{Aprovado}|\text{Chuva}) = P(\text{Aprovado})$.
  - Referências: OpenStax *Introductory Statistics* (Chapter 3: Conditional Probability); Bussab & Morettin (Cap. 5).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões detalhadas da banca TEC.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar o contraste enfático entre eventos mutuamente exclusivos e independentes, e migrar para KaTeX).

### Independência de três eventos, probabilidade total e teorema de Bayes — `estatistica/probabilidade-total-bayes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Independência mútua de três eventos (independência 2 a 2 não implica independência conjunta!), Teorema da Probabilidade Total $P(B) = \sum_{i=1}^k P(A_i)P(B|A_i)$ e o Teorema de Bayes $P(A_j|B) = \frac{P(A_j)P(B|A_j)}{\sum P(A_i)P(B|A_i)}$.
- **Lacunas**: Nenhuma lacuna conceitual relevante. Apresenta árvores de probabilidade e o contraexemplo clássico de Bernstein para independência 2 a 2 que não se sustenta no conjunto dos três eventos.
- **Didática**: A visualização por diagrama em árvore de probabilidades (galhos com probabilidades a priori e subgalhos com probabilidades condicionais) é a melhor abordagem possível para Bayes.
- **Como eu explicaria**:
  - O Teorema de Bayes como o "Mecanismo de Atualização da Realidade":
    - Probabilidade a priori $P(A)$: o que você achava antes da nova evidência.
    - Verossimilhança $P(B|A)$: o quão compatível a evidência observada é com a sua hipótese.
    - Probabilidade a posteriori $P(A|B)$: o que você deve achar agora, depois que a evidência foi confirmada.
  - O Paradoxo do Falso Positivo em Testes Laboratoriais e Periciais: Se uma doença rara afeta 1 em cada 1.000 pessoas (0,1%) e o exame tem 99% de precisão (1% de falso positivo), quando alguém testa positivo, qual a chance real de ter a doença? Surpreendentemente, é de apenas cerca de 9%! Por que? Porque em 100.000 pessoas, teremos 100 doentes (quase todos testam positivo $\to 99$) e 99.900 pessoas sadias (1% delas testará falso positivo $\to 999$). Ao receber o laudo positivo, você está em um grupo de $99 + 999 = 1.098$ pessoas, das quais apenas 99 estão doentes ($\approx 9\%$). Essa intuição é crucial para qualquer oficial ou perito forense.
  - Referências: Bayes, T. (*An Essay towards solving a Problem in the Doctrine of Chances*, 1763); OpenStax Ch. 3; 3Blue1Brown (Essence of Bayes' Theorem).
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

## Variáveis aleatórias e distribuições de probabilidade (variaveis-distribuicoes)

### Variáveis Aleatórias Discretas e Função de Probabilidade — `estatistica/variaveis-aleatorias-discretas-funcao-probabilidade`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Definição precisa de variável aleatória como função $X: \Omega \to \mathbb{R}$, distinção entre discretas e contínuas, e os axiomas da função de probabilidade discreta ($p(x_i) \ge 0$ e $\sum p(x_i) = 1$).
- **Lacunas**:
  1. Suporte infinito enumerável: omite exemplos práticos de variáveis discretas com suporte infinito (como a distribuição geométrica ou Poisson com suporte em $\{0, 1, 2, \dots\}$), induzindo o candidato a acreditar erroneamente que toda variável discreta precisa ter suporte finito.
  2. Função de Distribuição Acumulada (FDA) em degraus: não detalha o gráfico em escada (*step function*) com continuidade à direita ($F(x) = P(X \le x) = \sum_{x_i \le x} p(x_i)$).
- **Didática**: A analogia de que uma variável aleatória não é uma "variável de equação de primeiro grau", mas sim uma regra de tradução numérica de resultados qualitativos de um experimento aleatório é fundamental.
- **Como eu explicaria**:
  - A metáfora do "Tradutor Numérico": Um experimento aleatório gera palavras ou eventos (ex.: no lançamento de duas moedas, o espaço é $\{CC, CK, KC, KK\}$). A matemática não sabe somar "Caras" e "Coroas". A variável aleatória $X$ é um tradutor contratado para transformar palavras em números: se definirmos $X$ como o "número de caras", ela traduz $CC \to 2$, $CK \to 1$, $KC \to 1$ e $KK \to 0$. Pronto: agora podemos calcular médias, variâncias e probabilidades!
  - A Regra da Tabela Completa: Uma tabela só representa uma distribuição de probabilidade legítima se todas as probabilidades forem positivas ou nulas E se a soma de todas der exatamente $1$ (100%). Em questões da FGV e FCC, a banca omite uma probabilidade $k$ na tabela; o primeiro passo é SEMPRE somar tudo e igualar a 1 para descobrir $k$.
  - Referências: OpenStax *Introductory Statistics* (Chapter 4: Discrete Random Variables); Bussab & Morettin (Cap. 6).
- **Forma**: Não usa KaTeX. Notação em unicode simples.
- **Fixação**: Apenas 2 questões de fixação. Descumpre o piso mínimo de 3 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar suporte discreto infinito, FDA em degraus, ampliar fixação para 3 itens e migrar para KaTeX).

### Medidas de Tendência Central e Esperança Matemática — `estatistica/medidas-tendencia-central-esperanca-matematica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Definição de Esperança Matemática $E[X] = \sum x_i P(X = x_i)$ e as propriedades de linearidade: $E[c] = c$, $E[cX] = cE[X]$ e $E[aX + b] = aE[X] + b$.
- **Lacunas**:
  1. Aditividade geral da esperança: não enfatiza com letras garrafais que $E[X + Y] = E[X] + E[Y]$ é válida para QUAISQUER variáveis aleatórias, sejam elas independentes ou dependentes. Essa é uma das propriedades mais elegantes e cobradas da estatística.
  2. Esperança do produto: omite que $E[XY] = E[X]E[Y]$ SÓ é válida se as variáveis forem independentes (ou pelo menos não correlacionadas).
- **Didática**: O conceito de esperança como o retorno médio ponderado a longo prazo em decisões operacionais de risco e seguros está muito bem explorado.
- **Como eu explicaria**:
  - A Esperança como a "Média do Cassino no Fim do Ano": Se você jogar uma roleta uma única vez, você nunca tirará a esperança matemática; você ganha tudo ou perde tudo. Mas se o cassino operar a roleta 100.000 vezes, a média exata de lucro por aposta convergirá matematicamente para a Esperança. Esperança é a média teórica no infinito!
  - Alerta de ouro: O operador Esperança é estritamente LINEAR: distribui na soma e coloca constantes para fora. Mas NUNCA distribui em quadrados ou funções não lineares: $E[X^2] \neq (E[X])^2$ e $E[1/X] \neq 1/E[X]$ (Desigualdade de Jensen).
  - Referências: OpenStax Ch. 4; Bussab & Morettin (Cap. 6); Khan Academy (Esperança Matemática).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Necessário expandir para 3 ou 4 itens.
- **Sugestão de ação**: AJUSTES PONTUAIS (destacar a linearidade de $E[X+Y]$ sem exigir independência, expandir fixação e migrar para KaTeX).

### Moda, Mediana e Assimetria da Distribuição — `estatistica/moda-mediana-assimetria-distribuicao`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Definição de moda como o valor que maximiza $P(X=x)$ e de mediana como o menor valor $m$ que satisfaz $P(X \le m) \ge 0,5$ e $P(X \ge m) \ge 0,5$.
- **Lacunas**: Falta demonstrar o cálculo da mediana para variáveis discretas quando $P(X \le x_k)$ atinge exatamente $0,5$ (situação em que qualquer valor no intervalo aberto entre $x_k$ e o valor sucessivo $x_{k+1}$ satisfaz a definição teórica, adotando-se por convenção a média aritmética dos dois).
- **Didática**: A conexão entre medidas de posição de variáveis aleatórias e a assimetria da curva de probabilidade é bem estruturada.
- **Como eu explicaria**:
  - O gráfico de barras verticais de probabilidade: a Moda é o topo da barra mais alta. A Mediana é o ponto no eixo $X$ que acumula pelo menos 50% da massa de probabilidade total. A Média é o ponto de apoio onde a régua se equilibraria.
  - Na assimetria positiva (cauda longa à direita), a média é puxada para a direita: $\text{Moda} < \text{Mediana} < \text{Esperança}$.
  - Referências: Bussab & Morettin (Cap. 6); OpenStax Ch. 4.
- **Forma**: Não usa KaTeX.
- **Fixação**: Apenas 2 questões na bateria de fixação. Insuficiente.
- **Sugestão de ação**: AJUSTES PONTUAIS (tratar a indefinição da mediana discreta em degraus exatos de 0,5, ampliar fixação para 3 itens e migrar para KaTeX).

### Variância e Desvio Padrão de Variáveis Discretas — `estatistica/variancia-desvio-padrao-variaveis-discretas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. A fórmula definidora $Var(X) = E[(X - E[X])^2]$, o atalho computacional clássico $Var(X) = E[X^2] - (E[X])^2$ e $DP(X) = \sqrt{Var(X)}$ apresentados com rigor impecável.
- **Lacunas**: Nenhuma lacuna relevante. A seção adota uma abordagem sólida e contém 7 questões de fixação, constituindo a única seção do bloco que já incorporou marcação KaTeX.
- **Didática**: A demonstração da fórmula de atalho por expansão do binômio ao quadrado ($E[X^2 - 2X\mu + \mu^2]$) é clara e didática.
- **Como eu explicaria**:
  - A Mnemônica Fundamental de Prova: "A Variância é o Momento de Segunda Ordem menos o Quadrado do Momento de Primeira Ordem" ($Var(X) = E[X^2] - [E[X]]^2$).
  - Passo a passo para nunca errar em prova: Monte três colunas:
    1. Coluna $x_i$ e Coluna $P(X = x_i)$.
    2. Multiplique $x_i \cdot P(x_i)$ e some tudo $\to$ você achou $E[X]$.
    3. Crie a coluna $x_i^2$, multiplique $x_i^2 \cdot P(x_i)$ e some tudo $\to$ você achou $E[X^2]$.
    4. Subtraia: $E[X^2] - (E[X])^2$. Extraia a raiz se quiser o Desvio Padrão.
  - Referências: OpenStax Ch. 4; Bussab & Morettin (Cap. 6).
- **Forma**: Bom. Já apresenta KaTeX.
- **Fixação**: 7 questões comentadas de excelentes bancas.
- **Sugestão de ação**: MANTER.

### Propriedades da Variância, Covariância e Correlação — `estatistica/propriedades-variancia-covariancia-correlacao`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Propriedades $Var(c) = 0$, $Var(cX) = c^2 Var(X)$, $Var(aX + b) = a^2 Var(X)$, definição de covariância $Cov(X, Y) = E[XY] - E[X]E[Y]$ e coeficiente de correlação $\rho = \frac{Cov(X,Y)}{\sigma_X \sigma_Y} \in [-1, 1]$.
- **Lacunas**:
  1. A pegadinha clássica da Covariância Nula: omitir a demonstração enfática de que Independência IMPLICA Covariância nula ($Cov(X, Y) = 0$), mas o inverso NÃO É VERDADEIRO! Duas variáveis podem ter correlação zero e serem perfeitamente dependentes através de uma relação não linear (ex.: $Y = X^2$ em uma distribuição simétrica em torno de zero, onde $Cov(X, Y) = 0$). Esse é o item mais cobrado em provas da FGV e Cebraspe.
  2. Invariância da correlação: não destaca que a correlação $\rho$ é invariante sob transformações lineares estritamente crescentes ($U = aX+b, V = cY+d$ com $a, c > 0$), mas inverte o sinal se uma das constantes for negativa ($ac < 0$).
- **Didática**: A seção é extensa (3.755 palavras), abordando as matrizes de covariância e correlação.
- **Como eu explicaria**:
  - A metáfora da "Dança a Dois (Covariância)":
    - Se quando $X$ fica acima da média, $Y$ também tende a ficar acima da média $\to$ Dançam juntos no mesmo sentido: Covariância Positiva.
    - Se quando $X$ sobe, $Y$ desce $\to$ Gangorra oposta: Covariância Negativa.
    - Se os movimentos de $X$ e $Y$ não têm qualquer tendência linear conjunta $\to$ Covariância Zero.
  - O Alerta Máximo: "Correção Linear mede apenas retas!". Se a relação for uma parábola perfeita ($Y = X^2$), o coeficiente de Pearson será ZERO, porque Pearson é cego para curvas. Ausência de correlação linear NÃO significa ausência de dependência!
  - Referências: Bussab & Morettin (Cap. 7: Variáveis Bidimensionais); OpenStax Ch. 12.
- **Forma**: Não usa KaTeX.
- **Fixação**: Apenas 2 questões de fixação. Insuficiente para uma seção de 3.755 palavras.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar o contraexemplo clássico de dependência não linear com covariância nula, ampliar fixação para 4 questões e migrar para KaTeX).

### Variância da soma, covariância e dispersão relativa — `estatistica/variancia-soma-covariancia`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. A fórmula geral $Var(aX + bY) = a^2 Var(X) + b^2 Var(Y) + 2ab Cov(X, Y)$, a variância da diferença $Var(X - Y) = Var(X) + Var(Y) - 2Cov(X, Y)$, e para variáveis independentes $Var(X \pm Y) = Var(X) + Var(Y)$.
- **Lacunas**:
  1. Variância da soma de $n$ variáveis: falta generalizar para $Var(\sum_{i=1}^n X_i) = \sum Var(X_i) + 2 \sum_{i < j} Cov(X_i, X_j)$, que serve de esteio para a dedução da média amostral $Var(\bar{X}) = \sigma^2 / n$.
  2. Limites da variância da soma: não explicita que a desigualdade de Cauchy-Schwarz impõe que a correlação está entre $-1$ e $+1$, garantindo que $Var(X+Y) \ge 0$.
- **Didática**: A dedução algébrica de como o sinal de menos na covariância surge na diferença $Var(X - Y)$ por causa de $2(1)(-1)Cov(X, Y)$ está muito bem explicada.
- **Como eu explicaria**:
  - A Regra do "Quadrado da Incerteza":
    - A variância de $X+Y$ se comporta como o produto notável $(a+b)^2 = a^2 + b^2 + 2ab$.
    - A variância de $X-Y$ se comporta como $(a-b)^2 = a^2 + b^2 - 2ab$.
    - Perceba que $Var(X)$ e $Var(Y)$ entram SEMPRE SOMANDO! O sinal da operação (+ ou -) só afeta o termo cruzado da covariância ($2Cov(X, Y)$).
    - Se as variáveis forem independentes, $Cov(X, Y) = 0$, e o termo cruzado DESAPARECE. Tanto faz se você soma ou subtrai: a variância SEMPRE aumenta: $Var(X+Y) = Var(X-Y) = Var(X) + Var(Y)$!
  - Referências: Bussab & Morettin (Cap. 7); OpenStax Ch. 4.
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões. Abaixo do padrão.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar a variância da soma de $n$ variáveis, ampliar fixação para 3 ou 4 itens e migrar para KaTeX).

### Distribuição de Bernoulli e Introdução à Distribuição Binomial — `estatistica/distribuicao-bernoulli-introducao-distribuicao-binomial`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. O ensaio de Bernoulli (sucesso com probabilidade $p$ e fracasso com $q = 1-p$, codificados como 1 e 0), $E[X] = p$, $Var(X) = pq$, e a soma de $n$ ensaios independentes de Bernoulli gerando a Distribuição Binomial.
- **Lacunas**: Nenhuma lacuna expressiva. A ligação entre os experimentos simples e a contagem de sucessos é fluida e rigorosa.
- **Didática**: Excelente. Conecta a combinatória do coeficiente binomial $\binom{n}{k}$ como a contagem de todas as ordens possíveis de ocorrência de $k$ sucessos e $n-k$ fracassos.
- **Como eu explicaria**:
  - O "Tijolo Fundamental de Bernoulli": Qualquer fenômeno do mundo com dois desfechos é um ensaio de Bernoulli (o suspeito é culpado ou inocente; a viatura está apta ou baixada; a vítima sobrevive ou morre). A média é a própria probabilidade $p$, e a variância máxima ocorre quando $p = 0,5$ ($Var = 0,25$).
  - A Binomial como uma "Equipe de $n$ Operários de Bernoulli": se cada um tem probabilidade $p$ de acertar e todos trabalham de forma independente, a esperança da equipe inteira é somar os $n$ tijolos: $E[X] = n \cdot p$; e como são independentes, a variância também é a soma dos tijolos: $Var(X) = n \cdot p(1-p)$.
  - Referências: OpenStax *Introductory Statistics* (Chapter 4: Binomial Distribution); Bussab & Morettin (Cap. 6).
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Distribuição binomial: esperança, variância e aplicações — `estatistica/distribuicao-binomial`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. A função de probabilidade $P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$, parâmetros $E[X] = np$, $Var(X) = np(1-p)$, moda $\lfloor (n+1)p \rfloor$ e condições de simetria ($p=0,5$ simétrica; $p<0,5$ assimétrica à direita; $p>0,5$ assimétrica à esquerda).
- **Lacunas**: Falta enunciar a condição prática de aproximação pela Normal ($np \ge 5$ e $n(1-p) \ge 5$) ou por Poisson ($n \ge 50$ e $p \le 0,05$), que faz a ponte com as seções seguintes.
- **Didática**: Muito didático no cálculo acumulado via probabilidade do complementar ($P(X \ge 1) = 1 - P(X = 0) = 1 - (1-p)^n$).
- **Como eu explicaria**:
  - A Anatomia da Fórmula da Binomial em Três Partes:
    - $\binom{n}{k}$: Em quais posições os acertos ocorreram? (A contagem de caminhos possíveis).
    - $p^k$: A probabilidade de todos os $k$ acertos acontecerem juntos ($p \times p \times \dots$).
    - $(1-p)^{n-k}$: A probabilidade de todos os erros acontecerem nas vagas restantes.
  - Multiplicando as três partes, temos a probabilidade exata daquela quantidade de sucessos!
  - Referências: OpenStax Ch. 4; Khan Academy (Distribuição Binomial).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir critérios de aproximação por Poisson e Normal, e migrar para KaTeX).

### Distribuição Geométrica: Definição, Propriedades e Falta de Memória — `estatistica/distribuicao-geometrica-definicao-propriedades-falta-memoria`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Apresenta as duas parametrizações: 1) número de tentativas até o primeiro sucesso ($X \in \{1, 2, \dots\}$, $P(X=k) = (1-p)^{k-1}p$, $E[X] = 1/p$, $Var(X) = (1-p)/p^2$); 2) número de fracassos antes do primeiro sucesso ($Y = X-1$, $E[Y] = (1-p)/p$). Propriedade de falta de memória $P(X > s+t \mid X > s) = P(X > t)$ e atalho de cauda $P(X > k) = (1-p)^k$.
- **Lacunas**: Nenhuma lacuna expressiva. A abordagem das duas parametrizações previne a maior pegadinha de concursos entre bancas distintas.
- **Didática**: A dedução do atalho de cauda $P(X > k) = q^k$ é pedagógica e economiza minutos preciosos em provas.
- **Como eu explicaria**:
  - A analogia da "Lança-Chamas sem Memória": Imagine que você tenta ligar um equipamento defeituoso que pega com probabilidade $p = 0,2$ (20%). Se você já tentou 10 vezes e o motor não pegou, a chance de ele pegar na 11ª tentativa continua sendo rigorosamente 20%! O motor não tem cérebro nem memória: ele não "sabe" que já falhou 10 vezes. Falta de memória significa que o passado fracassado é estatisticamente apagado.
  - O Atalho de Cauda: Para que o primeiro sucesso ocorra DEPOIS da tentativa $k$ ($X > k$), o que precisa acontecer? É simples: as primeiras $k$ tentativas têm que fracassar todas consecutivamente! A probabilidade é imediata: $(1-p)^k$. Nenhuma soma infinita de PG é necessária!
  - Referências: OpenStax Ch. 4; Bussab & Morettin (Cap. 6); Feller, W. (*An Introduction to Probability Theory and Its Applications*).
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Distribuição hipergeométrica — `estatistica/distribuicao-hipergeometrica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Amostragem sem reposição em populações finitas ($N$), com $K$ sucessos e amostra de tamanho $n$. Fórmula $P(X=k) = \frac{\binom{K}{k}\binom{N-K}{n-k}}{\binom{N}{n}}$, esperança $E[X] = n \frac{K}{N}$, variância com o fator de correção de população finita $Var(X) = n \frac{K}{N}(1 - \frac{K}{N}) \frac{N-n}{N-1}$.
- **Lacunas**: Nenhuma lacuna. Explica o suporte efetivo $\max(0, n - (N-K)) \le k \le \min(n, K)$ e a convergência para a Binomial quando $N \to \infty$ ou $n/N < 0,05$.
- **Didática**: Excelente contraste entre Binomial (amostragem com reposição, ensaios independentes com probabilidade $p$ constante) e Hipergeométrica (sem reposição, ensaios dependentes com probabilidades variáveis).
- **Como eu explicaria**:
  - O "Comitê de Auditoria sem Reposição": Se em uma delegacia com 20 agentes ($N=20$) existem 5 mulheres ($K=5$) e 15 homens, e sorteamos uma comissão de 4 agentes para uma missão sem reposição, qual a chance de haver 2 mulheres?
    - Casos favoráveis: Escolha 2 mulheres dentre as 5 disponíveis ($\binom{5}{2}$) E escolha 2 homens dentre os 15 disponíveis ($\binom{15}{2}$).
    - Casos totais: Escolha quaisquer 4 pessoas dentre as 20 da delegacia ($\binom{20}{4}$).
    - A resposta é a razão direta: $\frac{\binom{5}{2}\binom{15}{2}}{\binom{20}{4}}$. A fórmula da Hipergeométrica nada mais é do que pura análise combinatória de grupos!
  - Referências: OpenStax Ch. 4; Bussab & Morettin (Cap. 6).
- **Forma**: Sem KaTeX.
- **Fixação**: 4 questões comentadas com rigor.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Distribuição de Poisson: Eventos Raros, Taxa Média e Aplicações — `estatistica/distribuicao-poisson-eventos-raros-taxa-media`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Pressupostos do processo de Poisson (estacionariedade, não aglomeração e independência nos intervalos disjuntos), fórmula $P(X=k) = \frac{e^{-\lambda} \lambda^k}{k!}$, propriedade equivariante marcante $E[X] = \lambda$ e $Var(X) = \lambda$, ajuste proporcional da taxa por regra de três para intervalos de tempo/área diferentes e limite da Binomial quando $n \to \infty$ e $p \to 0$.
- **Lacunas**: Poderia explicitar que, se $X_1 \sim Poisson(\lambda_1)$ e $X_2 \sim Poisson(\lambda_2)$ são independentes, a soma $X_1 + X_2 \sim Poisson(\lambda_1 + \lambda_2)$ (propriedade reprodutiva).
- **Didática**: A aplicação em chamados de emergência no Corpo de Bombeiros (taxa por hora, por turno de 12 horas e por semana) reflete exatamente o cotidiano da profissão.
- **Como eu explicaria**:
  - A Marca Registrada de Poisson: "Média igual à Variância" ($E = Var = \lambda$). Se uma questão de concurso fornecer os dados de um experimento e disser que a média de acidentes é 4 e a variância observada também é 4, não tenha dúvida: o modelo subjacente é Poisson!
  - O truque da Mudança de Taxa: A taxa $\lambda$ é elástica e deve ser SEMPRE ajustada para o intervalo perguntado. Se os bombeiros recebem em média 2 chamados por hora ($\lambda = 2$ para 1h), em um plantão de 6 horas a taxa passa a ser $\lambda' = 2 \times 6 = 12$ chamados!
  - O cálculo rápido de probabilidade zero: $P(X = 0) = \frac{e^{-\lambda} \lambda^0}{0!} = e^{-\lambda}$. Para achar a probabilidade de pelo menos um chamado: $1 - e^{-\lambda}$.
  - Referências: OpenStax *Introductory Statistics* (Chapter 4: Poisson Distribution); Bussab & Morettin (Cap. 6).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar a propriedade da soma reprodutiva de Poisson e migrar para KaTeX).

### Distribuição binomial negativa (Pascal) e síntese comparativa — `estatistica/distribuicao-binomial-negativa`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Distribuição Binomial Negativa como o número de ensaios até a obtenção de $r$ sucessos ($P(X=k) = \binom{k-1}{r-1} p^r (1-p)^{k-r}$, para $k = r, r+1, \dots$), esperança $E[X] = r/p$, variância $Var(X) = \frac{r(1-p)}{p^2}$, e a relação direta com a distribuição Geométrica (que é o caso particular $r=1$).
- **Lacunas**: Falta um quadro sinóptico comparativo unificado sintetizando lado a lado as seis principais distribuições discretas (Bernoulli, Binomial, Hipergeométrica, Geométrica, Poisson e Binomial Negativa) com seus respectivos suportes, esperanças e variâncias, instrumento de revisão de altíssimo valor para reta final de concurso.
- **Didática**: Muito boa a decomposição combinatória da fórmula: o último ensaio ($k$-ésimo) é OBRIGATORIAMENTE um sucesso; logo, os outros $r-1$ sucessos devem ser distribuídos livremente nos primeiros $k-1$ ensaios, justificando o coeficiente $\binom{k-1}{r-1}$.
- **Como eu explicaria**:
  - O "Campeonato de Pênaltis até 3 Gols": Uma equipe precisa marcar 3 gols ($r=3$). Qual a chance de atingir essa meta exatamente na 5ª cobrança ($k=5$)?
    - O 5º chute TEM que ser gol (probabilidade $p$).
    - Nas 4 cobranças anteriores, devem ter ocorrido exatamente 2 gols e 2 erros em qualquer ordem: $\binom{4}{2} p^2 (1-p)^2$.
    - Multiplicando tudo: $\binom{4}{2} p^3 (1-p)^2$. Isso é a Binomial Negativa: a generalização natural da Geométrica para $r$ sucessos!
  - Referências: OpenStax Ch. 4; Bussab & Morettin (Cap. 6).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a tabela comparativa unificada das distribuições discretas e migrar para KaTeX).

### Conceitos Fundamentais e Função Densidade de Probabilidade — `estatistica/conceitos-fundamentais-funcao-densidade-probabilidade`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Condições de validade da FDP ($f(x) \ge 0$ e $\int_{-\infty}^\infty f(x)dx = 1$), probabilidade pontual nula ($P(X = x_0) = 0$), cálculo de probabilidades por área sob a curva e determinação da constante de normalização $k$.
- **Lacunas**:
  1. Distinção formal entre probabilidade e densidade: omitir a explicação de que $f(x)$ NÃO É uma probabilidade (pode assumir valores maiores que 1, desde que a área total seja 1). A probabilidade é a área $\int_a^b f(x)dx$, e a densidade é a probabilidade por unidade de comprimento: $f(x) \approx \frac{P(x \le X \le x + \Delta x)}{\Delta x}$.
  2. Igualdade com ou sem inclusão dos extremos: falta reforçar que em modelos contínuos $P(a \le X \le b) = P(a < X < b) = P(a \le X < b) = P(a < X \le b)$, pois pontos isolados têm medida nula.
- **Didática**: Muito boa a abordagem com geometria plana simples (triângulos e trapézios) antes de introduzir o cálculo de integrais polinomiais, permitindo que alunos sem base de cálculo diferencial resolvam questões da banca.
- **Como eu explicaria**:
  - A metáfora do "Fio de Cabelo na Balança de Precisão":
    - Quanto pesa uma barra de ferro de 1 kg? Pesa 1 kg.
    - Quanto pesa uma seção microscópica com espessura de exatamente um único átomo dessa barra? O peso dessa fatia de espessura zero é rigorosamente ZERO!
    - Em variáveis contínuas, um número exato (como tempo $X = 12,00000\dots$ segundos) é um ponto matemático de largura zero; por isso, a probabilidade pontual é sempre ZERO. Probabilidade só existe quando você mede um intervalo (uma área de largura $\Delta x > 0$).
  - Referências: OpenStax *Introductory Statistics* (Chapter 5: Continuous Random Variables); Bussab & Morettin (Cap. 6).
- **Forma**: Não usa KaTeX. Expressões de integrais com o caractere unicode `∫` e limites em texto plano.
- **Fixação**: 4 questões comentadas da banca TEC.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar a distinção densidade x probabilidade e $f(x) > 1$, e migrar para KaTeX formal $\int_a^b f(x)dx$).

### Função de Distribuição Acumulada, Mediana e Moda — `estatistica/funcao-distribuicao-acumulada-mediana-moda`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Propriedades da FDA contínua $F(x) = P(X \le x) = \int_{-\infty}^x f(t)dt$ (não decrescente, contínua, $\lim_{x \to -\infty} F(x) = 0$ e $\lim_{x \to +\infty} F(x) = 1$), relação fundamental com a densidade $f(x) = F'(x)$, determinação da mediana pela equação $F(Md) = 0,5$ e moda contínua pelo ponto de máximo de $f(x)$.
- **Lacunas**:
  1. Cálculo de probabilidades via FDA: omitir a fórmula rápida $P(a < X \le b) = F(b) - F(a)$, que dispensa o recálculo de integrais definidas quando a função acumulada já foi obtida.
  2. Separatrizes contínuas gerais: não formaliza a definição geral de quantil $q_p$ como a solução de $F(q_p) = p$ (quartis com $p=0,25$ e $p=0,75$; percentis).
- **Didática**: A visualização da FDA como uma curva em formato "S" (ogiva contínua) que parte de zero e culmina assintoticamente em 1 é clara e bem explicada.
- **Como eu explicaria**:
  - A FDA como o "Odômetro Acumulado da Probabilidade": $F(x)$ responde à pergunta: *"qual a probabilidade acumulada de largada até o ponto $x$?"*.
    - Se você já tem a FDA pronta, calcular a probabilidade entre 2 e 5 é simplesmente fazer $F(5) - F(2)$ (o que você acumulou até o 5 menos o que acumulou até o 2). Nenhuma integral adicional é necessária!
    - Para achar a Mediana contínua: pegue a FDA, iguale a 0,5 ($F(Md) = 0,5$) e isole a incógnita $Md$.
    - Para transitar entre densidade e acumulada: para ir da Densidade para a Acumulada, você INTEGRA; para voltar da Acumulada para a Densidade, você DERIVA ($f(x) = F'(x)$).
  - Referências: OpenStax Ch. 5; Bussab & Morettin (Cap. 6).
- **Forma**: Sem KaTeX.
- **Fixação**: 4 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a relação $P(a < X \le b) = F(b) - F(a)$ e cálculo geral de quantis, convertendo para KaTeX).

### Esperança Matemática, Variância, Covariância e Correlação — `estatistica/esperanca-matematica-variancia-covariancia-correlacao`
- Nota: 4 · Prioridade: ALTA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. As definições integrais contínuas $E[X] = \int_{-\infty}^\infty x f(x)dx$, $E[X^2] = \int_{-\infty}^\infty x^2 f(x)dx$, $Var(X) = E[X^2] - (E[X])^2$ e o atalho da simetria funcional (se $f(x)$ for simétrica em relação a $c$, então $E[X] = c$ sem necessidade de integrar) estão impecáveis.
- **Lacunas**:
  1. Condição de existência da esperança: omite o alerta técnico de que a esperança só existe se $\int |x|f(x)dx < \infty$ (citando como contraexemplo clássico a Distribuição de Cauchy, que não possui média nem variância definidas).
  2. Esperança de função de variável contínua (Teorema do Estatístico Inconsciente - LOTUS): explicitar que $E[g(X)] = \int_{-\infty}^\infty g(x)f(x)dx$, sem necessidade de determinar previamente a densidade de $Y = g(X)$.
- **Didática**: O atalho da simetria é um dos recursos didáticos mais valiosos ensinados pelo acervo: economiza integrais de 20 minutos em provas de concurso.
- **Como eu explicaria**:
  - O "Atalho Supremo da Simetria": Se a função densidade tiver formato simétrico em torno de um ponto central $x = c$ (como a normal, a uniforme e a triangular simétrica), a Esperança é AUTOMATICAMENTE igual a $c$! Jamais perca tempo calculando integrais por partes em prova se o desenho da curva for espelhado.
  - O Teorema do Baricentro Contínuo: $E[X] = \int x f(x)dx$ é exatamente a mesma equação usada na Engenharia e na Física para determinar o centro de gravidade (baricentro) de uma lâmina plana de densidade variável.
  - Referências: Bussab & Morettin (Cap. 6 e 7); OpenStax Ch. 5.
- **Forma**: Sem KaTeX. Notação de integrais e potências em ascii/unicode.
- **Fixação**: 4 questões comentadas da banca TEC.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o Teorema do Estatístico Inconsciente e a condição de integrabilidade absoluta, migrando para KaTeX).

### Teoremas de Desigualdade: Chebyshev e Cantelli — `estatistica/teoremas-desigualdade-chebyshev-cantelli`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. A Desigualdade Bilateral de Chebyshev $P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$ e sua forma complementar $P(|X - \mu| < k\sigma) \ge 1 - \frac{1}{k^2}$ (para $k > 1$), bem como a Desigualdade Unilateral de Cantelli $P(X - \mu \ge k\sigma) \le \frac{1}{1 + k^2}$ para caudas isoladas, apresentadas com precisão irrepreensível.
- **Lacunas**: Nenhuma lacuna expressiva. A seção cobre tanto problemas diretos (dada a distância, achar a probabilidade mínima) quanto inversos (dada a confiança, achar a distância $k$).
- **Didática**: A ênfase na universalidade não paramétrica de Chebyshev (vale para QUALQUER distribuição do universo, sem precisar saber a fórmula da densidade, desde que a variância exista) é o ponto didático alto da seção.
- **Como eu explicaria**:
  - O "Escudo Universal para Distribuições Desconhecidas":
    - Se você conhece a distribuição (ex.: Normal), você calcula probabilidades exatas.
    - E se você for contratado como perito para analisar dados de um sinistro misterioso e NÃO FAZ A MENOR IDEIA de qual é a distribuição? Desde que você conheça a Média ($\mu$) e o Desvio Padrão ($\sigma$), Chebyshev garante uma cota mínima inquebrável!
    - Para $k=2$ desvios padrão: pelo menos $1 - \frac{1}{2^2} = 1 - \frac{1}{4} = 75\%$ dos dados estão OBRIGATORIAMENTE dentro de $\mu \pm 2\sigma$.
    - Para $k=3$ desvios padrão: pelo menos $1 - \frac{1}{3^2} = 1 - \frac{1}{9} = \frac{8}{9} \approx 88,9\%$.
  - A Unilateral de Cantelli: se a pergunta exigir desvio apenas para um dos lados ($X \ge \mu + k\sigma$), a cota cai para $\frac{1}{1+k^2}$ (para $k=2$, dá $\le 1/5 = 20\%$).
  - Referências: Chebyshev, P. L. (1867); Cantelli, F. P. (1910); OpenStax Ch. 2; Bussab & Morettin (Cap. 6).
- **Forma**: Não usa KaTeX.
- **Fixação**: 4 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Distribuição Uniforme Contínua — `estatistica/distribuicao-uniforme-continua`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Parâmetros no intervalo $[a, b]$, FDP constante $f(x) = \frac{1}{b-a}$, FDA linear $F(x) = \frac{x-a}{b-a}$, média $E[X] = \frac{a+b}{2}$, variância $Var(X) = \frac{(b-a)^2}{12}$ e mediana $Md = \frac{a+b}{2}$.
- **Lacunas**: Poderia explicitar a dedução rápida da variância $\frac{(b-a)^2}{12}$ integrando $\frac{1}{L}\int_{-L/2}^{L/2} u^2 du = \frac{L^2}{12}$ com mudança de variável centrada em zero, desmistificando o divisor $12$ que parece mágico para os alunos.
- **Didática**: A resolução de probabilidades por simples cálculo de área de retângulos (base $\times$ altura) sem necessidade de recorrer ao cálculo integral é extremamente acessível.
- **Como eu explicaria**:
  - A "Distribuição do Retângulo Perfeito":
    - Como a probabilidade é constante em todo o intervalo $[a, b]$, a curva é uma linha reta horizontal formando um retângulo de base $(b-a)$.
    - Para que a área total do retângulo seja igual a 1 (100%), a altura DEVE ser $\frac{1}{b-a}$ (base $\times$ altura $= (b-a) \times \frac{1}{b-a} = 1$).
    - Calcular qualquer probabilidade $P(c \le X \le d)$ nada mais é do que calcular a área de um sub-retângulo: $\frac{d-c}{b-a}$ (a fração do comprimento favorável sobre o comprimento total).
  - A constante 12 da variância: mostre que ela vem da integral de $x^2$, cuja primitiva é $x^3/3$; como a base é dividida por 2 dos dois lados ($2^2 = 4$), temos $3 \times 4 = 12$ no denominador!
  - Referências: OpenStax *Introductory Statistics* (Chapter 5: The Uniform Distribution); Bussab & Morettin (Cap. 6).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Distribuição Exponencial — `estatistica/distribuicao-exponencial`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Densidade $f(x) = \lambda e^{-\lambda x}$ ($x \ge 0$), acumulada $F(x) = 1 - e^{-\lambda x}$, cauda $P(X > x) = e^{-\lambda x}$, esperança $E[X] = 1/\lambda$, variância $Var(X) = 1/\lambda^2$ (logo $DP = 1/\lambda$), falta de memória contínua e a conexão fundamental com o Processo de Poisson.
- **Lacunas**: Nenhuma lacuna expressiva. A ligação entre Poisson (que conta o número de eventos por unidade de tempo) e Exponencial (que mede o intervalo contínuo de tempo entre eventos sucessivos) está claramente elucidada.
- **Didática**: O atalho de cauda $P(X > t) = e^{-\lambda t}$ é enfatizado como a ferramenta primordial para liquidar questões de concurso em 30 segundos.
- **Como eu explicaria**:
  - As Duas Faces da Mesma Moeda: Poisson e Exponencial:
    - O Processo de Poisson é o observador parado com um contador na mão marcando quantas ocorrências chegam por hora (variável discreta, taxa $\lambda$).
    - A Distribuição Exponencial é o cronômetro que mede quantos minutos transcorrem entre uma ocorrência e a próxima (variável contínua, tempo de espera médio $1/\lambda$).
  - A Propriedade da Falta de Memória Contínua: Se você está no ponto de ônibus há 20 minutos esperando uma linha cujo tempo entre chegadas é exponencial com média 15 minutos, quanto tempo mais você terá que esperar em média a partir de agora? Surpreendentemente, continuarão sendo os mesmos 15 minutos! O sistema não acumula cansaço nem histórico: $P(T > s + t \mid T > s) = P(T > t)$.
  - Referências: OpenStax *Introductory Statistics* (Chapter 5: The Exponential Distribution); Bussab & Morettin (Cap. 6).
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas com rigor.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Composição de Exponenciais e Famílias Relacionadas — `estatistica/composicao-exponenciais-familias-relacionadas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: BAIXA (nota 20)
- **Erros de conteúdo**: Nenhum. Mistura de exponenciais (probabilidade total), Distribuição de Erlang/Gama (soma de $k$ variáveis exponenciais independentes e identicamente distribuídas com média $k/\lambda$ e variância $k/\lambda^2$), Distribuição de Laplace (diferença de exponenciais independentes gerando a curva exponencial dupla simétrica) e noções gerais de Weibull e Beta.
- **Lacunas**:
  1. Adequação ao edital: a matéria possui viés atuarial e de engenharia de confiabilidade de pós-graduação, figurando raramente em concursos de segurança pública. Falta sinalizar o caráter de aprofundamento opcional.
  2. Função Gama de Euler: falta definir sucintamente $\Gamma(\alpha) = \int_0^\infty t^{\alpha-1} e^{-t}dt$ com a propriedade $\Gamma(n) = (n-1)!$ para inteiros positivos.
- **Didática**: A interpretação da distribuição de Erlang como o tempo de espera até a $k$-ésima ocorrência em um processo de Poisson estabelece uma ponte conceitual muito elegante.
- **Como eu explicaria**:
  - A "Esteira de Espera de Múltiplos Eventos (Erlang)": Se o tempo até o primeiro socorro chegar é uma Exponencial ($Exp(\lambda)$), quanto tempo levará para chegarem 3 ambulâncias independentes? Será a soma de três exponenciais independentes: isso é a distribuição de Erlang! Como cada uma tem média $1/\lambda$ e variância $1/\lambda^2$, pela linearidade da média e da variância em variáveis independentes, o tempo total terá esperança $3/\lambda$ e variância $3/\lambda^2$.
  - A Distribuição de Laplace como a "Curva de Dois Telhados": duas curvas exponenciais coladas pelas costas formando uma ponta afunilada no centro ($f(x) = \frac{\lambda}{2}e^{-\lambda|x|}$), com caudas mais pesadas que a normal.
  - Referências: Feller, W. (*Probability Theory*); Ross, S. M. (*Introduction to Probability Models*); Bussab & Morettin (Cap. 6).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar aviso de nível avançado/edital, a definição da função Gama e migrar para KaTeX).

### Distribuição Normal e Normal Padrão — `estatistica/distribuicao-normal-normal-padrao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. A densidade gaussiana $f(x) = \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$, simetria perfeita em torno de $\mu$, pontos de inflexão em $\mu \pm \sigma$, coincidência $\text{Média} = \text{Mediana} = \text{Moda} = \mu$, transformação para a Normal Padrão $Z = \frac{X - \mu}{\sigma} \sim N(0, 1)$ e regras de consulta à tabela padronizada.
- **Lacunas**: Não explicita a diferença entre os três formatos mais usuais de tabelas da normal fornecidas em editais: 1) acumulada de $-\infty$ a $z$ (onde $\Phi(0) = 0,5$); 2) central de $0$ a $z$ (onde a tabela começa em $0$ para $z=0$ e vai até $0,5$); 3) cauda superior de $z$ a $+\infty$. Conhecer esses três formatos é vital para evitar erros de leitura na folha de prova.
- **Didática**: A visualização do sino e o raciocínio por áreas simétricas e complementares são explicados de forma magistral.
- **Como eu explicaria**:
  - A "Mágica da Padronização Z": Não existem infinitas tabelas para cada média e desvio padrão do mundo; existe UMA ÚNICA TABELA UNIVERSAL: a tabela da Normal Padrão $Z \sim N(0, 1)$!
  - A fórmula de padronização $Z = \frac{X - \mu}{\sigma}$ responde à pergunta mais simples da Estatística: *a quantos desvios padrão da média este valor se encontra?*. Se sua altura é 1,85 m em uma população com média 1,75 m e desvio padrão 0,05 m, você tem $Z = \frac{1,85 - 1,75}{0,05} = \frac{0,10}{0,05} = +2,0$. Você está 2 desvios padrão acima da média.
  - Alerta de Tabela em Concurso: O primeiro passo antes de abrir a tabela da prova é olhar o valor de $Z = 0$. Se a tabela indicar $0,5000$, ela é do tipo "menos infinito até $z$". Se indicar $0,0000$, ela mede apenas a "metade central de $0$ a $z$"!
  - Referências: OpenStax *Introductory Statistics* (Chapter 6: The Normal Distribution); Bussab & Morettin (Cap. 6); Khan Academy.
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a comparação explícita dos 3 formatos de tabelas da normal e migrar para KaTeX).

### Transformação e Propriedades entre Distribuições Normais — `estatistica/transformacao-propriedades-entre-distribuicoes-normais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Mecânica de transformação inversa ($X = \mu + Z\sigma$), valores críticos clássicos ($Z_{0,05} \approx 1,645$, $Z_{0,025} \approx 1,96$, $Z_{0,005} \approx 2,576$) e a Regra Empírica dos Intervalos Simétricos 68-95-99,7% ($P(\mu \pm 1\sigma) \approx 68,26\%$, $P(\mu \pm 2\sigma) \approx 95,44\%$, $P(\mu \pm 3\sigma) \approx 99,73\%$).
- **Lacunas**: Nenhuma lacuna expressiva. Aborda tanto o problema direto quanto o inverso (determinação de limites de tolerância e notas de corte a partir de percentis).
- **Didática**: A conexão entre os escores Z e as probabilidades de cauda em problemas de garantia e perícia é clara e bem ilustrada.
- **Como eu explicaria**:
  - O "Caminho de Ida e Volta na Rodovia Normal":
    - Caminho de Ida (Você tem o $X$ e quer a probabilidade): $X \to$ calcula $Z = \frac{X-\mu}{\sigma} \to$ consulta a Tabela $\to$ acha a Probabilidade/Área.
    - Caminho de Volta (Você tem a probabilidade de corte e quer o $X$): Percentil desejado (ex.: os 5% melhores) $\to$ acha o escore $Z$ na Tabela ($Z = 1,645$) $\to$ desfaz a padronização: $X = \mu + Z \cdot \sigma$.
  - A Regra 68-95-99,7 gravada no coração: em qualquer distribuição normal, $95\%$ dos indivíduos estão a menos de 2 desvios padrão do centro. Se você encontrar um dado a mais de 3 desvios padrão, você está diante de um evento raríssimo (menos de 3 em mil).
  - Referências: OpenStax Ch. 6; Bussab & Morettin (Cap. 6).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Soma de Variáveis, Teorema Central do Limite e Correção de Continuidade — `estatistica/soma-variaveis-teorema-central-limite-correcao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Distribuição da média amostral $\bar{X} \sim N(\mu, \sigma^2/n)$, Teorema Central do Limite (TCL) para variáveis independentes e identicamente distribuídas com média e variância finitas, aproximação da Binomial pela Normal ($X \approx N(np, npq)$) e a Correção de Continuidade de meia unidade ($P(X = k) \approx P(k - 0,5 \le Y \le k + 0,5)$).
- **Lacunas**: Poderia explicitar a versão do TCL de Liapunov/Lindeberg para variáveis independentes que não são necessariamente identicamente distribuídas.
- **Didática**: O conceito de que a média de amostras converge para uma distribuição normal independentemente da forma original da população (mesmo que a população seja uniforme, exponencial ou com formato caótico) é um dos conceitos mais deslumbrantes da estatística e está explicado com excepcional clareza.
- **Como eu explicaria**:
  - O Teorema Mais Poderoso do Universo Estatístico (TCL):
    - Não importa a forma da população de onde você tira os dados: pode ser triangular, uniforme ou cheia de picos.
    - Se você retirar amostras de tamanho razoável ($n \ge 30$) e calcular a média de cada amostra, a distribuição dessas médias formará uma CURVA NORMAL PERFEITA!
    - E mais: a média das médias é a verdadeira média da população ($\mu_{\bar{X}} = \mu$), e o desvio padrão das médias (o Erro Padrão) encolhe à taxa de $\frac{\sigma}{\sqrt{n}}$: quanto maior a amostra, mais afunilada e precisa fica a estimativa.
  - A Correção de Continuidade: Uma variável discreta só dá passos inteiros ($10, 11, 12$). Uma variável contínua preenche todo o espaço. Para transformar a barra inteira do número $10$ em uma área contínua, dê meio passo para a esquerda e meio passo para a direita: integre de $9,5$ a $10,5$.
  - Referências: OpenStax *Introductory Statistics* (Chapter 7: The Central Limit Theorem); Bussab & Morettin (Cap. 10).
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Distribuições Amostrais: Qui-Quadrado, t de Student e F de Snedecor — `estatistica/distribuicoes-amostrais-qui-quadrado-t-student`
- Nota: 4 · Prioridade: ALTA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Gênese de $\chi_k^2$ como soma de $k$ normais padrão ao quadrado ($E = k, Var = 2k$), distribuição $t$ de Student como o quociente entre uma normal padrão e a raiz de uma qui-quadrado dividida por seus graus de liberdade ($T = \frac{Z}{\sqrt{\chi_k^2/k}}$), e distribuição $F$ de Snedecor como a razão de duas qui-quadrado independentes normalizadas ($F = \frac{\chi_1^2/d_1}{\chi_2^2/d_2}$).
- **Lacunas**:
  1. Propriedade do quantil recíproco da distribuição F: omite a relação fundamental $F_{1-\alpha, d_1, d_2} = \frac{1}{F_{\alpha, d_2, d_1}}$, que é a técnica padrão obrigatória utilizada para obter pontos críticos da cauda esquerda em tabelas de teste F que só fornecem a cauda direita superior.
  2. Relação fundamental $T^2 = F$: não explicita que o quadrado de uma variável $t$ de Student com $k$ graus de liberdade é rigorosamente uma variável $F$ de Snedecor com $1$ e $k$ graus de liberdade ($t_k^2 = F_{1, k}$), ponte teórica essencial que unifica testes t e ANOVA.
- **Didática**: A árvore genealógica de derivação das três distribuições amostrais a partir da Normal Padrão fundamenta toda a base da inferência estatística.
- **Como eu explicaria**:
  - A Família Amostral Nascida da Normal:
    - 1. Se você pega variáveis normais padrão $Z_i$, eleva ao quadrado e soma: você cria a **Qui-Quadrado** ($\chi^2 = \sum Z_i^2$). Como são quadrados, ela nunca é negativa e é assimétrica positiva!
    - 2. Se você divide uma Normal pelo desvio padrão amostral estimado (uma Normal dividida pela raiz da Qui-Quadrado): você cria a **t de Student**. Ela se parece com a normal (é simétrica no zero), mas tem caudas mais pesadas porque carrega a incerteza de não conhecermos a variância real.
    - 3. Se você divide duas variâncias amostrais (duas Qui-Quadrado divididas pelos seus graus de liberdade): você cria a **F de Snedecor**.
    - O Teorema Unificador de Concurso: Um teste t bilateral ao quadrado equivale EXATAMENTE a um teste F de um fator ($t^2 = F$)!
  - Referências: Student (W. S. Gosset, 1908); Fisher, R. A. (1924); Bussab & Morettin (Cap. 10 e 11); OpenStax Ch. 10 e 11.
- **Forma**: Não adota KaTeX.
- **Fixação**: Apenas 2 questões! Insuficiente para uma seção estrutural de 3.268 palavras.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar a relação de quantis recíprocos de F, a equivalência $t^2 = F$, expandir fixação para 4 questões e migrar para KaTeX).

## Testes de hipóteses (inferencia)

### Teste de hipóteses: conceitos fundamentais — `estatistica/conceitos-fundamentais-teste-hipoteses`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Formulação precisa de hipótese nula ($H_0$, que sempre contém a igualdade $=, \le, \ge$) e hipótese alternativa ($H_1$, a conjectura do pesquisador com desigualdade estrita $\neq, <, >$), região crítica (rejeição) e região de não rejeição, testes unilaterais (à esquerda e à direita) e bilaterais, hipóteses simples versus compostas, e a equivalência dual entre intervalo de confiança e teste de hipóteses bilateral.
- **Lacunas**: Nenhuma lacuna expressiva. A abordagem da correspondência biunívoca entre o intervalo de confiança $(1-\alpha)$ e a região de aceitação do teste bilateral no nível $\alpha$ é fundamental para resolver questões em segundos.
- **Didática**: A analogia do Tribunal do Júri e da Presunção de Inocência ("o réu é considerado inocente até que se prove o contrário além de qualquer dúvida razoável") é a melhor metáfora didática da estatística clássica.
- **Como eu explicaria**:
  - A metáfora do "Tribunal Penal da Estatística":
    - $H_0$: O réu é inocente (o status quo, nada de novo aconteceu, o tratamento não faz efeito).
    - $H_1$: O réu é culpado (a alegação da acusação/pesquisador).
    - A carga da prova recai SEMPRE sobre quem acusa! Nós não provamos que $H_0$ é verdadeira; nós apenas dizemos que *as provas apresentadas pela amostra foram insuficientes para rejeitar a inocência*. Por isso, a linguagem técnica correta nunca é "aceitamos $H_0$", mas sim "não rejeitamos $H_0$".
  - A Regra Visual da Cauda pelo Sinal de $H_1$:
    - Se $H_1: \mu > \mu_0$ (seta aponta para a direita $>$) $\to$ Teste Unilateral à Direita (região crítica na cauda direita).
    - Se $H_1: \mu < \mu_0$ (seta aponta para a esquerda $<$) $\to$ Teste Unilateral à Esquerda (região crítica na cauda esquerda).
    - Se $H_1: \mu \neq \mu_0$ (desigualdade bilateral $\neq$) $\to$ Teste Bilateral (divide o nível de significância $\alpha$ em duas metades $\alpha/2$ nas duas caudas).
  - Referências: Neyman, J.; Pearson, E. S. (*On the Problem of the most Efficient Tests of Statistical Hypotheses*, 1933); OpenStax *Introductory Statistics* (Chapter 9: Hypothesis Testing with One Sample); Bussab & Morettin (Cap. 12).
- **Forma**: Não adota KaTeX. Utiliza unicode simples.
- **Fixação**: 3 questões comentadas com alto detalhamento.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Tipos de Erros, Função Potência e Distribuições Uniformes — `estatistica/tipos-erros-funcao-potencia-distribuicoes-uniformes`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Matriz de decisão $2 \times 2$, Erro Tipo I (rejeitar $H_0$ quando verdadeira, com probabilidade $\alpha$, nível de significância), Erro Tipo II (não rejeitar $H_0$ quando falsa, com probabilidade $\beta$), Poder do Teste ($1 - \beta = P(\text{rejeitar } H_0 \mid H_0 \text{ é falsa})$), e a função potência $\pi(\theta)$.
- **Lacunas**:
  1. O trade-off inescapável entre $\alpha$ e $\beta$: não ressalta com destaque que, para um tamanho de amostra fixo ($n$), é impossível reduzir $\alpha$ e $\beta$ ao mesmo tempo. Diminuir o rigor de $\alpha$ inevitavelmente inflaciona $\beta$. A ÚNICA maneira de reduzir ambos os erros simultaneamente é aumentou o tamanho amostral $n$.
  2. Teste UMP na Uniforme Contínua: a seção desenvolve testes para o parâmetro $\theta$ em $U(0, \theta)$ pelo Lema de Neyman-Pearson com estatística de ordem $X_{(n)} = \max(X_i)$. O nível matemático é altíssimo (nível superior de estatística matemática pura); deve ser sinalizado que esse ponto específico é aprofundamento para concursos de perícia ou magistério.
- **Didática**: A matriz de confusão $2 \times 2$ é muito bem explicada e evita a clássica troca de conceitos entre falso positivo e falso negativo.
- **Como eu explicaria**:
  - A Tabela da Verdade Jurídica dos Erros:
    - **Erro Tipo I (Alfa $\alpha$, O Pior Erro Jurídico)**: Condenar um inocente à prisão (Rejeitar $H_0$ verdadeira). É o alarme de incêndio que toca quando NÃO há fogo (Falso Positivo). O juiz fixa $\alpha = 5\%$ para tolerar no máximo 5% de risco de injustiça.
    - **Erro Tipo II (Beta $\beta$, O Erro da Impunidade)**: Absolver um criminoso culpado por falta de provas (Não rejeitar $H_0$ falsa). É a viatura que não sai para o resgate porque o alarme falhou (Falso Negativo).
    - **Poder do Teste ($1 - \beta$)**: É a eficácia da polícia: a probabilidade de prender o criminoso quando ele é de fato culpado!
  - O Dilema da Sensibilidade: Se você regular o alarme do quartel para tocar até com o sopro de uma mosca (diminuindo $\beta$ a zero), ele tocará o tempo todo por engano (explodindo o Erro Tipo I $\alpha$).
  - Referências: OpenStax Ch. 9; Bussab & Morettin (Cap. 12); Magalhães & Lima (*Noções de Probabilidade e Estatística*).
- **Forma**: Sem KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (enfatizar a relação $\alpha \times \beta$ dependente de $n$, sinalizar o teste da uniforme como aprofundamento e migrar para KaTeX).

### Testes de Hipóteses para a Média e Teste t de Student — `estatistica/testes-hipoteses-media-teste-t-student`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Teste Z para média com variância populacional conhecida ($Z_{calc} = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}} \sim N(0, 1)$), teste t de Student para variância populacional desconhecida estimada por $S$ ($T_{calc} = \frac{\bar{X} - \mu_0}{S / \sqrt{n}} \sim t_{n-1}$), e os valores críticos tabulares clássicos ($1,645$; $1,96$; $2,576$).
- **Lacunas**: Falta enunciar a regra de decisão no formato de escore prático: se $|Z_{calc}| > Z_{crit}$, rejeita-se $H_0$; se $|Z_{calc}| \le Z_{crit}$, não se rejeita $H_0$, ferramenta mnemônica que evita redesenhar a curva em provas curtas.
- **Didática**: A transição da Normal para a t de Student com $n-1$ graus de liberdade motivada pela incerteza da substituição de $\sigma$ por $S$ é exemplar.
- **Como eu explicaria**:
  - A Bifurcação Decisória de Todo Teste de Média:
    - Pergunta: *O desvio padrão populacional $\sigma$ foi fornecido no enunciado?*
      - Se SIM: Use o Teste Z da Normal Padrão ($Z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}}$).
      - Se NÃO (você teve que calcular o desvio padrão da amostra $S$): Use o Teste t de Student com $n-1$ graus de liberdade ($T = \frac{\bar{X} - \mu_0}{S / \sqrt{n}}$).
  - A Intuição da Fórmula da Estatística de Teste:
    - O numerador $(\bar{X} - \mu_0)$ é a DISCREPÂNCIA: a distância entre o que a amostra disse e o que a hipótese nula afirmava.
    - O denominador $(S/\sqrt{n})$ é o ERRO PADRÃO: a régua do ruído aleatório.
    - A estatística de teste responde: *"a discrepância observada é quantas vezes maior do que o ruído aleatório esperado?"*. Se for maior que 2 vezes o ruído ($Z > 1,96$), isso dificilmente é coincidência $\to$ Rejeita-se $H_0$!
  - Referências: OpenStax *Introductory Statistics* (Chapter 9 & 10); Bussab & Morettin (Cap. 12).
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões comentadas da banca TEC.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Comparação de Médias e Teste t para Amostras Pareadas — `estatistica/comparacao-medias-teste-t-amostras-pareadas`
- Nota: 4 · Prioridade: ALTA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Duas amostras independentes com variâncias conhecidas ($Z$), variâncias desconhecidas e supostamente iguais com variância combinada *pooled* ($S_p^2 = \frac{(n_1-1)S_1^2 + (n_2-1)S_2^2}{n_1+n_2-2}$ e $T \sim t_{n_1+n_2-2}$), teste de Welch para variâncias desiguais e o delineamento pareado ($D_i = X_{1i} - X_{2i}$ com $T = \frac{\bar{D} - \Delta_0}{S_D / \sqrt{n}} \sim t_{n-1}$).
- **Lacunas**:
  1. Distinção experimental entre pareado e independente: omite a regra básica de planejamento: o pareamento só faz sentido se os pares tiverem dependência intrínseca (mesmo indivíduo antes e depois do treinamento, ou irmãos gêmeos, ou viatura testada na mesma pista com dois combustíveis). Aplicar teste pareado em grupos independentes é erro metodológico grave.
  2. Graus de liberdade: não enfatiza que o pareamento reduz os graus de liberdade de $2n-2$ para $n-1$, mas compensa essa perda eliminando a variabilidade entre indivíduos.
- **Didática**: A explicação do teste pareado como a redução de um problema bivariado para um teste univariado simples sobre a coluna de diferenças ($D_i$) é excelente.
- **Como eu explicaria**:
  - A Tática do "Antes e Depois (Amostras Pareadas)":
    - Se você mede a aptidão física de 20 bombeiros ANTES e DEPOIS de um curso de resgate, você NÃO tem duas amostras independentes de 20 pessoas; você tem 20 pares de medidas da MESMA pessoa!
    - Para eliminar as diferenças naturais de biotipo entre os bombeiros (quem já era atleta continuará mais forte), crie uma coluna chamada DIFERENÇA: $D = \text{Depois} - \text{Antes}$.
    - Agora esqueça os dados originais e faça um teste t simples de uma única amostra para ver se a média dessa nova coluna $\bar{D}$ é significativamente maior que zero ($H_0: \mu_D = 0$ vs $H_1: \mu_D > 0$).
  - Referências: OpenStax *Introductory Statistics* (Chapter 10: Hypothesis Testing with Two Samples); Bussab & Morettin (Cap. 12).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Descumpre o piso de 3 questões em seção com 3.494 palavras.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o alerta metodológico do delineamento pareado, expandir a bateria de fixação para 3 ou 4 itens e migrar para KaTeX).

### Testes de Hipóteses para Proporções e Distribuição Binomial — `estatistica/testes-hipoteses-proporcoes-distribuicao-binomial`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Teste Z para uma proporção populacional $Z_{calc} = \frac{\hat{p} - p_0}{\sqrt{\frac{p_0(1-p_0)}{n}}}$, comparação de duas proporções com proporção combinada $\bar{p} = \frac{X_1 + X_2}{n_1 + n_2}$ e teste exato binomial para pequenas amostras.
- **Lacunas**:
  1. O erro crasso do Erro Padrão sob $H_0$: não alerta com ênfase que, no teste de hipótese para UMA proporção, o erro padrão no denominador usa $p_0$ (o valor sob a hipótese nula $\sqrt{\frac{p_0(1-p_0)}{n}}$) e NUNCA a estimativa amostral $\hat{p}$ (ao contrário do intervalo de confiança, que usa $\hat{p}$). Essa é a pegadinha número 1 em provas de inferência.
  2. Condição de aplicabilidade do teste assintótico normal: explicitar que a aproximação Z exige $np_0 \ge 5$ e $n(1-p_0) \ge 5$ (ou 10, dependendo da banca).
- **Didática**: Bons exemplos em controle de qualidade e auditoria de recursos humanos.
- **Como eu explicaria**:
  - A Pegadinha Suprema do Teste de Proporção:
    - No Intervalo de Confiança, você NÃO sabe o verdadeiro $p$; por isso, é obrigado a estimar o erro com $\hat{p}$: $\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$.
    - No Teste de Hipóteses, você ASSUME que $H_0$ é verdadeira até prova em contrário! Se $H_0$ diz que $p = 0,50$, você DEVE usar $p_0 = 0,50$ no denominador: $\sqrt{\frac{0,50 \times 0,50}{n}}$.
    - Quem coloca a proporção da amostra no denominador do teste de hipóteses erra a conta e perde a questão de graça!
  - Referências: OpenStax Ch. 9 & 10; Bussab & Morettin (Cap. 12).
- **Forma**: Não adota KaTeX.
- **Fixação**: Apenas 2 questões de fixação. Insuficiente.
- **Sugestão de ação**: AJUSTES PONTUAIS (destacar o uso mandatório de $p_0$ no erro padrão, ampliar fixação para 3 itens e converter para KaTeX).

### Testes para a Variância, Teste F e P-Valor — `estatistica/testes-variancia-teste-f-p-valor`
- Nota: 3 · Prioridade: ALTA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum erro conceitual no texto. Teste Qui-Quadrado para variância $\chi_{calc}^2 = \frac{(n-1)S^2}{\sigma_0^2} \sim \chi_{n-1}^2$, Teste F de Snedecor para duas variâncias $F = S_1^2 / S_2^2 \sim F_{n_1-1, n_2-1}$ e a definição moderna de P-valor (*p-value*) como o menor nível de significância para o qual se rejeita a hipótese nula.
- **Lacunas**:
  1. Situação crítica de fixação: a seção possui apenas UMA questão na bateria de fixação (`questoes: 1`)! Esse é o caso mais crítico de descumprimento das regras do acervo em toda a disciplina (mínimo de 3 questões).
  2. Sensibilidade à não normalidade: omite o alerta de que o teste Qui-Quadrado e o teste F para variâncias são extremamente sensíveis ao pressuposto de normalidade da população (não são robustos a desvios de assimetria ou curtose).
  3. Relação P-valor bilateral e unilateral: explicitar que, para distribuições simétricas, o p-valor bilateral é exatamente o dobro do p-valor unilateral.
- **Didática**: A explicação do P-valor como a probabilidade de obter um resultado tão ou mais extremo que o observado, sob a premissa de $H_0$ ser verdadeira, é matematicamente precisa.
- **Como eu explicaria**:
  - O P-Valor em Linguagem Policial:
    - O P-valor responde à seguinte pergunta: *"Se o suspeito fosse realmente inocente ($H_0$), qual seria a chance de encontrarmos na cena do crime uma evidência tão incriminatória quanto a que encontramos?"*.
    - Se a chance for minúscula ($p = 0,001$, ou 0,1%), é praticamente impossível que o suspeito seja inocente por mero acaso $\to$ REJEITA-SE $H_0$.
    - A Regra de Ouro em Inglês e Português:
      - *"If the p-value is low, the null must go!"* (Se o p-valor for menor ou igual a $\alpha$, rejeita-se $H_0$).
      - *"Se o p-valor for alto, $H_0$ dá um salto e fica!"* (Se $p > \alpha$, não rejeitamos $H_0$).
  - O Teste F das Variâncias: coloque SEMPRE a maior variância amostral no numerador ($S_1^2 > S_2^2$), de modo que $F_{calc} > 1$, transformando o teste em unilateral à direita e evitando tabelas de quantis recíprocos.
  - Referências: Fisher, R. A. (*Statistical Methods for Research Workers*); OpenStax Ch. 11 & 13; Wasserstein & Lazar (ASA Statement on P-Values, 2016).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 1 questão (`tec_1409395`). PENDÊNCIA GRAVE. É imperativo acrescentar mais 2 a 3 questões oficiais comentadas.
- **Sugestão de ação**: REESCREVER PARTE (prioridade máxima: expandir a bateria de fixação de 1 para 4 questões, adicionar alerta de sensibilidade à normalidade e migrar para KaTeX).

## Correlação, regressão e análise de variância (regressao-anova)

### Correlação linear e coeficiente de Pearson — `estatistica/correlacao-linear-pearson`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Diagramas de dispersão, tipos de correlação (positiva, negativa, nula, espúria), fórmula de Pearson $r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2 \sum (y_i - \bar{y})^2}} = \frac{S_{xy}}{\sqrt{S_{xx} S_{yy}}}$, invariância sob transformações lineares positivas e as fórmulas operacionais diretas de cálculo para concursos com somatórios simples.
- **Lacunas**:
  1. Correlação não implica causalidade: embora mencione correlação espúria, falta um alerta explícito sobre a falácia de causa-efeito (ex.: o clássico aumento concomitante de vendas de sorvetes e de afogamentos em praias, mediado pela variável oculta "calor de verão").
  2. Teste de significância do $r$ de Pearson: omite a fórmula do teste t para testar se a correlação populacional é nula ($H_0: \rho = 0$): $T_{calc} = \frac{r\sqrt{n-2}}{\sqrt{1-r^2}} \sim t_{n-2}$.
- **Didática**: Excelente. A seção tem 3.782 palavras, com diagramas claros e detalhamento passo a passo dos cálculos amostrais.
- **Como eu explicaria**:
  - A metáfora da "Linha Reta Invisível": O coeficiente de Pearson $r$ mede quão perto os pontos do gráfico de dispersão estão de formar uma reta perfeita.
    - Se $r = +1$: todos os pontos estão exatamente sobre uma reta subindo.
    - Se $r = -1$: todos os pontos estão exatamente sobre uma reta descendo.
    - Se $r = 0$: não há alinhamento reto (pode ser uma nuvem circular ou uma parábola simétrica perfeita!).
  - A Regra de Ouro: Pearson é cego para qualquer curva que não seja uma reta. Antes de confiar em $r$, desenhe o gráfico de dispersão!
  - Referências: Pearson, K. (1895); OpenStax *Introductory Statistics* (Chapter 12: Linear Regression and Correlation); Bussab & Morettin (Cap. 4 e 13).
- **Forma**: Não usa KaTeX. Expressões e raízes em unicode simples.
- **Fixação**: 3 questões comentadas com alto detalhamento.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir o teste t para $H_0: \rho = 0$, reforçar a falácia causal e migrar para KaTeX).

### Correlação parcial e autocorrelação — `estatistica/correlacao-parcial-autocorrelacao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. Fórmula de correlação parcial de primeira ordem $r_{xy.z} = \frac{r_{xy} - r_{xz}r_{yz}}{\sqrt{(1-r_{xz}^2)(1-r_{yz}^2)}}$, controle de variáveis intervenientes e o conceito de autocorrelação temporal (correlação serial de resíduos com estatística de Durbin-Watson $d \approx 2(1 - r_1)$).
- **Lacunas**:
  1. Interpretação dos limites de Durbin-Watson: omite a regra prática clássica de julgamento do teste $d$ de Durbin-Watson ($d \approx 2$ indica ausência de autocorrelação; $d \to 0$ indica forte autocorrelação positiva; $d \to 4$ indica forte autocorrelação negativa).
  2. Consequências da autocorrelação positiva em MQO: falta explicitar que a presença de autocorrelação serial nos resíduos mantém os estimadores $\hat{\beta}$ não viesados, mas subestima os erros padrões, inflando falsamente as estatísticas $t$ e gerando conclusões ilusórias de significância.
- **Didática**: A analogia de controlar a variável interveniente (ex.: correlação entre tamanho do calçado e vocabulário em crianças, que se anula ao controlar a variável idade) é perfeita para entender a correlação parcial.
- **Como eu explicaria**:
  - O "Filtro da Terceira Variável": Se $X$ (tamanho do pé) e $Y$ (inteligência na leitura) têm alta correlação aparente ($r_{xy} = 0,80$), será que ter pé grande faz a criança ler melhor? Claro que não! A variável oculta $Z$ (idade da criança) faz o pé crescer E faz a inteligência aumentar. A Correlação Parcial $r_{xy.z}$ remove matematicamente a influência de $Z$ dos dois lados; ao fazer isso, a correlação pura entre pé e leitura despenca para ZERO ($r_{xy.z} \approx 0$), revelando que a relação era uma ilusão causada por $Z$!
  - A Régua do Durbin-Watson: Lembre-se do número 2: 2 é a perfeição (sem autocorrelação). Zero é perigo à esquerda (autocorrelação positiva); 4 é perigo à direita (autocorrelação negativa).
  - Referências: Wooldridge, J. M. (*Introductory Econometrics*, Cap. 12); Bussab & Morettin (Cap. 13).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Necessário expandir para 3 itens.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar a regra prática de Durbin-Watson 0-2-4, consequências da autocorrelação em MQO, ampliar fixação e migrar para KaTeX).

### Regressão Linear Simples e Mínimos Quadrados Ordinários — `estatistica/regressao-linear-simples-minimos-quadrados-ordinarios`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. O modelo populacional $Y_i = \beta_0 + \beta_1 X_i + \varepsilon_i$, a equação da reta ajustada $\hat{Y} = a + bX$, as premissas clássicas de Gauss-Markov (linearidade nos parâmetros, $E[\varepsilon|X]=0$, homocedasticidade $Var(\varepsilon)=\sigma^2$, não autocorrelação e não estocasticidade de $X$), a dedução do critério de Mínimos Quadrados Ordinários (minimizar $\sum e_i^2$), as fórmulas operacionais $b = \frac{S_{xy}}{S_{xx}} = r \frac{s_y}{s_x}$ e $a = \bar{y} - b\bar{x}$, e o Teorema de Gauss-Markov (BLUE).
- **Lacunas**: Nenhuma lacuna conceitual relevante. Destaca que a reta de regressão OBRIGATORIAMENTE passa pelo ponto das médias amostrais $(\bar{x}, \bar{y})$.
- **Didática**: Primorosa. Seção extensa (3.891 palavras), com demonstração passo a passo e 4 questões comentadas de excelentes bancas.
- **Como eu explicaria**:
  - A Reta de Mínimos Quadrados como a "Reta da Mínima Mola Esticada": Imagine que cada ponto observado no gráfico de dispersão está ligado a uma régua de madeira por molas verticais que puxam a reta. A régua se estabilizará no ângulo e na posição exatos em que a energia total de tração acumulada nas molas (a soma dos quadrados das distâncias verticais $\sum e_i^2$) for a MÍNIMA possível!
  - As Duas Fórmulas Mais Importantes de Concurso:
    1. Inclinação $b = r \cdot \frac{s_y}{s_x}$ (a correlação de Pearson multiplicada pela razão dos desvios padrões de $Y$ e $X$).
    2. Intercepto $a = \bar{y} - b\bar{x}$ (a reta é forçada a passar pelo centro de gravidade dos dados $(\bar{x}, \bar{y})$).
  - BLUE: Mostre que o estimador é o "Melhor (menor variância) Linear Não Viesado".
  - Referências: Gauss, C. F. (1809); Wooldridge (Cap. 2); Bussab & Morettin (Cap. 13); OpenStax Ch. 12.
- **Forma**: Sem KaTeX.
- **Fixação**: 4 questões muito bem resolvidas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Máxima Verossimilhança, ANOVA e Coeficiente de Determinação — `estatistica/maxima-verossimilhanca-anova-coeficiente-determinacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Estimativa por Máxima Verossimilhança (EMV) sob premissa de normalidade (mostrando que os estimadores de inclinação e intercepto coincidem exatamente com os do MQO, enquanto o estimador de variância da EMV divide por $n$ em vez de $n-2$), decomposição da soma de quadrados $SQT = SQReg + SQRes$ (ou $SQM + SQR$), Coeficiente de Determinação $R^2 = \frac{SQReg}{SQT} = 1 - \frac{SQRes}{SQT}$ (e $R^2 = r^2$ na regressão simples), e o $R^2$ Ajustado $\bar{R}^2 = 1 - (1 - R^2)\frac{n-1}{n-k-1}$.
- **Lacunas**: Poderia enfatizar que o $R^2$ NUNCA decresce quando novas variáveis explicativas são adicionadas ao modelo, justificando matematicamente por que o $R^2$ Ajustado foi criado para penalizar o inchaço de regressores inúteis.
- **Didática**: A decomposição da variabilidade total em "Variabilidade Explicada pelo Modelo" e "Variabilidade Residual do Erro" é exposta com excepcional clareza analítica.
- **Como eu explicaria**:
  - O Coeficiente de Determinação $R^2$ como a "Nota de Eficácia do Modelo":
    - Se $R^2 = 0,85$, isso significa que 85% de toda a oscilação da variável dependente $Y$ é explicada pelas variações de $X$. Os outros 15% são puro ruído aleatório ou fatores desconhecidos (erro).
  - O Perigo do $R^2$ Simples e a Solução do $R^2$ Ajustado:
    - Se você incluir variáveis absurdas no modelo (ex.: preço do dólar explicado pela quantidade de gols do campeonato paulista), o $R^2$ simples SEMPRE SOBE ou empata, jamais cai!
    - O $R^2$ Ajustado age como um juiz rigoroso: ele aplica uma taxa de punição pelo número de variáveis adicionadas ($n-k-1$). Se a nova variável não ajudar de verdade, o $R^2$ ajustado CAI!
  - Referências: Wooldridge (Cap. 3 e 6); Bussab & Morettin (Cap. 13); OpenStax Ch. 12.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Regressão Linear Múltipla e Formulação Matricial — `estatistica/regressao-linear-multipla-formulacao-matricial`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. O modelo matricial $Y = X\beta + \varepsilon$, matriz de planejamento $X$ de dimensão $n \times (k+1)$, vetor de parâmetros $\beta$, vetor de resíduos $e$, o estimador de MQO em forma matricial $\hat{\beta} = (X'X)^{-1} X'Y$, matriz de projeção/chapéu $H = X(X'X)^{-1}X'$, e a matriz de variâncias e covariâncias dos estimadores $Var(\hat{\beta}) = \sigma^2 (X'X)^{-1}$.
- **Lacunas**:
  1. Multicolinearidade perfeita: falta ressaltar que a condição de invertibilidade da matriz $(X'X)$ exige que as colunas de $X$ sejam linearmente independentes (posto completo); se houver multicolinearidade perfeita entre regressores, a matriz é singular (determinante zero) e o estimador de MQO torna-se impossível de calcular.
  2. Dimensões matriciais em prova: omitir um roteiro rápido de checagem de ordens de matrizes ($(X'X)$ tem ordem $(k+1) \times (k+1)$ e $(X'Y)$ tem $(k+1) \times 1$).
- **Didática**: A derivação do estimador derivando a forma quadrática $e'e = (Y - X\beta)'(Y - X\beta)$ e igualando o gradiente a zero (Equações Normais $X'X\hat{\beta} = X'Y$) é apresentada de forma impecável.
- **Como eu explicaria**:
  - A Geometria Matricial da Regressão (A Sombra no Chão):
    - O vetor observado $Y$ mora em um espaço de $n$ dimensões.
    - As colunas da matriz $X$ formam um subespaço (um piso plano).
    - O estimador de Mínimos Quadrados é a projeção ortogonal de $Y$ sobre esse chão! O ponto do chão mais próximo de $Y$ é $\hat{Y} = HY = X\hat{\beta}$. O resíduo $e = Y - \hat{Y}$ é perpendicular ao chão; por isso, $X'e = 0$ (o produto escalar com qualquer coluna de $X$ é zero!).
  - A fórmula de ouro para provas de perito: $\hat{\beta} = (X'X)^{-1} X'Y$. Decore como: "Inversa de X-linha-X vezes X-linha-Y"!
  - Referências: Wooldridge (*Econometric Analysis*); Greene, W. H. (*Econometric Analysis*); Bussab & Morettin (Cap. 13).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Necessário expandir para 3 itens.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a condição de posto completo contra multicolinearidade perfeita, ampliar fixação para 3 itens e migrar para KaTeX).

### Análise de Variância (ANOVA) na Regressão Múltipla — `estatistica/analise-variancia-anova-regressao-multipla`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Decomposição de graus de liberdade da regressão com $k$ variáveis ($GL_{Reg} = k$, $GL_{Res} = n - k - 1$, $GL_{Tot} = n - 1$), Quadrados Médios ($QMReg = SQReg / k$ e $QMRes = SQRes / (n-k-1) = s^2$), a Estatística $F$ Global ($F_{calc} = \frac{QMReg}{QMRes} = \frac{R^2 / k}{(1-R^2)/(n-k-1)} \sim F_{k, n-k-1}$), e o teste da hipótese nula global de nulidade simultânea de todos os coeficientes angulares ($H_0: \beta_1 = \dots = \beta_k = 0$).
- **Lacunas**: Nenhuma lacuna expressiva. A ligação direta entre $R^2$ e a estatística $F$ da tabela ANOVA está perfeitamente equacionada.
- **Didática**: A tabela da ANOVA estruturada passo a passo permite ao aluno preencher lacunas de tabelas incompletas, que é o formato preferido da FGV e FCC em concursos de auditor e perito.
- **Como eu explicaria**:
  - O Teste Global da Regressão (O Teste do Técnico de Futebol):
    - Os testes $t$ individuais avaliam cada jogador isoladamente (o jogador $X_1$ é bom? o $X_2$ é bom?).
    - O Teste $F$ da ANOVA avalia o TIME INTEIRO junto! A hipótese nula diz: *"Todos os jogadores angulares são inúteis ($H_0: \beta_1 = \beta_2 = \dots = \beta_k = 0$)"*.
    - Se $F_{calc} > F_{crit}$ (p-valor baixo), REJEITA-SE $H_0$: pelo menos uma das variáveis explicativas ajuda de verdade a prever $Y$!
  - A Tabela de Palavras Cruzadas da ANOVA: Em provas, a banca apaga três números da tabela. Lembre-se sempre de que:
    1. A soma dos graus de liberdade fecha na linha total: $k + (n-k-1) = n-1$.
    2. A soma dos quadrados fecha na linha total: $SQReg + SQRes = SQT$.
    3. Quadrado Médio é sempre Soma de Quadrados dividida pelos seus Graus de Liberdade.
    4. Estatística $F$ é o Quociente dos dois Quadrados Médios: $F = QMReg / QMRes$.
  - Referências: Wooldridge (Cap. 4); Bussab & Morettin (Cap. 13); OpenStax Ch. 13.
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### O Problema da Especificação em Modelos de Regressão — `estatistica/problema-especificacao-modelos-regressao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. As duas anomalias fundamentais de especificação: 1) Omissão de variável relevante (subespecificação, que gera viés e inconsistência nos estimadores de MQO $\hat{\beta}$, a menos que a variável omitida seja ortogonal aos demais regressores); 2) Inclusão de variável irrelevante (superespecificação, que preserva a não tendenciosidade, mas inflaciona as variâncias dos estimadores, causando perda de eficiência estatística e multicolinearidade).
- **Lacunas**: Texto curto (1.474 palavras). Falta abordar a escolha de forma funcional inadequada (erro de forma linear quando a relação real é logarítmica ou quadrática, e o teste RESET de Ramsey para má especificação funcional).
- **Didática**: O contraste entre "pecar por omissão" (gera viés, erro mortal) e "pecar por excesso" (mantém não viesado, mas gera imprecisão) é pedagógico e marcante.
- **Como eu explicaria**:
  - A analogia do "Bolo sem Fermento vs Bolo com Confeito Demais":
    - **Omitir variável relevante (Subespecificação)**: é esquecer de colocar o fermento no bolo. O bolo desanda completamente! Seu estimador fica VIESADO (torto): ele atribui à variável incluída um efeito que pertencia à variável esquecida. Não há como salvar o modelo; a estimativa é falsa.
    - **Incluir variável irrelevante (Superespecificação)**: é colocar confeitos demais em cima do bolo. O bolo continua comestível e no ponto certo (os estimadores continuam NÃO VIESADOS), mas você gastou dinheiro e tempo à toa, deixando as fatias instáveis (as variâncias dos estimadores disparam).
  - Referências: Wooldridge (*Introductory Econometrics*, Cap. 3 e 9); Greene (Cap. 7).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Necessário expandir para 3 itens.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir menção ao teste RESET de Ramsey para forma funcional, ampliar fixação para 3 itens e converter para KaTeX).

### Conceitos Fundamentais e Somas de Quadrados da ANOVA — `estatistica/conceitos-fundamentais-somas-quadrados-anova`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 66)
- **Erros de conteúdo**: Nenhum. ANOVA de um fator (*One-Way ANOVA*), hipóteses $H_0: \mu_1 = \dots = \mu_k$ versus $H_1: \exists \mu_i \neq \mu_j$, pressupostos clássicos (independência, normalidade dos resíduos e homocedasticidade de variâncias entre grupos), e a partição da soma de quadrados total em Soma de Quadrados Entre Tratamentos ($SQEntre$) e Soma de Quadrados Dentro/Residual ($SQDentro$).
- **Lacunas**: Falta citar os testes de diagnóstico de homocedasticidade preliminares à ANOVA (Teste de Levene e Teste de Bartlett), exigidos para validar a premissa de variâncias iguais antes de rodar o teste F.
- **Didática**: A visualização gráfica da variação entre grupos (distância das médias de cada tratamento para a média geral) versus a variação interna de cada grupo (dispersão dos indivíduos em torno da média do seu próprio grupo) fundamenta a essência da ANOVA.
- **Como eu explicaria**:
  - A Intuição da ANOVA: "Por que comparamos Médias comparando Variâncias?":
    - Se queremos saber se 3 batalhões de bombeiros têm tempos médios de resposta diferentes, não basta olhar as médias das amostras.
    - Devemos comparar dois tipos de agitação:
      1. A variação ENTRE os batalhões (os quartéis estão operando em ritmos claramente distintos?).
      2. O ruído natural DENTRO de cada batalhão (o trânsito do dia a dia faz os tempos oscilarem internamente).
    - Se a variação ENTRE quartéis for muito maior do que o ruído normal DENTRO deles ($F = \frac{SQEntre / GL}{SQDentro / GL} > F_{crit}$), concluímos que as diferenças de médias NÃO foram obra do acaso: os batalhões realmente têm desempenhos diferentes!
  - Referências: Fisher, R. A. (*Statistical Methods for Research Workers*); OpenStax *Introductory Statistics* (Chapter 13: F Distribution and One-Way ANOVA); Bussab & Morettin (Cap. 14).
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões comentadas da banca TEC.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar menção aos testes de Bartlett e Levene para homocedasticidade e migrar para KaTeX).

### Graus de Liberdade, Estatística F e Comparações Múltiplas — `estatistica/graus-liberdade-estatistica-f-comparacoes-multiplas`
- Nota: 4 · Prioridade: ALTA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Graus de liberdade na ANOVA de um fator ($k-1$ para tratamentos, $n-k$ para resíduo, total $n-1$), Quadrados Médios, estatística $F = \frac{QMTrat}{QMRes} \sim F_{k-1, n-k}$, e a necessidade de testes de comparações múltiplas *post-hoc* (Tukey HSD, Bonferroni, Scheffé) para controlar a taxa de erro experimental por família (*Family-Wise Error Rate* - FWER).
- **Lacunas**:
  1. A inflação do Erro Tipo I por testes t repetidos: não demonstra a equação da taxa de erro global de $k$ testes independentes ao nível $\alpha$: $\alpha_{global} = 1 - (1-\alpha)^m$, onde $m = \binom{k}{2}$, que justifica taxativamente por que NÃO se pode fazer múltiplos testes t dois a dois em vez da ANOVA (para 5 grupos, $m = 10$ comparações e o risco de falso positivo dispara para $1 - (0,95)^{10} \approx 40\%$!).
  2. Tabela de Tukey HSD: falta detalhar a fórmula da Diferença Significativa Honesta de Tukey $DSH = q_{\alpha} \sqrt{\frac{QMRes}{r}}$.
- **Didática**: Excelente articulação entre o papel do teste F global (que apenas acusa "há diferença") e os testes post-hoc (que localizam "onde exatamente está a diferença").
- **Como eu explicaria**:
  - Por que não rodar vários Testes t em vez de ANOVA? (O Paradoxo da Loteria de Testes):
    - Se você comparar 5 viaturas duas a duas com nível de 5%, você precisará fazer $\binom{5}{2} = 10$ testes t separados.
    - Cada teste tem 5% de chance de cometer Erro Tipo I (acusar diferença falsa).
    - O risco cumulativo de você cometer pelo menos UM erro falso positivo salta para quase 40%! É como comprar 10 bilhetes de uma rifa de erro. A ANOVA protege o pesquisador: ela faz um único teste global consolidado no nível de 5%.
    - E se a ANOVA der significativa? Aí chamamos o teste *post-hoc* de Tukey ou a Correção de Bonferroni (que divide o alfa pelo número de comparações: $\alpha' = \alpha / m$) para investigar os pares sem inflacionar o erro global.
  - Referências: Tukey, J. W. (1949); OpenStax Ch. 13; Bussab & Morettin (Cap. 14).
- **Forma**: Sem KaTeX.
- **Fixação**: Apenas 2 questões! Necessário expandir para no mínimo 3.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a demonstração da taxa de erro global $\alpha_{global} = 1 - (1-\alpha)^m$, ampliar fixação e migrar para KaTeX).

### ANOVA da Regressão Linear e Coeficientes de Determinação — `estatistica/anova-regressao-linear-coeficientes-determinacao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. A tabela de ANOVA específica para a Regressão Linear Simples, equivalência estrita entre o teste $F$ da ANOVA da regressão simples com 1 grau de liberdade no numerador e o teste $t$ do coeficiente angular ao quadrado ($F_{1, n-2} = t_{n-2}^2$), e a relação algébrica direta $F = \frac{R^2 (n-2)}{1 - R^2}$.
- **Lacunas**: Falta ressaltar a sobreposição temática desta seção com `maxima-verossimilhanca-anova-coeficiente-determinacao` e `analise-variancia-anova-regressao-multipla`. O tema de ANOVA na regressão está fragmentado em três seções distintas, gerando repetição de conceitos de $SQT = SQReg + SQRes$ e $R^2$.
- **Didática**: A conexão matemática entre a reta de regressão e a tabela de análise de variância é sólida e ajuda o candidato a enxergar que regressão e ANOVA são manifestações de uma mesma estrutura matemática geral (o Modelo Linear Geral).
- **Como eu explicaria**:
  - O Elo Secreto da Estatística: $t^2 = F$ e $r^2 = R^2$:
    - Na regressão linear simples, fazer um teste t bilateral para a inclinação da reta ($H_0: \beta_1 = 0$) é rigorosamente A MESMA COISA que fazer o teste F da tabela de ANOVA!
    - Se você calcular o $t$ da inclinação e der $3,0$, o $F$ da ANOVA correspondente dará OBRIGATORIAMENTE $3,0^2 = 9,0$.
    - E o coeficiente de determinação $R^2$ é simplesmente o coeficiente de correlação de Pearson elevado ao quadrado ($R^2 = r^2$).
    - Memorizar essa trindade ($t^2 = F$, $r^2 = R^2$ e $F = \frac{R^2(n-2)}{1-R^2}$) resolve dezenas de questões de provas de alta complexidade sem fazer uma única multiplicação longa.
  - Referências: Wooldridge (Cap. 2 e 4); Bussab & Morettin (Cap. 13 e 14); OpenStax Ch. 12 & 13.
- **Forma**: Não adota KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (sintetizar sobreposições com as seções irmãs de regressão, destacar a equivalência $t^2 = F$ e migrar para KaTeX).

### Intervalos de confiança e significância individual na regressão — `estatistica/intervalos-confianca-regressao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. Erros padrões dos estimadores de MQO $EP(\hat{\beta}_1) = \frac{s}{\sqrt{S_{xx}}}$ e $EP(\hat{\beta}_0) = s \sqrt{\frac{1}{n} + \frac{\bar{x}^2}{S_{xx}}}$, teste t de significância individual de cada coeficiente ($T = \frac{\hat{\beta}_j - 0}{EP(\hat{\beta}_j)} \sim t_{n-2}$), intervalos de confiança bilaterais $\hat{\beta}_j \pm t_{\alpha/2, n-2} \cdot EP(\hat{\beta}_j)$, e a distinção entre intervalo de confiança para a resposta média $E[Y|X_0]$ e intervalo de predição para uma nova observação individual $Y_0$.
- **Lacunas**: Nenhuma lacuna expressiva. A abordagem contempla a hiper-superfície de confiança com formato de ampulheta (mais estreita na média $\bar{x}$ e abrindo nas extremidades).
- **Didática**: A distinção entre prever a MÉDIA de muitos indivíduos versus prever o valor de UM ÚNICO indivíduo específico (que embute o erro adicional da variância do distúrbio $+ s^2$) é exposta com admirável didática.
- **Como eu explicaria**:
  - A metáfora da "Média do Batalhão vs O Resgate de Amanhã":
    - Se você quer estimar o tempo médio de resposta de TODAS as ocorrências que acontecerem a 10 km do quartel no próximo ano $\to$ Intervalo de Confiança da Média ($E[Y|X_0]$). Como as oscilações individuais se cancelam na média, a incerteza é pequena (a ampulheta é estreita).
    - Se você quer prever quanto tempo vai demorar a ocorrência individual de AMANHÃ às 15h naquele mesmo local $\to$ Intervalo de Predição Individual ($Y_0$). Além da incerteza da reta, temos a sorte ou azar daquele evento específico (o pneu que pode furar, o sinal que pode fechar $\to + \sigma^2$). Por isso, o intervalo de predição individual é SEMPRE MUITO MAIS LARGO do que o da média!
  - O Teste t Individual: Para saber se uma variável explicativa $X$ realmente tem poder de previsão, divide-se o coeficiente pelo seu erro padrão ($t = b / EP(b)$). Se a estimativa for pelo menos o dobro do erro ($|t| > 2$), o efeito é estatisticamente significativo ao nível de 5%.
  - Referências: Wooldridge (Cap. 4 e 6); Bussab & Morettin (Cap. 13); OpenStax Ch. 12.
- **Forma**: Sem KaTeX. Notação em unicode e ascii.
- **Fixação**: 3 questões comentadas da banca TEC.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

## Entre seções
- **Visão sistêmica e integração curricular**: A trilha de Estatística do MentorIA cobre de ponta a ponta o programa de estatística descritiva, cálculo de probabilidades, variáveis aleatórias discretas e contínuas, inferência clássica e modelagem linear. O alinhamento conceitual com os editais do CFO BM e da PCPE é robusto.
- **Fragmentação da taxonomia de seções**: Identificou-se a pulverização excessiva de alguns conteúdos conexos em seções contíguas de escopo excessivamente estreito. Por exemplo, a ANOVA (Análise de Variância) está fatiada em 5 seções distintas espalhadas entre regressão simples, múltipla e experimentos de um fator (`maxima-verossimilhanca-anova-coeficiente-determinacao`, `analise-variancia-anova-regressao-multipla`, `conceitos-fundamentais-somas-quadrados-anova`, `graus-liberdade-estatistica-f-comparacoes-multiplas` e `anova-regressao-linear-coeficientes-determinacao`), o que gera redundâncias cíclicas na definição de somas de quadrados e graus de liberdade. Recomenda-se, em futura consolidação curricular, unificar a ANOVA em dois blocos coesos: ANOVA de Experimentos (Comparações de Médias) e ANOVA da Regressão Linear.
- **Colagens temáticas anômalas**: Conforme detalhado na auditoria, três seções resultaram de colagens forçadas de sobras de apostilas anteriores:
  1. `estatistica/probabilidade-geometrica-normas-amostragem`: amalgama probabilidade contínua, regras de traço e cabeçalho do IBGE e técnicas de amostragem.
  2. `estatistica/media-dados-classes-media-geometrica`: funde médias em histogramas com taxas geométricas compostas.
  3. `estatistica/tamanho-amostra-assimetria-curtose`: junta dimensionamento de amostras com coeficientes de momentos e curtose.
  Essas três seções requerem reestruturação editorial para que cada tópico preserve sua coerência e identidade pedagógica.
- **Ausência de Módulos de Estimação Intervalar Autônomos**: Há uma transição abrupta entre variáveis contínuas (Tema 3) e Testes de Hipóteses (Tema 4), sem uma seção dedicada exclusivamente à construção formal e interpretação frequencista de Intervalos de Confiança para a Média (com $\sigma$ conhecido e desconhecido) e para Proporções. O intervalo de confiança surge apenas de passagem dentro do teste de hipóteses bilateral. A inclusão ou explicitação de seções de Intervalos de Confiança enriqueceria profundamente a compreensão do candidato.
- **Padronização Tipográfica Emergencial**: A conversão de todo o acervo de Estatística de caracteres unicode soltos para KaTeX formal ($...$ e $$...$$) é a prioridade técnica número um de forma. As equações de somatórios duplos, frações complexas de distribuições amostrais e matrizes de regressão ganham clareza visual imensa quando renderizadas por KaTeX.

## Fontes consultadas
- **Bussab, Wilton de Oliveira; Morettin, Pedro Alberto**. *Estatística Básica*. 9. ed. São Paulo: Saraiva, 2017. (Obra de referência primária para notação, propriedades de esperança/variância e inferência clássica).
- **Magalhães, Marcos Nascimento; Lima, Antonio Carlos Pedroso de**. *Noções de Probabilidade e Estatística*. 7. ed. São Paulo: EDUSP, 2015. (Referência metodológica para distribuições de probabilidade e testes de hipóteses).
- **OpenStax**. *Introductory Statistics*. OpenStax CNX, Rice University, 2023. Disponível em: <https://openstax.org/details/books/introductory-statistics>. (Referência internacional aberta para intuição gráfica, problemas do mundo real e didática de separatrizes e boxplot).
- **Khan Academy**. *Estatística e Probabilidade*. Disponível em: <https://pt.khanacademy.org/math/statistics-probability>. (Referência pedagógica para analogias visuais, intuição de distribuições e notação de somatórios).
- **Morgado, Augusto César; Carvalho, João Bosco Pitombeira de; Aquino, Celso Pinto de; Pinto, Paulo Cezar**. *Análise Combinatória e Probabilidade*. Rio de Janeiro: SBM (Coleção do Professor de Matemática), 2006. (Obra fundamental para princípios multiplicativo/aditivo, soluções de equações inteiras e Lemas de Kaplansky).
- **Wooldridge, Jeffrey M.** *Introdução à Econometria: Uma Abordagem Moderna*. 6. ed. São Paulo: Cengage Learning, 2016. (Referência essencial para Mínimos Quadrados Ordinários, formulação matricial da regressão múltipla, ANOVA e problemas de especificação de modelos).
- **IBGE**. *Normas de Apresentação Tabular*. 3. ed. Rio de Janeiro: Centro de Documentação e Disseminação de Informações, 1993. (Padrão normativo oficial brasileiro para estrutura de tabelas, títulos e símbolos convencionais de células).
- **Crespo, Antônio Arnaldo**. *Estatística Fácil*. 19. ed. São Paulo: Saraiva, 2009. (Referência didática tradicional para fórmulas práticas de Czuber, King e separatrizes).
