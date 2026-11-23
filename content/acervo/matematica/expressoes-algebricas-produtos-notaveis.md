---
id: "matematica/expressoes-algebricas-produtos-notaveis"
titulo: "Expressões algébricas, produtos notáveis e fatoração"
objetivo: ""
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "40-50"}]
edital: ["geral:1.4", "geral:4.4"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-76"
fontes: ["Apostila teórica Aula 01 — MentorIA — consultado em 2026-11-01"]
notas: ""
costura: "pendente"
origem: [{"trecho": "matematica/a01/s04", "partes": ["Expressões Algébricas e Redução de Termos Semelhantes", "Produtos Notáveis Fundamentais e Identidades Algébricas", "Técnicas Fundamentais de Fatoração Algébrica", "Exercício Resolvido Integrado"]}]
blocos: [{"titulo": "Expressões Algébricas e Redução de Termos Semelhantes", "trecho": "matematica/a01/s04"}, {"titulo": "Produtos Notáveis Fundamentais e Identidades Algébricas", "trecho": "matematica/a01/s04"}, {"titulo": "Técnicas Fundamentais de Fatoração Algébrica", "trecho": "matematica/a01/s04"}, {"titulo": "Exercício Resolvido Integrado", "trecho": "matematica/a01/s04"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## Expressões Algébricas e Redução de Termos Semelhantes

Uma expressão algébrica combina números (coeficientes), letras (partes literais que representam variáveis) e símbolos operatórios:

### Classificação Estrutural dos Termos
De acordo com a quantidade de parcelas aditivas, a expressão classifica-se em:
- **Monômio**: expressão formada por um único termo algébrico (produto de coeficiente e parte literal). Exemplo: `5x²y`.
- **Binômio**: soma ou diferença de dois monômios não semelhantes. Exemplo: `3x + 2y`.
- **Trinômio**: expressão contendo três termos não semelhantes. Exemplo: `x² + 5x + 6`.
- **Polinômio**: expressão geral contendo quatro ou mais termos algébricos. Exemplo: `2x³ - 4x² + 3x - 7`.

### Redução e Soma de Termos Semelhantes
Dois ou mais termos são denominados **semelhantes** se, e somente se, possuírem partes literais rigorosamente idênticas (mesmas variáveis elevadas aos mesmos expoentes):
- Termos semelhantes somam-se ou subtraem-se operando os coeficientes numéricos e mantendo a parte literal inalterada:
  `3xy + 4xy = (3 + 4)xy = 7xy`.
- Termos com partes literais distintas não se combinam: a expressão `x²y + xy` não pode ser reduzida a um único monômio, devendo permanecer sob forma de binômio.

### Valor Numérico de uma Expressão Algébrica
O valor numérico corresponde ao resultado aritmético obtido quando substituímos cada letra por um número real específico:
- Exemplo do ponto de atenção da página 40 da fonte: determine o valor numérico da expressão `E = 2a²b - 3ab² + 4` para `a = -1` e `b = 2`.
  1. Substituição ordenada respeitando parênteses:
     `E = 2 · (-1)² · (2) - 3 · (-1) · (2)² + 4`.
  2. Resolução das potências prioritárias:
     `(-1)² = 1` e `(2)² = 4`.
  3. Resolução dos produtos:
     `2 · 1 · 2 = 4`;
     `-3 · (-1) · 4 = +12`.
  4. Soma dos resultados parciais:
     `E = 4 + 12 + 4 = 20`.

```mermaid Estrutura do Monomio Algebrico
flowchart LR
    MON["Monomio: 5x² y"]
    MON --> COEF["Coeficiente Numerico: 5"]
    MON --> LIT["Parte Literal: x² y (variaveis e expoentes)"]
```

---

## Produtos Notáveis Fundamentais e Identidades Algébricas

Os produtos notáveis são multiplicações padronizadas entre polinômios cujos desenvolvimentos finais seguem fórmulas fixas. Dominar essas identidades economiza tempo precioso ao evitar multiplicações distributivas termo a termo:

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

### Quadrado da Soma de Três Termos (Ponto de Atenção da Página 49)
O lembrete da página 49 da fonte destaca o produto notável trinominal:
- **Fórmula Formal**: `(x + y + z)² = x² + y² + z² + 2(xy + xz + yz)`.
- O desenvolvimento equivale à soma dos quadrados de cada termo isolado adicionada ao dobro de todos os produtos combinados dois a dois.
- Exemplo de aplicação: se `x + y + z = 10` e `x² + y² + z² = 38`, calcule o valor da soma dos produtos dois a dois `xy + xz + yz`.
  - Aplicando a fórmula: `10² = 38 + 2(xy + xz + yz)`.
  - `100 = 38 + 2(xy + xz + yz)`.
  - `2(xy + xz + yz) = 100 - 38 = 62`.
  - `xy + xz + yz = 62 / 2 = 31`.

### Produtos e Identidades de Warring
As identidades de Warring relacionam a soma e a diferença de cubos com produtos binomiais e trinomiais:
- **Produto de Warring I (Soma de Cubos)**:
  `(x + y)(x² - xy + y²) = x³ + y³`.
- **Produto de Warring II (Diferença de Cubos)**:
  `(x - y)(x² + xy + y²) = x³ - y³`.

```mermaid Resumo de Produtos Notaveis
flowchart TD
    PN["Produtos Notaveis Fundamentais"]
    PN --> QUAD["Quadrados: (x±y)² = x² ± 2xy + y²"]
    PN --> DIFQ["Diferenca de Quadrados: (x+y)(x-y) = x² - y²"]
    PN --> CUB["Cubos: (x±y)³ = x³ ± 3x²y + 3xy² ± y³"]
    PN --> TRIN["Tres Termos: (x+y+z)² = x²+y²+z² + 2(xy+xz+yz)"]
    PN --> WARR["Identidades de Warring: x³±y³ = (x±y)(x²∓xy+y²)"]
```

> [!bizu]
> **Reconhecimento Inverso e Frações Algébricas**: em questões de prova, as identidades de Warring surgem em frações. Ao deparar-se com `(x³ - y³) / (x - y)`, fatore o numerador por Warring II. Temos `(x - y)(x² + xy + y²) / (x - y) = x² + xy + y²`, para todo `x ≠ y`. Esse cancelamento simplifica a fração em um trinômio elementar.

---

## Técnicas Fundamentais de Fatoração Algébrica

Fatorar uma expressão algébrica consiste em transformá-la em um produto de fatores irredutíveis:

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

> [!atencao]
> **Termo Central no Quadrado do Binômio**: não cometa o erro clássico de escrever `(x + y)² = x² + y²`. Essa omissão do termo do meio (`2xy`) anula a questão. Faça a conferência numérica com valores simples: para `x = 3` e `y = 2`, temos `(3 + 2)² = 5² = 25`. Por outro lado, `3² + 2² = 9 + 4 = 13`. A diferença de 12 unidades comprova a obrigatoriedade do dobro do produto (`2 · 3 · 2 = 12`).

---

## Exercício Resolvido Integrado

> [!resolvido]
> **Exercício Resolvido: Fatoração e Simplificação Algébrica Passo a Passo**:
> Simplifique a expressão fracionária `R = (a³ - b³) / (a² - b²) · (a + b) / (a² + ab + b²)`, com `a ≠ b` e `a ≠ -b`.
> 
> **Resolução passo a passo:**
> 1. Fatoração do numerador da primeira fração:
>    Aplicamos a identidade de Warring II:
>    `a³ - b³ = (a - b)(a² + ab + b²)`.
> 2. Fatoração do denominador da primeira fração:
>    Aplicamos a diferença de quadrados:
>    `a² - b² = (a - b)(a + b)`.
> 3. Substituição na expressão original:
>    `R = [ (a - b)(a² + ab + b²) / ((a - b)(a + b)) ] · [ (a + b) / (a² + ab + b²) ]`.
> 4. Simplificação por cancelamento de fatores comuns:
>    - Cancelamos o binômio `(a - b)` na primeira fração.
>    - A primeira fração torna-se `(a² + ab + b²) / (a + b)`.
>    - Multiplicamos pela segunda fração e cancelamos `(a + b)` e `(a² + ab + b²)`.
> 5. Resultado final:
>    Após o cancelamento de todos os fatores comuns não nulos, resta o elemento neutro:
>    `R = 1`.
> O valor final simplificado é **1**.

---

[COSTURA: ## Mapa da seção e ### Para fixar]
