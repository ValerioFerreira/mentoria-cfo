---
id: "matematica/inequacoes-trigonometricas"
titulo: "Inequações trigonométricas"
objetivo: "Resolver inequações com seno, cosseno e tangente pelo ciclo trigonométrico, escrevendo os intervalos na primeira volta e nos reais."
materias: ["matematica"]
base: [{"aula": "matematica/a17", "paginas": "95-124"}]
edital: ["geral:4.8"]
prerequisitos: ["matematica/ciclo-trigonometrico", "matematica/equacoes-trigonometricas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-14"
fontes: ["OpenStax, Algebra and Trigonometry 2e, seção 7.3 (Unit Circle) — https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-3-unit-circle — consultado em 2026-11-25", "NIST Digital Library of Mathematical Functions, capítulo 4, seção 4.14 (Definitions and Periodicity) — https://dlmf.nist.gov/4.14 — consultado em 2026-11-25"]
notas: ""
---
Uma **inequação trigonométrica** pede os arcos em que uma razão é maior ou menor que um valor, como sen x > 1/2. A resposta não é uma lista de pontos, mas um ou mais **intervalos** de arcos. As provas cobram esse conjunto na primeira volta ou em todos os reais. O ciclo trigonométrico resolve quase todos os casos com um desenho.

> [!objetivos]
> - Representar a condição no ciclo e marcar os arcos que a satisfazem.
> - Resolver inequações de seno, cosseno e tangente.
> - Escrever a solução geral e decidir se os extremos entram.
> - Reduzir inequações com quadrados, arcos múltiplos e produtos.

## Método no ciclo

O roteiro é o mesmo para as três razões.

```mermaid Passos para resolver uma inequação no ciclo
flowchart TD
  A[Isole a razão] --> B[Resolva a equação de fronteira]
  B --> C[Marque os arcos de fronteira]
  C --> D[Escolha o arco que satisfaz]
  D --> E[Decida os extremos]
  E --> F[Some as voltas]
```

A **equação de fronteira** troca o sinal de desigualdade por igualdade. Seus arcos dividem o ciclo em pedaços. Em cada pedaço a razão fica sempre acima ou sempre abaixo do valor, e basta testar um ponto.

Antes de tudo, observe os limites. Como −1 ≤ sen x ≤ 1, a inequação sen x > 3 não tem solução. Já cos x < 2 vale para todo real. Com ≥ ou ≤, os extremos **entram**; com > ou <, ficam de fora.

Há três formas de apresentar a resposta, e as alternativas misturam todas. A **primeira volta** usa arcos de 0 a 2π. Um **intervalo dado** pode começar em arco negativo, como de −π a π. A **solução geral** acrescenta as voltas, com um inteiro k. Antes de calcular, leia qual delas foi pedida e se o intervalo é aberto ou fechado.

Para marcar a fronteira, use os arcos notáveis. Um valor de 1/2, √2/2 ou √3/2 aponta para as referências π/6, π/4 e π/3, nesta ordem no caso do seno. No cosseno, a ordem se inverte: 1/2 corresponde a π/3 e √3/2, a π/6. Para a tangente, √3/3, 1 e √3 correspondem a π/6, π/4 e π/3.

## Os seis tipos básicos

Quase toda questão, depois de simplificada, cai em um de seis tipos. A tabela abaixo mostra o formato da solução geral, com a entre −1 e 1 para seno e cosseno. Nela, β é o arco de fronteira. Para o seno e a tangente, é o que está entre −π/2 e π/2; para o cosseno, o que está entre 0 e π. Em todas as linhas, k é inteiro.

| Tipo | Solução geral |
| --- | --- |
| sen x > a | β + 2kπ < x < π − β + 2kπ |
| sen x < a | π − β + 2kπ < x < 2π + β + 2kπ |
| cos x > a | −β + 2kπ < x < β + 2kπ |
| cos x < a | β + 2kπ < x < 2π − β + 2kπ |
| tg x > a | β + kπ < x < π/2 + kπ |
| tg x < a | −π/2 + kπ < x < β + kπ |

Não é preciso decorar a tabela. Cada linha sai do desenho, e o desenho evita trocas de extremos. Consequentemente, o passo mais seguro é sempre marcar a fronteira no ciclo e testar um arco simples, como 0 ou π/2, para saber de que lado fica a solução.

## Inequações com seno

O seno é a **ordenada**. A condição sen x > a seleciona os pontos do ciclo **acima** da reta horizontal y = a. Já sen x < a seleciona os pontos abaixo.

```svg Região do ciclo em que o seno supera um meio
<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg">
  <line x1="160" y1="140" x2="440" y2="140" stroke="#5b6778" stroke-width="1.5"/>
  <line x1="300" y1="20" x2="300" y2="260" stroke="#5b6778" stroke-width="1.5"/>
  <circle cx="300" cy="140" r="110" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <path d="M 395.3 85 A 110 110 0 0 0 204.7 85" fill="none" stroke="#d4301f" stroke-width="6"/>
  <line x1="170" y1="85" x2="430" y2="85" stroke="#2563eb" stroke-width="2" stroke-dasharray="7 4"/>
  <circle cx="395.3" cy="85" r="5" fill="#ffffff" stroke="#d4301f" stroke-width="2"/>
  <circle cx="204.7" cy="85" r="5" fill="#ffffff" stroke="#d4301f" stroke-width="2"/>
  <text x="404" y="76" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">π/6</text>
  <text x="165" y="76" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">5π/6</text>
  <text x="436" y="90" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">y = 1/2</text>
</svg>
```

Na figura, os pontos destacados têm ordenada maior que 1/2. A solução na primeira volta é π/6 < x < 5π/6. Em todos os reais, somam-se voltas: π/6 + 2kπ < x < 5π/6 + 2kπ.

> [!resolvido] Seno maior ou igual a um valor negativo
> **Enunciado:** resolva sen x ≥ −1/2 em [0, 2π].
> **Raciocínio:** a fronteira está em 7π/6 e 11π/6. Ficam de fora apenas os arcos abaixo da reta y = −1/2, que vão de 7π/6 a 11π/6. Os extremos entram, porque há igualdade.
> **Resposta:** S = {x | 0 ≤ x ≤ 7π/6 ou 11π/6 ≤ x ≤ 2π}.

Quando o conjunto inclui o ponto de partida do ciclo, a resposta aparece em **dois intervalos** na primeira volta, como no exemplo. Na solução geral, pode-se escrever um único intervalo, começando num arco negativo: −π/6 + 2kπ ≤ x ≤ 7π/6 + 2kπ.

Para conferir, tome x = π/2, que está no conjunto: sen π/2 = 1 é maior que −1/2. Já x = 3π/2 está fora, pois sen 3π/2 = −1.

> [!resolvido] Seno menor que um valor
> **Enunciado:** resolva 2·sen x + √3 < 0 nos reais.
> **Raciocínio:** isolando, sen x < −√3/2. A fronteira está em 4π/3 e 5π/3, e a região abaixo da reta fica entre eles.
> **Resposta:** 4π/3 + 2kπ < x < 5π/3 + 2kπ.

Uma inequação de seno também define o **domínio** de expressões com raiz. A expressão √(2·sen x − 1) só existe quando 2·sen x − 1 ≥ 0, isto é, sen x ≥ 1/2. Na primeira volta, o domínio é π/6 ≤ x ≤ 5π/6.

## Inequações com cosseno

O cosseno é a **abscissa**. A condição cos x > a pega os pontos **à direita** da reta vertical x = a; cos x < a, os pontos à esquerda.

Os arcos de fronteira são simétricos em relação ao eixo horizontal, α e 2π − α. Assim:

| Condição | Solução em [0, 2π] |
| --- | --- |
| cos x > 1/2 | 0 ≤ x < π/3 ou 5π/3 < x ≤ 2π |
| cos x < 1/2 | π/3 < x < 5π/3 |
| cos x ≥ −√2/2 | 0 ≤ x ≤ 3π/4 ou 5π/4 ≤ x ≤ 2π |
| cos x ≤ −√2/2 | 3π/4 ≤ x ≤ 5π/4 |

> [!pegadinha] Direita não é cima
> Resolver cos x > a como se fosse seno é o erro clássico. No cosseno, a reta de fronteira é **vertical**, e os arcos simétricos somam 2π. No seno, a reta é horizontal, e os arcos somam π ou 3π.

> [!resolvido] Intervalo com arcos negativos
> **Enunciado:** resolva cos x > √3/2 para x entre −π e π.
> **Raciocínio:** a fronteira está em −π/6 e π/6. À direita da reta ficam os arcos próximos de zero.
> **Resposta:** −π/6 < x < π/6.

Nos reais, a solução geral é −π/6 + 2kπ < x < π/6 + 2kπ. Para o lado esquerdo, cos x < −1/2 dá 2π/3 + 2kπ < x < 4π/3 + 2kπ.

Há também situações aplicadas. Suponha que a altura, em metros, de uma plataforma seja h = 10 + 4·cos t, com t em radianos na primeira volta. A plataforma fica a pelo menos 12 m quando 4·cos t ≥ 2, ou seja, cos t ≥ 1/2. Isso ocorre para 0 ≤ t ≤ π/3 ou 5π/3 ≤ t ≤ 2π.

## Inequações com tangente

A tangente se lê no eixo vertical que toca o ciclo em (1, 0). Ela **cresce** em cada trecho entre duas assíntotas, que são os arcos π/2 + kπ, em que não existe. A solução de tg x > a vai do arco de fronteira até a próxima assíntota:

    α + kπ < x < π/2 + kπ

Para tg x < a, vai da assíntota anterior até o arco de fronteira:

    −π/2 + kπ < x < α + kπ

Aqui α é o arco entre −π/2 e π/2 com tg α = a. O intervalo em π/2 + kπ é **sempre aberto**, mesmo com ≥ ou ≤.

> [!resolvido] Tangente na primeira volta
> **Enunciado:** resolva tg x ≤ √3 no intervalo [0, 2π].
> **Raciocínio:** a fronteira está em π/3 e 4π/3. Vale de zero até π/3, depois de π/2 (aberto) até 4π/3, e depois de 3π/2 (aberto) até 2π. Nos arcos 0, π e 2π, a tangente é zero, menor que √3.
> **Resposta:** [0, π/3] ∪ (π/2, 4π/3] ∪ (3π/2, 2π].

Para o argumento x/2, vale o caminho inverso do argumento duplo: o intervalo de u é menor. Se x vai de 0 a 2π, u = x/2 vai de 0 a π. A condição tg (x/2) > 1 equivale a π/4 < u < π/2 e, multiplicando por 2, π/2 < x < π.

Nessa escrita, o colchete inclui o extremo e o parêntese o exclui. O símbolo ∪ indica a união dos intervalos.

> [!atencao] Assíntota sempre fora
> Em arcos onde a tangente não existe, não há valor a comparar. Fechar o intervalo em π/2 ou 3π/2 é erro, qualquer que seja o sinal da desigualdade.

## Casos compostos

### Quadrados

Uma condição com quadrado se desdobra em duas possibilidades, uma para cada sinal. É preciso analisar as duas e, quando são alternativas, reunir os arcos. Para cos² x ≤ 1/4, temos −1/2 ≤ cos x ≤ 1/2. Na primeira volta, são os arcos entre π/3 e 2π/3 e entre 4π/3 e 5π/3, com extremos.

Para sen² x > 3/4, ficam sen x > √3/2 ou sen x < −√3/2. A solução é π/3 < x < 2π/3 ou 4π/3 < x < 5π/3, resumida em π/3 + kπ < x < 2π/3 + kπ.

> [!resolvido] Argumento 2x
> **Enunciado:** resolva sen 2x > 1/2 em [0, 2π].
> **Raciocínio:** faça u = 2x, que percorre [0, 4π]. Em duas voltas, sen u > 1/2 vale em π/6 < u < 5π/6 e em 13π/6 < u < 17π/6. Divida por 2.
> **Resposta:** π/12 < x < 5π/12 ou 13π/12 < x < 17π/12.

### Condição dupla

Em 0 ≤ cos x < √2/2, intercepte duas condições. A primeira, cos x ≥ 0, dá arcos até π/2 e a partir de 3π/2. A segunda exclui os arcos próximos de zero. Resultam π/4 < x ≤ π/2 e 3π/2 ≤ x < 7π/4.

A mesma ideia compara duas razões. Para sen x > cos x, marque os arcos em que as duas são iguais, π/4 e 5π/4. Teste x = π/2: o seno vale 1 e o cosseno, zero. Logo, a solução na primeira volta é π/4 < x < 5π/4.

É útil distinguir os conectivos. Condições que precisam valer ao mesmo tempo pedem a solução **simultânea**, que é a interseção dos conjuntos. Condições alternativas, ligadas por "ou", pedem a união. Desenhar cada condição em um ciclo separado, o dos senos e o dos cossenos, evita confundir os ângulos de uma com os da outra e deixa claro o que sobra no final.

### Produto e quadrática

Em um produto, estude o **sinal** de cada fator. Para (2·cos x − 1)·sen x > 0, em [0, π], o seno é positivo no interior do intervalo. Basta então cos x > 1/2, e a solução é 0 < x < π/3.

Numa quadrática, troque a razão por y, ache o intervalo em y e volte ao ciclo. Em 2y² − y − 1 < 0, com y = sen x, as raízes são −1/2 e 1. A desigualdade pede −1/2 < sen x < 1. Na primeira volta, são os arcos com ordenada acima de −1/2, menos o ponto π/2. Por isso a resposta é [0, π/2) ∪ (π/2, 7π/6) ∪ (11π/6, 2π].

Quando a questão pede quantos valores de um tipo satisfazem a condição, resolva primeiro e conte depois. Com cos x > 1/2 e x múltiplo inteiro de π/6 na primeira volta, de 0 a 11π/6, servem 0, π/6 e 11π/6, ou seja, três arcos.

## Mapa da seção

A tabela resume a leitura no ciclo.

| Razão | Onde ler | Sentido de maior |
| --- | --- | --- |
| seno | eixo vertical | para cima |
| cosseno | eixo horizontal | para a direita |
| tangente | eixo tangente em (1, 0) | cresce até a assíntota |

### Para fixar

- A fronteira vem da equação correspondente.
- Seno maior que a: pontos acima da reta y = a.
- Cosseno maior que a: pontos à direita da reta x = a.
- A tangente nunca inclui π/2 + kπ.
- Sinal de igualdade inclui os extremos, exceto nas assíntotas.
- A solução geral soma 2kπ para seno e cosseno e kπ para tangente.
- Com argumento 2x, amplie o intervalo antes de dividir.
