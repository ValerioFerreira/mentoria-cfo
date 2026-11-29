---
id: "matematica/ciclo-trigonometrico"
titulo: "Ciclo trigonométrico e redução ao primeiro quadrante"
objetivo: "Calcular as razões trigonométricas de qualquer arco pelo ciclo trigonométrico, reduzindo-o ao primeiro quadrante com o sinal correto."
materias: ["matematica"]
base: [{"aula": "matematica/a17", "paginas": "21-43"}]
edital: ["geral:4.9"]
prerequisitos: ["matematica/razoes-trigonometricas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-14"
fontes: ["NIST Digital Library of Mathematical Functions, capítulo 4, seção 4.14 (Trigonometric Functions: Definitions and Periodicity) — https://dlmf.nist.gov/4.14 — consultado em 2026-11-25", "OpenStax, Algebra and Trigonometry 2e, seção 7.3 (Unit Circle) — https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-3-unit-circle — consultado em 2026-11-25"]
notas: ""
---
No triângulo retângulo, os ângulos agudos limitam seno, cosseno e tangente ao intervalo entre 0° e 90°. O **ciclo trigonométrico** estende essas razões a qualquer medida: ângulos obtusos, negativos ou com várias voltas. As provas pedem o valor de um arco grande, o sinal em cada quadrante e a troca por um arco do primeiro quadrante.

> [!objetivos]
> - Localizar um arco no ciclo e identificar seu quadrante e seus côngruos.
> - Ler seno e cosseno como coordenadas e determinar os sinais.
> - Reduzir qualquer arco ao primeiro quadrante.
> - Calcular tangente, cotangente, secante e cossecante com seus domínios.

## O ciclo e os arcos

O ciclo trigonométrico, também chamado círculo trigonométrico, é uma circunferência de **raio 1** com centro na origem do plano cartesiano. Os arcos são contados a partir do ponto A(1, 0). O sentido **anti-horário é o positivo** e o horário é o negativo. Como o raio é 1, o comprimento do arco coincide com a medida do ângulo central em radianos.

Os eixos dividem o plano em quatro **quadrantes**, numerados no sentido anti-horário. A tabela abaixo mostra os limites de cada um, na primeira volta.

| Quadrante | Em graus | Em radianos |
| --- | --- | --- |
| I | 0° a 90° | 0 a π/2 |
| II | 90° a 180° | π/2 a π |
| III | 180° a 270° | π a 3π/2 |
| IV | 270° a 360° | 3π/2 a 2π |

Os pontos 0°, 90°, 180°, 270° e 360° ficam sobre os eixos e não pertencem a quadrante algum.

### Arcos côngruos

Dois arcos são **côngruos** quando terminam no mesmo ponto do ciclo. Eles diferem por um número inteiro de voltas:

    α + 360°·k        ou        α + 2kπ,  com k inteiro

Para achar a **primeira determinação positiva**, divida o arco por 360° e fique com o resto. Se o arco for negativo, some voltas até o resultado ficar entre 0° e 360°. Em radianos, subtraia múltiplos de 2π.

> [!resolvido] Primeira determinação positiva
> **Enunciado:** determine a primeira determinação positiva e o quadrante dos arcos de 1250°, −500° e 23π/4.
> **Raciocínio:** 1250 = 3·360 + 170, resto 170°. Para −500°, some duas voltas: −500 + 720 = 220°. Para 23π/4, retire duas voltas (4π = 16π/4): 23π/4 − 16π/4 = 7π/4.
> **Resposta:** 170° (quadrante II), 220° (quadrante III) e 7π/4 (quadrante IV).

## Seno e cosseno no ciclo

O arco α termina num ponto P. Por definição, a **abscissa de P é o cosseno** de α e a **ordenada é o seno**:

    P = (cos α, sen α)

Para um arco do primeiro quadrante, isso repete a definição do triângulo retângulo, porque o raio funciona como hipotenusa de medida 1. A figura abaixo mostra o ponto P e suas projeções.

```svg Seno e cosseno como coordenadas do ponto P no ciclo
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg">
  <line x1="150" y1="150" x2="450" y2="150" stroke="#5b6778" stroke-width="1.5"/>
  <line x1="300" y1="15" x2="300" y2="285" stroke="#5b6778" stroke-width="1.5"/>
  <circle cx="300" cy="150" r="120" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="300" y1="150" x2="403.9" y2="90" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="403.9" y1="90" x2="403.9" y2="150" stroke="#d4301f" stroke-width="3"/>
  <line x1="300" y1="150" x2="403.9" y2="150" stroke="#2563eb" stroke-width="3"/>
  <circle cx="403.9" cy="90" r="4" fill="#0e1b2e"/>
  <text x="414" y="83" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">P</text>
  <text x="327" y="143" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">α</text>
  <text x="350" y="172" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">cos α</text>
  <text x="414" y="126" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">sen α</text>
  <text x="455" y="155" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778">x</text>
  <text x="308" y="20" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778">y</text>
  <text x="427" y="167" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">A (1, 0)</text>
</svg>
```

Como P está na circunferência de raio 1, valem dois limites e uma identidade:

    −1 ≤ sen α ≤ 1        −1 ≤ cos α ≤ 1        sen² α + cos² α = 1

Nos extremos dos eixos, as coordenadas dão os valores de imediato.

| Arco | Ponto | Seno | Cosseno |
| --- | --- | --- | --- |
| 0° | (1, 0) | 0 | 1 |
| 90° | (0, 1) | 1 | 0 |
| 180° | (−1, 0) | 0 | −1 |
| 270° | (0, −1) | −1 | 0 |

### Sinais nos quadrantes

O sinal do cosseno é o sinal de x; o do seno é o sinal de y. A tabela seguinte inclui a tangente, que é o quociente dos dois.

| Quadrante | Seno | Cosseno | Tangente |
| --- | --- | --- | --- |
| I | positivo | positivo | positiva |
| II | positivo | negativo | negativa |
| III | negativo | negativo | positiva |
| IV | negativo | positivo | negativa |

Um atalho: percorrendo os quadrantes I, II, III e IV, ficam positivos, nesta ordem, **todas** as razões, o **seno**, a **tangente** e o **cosseno**.

Trocar as coordenadas é um erro frequente. O cosseno acompanha o eixo horizontal e o seno, o vertical. Em 90°, o ponto é (0, 1), de modo que sen 90° = 1 e cos 90° = 0.

Os limites de −1 a 1 ajudam a descartar alternativas e a resolver problemas com parâmetro. Uma igualdade como sen x = 1,2 não tem solução, porque nenhum ponto do ciclo tem ordenada maior que 1.

> [!resolvido] Valores possíveis de um parâmetro
> **Enunciado:** para quais valores reais de m existe x com cos x = 3m − 2?
> **Raciocínio:** o cosseno fica entre −1 e 1, logo −1 ≤ 3m − 2 ≤ 1. Somando 2 às três partes, 1 ≤ 3m ≤ 3. Dividindo por 3, 1/3 ≤ m ≤ 1.
> **Resposta:** m pertence ao intervalo [1/3, 1].

Para saber o sinal de uma expressão, localize o quadrante e analise fator por fator. Se x está entre π e 3π/2, seno e cosseno são negativos e a tangente é positiva. O produto sen x · cos x é positivo. Já a soma sen x + cos x é negativa, porque as duas parcelas são negativas.

## Redução ao primeiro quadrante

Todo arco fora do primeiro quadrante tem um **arco de referência** agudo, que apresenta os mesmos valores em módulo. Ele nasce da simetria do ciclo: refletir o ponto P no eixo vertical, na origem ou no eixo horizontal preserva o tamanho das coordenadas e só muda sinais.

```mermaid Redução ao primeiro quadrante conforme a posição do arco y
flowchart TD
  A[Arco y entre 0° e 360°] --> B{Quadrante}
  B -->|I| C[x = y]
  B -->|II| D[x = 180° menos y]
  B -->|III| E[x = y menos 180°]
  B -->|IV| F[x = 360° menos y]
```

Em radianos, as fórmulas são π − y, y − π e 2π − y. O arco de referência é sempre medido **até o eixo horizontal**, nunca até o vertical.

O método prático tem quatro passos:

1. Reduza o arco à primeira volta, descartando as voltas completas.
2. Identifique o quadrante.
3. Calcule o arco de referência x.
4. Obtendo o valor da razão em x, basta atribuir a ele o sinal do quadrante original, seja o terceiro ou o quarto quadrante, por exemplo.

Por exemplo, 150° está no quadrante II, com referência 30° e cosseno negativo: cos 150° = −√3/2. Já 225° está no quadrante III, com referência 45° e seno negativo: sen 225° = −√2/2.

### Os arcos notáveis na volta inteira

Cada ângulo notável do primeiro quadrante tem três correspondentes nos demais. Eles formam um desenho simétrico no ciclo, e vale reconhecê-los de imediato. A tabela abaixo os agrupa pelo arco de referência.

| Referência | Quadrante I | Quadrante II | Quadrante III | Quadrante IV |
| --- | --- | --- | --- | --- |
| 30° | π/6 | 5π/6 | 7π/6 | 11π/6 |
| 45° | π/4 | 3π/4 | 5π/4 | 7π/4 |
| 60° | π/3 | 2π/3 | 4π/3 | 5π/3 |

Repare no padrão dos radianos. Com denominador 6, a referência é 30°; com denominador 4, é 45°; com denominador 3, é 60°. Assim, 5π/6 já informa a referência de 30° e o segundo quadrante, sem precisar converter para graus.

> [!resolvido] Redução direta em radianos
> **Enunciado:** calcule sen (37π/4) e cos (−19π/6).
> **Raciocínio:** em 37π/4, retire quatro voltas (8π = 32π/4): sobra 5π/4, no quadrante III, com referência π/4 e seno negativo. Em −19π/6, some duas voltas (4π = 24π/6): sobra 5π/6, no quadrante II, com referência π/6 e cosseno negativo.
> **Resposta:** sen (37π/4) = −√2/2 e cos (−19π/6) = −√3/2.

> [!resolvido] Arco com várias voltas
> **Enunciado:** calcule sen 1380° e cos (−17π/3).
> **Raciocínio:** 1380 − 3·360 = 300°, em IV, referência 60°, seno negativo. Para o segundo, some três voltas (6π = 18π/3): −17π/3 + 18π/3 = π/3.
> **Resposta:** sen 1380° = −√3/2 e cos (−17π/3) = 1/2.

### Arcos simétricos

Os arcos α e −α são simétricos em relação ao eixo horizontal. Por isso:

    cos (−α) = cos α        sen (−α) = −sen α        tg (−α) = −tg α

Arcos **suplementares** (α e 180° − α) têm o mesmo seno e cossenos opostos. Arcos que diferem de 180° têm senos e cossenos opostos, mas a mesma tangente.

> [!resolvido] Quais arcos têm o mesmo seno
> **Enunciado:** encontre, em [0, 2π), os arcos de seno igual a √3/2 e some-os.
> **Raciocínio:** o seno é positivo nos quadrantes I e II. A referência é π/3. Os arcos são π/3 e π − π/3 = 2π/3.
> **Resposta:** as soluções são π/3 e 2π/3, de soma π.

A mesma simetria localiza pontos em figuras. Se o ponto P corresponde ao arco de 25°, o seu simétrico em relação ao eixo vertical corresponde a 180° − 25° = 155°. O simétrico em relação à origem corresponde a 205°, e o simétrico em relação ao eixo horizontal, a 335°. Os quatro pontos são vértices de um retângulo inscrito no ciclo, de lados 2·cos 25° e 2·sen 25°.

Os vértices de um polígono regular inscrito, com um deles em A, também saem dessa ideia. Num hexágono, os arcos avançam de 60° em 60°: 0°, 60°, 120°, 180°, 240° e 300°.

Somar voltas não muda o seno nem o cosseno. Assim, todos os arcos π/3 + 2kπ e 2π/3 + 2kπ têm seno √3/2; por exemplo, 7π/3 é um deles.

## Tangente no ciclo

Trace a reta vertical que toca o ciclo no ponto A(1, 0), chamada **eixo das tangentes**. Prolongue a reta que passa pela origem e pelo ponto P até encontrar esse eixo. A ordenada do encontro é a tangente de α. Como tg α = sen α / cos α, ela:

- não existe quando cos α = 0, isto é, em 90° + 180°·k;
- vale zero quando sen α = 0, isto é, em 180°·k;
- pode assumir qualquer número real, sem limite;
- se repete a cada 180° (período π).

> [!resolvido] Tangente de um arco grande
> **Enunciado:** calcule tg 840°.
> **Raciocínio:** pelo período de 180°, 840 − 4·180 = 120°. Em II a tangente é negativa e a referência é 60°.
> **Resposta:** tg 840° = −√3.

## Cotangente, secante e cossecante

As três razões restantes são os inversos das anteriores:

    cotg α = cos α / sen α        sec α = 1 / cos α        cossec α = 1 / sen α

Cotangente é o inverso da tangente, secante é o inverso do cosseno e cossecante é o inverso do seno. Cada uma só existe quando o denominador não se anula.

| Razão | Não existe quando | Sinal igual ao de | Valores |
| --- | --- | --- | --- |
| cotg α | sen α = 0 | tangente | todos os reais |
| sec α | cos α = 0 | cosseno | módulo maior ou igual a 1 |
| cossec α | sen α = 0 | seno | módulo maior ou igual a 1 |

Atenção aos pares: a secante acompanha o **cosseno** e a cossecante acompanha o **seno**. As iniciais enganam, porque não se trata de "seno com secante". Como o seno e o cosseno nunca passam de 1 em módulo, os seus inversos nunca ficam entre −1 e 1. Uma igualdade como sec x = 0,5 é impossível.

A redução ao primeiro quadrante vale para as seis razões. Calcule o valor no arco de referência e aplique o sinal da razão de que a função é inversa.

> [!resolvido] As três inversas
> **Enunciado:** calcule sec 240° e cotg 330°.
> **Raciocínio:** cos 240° = −1/2, logo sec 240° = 1/(−1/2). Em 330°, tg = −√3/3 (referência 30°, quadrante IV), e a cotangente é seu inverso.
> **Resposta:** sec 240° = −2 e cotg 330° = −√3.

As inversas simplificam expressões. Em E = tg θ · cotg θ / cos θ, nos valores em que tudo existe, o produto tg θ · cotg θ vale 1. Sobra 1 / cos θ, ou seja, E = sec θ.

## Mapa da seção

A tabela resume os recursos do ciclo.

| Tarefa | Como fazer |
| --- | --- |
| Arco maior que uma volta | resto da divisão por 360° |
| Arco negativo | somar voltas até ficar positivo |
| Seno e cosseno | coordenadas y e x do ponto |
| Referência em II, III e IV | 180° − y, y − 180°, 360° − y |
| Sinal | olhar o quadrante original |
| Inversas | sec com cosseno, cossec com seno |

### Para fixar

- No ciclo de raio 1, o ponto do arco α tem coordenadas (cos α, sen α).
- Arcos côngruos diferem por múltiplos de 360° ou 2π.
- Seno é positivo nos quadrantes I e II; cosseno, em I e IV; tangente, em I e III.
- O arco de referência é medido até o eixo horizontal.
- O cosseno é par e o seno e a tangente são ímpares.
- A tangente tem período 180° e não existe em 90° e 270°.
- Secante é o inverso do cosseno; cossecante, do seno.
