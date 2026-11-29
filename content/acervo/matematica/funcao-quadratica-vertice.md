---
id: "matematica/funcao-quadratica-vertice"
titulo: "Vértice, máximo e mínimo da função quadrática"
objetivo: "Calcular o vértice da parábola e usá-lo para achar valores máximos ou mínimos, a imagem e os intervalos de crescimento."
materias: ["matematica"]
base: [{"aula": "matematica/a11", "paginas": "49-64"}]
edital: ["geral:4.3", "pcpe:6"]
prerequisitos: ["matematica/funcao-quadratica"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 5 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos."
---
O vértice é o ponto em que a parábola muda de direção. Ele marca o maior ou o menor valor da função, e por isso resolve perguntas sobre lucro máximo, altura máxima, custo mínimo e área maior possível.

Relembre que, em f(x) = ax² + bx + c, o sinal de a define a abertura: para cima quando a > 0, para baixo quando a < 0.

> [!objetivos]
> - Calcular as coordenadas do vértice por fórmula, por simetria ou por substituição.
> - Decidir se há máximo ou mínimo e determinar a imagem.
> - Identificar os intervalos em que a função cresce e decresce.
> - Resolver problemas de otimização com função quadrática.

## Coordenadas do vértice

O vértice V tem abscissa x_v e ordenada y_v, dadas por:

    x_v = −b/(2a)
    y_v = −Δ/(4a),    com Δ = b² − 4ac

A ordenada também sai substituindo x_v na lei: **y_v = f(x_v)**. Os dois caminhos dão o mesmo valor. O segundo costuma ter menos contas quando x_v é inteiro.

De onde vem a abscissa? A parábola é simétrica em torno de uma reta vertical, o **eixo de simetria** x = x_v. Quando há duas raízes, o vértice fica no meio delas:

    x_v = (x₁ + x₂)/2

Como a soma das raízes é −b/a, a metade é −b/(2a). A fórmula vale mesmo quando não há raízes reais.

> [!resolvido] Vértice por dois caminhos
> Ache o vértice de f(x) = 2x² − 12x + 22.
> x_v = −(−12)/(2 · 2) = 12/4 = 3.
> Substituindo: f(3) = 2 · 9 − 36 + 22 = 4.
> Pela fórmula: Δ = 144 − 176 = −32 e y_v = 32/8 = 4.
> Resposta: V(3, 4), e a função não tem raízes reais.

Se dois pontos têm a mesma ordenada, o eixo passa entre eles. Em uma parábola que contém (1, 7) e (9, 7), temos x_v = (1 + 9)/2 = 5.

> [!pegadinha] Sinal de −b
> Quando b é negativo, −b é positivo. Em x² − 8x + 3, x_v = 8/2 = 4, e não −4.

## Máximo, mínimo e imagem

O vértice é um **ponto de mínimo** quando a > 0 e um **ponto de máximo** quando a < 0. O valor mínimo ou máximo da função é y_v, e ele ocorre em x = x_v. Não confunda os dois números.

| Sinal de a | Ponto extremo | Imagem |
| --- | --- | --- |
| a > 0 | Mínimo em x_v | [y_v, +∞) |
| a < 0 | Máximo em x_v | (−∞, y_v] |

A figura mostra um mínimo e um máximo.

```grafico Vértice como mínimo e como máximo
{"tipo": "funcao", "titulo": "Mínimo e máximo", "eixoX": "x", "eixoY": "y", "dominio": [-1, 5], "funcoes": [{"expr": "x**2 - 4*x + 1", "rotulo": "a > 0"}, {"expr": "-x**2 + 4*x + 1", "rotulo": "a < 0"}], "pontos": [{"x": 2, "y": -3, "rotulo": "mínimo (2, −3)"}, {"x": 2, "y": 5, "rotulo": "máximo (2, 5)"}]}
```

Na figura, a imagem da primeira função é [−3, +∞) e a da segunda é (−∞, 5].

### Crescimento e decrescimento

Antes e depois do vértice, a função muda de comportamento:

- com **a > 0**, decresce em (−∞, x_v] e cresce em [x_v, +∞);
- com **a < 0**, cresce em (−∞, x_v] e decresce em [x_v, +∞).

Para g(x) = x² − 6x + 5, x_v = 3. Como a > 0, a função decresce até 3 e cresce a partir de 3.

> [!pegadinha] Onde ocorre e quanto vale
> "Em que valor de x ocorre o máximo?" pede x_v. "Qual é o valor máximo?" pede y_v. A alternativa com o outro número está sempre entre os distratores. Antes de calcular, descubra qual grandeza está em cada eixo.

## Forma canônica

Completando o quadrado, a função se escreve como:

    f(x) = a·(x − x_v)² + y_v

Essa é a **forma canônica**, e o vértice fica à vista. Em f(x) = 3(x − 2)² + 7, o vértice é (2, 7), e o valor mínimo é 7. Repare no sinal: em 3(x + 2)², o vértice tem abscissa −2.

> [!resolvido] Lei a partir do vértice
> Uma função tem vértice (4, 9) e passa por (6, 1). Qual é a lei?
> Escrevemos f(x) = a(x − 4)² + 9.
> Com (6, 1): 4a + 9 = 1, logo a = −2.
> Desenvolvendo: f(x) = −2x² + 16x − 23.
> Resposta: f(x) = −2x² + 16x − 23.

## Parâmetros a partir do valor extremo

Algumas questões informam o máximo e pedem um coeficiente.

> [!resolvido] Máximo dado
> Para qual valor de m a função f(x) = −x² + 6x + m − 1 tem valor máximo 12?
> x_v = −6/(−2) = 3.
> f(3) = −9 + 18 + m − 1 = m + 8.
> Igualando a 12: m = 4.
> Resposta: m = 4.

Note que o termo independente é a expressão inteira m − 1. Se são dados dois coeficientes desconhecidos e o ponto máximo, use duas equações: a de x_v e a que garante que o ponto pertence à curva. Em y = −x² + px + q com máximo (5, 20), p/2 = 5, logo p = 10, e −25 + 50 + q = 20, logo q = −5.

## Problemas de otimização

O roteiro é: escrever a grandeza a otimizar como função de uma variável, conferir o sinal de a, calcular o vértice e verificar se ele está no domínio.

> [!resolvido] Área máxima junto a um muro
> Com 60 metros de grade, cercam-se três lados de uma área retangular encostada em um muro. Qual é a maior área?
> Com dois lados de medida x perpendiculares ao muro, o terceiro vale 60 − 2x.
> A(x) = x(60 − 2x) = −2x² + 60x, com 0 < x < 30.
> x_v = −60/(−4) = 15, que está no domínio.
> A(15) = 15 · 30 = 450.
> Resposta: 450 m².

Em um lançamento, a altura h(t) = 40t − 5t² metros atinge o máximo em t = −40/(−10) = 4 segundos, com h(4) = 80 metros.

Quando a variável só admite inteiros e x_v não é inteiro, compare os inteiros vizinhos. Em L(n) = −n² + 15n − 20, x_v = 7,5, e L(7) = L(8) = 36. Se o domínio não contém o vértice, o extremo ocorre em uma das pontas do intervalo.

## Interpretando o enunciado em três contextos

O cálculo é sempre o mesmo, mas o enunciado muda o significado de cada coordenada. Antes de aplicar a fórmula, vale fazer um esboço rápido e escrever o que cada eixo representa.

**Vendas e lucro.** Se o lucro de uma gráfica é L(x) = −2x² + 40x − 72, em milhares de reais, com x milhares de revistas vendidas, a pergunta "quantas revistas vender para o lucro ser máximo" pede x_v = −40/(−4) = 10, isto é, 10 mil revistas. A pergunta "qual é o maior lucro" pede L(10) = −200 + 400 − 72 = 128 mil reais. O lucro é nulo quando L(x) = 0, em x = 2 e x = 18, e é positivo entre esses valores.

**Trajetória.** A altura de uma bola chutada é S(t) = 20t − t², em metros, com t em segundos. A altura máxima é atingida em t = 10, e vale S(10) = 100 metros. A bola sai do chão em t = 0 e volta a ele em t = 20. O tempo até o ponto mais alto é metade do tempo total de voo, por causa da simetria.

**Temperatura.** Em um forno de ensaio, a temperatura após t minutos é T(t) = −t² + 30t + 175 graus, para 0 ≤ t ≤ 25. A maior temperatura ocorre em t = 15 e vale T(15) = −225 + 450 + 175 = 400 graus. Como o domínio é um intervalo que contém o vértice, a menor temperatura está em uma das pontas: T(0) = 175 e T(25) = 300. O mínimo é 175 graus.

Não é preciso decorar passos longos de demonstração. Basta memorizar as duas coordenadas, desenhar a parábola e identificar em qual eixo está a resposta pedida.

## Mapa da seção

A tabela reúne o roteiro de cálculo.

| Pergunta | O que calcular |
| --- | --- |
| Onde ocorre o extremo? | x_v = −b/(2a) |
| Quanto vale o extremo? | y_v = f(x_v) |
| É máximo ou mínimo? | Sinal de a |
| Qual é a imagem? | A partir de y_v, conforme a abertura |
| Onde cresce? | Compare x com x_v |

### Para fixar

- x_v = −b/(2a) e y_v = −Δ/(4a), ou f(x_v).
- Com duas raízes, x_v é a média delas.
- a > 0 dá mínimo; a < 0 dá máximo.
- A imagem é [y_v, +∞) para a > 0 e (−∞, y_v] para a < 0.
- Na forma a(x − h)² + k, o vértice é (h, k).
- Confira se o vértice pertence ao domínio do problema; com domínio inteiro, teste os vizinhos.
