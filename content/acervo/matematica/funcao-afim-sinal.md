---
id: "matematica/funcao-afim-sinal"
titulo: "Estudo do sinal da função afim"
objetivo: "Determinar a raiz de uma função do 1º grau e os intervalos em que ela é positiva ou negativa, aplicando o resultado a inequações."
materias: ["matematica"]
base: [{"aula": "matematica/a10", "paginas": "45-55"}]
edital: ["geral:4.2", "pcpe:6"]
prerequisitos: ["matematica/funcao-afim"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 4 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-key-concepts — consultado em 2026-11-25", "OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 2 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos."
---
Estudar o sinal de uma função é descobrir para quais valores de x ela é positiva, negativa ou nula. Em uma situação real, isso responde perguntas como "a partir de quando há lucro?" ou "até que hora há água no reservatório?".

Na função do 1º grau, f(x) = ax + b com a ≠ 0, há uma única mudança de sinal, e ela acontece na raiz. Conhecer a raiz e o sinal de a resolve a questão.

> [!objetivos]
> - Calcular a raiz (ou zero) de uma função do 1º grau.
> - Determinar os intervalos em que a função é positiva ou negativa.
> - Resolver inequações do 1º grau, inclusive produtos e quocientes.

## Raiz da função

A **raiz** ou **zero** de f é o valor de x que anula a função, isto é, f(x) = 0. Na função afim:

    ax + b = 0   leva a   x = −b/a

Graficamente, a raiz é a abscissa do ponto em que a reta **corta o eixo x**, o ponto (−b/a, 0). Como a ≠ 0, a raiz existe e é única.

> [!resolvido] Raiz com coeficientes fracionários
> Encontre o zero de f(x) = (3/4)x − 6.
> Igualamos a zero: (3/4)x = 6.
> Multiplicando os dois lados por 4/3: x = 6 · 4/3 = 8.
> Conferência: (3/4) · 8 − 6 = 0.
> Resposta: a raiz é x = 8.

A raiz também serve para descobrir um coeficiente. Se x = 5 é raiz de g(x) = mx − 15, então 5m − 15 = 0 e m = 3.

Não confunda a raiz com o coeficiente linear. O coeficiente b é a ordenada do corte no eixo y, em x = 0, e a raiz é a abscissa do corte no eixo x. Em f(x) = 2x − 6, b = −6 e a raiz é 3.

## Sinal conforme o coeficiente angular

A função muda de sinal exatamente na raiz. O lado em que ela é positiva depende de a.

### Coeficiente angular positivo

Se a > 0, a reta **sobe**. À esquerda da raiz ela está abaixo do eixo x, e à direita está acima:

- f(x) < 0 para x < −b/a;
- f(x) = 0 para x = −b/a;
- f(x) > 0 para x > −b/a.

### Coeficiente angular negativo

Se a < 0, a reta **desce**. Os sinais se invertem:

- f(x) > 0 para x < −b/a;
- f(x) = 0 para x = −b/a;
- f(x) < 0 para x > −b/a.

A figura compara as duas situações com a mesma raiz x = 2.

```grafico Duas retas com raiz em x = 2 e inclinações opostas
{"tipo": "funcao", "titulo": "Sinal antes e depois da raiz", "eixoX": "x", "eixoY": "y", "dominio": [-1, 5], "funcoes": [{"expr": "x - 2", "rotulo": "crescente: x − 2"}, {"expr": "4 - 2*x", "rotulo": "decrescente: 4 − 2x"}], "pontos": [{"x": 2, "y": 0, "rotulo": "raiz"}]}
```

Observando a figura, à direita de 2 a reta crescente é positiva e a decrescente é negativa. À esquerda ocorre o contrário.

A regra para memorizar é curta: à direita da raiz, a função tem o mesmo sinal de a, e à esquerda tem o sinal contrário.

O esquema seguinte organiza o método.

```mermaid Método para estudar o sinal da função afim
flowchart TD
  A["Calcule a raiz −b/a"] --> B{"a é positivo?"}
  B -- "Sim" --> C["Negativa antes, positiva depois"]
  B -- "Não" --> D["Positiva antes, negativa depois"]
```

> [!resolvido] Sinal de uma função decrescente
> Para quais valores de x a função h(x) = 10 − 4x é negativa?
> A raiz sai de 10 − 4x = 0, logo x = 2,5.
> Como a = −4 é negativo, a função é positiva antes da raiz e negativa depois.
> Resposta: h(x) < 0 para x > 2,5.

## Inequações do 1º grau

Resolver f(x) > 0 equivale a achar o intervalo em que a função é positiva. Pela álgebra, isolamos x, com uma regra essencial: ao **multiplicar ou dividir por número negativo**, o sinal da desigualdade se inverte.

> [!resolvido] Inequação com troca de sinal
> Resolva 7 − 3x ≥ 19.
> Subtraindo 7: −3x ≥ 12.
> Dividindo por −3 e invertendo o sinal: x ≤ −4.
> Resposta: x ≤ −4. O valor x = −5 serve, pois 7 + 15 = 22 ≥ 19.

> [!pegadinha] Esquecer de inverter a desigualdade
> Quem divide −3x ≥ 12 por −3 e mantém o sinal chega a x ≥ −4, o contrário do correto. Testar um número no resultado evita o erro.

### Produto e quociente

Em um produto ou quociente de funções afins, estude o sinal de cada fator e combine pela regra dos sinais. Os valores que anulam o denominador ficam sempre fora da solução.

Para resolver (x − 1)(x − 4) ≤ 0, as raízes são 1 e 4. O quadro de sinais abaixo organiza os fatores.

| Intervalo | x < 1 | 1 < x < 4 | x > 4 |
| --- | --- | --- | --- |
| x − 1 | − | + | + |
| x − 4 | − | − | + |
| Produto | + | − | + |

O produto é negativo ou nulo em [1, 4], com as raízes incluídas, porque o sinal da inequação é "≤".

> [!resolvido] Quociente com denominador
> Resolva (2x − 6)/(x + 1) > 0.
> Raiz do numerador: x = 3. Valor que zera o denominador: x = −1.
> Para x < −1, numerador e denominador são negativos, e o quociente é positivo.
> Entre −1 e 3, o numerador é negativo e o denominador positivo: quociente negativo.
> Para x > 3, os dois são positivos.
> Resposta: x < −1 ou x > 3.

## Problemas em contexto

Em um modelo de lucro, o sinal separa prejuízo de ganho. Se uma cantina tem L(n) = 6n − 900, com n o número de refeições vendidas, a raiz é n = 150. Abaixo disso há prejuízo, e acima há lucro. Como n é um número natural, o primeiro valor com lucro é n = 151.

Se um reservatório tem V(t) = 5000 − 250t litros, ele se esvazia em t = 20 minutos. Há água, V(t) > 0, para 0 ≤ t < 20.

Outro caso comum é perguntar quando uma grandeza ainda está acima de um limite mínimo. Se a norma interna exige pelo menos 1500 litros no mesmo reservatório, resolvemos 5000 − 250t ≥ 1500. Daí −250t ≥ −3500 e t ≤ 14. A troca de sentido aconteceu porque dividimos por −250. Durante os primeiros 14 minutos, a exigência é cumprida.

Para comparar duas grandezas, estude o sinal da diferença. Se uma viatura gasta C₁(d) = 40 + 2d reais por deslocamento de d quilômetros e outra gasta C₂(d) = 100 + 1,5d, a diferença C₁ − C₂ = 0,5d − 60 tem raiz em d = 120. A primeira é mais barata para d < 120, os custos empatam em 120 e a segunda passa a ser mais barata acima disso.

### Inequações duplas e sistemas

Uma desigualdade dupla, como −1 < 2x + 3 ≤ 11, se resolve aplicando a mesma operação às três partes. Subtraindo 3, obtemos −4 < 2x ≤ 8. Dividindo por 2, que é positivo, −2 < x ≤ 4. Em um sistema de inequações, resolve-se cada uma separadamente e toma-se a interseção das soluções. Com x > −1 e x ≤ 6, a solução é o intervalo (−1, 6].

## Mapa da seção

A tabela seguinte resume o sinal em cada caso.

| Caso | x < raiz | x = raiz | x > raiz |
| --- | --- | --- | --- |
| a > 0 | f(x) < 0 | f(x) = 0 | f(x) > 0 |
| a < 0 | f(x) > 0 | f(x) = 0 | f(x) < 0 |

### Para fixar

- A raiz da função afim é x = −b/a, ponto em que a reta corta o eixo x.
- À direita da raiz o sinal é o de a, e à esquerda é o contrário.
- Dividir uma desigualdade por número negativo inverte o seu sentido.
- Em produto ou quociente, monte o quadro de sinais com todas as raízes.
- Zeros do denominador nunca entram na solução.
- Em problemas reais, confira se a variável aceita apenas inteiros ou valores não negativos.
