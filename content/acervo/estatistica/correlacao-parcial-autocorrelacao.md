---
id: "estatistica/correlacao-parcial-autocorrelacao"
titulo: "Correlação parcial e autocorrelação"
objetivo: "Demonstrar o impacto de transformações lineares sobre o coeficiente de Pearson."
materias: ["estatistica"]
base: [{"aula": "estatistica/a12", "paginas": "19-29"}]
edital: ["geral:6.1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-63"
fontes: ["Estatística Básica — W. O. Bussab e P. A. Morettin, Saraiva — consultado em 2026-11-26", "Introdução à Econometria: uma abordagem moderna — J. M. Wooldridge, Cengage Learning — consultado em 2026-11-26"]
notas: "Correção de 26/11/2026 (AGENTE-ESCRITA-14): o exemplo numérico da correlação parcial e o da mudança de origem foram refeitos com dados próprios; acrescentei a leitura por regressões auxiliares e um exemplo de autocorrelação em série horária. A cobertura da fonte (0,55) fica abaixo de 0,6 porque os termos que faltam são os números do exemplo antigo, retirado de propósito."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a12/s02", "partes": "todas"}]
blocos: [{"titulo": "O Conceito de Correlação Parcial: Isolando Efeitos Intervenientes", "trecho": "estatistica/a12/s02"}, {"titulo": "Fórmula Operacional da Correlação Parcial", "trecho": "estatistica/a12/s02"}, {"titulo": "O Conceito de Autocorrelação (Correlação Serial)", "trecho": "estatistica/a12/s02"}, {"titulo": "Propriedades Algébricas sob Transformações Lineares", "trecho": "estatistica/a12/s02"}, {"titulo": "Simplificação de Cálculos por Mudança de Escala e Origem", "trecho": "estatistica/a12/s02"}, {"titulo": "Exercício Resolvido", "trecho": "estatistica/a12/s02"}]
---
A compreensão da associação linear exige ir além da correlação simples bivariada. Em segurança pública e defesa civil, os fenômenos reais envolvem múltiplos fatores interligados. A relação entre criminalidade e densidade urbana sofre interferência econômica. Também o nível de estresse operacional altera o desempenho da equipe. Da mesma forma, os chamados de socorro ao longo dos meses exibem dependência temporal com registros pretéritos.

Nesta seção, estudamos a **correlação parcial**, que isola e controla variáveis intervenientes. Analisamos a **autocorrelação serial** em séries temporais. Por fim, examinamos as propriedades do coeficiente de Pearson sob transformações lineares de escala e origem.

> [!objetivos]
> - Compreender o conceito de correlação parcial e a notação técnica utilizada.
> - Aplicar a fórmula da correlação parcial de primeira ordem no controle de variáveis.
> - Definir autocorrelação temporal em séries históricas e resíduos de regressão.
> - Demonstrar o impacto de transformações lineares sobre o coeficiente de Pearson.

## O Conceito de Correlação Parcial: Isolando Efeitos Intervenientes

A **correlação parcial** quantifica a associação linear pura entre duas variáveis X e Y. Ela desconta a influência linear exercida por uma variável de controle Z.

Duas grandezas podem exibir alta correlação simples unicamente por causa de um fator comum oculto. Sem controlar esse fator, diagnostica-se uma correlação espúria.

### Notação Técnica Padronizada

A notação estatística adota subscritos separados por vírgula:
- `rXY,Z` (ou `r12.3`): correlação parcial entre X e Y mantendo Z constante.
- As variáveis antes da vírgula são os alvos da análise. As variáveis após a vírgula são os fatores controlados.
- Se controlarmos duas variáveis (Z e W), temos a correlação de segunda ordem `rXY,ZW`.

| Notação | Ordem do Coeficiente | Variáveis em Análise | Variáveis Sob Controle | Finalidade Metodológica |
|---|---|---|---|---|
| **rXY** | Ordem Zero (Simples) | X e Y | Nenhuma variável | Avaliar associação bivariada bruta |
| **rXY,Z** | Primeira Ordem | X e Y | Z controlada | Descontar efeito interveniente de Z |
| **rXY,ZW** | Segunda Ordem | X e Y | Z e W controladas | Isolar associação líquida entre X e Y |

## Fórmula Operacional da Correlação Parcial

O cálculo de `rXY,Z` decorre das correlações simples bivariadas `rXY`, `rXZ` e `rYZ`:

`rXY,Z = (rXY - rXZ · rYZ) / √{ [1 - (rXZ)²] · [1 - (rYZ)²] }`

O numerador mede a covariabilidade residual entre X e Y após subtrair a parcela explicada por Z. O denominador padroniza a expressão pelas variâncias não explicadas.

### Interpretação Prática dos Resultados

Comparar a correlação simples `rXY` com a correlação parcial `rXY,Z` revela a dinâmica real:
1. **Redução Acentuada**: Se `rXY` for alto e `rXY,Z` for próximo de zero, a relação passa toda por Z: ou era **espúria** (Z causa X e Y), ou Z é uma variável **mediadora** (X age sobre Y por meio de Z). O número sozinho não distingue os dois casos; quem decide é o conhecimento do fenômeno.
2. **Manutenção do Valor**: Se `rXZ = 0` e `rYZ = 0`, a correlação parcial iguala-se à correlação simples: `rXY,Z = rXY`.
3. **Efeito Supressor**: A correlação simples pode ser nula, mas a parcial tornar-se forte após controlar Z.

> [!exemplo]
> Num setor, foram medidos ao longo de um ano os chamados por semana (X), as avarias de viaturas (Y) e o volume de chuva (Z). Os coeficientes simples foram:
> - `rXY = 0,70`, `rXZ = 0,60`, `rYZ = 0,80`.
> 
> Aplicando a fórmula operacional:
> - Numerador: `0,70 − (0,60 · 0,80) = 0,70 − 0,48 = 0,22`.
> - Denominador: `√[ (1 − 0,36) · (1 − 0,64) ] = √[0,64 · 0,36] = √0,2304 = 0,48`.
> - Resultado: `rXY,Z = 0,22 / 0,48 ≅ 0,46`.
> Controlando a chuva, a correlação caiu do valor inicial de 0,70 para cerca de 0,46: parte da associação entre chamados e avarias vinha das semanas chuvosas, que aumentam as duas.

Uma forma equivalente de entender a correlação parcial ajuda a interpretar o resultado. Construindo duas regressões auxiliares, uma de X sobre Z e outra de Y sobre Z, e obtendo os resíduos de cada uma, a correlação simples entre esses resíduos é exatamente `rXY,Z`. Os resíduos guardam só a parte de X e de Y que não está relacionada com Z, o que garante que o efeito da terceira variável foi retirado. É por esse caminho que os programas (software) estatísticos calculam a medida quando há mais de uma variável de controle.

## O Conceito de Autocorrelação (Correlação Serial)

A **autocorrelação** mede a associação linear de uma mesma variável consigo mesma ao longo do tempo.

Em uma série temporal `Yt`, a autocorrelação de ordem k compara os valores no instante t com seus valores k períodos antes (`Yt-k`). O coeficiente amostral `rk` é expresso por:

`rk = [ Σ(Yt - Ȳ)(Yt-k - Ȳ) ] / [ Σ(Yt - Ȳ)² ]`

### Classificação da Autocorrelação

A autocorrelação varia de −1 a +1:
- **Positiva (`rk > 0`)**: Valores altos sucedem valores altos. Indica **tendência persistente** ou inércia temporal.
- **Negativa (`rk < 0`)**: Valores altos são seguidos por valores baixos. Apresenta padrão de **oscilação alternada**.
- **Nula (`rk ≈ 0`)**: Observações sucessivas não têm associação **linear** entre si. Isso não prova independência (pode haver dependência não linear); na série normal (gaussiana), porém, correlação nula equivale a independência e a série é um ruído branco.

Em uma série de chamados de emergência registrados por hora, por exemplo, os momentos de pico tendem a se repetir em posições próximas no tempo: horas diferentes, mas vizinhas, têm valores parecidos, e esse padrão aparece como autocorrelação positiva de ordem 1. Quando a série oscila em torno das médias de forma alternada, a autocorrelação de ordem 1 fica negativa.

| Tipo de Autocorrelação | Padrão Visual da Série | Significado Operacional | Implicação em Modelos |
|---|---|---|---|
| **Positiva Forte** | Curva suave e persistente | Inércia ou sazonalidade climática | Erros-padrão de MQO tendem a ficar subestimados (sobretudo se o regressor também tiver autocorrelação positiva) |
| **Negativa Forte** | Dentes de serra alternados | Alternância periódica forçada | Erros-padrão de MQO podem ficar superestimados (o efeito depende também do regressor) |
| **Nula** | Flutuações sem padrão aparente | Ausência de associação linear (não necessariamente independência) | Atende à premissa de erros não correlacionados de Gauss-Markov (as demais, como média zero e variância constante, são verificadas à parte) |

> [!atencao]
> Na regressão linear, a premissa vale para os **erros** do modelo: devem ser não correlacionados (no modelo clássico normal, independentes). Os resíduos ajustados servem para verificar essa premissa, embora nunca sejam exatamente independentes. Autocorrelação clara nos resíduos indica que a premissa foi violada. Se tivéssemos correlação serial nos erros, os testes t e F perderiam validade estatística.

## Propriedades Algébricas sob Transformações Lineares

Considere as transformações afins `U = a · X + b` e `V = c · Y + d`, com a ≠ 0 e c ≠ 0:

### Efeito da Adição de Constantes (Mudança de Origem)

A adição ou subtração de constantes b e d não altera os desvios em relação à média. Como `(Ui - Ū) = a · (Xi - X̄)`, a correlação linear permanece **rigorosamente inalterada**:
- Somar 100 em X não afeta o coeficiente.
- Subtrair 50 em Y preserva integralmente o valor de r.

### Efeito da Multiplicação por Constantes (Mudança de Escala)

A multiplicação por constantes afeta o numerador e o denominador:
- Se as constantes **a e c tiverem o mesmo sinal** (`a · c > 0`), o valor e o sinal de r **permanecem inalterados**:
  `r(U, V) = r(X, Y)`.
- Se as constantes **a e c tiverem sinais contrários** (`a · c < 0`), o coeficiente **inverte seu sinal algébrico**:
  `r(U, V) = -r(X, Y)`.

O valor absoluto de r nunca se altera: `|r(U, V)| = |r(X, Y)|`.

| Transformação Aplicada | Sinal de a e c | Coeficiente Resultante r(U, V) | Interpretação Direta |
|---|---|---|---|
| `U = X + 50`, `V = Y - 20` | Adição pura (a = 1, c = 1) | `r(U, V) = r(X, Y)` | Translação de eixos sem rotação |
| `U = 3·X`, `V = 2·Y` | Constantes positivas (a > 0, c > 0) | `r(U, V) = r(X, Y)` | Mudança de unidade preserva r |
| `U = -2·X`, `V = -5·Y` | Ambas negativas (a < 0, c < 0) | `r(U, V) = r(X, Y)` | Sinais negativos cancelam-se |
| `U = -4·X`, `V = 2·Y` | Sinais contrários (a < 0, c > 0) | `r(U, V) = -r(X, Y)` | Inversão estrita do sinal algébrico |

## Simplificação de Cálculos por Mudança de Escala e Origem

Enunciados com valores grandes tornam as contas trabalhosas. Vale simplificar os dados antes de calcular.

Considere, por exemplo, os litros de água gastos (X) e o tempo de combate em minutos (Y) de cinco ocorrências:
- `X = {400, 402, 403, 405, 406}`
- `Y = {120, 121, 124, 125, 127}`

Elevar 406 ao quadrado e multiplicá-lo por 127 consome tempo. Aplicando a mudança de origem `xi − 400` e `yi − 120`:
- `U = X − 400` → `U = {0, 2, 3, 5, 6}`
- `V = Y − 120` → `V = {0, 1, 4, 5, 7}`

O coeficiente de Pearson entre U e V é exatamente igual ao de X e Y: com `ΣU = 16`, `ΣV = 17`, `ΣUV = 81`, `ΣU² = 74` e `ΣV² = 91`, obtém-se `r = 26,6 / √(22,8 · 33,2) ≅ 0,967`, operando só com números pequenos. Da mesma forma, com valores múltiplos como 250, 300 e 400, pode-se dividir por 50 (`xi / 50` e `yi / 50`). O cálculo torna-se rápido e seguro.

> [!bizu]
> Diante de números grandes em tabelas de prova, subtraia uma constante de cada coluna. Desde que os fatores multiplicativos tenham o mesmo sinal, o resultado de r não se altera.

## Exercício Resolvido

A aplicação prática fixa os conceitos estudados.

> [!resolvido]
> **Questão (Inédita)**
> A correlação linear simples entre efetivo policial (X) e ocorrências (Y) é `rXY = +0,80`.
> Foram definidas novas variáveis:
> - `W = -3 · X + 50`
> - `K = 2 · Y - 100`
> 
> Sabendo que a variável iluminação pública (Z) apresenta `rXZ = 0,60` e `rYZ = 0,50`, determine:
> 1. A correlação `r(W, K)`;
> 2. A correlação parcial `rXY,Z`.
> 
> **Resolução detalhada:**
> 1. **Cálculo de r(W, K):**
>    As constantes multiplicativas têm sinais opostos (`-3` e `+2`). O sinal de r inverte-se:
>    `r(W, K) = -r(X, Y) = -0,80`.
> 2. **Cálculo da correlação parcial rXY,Z:**
>    - Numerador: `0,80 - (0,60 · 0,50) = 0,80 - 0,30 = 0,50`.
>    - Denominador: `√[ (1 - 0,36) · (1 - 0,25) ] = √[0,64 · 0,75] = √0,48 ≅ 0,6928`.
>    - Resultado: `rXY,Z = 0,50 / 0,6928 ≅ 0,72`.
> 
> **Gabarito definitivo: r(W, K) = -0,80 e rXY,Z ≅ 0,72.**

## Mapa da seção

```mermaid Síntese de Correlação Parcial e Autocorrelação
flowchart TD
    A["Análise Multivariada"] --> B["Correlação Parcial"]
    A --> C["Autocorrelação"]
    A --> D["Invariância Linear"]

    B --> B1["Isola terceira variável Z"]
    B --> B2["Fórmula: (rXY - rXZ·rYZ) / √[(1-rXZ²)(1-rYZ²)]"]

    C --> C1["Associação da série com defasagem k"]
    C --> C2["Verifica autocorrelação dos resíduos"]

    D --> D1["Soma de constante: preserva r"]
    D --> D2["Mesmo sinal multiplicativo: preserva r"]
    D --> D3["Sinais contrários: inverte sinal de r"]
```

| Tópico | Expressão Central | Regra Prática de Prova |
|---|---|---|
| **Correlação Parcial** | `rXY,Z = (rXY - rXZ·rYZ) / √[(1-rXZ²)(1-rYZ²)]` | Desconta influência linear da variável Z |
| **Autocorrelação** | `rk = [Σ(Yt-Ȳ)(Yt-k-Ȳ)] / [Σ(Yt-Ȳ)²]` | Mede dependência temporal com defasagem k |
| **Soma de Constante** | `r(X + b, Y + d) = r(X, Y)` | Translação pura não altera a correlação |
| **Mesmo Sinal** | `r(aX, cY) = r(X, Y)` com `a·c > 0` | Mudança de unidade preserva r |
| **Sinais Contrários** | `r(aX, cY) = -r(X, Y)` com `a·c < 0` | Inverte exclusivamente o sinal algébrico |

### Para fixar

- A correlação parcial mede a associação líquida entre duas variáveis após controlar uma terceira grandeza.
- A queda acentuada da correlação parcial em relação à simples indica relação espúria ou mediada pela variável de controle.
- Se a variável de controle for não correlacionada com as demais, a correlação parcial iguala-se à simples.
- A autocorrelação serial avalia a dependência linear de uma mesma série temporal defasada no tempo.
- A ausência de autocorrelação nos resíduos é pressuposto obrigatório para a validade dos testes da regressão.
- Adicionar ou subtrair constantes em X ou Y não modifica o coeficiente de Pearson.
- Multiplicar as variáveis por constantes com mesmo sinal preserva o valor de r.
- Multiplicar as variáveis por constantes com sinais opostos inverte o sinal algébrico de r.
- A mudança de escala e origem agiliza cálculos manuais sem alterar o resultado final.
