---
id: "matematica/funcao-quadratica-sinal"
titulo: "Estudo do sinal da função quadrática"
objetivo: "Determinar os intervalos de sinal de uma função do 2º grau, usar a forma fatorada e resolver inequações quadráticas."
materias: ["matematica"]
base: [{"aula": "matematica/a11", "paginas": "38-48"}]
edital: ["geral:4.3", "pcpe:6"]
prerequisitos: ["matematica/funcao-quadratica-raizes"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 2 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-key-concepts — consultado em 2026-11-25", "OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 5 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. Fixação: o banco tem poucas questões de sinal; foi incluída 1 inédita de inequação (25%)."
---
Estudar o sinal de uma função quadrática é descobrir onde a parábola está acima, abaixo ou sobre o eixo x. Com isso se resolvem inequações do 2º grau e se interpreta quando um modelo dá resultado positivo.

Relembre que, para f(x) = ax² + bx + c, o discriminante Δ = b² − 4ac informa quantas raízes reais existem, e o sinal de a informa a abertura da parábola.

> [!objetivos]
> - Escrever a função na forma fatorada a partir das raízes.
> - Determinar o sinal da função em cada intervalo, para qualquer valor de Δ.
> - Resolver inequações do 2º grau e inequações com fatores.

## Forma fatorada

Se x₁ e x₂ são as raízes, a função pode ser escrita como

    f(x) = a·(x − x₁)·(x − x₂)

É a **forma fatorada**. Quando há raiz dupla r, fica f(x) = a(x − r)². Quando Δ < 0, não existe forma fatorada com números reais.

Essa forma é a mais rápida para achar a lei quando o gráfico mostra as raízes. Falta apenas o coeficiente a, obtido com um terceiro ponto.

> [!resolvido] Lei a partir das raízes
> Uma parábola corta o eixo x em x = −2 e x = 5 e passa por (1, −24). Qual é a lei?
> Escrevemos f(x) = a(x + 2)(x − 5).
> Com x = 1: a · 3 · (−4) = −24, logo −12a = −24 e a = 2.
> Desenvolvendo: f(x) = 2x² − 6x − 20.
> Resposta: f(x) = 2x² − 6x − 20.

Cuidado com o sinal dentro do parêntese. Para a raiz −2, o fator é (x + 2), pois x − (−2) = x + 2, e escrever (x − 2) troca a raiz de lado. Também não esqueça o fator a: sem ele, as raízes conferem, mas os demais pontos não.

### Forma geral ou forma fatorada

A **forma geral** é f(x) = ax² + bx + c. As duas formas descrevem a mesma função, e é possível passar de uma a outra. Da fatorada para a geral, basta aplicar a propriedade distributiva. Da geral para a fatorada, calculam-se as raízes pela fórmula de Bhaskara ou por soma e produto, e depois se coloca o coeficiente a em evidência. Em 3x² − 3x − 18, as raízes são −2 e 3, e a forma fatorada é 3(x + 2)(x − 3).

A mesma lei pode ser obtida pela forma geral, com três pontos e um sistema. Veja a comparação com uma parábola que passa pela origem, corta o eixo x também em 6 e atinge (2, 16). Pela forma geral, c = 0, e as condições 36a + 6b = 0 e 4a + 2b = 16 dão b = −6a e −8a = 16, ou seja, a = −2 e b = 12. Pela forma fatorada, escrevemos a·x(x − 6) e usamos o ponto: a · 2 · (−4) = 16, logo a = −2. O segundo caminho é mais rápido quando as raízes estão à vista; o primeiro serve quando elas não aparecem.

A forma fatorada também revela o valor mínimo ou máximo. O ponto extremo fica no meio das raízes: em −2(x)(x − 6), ele está em x = 3, onde a função vale 18, o maior valor, pois a é negativo.

## Quadro de sinais

O sinal depende da abertura e do número de raízes. O princípio é simples: **fora do intervalo das raízes, a função tem o sinal de a**; entre as raízes, o sinal contrário.

A tabela abaixo mostra os três casos para a > 0. Para a < 0, todos os sinais se invertem.

| Caso (a > 0) | f(x) > 0 | f(x) = 0 | f(x) < 0 |
| --- | --- | --- | --- |
| Δ > 0, raízes x₁ < x₂ | x < x₁ ou x > x₂ | x = x₁ ou x = x₂ | x₁ < x < x₂ |
| Δ = 0, raiz r | todo x ≠ r | x = r | nunca |
| Δ < 0 | todo x real | nunca | nunca |

A figura ilustra o caso de duas raízes com as duas aberturas.

```grafico Sinal fora e entre as raízes nas duas aberturas
{"tipo": "funcao", "titulo": "Raízes em x = 1 e x = 3", "eixoX": "x", "eixoY": "y", "dominio": [-0.5, 4.5], "funcoes": [{"expr": "x**2 - 4*x + 3", "rotulo": "a = 1"}, {"expr": "-x**2 + 4*x - 3", "rotulo": "a = −1"}], "pontos": [{"x": 1, "y": 0, "rotulo": "x₁"}, {"x": 3, "y": 0, "rotulo": "x₂"}]}
```

Observe na figura que a curva voltada para cima é negativa entre 1 e 3, e a voltada para baixo é positiva nesse mesmo intervalo.

Para memorizar, guarde que, com Δ > 0, o trecho entre as raízes tem sinal contrário ao de a, e o restante tem o sinal de a.

Duas situações são muito cobradas:

- a função é **sempre positiva** quando a > 0 e Δ < 0;
- a função é **sempre negativa** quando a < 0 e Δ < 0.

Se for exigido f(x) ≥ 0 para todo x, aceita-se também Δ = 0.

> [!resolvido] Positiva para todo x
> Para quais valores de m a função f(x) = x² − 6x + m é positiva em todos os reais?
> Como a = 1 > 0, basta Δ < 0.
> Δ = 36 − 4m < 0 leva a m > 9.
> Resposta: m > 9.

## Inequações do 2º grau

O método tem quatro passos:

1. levar tudo para um lado, deixando zero no outro;
2. calcular as raízes;
3. esboçar a parábola, só com a abertura e as raízes;
4. ler o trecho que atende ao sinal pedido.

> [!resolvido] Inequação com mudança de lado
> Resolva x² ≤ 5x − 4.
> Passando tudo à esquerda: x² − 5x + 4 ≤ 0.
> As raízes são 1 e 4, e a = 1 > 0.
> A função é negativa ou nula entre as raízes.
> Resposta: 1 ≤ x ≤ 4.

> [!pegadinha] Não tire raiz dos dois lados
> De x² > 9 não sai x > 3 apenas. A solução é x < −3 ou x > 3. Em x² < 9, a solução é −3 < x < 3.

Também se pode multiplicar a inequação por −1 para ter a positivo, desde que o sentido da desigualdade seja invertido. A solução não muda.

### Produto e quociente de fatores

Em expressões como (x² − 4)/(x − 1) ≥ 0, estude o sinal de cada fator, reúna as raízes em ordem (−2, 1 e 2) e combine os sinais. O valor 1 anula o denominador e fica de fora. O quadro abaixo mostra o resultado.

| Intervalo | x < −2 | −2 < x < 1 | 1 < x < 2 | x > 2 |
| --- | --- | --- | --- | --- |
| x² − 4 | + | − | − | + |
| x − 1 | − | − | + | + |
| Quociente | − | + | − | + |

A solução é −2 ≤ x < 1 ou x ≥ 2.

Para o domínio de uma raiz quadrada, como √(6 + x − x²), exige-se 6 + x − x² ≥ 0. As raízes são −2 e 3, a parábola abre para baixo e o radicando é não negativo entre elas: o domínio é [−2, 3].

## Mapa da seção

O esquema resume a decisão.

```mermaid Decisão sobre o sinal da função quadrática
flowchart TD
  A["Calcule o discriminante"] --> B{"Delta positivo?"}
  B -- "Sim" --> C["Fora das raízes: sinal de a"]
  B -- "Não" --> D{"Delta zero?"}
  D -- "Sim" --> E["Sinal de a, exceto na raiz"]
  D -- "Não" --> F["Sinal de a em todo x"]
```

### Para fixar

- Forma fatorada: a(x − x₁)(x − x₂), sem esquecer o coeficiente a.
- Com duas raízes, a função tem o sinal de a fora delas e o contrário entre elas.
- Com Δ = 0, a função tem o sinal de a, exceto na raiz, onde é nula.
- Com Δ < 0, o sinal é o de a em todos os reais.
- x² > k², com k positivo, tem solução x < −k ou x > k.
- Zeros de denominador nunca pertencem à solução.
