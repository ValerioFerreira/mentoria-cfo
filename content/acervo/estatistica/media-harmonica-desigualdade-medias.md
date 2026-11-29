---
id: "estatistica/media-harmonica-desigualdade-medias"
titulo: "Média harmônica e desigualdade das médias"
objetivo: "Usar a relação G² = A · H para dois números."
materias: ["estatistica"]
base: [{"aula": "estatistica/a01", "paginas": "59-69"}]
edital: ["geral:4.1", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-33"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a01/s05: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a01/s05", "partes": "todas"}]
blocos: [{"titulo": "Média harmônica", "trecho": "estatistica/a01/s05"}, {"titulo": "Desigualdade das médias", "trecho": "estatistica/a01/s05"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a01/s05"}]
---
A média harmônica é a mais estranha das médias, e por isso a banca gosta dela. Ela aparece quando se calcula a velocidade média de um trajeto de ida e volta ou o consumo médio de combustível em trechos iguais. Esta seção mostra por que a média aritmética erra nesses casos, ensina a fórmula da média harmônica simples e ponderada e fecha com a relação de ordem entre as três médias: aritmética, geométrica e harmônica.

> [!objetivos]
> - Calcular a média harmônica simples e ponderada.
> - Identificar situações em que a média harmônica é a adequada.
> - Aplicar a desigualdade A ≥ G ≥ H e a condição de igualdade.
> - Usar a relação G² = A · H para dois números.

## Média harmônica

A **média harmônica** de n números positivos é o inverso da média aritmética dos inversos:

    H = n / (1/x₁ + 1/x₂ + … + 1/xₙ)

Os símbolos têm um significado direto: n é a quantidade de valores, e o denominador é a soma dos inversos de cada valor. Para os números 2, 3 e 6, os inversos são 1/2, 1/3 e 1/6, que somam 1. Logo H = 3/1 = **3**.

Para **dois** números a e b, a fórmula se simplifica:

    H = 2ab / (a + b)

### Por que a harmônica aparece nas velocidades

Um veículo faz a ida a 60 km/h e a volta, pelo mesmo caminho, a 40 km/h. A velocidade média **não** é 50 km/h. A velocidade média é a distância total dividida pelo tempo total. Suponha que o trecho tenha 120 km. A ida leva 120/60 = 2 horas. A volta leva 120/40 = 3 horas. O tempo total é 5 horas para 240 km, o que dá 240/5 = **48 km/h**. A média harmônica de 60 e 40 é 2 · 60 · 40/(60 + 40) = 4 800/100 = 48, o mesmo valor.

O motivo é que o veículo gasta **mais tempo** na velocidade baixa. A velocidade menor pesa mais na média, e a harmônica é sempre menor que a aritmética.

> [!resolvido] Velocidade média em trechos iguais
> **Enunciado.** Uma viatura percorre três trechos de mesma extensão, com velocidades de 30, 60 e 60 km/h. Qual é a velocidade média no percurso inteiro?
>
> **Raciocínio.** Como os trechos têm a mesma extensão, a velocidade média é a média harmônica das velocidades.
>
> **Conta.** Soma dos inversos: 1/30 + 1/60 + 1/60 = 2/60 + 1/60 + 1/60 = 4/60. Média harmônica: 3/(4/60) = 3 · 60/4 = 45.
>
> **Resposta.** 45 km/h. A média aritmética das velocidades seria 50 km/h, que está errada.

Confirmando pela definição: se cada trecho tem 60 km, os tempos são 2 h, 1 h e 1 h, para 180 km em 4 h, o que dá 45 km/h.

> [!pegadinha]
> Calcular a velocidade média de ida e volta pela média aritmética. A média aritmética só vale quando os **tempos** gastos são iguais. Se as **distâncias** são iguais, a média é harmônica.

| Situação | Grandeza igual | Média correta |
| --- | --- | --- |
| Duas velocidades durante o mesmo tempo | Tempo | Aritmética |
| Duas velocidades no mesmo percurso | Distância | Harmônica |
| Consumo (km por litro) em trechos iguais | Distância | Harmônica |
| Preço por unidade com mesmo gasto | Gasto | Harmônica |

### Média harmônica ponderada

Quando os valores têm pesos (como trechos de extensões diferentes), a fórmula usa a soma dos pesos no numerador:

    H = (p₁ + p₂ + … + pₙ) / (p₁/x₁ + p₂/x₂ + … + pₙ/xₙ)

> [!resolvido] Velocidade média com trechos desiguais
> **Enunciado.** Uma viatura percorre 60 km a 30 km/h e depois 120 km a 60 km/h. Qual é a velocidade média?
>
> **Raciocínio.** As distâncias são os pesos da média harmônica. Pode-se também calcular direto: distância total sobre tempo total.
>
> **Conta.** Distância: 60 + 120 = 180 km. Tempos: 60/30 = 2 h e 120/60 = 2 h, total de 4 h. Velocidade média: 180/4 = 45.
>
> **Resposta.** 45 km/h. A média aritmética (45) coincide apenas por acaso, pois os tempos são iguais.

Aqui, os tempos nos dois trechos são iguais (2 h), e por isso a média aritmética das velocidades, (30 + 60)/2 = 45, dá o mesmo resultado. Foi coincidência de um caso em que o tempo é igual, e não uma regra geral.

> [!bizu]
> Se o enunciado fala em "mesma distância" ou "mesmo percurso", pense em **harmônica**. Se fala em "mesmo tempo", pense em **aritmética**. E se fala em porcentagens de crescimento acumuladas, pense em **geométrica**.

### Velocidade média, tempo médio e vazão

Em todo problema de deslocamento, a velocidade média é definida como a **distância total** dividida pelo **tempo total**: vmed = Δs / Δt. A harmônica é apenas um atalho para o caso de trechos iguais. Quando a questão fornece tempos e distâncias, é seguro calcular direto pela definição. O tempo médio por unidade de distância, tmed, é o inverso da velocidade média.

Um segundo cenário clássico são as **torneiras** que enchem um **tanque**. A vazão de cada torneira é a fração do tanque que ela enche por hora. Quando as torneiras ficam ligadas ao mesmo tempo, as vazões se somam. A tabela traz três torneiras e o tempo que cada uma leva para encher o tanque sozinha.

| Torneira | Tempo sozinha (h) | Vazão (fração do tanque por hora) |
| --- | --- | --- |
| A | 6 | 1/6 |
| B | 12 | 1/12 |
| C | 4 | 1/4 |

Somando, 1/6 + 1/12 + 1/4 = 2/12 + 1/12 + 3/12 = 6/12 = 1/2 do tanque por hora. O tanque enche em **2 horas** com as três ligadas. A média harmônica dos tempos 6, 12 e 4 é 3/(1/2) = 6, e o tempo conjunto é essa média dividida pelo número de torneiras: 6/3 = 2. Esse é um uso direto da média harmônica: o tempo em que n máquinas iguais em ritmo médio fariam o trabalho é H/n.

> [!resolvido] Duas torneiras e um tanque
> **Enunciado.** Uma torneira enche um tanque em 6 horas, e outra, em 12 horas. Em quanto tempo as duas, juntas, enchem o tanque?
>
> **Raciocínio.** Somam-se as vazões, que são as frações do tanque por hora.
>
> **Conta.** 1/6 + 1/12 = 2/12 + 1/12 = 3/12 = 1/4 do tanque por hora. O tempo é o inverso: 4 horas.
>
> **Resposta.** 4 horas. Pela harmônica: H = 2 · 6 · 12/18 = 8, e 8/2 = 4.

As questões do tipo certo ou errado costumam apresentar afirmações como "a velocidade média é a média aritmética das velocidades", que é **falsa** em geral, ou "a velocidade média em trechos iguais é a média harmônica", que é **verdadeira**. Memorize as condições, e não apenas as fórmulas.

> [!atencao] Proporcionais
> Se as distâncias em cada trecho são **proporcionais** entre si, a média harmônica ponderada ainda é a correta, com as distâncias como pesos. Se os tempos são proporcionais, a correta é a aritmética ponderada pelos tempos.

## Desigualdade das médias

Para números positivos, as três médias se ordenam. A relação, chamada de **desigualdade das médias**, é:

    A ≥ G ≥ H

A média aritmética (A) é a maior, a geométrica (G) fica no meio, e a harmônica (H) é a menor. A **igualdade** só ocorre quando todos os valores são iguais. Se houver ao menos dois valores diferentes, as desigualdades são estritas: A > G > H.

Para os números 4 e 16, as três médias são:

- A = (4 + 16)/2 = **10**;
- G = √(4 · 16) = √64 = **8**;
- H = 2 · 4 · 16/(4 + 16) = 128/20 = **6,4**.

Vale 10 > 8 > 6,4, como previsto. A figura mostra as médias sobre a reta numérica, entre os dois valores.

```svg Posição das três médias entre os números 4 e 16
<svg viewBox="0 0 600 150" xmlns="http://www.w3.org/2000/svg">
  <line x1="40" y1="80" x2="560" y2="80" stroke="#0e1b2e" stroke-width="2" fill="none"/>
  <circle cx="40" cy="80" r="6" fill="#5b6778"/>
  <circle cx="560" cy="80" r="6" fill="#5b6778"/>
  <circle cx="144" cy="80" r="7" fill="#2563eb"/>
  <circle cx="213" cy="80" r="7" fill="#059669"/>
  <circle cx="300" cy="80" r="7" fill="#d4301f"/>
  <text x="40" y="110" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e" text-anchor="middle">4</text>
  <text x="560" y="110" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e" text-anchor="middle">16</text>
  <text x="144" y="55" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb" text-anchor="middle">H = 6,4</text>
  <text x="213" y="130" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#059669" text-anchor="middle">G = 8</text>
  <text x="300" y="55" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f" text-anchor="middle">A = 10</text>
</svg>
```

### Relação entre as três para dois números

Para **dois números positivos**, vale uma relação exata: o quadrado da média geométrica é o produto da aritmética pela harmônica.

    G² = A · H

Conferindo com 4 e 16: G² = 8² = 64, e A · H = 10 · 6,4 = 64. A relação ajuda a achar uma média quando as outras duas são conhecidas. Se A = 10 e H = 6,4, então G = √64 = 8. Ela **não vale** para três ou mais números.

> [!resolvido] Uso da relação G² = A·H
> **Enunciado.** Para dois números positivos, a média aritmética é 13 e a média geométrica é 12. Qual é a média harmônica?
>
> **Raciocínio.** Como G² = A · H, a harmônica é G² dividida por A.
>
> **Conta.** G² = 144. H = 144/13 ≈ 11,08.
>
> **Resposta.** Cerca de 11,08. Os dois números são 8 e 18: o produto é 144, a média aritmética é 13 e a harmônica é 2 · 8 · 18/26 = 288/26 ≈ 11,08.

Observe que a ordem H < G < A se confirma: 11,08 < 12 < 13.

### Os três números 2, 3 e 6

Com três números, A = 11/3 ≈ 3,67, G = (36)^(1/3) ≈ 3,30 e H = 3. A ordem 3,67 > 3,30 > 3 se confirma. Como o produto é 36, a raiz cúbica não é inteira. Isso mostra a vantagem de usar a desigualdade quando só se pede comparar as médias, sem calcular raízes.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Ordem das médias:** pede-se qual média é a maior ou a menor, e a resposta é sempre A ≥ G ≥ H.
- **Igualdade:** a questão pergunta em que condição as três médias são iguais, e a resposta é quando todos os valores são iguais.
- **Velocidade média:** o enunciado descreve ida e volta ou trechos iguais, e a armadilha é a média aritmética.
- **Relação G² = A·H:** é dada uma das três médias de dois números e pede-se outra.
- **Afirmações gerais:** a banca afirma que a média harmônica pode superar a aritmética, o que nunca ocorre com valores positivos.

> [!atencao] Valores positivos
> A desigualdade das médias vale para números **positivos**. Com zero, a harmônica não existe, e com negativos a geométrica pode não existir. Em questões, confira sempre o sinal dos dados.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Fórmula ou regra | Cuidado |
| --- | --- | --- |
| Harmônica simples | H = n / Σ (1/xᵢ) | Inverso da média dos inversos |
| Dois números | H = 2ab / (a + b) | Atalho para dois valores |
| Harmônica ponderada | H = Σ pᵢ / Σ (pᵢ/xᵢ) | Pesos como distâncias |
| Uso | Mesma distância (velocidades, consumo) | Mesmo tempo pede aritmética |
| Desigualdade | A ≥ G ≥ H | Igualdade só com valores iguais |
| Dois números | G² = A · H | Não vale para três ou mais |

### Para fixar

- A média harmônica é n dividido pela soma dos inversos dos valores.
- Para dois números, H = 2ab/(a + b).
- Em trechos de mesma distância, a velocidade média é a harmônica das velocidades.
- Em tempos iguais, a velocidade média é a aritmética.
- Na média harmônica ponderada, os pesos somam no numerador e dividem cada valor no denominador.
- Para números positivos, A ≥ G ≥ H.
- As três médias só são iguais quando todos os valores são iguais.
- Para dois números positivos, G² = A · H.
