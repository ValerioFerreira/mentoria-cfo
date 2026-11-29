---
id: "matematica/funcao-quadratica"
titulo: "Função quadrática: definição, gráfico e coeficientes"
objetivo: "Reconhecer a função do 2º grau, esboçar sua parábola e deduzir os sinais dos coeficientes a partir do gráfico."
materias: ["matematica"]
base: [{"aula": "matematica/a11", "paginas": "3-27"}]
edital: ["geral:4.3", "geral:4.4", "pcpe:6"]
prerequisitos: ["matematica/funcoes-conceitos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 5 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
A função quadrática modela situações em que o efeito cresce até um limite e depois diminui, ou o contrário. A altura de um jato de água, a área de um terreno com perímetro fixo e a receita que depende do preço são exemplos.

Seu gráfico é a parábola. As provas pedem a lei da função, valores em pontos e, principalmente, a relação entre o desenho da curva e os três coeficientes.

> [!objetivos]
> - Identificar a função do 2º grau e seus coeficientes a, b e c.
> - Calcular valores e determinar coeficientes a partir de informações dadas.
> - Construir a parábola e localizar seu eixo de simetria.
> - Ler no gráfico os sinais de a, b e c.

## Definição e coeficientes

Chama-se **função quadrática**, ou função polinomial do 2º grau, toda função f: ℝ → ℝ dada por

    f(x) = a·x² + b·x + c,   com a, b e c reais e a ≠ 0

O grau é 2 porque o maior expoente de x é 2. A condição **a ≠ 0** é obrigatória: se a fosse zero, sobraria bx + c, que não é quadrática. Já b e c podem ser nulos.

- **a** multiplica x²;
- **b** multiplica x;
- **c** é o termo independente.

A ordem dos termos não importa. Em y = 7 + 2x − 3x², temos a = −3, b = 2 e c = 7. Antes de ler os coeficientes, **desenvolva** produtos e quadrados. Em f(x) = (x − 4)(x + 1), desenvolvendo obtemos x² − 3x − 4, portanto a = 1, b = −3 e c = −4.

| Lei | a | b | c |
| --- | --- | --- | --- |
| f(x) = 5x² − 2x + 1 | 5 | −2 | 1 |
| g(x) = −x² + 9 | −1 | 0 | 9 |
| h(x) = 4x² − 8x | 4 | −8 | 0 |
| p(x) = (x + 2)² | 1 | 4 | 4 |
| q(t) = −t²/2 + 6t | −1/2 | 6 | 0 |

Quando b = 0 ou c = 0, a função é chamada de **incompleta**. A completa tem os três coeficientes diferentes de zero.

> [!pegadinha] Condição para ser do 2º grau
> Em f(x) = (m − 3)x² + 2x, a função só é quadrática se m ≠ 3. Com m = 3 ela vira f(x) = 2x, do 1º grau. O mesmo vale para qualquer expressão que multiplique x².

> [!resolvido] Parâmetro e termo independente
> Seja f(x) = x² + 5x + c, com f(3) = 10. Calcule c e o valor de c².
> Substituindo: 3² + 5 · 3 + c = 10, ou seja, 9 + 15 + c = 10.
> Logo c = 10 − 24 = −14 e c² = 196.
> Resposta: c = −14 e c² = 196.

Para achar três coeficientes são necessárias três informações independentes, em geral três pontos.

> [!resolvido] Lei a partir de três pontos
> Determine f(x) = ax² + bx + c que passa por (0, 3), (1, 6) e (−1, 2).
> De f(0) = 3 vem c = 3.
> De f(1) = 6: a + b + 3 = 6, então a + b = 3.
> De f(−1) = 2: a − b + 3 = 2, então a − b = −1.
> Somando as equações: 2a = 2, logo a = 1 e b = 2.
> Resposta: f(x) = x² + 2x + 3.

Também é comum pedir x quando se conhece f(x). Em f(x) = x² − 5 e f(x) = 20, x² = 25 e há **dois** valores, x = 5 ou x = −5. Uma função quadrática pode levar dois números diferentes ao mesmo resultado, e por isso não é injetora em ℝ.

Quando a variável representa um mês ou uma quantidade, o contexto limita as respostas. Se o número de chamadas no mês x é R(x) = −2x² + 28x + 10, em um modelo válido para 1 ≤ x ≤ 12, o mês 5 tem R(5) = −50 + 140 + 10 = 100 chamadas.

## A parábola

O gráfico de uma função quadrática é uma **parábola** com eixo de simetria vertical. Uma tabela de valores mostra o formato. Para f(x) = x² − 2x − 3, a tabela abaixo traz sete pontos.

| x | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f(x) | 5 | 0 | −3 | −4 | −3 | 0 | 5 |

Os valores se repetem em torno de x = 1: f(0) = f(2) e f(−1) = f(3). Essa simetria define o **eixo de simetria**, a reta vertical que passa pelo ponto extremo da curva, chamado **vértice**. A abscissa do eixo é x = −b/(2a). Neste exemplo, −(−2)/2 = 1.

```grafico Parábola de f(x) = x² − 2x − 3
{"tipo": "funcao", "titulo": "f(x) = x² − 2x − 3", "eixoX": "x", "eixoY": "f(x)", "dominio": [-2, 4], "funcoes": [{"expr": "x**2 - 2*x - 3", "rotulo": "f(x)"}], "pontos": [{"x": -1, "y": 0, "rotulo": "raiz"}, {"x": 3, "y": 0, "rotulo": "raiz"}, {"x": 1, "y": -4, "rotulo": "vértice"}, {"x": 0, "y": -3, "rotulo": "(0, c)"}]}
```

Na figura, o vértice é o ponto mais baixo, as raízes estão em −1 e 3 e a curva corta o eixo y em (0, −3).

Para construir uma parábola com rapidez, use poucos pontos escolhidos:

1. o corte com o eixo y, (0, c);
2. o simétrico desse ponto em relação ao eixo, (−b/a, c);
3. o vértice, com abscissa −b/(2a);
4. as raízes, quando existirem.

> [!resolvido] Esboço por pontos escolhidos
> Esboce g(x) = −x² + 4x.
> O corte no eixo y é (0, 0), pois c = 0.
> O eixo de simetria é x = −4/(2 · (−1)) = 2.
> O simétrico de (0, 0) é (4, 0), e g(2) = −4 + 8 = 4 dá o vértice (2, 4).
> Resposta: parábola voltada para baixo, passando por (0, 0), (2, 4) e (4, 0).

## O que cada coeficiente mostra no gráfico

### Coeficiente a: concavidade

- **a > 0:** a concavidade é voltada **para cima**, e o vértice é o ponto mais baixo.
- **a < 0:** a concavidade é voltada **para baixo**, e o vértice é o ponto mais alto.

O valor absoluto de a controla a abertura. Quanto maior |a|, mais **fechada** a parábola; quanto mais próximo de zero, mais aberta.

```grafico Efeito do coeficiente a na concavidade
{"tipo": "funcao", "titulo": "Concavidade e abertura", "eixoX": "x", "eixoY": "y", "dominio": [-3, 3], "funcoes": [{"expr": "x**2", "rotulo": "a = 1"}, {"expr": "3*x**2", "rotulo": "a = 3"}, {"expr": "-0.5*x**2", "rotulo": "a = −0,5"}], "pontos": [{"x": 0, "y": 0, "rotulo": "vértice comum"}]}
```

A figura mostra que a = 3 produz curva mais estreita que a = 1, e o sinal negativo vira a abertura para baixo.

### Coeficiente c: corte no eixo y

Como f(0) = c, a parábola corta o eixo y no ponto **(0, c)**. Se c > 0, o corte fica acima da origem. Se c < 0, abaixo. Se c = 0, a curva passa pela origem. Toda parábola de função quadrática corta o eixo y **exatamente uma vez**.

### Coeficiente b: inclinação no eixo y

O coeficiente b indica o que a curva está fazendo **no instante em que cruza o eixo y**, andando da esquerda para a direita:

- **b > 0:** a parábola está **subindo** nesse ponto;
- **b < 0:** está **descendo**;
- **b = 0:** o ponto de corte é o próprio vértice, e o eixo de simetria é o eixo y.

> [!atencao] Observe só o cruzamento
> O sinal de b se lê na vizinhança de x = 0, e não no resto da curva. Uma parábola pode subir em quase todo o desenho e descer justamente no eixo y.

O esquema a seguir resume a leitura.

```mermaid Ordem de leitura dos coeficientes no gráfico
flowchart TD
  A["Olhe a abertura"] --> B["Para cima: a positivo. Para baixo: a negativo"]
  B --> C["Veja onde corta o eixo y"]
  C --> D["Altura do corte dá o sinal de c"]
  D --> E["Veja se sobe ou desce no corte"]
  E --> F["Subindo: b positivo. Descendo: b negativo"]
```

> [!resolvido] Três sinais a partir do desenho
> Uma parábola é voltada para baixo, corta o eixo y acima da origem e está subindo nesse ponto. Quais são os sinais de a, b e c?
> Abertura para baixo: a < 0.
> Corte acima da origem: c > 0.
> Curva subindo no corte: b > 0.
> Resposta: a < 0, b > 0 e c > 0.

Há ainda um teste pela posição do vértice. Como a abscissa é −b/(2a), um vértice à direita do eixo y significa −b/(2a) > 0, isto é, a e b com sinais contrários. Um vértice à esquerda significa sinais iguais. No exemplo anterior, a < 0 e b > 0 colocam o vértice à direita.

### Escolher o gráfico por eliminação

Quando a questão dá a lei e oferece vários desenhos, não é preciso calcular pontos. Analise um coeficiente por vez e vá eliminando as alternativas que contradizem o sinal:

1. a concavidade elimina as parábolas voltadas para o lado errado;
2. o ponto em que a curva intercepta o eixo y elimina as de c errado;
3. o movimento no cruzamento, crescendo ou decrescendo, decide entre as que restarem.

Em f(x) = −3x² − 5x + 4, a curva é voltada para baixo, intercepta o eixo y em 4, acima da origem, e está decrescendo nesse ponto, porque b = −5 acompanha o x com sinal negativo. Só um desenho com essas três marcas pode ser o correto.

Se os coeficientes são letras, como em f(x) = kx² + kx − k, com k ≠ 0, os sinais dependem de k. Se k > 0, a parábola abre para cima, c é negativo e b é positivo. Escolher um valor numérico, como k = 2, ajuda a testar as alternativas. Nada impede escolher um número grande, pois apenas os sinais importam. Confira também o caso k < 0 se o enunciado o permitir: todos os três sinais se invertem.

> [!pegadinha] c é o termo sem x
> Todo termo que não multiplica x compõe c. Em y = −x² + 6x + m − 4, o termo independente é a expressão inteira m − 4, e não apenas −4.

## Aplicações

A lei de formação também pode ser reconhecida a partir de um desenho. Suponha que uma parábola cortou o eixo y em (0, 5), abre para baixo e passa por (1, 8) e (2, 9). Então c = 5, a + b = 3 e 4a + 2b = 4. Da primeira equação, b = 3 − a, e daí 4a + 6 − 2a = 4, o que dá a = −1 e b = 4. A lei de formação é f(x) = −x² + 4x + 5, e o valor negativo de a confirma a abertura. Antes de marcar a alternativa, basta consolidar a resposta testando os três pontos.

Em um estudo de arrecadação de impostos, o valor pode crescer com a alíquota até certo ponto e cair depois, quando a base tributada encolhe. O modelo T(p) = −2p² + 80p, em milhares de reais, tem concavidade para baixo e vale zero em p = 0 e p = 40.

Problemas de aplicação dizem o que cada variável representa. Identifique primeiro quem está no eixo x (a entrada) e quem está no eixo y (o resultado). Em um modelo de reservas de hotel R(m) = −4m² + 52m − 48, em que m é o número do mês, o mês de junho tem R(6) = −144 + 312 − 48 = 120 reservas. A pergunta pede uma ordenada. Se pedisse em que mês há 96 reservas, seria preciso resolver R(m) = 96, uma equação do 2º grau com duas soluções possíveis: m = 4 e m = 9.

Um canteiro retangular será cercado com 40 metros de tela. Chamando de x um lado, o outro vale 20 − x, e a área é A(x) = x(20 − x) = −x² + 20x. O coeficiente a é negativo: a área cresce, atinge um máximo e diminui. O domínio útil é 0 < x < 20, pois os dois lados devem ser positivos. Para x = 6, a área é 6 · 14 = 84 m².

## Mapa da seção

A tabela abaixo reúne o papel de cada coeficiente.

| Coeficiente | Efeito no gráfico | Sinal positivo | Sinal negativo |
| --- | --- | --- | --- |
| a | Concavidade e abertura | Voltada para cima | Voltada para baixo |
| b | Comportamento no eixo y | Subindo | Descendo |
| c | Corte no eixo y | Acima da origem | Abaixo da origem |

### Para fixar

- Função quadrática: f(x) = ax² + bx + c, com a ≠ 0.
- Desenvolva produtos antes de identificar os coeficientes.
- O gráfico é uma parábola com eixo de simetria x = −b/(2a).
- a define a concavidade; quanto maior |a|, mais fechada a curva.
- A parábola corta o eixo y no ponto (0, c).
- b positivo: a curva sobe ao cruzar o eixo y; b negativo: desce.
- Vértice à direita do eixo y indica a e b de sinais contrários.
