---
id: "matematica/divisibilidade-mmc-mdc"
titulo: "Divisibilidade, números primos, MMC e MDC"
objetivo: "Aplicar critérios de divisibilidade, decompor em primos e resolver problemas com MDC e MMC."
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "16-20"}, {"aula": "matematica/a03", "paginas": "5-8"}, {"complemento": "mat-complementos-edital.md", "parte": "3. Divisibilidade, fatoração, MDC e MMC (item 1.3)"}]
edital: ["geral:1.3", "geral:1.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, Prealgebra 2e, 2.4 Find Multiples and Factors — https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors — consultado em 2026-11-25", "OpenStax, Prealgebra 2e, 2.5 Prime Factorization and the Least Common Multiple — https://openstax.org/books/prealgebra-2e/pages/2-5-prime-factorization-and-the-least-common-multiple — consultado em 2026-11-25"]
notas: "Reescrita a partir do texto migrado e do complemento autoral (mat-complementos-edital, parte 3). A fatoração algébrica (item geral:1.4) está na seção de expressões algébricas; aqui fica a fatoração em primos. Os exemplos numéricos do material-base não foram reaproveitados, o que reduz a medida automática de cobertura. Aviso de cobertura: os termos que faltam são números e palavras de exemplos do material-base, não reaproveitados."
costura: "feita"
origem: [{"trecho": "matematica/a01/s02", "partes": ["Critérios Práticos de Divisibilidade"]}, {"trecho": "matematica/a03/s01", "partes": ["Múltiplos, números primos e divisibilidade", "Determinação do Mínimo Múltiplo Comum (MMC)"]}]
blocos: [{"titulo": "Critérios Práticos de Divisibilidade", "trecho": "matematica/a01/s02"}, {"titulo": "Múltiplos, números primos e divisibilidade", "trecho": "matematica/a03/s01"}, {"titulo": "Determinação do Mínimo Múltiplo Comum (MMC)", "trecho": "matematica/a03/s01"}]
---
Divisibilidade é saber, sem fazer a conta inteira, se um número divide outro sem deixar resto. Dela saem os números primos, a fatoração, o máximo divisor comum (MDC) e o mínimo múltiplo comum (MMC). Esses temas aparecem em problemas de escalas de serviço, repartição de materiais, ciclos que se repetem e simplificação de frações.

Nesta seção você aprende os critérios de divisibilidade, a reconhecer primos, a decompor números, a contar divisores e a escolher entre MDC e MMC em um problema.

> [!objetivos]
> - Aplicar os critérios de divisibilidade para decidir rapidamente se um número é divisível por outro.
> - Reconhecer números primos e decompor naturais em fatores primos.
> - Calcular a quantidade de divisores positivos de um número.
> - Determinar MDC e MMC por decomposição e pelo algoritmo de Euclides.
> - Escolher entre MDC e MMC conforme o enunciado do problema.

## Critérios Práticos de Divisibilidade

Um número inteiro a é **divisível** por b (com b ≠ 0) quando a divisão de a por b deixa resto zero. Nesse caso, a é **múltiplo** de b e b é **divisor** de a. Em 91 = 7 · 13, o 91 é múltiplo de 7 e de 13, e ambos o dividem.

Os **critérios de divisibilidade** olham apenas para os algarismos. A tabela a seguir reúne os mais cobrados.

| Divisor | Regra | Exemplo |
| --- | --- | --- |
| 2 | último algarismo par | 3.576 termina em 6 |
| 3 | soma dos algarismos divisível por 3 | 5.823: 5+8+2+3 = 18 |
| 4 | dois últimos algarismos formam múltiplo de 4 ou são 00 | 9.148: 48 = 4 · 12 |
| 5 | termina em 0 ou 5 | 2.465 |
| 6 | divisível por 2 e por 3 | 4.278: par e soma 21 |
| 8 | três últimos algarismos formam múltiplo de 8 | 51.264: 264 = 8 · 33 |
| 9 | soma dos algarismos divisível por 9 | 7.452: soma 18 |
| 10 | termina em 0 | 8.730 |

Há critérios menos óbvios, listados abaixo.

| Divisor | Regra | Exemplo |
| --- | --- | --- |
| 7 | retire o último algarismo, subtraia o dobro dele do restante e repita | 861: 86 − 2 = 84, múltiplo de 7 |
| 11 | soma das posições ímpares menos a das pares (da direita) é 0 ou múltiplo de 11 | 6.083: (3+0) − (8+6) = −11 |
| 12 | divisível por 3 e por 4 | 5.928: soma 24 e 28 = 4 · 7 |
| 15 | divisível por 3 e por 5 | 3.285: soma 18, termina em 5 |
| 25 | termina em 00, 25, 50 ou 75 | 4.375 |

### Divisores compostos

Para testar um divisor composto, combine critérios de divisores **primos entre si** (sem divisor comum além de 1) cujo produto seja o divisor. Assim, 6 = 2 · 3, 12 = 3 · 4 e 45 = 5 · 9.

> [!pegadinha]
> Ser divisível por 4 e por 6 **não** garante divisibilidade por 24, porque 4 e 6 têm o fator comum 2. O número 36 é divisível por 4 e por 6, mas não por 24.

> [!resolvido]
> **Enunciado**: o número 7a2b é divisível por 45. Quais pares (a, b) servem?
>
> 1. Divisível por 5: b = 0 ou b = 5.
> 2. Divisível por 9: 7 + a + 2 + b = 9 + a + b é múltiplo de 9.
> 3. Se b = 0, 9 + a é múltiplo de 9: a = 0 ou a = 9.
> 4. Se b = 5, 14 + a é múltiplo de 9: a = 4.
>
> **Resposta**: 7020, 7920 e 7425.

Com um só divisor, a conta é direta. Para 5x34 ser divisível por 3, a soma 12 + x deve ser múltiplo de 3, logo x ∈ {0, 3, 6, 9}.

```mermaid Ordem para testar divisores compostos
flowchart TD
  A["Divisor composto n"] --> B["Escreva n como produto de fatores primos entre si"]
  B --> C["Teste cada fator"]
  C --> D{"Passou em todos?"}
  D -->|Sim| E["É divisível por n"]
  D -->|Não| F["Não é divisível por n"]
```

## Múltiplos, números primos e divisibilidade

Os **múltiplos** de um natural n são os produtos n · k, com k = 0, 1, 2, 3 e assim por diante. Os múltiplos de 7 são 0, 7, 14, 21, 28, ... e formam uma lista infinita. Já os **divisores** formam uma lista finita: os de 28 são 1, 2, 4, 7, 14 e 28.

Zero é múltiplo de todo número, e 1 é divisor de todo número. Nunca se divide por zero.

### Primos e compostos

Um natural é **primo** quando tem exatamente dois divisores positivos: 1 e ele mesmo. Os que têm mais de dois divisores são **compostos**. O 1 não é primo nem composto. O **2** é o único primo par.

Os primos até 50 são 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 e 47.

### Como testar se um número é primo

Divida o número pelos primos em ordem crescente, só até a **raiz quadrada** dele. Se nenhuma divisão for exata, o número é primo. Para 223, a raiz é cerca de 14,9: basta testar 2, 3, 5, 7, 11 e 13. Nenhum divide, logo 223 é primo. Já 221 = 13 · 17 é composto, embora pareça primo.

### Decomposição em fatores primos

Pelo **teorema fundamental da aritmética**, todo natural maior que 1 é um produto de primos, único a menos da ordem. Para decompor, divida sucessivamente pelo menor primo possível.

    504 ÷ 2 = 252
    252 ÷ 2 = 126
    126 ÷ 2 = 63
     63 ÷ 3 = 21
     21 ÷ 3 = 7
      7 ÷ 7 = 1

Portanto, 504 = 2³ · 3² · 7.

### Quantidade de divisores

Se n = pᵃ · qᵇ · rᶜ, com p, q e r primos distintos, a quantidade de divisores positivos é:

    (a + 1)(b + 1)(c + 1)

Em 504 = 2³ · 3² · 7¹, há 4 · 3 · 2 = 24 divisores. Cada divisor escolhe um expoente de 0 até o máximo em cada primo, e por isso somamos 1.

> [!resolvido]
> **Enunciado**: quantos divisores positivos de 600 são pares?
>
> 1. Decomponha: 600 = 2³ · 3 · 5².
> 2. Total: 4 · 2 · 3 = 24 divisores.
> 3. Ímpares não usam o 2: 2 · 3 = 6.
> 4. Pares: 24 − 6 = 18.
>
> **Resposta**: 18 divisores pares.

Há um fato útil: um número tem quantidade **ímpar** de divisores somente se é **quadrado perfeito**, pois todos os expoentes são pares. Por exemplo, 36 = 2² · 3² tem 9 divisores.

## Determinação do Mínimo Múltiplo Comum (MMC)

O **MMC** de dois ou mais naturais é o menor múltiplo comum a todos eles que seja diferente de zero. Os múltiplos de 6 são 6, 12, 18, 24; os de 8 são 8, 16, 24. O primeiro comum é 24.

### Decomposição simultânea

Divida todos os números ao mesmo tempo pelos primos, repetindo até todos virarem 1. O MMC é o produto dos primos usados. A tabela a seguir calcula o MMC de 12, 18 e 40.

| Números | Primo |
| --- | --- |
| 12, 18, 40 | 2 |
| 6, 9, 20 | 2 |
| 3, 9, 10 | 2 |
| 3, 9, 5 | 3 |
| 1, 3, 5 | 3 |
| 1, 1, 5 | 5 |
| 1, 1, 1 | fim |

O produto 2 · 2 · 2 · 3 · 3 · 5 = **360**.

### Atalhos

- Se um número do grupo é divisor de outro, pode ser deixado de lado.
- Se o maior número é múltiplo de todos, ele é o MMC. Para 4, 5 e 20, o MMC é 20.
- Se os números são primos entre si dois a dois, o MMC é o produto. Para 4, 7 e 9, o MMC é 252.

### Problemas de coincidência

Eventos que se repetem em intervalos diferentes voltam a ocorrer juntos depois de um tempo igual ao MMC dos intervalos.

> [!resolvido]
> **Enunciado**: três viaturas saem juntas da base às 6h e fazem ciclos de 24, 36 e 40 minutos. Quando partem juntas de novo?
>
> 1. 24 = 2³ · 3; 36 = 2² · 3²; 40 = 2³ · 5.
> 2. MMC: maiores expoentes, 2³ · 3² · 5 = 360 minutos.
> 3. 360 minutos são 6 horas.
>
> **Resposta**: às 12h.

## Máximo Divisor Comum e algoritmo de Euclides

O **MDC** é o maior número que divide todos os números dados. Os divisores de 24 são 1, 2, 3, 4, 6, 8, 12 e 24; os de 30 são 1, 2, 3, 5, 6, 10, 15 e 30. O maior comum é 6.

### Por decomposição

O MDC é o produto dos primos **comuns**, cada um com o **menor** expoente. O MMC usa **todos** os primos, com o **maior** expoente. Para 360 = 2³ · 3² · 5 e 84 = 2² · 3 · 7, o MDC é 2² · 3 = 12 e o MMC é 2³ · 3² · 5 · 7 = 2.520.

Para **dois** números vale:

    MDC(a, b) · MMC(a, b) = a · b

A regra não se estende automaticamente a três ou mais números. Quando MDC(a, b) = 1, os números são **primos entre si**. Dois naturais consecutivos sempre o são.

### Algoritmo de Euclides

Divida o maior pelo menor. Depois divida o divisor pelo resto e repita. O **último resto diferente de zero** é o MDC. Para 1.001 e 385:

    1.001 = 2 · 385 + 231
      385 = 1 · 231 + 154
      231 = 1 · 154 + 77
      154 = 2 · 77 + 0

Logo, MDC(1.001, 385) = 77.

> [!resolvido]
> **Enunciado**: MDC(a, b) = 15, MMC(a, b) = 180 e a = 45. Calcule b.
>
> 1. Use a · b = MDC · MMC.
> 2. 45 · b = 15 · 180 = 2.700.
> 3. b = 60. Conferência: MDC(45, 60) = 15 e MMC(45, 60) = 180.
>
> **Resposta**: b = 60.

## Problemas de repartição e de ciclos

A escolha depende do que o enunciado pede. O esquema abaixo orienta a decisão.

```mermaid Escolha entre MDC e MMC
flowchart TD
  P["O que o problema pede?"] --> D["Dividir, cortar, agrupar no maior tamanho"]
  P --> M["Quando se repetem juntos, menor valor"]
  D --> MDC["MDC"]
  M --> MMC["MMC"]
```

> [!resolvido]
> **Enunciado**: há 144 lanternas e 96 cantis. Montam-se kits iguais, sem sobras, no maior número possível. Quantos kits e o que vai em cada um?
>
> 1. MDC(144, 96): 144 = 1 · 96 + 48 e 96 = 2 · 48 + 0, logo 48.
> 2. São 48 kits.
> 3. Cada kit leva 144 ÷ 48 = 3 lanternas e 96 ÷ 48 = 2 cantis.
>
> **Resposta**: 48 kits, com 3 lanternas e 2 cantis.

> [!resolvido]
> **Enunciado**: um piso de 5,60 m por 3,20 m será coberto com placas quadradas inteiras, as maiores possíveis. Quantas placas serão usadas?
>
> 1. Converta para centímetros: 560 e 320.
> 2. MDC: 560 = 2⁴ · 5 · 7 e 320 = 2⁶ · 5, logo 2⁴ · 5 = 80 cm.
> 3. Placas: (560 ÷ 80) · (320 ÷ 80) = 7 · 4 = 28.
>
> **Resposta**: 28 placas de 80 cm de lado.

### Quando os números são três

Com três valores, o MDC e o MMC seguem as mesmas regras de expoentes. Para 60, 84 e 132, temos 60 = 2² · 3 · 5, 84 = 2² · 3 · 7 e 132 = 2² · 3 · 11. O MDC é 2² · 3 = 12: com 60, 84 e 132 metros de mangueira, o maior corte igual e sem sobras mede 12 metros e rende 5 + 7 + 11 = 23 pedaços. O MMC é 2² · 3 · 5 · 7 · 11 = 4.620.

### Problemas com restos

Alguns problemas dão restos. Se um total deixa o mesmo resto 3 ao ser agrupado de 8 em 8 e de 12 em 12, então total − 3 é múltiplo de MMC(8, 12) = 24. Os menores totais são 27, 51 e 75.

> [!pegadinha]
> Nem todo problema com números diferentes pede MDC ou MMC. Antes de calcular, decida se a resposta deve ser um **divisor** (menor ou igual aos números) ou um **múltiplo** (maior ou igual a eles). Se o resultado não passa nesse teste, a escolha está errada.

## Mapa da seção

A tabela resume os conceitos e quando usar cada um.

| Conceito | Definição | Quando usar |
| --- | --- | --- |
| Critérios | teste pelos algarismos | decidir se há resto zero |
| Primo | só dois divisores | decompor números |
| Divisores | produto de (expoente + 1) | contar sem listar |
| MDC | maior divisor comum | repartir no maior tamanho |
| MMC | menor múltiplo comum | eventos que se repetem |

### Para fixar

- Divisível por 3 ou por 9 depende da soma dos algarismos.
- Divisível por 4 depende dos dois últimos algarismos; por 8, dos três últimos.
- Para divisor composto, use fatores primos entre si: 6 = 2 · 3, 12 = 3 · 4.
- O número 1 não é primo, e o 2 é o único primo par.
- Para testar primalidade, divida pelos primos até a raiz quadrada.
- A quantidade de divisores é o produto dos expoentes, cada um acrescido de 1.
- MDC usa primos comuns com menor expoente; MMC usa todos com maior expoente.
- Só para dois números vale MDC · MMC = produto deles.
