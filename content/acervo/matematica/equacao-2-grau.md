---
id: "matematica/equacao-2-grau"
titulo: "Equação do 2º grau e relações de Girard"
objetivo: "Resolver equações do 2º grau, analisar o discriminante e usar as relações entre raízes e coeficientes."
materias: ["matematica"]
base: [{"aula": "matematica/a08", "paginas": "13-31"}]
edital: ["geral:4.8", "pcpe:4"]
prerequisitos: ["matematica/expressoes-algebricas-produtos-notaveis"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 2.5 Quadratic Equations — https://openstax.org/books/college-algebra-2e/pages/2-5-quadratic-equations — consultado em 2026-11-25"]
notas: "Inclui as relações de Girard de grau 3 e as equações redutíveis ao 2º grau (biquadradas, com radical e fracionárias), cobradas em problemas. A função quadrática e o gráfico são tratados nas seções de funções. Cerca de 55% da referência, que inclui muitas questões resolvidas e conversa. Aviso de cobertura: faltam números e palavras de tom do material-base."
---
As equações de 1º e de 2º graus são a base da álgebra, e a de 2º grau aparece quando a incógnita surge elevada ao quadrado, como em problemas de áreas, de números cujo produto é conhecido e de movimentos. Diferente da equação do 1º grau, ela pode ter duas soluções, uma ou nenhuma solução real.

Nesta seção você aprende a reconhecer os coeficientes, resolver equações completas e incompletas, usar a fórmula resolutiva, ler o discriminante, aplicar as relações de Girard e tratar equações que se reduzem ao segundo grau.

> [!objetivos]
> - Identificar os coeficientes e distinguir equações completas e incompletas.
> - Resolver equações do 2º grau por fatoração, completamento de quadrado e fórmula resolutiva.
> - Analisar o discriminante para saber quantas raízes reais existem.
> - Usar soma e produto das raízes para resolver e montar equações.
> - Resolver equações redutíveis ao 2º grau e problemas.

## Forma geral e coeficientes

Uma equação do 2º grau com incógnita x pode ser escrita como:

    ax² + bx + c = 0,  com a ≠ 0

Os números a, b e c são os **coeficientes**: a multiplica x², b multiplica x e c é o **termo independente**. Antes de identificá-los, coloque tudo em um só membro e reduza os termos semelhantes. Em x(x − 4) = 12, obtém-se x² − 4x − 12 = 0, com a = 1, b = −4 e c = −12.

Os valores de x que tornam a igualdade verdadeira são as **raízes**. O conjunto delas é o **conjunto solução** S.

A equação é **completa** quando b e c são diferentes de zero, e **incompleta** quando b ou c é zero. Se a fosse zero, a equação deixaria de ser do 2º grau.

## Equações incompletas

Nas incompletas, não é preciso usar a fórmula. A tabela a seguir mostra os três casos.

| Forma | Técnica | Raízes |
| --- | --- | --- |
| ax² + c = 0 | isolar x² | x = ±√(−c/a), se −c/a ≥ 0 |
| ax² + bx = 0 | colocar x em evidência | x = 0 ou x = −b/a |
| ax² = 0 | única raiz | x = 0 (raiz dupla) |

Para 3x² − 75 = 0, vem x² = 25 e x = ±5. Para 2x² + 50 = 0, x² = −25: não há raiz real. Para 4x² − 20x = 0, fatore 4x(x − 5) = 0, e as raízes são 0 e 5.

O raciocínio do **produto nulo** sustenta o segundo caso: um produto só é zero se um dos fatores for zero.

> [!pegadinha]
> Não divida a equação por x. Em x² = 7x, quem divide por x obtém só x = 7 e **perde a raiz zero**. O correto é x² − 7x = 0, x(x − 7) = 0, com raízes 0 e 7.

## Fórmula resolutiva

Para qualquer equação do 2º grau, vale a **fórmula de Bhaskara**:

    x = (−b ± √Δ) / (2a),   com Δ = b² − 4ac

O número Δ (delta) é o **discriminante**. A fórmula nasce do **completamento de quadrado**. Divida por a, passe o termo independente e some (b/2a)² aos dois lados. O primeiro membro vira o quadrado (x + b/2a)², e o resultado é a fórmula acima.

### De onde vem a fórmula

A demonstração mostra por que os termos aparecem, e vale a pena acompanhá-la estudando cada passagem. Em cada linha se reescreve a igualdade sem alterar as soluções. Parta de ax² + bx + c = 0 e siga os passos:

1. Divida tudo por a, que não é zero: x² + (b/a)x = −c/a.
2. Some (b/(2a))² aos dois membros.
3. O primeiro membro vira (x + b/(2a))².
4. O segundo membro fica (b² − 4ac)/(4a²), isto é, Δ/(4a²).
5. Extraia a raiz dos dois lados: x + b/(2a) = ±√Δ/(2a).
6. Isole x e reúna as frações.

Dois pontos merecem destaque. Primeiro, o quadrado de qualquer número real nunca é negativo: por isso, se Δ < 0, não existe x real. Segundo, o sinal ± nasce da raiz quadrada, pois dois números opostos têm o mesmo quadrado.

### Escolha do método

Antes de aplicar a fórmula, olhe a equação. Se faltam termos, use as técnicas das incompletas. Se os coeficientes são pequenos e a = 1, tente soma e produto. Se os números são grandes ou as raízes não são inteiras, a fórmula resolve sem tentativa. Quando todos os coeficientes têm um divisor comum, simplifique primeiro: 12x² − 36x + 24 = 0 equivale a x² − 3x + 2 = 0, de raízes 1 e 2. Os números ficam menores e o erro de conta diminui.

Um exemplo numérico de completar quadrado: x² + 6x − 7 = 0 vira x² + 6x = 7. Somando 9 aos dois lados, (x + 3)² = 16. Logo, x + 3 = ±4 e x = 1 ou x = −7.

> [!resolvido]
> **Enunciado**: resolva `2x² − 7x + 3 = 0`.
>
> 1. Coeficientes: a = 2, b = −7, c = 3.
> 2. Δ = (−7)² − 4 · 2 · 3 = 49 − 24 = 25.
> 3. x = (7 ± 5) / 4.
> 4. x₁ = 3 e x₂ = 1/2.
>
> **Resposta**: S = {1/2, 3}.

Quando o coeficiente b é par, a conta pode ser reduzida: com b = 2β, as raízes são x = (−β ± √(β² − ac)) / a. Em x² − 10x + 21 = 0, β = −5, β² − ac = 4 e x = 5 ± 2, ou seja, 3 e 7.

> [!pegadinha]
> Em −b ± √Δ, todo o numerador é dividido por 2a. Com b negativo, −b fica positivo. E em Δ = b² − 4ac, se c for negativo, o termo −4ac passa a somar.

## Análise do discriminante

O sinal de Δ revela a natureza das raízes sem calculá-las.

| Discriminante | Raízes reais | Exemplo |
| --- | --- | --- |
| Δ > 0 | duas distintas | x² − 5x + 4 = 0 |
| Δ = 0 | duas iguais (raiz dupla) | x² − 6x + 9 = 0 |
| Δ < 0 | nenhuma | x² + x + 1 = 0 |

Se a, b e c são inteiros e Δ é **quadrado perfeito**, as raízes são racionais. Se Δ é positivo e não é quadrado perfeito, as raízes são irracionais e aparecem em par conjugado, como 2 + √3 e 2 − √3. Quando Δ é negativo, as raízes existem nos números complexos, mas não nos reais.

```mermaid Decisão pelo sinal do discriminante
flowchart TD
  D["Calcular Δ = b² − 4ac"] --> P["Δ > 0: duas raízes distintas"]
  D --> Z["Δ = 0: uma raiz dupla"]
  D --> N["Δ < 0: sem raiz real"]
```

> [!resolvido]
> **Enunciado**: para quais valores de m a equação `x² + (m − 2)x + 9 = 0` tem raiz dupla?
>
> 1. Raiz dupla exige Δ = 0.
> 2. Δ = (m − 2)² − 36 = 0.
> 3. (m − 2)² = 36, logo m − 2 = ±6.
>
> **Resposta**: m = 8 ou m = −4.

## Relações de Girard

As **relações de Girard** ligam as raízes aos coeficientes. Se x₁ e x₂ são raízes de ax² + bx + c = 0:

    Soma:    S = x₁ + x₂ = −b/a
    Produto: P = x₁ · x₂ = c/a

Para 2x² − 7x + 3 = 0, S = 7/2 e P = 3/2, o que confere com as raízes 3 e 1/2.

### Montar a equação a partir das raízes

Conhecidas as raízes, a equação com a = 1 é:

    x² − Sx + P = 0

Com raízes 4 e −9, S = −5 e P = −36, logo x² + 5x − 36 = 0. Mais geralmente, a(x − x₁)(x − x₂) = 0 é a **forma fatorada**.

### Resolver por soma e produto

Se a = 1, procure mentalmente dois números com soma S = −b e produto P = c. Em x² − 11x + 30 = 0, os números são 5 e 6.

### Expressões simétricas

Sem calcular as raízes, obtêm-se várias expressões:

| Expressão | Em função de S e P |
| --- | --- |
| x₁² + x₂² | S² − 2P |
| 1/x₁ + 1/x₂ | S/P |
| (x₁ − x₂)² | S² − 4P |

> [!resolvido]
> **Enunciado**: sejam r e s as raízes de `x² − 6x + 4 = 0`. Calcule r² + s² e 1/r + 1/s.
>
> 1. S = 6 e P = 4.
> 2. r² + s² = S² − 2P = 36 − 8 = 28.
> 3. 1/r + 1/s = S/P = 6/4 = 3/2.
>
> **Resposta**: 28 e 3/2.

Sinais das raízes: se P < 0, as raízes têm sinais contrários. Se P > 0, têm o mesmo sinal, que é o de S. Essa leitura exige Δ ≥ 0.

### Equação de 3º grau

As relações se estendem. Para ax³ + bx² + cx + d = 0, com raízes r, s e t:

    r + s + t = −b/a
    rs + rt + st = c/a
    r · s · t = −d/a

Em x³ − 6x² + 11x − 6 = 0, as raízes 1, 2 e 3 somam 6 e têm produto 6.

Para qualquer grau, a soma das raízes é −b/a, e o sinal do produto alterna conforme o grau: c/a no 2º grau e −d/a no 3º.

## Condições sobre as raízes

Muitos problemas não pedem as raízes, e sim o valor de um parâmetro para que elas tenham certa propriedade. Traduza a propriedade em uma condição sobre os coeficientes. A tabela a seguir reúne as mais comuns; em todas, as raízes precisam existir, ou seja, Δ ≥ 0.

| Propriedade pedida | Condição |
| --- | --- |
| uma raiz nula | c = 0 |
| raízes opostas | b = 0 (soma zero) |
| raízes inversas | c = a (produto 1) |
| raízes iguais | Δ = 0 |
| raízes positivas | S > 0 e P > 0 |
| sinais contrários | P < 0 |

Por exemplo, em (k − 1)x² + 6x + 2k = 0, as raízes são inversas quando 2k = k − 1, isto é, k = −1. A equação fica −2x² + 6x − 2 = 0, equivalente a x² − 3x + 1 = 0, com Δ = 5, e o produto é de fato 1.

### Raízes irracionais e radiciação

Quando Δ não é quadrado perfeito, retiramos fatores do radical para simplificar. Em x² − 4x − 8 = 0, Δ = 16 + 32 = 48 = 16 · 3, e √48 = 4√3. As raízes são (4 ± 4√3)/2 = 2 ± 2√3. Antes de dividir, coloque o fator comum do numerador em evidência, para não cancelar apenas um termo.

> [!resolvido]
> **Enunciado**: determine m para que as raízes de `x² − (m + 3)x + 12 = 0` difiram de 1 unidade e sejam positivas.
>
> 1. Chame as raízes de r e r + 1: o produto é r(r + 1) = 12.
> 2. r² + r − 12 = 0 dá r = 3 ou r = −4; positiva: r = 3.
> 3. A soma é 3 + 4 = 7 = m + 3.
>
> **Resposta**: m = 4.

## Equações que se reduzem ao 2º grau

### Biquadradas

Uma equação da forma ax⁴ + bx² + c = 0 se resolve com a troca y = x². Cada valor positivo de y gera duas raízes de x; valor negativo não gera raiz real.

> [!resolvido]
> **Enunciado**: resolva `x⁴ − 13x² + 36 = 0`.
>
> 1. Faça y = x²: y² − 13y + 36 = 0.
> 2. Raízes: y = 4 ou y = 9.
> 3. x² = 4 dá ±2; x² = 9 dá ±3.
>
> **Resposta**: S = {−3, −2, 2, 3}.

### Com radical

Isole a raiz, eleve os dois lados ao quadrado e **teste as soluções**, porque o quadrado cria raízes estranhas. Em √(x + 6) = x, vem x + 6 = x², ou x² − x − 6 = 0, com raízes 3 e −2. Só x = 3 serve, pois √4 = 2 não é igual a −2.

### Com denominador

Anote os valores proibidos, multiplique pelo MMC e resolva. Em x/(x − 1) = 6/x, com x ≠ 0 e x ≠ 1, vem x² = 6x − 6, ou x² − 6x + 6 = 0, de raízes 3 + √3 e 3 − √3.

> [!pegadinha]
> Em equações fracionárias ou com radical, uma raiz que anula o denominador ou não satisfaz a equação original deve ser **descartada**.

## Problemas do 2º grau

Monte a equação, resolva e selecione a solução com sentido: comprimentos, idades e quantidades não podem ser negativos.

O roteiro é sempre o mesmo. Escolha a incógnita, escreva as outras quantidades em função dela, monte a igualdade e leve tudo para um membro. Ao final, compare cada raiz com as condições do enunciado.

Divisões em partes iguais geram muitas dessas equações. Se um custo de R$ 1.200 é rateado entre n pessoas e a desistência de 5 delas aumenta a parte de cada uma em R$ 8, a equação é 1200/(n − 5) − 1200/n = 8. Multiplicando por n(n − 5), obtém-se 6.000 = 8n(n − 5), ou n² − 5n − 750 = 0. As raízes são 30 e −25, e vale n = 30: cada um pagaria R$ 40, e com 25 pessoas pagaria R$ 48.

> [!resolvido]
> **Enunciado**: um pátio retangular de 130 m² tem comprimento 3 m maior que a largura. Quais as medidas?
>
> 1. Largura x e comprimento x + 3: x(x + 3) = 130.
> 2. x² + 3x − 130 = 0, Δ = 9 + 520 = 529.
> 3. x = (−3 ± 23)/2: x = 10 ou x = −13.
> 4. Descarte o negativo.
>
> **Resposta**: 10 m por 13 m.

Em outro tipo comum, dois números têm soma conhecida e produto conhecido: basta resolver x² − Sx + P = 0. Para soma 17 e produto 72, os números são 8 e 9.

## Mapa da seção

A tabela resume as ferramentas e quando usá-las.

| Situação | Ferramenta |
| --- | --- |
| b = 0 ou c = 0 | isolar x² ou fatorar x |
| equação completa | fórmula com Δ |
| natureza das raízes | sinal de Δ |
| soma e produto | S = −b/a e P = c/a |
| x⁴ e x² | substituição y = x² |
| radical ou denominador | resolver e testar |

### Para fixar

- Na equação ax² + bx + c = 0, o coeficiente a nunca é zero.
- A fórmula resolutiva é x = (−b ± √Δ)/(2a), com Δ = b² − 4ac.
- Δ > 0 dá duas raízes reais distintas, Δ = 0 dá uma raiz dupla e Δ < 0 nenhuma raiz real.
- Não divida a equação pela incógnita: perde-se a raiz zero.
- A soma das raízes é −b/a e o produto é c/a.
- A equação com raízes de soma S e produto P é x² − Sx + P = 0.
- Em biquadradas, resolva em y = x² e volte à incógnita original.
- Raízes de equações com radical ou fração precisam ser testadas.
