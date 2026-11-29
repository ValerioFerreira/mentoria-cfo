---
id: "matematica/funcao-quadratica-raizes"
titulo: "Raízes e discriminante da função quadrática"
objetivo: "Calcular as raízes de uma função do 2º grau e usar o discriminante, a soma e o produto das raízes para resolver problemas."
materias: ["matematica"]
base: [{"aula": "matematica/a11", "paginas": "28-37"}]
edital: ["geral:4.3", "pcpe:6"]
prerequisitos: ["matematica/funcao-quadratica"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 2 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-key-concepts — consultado em 2026-11-25", "OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 5 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos."
---
Raízes são os valores de x que zeram a função. No gráfico, são os pontos em que a parábola encontra o eixo x. Determinar quantas existem e quanto valem é a pergunta mais frequente sobre a função do 2º grau.

Relembre que a função quadrática é f(x) = ax² + bx + c, com a ≠ 0, e que seu gráfico é uma parábola.

> [!objetivos]
> - Aplicar a fórmula resolutiva e resolver equações incompletas.
> - Usar o discriminante para saber quantas raízes reais existem.
> - Relacionar soma e produto das raízes aos coeficientes.

## Fórmula resolutiva e discriminante

As raízes de f resolvem a equação ax² + bx + c = 0. A fórmula resolutiva, conhecida no Brasil como **fórmula de Bhaskara**, é:

    x = (−b ± √Δ)/(2a),    com    Δ = b² − 4ac

A expressão Δ (delta) é o **discriminante**. Ele fica dentro da raiz quadrada, e por isso decide se há raízes reais.

| Discriminante | Raízes reais | Gráfico em relação ao eixo x |
| --- | --- | --- |
| Δ > 0 | Duas distintas | Corta em dois pontos |
| Δ = 0 | Duas iguais (uma raiz dupla) | Toca em um ponto, no vértice |
| Δ < 0 | Nenhuma | Não encontra o eixo |

A figura mostra os três casos em parábolas voltadas para cima.

```grafico Três situações do discriminante
{"tipo": "funcao", "titulo": "Δ positivo, nulo e negativo", "eixoX": "x", "eixoY": "y", "dominio": [-2, 4], "funcoes": [{"expr": "x**2 - 2*x - 3", "rotulo": "Δ > 0"}, {"expr": "x**2 - 2*x + 1", "rotulo": "Δ = 0"}, {"expr": "x**2 - 2*x + 4", "rotulo": "Δ < 0"}], "pontos": [{"x": -1, "y": 0, "rotulo": "raiz"}, {"x": 3, "y": 0, "rotulo": "raiz"}, {"x": 1, "y": 0, "rotulo": "raiz dupla"}]}
```

> [!resolvido] Duas raízes pela fórmula
> Encontre as raízes de f(x) = 2x² − 7x + 3.
> Temos a = 2, b = −7 e c = 3.
> Δ = (−7)² − 4 · 2 · 3 = 49 − 24 = 25.
> x = (7 ± 5)/4, o que dá x = 12/4 = 3 ou x = 2/4 = 0,5.
> Resposta: raízes 0,5 e 3.

> [!pegadinha] O sinal de −4ac
> Quando a ou c é negativo, −4ac fica positivo. Em x² − 2x − 8, Δ = 4 − 4 · 1 · (−8) = 4 + 32 = 36, e não 4 − 32. Escreva os coeficientes com os sinais, entre parênteses.

## Equações incompletas

Quando b ou c é zero, há caminhos mais curtos que a fórmula.

- **c = 0:** coloque x em evidência. Em 3x² − 12x = 0, vem 3x(x − 4) = 0, logo x = 0 ou x = 4.
- **b = 0:** isole x². Em 2x² − 50 = 0, x² = 25, logo x = 5 ou x = −5.
- **b = 0 e sem solução:** em x² + 9 = 0, x² = −9, impossível nos reais.

Para o primeiro caso, não divida os dois lados por x, pois a raiz x = 0 se perde. Esse erro é comum quando a equação aparece como x² = 6x. O certo é passar tudo para um lado, x² − 6x = 0, e fatorar x(x − 6) = 0, o que dá as raízes 0 e 6.

Quando a equação vem na forma de um quadrado igual a um número, como (x − 3)² = 16, tira-se a raiz dos dois lados considerando os dois sinais: x − 3 = 4 ou x − 3 = −4. As raízes são 7 e −1.

## Soma e produto das raízes

Se x₁ e x₂ são as raízes, vale:

    soma S = x₁ + x₂ = −b/a
    produto P = x₁ · x₂ = c/a

Essas relações permitem testar respostas e resolver questões sem achar as raízes. Quando a = 1, a equação é x² − Sx + P = 0, e basta procurar dois números de soma S e produto P.

> [!resolvido] Raízes por tentativa orientada
> Resolva x² − 11x + 28 = 0.
> Procuramos dois números com soma 11 e produto 28.
> Os divisores de 28 mostram que 4 + 7 = 11 e 4 · 7 = 28.
> Resposta: raízes 4 e 7.

Outras expressões se obtêm sem calcular raízes:

    1/x₁ + 1/x₂ = S/P
    x₁² + x₂² = S² − 2P

Para 2x² − 10x + 4 = 0, S = 5 e P = 2. A soma dos inversos é 5/2, e a soma dos quadrados é 25 − 4 = 21.

Atenção ao coeficiente a: a soma é −b/a, e não −b. Em 5x² − 20x + 15 = 0, S = 20/5 = 4 e P = 15/5 = 3, com raízes 1 e 3.

## Raízes e gráfico

As raízes localizam a parábola no plano. Ela cruza o eixo x nos pontos (x₁, 0) e (x₂, 0), e o eixo de simetria passa exatamente no meio deles, em x = (x₁ + x₂)/2. Para f(x) = x² − 11x + 28, com raízes 4 e 7, o eixo é x = 5,5.

Também é possível reconhecer sinais das raízes sem calculá-las. Com Δ > 0, produto positivo indica raízes de mesmo sinal, e a soma diz qual é esse sinal. Produto negativo indica uma raiz positiva e outra negativa. Em x² + 2x − 35 = 0, P = −35 < 0, logo os sinais são opostos; de fato, as raízes são −7 e 5. Quando c = 0, o produto é zero e uma das raízes é a origem.

## Discriminante com parâmetro

As questões podem pedir o valor de uma letra para que as raízes tenham certa característica. Traduza o pedido para uma condição sobre Δ.

> [!resolvido] Raiz dupla
> Para quais valores de k a função f(x) = x² + kx + 9 tem raízes reais iguais?
> A condição é Δ = 0: k² − 36 = 0.
> Logo k = 6 ou k = −6.
> Resposta: k = ±6.

Para não ter raízes reais, impõe-se Δ < 0. Em g(x) = x² − 4x + m, Δ = 16 − 4m < 0 leva a m > 4. Se o coeficiente do termo x² depender do parâmetro, exija também que ele seja diferente de zero.

## Mapa da seção

A tabela abaixo reúne os recursos para trabalhar com raízes.

| Situação | Ferramenta |
| --- | --- |
| Equação completa | x = (−b ± √Δ)/(2a) |
| Falta o termo c | Colocar x em evidência |
| Falta o termo b | Isolar x² |
| Soma das raízes | −b/a |
| Produto das raízes | c/a |
| Número de raízes reais | Sinal de Δ |

### Para fixar

- As raízes são as abscissas em que a parábola encontra o eixo x.
- Δ = b² − 4ac, e Δ negativo significa ausência de raízes reais.
- Δ = 0 indica raiz dupla, no vértice.
- Em equação sem termo independente, uma das raízes é zero.
- A soma das raízes é −b/a, e o produto é c/a.
- x₁² + x₂² = S² − 2P e 1/x₁ + 1/x₂ = S/P, quando P ≠ 0.
