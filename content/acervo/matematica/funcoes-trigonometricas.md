---
id: "matematica/funcoes-trigonometricas"
titulo: "Funções trigonométricas"
objetivo: "Analisar domínio, imagem, período e gráfico das funções seno, cosseno e tangente, de suas transformações e das funções inversas."
materias: ["matematica"]
base: [{"aula": "matematica/a17", "paginas": "128-152"}]
edital: ["geral:4.10"]
prerequisitos: ["matematica/ciclo-trigonometrico"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-14"
fontes: ["NIST Digital Library of Mathematical Functions, capítulo 4, seções 4.14 (Definitions and Periodicity) e 4.23 (Inverse Trigonometric Functions) — https://dlmf.nist.gov/4.14 e https://dlmf.nist.gov/4.23 — consultado em 2026-11-25", "OpenStax, Algebra and Trigonometry 2e, seções 8.1 (Graphs of the Sine and Cosine Functions) e 8.3 (Inverse Trigonometric Functions) — https://openstax.org/books/algebra-and-trigonometry-2e/pages/8-1-graphs-of-the-sine-and-cosine-functions — consultado em 2026-11-25"]
notas: ""
---
Uma **função trigonométrica** associa a cada número real x, tomado como arco em radianos, o valor de uma razão trigonométrica. Elas descrevem fenômenos que se repetem, como marés, ondas sonoras, corrente alternada e o movimento de uma roda. As provas pedem imagem, período, valores máximo e mínimo, leitura de gráficos e o valor de funções inversas.

> [!objetivos]
> - Reconhecer domínio, imagem, paridade, período e gráfico das funções básicas.
> - Determinar o efeito dos coeficientes sobre amplitude, período e deslocamentos.
> - Calcular frequência, valores máximo e mínimo.
> - Usar arco-seno, arco-cosseno e arco-tangente em seus intervalos.

## Periodicidade

Uma função f é **periódica** quando existe um número positivo p tal que f(x + p) = f(x) para todo x do domínio. O menor desses números é o **período**. No gráfico, o período é o tamanho do trecho que se repete sem fim.

A repetição vem do ciclo: somar uma volta ao arco leva ao mesmo ponto. Por isso, um fenômeno que oscila entre um máximo e um mínimo, em intervalos iguais, é um candidato natural a modelo trigonométrico. Funções do primeiro grau, quadráticas, exponenciais e logarítmicas não se repetem dessa forma.

Conhecido o período, basta estudar um trecho desse tamanho para saber tudo sobre a função. Se f tem período 8 e f(3) = 5, então f(11), f(19) e f(−5) também valem 5, porque diferem de 3 por múltiplos de 8. Para calcular f num número grande, divida-o pelo período e use o resto. Com período 8, f(83) = f(3), já que 83 = 10·8 + 3. Observe que qualquer múltiplo do período também repete os valores, mas só o menor positivo recebe o nome de período.

## Função seno

A função f(x) = sen x tem as seguintes características:

- domínio: todos os reais;
- imagem: o intervalo fechado [−1, 1];
- período: 2π;
- paridade: **ímpar**, pois sen (−x) = −sen x, com gráfico simétrico em relação à origem;
- zeros: x = kπ.

Na primeira volta, ela começa em 0, sobe até 1 em π/2, desce passando por 0 em π até −1 em 3π/2 e retorna a 0 em 2π. Cresce de 0 a π/2 e de 3π/2 a 2π; decresce entre π/2 e 3π/2.

Cinco pontos bastam para desenhar uma volta, tanto do seno quanto do cosseno. A tabela abaixo mostra os valores nas quatro partes iguais do período.

| x | 0 | π/2 | π | 3π/2 |
| --- | --- | --- | --- | --- |
| sen x | 0 | 1 | 0 | −1 |
| cos x | 1 | 0 | −1 | 0 |

Em 2π, os valores voltam aos de zero. Entre esses pontos, a curva é suave, sem bicos nem saltos. Como a imagem é limitada, o gráfico fica inteiro dentro da faixa horizontal entre −1 e 1. A curva do seno chama-se **senoide**.

O sinal acompanha o ciclo: o seno é positivo de 0 a π e negativo de π a 2π. Para comparar valores sem calculadora, use o trecho de crescimento. Como o seno cresce de 0 a π/2, vale sen 1 < sen 1,5.

```grafico Gráfico da função seno em duas voltas
{"tipo": "funcao", "titulo": "f(x) = sen x", "eixoX": "x (rad)", "eixoY": "f(x)", "dominio": [-6.2832, 6.2832],
 "funcoes": [{"expr": "sin(x)", "rotulo": "sen x"}], "pontos": [{"x": 1.5708, "y": 1, "rotulo": "máximo"}, {"x": 4.7124, "y": -1, "rotulo": "mínimo"}]}
```

## Função cosseno

A função f(x) = cos x tem domínio real, imagem [−1, 1] e período 2π. Ela é **par**, pois cos (−x) = cos x, e seu gráfico é simétrico em relação ao eixo vertical. Os zeros estão em π/2 + kπ.

Na primeira volta, parte de 1, desce até −1 em π e volta a 1 em 2π: decresce na primeira metade e cresce na segunda. O gráfico do cosseno é o do seno deslocado π/2 para a esquerda, porque cos x = sen (x + π/2).

Os máximos do cosseno ocorrem em x = 2kπ, e os mínimos, em x = π + 2kπ. Já o seno atinge o máximo em π/2 + 2kπ e o mínimo em 3π/2 + 2kπ. Esses pontos ajudam a decidir se um gráfico dado é de seno ou de cosseno: veja o valor em x = 0. Se a curva começa na linha média, é um seno; se começa num extremo, é um cosseno.

```grafico Seno e cosseno comparados na primeira volta
{"tipo": "funcao", "titulo": "sen x e cos x", "eixoX": "x (rad)", "eixoY": "y", "dominio": [0, 6.2832],
 "funcoes": [{"expr": "sin(x)", "rotulo": "sen x"}, {"expr": "cos(x)", "rotulo": "cos x"}]}
```

## Função tangente

Como tg x = sen x / cos x, a função tangente não existe quando o cosseno é zero.

- domínio: x diferente de π/2 + kπ;
- imagem: todos os reais, sem máximo nem mínimo;
- período: **π**;
- paridade: ímpar;
- zeros: x = kπ.

Nos pontos excluídos, o gráfico tem **assíntotas verticais**: retas das quais a curva se aproxima sem tocar. Entre duas assíntotas, a função é sempre crescente.

A tabela abaixo compara as três funções.

| Propriedade | sen x | cos x | tg x |
| --- | --- | --- | --- |
| Domínio | ℝ | ℝ | ℝ sem π/2 + kπ |
| Imagem | [−1, 1] | [−1, 1] | ℝ |
| Período | 2π | 2π | π |
| Paridade | ímpar | par | ímpar |
| Valor em 0 | 0 | 1 | 0 |

> [!pegadinha] Imagem e domínio trocados
> O intervalo [−1, 1] é a **imagem** do seno e do cosseno, e não o domínio. Ele é **fechado**: os valores −1 e 1 são atingidos. Já a tangente não é limitada.

## Transformações do gráfico

As provas trabalham com funções do tipo:

    f(x) = a · sen (bx + c) + d        ou        f(x) = a · cos (bx + c) + d

com a e b diferentes de zero. Cada coeficiente age de um modo.

```mermaid Efeito de cada coeficiente no gráfico
flowchart LR
  F[a·sen de bx mais c, mais d] --> A[a: amplitude]
  F --> B[b: período e frequência]
  F --> C[c: deslocamento horizontal]
  F --> D[d: deslocamento vertical]
```

### Amplitude

A **amplitude** é metade da distância entre o maior e o menor valor. No seno básico, é (1 − (−1))/2 = 1. Na forma geral, vale **|a|**. Se a é negativo, o gráfico é refletido em relação à linha média, mas a amplitude continua positiva.

> [!resolvido] Amplitude e imagem
> **Enunciado:** determine amplitude, máximo, mínimo e imagem de f(x) = −3·sen x + 2.
> **Raciocínio:** a amplitude é |−3| = 3. O máximo ocorre quando sen x = −1: 3 + 2 = 5. O mínimo, quando sen x = 1: −3 + 2 = −1.
> **Resposta:** amplitude 3, máximo 5, mínimo −1 e imagem [−1, 5].

### Período

O coeficiente b comprime ou estica o gráfico. Para seno e cosseno:

    p = 2π / |b|

Para a tangente, p = π / |b|. Quanto maior |b|, menor o período. A amplitude e o termo d não alteram o período.

Em g(x) = 4·cos (3x), b = 3 e o período é 2π/3. Em h(x) = tg (x/4), b = 1/4 e, por se tratar de tangente, o período é π / (1/4) = 4π.

```grafico Mesma amplitude com períodos diferentes
{"tipo": "funcao", "titulo": "2·cos x e 2·cos 2x", "eixoX": "x (rad)", "eixoY": "y", "dominio": [0, 6.2832],
 "funcoes": [{"expr": "2*cos(x)", "rotulo": "2·cos x"}, {"expr": "2*cos(2*x)", "rotulo": "2·cos 2x"}]}
```

### Deslocamento horizontal

Para ver o deslocamento, coloque b em evidência:

    bx + c = b · (x + c/b)

O gráfico se desloca |c/b| unidades: para a **direita** se c/b é negativo e para a **esquerda** se é positivo. O valor −c/b é chamado **defasagem**.

> [!resolvido] Deslocamento com argumento composto
> **Enunciado:** como se obtém o gráfico de f(x) = sen (3x − π/2) a partir de y = sen 3x?
> **Raciocínio:** 3x − π/2 = 3·(x − π/6). O número subtraído de x é π/6.
> **Resposta:** desloca-se π/6 unidades para a direita, e não π/2.

O erro comum é ler o deslocamento diretamente em c. Em sen (3x − π/2), quem não fatora o coeficiente 3 marca π/2.

Os deslocamentos são chamados de **translação**: o gráfico é transladado sem mudar de forma. Assim, cos (x + π/3) é o cosseno transladado π/3 para a esquerda.

### Deslocamento vertical

O termo d sobe o gráfico, se positivo, ou o desce, se negativo. Ele define a **linha média** y = d, em torno da qual a função oscila. Conhecidos o máximo M e o mínimo m:

    d = (M + m) / 2        |a| = (M − m) / 2

> [!resolvido] Montar a função a partir dos extremos
> **Enunciado:** o nível de um reservatório oscila como um cosseno entre 2 m e 8 m, com período de 12 h, e começa no máximo. Escreva a função do nível em t horas.
> **Raciocínio:** d = (8 + 2)/2 = 5 e a = (8 − 2)/2 = 3. De 12 = 2π/b vem b = π/6. Como começa no máximo, usa-se o cosseno sem defasagem.
> **Resposta:** n(t) = 5 + 3·cos (πt/6).

Nesse modelo, às 4 h, o nível é 5 + 3·cos (2π/3) = 5 − 1,5 = 3,5 m.

```grafico Nível do reservatório ao longo de 24 horas
{"tipo": "funcao", "titulo": "n(t) = 5 + 3·cos(πt/6)", "eixoX": "t (h)", "eixoY": "nível (m)", "dominio": [0, 24],
 "funcoes": [{"expr": "5 + 3*cos(pi*x/6)", "rotulo": "nível"}], "pontos": [{"x": 4, "y": 3.5, "rotulo": "4 h"}]}
```

## Leitura de gráficos

Para descobrir a lei de uma senoide desenhada, siga uma ordem fixa. Primeiro, ache o máximo e o mínimo e calcule d e o módulo de a. Depois, meça o período entre dois máximos consecutivos e obtenha b = 2π / p. Por fim, observe o ponto de partida para escolher seno ou cosseno e o sinal de a.

| Começo do gráfico em x = 0 | Forma indicada |
| --- | --- |
| linha média, subindo | d + a·sen bx, com a positivo |
| linha média, descendo | d + a·sen bx, com a negativo |
| máximo | d + a·cos bx, com a positivo |
| mínimo | d + a·cos bx, com a negativo |

> [!resolvido] Lei a partir de um gráfico
> **Enunciado:** um gráfico começa no ponto mínimo (0, 1), sobe até o máximo 7 e retorna ao mínimo em x = 4. Qual é a lei?
> **Raciocínio:** d = (7 + 1)/2 = 4 e o módulo de a é 3. O período é 4, logo b = 2π/4 = π/2. Começar no mínimo indica cosseno com a negativo.
> **Resposta:** f(x) = 4 − 3·cos (πx/2).

Confira sempre num segundo ponto. Em x = 2, metade do período, a lei dá 4 − 3·cos π = 7, que é o máximo esperado.

O valor absoluto também altera o período. Em y = |sen x|, os arcos que ficariam abaixo do eixo são refletidos para cima. A imagem passa a ser [0, 1] e o período cai para π. O mesmo ocorre com y = sen² x, igual a (1 − cos 2x)/2.

## Modelos periódicos

Um problema aplicado quase sempre traz a lei pronta e pede uma leitura. A variável independente costuma ser o tempo. Os termos têm significado concreto: d é o valor médio, o módulo de a é a oscilação em torno dele e o período é a duração de um ciclo.

São exemplos a altura da **maré**, a pressão de uma **onda** sonora, a tensão da rede elétrica e o volume de ar nos pulmões, que aumenta na inspiração e diminui na expiração.

> [!resolvido] Altura da maré
> **Enunciado:** a altura da maré num cais, em metros, é h(t) = 1,6 + 1,2·cos (πt/6), com t em horas. Determine os extremos, o intervalo entre duas marés altas e o primeiro instante em que h vale 1,0 m.
> **Raciocínio:** os extremos são 1,6 + 1,2 = 2,8 e 1,6 − 1,2 = 0,4. O período é 2π / (π/6) = 12. Para h = 1,0, cos (πt/6) = −1/2, e o menor arco é πt/6 = 2π/3.
> **Resposta:** máximo 2,8 m, mínimo 0,4 m, 12 horas entre marés altas e t = 4 h.

Numa roda que gira, a altura de um assento também segue uma senoide. Se o centro está a 14 m do solo, o raio é 12 m e uma volta dura 40 s, partindo do ponto mais baixo, a altura é 14 − 12·cos (πt/20). Em t = 20 s, o assento está no topo, a 26 m.

Atenção às unidades do argumento. O número dentro do seno ou do cosseno está em **radianos**, mesmo quando a variável é tempo. Substitua t, simplifique o múltiplo de π e só então consulte o ciclo.

## Frequência

A **frequência** F é o número de ciclos por unidade de tempo, o inverso do período:

    F = 1 / p = |b| / (2π)

Se o tempo está em segundos, a frequência sai em **hertz** (Hz), que equivale a 1/s. Uma oscilação de período 0,25 s tem frequência de 4 Hz. Ao contrário, dada a frequência, b = 2π·F: um sinal de 50 Hz e amplitude 10 pode ser escrito como s(t) = 10·sen (100πt).

> [!resolvido] Frequência a partir da lei
> **Enunciado:** uma sirene gera um sinal modelado por s(t) = 6·sen (880πt), com t em segundos. Determine período e frequência.
> **Raciocínio:** b = 880π, logo p = 2π / 880π = 1/440 s. A frequência é o inverso.
> **Resposta:** período de 1/440 s e frequência de 440 Hz.

## Valores máximos e mínimos

Sem restrição de domínio, seno e cosseno variam de −1 a 1. Para saber o maior e o menor valor que a função pode assumir, acompanhe como a razão varia. Em a·sen (bx + c) + d, os extremos são d + |a| e d − |a|. Basta substituir a razão por 1 ou −1.

Quando a razão aparece no **denominador**, a ordem se inverte. Em f(x) = 12 / (4 + cos x), o denominador vai de 3 a 5. O máximo é 12/3 = 4 e o mínimo, 12/5.

Numa expressão **quadrática**, chame a razão de y, com y entre −1 e 1, e estude a parábola nesse intervalo. Em E = 2·sen² x − 4·sen x + 5, a parábola 2y² − 4y + 5 tem vértice em y = 1. No intervalo, ela decresce: o mínimo é 3, em y = 1, e o máximo é 11, em y = −1.

Já a soma de seno e cosseno **de mesmo argumento** tem uma regra própria:

    a·sen u + b·cos u   varia de   −√(a² + b²)   até   √(a² + b²)

Os máximos das duas parcelas não ocorrem juntos, por isso não se somam. Em 8·sen x + 15·cos x, o máximo é √(64 + 225) = 17, e não 23.

> [!atencao] Domínio restrito
> Se o enunciado limita x, não presuma −1 e 1. Em [0, π/6], o seno varia apenas de 0 a 1/2.

## Funções trigonométricas inversas

Uma função só admite inversa quando é **injetora** (valores diferentes de x produzem resultados diferentes) e **sobrejetora** (todo o contradomínio é atingido). As funções trigonométricas repetem valores e, por isso, não são injetoras. Para inverter, o domínio é **restrito** a um trecho em que a função percorre cada valor uma única vez, e o contradomínio é a própria imagem.

Para o seno, o trecho escolhido vai de −π/2 a π/2, onde ele cresce de −1 a 1. Para o cosseno, vai de 0 a π, onde decresce de 1 a −1. Para a tangente, é o intervalo aberto entre −π/2 e π/2. As inversas respondem à pergunta: qual arco tem essa razão?

| Função | Domínio | Imagem |
| --- | --- | --- |
| arcsen x | [−1, 1] | [−π/2, π/2] |
| arccos x | [−1, 1] | [0, π] |
| arctg x | ℝ | (−π/2, π/2) |

Assim, **arcsen x = y** significa sen y = x, com y entre −π/2 e π/2. A notação sen⁻¹ x, usada em calculadoras, quer dizer arco-seno, e **não** 1/sen x. Também aparecem as grafias arcsin, arccos e arctan. Como cada inversa é injetiva, valores distintos de x dão arcos distintos.

O arco-seno e o arco-tangente são crescentes e ímpares. O arco-cosseno é decrescente e satisfaz arccos (−x) = π − arccos x. Os gráficos das inversas são reflexos, na reta y = x, dos trechos restritos das funções originais.

```grafico Arco-tangente e suas assíntotas horizontais
{"tipo": "linhas", "titulo": "y = arctg x", "eixoX": "x", "eixoY": "y (rad)",
 "series": [{"rotulo": "arctg x", "x": [-10, -5, -2, -1, -0.5, 0, 0.5, 1, 2, 5, 10], "y": [-1.4711, -1.3734, -1.1071, -0.7854, -0.4636, 0, 0.4636, 0.7854, 1.1071, 1.3734, 1.4711]}]}
```

> [!resolvido] Valores de arcos inversos
> **Enunciado:** calcule arcsen (−√2/2), arccos (−1/2) e arctg √3.
> **Raciocínio:** escolha o arco dentro da imagem. Para o primeiro, o seno negativo pede um arco entre −π/2 e 0. Para o segundo, o cosseno negativo pede um arco entre π/2 e π.
> **Resposta:** −π/4, 2π/3 e π/3.

> [!resolvido] Composição
> **Enunciado:** calcule tg (arccos (−3/5)).
> **Raciocínio:** seja y = arccos (−3/5). Então cos y = −3/5 e y está no segundo quadrante, onde sen y é positivo: sen y = 4/5.
> **Resposta:** tg y = −4/3.

Cuidado ao compor na outra ordem: arcsen (sen x) devolve x somente se x estiver em [−π/2, π/2]. Como sen (5π/6) = 1/2, temos arcsen (sen (5π/6)) = π/6.

## Mapa da seção

A tabela resume os parâmetros da forma geral.

| Elemento | Fórmula |
| --- | --- |
| Amplitude | módulo de a |
| Período do seno e do cosseno | 2π dividido pelo módulo de b |
| Período da tangente | π dividido pelo módulo de b |
| Frequência | inverso do período |
| Deslocamento horizontal | −c/b |
| Linha média | y = d |
| Imagem | de d − módulo de a até d + módulo de a |

### Para fixar

- Seno e cosseno têm imagem [−1, 1] e período 2π.
- A tangente tem imagem real, período π e assíntotas em π/2 + kπ.
- O cosseno é par; o seno e a tangente são ímpares.
- A amplitude é |a| e o período é 2π/|b|.
- Fatore b antes de ler o deslocamento horizontal.
- A frequência é o inverso do período, em hertz se o tempo for em segundos.
- O máximo de a·sen u + b·cos u é a raiz de a² + b².
- Arccos tem imagem de 0 a π; arcsen, de −π/2 a π/2.
