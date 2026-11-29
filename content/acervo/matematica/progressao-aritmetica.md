---
id: "matematica/progressao-aritmetica"
titulo: "Progressão aritmética"
objetivo: "Calcular razão, termos, interpolações e somas em progressões aritméticas e resolver problemas contextualizados."
materias: ["matematica"]
base: [{"aula": "matematica/a14", "paginas": "10-20"}]
edital: ["geral:1.9", "pcpe:8"]
prerequisitos: ["matematica/sequencias-numericas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 13 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-key-concepts — consultado em 2026-11-25"]
notas: ""
---
Uma progressão aritmética é uma sequência em que se soma sempre o mesmo número para passar de um termo ao seguinte. Ela descreve metas que aumentam em quantidade fixa, parcelas que diminuem de modo uniforme e pilhas em degraus.

É o tipo de sequência mais cobrado. As provas pedem um termo, a razão, a quantidade de termos ou a soma de muitos termos. Relembre que aₙ indica o termo da posição n.

> [!objetivos]
> - Identificar uma PA, sua razão e sua classificação.
> - Usar a fórmula do termo geral e relacionar dois termos quaisquer.
> - Aplicar as propriedades de três termos e dos termos equidistantes.
> - Interpolar meios e somar os n primeiros termos.

## Conceito e razão

Uma sequência é uma **progressão aritmética (PA)** quando a diferença entre cada termo e o anterior é constante. Essa diferença é a **razão r**:

    r = aₙ − aₙ₋₁

Para achar a razão, subtraia de um termo o seu antecessor. Em (3, 10, 17, 24), r = 7. Em (50, 44, 38), r = −6.

A classificação depende do sinal de r:

| Razão | Classificação | Exemplo |
| --- | --- | --- |
| r > 0 | Crescente | (2, 5, 8, 11) |
| r < 0 | Decrescente | (20, 15, 10, 5) |
| r = 0 | Constante | (4, 4, 4, 4) |

A letra usada é só convenção: (b₁, b₂, b₃, …) funciona do mesmo modo. Dizemos que cada termo subsequente é obtido do anterior pela soma de r, inclusive quando r é negativa, caso em que, na prática, subtraímos.

Para testar se uma lista é uma PA, calcule todas as diferenças entre vizinhos. Em (2, 5, 8, 12), as diferenças são 3, 3 e 4, e a lista não é PA. A razão também pode ser fracionária: em (1, 3/2, 2, 5/2), r = 1/2.

## Termo geral

Partindo de a₁ e somando r repetidas vezes, chegamos a:

    aₙ = a₁ + (n − 1) · r

Há n − 1 saltos do primeiro até o termo n. A fórmula mostra que aₙ varia como uma função afim de n.

> [!resolvido] Calculando um termo distante
> Em uma PA com a₁ = 8 e r = 5, qual é o 40º termo?
> a₄₀ = 8 + (40 − 1) · 5.
> a₄₀ = 8 + 39 · 5 = 8 + 195.
> Resposta: 203.

Para relacionar dois termos quaisquer, usa-se:

    aₙ = aₖ + (n − k) · r

> [!resolvido] Dois termos conhecidos
> Em uma PA, a₄ = 17 e a₁₁ = 52. Determine a razão e o primeiro termo.
> a₁₁ = a₄ + 7r, então 52 = 17 + 7r e r = 5.
> a₄ = a₁ + 3r, então 17 = a₁ + 15 e a₁ = 2.
> Resposta: r = 5 e a₁ = 2.

Entre o 4º e o 11º termo há 7 saltos, e não 8. Na fórmula do termo geral, multiplicar r por n, em vez de n − 1, é o erro mais comum.

A mesma fórmula conta termos. Os múltiplos de 7 entre 100 e 500 formam uma PA que começa em 105 e termina em 497. De 497 = 105 + (n − 1) · 7 vem n − 1 = 56 e n = 57.

## Propriedades

### Três termos consecutivos

O termo do meio é a **média aritmética** dos vizinhos. Se (x, y, z) é PA, então y = (x + z)/2. Em problemas com soma, é conveniente escrever os três termos como:

    y − r,  y,  y + r

A soma é 3y, e a razão desaparece dela.

> [!resolvido] Lados em progressão
> Os lados de um triângulo estão em PA, o perímetro é 36 cm e o maior lado mede 15 cm. Quais são os lados?
> Escrevendo y − r, y e y + r, a soma é 3y = 36, logo y = 12.
> O maior é y + r = 15, então r = 3.
> Resposta: 9 cm, 12 cm e 15 cm.

Para cinco termos, use y − 2r, y − r, y, y + r e y + 2r. O valor de x que torna (x + 1, 2x + 3, 4x + 1) uma PA satisfaz 2(2x + 3) = (x + 1) + (4x + 1), isto é, 4x + 6 = 5x + 2, e x = 4. A sequência é (5, 11, 17).

### Termos equidistantes

Termos à mesma distância dos extremos têm a **mesma soma**. Em geral, se m + n = p + q, então aₘ + aₙ = a_p + a_q. Em (4, 7, 10, 13, 16, 19), 4 + 19 = 7 + 16 = 10 + 13 = 23.

Uma consequência: em quantidade ímpar de termos, o termo central é a média de todos.

## Interpolação aritmética

**Interpolar** k meios entre dois números é construir uma PA que começa no primeiro, termina no segundo e tem k termos entre eles. O total de termos é k + 2. A razão é:

    r = (último − primeiro)/(k + 1)

> [!resolvido] Interpolando meios
> Interpole 5 meios aritméticos entre 6 e 42.
> Há 7 termos e 6 saltos.
> r = (42 − 6)/6 = 6.
> A sequência é (6, 12, 18, 24, 30, 36, 42).
> Resposta: os meios são 12, 18, 24, 30 e 36.

> [!pegadinha] Meios e termos
> "Interpolar 5 meios" não é formar uma PA de 5 termos. São 7 termos ao todo. Para saber o sexto termo dessa PA, conte o primeiro: ele é 36.

## Soma dos n primeiros termos

Na PA (1, 2, 3, …, 100), formamos 50 pares de soma 101, o que dá 5050. O mesmo raciocínio gera a fórmula:

    Sₙ = (a₁ + aₙ) · n/2

Ou, sem conhecer o último termo:

    Sₙ = [2a₁ + (n − 1)r] · n/2

A figura representa a ideia: duas pilhas em escada, encaixadas, formam um retângulo.

```svg Duas escadas iguais formam um retângulo de n por a1 mais an
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="600" height="260" fill="#ffffff"/>
<g fill="#2563eb" stroke="#0e1b2e">
<rect x="150" y="170" width="60" height="30"/>
<rect x="210" y="140" width="60" height="60"/>
<rect x="270" y="110" width="60" height="90"/>
<rect x="330" y="80" width="60" height="120"/>
</g>
<g fill="#e9a90c" stroke="#0e1b2e">
<rect x="150" y="50" width="60" height="120"/>
<rect x="210" y="50" width="60" height="90"/>
<rect x="270" y="50" width="60" height="60"/>
<rect x="330" y="50" width="60" height="30"/>
</g>
<text x="270" y="230" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">n colunas (aqui, n = 4)</text>
<text x="400" y="130" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">altura a1 + an = 5</text>
</svg>
```

Na figura, as colunas azuis têm alturas 1, 2, 3 e 4, e as amarelas completam cada uma até 5. O retângulo tem 4 · 5 = 20 unidades, e a escada vale metade: 10.

> [!resolvido] Soma de uma meta crescente
> Um escritório treina 20 pessoas no primeiro mês e aumenta 6 por mês. Quantas pessoas treina em 12 meses?
> a₁₂ = 20 + 11 · 6 = 86.
> S₁₂ = (20 + 86) · 12/2 = 106 · 6.
> Resposta: 636 pessoas.

Para somar de aₖ até aₘ, use a fórmula com m − k + 1 termos, ou calcule Sₘ − Sₖ₋₁. A soma dos n primeiros ímpares é n², e a dos n primeiros pares positivos é n(n + 1).

Se a soma é dada como Sₙ = n² + 4n, o termo geral sai por diferença: aₙ = Sₙ − Sₙ₋₁ = 2n + 3. Então a₁ = 5, e r = 2.

## Exemplo completo: termo cem e soma de cem termos

Imagine uma PA em que a₁ = 3 e r = 4. O centésimo termo é a₁₀₀ = 3 + 99 · 4 = 399. Para somar os cem primeiros termos, basta usar os extremos: S₁₀₀ = (3 + 399) · 100/2 = 402 · 50 = 20 100. O cálculo termo a termo seria muito mais longo e sujeito a erro.

Se a questão pedir quantos termos são necessários para a soma atingir certo valor, a fórmula da soma gera uma equação do 2º grau em n. Em (2, 5, 8, …), Sₙ = n(3n + 1)/2. Para Sₙ = 155, vem 3n² + n − 310 = 0, com Δ = 3721 = 61². A raiz positiva é n = (−1 + 61)/6 = 10. A outra raiz é negativa e é descartada, porque n conta termos.

Um membro de uma PA pode ser dado por uma condição, como o primeiro termo negativo. Em a₁ = 68 e r = −7, aₙ = 75 − 7n é negativo quando n > 75/7, cerca de 10,7. O primeiro termo negativo é o 11º, a₁₁ = −2.

## Mapa da seção

| Objetivo | Fórmula |
| --- | --- |
| Razão | aₙ − aₙ₋₁ |
| Termo geral | a₁ + (n − 1)r |
| Entre dois termos | aₖ + (n − k)r |
| Meio de três | (x + z)/2 |
| Interpolar k meios | r = diferença/(k + 1) |
| Soma | (a₁ + aₙ)n/2 |

### Para fixar

- Na PA, a diferença entre termos consecutivos é constante.
- r positiva dá PA crescente, negativa dá decrescente e nula dá constante.
- aₙ = a₁ + (n − 1)r tem n − 1 saltos.
- Em três termos de uma PA, o central é a média dos outros dois.
- Termos equidistantes dos extremos têm a mesma soma.
- Interpolar k meios gera k + 2 termos e k + 1 saltos.
- Sₙ = (a₁ + aₙ) · n/2.
