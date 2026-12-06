---
id: "estatistica/probabilidade-geometrica-normas-amostragem"
titulo: "Probabilidade geométrica, normas de apresentação de dados e amostragem"
objetivo: "Identificar o tipo de amostragem e distinguir estratos de conglomerados."
materias: ["estatistica"]
base: [{"complemento": "est-complementos-edital.md", "parte": "1. Probabilidade geométrica"}, {"complemento": "est-complementos-edital.md", "parte": "2. Normas para apresentação de dados (IBGE)"}, {"complemento": "est-complementos-edital.md", "parte": "3. Amostra aleatória: tipos de amostragem"}]
edital: ["geral:1.3", "geral:1.4", "geral:2.2", "pcpe:1", "pcpe:3.1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-41"
fontes: ["Complemento autoral do MentorIA est-complementos-edital (content/complements/est-complementos-edital.md) — material autoral do projeto — adaptado ao formato de capítulo, consultado em 2026-10-31", "IBGE, Normas de apresentação tabular, 3ª ed., 1993 — conforme registrado no complemento autoral, sem nova consulta nesta sessão"]
notas: "estatistica/c01/s01: Capítulo adaptado do complemento autoral do projeto. Os resultados de probabilidade geométrica foram refeitos em Python (encontro 7/16 e 11/36, x + y menor que 1/2 igual a 1/8, alvo 4% e 64%, agulha de Buffon 2/pi, amostras 120 e 1.000, alocações 60/40 e 50/150, tamanhos 385, 323 e 62). Os sinais convencionais e as regras de tabela seguem o complemento, que cita o IBGE (1993); o revisor deve conferir o texto original das normas."
costura: "nenhuma"
origem: [{"trecho": "estatistica/c01/s01", "partes": "todas"}]
blocos: [{"titulo": "Probabilidade geométrica", "trecho": "estatistica/c01/s01"}, {"titulo": "Normas de apresentação de dados", "trecho": "estatistica/c01/s01"}, {"titulo": "Amostragem", "trecho": "estatistica/c01/s01"}, {"titulo": "Juntando os três assuntos", "trecho": "estatistica/c01/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/c01/s01"}]
---
Três pontos do edital de Estatística costumam ficar fora do estudo comum e rendem questões curtas e certeiras. O primeiro é a **probabilidade geométrica**, em que o espaço amostral é contínuo e a chance é uma razão de comprimentos ou de áreas. O segundo são as **normas de apresentação de dados**, que a prova cobra quase como regras a decorar: elementos de uma tabela, sinais convencionais e diferença entre tabela e quadro. O terceiro são os **tipos de amostragem**, em que a banca descreve uma situação e pede o nome da técnica. Os dois últimos são de raciocínio e vocabulário; o primeiro exige uma conta curta.

> [!objetivos]
> - Calcular probabilidades geométricas em uma e em duas dimensões.
> - Resolver o problema do encontro com tempo de espera.
> - Reconhecer os elementos de uma tabela e os sinais convencionais do IBGE.
> - Identificar o tipo de amostragem e distinguir estratos de conglomerados.

## Probabilidade geométrica

Na probabilidade clássica, o espaço amostral é finito e os resultados são equiprováveis. Mas e se o espaço for **infinito e contínuo**, como um instante entre 12h e 13h ou um ponto em um alvo? Não dá para contar casos: a saída é **medir**. Se um ponto é escolhido **ao acaso** (isto é, com distribuição uniforme) em uma região Ω, a probabilidade de ele cair em uma região A contida em Ω é

    P(A) = medida(A) / medida(Ω)

A medida é o **comprimento** em uma dimensão, a **área** em duas e o **volume** em três.

| Aspecto | Clássica | Geométrica |
| --- | --- | --- |
| Espaço amostral | Finito | Infinito e contínuo |
| Como mede o evento | Conta casos | Mede comprimento, área ou volume |
| Condição | Resultados equiprováveis | Distribuição uniforme |
| Fórmula | n(A) / n(Ω) | medida(A) / medida(Ω) |

> [!pegadinha]
> Achar que probabilidade zero significa impossibilidade. Um ponto, ou um segmento dentro de uma figura plana, tem medida zero, logo probabilidade zero, mas o ponto sorteado é algum ponto, e portanto o evento pode ocorrer. A recíproca é que vale: evento impossível tem probabilidade zero. Em consequência, incluir ou não as fronteiras não altera o resultado: P(X ≤ 3) = P(X < 3).

### Uma dimensão

Um ponto é escolhido ao acaso no segmento de comprimento L. A probabilidade de cair em um trecho de comprimento ℓ é ℓ/L. É a **distribuição uniforme contínua** com outro nome.

> [!exemplo] Um ponto no segmento
> Um ponto é escolhido ao acaso em [0, 10]. A probabilidade de estar entre 3 e 7 é (7 − 3)/10 = 4/10 = 0,4.

### Duas dimensões: a razão de áreas

> [!resolvido] Alvo circular
> **Enunciado.** Um dardo atinge ao acaso um alvo circular de raio 10 cm. O círculo central tem raio 2 cm. Qual é a probabilidade de acertar o centro? E o anel entre os raios 6 cm e 10 cm?
>
> **Raciocínio.** A probabilidade é a razão entre a área favorável e a área do alvo.
>
> **Conta.** Área do alvo: π · 10² = 100π. Centro: π · 2² = 4π, e P = 4π/100π = 0,04. Anel: π · (10² − 6²) = 64π, e P = 64π/100π = 0,64.
>
> **Resposta.** A probabilidade é de 4% no centro e de 64% no anel. O π se cancela: em círculos concêntricos basta comparar os quadrados dos raios.

> [!bizu]
> A razão entre as áreas de figuras **semelhantes** é o quadrado da razão entre seus lados. Dobrar o raio do alvo **quadruplica** a área, e não a dobra. Esse atalho resolve boa parte das questões com círculos ou quadrados proporcionais.

### O problema do encontro

> [!resolvido] Encontro entre 12h e 13h
> **Enunciado.** Duas pessoas chegam a um local em instantes aleatórios entre 12h e 13h. Cada uma espera a outra no máximo 15 minutos. Qual é a probabilidade de se encontrarem?
>
> **Raciocínio.** Sejam x e y os instantes de chegada, em minutos. O espaço amostral é o quadrado [0, 60] × [0, 60], de área 3.600. Elas se encontram quando |x − y| ≤ 15. É mais fácil medir a região desfavorável, formada por dois triângulos retângulos de catetos 45.
>
> **Conta.** Cada triângulo tem área 45 · 45/2 = 1.012,5, e os dois somam 2.025. A área favorável é 3.600 − 2.025 = 1.575. Então P = 1.575/3.600 = 7/16 = 0,4375. Pelo atalho, 1 − (45/60)² = 1 − 9/16 = 7/16.
>
> **Resposta.** A probabilidade é de 7/16, ou 43,75%. Se esperassem 10 minutos, seria 1 − (50/60)² = 11/36, cerca de 30,6%.

O roteiro geral é: definir as variáveis e seus intervalos, desenhar o espaço amostral (segmento, quadrado ou cubo), escrever a condição do evento como desigualdade, desenhar a região favorável e calcular área (ou comprimento) favorável sobre o total, usando o complementar quando for mais simples.

### Mais modelos

> [!exemplo] Soma menor que 1/2
> Dois números x e y são escolhidos ao acaso em [0, 1]. Para x + y ≤ 1/2, a região é um triângulo retângulo de catetos 1/2, com área 1/8, dentro de um quadrado de área 1. A probabilidade é 1/8 = 0,125.

> [!exemplo] Vara quebrada e agulha de Buffon
> Quebrando uma vara em dois pontos ao acaso, a probabilidade de os três pedaços formarem um triângulo é 1/4. Na agulha de Buffon, uma agulha de comprimento L, menor ou igual à distância d entre retas paralelas, toca uma reta com probabilidade 2L/(π · d); para L = d, é 2/π, cerca de 0,637, resultado que permite estimar o valor de π por repetição.

Por fim, a expressão "ao acaso" pode ser ambígua: no paradoxo de Bertrand, escolher uma corda ao acaso num círculo gera probabilidades diferentes conforme o modo de sorteio. Em prova, o enunciado sempre diz qual variável é uniforme.

## Normas de apresentação de dados

A prova usa as normas de apresentação tabular do IBGE (3ª edição, 1993). Uma **tabela** traz dados numéricos e tem laterais abertas; um **quadro** traz informação textual e é fechado nas laterais.

### Elementos de uma tabela

| Elemento | Função |
| --- | --- |
| Título | Fica acima; responde o quê, onde e quando |
| Cabeçalho | Parte superior; especifica o conteúdo de cada coluna |
| Coluna indicadora | Primeira coluna; especifica o conteúdo das linhas |
| Corpo | Conjunto de linhas e colunas com os dados |
| Casa (ou célula) | Cruzamento de linha e coluna; nunca fica em branco |
| Fonte | Obrigatória, no rodapé, indica quem forneceu os dados |
| Notas e chamadas | A nota geral vale para toda a tabela; a chamada (algarismo entre parênteses, colchetes ou expoente) pode ficar em qualquer espaço da tabela e remete o elemento a uma nota específica |

As regras de construção que mais caem são: a tabela é **fechada em cima e embaixo** por traços horizontais e **aberta nas laterais**; os traços verticais entre as colunas do corpo são facultativos; o cabeçalho se separa do corpo por traço horizontal; se a tabela ocupa mais de uma página, indica-se "Continua" e, ao final, "Conclusão"; e a unidade de medida deve constar no cabeçalho ou na coluna indicadora.

> [!bizu]
> Para decorar os sinais, associe o **traço** a "nada": o fenômeno não ocorreu, é zero verdadeiro. As **reticências** (três pontos) lembram "ainda a ser informado": o dado existe, mas não está disponível. O **x** lembra um "xis" sobre a informação, que a esconde por sigilo. O **zero** com casas decimais indica um valor pequeno arredondado para zero.

### Sinais convencionais

| Sinal | Significado |
| --- | --- |
| Traço | Dado igual a zero que não resulta de arredondamento |
| Três pontos | Dado numérico não disponível |
| Dois pontos | Não se aplica dado numérico |
| 0, 0,0 ou 0,00 | Zero resultante de arredondamento de valor positivo |
| -0, -0,0 ou -0,00 | Zero resultante de arredondamento de valor negativo |
| x | Dado omitido para evitar a individualização da informação |

> [!pegadinha]
> Tomar o traço por "dado desconhecido". O traço é **zero verdadeiro**, isto é, o fenômeno não ocorreu. Dado desconhecido é o de **três pontos**. O **x** protege o sigilo (por exemplo, quando só há uma empresa no setor), e não indica valor ignorado. Célula em branco é proibida, e tabelas não têm bordas laterais, enquanto os quadros têm.

### Cuidados com gráficos e estatística descritiva

As mesmas ideias de clareza valem para os gráficos, que a prova também cobra no tema de estatística descritiva e análise exploratória de dados. Todo gráfico deve ter título que diga o quê, onde e quando, indicação da fonte, rótulos nos eixos com a unidade de medida e legenda quando há mais de uma série. O gráfico de **barras** compara categorias, o de **linhas** mostra evolução no tempo, o de **setores** (pizza) mostra partes de um todo que soma 100%, e o **histograma** mostra a distribuição de uma variável contínua em classes. Um vício comum é a escala **truncada**, em que o eixo vertical não começa em zero e exagera pequenas diferenças entre as barras; outro é usar setores quando as partes não formam um todo. Ao analisar dados, convém sempre acompanhar as medidas de posição (média, mediana), de dispersão (variância, desvio padrão) e de forma (assimetria e curtose) com a representação gráfica adequada.

## Amostragem

**População** é o conjunto de todos os elementos de interesse (tamanho N), e **censo** é a investigação de todos eles. **Amostra** é um subconjunto (tamanho n). **Parâmetro** é a medida da população; **estimativa** é a medida calculada na amostra. O **cadastro** é a lista de onde a amostra é retirada. O **erro amostral** diminui quando n aumenta e só pode ser medido em amostras probabilísticas; o **viés**, que nasce de falha no plano, não diminui com o aumento de n.

Uma amostra é **aleatória** (probabilística) quando cada elemento tem probabilidade conhecida e positiva de ser escolhido, definida antes do sorteio.

| Técnica | Como funciona | Observação |
| --- | --- | --- |
| Aleatória simples | Todos têm a mesma chance, com ou sem reposição | Sem reposição: C(N, n) amostras |
| Sistemática | Intervalo k = N/n e partida sorteada | Risco de periodicidade |
| Estratificada | Sorteia em todos os estratos | Alocação uniforme, proporcional ou ótima |
| Conglomerados | Sorteia alguns grupos e observa tudo ou parte | Barata, mas menos precisa |

> [!exemplo] Aleatória simples e sistemática
> Da população de 10 servidores, sorteiam-se 3 sem reposição: C(10, 3) = 120 amostras possíveis. Com reposição e ordem, 10³ = 1.000. Na sistemática, com N = 1.000 e n = 50, k = 20; se o ponto de partida sorteado for 7, a amostra é 7, 27, 47 e assim por diante, até 987.

A amostragem aleatória simples é indicada quando a população é **homogênea** e o cadastro é completo. Sua grande vantagem é a clareza: todos os elementos e todas as amostras de tamanho n têm a mesma chance. A **sistemática** é mais simples de executar e espalha bem a amostra pela lista, mas tem um risco: se a lista tiver uma **periodicidade** coincidente com o intervalo k, a amostra fica enviesada. Só é considerada aleatória se o ponto de partida for sorteado.

> [!atencao] Periodicidade na sistemática
> Imagine uma lista de plantões em que, a cada 7 nomes, a pessoa sempre está de folga no domingo. Com k = 7, a amostra pegaria sempre a mesma posição da semana e geraria um viés. Antes de aplicar a técnica, convém verificar se a lista tem ciclos regulares e, se tiver, escolher outro k ou embaralhar a lista.

### Estratificada e conglomerados

Na amostragem **estratificada**, os estratos são homogêneos por dentro e diferentes entre si, e sorteia-se dentro de todos. Na alocação **proporcional**, nₕ = n · Nₕ/N; na **ótima de Neyman**, nₕ é proporcional a Nₕ · σₕ.

> [!resolvido] Alocação proporcional e de Neyman
> **Enunciado.** Um efetivo de 1.000 pessoas tem 600 técnicos e 400 analistas, e a amostra é de 100. Em outra população, dois estratos de 500 elementos têm desvios padrão 10 e 30, e a amostra é de 200. Calcule as alocações.
>
> **Raciocínio.** A primeira é proporcional ao tamanho; a segunda, de Neyman, pesa também o desvio padrão.
>
> **Conta.** Proporcional: praças, 100 · 600/1.000 = 60; oficiais, 40. Neyman: pesos 500 · 10 = 5.000 e 500 · 30 = 15.000, com soma 20.000; o primeiro estrato recebe 25% de 200, isto é, 50, e o segundo, 150.
>
> **Resposta.** Proporcional: 60 e 40. Neyman: 50 e 150.

Na amostragem por **conglomerados**, os grupos são heterogêneos por dentro e parecidos entre si (quarteirões, escolas, escritórios). Se todos os moradores dos conglomerados sorteados são entrevistados, há um estágio; se se sorteia parte deles, dois estágios.

> [!bizu]
> Para não confundir: no **estrato**, **todos** os grupos participam e o sorteio é **dentro** deles; no **conglomerado**, **alguns** grupos são sorteados e, dentro deles, toma-se **tudo** (ou parte). Estratos buscam precisão; conglomerados, economia.

> [!exemplo] Conglomerados em um estágio
> Para pesquisar a satisfação dos moradores de uma cidade, sorteiam-se 8 quarteirões e entrevistam-se todos os moradores deles. É amostragem por conglomerados em um estágio. Se, em cada quarteirão sorteado, só uma parte dos moradores fosse sorteada, seriam dois estágios. A vantagem é o custo menor quando não há lista de indivíduos; a desvantagem é que costuma ser menos precisa que a aleatória simples de mesmo tamanho.

### Amostragem não probabilística

Nestas técnicas a escolha não é sorteada, e por isso não se calcula o erro amostral nem se generaliza com segurança: **conveniência** (quem está mais à mão), **intencional** (o pesquisador escolhe), **por cotas** (parece estratificada, mas a escolha dentro da cota é do entrevistador), **bola de neve** (um participante indica o seguinte) e **voluntária** (responde quem quer, o que gera viés de autosseleção).

> [!atencao] Aumentar a amostra corrige tudo?
> Aumentar n reduz o erro amostral, mas **não corrige o viés**. Uma enquete voluntária de internet com um milhão de respostas continua enviesada, porque o problema está na forma de seleção.

> [!pegadinha]
> Tratar a amostragem **por cotas** como se fosse estratificada. As duas definem grupos (sexo, idade), mas na estratificada o sorteio dentro de cada estrato é aleatório, e na de cotas a escolha dentro da cota é do entrevistador. Por isso só a estratificada permite calcular o erro amostral.

A distinção entre os dois tipos de erro merece repetição. O **erro amostral** é inevitável, porque se observa só parte da população, e se mede por fórmulas, como a margem de erro de uma pesquisa eleitoral. O **viés** é um erro sistemático, que desloca todos os resultados no mesmo sentido, e decorre de falhas como um cadastro incompleto, perguntas induzidas ou não resposta concentrada em um grupo. Um plano bem feito reduz os dois: sorteia com cadastro completo, escolhe n suficiente e tenta recuperar os que não responderam.

### Quantas pessoas pesquisar

Para estimar uma proporção com 95% de confiança (z = 1,96), no pior caso (p = 0,5), com erro máximo E: n₀ = z² · p · (1 − p)/E². Com E = 0,05, n₀ = 384,16, arredondado **para cima**, 385. Com população finita de 2.000, n = 384,16/(1 + 383,16/2.000) ≈ 322,4, isto é, 323. Para estimar uma média, n = (z · σ/E)²: com σ = 12 e E = 3, n = 7,84² ≈ 61,5, logo 62.

## Juntando os três assuntos

Os três temas desta seção se encontram em situações reais. Uma pesquisa de opinião, por exemplo, sorteia uma amostra por conglomerados (bairros), apresenta os resultados em tabelas com título, fonte e sinais convencionais, e, quando precisa estimar a chance de um fenômeno contínuo, recorre à razão entre medidas. Na prova, não é raro ver uma mesma questão misturar dois deles: pede-se o nome da técnica de amostragem e, em seguida, a leitura de uma tabela da própria pesquisa. Convém, por isso, treinar a leitura atenta dos enunciados, identificando o **substantivo-chave** (alvo, encontro, tabela, quarteirão, cota) que revela o assunto, antes de partir para a conta ou para a regra.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Geométrica:** encontro com espera, razão de áreas em alvos e figuras semelhantes.
- **Tabelas:** erros em uma tabela apresentada, como lateral fechada, falta de fonte, célula vazia ou sinal trocado.
- **Sinais:** diferença entre traço, três pontos e x.
- **Amostragem:** descrever uma situação e pedir o nome da técnica, em especial estratos versus conglomerados.
- **Erro e viés:** o que aumentar n corrige e o que não corrige.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Probabilidade geométrica | medida(A) / medida(Ω) | Probabilidade zero não é impossibilidade |
| Encontro | 1 − ((T − t)/T)² | T é o intervalo e t, a espera |
| Tabela | Aberta nas laterais, com título e fonte | Casa nunca em branco |
| Traço | Zero verdadeiro | Não é dado desconhecido |
| Estratificada | Sorteio dentro de todos os estratos | Homogêneos por dentro |
| Conglomerados | Sorteio de alguns grupos | Heterogêneos por dentro |
| Não probabilística | Sem sorteio | Não mede o erro amostral |

### Para fixar

- Na probabilidade geométrica, P(A) é a razão entre as medidas de A e do espaço amostral.
- Em uma dimensão, a probabilidade geométrica é a uniforme contínua.
- Probabilidade zero em espaço contínuo não implica evento impossível.
- No encontro com espera t em um intervalo T, P = 1 − ((T − t)/T)².
- A tabela é aberta nas laterais, tem título e fonte, e não tem célula em branco.
- O traço é zero verdadeiro; três pontos, dado indisponível; x, dado omitido por sigilo.
- Estratos são homogêneos por dentro e sorteiam-se em todos; conglomerados são heterogêneos e sorteiam-se alguns.
- Aumentar n reduz o erro amostral, mas não corrige o viés.
