---
id: "matematica/funcao-constante-identidade-linear"
titulo: "Função constante, identidade e linear"
objetivo: "Distinguir as funções constante, identidade e linear pela lei e pelo gráfico e relacionar a função linear à proporcionalidade direta."
materias: ["matematica"]
base: [{"aula": "matematica/a10", "paginas": "32-44"}]
edital: ["geral:4.2", "pcpe:6"]
prerequisitos: ["matematica/funcao-afim"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 4 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos."
---
Três funções muito simples aparecem o tempo todo em gráficos e tabelas: a que não muda, a que devolve o próprio número e a que multiplica o número por um fator fixo. Todas têm gráfico em forma de reta.

As provas pedem que se reconheça cada uma pela expressão e pelo desenho, sem confundir as definições. Relembre que a função afim tem a forma f(x) = ax + b, em que a é o coeficiente angular e b é a ordenada do ponto em que a reta corta o eixo y.

> [!objetivos]
> - Construir o gráfico de uma reta com dois pontos bem escolhidos.
> - Identificar as funções constante, identidade e linear e seus domínios e imagens.
> - Reconhecer a proporcionalidade direta em situações do cotidiano.

## Construindo o gráfico de uma reta

Dois pontos determinam uma única reta. Por isso, para desenhar o gráfico de uma função do 1º grau, não é preciso uma tabela extensa. Escolha dois valores de x, calcule os valores de y, marque os pontos e trace a reta que passa por eles.

Os pontos de corte com os eixos são os mais práticos:

1. faça x = 0 para achar o corte no eixo y;
2. faça y = 0 para achar o corte no eixo x;
3. marque os dois pontos e una-os, prolongando a reta.

> [!resolvido] Reta pelos cortes nos eixos
> Construa o gráfico de y = −3x + 12.
> Com x = 0, y = 12, o que dá o ponto (0, 12).
> Com y = 0, temos −3x + 12 = 0, logo x = 4 e o ponto é (4, 0).
> Como a = −3 < 0, a reta desce da esquerda para a direita, o que confere com os pontos.
> Resposta: a reta passa por (0, 12) e (4, 0).

Antes de desenhar, o sinal de a e o valor de b já antecipam o aspecto da reta. Se o gráfico obtido contradiz o sinal de a, houve erro de conta. Quando a reta passa pela origem, os dois cortes coincidem. Nesse caso, escolha um segundo valor de x, como x = 2.

Para ler uma lei a partir do desenho, faça o caminho contrário. Em um gráfico que corta o eixo y em (0, 5) e o eixo x em (−5, 0), temos b = 5 e a = (5 − 0)/(0 − (−5)) = 1. A lei é y = x + 5. Para conferir um ponto, basta substituir: (3, 8) está na reta, e (3, 9) não está.

## Função constante

A **função constante** atribui a todo x o mesmo número k:

    f(x) = k

Ela corresponde a a = 0 na expressão ax + b. Por isso não é função do 1º grau: os livros que exigem a ≠ 0 na função afim não a chamam de afim; outros a incluem como caso particular da afim. O gráfico é uma **reta horizontal**, paralela ao eixo x, na altura k. O domínio é ℝ e a **imagem é o conjunto {k}**, com um único elemento.

Uma taxa de inscrição de R$ 80, cobrada de qualquer candidato, independentemente da idade, é um exemplo. A função "idade → taxa" vale sempre 80.

Três consequências são cobradas com frequência:

- a função constante **não é injetora**, pois todos os elementos têm a mesma imagem;
- ela não é sobrejetora em ℝ, porque só atinge um número;
- ela não é crescente nem decrescente.

Se k = 0, o gráfico coincide com o eixo x, e todos os números do domínio são raízes. Se k ≠ 0, a função não tem raiz.

> [!pegadinha] Reta vertical não é função constante
> A equação y = 4 é função constante. A equação x = 4 é uma reta vertical, que não representa função de x, porque x = 4 teria infinitas imagens.

## Função identidade

A **função identidade** devolve o próprio número recebido:

    f(x) = x

Aqui a = 1 e b = 0. O gráfico é a **bissetriz dos quadrantes ímpares** (1º e 3º), uma reta que passa pela origem fazendo 45° com o eixo x. Domínio e imagem são ℝ. A função é crescente, bijetora e ímpar. Além disso, é a própria inversa, e seu gráfico é a reta y = x, o eixo de simetria entre uma função e a sua inversa.

A **bissetriz dos quadrantes pares** é a reta y = −x. Ela é uma função linear com a = −1, e não a identidade.

> [!resolvido] Reconhecendo uma identidade escondida
> Simplifique f(x) = (3x + 9)/3 − 3 e diga qual é a função.
> Dividindo cada parcela por 3: (3x)/3 + 9/3 = x + 3.
> Subtraindo 3: f(x) = x + 3 − 3 = x.
> Resposta: é a função identidade.

## Função linear

A **função linear** é a função afim com termo independente nulo:

    f(x) = a·x,   com a ≠ 0

Há divergência entre autores: alguns admitem a = 0 (a função nula f(x) = 0 seria então também linear). Aqui se adota a ≠ 0, como na função afim do 1º grau.

O gráfico é uma reta que **sempre passa pela origem** (0, 0). Se a > 0, ela ocupa o 1º e o 3º quadrantes e cresce. Se a < 0, ocupa o 2º e o 4º e decresce. A identidade é o caso particular a = 1.

A figura abaixo compara as três funções.

```grafico Constante, identidade e linear no mesmo plano
{"tipo": "funcao", "titulo": "Três tipos de reta", "eixoX": "x", "eixoY": "y", "dominio": [-3, 3], "funcoes": [{"expr": "2 + 0*x", "rotulo": "constante y = 2"}, {"expr": "x", "rotulo": "identidade y = x"}, {"expr": "-2*x", "rotulo": "linear y = −2x"}], "pontos": [{"x": 0, "y": 0, "rotulo": "origem"}]}
```

No gráfico acima, só a constante não passa pela origem, e a linear de coeficiente negativo é a única que desce.

### Proporcionalidade direta

Na função linear, y é **diretamente proporcional** a x: dobrar x dobra y, e a razão y/x é constante e igual a a. A função linear também satisfaz f(x + z) = f(x) + f(z), propriedade que a função afim com b ≠ 0 não tem.

> [!resolvido] Consumo proporcional
> Uma motobomba gasta 18 litros de combustível em 4 horas, em ritmo constante. Escreva a função do consumo e calcule o gasto em 7 horas.
> A razão é a = 18/4 = 4,5 litros por hora, logo C(t) = 4,5t.
> Para t = 7: C(7) = 4,5 · 7 = 31,5.
> Resposta: C(t) = 4,5t e o gasto é de 31,5 litros.

> [!pegadinha] Afim não é proporcional
> Se há parte fixa, como em y = 4,5x + 10, y não é diretamente proporcional a x, ainda que o gráfico seja uma reta. Dobrar x não dobra y.

Para reconhecer a proporcionalidade em uma tabela, calcule y/x em cada coluna (com x ≠ 0). Quocientes iguais indicam função linear.

| x | 2 | 5 | 8 |
| --- | --- | --- | --- |
| y | 14 | 35 | 56 |
| y/x | 7 | 7 | 7 |

Na tabela, a razão constante 7 indica y = 7x.

## Mapa da seção

A tabela abaixo diferencia as três funções.

| Função | Lei | Gráfico | Imagem |
| --- | --- | --- | --- |
| Constante | f(x) = k | Reta horizontal | {k} |
| Identidade | f(x) = x | Bissetriz do 1º e 3º quadrantes | ℝ |
| Linear | f(x) = ax, a ≠ 0 | Reta pela origem | ℝ |
| Afim (1º grau) | f(x) = ax + b, a ≠ 0 | Reta inclinada que corta (0, b) | ℝ |

### Para fixar

- Para traçar uma reta, bastam dois pontos, em geral os cortes com os eixos.
- A função constante f(x) = k tem gráfico horizontal e imagem {k}.
- Reta vertical x = c não é gráfico de função.
- A identidade f(x) = x é a bissetriz dos quadrantes ímpares.
- A função linear f(x) = ax passa sempre pela origem.
- Função linear representa proporcionalidade direta; com termo fixo diferente de zero, a proporcionalidade se perde.
