---
id: "matematica/funcao-afim"
titulo: "Função afim: definição, gráfico e coeficientes"
objetivo: "Determinar e interpretar os coeficientes de uma função afim, obter sua lei a partir de dados e construir a reta que a representa."
materias: ["matematica"]
base: [{"aula": "matematica/a10", "paginas": "3-31"}]
edital: ["geral:4.2", "geral:4.4", "geral:5.2", "pcpe:6"]
prerequisitos: ["matematica/funcoes-conceitos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 4 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
A função afim descreve grandezas que variam a uma taxa constante. É o caso da conta com uma taxa fixa mais um valor por unidade, do reservatório que esvazia no mesmo ritmo e do salário com parte fixa e comissão.

É um dos assuntos mais pedidos em provas. As questões cobram os dois coeficientes, a leitura da reta, a montagem da lei a partir de dois dados e os problemas de aplicação. Relembre apenas que uma função associa a cada x do domínio um único valor f(x).

> [!objetivos]
> - Reconhecer a função afim e identificar o coeficiente angular e o coeficiente linear.
> - Calcular a taxa de variação a partir de dois pontos ou de uma tabela.
> - Determinar a lei da função e construir o gráfico a partir de poucos dados.
> - Relacionar retas paralelas, perpendiculares e concorrentes aos coeficientes.

## Definição, domínio e imagem

Chama-se **função afim**, ou função polinomial do 1º grau, toda função f: ℝ → ℝ dada por

    f(x) = a·x + b,   com a e b reais e a ≠ 0

A variável x tem expoente 1, e por isso o grau é 1. Alguns livros chamam de afim também o caso a = 0, em que a função se torna constante, mas então ela deixa de ser do 1º grau. Em provas, quando se fala em função do 1º grau, supõe-se a ≠ 0.

Os números a e b recebem nomes:

- **a** é o **coeficiente angular**, o número que multiplica x;
- **b** é o **coeficiente linear**, o termo independente.

A ordem em que a expressão aparece não muda os papéis. Em y = 12 − 5x, temos a = −5 e b = 12. Em C(n) = 3n/4, a variável se chama n, a = 3/4 e b = 0. As letras mudam, mas a estrutura continua.

| Função | a | b | É do 1º grau? |
| --- | --- | --- | --- |
| f(x) = 4x + 9 | 4 | 9 | Sim |
| g(x) = −x | −1 | 0 | Sim |
| h(t) = 6 − t/2 | −1/2 | 6 | Sim |
| p(x) = x² + 1 | — | 1 | Não, o grau é 2 |
| q(x) = 8 | 0 | 8 | Não, é constante |

Quando a lei vem na forma geral, como 3x + 2y − 8 = 0, isolamos y: 2y = −3x + 8 e y = −1,5x + 4. Agora lemos a = −1,5 e b = 4.

O **domínio** de uma função afim, sem restrição de contexto, é ℝ. A **imagem** também é ℝ, pois qualquer número y é atingido: basta resolver ax + b = y, que dá x = (y − b)/a, possível porque a ≠ 0. Segue que a função afim é bijetora de ℝ em ℝ. Num problema real, o contexto pode restringir os dois conjuntos, como ocorre com quantidades de pessoas ou intervalos de tempo.

> [!resolvido] Calculando valores e antecedentes
> Dada f(x) = 5x − 12, calcule f(4) e o valor de x para o qual f(x) = 33.
> f(4) = 5 · 4 − 12 = 20 − 12 = 8.
> Para f(x) = 33: 5x − 12 = 33, então 5x = 45 e x = 9.
> Resposta: f(4) = 8 e x = 9.

### Quando o ponto pertence à reta

Um ponto (p, q) está no gráfico de f exatamente quando f(p) = q. Para testar, substitua a abscissa e compare o resultado com a ordenada. Em f(x) = 5x − 12, o ponto (6, 18) pertence à reta, porque 5 · 6 − 12 = 18. O ponto (2, 1) não pertence, porque f(2) = −2.

Algumas questões pedem um elemento do domínio cuja imagem tenha certa propriedade, como ser número natural ou par. Em g(x) = (x + 5)/3, testam-se as alternativas: x = 4 dá 3, natural; x = 6 dá 11/3, que não é inteiro. Basta que a divisão não seja exata para descartar a opção, sem terminar a conta.

### Domínio restrito e imagem

Quando o domínio é um intervalo, a imagem também é um intervalo, determinado pelos valores nas pontas. Para f(x) = −2x + 10 com 1 ≤ x ≤ 4, temos f(1) = 8 e f(4) = 2. Como a função decresce, a imagem é [2, 8]. Se o domínio for o conjunto {0, 1, 2}, a imagem é o conjunto {10, 8, 6}, formado só por esses três valores.

## Coeficiente angular e taxa de variação

O coeficiente angular mede **quanto f(x) muda quando x aumenta uma unidade**. É a **taxa de variação** da função, igual em qualquer ponto. Para dois valores diferentes x₁ e x₂:

    a = (y₂ − y₁)/(x₂ − x₁) = Δy/Δx

O símbolo Δ (delta) indica variação, valor final menos valor inicial. A ordem deve ser a mesma no numerador e no denominador.

A figura abaixo mostra a "escada" formada por Δx e Δy na reta y = 2x + 1, que passa por (1, 3) e (4, 9) e corta o eixo y em 1 (figura em escala: cada unidade de y ocupa um terço da de x).

```svg Variação horizontal e vertical entre dois pontos da reta
<svg viewBox="0 0 600 360" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="600" height="360" fill="#ffffff"/>
<line x1="60" y1="320" x2="560" y2="320" stroke="#0e1b2e" stroke-width="2"/>
<line x1="80" y1="340" x2="80" y2="20" stroke="#0e1b2e" stroke-width="2"/>
<line x1="80" y1="294" x2="480" y2="34" stroke="#2563eb" stroke-width="3"/>
<line x1="160" y1="242" x2="400" y2="242" stroke="#d9640f" stroke-width="3" stroke-dasharray="7 5"/>
<line x1="400" y1="242" x2="400" y2="86" stroke="#059669" stroke-width="3" stroke-dasharray="7 5"/>
<circle cx="80" cy="294" r="5" fill="#2563eb"/>
<circle cx="160" cy="242" r="6" fill="#d4301f"/>
<circle cx="400" cy="86" r="6" fill="#d4301f"/>
<text x="72" y="299" text-anchor="end" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">1</text>
<text x="66" y="338" text-anchor="end" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">0</text>
<text x="148" y="228" text-anchor="end" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">(1, 3)</text>
<text x="388" y="72" text-anchor="end" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">(4, 9)</text>
<text x="280" y="264" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d9640f">Δx = 4 − 1 = 3</text>
<text x="414" y="170" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#059669">Δy = 9 − 3 = 6</text>
<text x="548" y="342" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">x</text>
<text x="92" y="32" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">y</text>
</svg>
```

Da figura, a = 6/3 = 2: cada unidade a mais em x soma 2 unidades em y.

O sinal de a indica o comportamento da função:

- se **a > 0**, a função é **crescente** e a reta sobe da esquerda para a direita;
- se **a < 0**, a função é **decrescente** e a reta desce;
- o valor absoluto de a indica a inclinação: quanto maior, mais íngreme a reta.

Geometricamente, a é a tangente do ângulo α que a reta forma com o sentido positivo do eixo x: a = tg α. Para α agudo, a é positivo. Para α obtuso, a é negativo. Uma reta com α = 45° tem a = 1.

> [!resolvido] Taxa de variação em uma situação real
> O número de atendimentos mensais de uma unidade foi 320 no mês 2 e 470 no mês 7, com crescimento linear. Qual é a taxa de variação e quantos atendimentos se esperam no mês 10?
> A taxa é a = (470 − 320)/(7 − 2) = 150/5 = 30 atendimentos por mês.
> Do mês 7 ao mês 10 passam 3 meses, e o aumento é 3 · 30 = 90.
> O valor esperado é 470 + 90 = 560.
> Resposta: 30 por mês e 560 atendimentos no mês 10.

> [!pegadinha] Δy sobre Δx, nunca o contrário
> Muitos candidatos calculam Δx/Δy. A taxa de variação é sempre "variação da saída dividida pela variação da entrada". Em (2, 5) e (4, 13), a = 8/2 = 4, e não 1/4.

Em tabelas, a função é afim quando acréscimos iguais em x produzem acréscimos iguais em y. Se x vale 1, 3, 5 e 7 e y vale 4, 10, 16 e 22, as diferenças são 2 e 6, constantes, e a = 3. Se as diferenças de y mudassem, a relação não seria afim.

## Coeficiente linear e cortes nos eixos

O coeficiente linear b é o valor da função em x = 0:

    f(0) = a · 0 + b = b

Portanto, a reta corta o **eixo y** no ponto (0, b). Em um modelo, b costuma ser a quantidade inicial ou o custo fixo. Já o corte com o **eixo x** ocorre onde f(x) = 0, isto é, em x = −b/a. Esse valor é o **zero** (ou raiz) da função.

```grafico Retas com mesmo coeficiente linear e inclinações diferentes
{"tipo": "funcao", "titulo": "Todas cortam o eixo y em (0, 2)", "eixoX": "x", "eixoY": "y", "dominio": [-3, 3], "funcoes": [{"expr": "2*x + 2", "rotulo": "a = 2"}, {"expr": "0.5*x + 2", "rotulo": "a = 0,5"}, {"expr": "-x + 2", "rotulo": "a = −1"}], "pontos": [{"x": 0, "y": 2, "rotulo": "b = 2"}]}
```

No gráfico, as três retas compartilham b = 2 e diferem apenas em a. Se mantivéssemos a e variássemos b, as retas seriam paralelas e deslocadas na vertical.

> [!bizu] Quem faz o quê
> a inclina a reta; b diz onde ela atravessa o eixo y.

A relação entre b e o sinal é útil em gráficos: b > 0 corta acima da origem, b < 0 corta abaixo e b = 0 faz a reta passar pela origem.

## Construção do gráfico e determinação da lei

O gráfico de uma função afim é sempre uma **reta** não vertical. Como dois pontos distintos determinam uma reta, bastam dois pontos para desenhá-la. Os mais cômodos são os cortes: (0, b) e (−b/a, 0).

Uma reta vertical, como x = 3, não é gráfico de função de x, porque associa a um único x infinitos valores de y. Por isso ela não tem coeficiente angular definido.

### Lei a partir de um ponto e da inclinação

Se conhecemos a e um ponto (x₀, y₀), usamos:

    y − y₀ = a · (x − x₀)

Por exemplo, com a = −3 e ponto (2, 5): y − 5 = −3(x − 2), logo y = −3x + 11.

### Lei a partir de dois pontos

> [!resolvido] Dois pontos e a lei completa
> Encontre a função afim cujo gráfico passa por A(−1, 8) e B(3, −4).
> O coeficiente angular é a = (−4 − 8)/(3 − (−1)) = −12/4 = −3.
> Substituindo A: 8 = −3 · (−1) + b, então 8 = 3 + b e b = 5.
> Conferência com B: −3 · 3 + 5 = −4.
> Resposta: f(x) = −3x + 5.

O mesmo resultado sai de um sistema com duas equações: −a + b = 8 e 3a + b = −4. Subtraindo a primeira da segunda, 4a = −12, e a = −3.

### Lei a partir de um gráfico

Leia no gráfico o ponto em que a reta corta o eixo y: ele dá b. Escolha outro ponto de coordenadas inteiras e calcule a pela variação. Confira o sinal: uma reta que desce tem a negativo.

> [!resolvido] Valor desconhecido de um coeficiente
> Em f(x) = ax + 7, sabe-se que f(4) = 31. Qual é o valor de a² − 1?
> Substituindo: 4a + 7 = 31, logo 4a = 24 e a = 6.
> A pergunta pede a² − 1 = 36 − 1 = 35.
> Resposta: 35.

> [!atencao] Releia a pergunta
> A resposta costuma não ser a ou b isoladamente. Pedem a soma a + b, o valor de f em outro ponto ou uma potência. As alternativas incluem o valor intermediário como distrator.

## Posições relativas de duas retas

Considere r: y = a₁x + b₁ e s: y = a₂x + b₂. Os coeficientes dizem como elas se posicionam.

| Condição | Posição | Pontos em comum |
| --- | --- | --- |
| a₁ ≠ a₂ | Concorrentes | Um |
| a₁ = a₂ e b₁ ≠ b₂ | Paralelas distintas | Nenhum |
| a₁ = a₂ e b₁ = b₂ | Coincidentes | Infinitos |
| a₁ · a₂ = −1 | Perpendiculares | Um, formando 90° |

Para achar o ponto de encontro de duas retas concorrentes, igualamos as leis. Para y = 2x + 1 e y = −x + 10: 2x + 1 = −x + 10, então 3x = 9, x = 3 e y = 7. O ponto de encontro é (3, 7).

> [!resolvido] Reta perpendicular
> Escreva a reta perpendicular a y = 4x − 3 que passa por (8, 1).
> A inclinação deve satisfazer 4 · m = −1, logo m = −1/4.
> Usando o ponto: y − 1 = −(1/4)(x − 8), ou y = −x/4 + 3.
> Resposta: y = −x/4 + 3.

## Problemas de aplicação

Em modelos com taxa constante, escreva primeiro quem é a entrada e quem é a saída. A parte que não depende da entrada é b, e o valor por unidade é a.

> [!resolvido] Escolha entre dois planos
> Um serviço de lavagem de uniformes oferece o plano A, com R$ 180 fixos e R$ 3 por peça, e o plano B, com R$ 60 fixos e R$ 5 por peça. A partir de quantas peças o plano A é mais barato?
> As leis são A(n) = 180 + 3n e B(n) = 60 + 5n.
> Queremos 180 + 3n < 60 + 5n, isto é, 120 < 2n, logo n > 60.
> Com 60 peças os dois custam R$ 360. A partir de 61, A é mais barato.
> Resposta: com mais de 60 peças.

Modelos lineares também descrevem séries históricas. Se um indicador passa de 1200 registros em 2020 para 900 em 2024, com variação constante, a taxa é (900 − 1200)/4 = −75 registros por ano. A previsão para 2026 é 900 − 150 = 750, desde que a tendência se mantenha.

Em questões de afirmativas, julgue cada item separadamente. Para a reta que passa por (1, 4) e (3, 8), por exemplo, o coeficiente angular é 2, o coeficiente linear é 2 e o ponto (5, 12) pertence ao gráfico, pois 2 · 5 + 2 = 12. A afirmativa de que o coeficiente linear vale 4 seria falsa: 4 é a ordenada do ponto de abscissa 1, não a de abscissa zero.

Acidentes, gastos ou chamadas que crescem em ritmo constante seguem o mesmo modelo. Nada impede que a variável de entrada seja o ano. Nesse caso, vale contar os anos a partir de um ano inicial, t = 0, o que torna b igual ao valor observado naquele ano e simplifica as contas.

## Mapa da seção

A tabela abaixo resume o que cada elemento informa.

| Elemento | Como obter | O que indica |
| --- | --- | --- |
| a | Δy/Δx | Taxa de variação e inclinação |
| b | f(0) | Corte no eixo y |
| Zero | x = −b/a | Corte no eixo x |
| Sinal de a | Positivo ou negativo | Crescente ou decrescente |
| Duas retas | Comparar a e b | Paralelas, concorrentes ou perpendiculares |

### Para fixar

- Função afim: f(x) = ax + b, com a ≠ 0 no caso do 1º grau; o gráfico é uma reta.
- Sem restrição de contexto, domínio e imagem são ℝ.
- a é a taxa de variação Δy/Δx e é constante em toda a reta.
- b é o valor de f(0), a altura em que a reta corta o eixo y.
- a > 0 indica função crescente, e a < 0 indica função decrescente.
- Dois pontos distintos determinam a lei: calcule a e depois b.
- Retas paralelas têm o mesmo a; retas perpendiculares satisfazem a₁ · a₂ = −1.
