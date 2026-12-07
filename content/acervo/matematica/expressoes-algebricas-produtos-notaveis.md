---
id: "matematica/expressoes-algebricas-produtos-notaveis"
titulo: "Expressões algébricas, produtos notáveis e fatoração"
objetivo: "Operar expressões algébricas, usar produtos notáveis e fatorar para simplificar frações."
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "40-50"}]
edital: ["geral:1.4", "geral:4.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 1.5 Factoring Polynomials — https://openstax.org/books/college-algebra-2e/pages/1-5-factoring-polynomials — consultado em 2026-11-25"]
notas: "O item geral:4.4 (funções polinomiais de grau 3 ou mais) é coberto pela seção própria de funções polinomiais; aqui entram só grau, polinômio e fatoração. A fatoração em primos e MDC/MMC estão na seção de divisibilidade (que também tem a tabela de casos de fatoração no complemento autoral)."
costura: "feita"
origem: [{"trecho": "matematica/a01/s04", "partes": ["Expressões Algébricas e Redução de Termos Semelhantes", "Produtos Notáveis Fundamentais e Identidades Algébricas", "Técnicas Fundamentais de Fatoração Algébrica", "Exercício Resolvido Integrado"]}]
blocos: [{"titulo": "Expressões Algébricas e Redução de Termos Semelhantes", "trecho": "matematica/a01/s04"}, {"titulo": "Produtos Notáveis Fundamentais e Identidades Algébricas", "trecho": "matematica/a01/s04"}, {"titulo": "Técnicas Fundamentais de Fatoração Algébrica", "trecho": "matematica/a01/s04"}, {"titulo": "Exercício Resolvido Integrado", "trecho": "matematica/a01/s04"}]
---
As expressões algébricas usam letras no lugar de números desconhecidos ou variáveis. Com elas escrevemos fórmulas, montamos equações e simplificamos contas longas. Duas ferramentas aceleram o trabalho: os produtos notáveis, que são multiplicações com resultado conhecido, e a fatoração, que faz o caminho inverso.

Nesta seção você aprende a reduzir termos semelhantes, calcular o valor numérico, usar os produtos notáveis, fatorar e simplificar frações algébricas.

> [!objetivos]
> - Classificar expressões e reduzir termos semelhantes.
> - Calcular o valor numérico de uma expressão.
> - Desenvolver e reconhecer os principais produtos notáveis.
> - Fatorar por evidência, agrupamento, quadrados, cubos e trinômios.
> - Simplificar frações algébricas registrando as restrições.

## Expressões Algébricas e Redução de Termos Semelhantes

Uma expressão algébrica combina números (coeficientes), letras (partes literais que representam variáveis) e símbolos operatórios:

### Classificação Estrutural dos Termos
Pela quantidade de termos, a expressão recebe um nome. Todas as formas abaixo são **polinômios**, desde que os expoentes das variáveis sejam naturais.
- **Monômio**: expressão formada por um único termo algébrico (produto de coeficiente e parte literal). Exemplo: `5x²y`.
- **Binômio**: soma ou diferença de dois monômios não semelhantes. Exemplo: `3x + 2y`.
- **Trinômio**: expressão contendo três termos não semelhantes. Exemplo: `x² + 5x + 6`.
- **Polinômio com mais termos**: a partir de quatro termos usa-se apenas o nome geral. Exemplo: `2x³ − 4x² + 3x − 7`.

O **grau** de um monômio é a soma dos expoentes das letras: `5x²y` tem grau 3. O grau de um polinômio é o maior grau entre seus termos. Assim, `2x³ − 4x² + 3x − 7` tem grau 3. A expressão `1/x` não é polinômio, porque o expoente de x é negativo.

### Redução e Soma de Termos Semelhantes
Dois ou mais termos são denominados **semelhantes** se, e somente se, possuírem partes literais rigorosamente idênticas (mesmas variáveis elevadas aos mesmos expoentes):
- Termos semelhantes somam-se ou subtraem-se operando os coeficientes numéricos e mantendo a parte literal inalterada:
  `3xy + 4xy = (3 + 4)xy = 7xy`.
- Termos com partes literais distintas não se combinam: a expressão `x²y + xy` não pode ser reduzida a um único monômio, devendo permanecer sob forma de binômio.

### Valor Numérico de uma Expressão Algébrica
O valor numérico corresponde ao resultado aritmético obtido quando substituímos cada letra por um número real específico:
Exemplo: calcule `E = 3m²n − 4mn² + 5` para `m = −2` e `n = 3`.

1. Substitua com parênteses: `E = 3·(−2)²·3 − 4·(−2)·3² + 5`.
2. Potências: `(−2)² = 4` e `3² = 9`.
3. Produtos: `3·4·3 = 36` e `−4·(−2)·9 = +72`.
4. Soma: `E = 36 + 72 + 5 = 113`.

Os parênteses são essenciais com valores negativos, pois sem eles o sinal escapa da potência.

```mermaid Estrutura do Monomio Algebrico
flowchart LR
    MON["Monomio: 5x² y"]
    MON --> COEF["Coeficiente Numerico: 5"]
    MON --> LIT["Parte Literal: x² y (variaveis e expoentes)"]
```

---

## Produtos Notáveis Fundamentais e Identidades Algébricas

Produtos notáveis são multiplicações de polinômios cujo resultado segue uma fórmula fixa. Reconhecê-las poupa a distributiva termo a termo.

### Quadrados Notáveis
1. **Quadrado da Soma de Dois Termos**:
   `(x + y)² = x² + 2xy + y²`
   "O quadrado do primeiro termo, mais duas vezes o produto do primeiro pelo segundo, mais o quadrado do segundo termo."
   - Aplicação em cálculo mental rápido: `103² = (100 + 3)² = 100² + 2 · 100 · 3 + 3² = 10.000 + 600 + 9 = 10.609`.
2. **Quadrado da Diferença de Dois Termos**:
   `(x - y)² = x² - 2xy + y²`
   "O quadrado do primeiro termo, menos duas vezes o produto do primeiro pelo segundo, mais o quadrado do segundo termo."
   - Aplicação em cálculo mental rápido: `98² = (100 - 2)² = 100² - 2 · 100 · 2 + 2² = 10.000 - 400 + 4 = 9.604`.
3. **Produto da Soma pela Diferença**:
   `(x + y)(x - y) = x² - y²`
   O produto da soma pela diferença resulta na diferença de dois quadrados.
   - Aplicação prática: `105 · 95 = (100 + 5)(100 - 5) = 100² - 5² = 10.000 - 25 = 9.975`.

### Cubos Notáveis
4. **Cubo da Soma de Dois Termos**:
   `(x + y)³ = x³ + 3x²y + 3xy² + y³`
   Os coeficientes numéricos seguem o padrão binomial `1, 3, 3, 1` com todos os sinais positivos.
   - Exemplo com número e incógnita: `(x + 2)³ = x³ + 3 · x² · 2 + 3 · x · 2² + 2³ = x³ + 6x² + 12x + 8`.
5. **Cubo da Diferença de Dois Termos**:
   `(x - y)³ = x³ - 3x²y + 3xy² - y³`
   Os sinais alternam-se rigorosamente: positivo no primeiro termo, negativo no segundo, positivo no terceiro e negativo no quarto.
   - Exemplo com número e incógnita: `(2x - 1)³ = (2x)³ - 3 · (2x)² · 1 + 3 · (2x) · 1² - 1³ = 8x³ - 12x² + 6x - 1`.

### Quadrado da Soma de Três Termos
Quando há três parcelas, aparecem os três quadrados e os três produtos dois a dois.
- **Fórmula Formal**: `(x + y + z)² = x² + y² + z² + 2(xy + xz + yz)`.
- O desenvolvimento equivale à soma dos quadrados de cada termo isolado adicionada ao dobro de todos os produtos combinados dois a dois.
- Exemplo de aplicação: se `x + y + z = 12` e `x² + y² + z² = 56`, calcule `xy + xz + yz`.
  - Pela fórmula: `12² = 56 + 2(xy + xz + yz)`.
  - `144 − 56 = 88`, logo `xy + xz + yz = 44`.
- Com sinais negativos, a mesma fórmula vale, desde que cada termo leve o seu sinal: `(x − y + z)² = x² + y² + z² − 2xy + 2xz − 2yz`.

### Soma e diferença de dois cubos
Estas identidades ligam a soma e a diferença de dois cubos a produtos de um binômio por um trinômio. Servem para multiplicar e, lidas ao contrário, para fatorar. Alguns materiais de concurso as chamam de "produtos de Warring"; o nome usual nos livros é simplesmente soma e diferença de dois cubos.
- **Soma de dois cubos**:
  `(x + y)(x² - xy + y²) = x³ + y³`.
- **Diferença de dois cubos**:
  `(x - y)(x² + xy + y²) = x³ - y³`.

```mermaid Resumo de Produtos Notaveis
flowchart TD
    PN["Produtos Notaveis Fundamentais"]
    PN --> QUAD["Quadrados: (x±y)² = x² ± 2xy + y²"]
    PN --> DIFQ["Diferenca de Quadrados: (x+y)(x-y) = x² - y²"]
    PN --> CUB["Cubos: (x±y)³ = x³ ± 3x²y + 3xy² ± y³"]
    PN --> TRIN["Tres Termos: (x+y+z)² = x²+y²+z² + 2(xy+xz+yz)"]
    PN --> WARR["Soma e diferença de cubos: x³±y³ = (x±y)(x²∓xy+y²)"]
```

> [!bizu]
> Em frações, a soma e a diferença de cubos permitem cancelar. Em `(x³ − 27)/(x − 3)`, o numerador é `(x − 3)(x² + 3x + 9)`. A fração vale `x² + 3x + 9`, para `x ≠ 3`.

---

## Técnicas Fundamentais de Fatoração Algébrica

Fatorar é escrever uma expressão como produto de fatores. É o inverso de desenvolver um produto. O roteiro começa sempre pelo fator comum.

### Fator Comum em Evidência
Aplica-se quando todas as parcelas compartilham um fator numérico ou literal comum. Coloca-se esse fator à frente dos parênteses:
- Exemplo: `2ab + 5abc = ab(2 + 5c)`. O fator comum `ab` divide cada parcela original.
- Exemplo: `6x³ - 9x² = 3x²(2x - 3)`. O máximo divisor comum é 3 e o menor expoente de `x` é 2.

### Fatoração por Agrupamento
Aplica-se quando os termos podem ser divididos em grupos com fatores próprios:
- Exemplo: fatore `ax + bx + ay + by`.
  1. Agrupamos os termos aos pares: `(ax + bx) + (ay + by)`.
  2. Colocamos o fator comum em evidência em cada par: `x(a + b) + y(a + b)`.
  3. Colocamos o binômio comum `(a + b)` em evidência final: `(a + b)(x + y)`.

```mermaid Tecnicas de Fatoracao Algebrica
flowchart LR
    FAT["Tecnicas de Fatoracao"]
    FAT --> COMUM["Fator Comum em Evidencia: ab + ac = a(b + c)"]
    FAT --> AGRUP["Agrupamento: ax + bx + ay + by = (a + b)(x + y)"]
    FAT --> NOTAV["Produtos Notaveis: Trinomio Quadrado Perfeito e Diferenca de Quadrados"]
```

### Trinômio quadrado perfeito e diferença de quadrados

Um trinômio é **quadrado perfeito** quando dois termos são quadrados e o terceiro é o dobro do produto das raízes. Em `9x² − 30x + 25`, as raízes são `3x` e `5`, e `2·3x·5 = 30x`. Logo, `9x² − 30x + 25 = (3x − 5)²`.

Para a diferença de quadrados, extraia as raízes: `16a² − 49 = (4a + 7)(4a − 7)`. A **soma** de quadrados, como `x² + 4`, não se fatora nos reais.

### Trinômio do segundo grau

Em `x² + Sx + P`, procure dois números com soma S e produto P. Para `x² − 2x − 24`, os números são −6 e 4, pois somam −2 e multiplicam −24: o resultado é `(x − 6)(x + 4)`. Quando o coeficiente de x² não é 1, use as raízes r e s: `ax² + bx + c = a(x − r)(x − s)`.

### Fatoração completa

Continue fatorando enquanto houver fator redutível. Em `2x³ − 18x`, retire `2x` e depois aplique a diferença de quadrados: `2x(x² − 9) = 2x(x + 3)(x − 3)`.

> [!pegadinha]
> Ao simplificar fração algébrica, cancelam-se **fatores**, nunca parcelas. Em `(x² − 4)/(x − 2)`, o resultado é `x + 2`, com `x ≠ 2`. Cortar o x² com o x seria erro. Registre a restrição, porque a fração original não existe para `x = 2`.

> [!atencao]
> **Termo Central no Quadrado do Binômio**: não cometa o erro clássico de escrever `(x + y)² = x² + y²`. Essa omissão do termo do meio (`2xy`) anula a questão. Faça a conferência numérica com valores simples: para `x = 3` e `y = 2`, temos `(3 + 2)² = 5² = 25`. Por outro lado, `3² + 2² = 9 + 4 = 13`. A diferença de 12 unidades comprova a obrigatoriedade do dobro do produto (`2 · 3 · 2 = 12`).

---

## Exercício Resolvido Integrado

> [!resolvido]
> **Enunciado**: simplifique `R = (x² − 25)/(x² + 10x + 25) · (x + 5)/(x − 5)`, com `x ≠ 5` e `x ≠ −5`.
>
> 1. Numerador: `x² − 25 = (x − 5)(x + 5)`.
> 2. Denominador: `x² + 10x + 25 = (x + 5)²`.
> 3. A primeira fração vira `(x − 5)/(x + 5)`.
> 4. Multiplicando por `(x + 5)/(x − 5)`, todos os fatores se cancelam.
>
> **Resposta**: `R = 1`.

> [!resolvido]
> **Enunciado**: calcule `517² − 483²` sem multiplicar números grandes.
>
> 1. Diferença de quadrados: `(517 + 483)(517 − 483)`.
> 2. `1.000 · 34 = 34.000`.
>
> **Resposta**: 34.000.

> [!resolvido]
> **Enunciado**: sabendo que `x + y = 9` e `xy = 14`, calcule `x² + y²`.
>
> 1. `(x + y)² = x² + 2xy + y²`.
> 2. `81 = x² + y² + 28`.
> 3. `x² + y² = 53`.
>
> **Resposta**: 53. Confira com `x = 7` e `y = 2`: `49 + 4 = 53`.

---

## Mapa da seção

A tabela reúne as identidades e a pista para reconhecê-las.

| Identidade | Forma | Pista |
| --- | --- | --- |
| Quadrado da soma ou diferença | (a ± b)² = a² ± 2ab + b² | três termos, dois quadrados |
| Diferença de quadrados | a² − b² = (a + b)(a − b) | dois quadrados e sinal menos |
| Cubo da soma ou diferença | (a ± b)³ = a³ ± 3a²b + 3ab² ± b³ | quatro termos |
| Soma ou diferença de cubos | a³ ± b³ = (a ± b)(a² ∓ ab + b²) | dois cubos |
| Trinômio soma e produto | x² + Sx + P = (x + r)(x + s) | r + s = S e rs = P |

### Para fixar

- Somam-se apenas termos semelhantes, com a mesma parte literal.
- O grau do polinômio é o maior grau entre seus termos.
- O quadrado da soma tem o termo do meio 2ab: (a + b)² não é a² + b².
- A diferença de quadrados é o produto da soma pela diferença.
- A soma de quadrados não se fatora nos reais.
- Na fatoração, comece pelo fator comum e continue até não haver fator redutível.
- Em fração algébrica, cancele fatores e anote as restrições do denominador.

