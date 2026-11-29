---
id: "matematica/equacoes-trigonometricas"
titulo: "Equações trigonométricas"
objetivo: "Resolver equações com seno, cosseno e tangente, escrevendo a solução geral e selecionando as raízes de um intervalo."
materias: ["matematica"]
base: [{"aula": "matematica/a17", "paginas": "75-92"}]
edital: ["geral:4.8"]
prerequisitos: ["matematica/ciclo-trigonometrico", "matematica/identidades-trigonometricas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-14"
fontes: ["NIST Digital Library of Mathematical Functions, capítulo 4, seção 4.23 (Inverse Trigonometric Functions, soluções gerais) — https://dlmf.nist.gov/4.23 — consultado em 2026-11-25", "OpenStax, Algebra and Trigonometry 2e, seção 9.5 (Solving Trigonometric Equations) — https://openstax.org/books/algebra-and-trigonometry-2e/pages/9-5-solving-trigonometric-equations — consultado em 2026-11-25"]
notas: ""
---
Uma **equação trigonométrica** tem a incógnita dentro de uma razão, como em sen x = 1/2. Em geral há infinitas soluções, porque os arcos se repetem a cada volta. As provas pedem o conjunto solução num intervalo, a solução geral ou apenas a quantidade de raízes. Quase todas se reduzem a três modelos: seno igual a seno, cosseno igual a cosseno e tangente igual a tangente.

> [!objetivos]
> - Resolver equações dos três tipos básicos e escrever a solução geral.
> - Selecionar e contar as raízes de um intervalo.
> - Tratar arcos múltiplos, como 2x e x/2.
> - Reduzir equações mais complexas por substituição, identidades e fatoração.

## Ideia geral

O procedimento tem sempre três passos: isolar a razão, escrever o outro membro como a razão de um arco conhecido e aplicar o modelo. Na solução geral, k representa **qualquer número inteiro** (positivo, negativo ou zero).

A resposta aparece em alguns formatos. A **solução geral** reúne todos os reais que satisfazem a equação, como S = {x ∈ ℝ | x = π/6 + 2kπ ou x = 5π/6 + 2kπ, k ∈ ℤ}. Aqui ℝ é o conjunto dos reais e ℤ, o dos inteiros. Já a solução em um intervalo é uma lista finita de arcos.

Quando o enunciado não restringe o universo, considere todos os reais. Quando restringe, por exemplo à primeira volta, obtenha primeiro as famílias e depois escolha os valores de k.

Lembre-se de que o seno é a ordenada e o cosseno é a abscissa do ponto no ciclo. Por isso, antes de calcular, verifique se há solução. Para sen x = a e cos x = a, é preciso que −1 ≤ a ≤ 1. A equação sen x = 2 não tem solução. Já tg x = a tem solução para qualquer real a.

## Equação seno igual a seno

Dois arcos têm o mesmo seno quando terminam na mesma altura do ciclo. Isso ocorre se são **côngruos** ou **suplementares**:

    sen α = sen β   equivale a   α = β + 2kπ   ou   α = π − β + 2kπ

A figura abaixo mostra os dois pontos de mesma ordenada.

```svg Arcos de mesmo seno são simétricos em relação ao eixo vertical
<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg">
  <line x1="160" y1="140" x2="440" y2="140" stroke="#5b6778" stroke-width="1.5"/>
  <line x1="300" y1="20" x2="300" y2="260" stroke="#5b6778" stroke-width="1.5"/>
  <circle cx="300" cy="140" r="110" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="204.7" y1="85" x2="395.3" y2="85" stroke="#d4301f" stroke-width="2.5" stroke-dasharray="7 4"/>
  <line x1="300" y1="140" x2="395.3" y2="85" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="300" y1="140" x2="204.7" y2="85" stroke="#0e1b2e" stroke-width="2"/>
  <circle cx="395.3" cy="85" r="4" fill="#d4301f"/>
  <circle cx="204.7" cy="85" r="4" fill="#d4301f"/>
  <text x="404" y="80" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">β</text>
  <text x="150" y="80" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">π − β</text>
  <text x="330" y="72" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#d4301f">mesma ordenada</text>
</svg>
```

> [!resolvido] Seno negativo
> **Enunciado:** resolva sen x = −√3/2 no intervalo [0, 2π).
> **Raciocínio:** o seno é negativo nos quadrantes III e IV, com referência π/3. Os arcos são π + π/3 e 2π − π/3.
> **Resposta:** S = {4π/3, 5π/3}.

Quando o valor é negativo, há dois caminhos que levam às mesmas respostas. Um é localizar os quadrantes. Outro é usar a paridade: como sen (−π/6) = −1/2, a equação sen x = −1/2 vira sen x = sen (−π/6). As famílias são x = −π/6 + 2kπ ou x = 7π/6 + 2kπ.

Os valores extremos têm uma única família:

| Equação | Solução geral |
| --- | --- |
| sen x = 0 | x = kπ |
| sen x = 1 | x = π/2 + 2kπ |
| sen x = −1 | x = 3π/2 + 2kπ |
| cos x = 0 | x = π/2 + kπ |
| cos x = 1 | x = 2kπ |
| cos x = −1 | x = π + 2kπ |

> [!pegadinha] Só uma das famílias
> Em sen x = sen β, esquecer o **suplementar** elimina metade das soluções. Em cos x = cos β, esquecer o arco **oposto** faz o mesmo.

## Equação cosseno igual a cosseno

Dois arcos têm o mesmo cosseno quando são côngruos ou **opostos**, simétricos em relação ao eixo horizontal:

    cos α = cos β   equivale a   α = β + 2kπ   ou   α = −β + 2kπ

As duas famílias costumam ser escritas como α = ±β + 2kπ. Arcos opostos, na primeira volta, são β e 2π − β: eles somam uma volta inteira e são chamados **replementares** (ou explementares).

Como exemplo, cos x = −√3/2 equivale a cos x = cos (5π/6). A solução geral é x = ±5π/6 + 2kπ. Em [0, 2π), os arcos são 5π/6 e 7π/6.

> [!resolvido] Contagem num intervalo
> **Enunciado:** quantas soluções tem cos x = −1/2 no intervalo [0, 3π]?
> **Raciocínio:** o arco de referência é π/3 e o cosseno é negativo em II e III: x = ±2π/3 + 2kπ. Com k = 0, vale 2π/3. Com k = 1, valem −2π/3 + 2π = 4π/3 e 2π/3 + 2π = 8π/3. O próximo, −2π/3 + 4π = 10π/3, passa de 3π.
> **Resposta:** três soluções: 2π/3, 4π/3 e 8π/3.

Para um intervalo qualquer, escreva a solução geral e teste k = 0, 1, 2 e também −1, até sair do intervalo. Confira se os extremos são abertos ou fechados.

## Equação tangente igual a tangente

A tangente tem período π. Arcos de mesma tangente são côngruos ou diferem de meia volta, o que se resume em uma única família:

    tg α = tg β   equivale a   α = β + kπ

É preciso que os arcos existam, ou seja, não sejam π/2 + kπ. No ciclo, os dois pontos que satisfazem a equação na primeira volta são simétricos em relação ao centro: um é o arco β e o outro, π + β. Somar kπ cobre os dois e todas as voltas seguintes.

Em um intervalo, o argumento múltiplo exige cuidado. Para tg 3x = √3 com x em [0, π], temos 3x = π/3 + kπ, ou seja, x = π/9 + kπ/3. Com k = 0, 1 e 2, obtemos π/9, 4π/9 e 7π/9. O valor seguinte, 10π/9, passa de π.

> [!resolvido] Tangente com solução geral
> **Enunciado:** resolva tg x = −1.
> **Raciocínio:** a tangente é negativa em II e IV. Um arco conhecido é 3π/4, e os demais diferem de múltiplos de π.
> **Resposta:** x = 3π/4 + kπ.

## Arcos múltiplos

Quando o argumento é 2x, 3x ou x/2, aplique o modelo ao **argumento inteiro** e só depois isole x. O número que acompanha k também é dividido.

> [!resolvido] Argumento 2x
> **Enunciado:** resolva sen 2x = 1/2 no intervalo [0, 2π).
> **Raciocínio:** 2x = π/6 + 2kπ ou 2x = 5π/6 + 2kπ. Dividindo por 2, x = π/12 + kπ ou x = 5π/12 + kπ. Teste k = 0 e k = 1.
> **Resposta:** S = {π/12, 5π/12, 13π/12, 17π/12}.

Note que a equação com 2x tem quatro raízes na primeira volta, o dobro de sen x = 1/2. Já com x/2 o intervalo de x corresponde a um intervalo menor do argumento: em tg (x/2) = √3, temos x/2 = π/3 + kπ, logo x = 2π/3 + 2kπ.

Quando os dois membros têm argumentos diferentes, como cos 3x = cos x, o modelo se aplica diretamente: 3x = ±x + 2kπ. Do sinal positivo, x = kπ; do negativo, x = kπ/2. Como a segunda família contém a primeira, a solução é x = kπ/2.

Em sen 2x = cos x, passe tudo a um só tipo de razão: cos x = sen (π/2 − x). Então 2x = π/2 − x + 2kπ ou 2x = π − (π/2 − x) + 2kπ. Resultam x = π/6 + 2kπ/3 ou x = π/2 + 2kπ.

## Reduzir a uma equação conhecida

Nem toda equação chega pronta. Os recursos mais usados são:

```mermaid Caminhos para reduzir uma equação trigonométrica
flowchart TD
  A[Equação com várias razões] --> B[Use identidades]
  B --> C{Que forma surgiu?}
  C -->|Uma só razão| D[Substitua por y]
  C -->|Fator comum| E[Fatore o produto]
  C -->|Seno e cosseno iguais| F[Divida e use tangente]
  D --> G[Descarte y fora do intervalo]
```

### Substituição em equação do segundo grau

Se a equação envolve uma razão e seu quadrado, chame a razão de y, resolva a equação em y e **descarte** os valores impossíveis.

> [!resolvido] Equação quadrática no cosseno
> **Enunciado:** resolva 2·sen² x + 3·cos x − 3 = 0 em [0, 2π).
> **Raciocínio:** use sen² x = 1 − cos² x: 2 − 2·cos² x + 3·cos x − 3 = 0, ou 2y² − 3y + 1 = 0, com y = cos x. As raízes são y = 1 e y = 1/2. Em [0, 2π), cos x = 1 dá x = 0, e cos x = 1/2 dá π/3 e 5π/3.
> **Resposta:** S = {0, π/3, 5π/3}.

Nem sempre as duas raízes servem. Em 2·cos² x + 5·sen x + 1 = 0, a troca cos² x = 1 − sen² x leva a 2y² − 5y − 3 = 0, com y = sen x. As raízes são y = 3 e y = −1/2. A primeira é rejeitada, pois o seno não passa de 1. Em [0, 2π), a segunda fornece 7π/6 e 11π/6.

### Fatoração

Leve tudo para um membro e coloque o fator comum em evidência. **Não divida** pela razão comum, pois isso apaga raízes. Em cos² x = cos x, escreva cos x·(cos x − 1) = 0. Logo, cos x = 0 ou cos x = 1. As soluções são x = π/2 + kπ ou x = 2kπ.

A transformação de soma em produto também gera fatores. A equação sen x + sen 3x = 0 vira 2·sen 2x·cos x = 0. O fator sen 2x = 0 dá x = kπ/2. O fator cos x = 0 dá π/2 + kπ, que já está na primeira família. Logo, a solução é x = kπ/2.

Denominadores impõem uma **condição de existência**. Em sen 2x / cos x = 1, é preciso cos x diferente de zero. Cancelando, 2·sen x = 1, e as raízes em [0, 2π) são π/6 e 5π/6, ambas aceitas.

> [!atencao] Raízes perdidas e raízes falsas
> Dividir os dois membros por sen x elimina os arcos em que sen x = 0. Elevar ao quadrado pode criar soluções falsas: teste os valores na equação original. Descarte também os que anulem um denominador.

### Quadrados iguais

Em sen² x = cos² x, o cosseno não pode ser zero, pois o seno também teria de ser, o que é impossível. Dividindo por cos² x, tg² x = 1, isto é, tg x = ±1. A solução é x = π/4 + kπ/2.

Já em sen x = √3·cos x, a mesma divisão leva a tg x = √3, com solução x = π/3 + kπ.

## Soma das raízes

Quando a questão pede a soma, resolva e some as raízes do intervalo, sem esquecer nenhuma. Para sen x = 1/2 em [0, 2π], as raízes são π/6 e 5π/6, de soma π. A simetria do ciclo ajuda a conferir: duas soluções simétricas em relação ao eixo vertical, na primeira volta, somam π ou 3π. Duas soluções de mesmo cosseno, diferentes de zero, somam 2π.

Um produto reúne as raízes de cada fator. Em (2·cos x − 1)·(tg x − 1) = 0, com x em [0, 2π), o primeiro fator dá π/3 e 5π/3. O segundo dá π/4 e 5π/4. Nenhum desses arcos anula o cosseno, de modo que a tangente existe em todos. A soma é 2π + 3π/2 = 7π/2.

## Mapa da seção

A tabela resume os modelos.

| Equação | Solução geral | Relação entre os arcos |
| --- | --- | --- |
| sen α = sen β | β + 2kπ ou π − β + 2kπ | côngruos ou suplementares |
| cos α = cos β | ±β + 2kπ | côngruos ou opostos |
| tg α = tg β | β + kπ | diferença de meia volta |

### Para fixar

- Senos iguais: arcos côngruos ou suplementares.
- Cossenos iguais: arcos côngruos ou opostos.
- Tangentes iguais: arcos que diferem de múltiplos de π.
- Seno e cosseno só admitem valores de −1 a 1.
- Em arcos múltiplos, divida também o termo com k.
- Nunca divida por uma razão que pode ser zero.
- Teste os extremos do intervalo antes de contar as raízes.
