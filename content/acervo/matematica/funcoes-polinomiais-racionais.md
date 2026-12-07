---
id: "matematica/funcoes-polinomiais-racionais"
titulo: "Funções polinomiais de grau maior que 2 e funções racionais"
objetivo: "Dividir e fatorar polinômios, relacionar raízes e coeficientes e analisar domínio, assíntotas e sinal de funções racionais."
materias: ["matematica"]
base: [{"complemento": "mat-complementos-edital.md", "parte": "5. Funções polinomiais de grau 3 ou mais (item 4.4)"}, {"complemento": "mat-complementos-edital.md", "parte": "6. Funções racionais (item 4.5)"}]
edital: ["geral:4.4", "geral:4.5"]
prerequisitos: ["matematica/funcao-quadratica-raizes"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 5 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-key-concepts — consultado em 2026-11-25", "Complemento autoral MentorIA, partes 5 a 7 — content/complements/mat-complementos-edital.md — consultado em 2026-11-25"]
notas: "Base é complemento autoral (adaptado). Questões do trecho matematica/c02/s01 estão majoritariamente classificadas em MMC/MDC; só 3 resolvidas por esta seção (fórmulas em imagem, lidas no banco local)."
---
Polinômios de grau três ou maior e quocientes de polinômios completam o estudo das funções algébricas. Eles aparecem em modelos de volume, de concentração e de custo médio.

As provas pedem resto de divisão, raízes e fatoração, relações entre raízes e coeficientes, domínio de frações algébricas e assíntotas. Relembre que raiz de uma função é um valor de x que a anula.

> [!objetivos]
> - Aplicar o teorema do resto e o dispositivo de Briot-Ruffini.
> - Encontrar raízes racionais, fatorar e usar as relações de Girard.
> - Descrever o gráfico de uma função polinomial pelas raízes e pelo termo líder.
> - Determinar domínio, zeros e assíntotas de funções racionais.

## Polinômios e divisão

Um **polinômio** de grau n é uma expressão

    P(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀,   com aₙ ≠ 0

O número aₙ é o **coeficiente líder** e a₀ é o **termo independente**. A função x → P(x) é a **função polinomial**. Substituindo x por um número obtemos o **valor numérico**. Em particular, P(0) = a₀ e P(1) é a soma de todos os coeficientes.

Dois polinômios são **idênticos** quando têm os mesmos coeficientes, termo a termo. Se a(x − 1) + b(x + 2) é idêntico a 3x + 3, então a + b = 3 e −a + 2b = 3, o que dá b = 2 e a = 1. No produto, os graus se somam. Na soma, o grau não passa do maior dos dois.

Dividir P(x) por D(x) é achar quociente Q(x) e resto R(x) com

    P(x) = D(x) · Q(x) + R(x),   com R = 0 ou grau de R menor que grau de D

Quando R = 0, P é **divisível** por D.

### Teorema do resto e de D'Alembert

O **teorema do resto** diz que o resto da divisão de P(x) por (x − a) é **P(a)**. Com divisor (mx + n), o resto é P(−n/m). Já o **teorema de D'Alembert** afirma que P é divisível por (x − a) exatamente quando P(a) = 0. Em resumo, **a é raiz** equivale a **(x − a) ser fator**.

> [!resolvido] Resto sem dividir
> Qual é o resto da divisão de P(x) = x⁵⁰ − 3x + 2 por (x + 1)?
> A raiz do divisor é −1.
> P(−1) = (−1)⁵⁰ − 3(−1) + 2 = 1 + 3 + 2 = 6.
> Resposta: o resto é 6.

Para o divisor (x + 1), substitui-se x = −1, e não x = 1, pois o número a usar é a raiz do divisor.

Quando o divisor tem grau 2, o resto tem grau no máximo 1, ou seja, R(x) = ax + b. Se P deixa resto 3 na divisão por (x − 1) e resto −3 na divisão por (x + 2), então o resto por (x − 1)(x + 2) satisfaz a + b = 3 e −2a + b = −3. Resulta a = 2 e b = 1, logo R(x) = 2x + 1.

### Dispositivo de Briot-Ruffini

O dispositivo divide P por (x − a) usando só os coeficientes. Escreve-se a à esquerda e todos os coeficientes à direita, inclusive os zeros. Baixa-se o primeiro, multiplica-se por a, soma-se ao coeficiente seguinte e repete-se. O último número é o resto, e os anteriores são os coeficientes do quociente, com grau uma unidade menor.

> [!resolvido] Divisão por Briot-Ruffini
> Divida P(x) = 3x³ − 5x² + 0x − 7 por (x − 2).
> Os coeficientes são 3, −5, 0 e −7, e a = 2.
> Baixamos 3. Depois: 3 · 2 − 5 = 1; 1 · 2 + 0 = 2; 2 · 2 − 7 = −3.
> Quociente: 3x² + x + 2. Resto: −3.
> Conferência: P(2) = 24 − 20 − 7 = −3.
> Resposta: Q(x) = 3x² + x + 2 e R = −3.

## Raízes, fatoração e relações de Girard

O **teorema fundamental da álgebra** garante que um polinômio de grau n ≥ 1 tem exatamente n raízes complexas, contando repetições. Número complexo é o da forma a + b·i, com a e b reais e i a unidade imaginária (i² = −1); os reais são o caso b = 0. Uma quadrática de Δ < 0, como x² − 2x + 2, não tem raiz real, mas tem as raízes complexas 1 + i e 1 − i. Disso se tiram consequências úteis:

- a forma fatorada é P(x) = aₙ(x − r₁)(x − r₂)…(x − rₙ);
- polinômios de coeficientes reais têm raízes complexas aos pares conjugados, como 1 + i e 1 − i;
- um polinômio real de grau ímpar tem ao menos uma raiz real;
- a **multiplicidade** de r é quantas vezes o fator (x − r) aparece.

O **teorema das raízes racionais** ajuda a testar candidatos. Se os coeficientes são inteiros e p/q, fração irredutível, é raiz, então p divide o termo independente e q divide o coeficiente líder. Se o líder é 1, as raízes racionais são inteiras e divisoras do termo independente.

> [!resolvido] Resolvendo uma equação cúbica
> Resolva 2x³ − 3x² − 11x + 6 = 0.
> Candidatos: ±1, ±2, ±3, ±6, ±1/2 e ±3/2.
> P(3) = 54 − 27 − 33 + 6 = 0, logo 3 é raiz.
> Por Briot-Ruffini, o quociente é 2x² + 3x − 2 = (2x − 1)(x + 2).
> Resposta: raízes 3, 1/2 e −2, e P(x) = 2(x − 3)(x − 1/2)(x + 2).

As **relações de Girard** ligam raízes e coeficientes. A tabela abaixo traz o grau 3 e o grau 4; os sinais se alternam.

| Expressão das raízes | Grau 3: ax³ + bx² + cx + d | Grau 4: ax⁴ + bx³ + cx² + dx + e |
| --- | --- | --- |
| Soma | −b/a | −b/a |
| Soma dos produtos dois a dois | c/a | c/a |
| Soma dos produtos três a três | −d/a (o produto) | −d/a |
| Produto das quatro raízes | não se aplica | e/a |

Para x³ − 6x² + 11x − 6, de raízes 1, 2 e 3, a soma é 6, a soma dos pares é 11 e o produto é 6.

> [!resolvido] Quadrados e inversos das raízes
> As raízes de x³ − 7x² + 14x − 8 são r, s e t. Calcule r² + s² + t² e 1/r + 1/s + 1/t.
> Girard: soma 7, soma dos pares 14, produto 8.
> Quadrados: 7² − 2 · 14 = 49 − 28 = 21.
> Inversos: soma dos pares sobre o produto, 14/8 = 7/4.
> Resposta: 21 e 7/4.

> [!pegadinha] Divida pelo coeficiente líder
> A soma das raízes de 2x³ − 8x² + x − 5 é 8/2 = 4, e não 8. Em todas as relações, divide-se por a.

Raízes em progressão aritmética podem ser escritas como r − d, r e r + d. Em x³ − 12x² + 44x − 48 = 0, a soma 3r = 12 dá r = 4, e o quociente x² − 8x + 12 fornece 2 e 6. As raízes são 2, 4 e 6.

## Gráfico das funções polinomiais

O domínio é ℝ e a curva é contínua, sem saltos nem bicos. Ela corta o eixo y em (0, a₀) e o eixo x nas raízes reais. Para valores muito grandes de |x|, manda o termo de maior grau.

| Grau | aₙ > 0 | aₙ < 0 |
| --- | --- | --- |
| Ímpar | Começa embaixo e termina em cima | Começa em cima e termina embaixo |
| Par | Sobe nas duas pontas | Desce nas duas pontas |

Numa raiz de **multiplicidade ímpar**, o gráfico atravessa o eixo e o sinal troca. Numa de **multiplicidade par**, ele toca o eixo e volta, sem trocar de sinal. A figura mostra P(x) = (x − 1)²(x + 2).

```grafico Raiz dupla toca o eixo e raiz simples atravessa
{"tipo": "funcao", "titulo": "P(x) = (x − 1)²(x + 2)", "eixoX": "x", "eixoY": "P(x)", "dominio": [-2.6, 2.4], "funcoes": [{"expr": "(x - 1)**2 * (x + 2)", "rotulo": "P(x)"}], "pontos": [{"x": -2, "y": 0, "rotulo": "atravessa"}, {"x": 1, "y": 0, "rotulo": "toca"}]}
```

Um polinômio de grau n tem no máximo n raízes reais e no máximo n − 1 pontos de máximo ou mínimo locais.

## Funções racionais

Uma **função racional** é f(x) = P(x)/Q(x), com P e Q polinômios e Q não nulo. O **domínio** exclui os zeros de Q. Os **zeros** de f são raízes de P que não anulam Q. Em f(x) = (x + 1)/(x² − 5x + 6), o denominador (x − 2)(x − 3) exclui 2 e 3.

### Assíntotas e furos

**Assíntota** é uma reta de que a curva se aproxima indefinidamente. A **vertical** x = a aparece quando a é zero de Q que não é cancelado por P. A **horizontal** depende da comparação dos graus.

| Graus de P e Q | Comportamento quando x cresce em módulo |
| --- | --- |
| Grau de P menor | Assíntota y = 0 |
| Graus iguais | y = razão dos coeficientes líderes |
| P com um grau a mais | Assíntota oblíqua, o quociente da divisão |
| P com dois graus ou mais | Não há assíntota horizontal nem oblíqua |

Quando um fator (x − a) se cancela por completo, surge um **furo** em x = a, e não uma assíntota. A função (x² − 1)/(x − 1) é a reta y = x + 1 sem o ponto (1, 2).

> [!resolvido] Assíntota oblíqua
> Encontre as assíntotas de f(x) = (x² + x − 2)/(x − 3).
> O denominador zera em 3, e o numerador vale 10 nesse ponto: x = 3 é vertical.
> Dividindo: x² + x − 2 = (x − 3)(x + 4) + 10.
> Então f(x) = x + 4 + 10/(x − 3).
> Resposta: assíntotas x = 3 e y = x + 4.

Mesmo depois de simplificar, o valor cancelado segue fora do domínio, e ele não gera assíntota vertical.

### Função recíproca e função homográfica

A função **f(x) = 1/x** tem domínio e imagem ℝ − {0}. O gráfico é uma hipérbole com ramos no 1º e no 3º quadrantes, ímpar, decrescente em cada ramo, com assíntotas nos eixos. A **função homográfica** é (ax + b)/(cx + d), com c ≠ 0 e ad − bc ≠ 0. Ela tem assíntota vertical x = −d/c, horizontal y = a/c, domínio sem −d/c e imagem sem a/c.

```grafico Ramos de f(x) = 2 + 5/(x − 1)
{"tipo": "funcao", "titulo": "Ramo à direita de x = 1", "eixoX": "x", "eixoY": "f(x)", "dominio": [1.5, 8], "funcoes": [{"expr": "2 + 5/(x - 1)", "rotulo": "f(x)"}, {"expr": "2 + 0*x", "rotulo": "assíntota y = 2"}], "pontos": [{"x": 2, "y": 7, "rotulo": "(2, 7)"}, {"x": 6, "y": 3, "rotulo": "(6, 3)"}]}
```

> [!resolvido] Estudo completo de uma homográfica
> Analise f(x) = (2x + 3)/(x − 1).
> Como 2x + 3 = 2(x − 1) + 5, f(x) = 2 + 5/(x − 1).
> Assíntotas x = 1 e y = 2. Zero em x = −3/2 e f(0) = −3.
> Sinal: f é positiva para x < −3/2 ou x > 1 e negativa entre esses valores.
> Inversa: f⁻¹(x) = (x + 3)/(x − 2).
> Resposta: domínio ℝ − {1} e imagem ℝ − {2}.

Uma translação ajuda a esboçar. O gráfico de 1/(x − 2) + 3 é o de 1/x deslocado 2 unidades para a direita e 3 para cima.

## Mapa da seção

| Tema | Ferramenta principal |
| --- | --- |
| Resto por (x − a) | P(a) |
| Fator (x − a) | P(a) = 0 |
| Divisão rápida | Briot-Ruffini |
| Raízes racionais | p divide a₀ e q divide aₙ |
| Raízes e coeficientes | Girard |
| Domínio racional | Excluir zeros do denominador |
| Assíntota horizontal | Comparar graus |

### Para fixar

- O resto da divisão de P(x) por (x − a) é P(a).
- a é raiz de P exatamente quando (x − a) é fator de P.
- Em grau 3, soma das raízes é −b/a, soma dos pares é c/a e produto é −d/a.
- Raiz de multiplicidade par toca o eixo; de multiplicidade ímpar, atravessa.
- Raízes complexas de polinômio real aparecem em pares conjugados.
- Em função racional, o domínio exclui os zeros do denominador, mesmo após simplificar.
- Graus iguais dão assíntota horizontal igual à razão dos líderes.
- Fator cancelado por completo gera furo, e não assíntota vertical.
