---
id: "matematica/funcao-logaritmica"
titulo: "Função logarítmica"
objetivo: "Determinar domínio e imagem, esboçar o gráfico e resolver inequações da função logarítmica, relacionando-a com a exponencial."
materias: ["matematica"]
base: [{"aula": "matematica/a13", "paginas": "27-45"}]
edital: ["geral:4.7"]
prerequisitos: ["matematica/logaritmos", "matematica/funcao-exponencial"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 6 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
A função logarítmica é a inversa da função exponencial. Ela cresce muito devagar para valores grandes e é usada em escalas que comprimem intervalos enormes, como as de intensidade sonora, de terremotos e de acidez.

As provas pedem o domínio, o gráfico, a comparação de valores e inequações. Relembre que logₐ x = y significa aʸ = x, com x > 0, a > 0 e a ≠ 1.

> [!objetivos]
> - Determinar o domínio de funções logarítmicas, inclusive quando a base depende de x.
> - Identificar imagem, raiz, monotonicidade e assíntota.
> - Construir gráficos e reconhecer transformações.
> - Relacionar a função logarítmica à exponencial e resolver inequações.

## Definição e domínio

A **função logarítmica** de base a é f: ℝ₊* → ℝ dada por

    f(x) = logₐ x,   com a > 0 e a ≠ 1

Como o logaritmando precisa ser positivo, o domínio da função básica é o conjunto dos reais positivos. Numa lei composta, o domínio resulta de **três condições**, quando aplicáveis:

1. o logaritmando é maior que zero;
2. a base é maior que zero;
3. a base é diferente de 1.

> [!resolvido] Logaritmando quadrático
> Determine o domínio de f(x) = log₃ (x² − 9x + 14).
> A condição é x² − 9x + 14 > 0.
> As raízes são 2 e 7, e a parábola abre para cima.
> A expressão é positiva fora das raízes.
> Resposta: D = (−∞, 2) ∪ (7, +∞).

> [!resolvido] Base que depende de x
> Determine o domínio de g(x) = log de (10 − x) na base (x − 3).
> Logaritmando: 10 − x > 0, logo x < 10.
> Base positiva: x − 3 > 0, logo x > 3.
> Base diferente de 1: x − 3 ≠ 1, logo x ≠ 4.
> Resposta: 3 < x < 10, com x ≠ 4.

> [!pegadinha] Esquecer a base
> Quando x aparece na base, não basta o logaritmando positivo. A condição "base diferente de 1" costuma retirar um único número do intervalo e é a mais esquecida.

Para determinar o domínio de qualquer lei de formação logarítmica, siga um roteiro:

1. escreva cada condição como uma desigualdade;
2. resolva cada uma separadamente;
3. represente as soluções na reta real;
4. tome a interseção, ou seja, os valores possíveis que cumprem todas ao mesmo tempo.

Os extremos que vêm de desigualdades estritas ficam abertos. Em y = log₇ (4x − 12), a condição 4x − 12 > 0 dá x > 3, e o domínio é o intervalo aberto (3, +∞). Se a lei for y = ln (25 − x²), a condição 25 − x² > 0 corresponde a −5 < x < 5.

Há também combinações com outras restrições. Em uma fração com log (x − 1) no numerador e (x − 4) no denominador, a divisão exige x ≠ 4 e o logaritmo exige x > 1. Já y = √(log₂ x) pede x > 0 e, para a raiz, log₂ x ≥ 0, que equivale a x ≥ 1. O domínio final é [1, +∞). Em uma fração com logaritmo no denominador, como 1/log₃ x, é preciso x > 0 e log₃ x ≠ 0, isto é, x ≠ 1.

Quando o enunciado perguntar quais valores se pode atribuir a x, resolva as condições antes de olhar as alternativas.

## Imagem, raiz e monotonicidade

A **imagem** da função logarítmica é todo o conjunto ℝ: qualquer número real y é atingido por x = aʸ. Por ser injetora e sobrejetora, a função é bijetora.

A **raiz** é x = 1, pois logₐ 1 = 0, qualquer que seja a base. O gráfico passa também por (a, 1).

O comportamento depende da base:

| Propriedade | a > 1 | 0 < a < 1 |
| --- | --- | --- |
| Domínio | x > 0 | x > 0 |
| Imagem | ℝ | ℝ |
| Passa por | (1, 0) e (a, 1) | (1, 0) e (a, 1) |
| Comportamento | Crescente | Decrescente |
| Sinal para x > 1 | Positivo | Negativo |
| Sinal para 0 < x < 1 | Negativo | Positivo |

A reta x = 0, o eixo y, é uma **assíntota vertical**: o gráfico chega cada vez mais perto dele, sem tocá-lo. Não existe corte com o eixo y.

Uma regra prática resume o sinal: quando base e logaritmando estão do mesmo lado de 1, o logaritmo é positivo, e em lados opostos ele é negativo.

Para comparar valores, a monotonicidade basta. Como a base 2 é maior que 1, log₂ 9 > log₂ 7. Com base 1/2, a desigualdade se inverte.

## Construindo o gráfico

Escolha para x potências da base, que dão y inteiro. A tabela mostra os pontos de y = log₂ x.

| x | 1/4 | 1/2 | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| log₂ x | −2 | −1 | 0 | 1 | 2 | 3 |

Marcando os pontos, obtém-se uma curva que sobe cada vez mais devagar. A figura compara as bases 2 e 1/2.

```grafico Logaritmos de base 2 e de base 1/2
{"tipo": "funcao", "titulo": "Base maior e menor que 1", "eixoX": "x", "eixoY": "y", "dominio": [0.15, 8], "funcoes": [{"expr": "log(x)/log(2)", "rotulo": "base 2"}, {"expr": "-log(x)/log(2)", "rotulo": "base 1/2"}], "pontos": [{"x": 1, "y": 0, "rotulo": "(1, 0)"}, {"x": 4, "y": 2, "rotulo": "(4, 2)"}, {"x": 4, "y": -2, "rotulo": "(4, −2)"}]}
```

Os dois gráficos da figura são simétricos em relação ao eixo x, porque o logaritmo na base 1/2 é o oposto do logaritmo na base 2.

### Transformações

| Função | Efeito sobre logₐ x | Assíntota e domínio |
| --- | --- | --- |
| logₐ x + k | Sobe k unidades | x = 0 e x > 0 |
| logₐ (x − h) | Desloca h para a direita | x = h e x > h |
| −logₐ x | Reflete no eixo x | x = 0 e x > 0 |
| logₐ (−x) | Reflete no eixo y | x = 0 e x < 0 |

> [!resolvido] Esboço de uma translação
> Analise h(x) = log₂ (x − 3) + 1.
> Domínio: x − 3 > 0, logo x > 3, e a assíntota é x = 3.
> Raiz: log₂ (x − 3) = −1, então x − 3 = 1/2 e x = 3,5.
> Dois pontos: h(4) = 1 e h(7) = 3.
> Resposta: curva crescente à direita de x = 3, passando por (3,5; 0), (4, 1) e (7, 3).

Para reconhecer a lei em um gráfico, use pontos notáveis. Se a curva y = logₐ x passa por (9, 2), então a² = 9 e a = 3.

## Relação com a função exponencial

As funções f(x) = aˣ e g(x) = logₐ x são **inversas uma da outra**:

    logₐ (aˣ) = x     e     a^(logₐ x) = x

Por isso o domínio de uma é a imagem da outra, e os gráficos são **simétricos em relação à reta y = x**. O ponto (0, 1) da exponencial corresponde ao ponto (1, 0) do logaritmo, e a assíntota horizontal vira vertical.

```grafico Exponencial, logaritmo e a reta y = x
{"tipo": "funcao", "titulo": "Funções inversas", "eixoX": "x", "eixoY": "y", "dominio": [0.2, 4], "funcoes": [{"expr": "2**x", "rotulo": "2ˣ"}, {"expr": "log(x)/log(2)", "rotulo": "log na base 2"}, {"expr": "x", "rotulo": "y = x"}], "pontos": [{"x": 1, "y": 2, "rotulo": "(1, 2)"}, {"x": 2, "y": 1, "rotulo": "(2, 1)"}]}
```

Na figura, o ponto (1, 2) de 2ˣ se reflete em (2, 1) no logaritmo.

Para inverter uma função como f(x) = 3^(x − 1) + 2, trocamos as variáveis: x = 3^(y − 1) + 2, logo 3^(y − 1) = x − 2 e y = log₃ (x − 2) + 1, válido para x > 2.

## Inequações logarítmicas

Com a mesma base nos dois lados, compare os logaritmandos, mantendo o sentido se a > 1 e invertendo se 0 < a < 1. Depois, **intersecte com as condições de existência**.

> [!resolvido] Inequação com base menor que 1
> Resolva log na base 1/3 de (x − 2) ≥ −1.
> Existência: x > 2.
> Escrevendo −1 como logaritmo: log na base 1/3 de 3.
> Como a base é menor que 1, invertemos: x − 2 ≤ 3, logo x ≤ 5.
> Resposta: 2 < x ≤ 5.

Para log₅ (2x) > log₅ (x + 4), a base 5 mantém o sentido: 2x > x + 4 e x > 4, que já satisfaz a existência.

Equações do tipo logₐ f(x) = logₐ g(x) se resolvem igualando os logaritmandos, f(x) = g(x), desde que ambos sejam positivos. Em log₄ (5x − 14) = log₄ (x + 2), vem 5x − 14 = x + 2 e x = 4. Conferindo, os dois logaritmandos valem 6, logo a solução é válida. Quando a igualdade é com um número, como log₂ (x + 3) = 4, basta aplicar a definição: x + 3 = 16 e x = 13.

## Mapa da seção

| Elemento | logₐ x |
| --- | --- |
| Domínio | x > 0 |
| Imagem | ℝ |
| Raiz | x = 1 |
| Assíntota | x = 0 |
| Crescimento | Crescente se a > 1 |
| Inversa | aˣ |

### Para fixar

- O domínio exige logaritmando positivo e base positiva diferente de 1.
- A imagem é todo ℝ e a raiz da função básica é 1.
- Com a > 1 a função cresce; com 0 < a < 1, decresce.
- O eixo y é assíntota vertical e não é cortado pela curva.
- Os gráficos de aˣ e logₐ x são simétricos em relação a y = x.
- Em inequações, base entre 0 e 1 inverte o sentido.
- A solução final respeita as condições de existência.
