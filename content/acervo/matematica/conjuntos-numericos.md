---
id: "matematica/conjuntos-numericos"
titulo: "Conjuntos numéricos"
objetivo: "Aplicar a cadeia hierárquica de inclusões ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ na resolução de problemas."
materias: ["matematica"]
base: [{"aula": "matematica/a00", "paginas": "5-13"}]
edital: ["geral:1.1", "pcpe:1"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-76"
fontes: ["Apostila teórica Aula 00 — MentorIA — consultado em 2026-11-01"]
notas: ""
costura: "pendente"
origem: [{"trecho": "matematica/a00/s01", "partes": "todas"}, {"trecho": "matematica/a00/s02", "partes": ["Conjunto dos Números Complexos (ℂ)", "Fechamento das Operações Algébricas", "Exercícios Práticos e Questões Comentadas"]}]
blocos: [{"titulo": "Conjunto dos Números Naturais e Inteiros", "trecho": "matematica/a00/s01"}, {"titulo": "Conjunto dos Números Racionais (ℚ) e Dízimas Periódicas", "trecho": "matematica/a00/s01"}, {"titulo": "Conjunto dos Números Irracionais (I = ℝ - ℚ)", "trecho": "matematica/a00/s01"}, {"titulo": "Conjunto dos Números Reais (ℝ) e Reta Numérica", "trecho": "matematica/a00/s01"}, {"titulo": "Cadeia de Inclusões e Classificação de Valores", "trecho": "matematica/a00/s01"}, {"titulo": "Exercícios Práticos e Questões Comentadas", "trecho": "matematica/a00/s01"}, {"titulo": "Conjunto dos Números Complexos (ℂ)", "trecho": "matematica/a00/s02"}, {"titulo": "Fechamento das Operações Algébricas", "trecho": "matematica/a00/s02"}, {"titulo": "Exercícios Práticos e Questões Comentadas", "trecho": "matematica/a00/s02"}]
---
A matemática agrupa os números em famílias conceituais estruturadas. Esses agrupamentos são conhecidos como conjuntos numéricos. Cada conjunto surgiu historicamente para suprir demandas práticas da humanidade. As necessidades variaram desde a simples contagem de rebanhos até medições contínuas de grandezas periciais e balísticas.

Nesta seção inicial de nivelamento, exploraremos a evolução dos conjuntos numéricos: Naturais (ℕ), Inteiros (ℤ), Racionais (ℚ), Irracionais (I) e Reais (ℝ). Estudaremos as propriedades de cada grupo e suas formas de representação. Analisaremos também as dízimas periódicas e a cadeia de inclusões na reta real. Esses temas aparecem com grande regularidade nas provas.

> [!objetivos]
> - Identificar as propriedades dos conjuntos dos números Naturais e Inteiros.
> - Compreender a definição de número Racional e a conversão de dízimas periódicas.
> - Distinguir números Racionais de números Irracionais pela representação decimal.
> - Dominar a correspondência contínua entre os números Reais e a reta geométrica.
> - Aplicar a cadeia hierárquica de inclusões ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ na resolução de problemas.

## Conjunto dos Números Naturais e Inteiros

A contagem de objetos discretos originou os números mais simples da matemática:

### Números Naturais (ℕ)
O conjunto ℕ reúne os números inteiros não negativos utilizados na contagem:
- Conjunto padrão: ℕ = {0, 1, 2, 3, 4, 5, ...}.
- Subconjunto sem o zero: indicado pelo símbolo de asterisco sobrescrito, ℕ* = {1, 2, 3, 4, ...}.
- Todo número natural possui um sucessor imediato bem definido (`n + 1`).
- Com exceção do zero em ℕ, todo elemento possui um antecessor natural imediato (`n - 1`).
- A adição e o produto de naturais geram sempre outro número natural. Contudo, a subtração de um número maior de um menor não tem resposta em ℕ (exemplo: 3 - 5). Da mesma forma, a divisão nem sempre resulta em um valor inteiro fechado (exemplo: 5 / 2 = 2,5).

### Números Inteiros (ℤ)
Para expressar saldos negativos, perdas e variações térmicas abaixo de zero, criaram-se os inteiros:
- Conjunto padrão: ℤ = {..., -3, -2, -1, 0, 1, 2, 3, ...}.
- Todo número natural é também um número inteiro. Por isso, ℕ está contido em ℤ (ℕ ⊂ ℤ).
- O símbolo de asterisco sobrescrito ℤ* exclui o elemento nulo: ℤ* = {..., -2, -1, 1, 2, ...}.
- Todo inteiro par pode ser escrito na forma `2k`, com `k` inteiro. Todo ímpar escreve-se como `2k + 1`. A soma de dois números inteiros consecutivos `n` e `n + 1` resulta sempre no número ímpar `2n + 1`.

```mermaid Inclusao de Naturais em Inteiros
flowchart TD
    Z["Inteiros (ℤ): ..., -3, -2, -1, 0, 1, 2, 3, ..."]
    Z --> N["Naturais (ℕ): 0, 1, 2, 3, ... (ℕ ⊂ ℤ)"]
    Z --> NEG["Inteiros Negativos: -1, -2, -3, ..."]
```

> [!pegadinha]
> **Origem dos Inteiros**: é falso afirmar que os números inteiros partem do zero. Os inteiros prolongam-se infinitamente para os dois lados da reta. O zero é apenas o marco neutro divisor. Ele é formalmente um número par.

---

## Conjunto dos Números Racionais (ℚ) e Dízimas Periódicas

A necessidade de registrar partes fracionárias e medidas intermediárias deu origem aos números racionais:

### Definição Formal de Racional
Um número é racional se puder ser escrito como fração ordinária `p / q`, na qual `p` e `q` são inteiros e `q ≠ 0`:
- Todo inteiro é racional, pois pode ser expresso com denominador 1 (exemplo: 7 = 7/1 e -4 = -4/1).
- Todos os números com representação decimal finita (populares números quebrados) são racionais. Exemplos: 0,75 = 3/4 e 1,2 = 6/5.

### Dízimas Periódicas e Fração Geratriz
As dízimas periódicas possuem casas decimais infinitas organizadas em um ciclo repetitivo constante. Toda dízima periódica é estritamente um número racional:
- **Dízima Periódica Simples**: o período repetitivo surge imediatamente após a vírgula. Exemplos: 0,333... equivale a 1/3; a dízima 0,6666... equivale a 2/3. Outro caso clássico é 1,351351..., cujo período é 351, gerando fração ordinária.
- **Dízima Periódica Composta**: possui algarismos que não se repetem antes do período. Exemplo: 0,2777... tem anteperíodo 2 e período 7.

```mermaid Tipologia dos Numeros Racionais
flowchart LR
    Q["Racionais (ℚ): Fracao p/q com q ≠ 0"]
    Q --> INT["Inteiros Puros: n/1 (ex: 5 = 5/1)"]
    Q --> DEC["Decimais Finitos: 0,25 = 1/4"]
    Q --> DIZ["Dizimas Periodicas: 0,333... = 1/3"]
```

> [!resolvido]
> **Exercício Resolvido: Fração Geratriz Passo a Passo**:
> Encontre a fração geratriz irredutível da dízima periódica composta 0,2777...
> 
> **Resolução passo a passo:**
> 1. Chame a dízima de x: `x = 0,2777...`
> 2. Multiplique por 10 para isolar o anteperíodo antes da vírgula: `10x = 2,7777...` (Equação 1).
> 3. Multiplique a Equação 1 por 10 para avançar um período completo: `100x = 27,7777...` (Equação 2).
> 4. Subtraia a Equação 1 da Equação 2 para eliminar a parte periódica infinita:
>    `100x - 10x = 27,7777... - 2,7777...`
>    `90x = 25`
> 5. Isole x e simplifique a fração dividindo numerador e denominador por 5:
>    `x = 25 / 90 = 5 / 18`.
> Portanto, a fração geratriz é 5/18.

---

## Conjunto dos Números Irracionais (I = ℝ - ℚ)

Nem todo valor mensurável no universo pode ser expresso por uma razão de inteiros:

### Definição de Número Irracional
O conjunto dos números irracionais reúne todos os valores que não podem ser escritos na forma `p / q`:
- Sua representação decimal é obrigatoriamente **infinita e não periódica**.
- **Raízes Não Exatas**: raízes quadradas ou cúbicas de números que não são potências perfeitas são irracionais. Exemplos: √2 ≈ 1,4142..., √3 ≈ 1,7320..., √5 ≈ 2,2360...
- **Constantes Matemáticas**:
  - Número Pi (π ≈ 3,1415...): razão entre a circunferência e o diâmetro do círculo.
  - Número de Euler (e ≈ 2,7182...): base dos logaritmos naturais.
  - Razão Áurea (φ = (1 + √5) / 2 ≈ 1,6180...): proporção harmônica da geometria.

```mermaid Racionais versus Irracionais
flowchart TD
    DECIMAIS["Numeros com Casas Decimais"]
    DECIMAIS --> RAC["Racionais (ℚ):<br>Decimais finitos (ex: 1,5) ou dizimas (0,6666...)"]
    DECIMAIS --> IRR["Irracionais (I):<br>Infinitos e sem periodo (√2, √3, π, e)"]
```

> [!pegadinha]
> **Raízes Exatas São Racionais**: tome cuidado redobrado em enunciados da banca. Raízes de quadrados perfeitos são números inteiros racionais. Por exemplo, √4 = 2 e √25 = 5. Apenas raízes de termos que não formam quadrados perfeitos são irracionais.

---

## Conjunto dos Números Reais (ℝ) e Reta Numérica

O conjunto dos números reais reúne basicamente todos os números racionais e irracionais estudados pela matemática elementar:

### Estrutura e Completeza dos Números Reais
Algebricamente, os reais formam a união disjunta **`ℝ = ℚ ∪ I`**. Essa união possui propriedades fundamentais que diferenciam os reais de todos os conjuntos numéricos anteriores:
- A interseção entre racionais e irracionais é rigorosamente o conjunto vazio: **`ℚ ∩ I = ∅`**.
- Nenhum número pode ser racional e irracional ao mesmo tempo no universo real. Ou o número pode ser escrito como fração de inteiros com denominador não nulo, ou sua escrita decimal é infinita e desprovida de qualquer período repetitivo.
- O conjunto dos irracionais é formalmente a diferença de conjuntos: **`I = ℝ - ℚ`**.

### Correspondência com a Reta Numérica e Intervalos Reais
Existe uma correspondência biunívoca perfeita entre os números reais e os pontos geométricos de uma reta contínua. Essa propriedade é conhecida na análise matemática como o axioma da completeza:
- A cada número real corresponde um único ponto geométrico na reta. Da mesma forma, a cada ponto da reta corresponde exatamente um único número real.
- Embora os números racionais sejam infinitos e densos (entre quaisquer dois racionais sempre existe outro racional), eles deixam lacunas na reta. Essas lacunas são preenchidas exatamente pelos números irracionais.
- Os números reais permitem a definição de intervalos contínuos na reta. Um intervalo fechado `[a, b]` contém todos os números reais entre `a` e `b`, incluindo os próprios extremos. Já um intervalo aberto `(a, b)` exclui os pontos extremos `a` e `b`, contendo todos os infinitos pontos internos.

```mermaid Reta Numerica dos Reais
flowchart LR
    RETA["Reta Real (ℝ)"]
    RETA --> R_NEG["Negativos: -3, -2, -√2, -1"]
    RETA --> ZERO["Origem: 0"]
    RETA --> R_POS["Positivos: 1, 1,5, √2, 2, e, 3, π, 4"]
```

---

## Cadeia de Inclusões e Classificação de Valores

A hierarquia formal de inclusões dos conjuntos numéricos obedece à cadeia canônica:

**`ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ`**, com **`I ⊂ ℝ`** e **`ℚ ∩ I = ∅`**.

| Valor | ℕ | ℤ | ℚ | I | ℝ | Justificativa Sintética |
|---|---|---|---|---|---|---|
| **15** | Sim | Sim | Sim | Não | Sim | Natural e inteiro; 15 = 15/1 |
| **-8** | Não | Sim | Sim | Não | Sim | Inteiro negativo; -8 = -8/1 |
| **3/4** | Não | Não | Sim | Não | Sim | Fração ordinária com decimal finito 0,75 |
| **0,6666...** | Não | Não | Sim | Não | Sim | Dízima periódica com geratriz 2/3 |
| **√2** | Não | Não | Não | Sim | Sim | Raiz quadrada não exata; decimal aperiódico |
| **√25** | Sim | Sim | Sim | Não | Sim | Raiz exata; √25 = 5 (número natural) |
| **π** | Não | Não | Não | Sim | Sim | Constante geométrica transcendental irracional |

```mermaid Diagrama de Venn dos Conjuntos
flowchart TD
    subgraph REAIS["Conjunto dos Numeros Reais (ℝ)"]
        subgraph RACIONAIS["Numeros Racionais (ℚ)"]
            subgraph INTEIROS["Numeros Inteiros (ℤ)"]
                NAT["Naturais (ℕ): 0, 1, 2, ..."]
            end
            FRAC["Fracoes e Dizimas: 1/2, 0,6666..."]
        end
        subgraph IRRACIONAIS["Irracionais (I = ℝ - ℚ)"]
            IRR_VAL["Raizes nao exatas e constantes: √2, √3, π, e"]
        end
    end
```

> [!bizu]
> **Operações com Irracionais**:
> 1. Um racional somado a um irracional resulta sempre em número **irracional** (exemplo: 2 + √3).
> 2. O produto de um racional não nulo por um irracional é sempre **irracional** (exemplo: 3 · √2).
> 3. A soma ou produto de dois irracionais pode resultar em racional (exemplo: √2 · √2 = 2).

---

## Exercícios Práticos e Questões Comentadas

### Questão 1
Considere as afirmações a respeito dos conjuntos numéricos:
I. O número zero pertence aos inteiros e é um número racional.
II. O resultado da divisão de dois naturais é sempre um número natural.
III. O número 0,555... é irracional por possuir infinitas casas decimais.
IV. O número raiz quadrada de 9 é natural, inteiro, racional e real.
Estão corretas apenas as afirmativas:
A) I e II
B) I e IV
C) II e III
D) III e IV
E) I, II e IV

**Gabarito: B**

**Comentário detalhado:**
Analisando as proposições:
- I. Correta: zero pertence a ℤ e a ℚ (0 = 0/1).
- II. Incorreta: 5 / 2 = 2,5, que não é natural.
- III. Incorreta: 0,555... é dízima periódica com geratriz 5/9, logo é racional.
- IV. Correta: √9 = 3, que pertence a ℕ, ℤ, ℚ e ℝ.
Estão corretas apenas I e IV. A resposta correta é a B.

---

### Questão 2
Assinale a alternativa que apresenta exclusivamente números irracionais:
A) `{√4; π; 0,25}`
B) `{√2; √3; π}`
C) `{3/7; √5; e}`
D) `{0,333...; √7; φ}`
E) `{√16; √25; √36}`

**Gabarito: B**

**Comentário detalhado:**
Na opção B, √2 e √3 são raízes não exatas e π é a constante circular. Os três números são infinitos e aperiódicos, sendo estritamente irracionais. Nas outras alternativas há frações e raízes exatas. A opção correta é a B.

---

### Questão 3 (Inédita)
A respeito da estrutura dos conjuntos numéricos, assinale a opção correta:
A) Todo número real é racional.
B) O conjunto dos números naturais engloba todos os inteiros negativos.
C) A interseção entre os racionais e os irracionais é vazia.
D) O número raiz cúbica de 8 é irracional.
E) A soma de dois irracionais resulta sempre em um irracional.

**Gabarito: C**

**Comentário detalhado:**
Os conjuntos ℚ e I são disjuntos, de modo que `ℚ ∩ I = ∅`. Nenhum número é racional e irracional ao mesmo tempo. A raiz cúbica de 8 é 2 (natural e racional). A alternativa correta é a C.

---

## Conjunto dos Números Complexos (ℂ)

O conjunto dos números reais não possui elementos capazes de solucionar equações como `x² + 1 = 0`. Para resolver essa impossibilidade algébrica, os matemáticos definiram formalmente a **unidade imaginária**, representada pela letra **`i`**:

- Definição da unidade imaginária: **`i² = -1`** (ou informalmente `i = √(-1)`).
- **Forma Algébrica de um Número Complexo**: todo número pertencente ao conjunto ℂ expressa-se na forma `z = a + bi`, na qual:
  - `a` é a **parte real**, simbolizada por `Re(z)`, sendo um número real comum.
  - `b` é a **parte imaginária**, simbolizada por `Im(z)`, sendo também um número real que multiplica a unidade `i`.

### A Inclusão dos Reais nos Complexos
A relação entre os números reais e os complexos obedece a um princípio de contenção direta:
- Quando a parte imaginária é nula (`b = 0`), o número complexo reduz-se a `z = a + 0i = a`. Esse valor é um número real puro.
- Portanto, **todo número real é também um número complexo**. O conjunto dos números reais está estritamente contido no conjunto dos complexos: **`ℝ ⊂ ℂ`**.
- Contudo, a inclusão inversa não é verdadeira. Um número como `2 + 3i` possui parte imaginária não nula e não pertence ao conjunto dos reais.
- A cadeia universal de inclusões atinge seu topo formal: **`ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ`**.

```mermaid Cadeia Universal de Inclusao Numerica
flowchart LR
    N["Naturais (ℕ)"] --> Z["Inteiros (ℤ)"]
    Z --> Q["Racionais (ℚ)"]
    Q --> R["Reais (ℝ)"]
    R --> C["Complexos (ℂ)"]
    IRR["Irracionais (I)"] --> R
```

> [!pegadinha]
> **Raiz de Negativo Não é Real**: a expressão `√(-4)` não possui resposta dentro dos números reais. Dentro dos números complexos, ela equivale a `√(4 · (-1)) = 2i`. Portanto, raízes de índice par de números negativos são números complexos estritamente imaginários.

---

## Fechamento das Operações Algébricas

Na teoria dos conjuntos numéricos, diz-se que um conjunto é **fechado** sob determinada operação quando a aplicação dessa operação entre quaisquer dois elementos do conjunto resulta obrigatoriamente em um elemento que também pertence a esse mesmo conjunto.

### Operação de Adição
- **Conjuntos Fechados**: Naturais (ℕ), Inteiros (ℤ), Racionais (ℚ) e Reais (ℝ). A soma de dois números desses grupos sempre permanece no respectivo grupo.
- **Irracionais NÃO são Fechados**: a soma de dois irracionais pode perfeitamente resultar em um número racional. Por isso, a afirmação universal de que a soma de irracionais gera sempre irracional é falsa. Exemplo clássico: considere os irracionais `(5 + √2)` e `(5 - √2)`. Sua soma é `(5 + √2) + (5 - √2) = 10`, que é um número natural e racional. Além disso, uma soma decimal finita como `0,845 = 845/1000` é racional, assim como qualquer dízima periódica.
- **Propriedades da Paridade na Soma**:
  - Par + Par = Par (exemplo: 4 + 6 = 10).
  - Ímpar + Ímpar = Par (exemplo: 3 + 5 = 8).
  - Par + Ímpar = Ímpar (exemplo: 4 + 7 = 11).
  - A soma de uma quantidade ímpar de números ímpares resulta sempre em um número ímpar quando itens são adicionados.

### Operação de Subtração
- **Conjuntos Fechados**: Inteiros (ℤ), Racionais (ℚ) e Reais (ℝ).
- **Naturais NÃO são Fechados**: a subtração entre dois naturais pode gerar um número negativo. Exemplo: `10 - 25 = -15`, que pertence aos inteiros, mas não aos naturais.
- **Irracionais NÃO são Fechados**: a diferença entre dois irracionais pode resultar em racional. Exemplo: `(π + 3) - π = 3`, que é inteiro e racional.

### Operação de Multiplicação
- **Conjuntos Fechados**: Naturais (ℕ), Inteiros (ℤ), Racionais (ℚ) e Reais (ℝ).
- **Irracionais NÃO são Fechados**: o produto de dois irracionais frequentemente resulta em um número racional. Exemplo: `√5 · √20 = √100 = 10`. Outro exemplo: `√2 · √2 = 2`.

### Operação de Divisão
- **Conjuntos Fechados**: Racionais não nulos (ℚ*) e Reais não nulos (ℝ*). A divisão entre dois racionais com divisor diferente de zero é sempre um racional.
- **Naturais NÃO são Fechados**: `1 / 2 = 0,5` (não é natural).
- **Inteiros NÃO são Fechados**: `-5 / 2 = -2,5` (não é inteiro).
- **Irracionais NÃO são Fechados**: se dividirmos dois termos irracionais como `√1000 / √10`, obtemos `√100 = 10`, que é racional. Contudo, se dividirmos `√2 / √3`, o quociente permanece irracional. Elementos que ficam de fora do padrão comprovam que a regra geral é falsa.

| Conjunto Numérico | Adição (+) | Subtração (-) | Multiplicação (·) | Divisão (/) com divisor ≠ 0 |
|---|---|---|---|---|
| **Naturais (ℕ)** | Fechado | Não Fechado | Fechado | Não Fechado |
| **Inteiros (ℤ)** | Fechado | Fechado | Fechado | Não Fechado |
| **Racionais (ℚ)** | Fechado | Fechado | Fechado | Fechado (para ℚ*) |
| **Irracionais (I)** | Não Fechado | Não Fechado | Não Fechado | Não Fechado |
| **Reais (ℝ)** | Fechado | Fechado | Fechado | Fechado (para ℝ*) |

```mermaid Analise de Fechamento das Quatro Operacoes
flowchart TD
    OP_ANALISE["Fechamento de Operacoes"]
    OP_ANALISE --> NAT_F["Naturais (ℕ): Fechado para (+) e (·). Aberto para (-) e (/)"]
    OP_ANALISE --> INT_F["Inteiros (ℤ): Fechado para (+), (-) e (·). Aberto para (/)"]
    OP_ANALISE --> RAC_F["Racionais (ℚ): Fechado para (+), (-), (·) e (/) exceto zero"]
    OP_ANALISE --> IRR_F["Irracionais (I): ABERTO para todas as quatro operacoes!"]
```

> [!bizu]
> **A Técnica do Contraexemplo**: quando uma questão afirmar categoricamente que o resultado de uma operação entre irracionais é "necessariamente" ou "sempre" irracional, busque imediatamente pares simétricos como `√2` e `-√2`, ou produtos como `√3 · √3`. Um único contraexemplo anula a tese da banca examinadora.

---

## Exercícios Práticos e Questões Comentadas

### Questão 1
A respeito das propriedades operatórias dos conjuntos numéricos, assinale a alternativa inteiramente correta:
A) O conjunto dos números irracionais é fechado para a multiplicação.
B) A soma de dois números inteiros ímpares resulta obrigatoriamente em um número inteiro par.
C) O quociente entre dois números naturais quaisquer é sempre um número natural.
D) Todo número complexo é também um número real.
E) A diferença entre dois números reais quaisquer resulta em um número imaginário puro.

**Gabarito: B**

**Comentário detalhado:**
Todo número ímpar pode ser escrito como `2k + 1`. A soma de dois ímpares `(2a + 1) + (2b + 1) = 2a + 2b + 2 = 2(a + b + 1)`, que é múltiplo de 2 e, portanto, necessariamente um número par. A opção A erra porque `√2 · √2 = 2` (racional); a C erra porque 3 / 2 não é natural; a D erra a ordem (ℝ ⊂ ℂ); e a E erra porque reais são fechados na subtração. A resposta correta é a B.

---

### Questão 2
Considere dois conjuntos numéricos finitos A e B tais que o conjunto A possui 12 elementos, o conjunto B possui 15 elementos e a união entre eles possui 22 elementos. O número de elementos pertencentes exclusivamente ao conjunto A (A - B) é igual a:
A) 7
B) 5
C) 10
D) 8
E) 3

**Gabarito: A**

**Comentário detalhado:**
Aplicando a fórmula da união de dois conjuntos:
`n(A ∪ B) = n(A) + n(B) - n(A ∩ B)`
`22 = 12 + 15 - n(A ∩ B)`
`22 = 27 - n(A ∩ B)` -> `n(A ∩ B) = 27 - 22 = 5`.
O número de elementos da diferença A - B é dado por `n(A) - n(A ∩ B) = 12 - 5 = 7`.
Portanto, a alternativa correta é a A.

---

### Questão 3 (Inédita)
Sobre a unidade imaginária e o conjunto dos números complexos, assinale a opção correta:
A) O valor de `i²` no conjunto dos números complexos é igual a 1 positivo.
B) Todo número real pode ser representado sob a forma `a + 0i`.
C) O número `3 + 4i` possui parte real nula e parte imaginária pura.
D) A soma de dois números complexos resulta compulsoriamente em um número real puro.
E) O conjunto dos números complexos está estritamente contido no conjunto dos números reais.

**Gabarito: B**

**Comentário detalhado:**
Todo número real `a` pode ser expresso na forma complexa `a + 0i`, na qual a parte imaginária é zero. Isso comprova que `ℝ ⊂ ℂ`. A opção A erra porque `i² = -1`; a C erra porque a parte real é 3 (não é nula); a D erra porque a soma de complexos pode manter parte imaginária; e a E inverte a relação de inclusão. A opção correta é a B.

---

## Mapa da seção

```mermaid Mapa Conceitual da seção
flowchart TD
    M_NUM["Conjuntos Numericos Fundamentais"]
    M_NUM --> M_NAT["Naturais (ℕ): 0, 1, 2, ... (ℕ* sem zero)"]
    M_NUM --> M_INT["Inteiros (ℤ): Inclui negativos (..., -2, -1, 0, 1, 2...)"]
    M_NUM --> M_RAC["Racionais (ℚ): Fracao p/q (q≠0), decimais e dizimas"]
    M_NUM --> M_IRR["Irracionais (I): Decimais infinitos e aperiodicos (√2, π)"]
    M_NUM --> M_REAIS["Reais (ℝ): Uniao disjunta de ℚ com I (ℝ = ℚ ∪ I)"]
```

---

### Para fixar

- **Números Naturais (ℕ)**: conjunto de contagem {0, 1, 2, ...}; ℕ* exclui o zero.
- **Números Inteiros (ℤ)**: engloba os naturais e seus opostos negativos; ℕ está contido em ℤ.
- **Números Racionais (ℚ)**: números que podem ser escritos na forma `p / q`, com denominador não nulo.
- **Dízimas periódicas**: apresentam casas decimais infinitas em ciclo repetitivo e são números racionais.
- **Números Irracionais (I)**: possuem casas decimais infinitas e aperiódicas, como raízes não exatas e o número π.
- **Raízes exatas**: raízes como √4 = 2 e √9 = 3 são inteiras e racionais.
- **Números Reais (ℝ)**: união completa e contínua dos racionais com os irracionais (`ℝ = ℚ ∪ I`).
- **Disjunção obrigatória**: nenhum número pode ser racional e irracional simultaneamente (`ℚ ∩ I = ∅`).
- **Cadeia de inclusões**: ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ.
