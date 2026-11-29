---
id: "matematica/progressao-geometrica"
titulo: "Progressão geométrica"
objetivo: "Calcular razão, termos, interpolações, somas finitas e infinitas e produtos em progressões geométricas."
materias: ["matematica"]
base: [{"aula": "matematica/a14", "paginas": "21-36"}]
edital: ["geral:1.9", "pcpe:8"]
prerequisitos: ["matematica/sequencias-numericas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 13 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
Em uma progressão geométrica, cada termo é o anterior multiplicado por um mesmo número. É assim que crescem investimentos a juros compostos, cadeias de transmissão e áreas que dobram.

As provas pedem a razão, um termo, a soma de muitos termos, a soma infinita e, em menor escala, o produto. Relembre que potências de mesma base se multiplicam somando os expoentes.

> [!objetivos]
> - Identificar uma PG, calcular a razão e classificá-la.
> - Aplicar o termo geral e a propriedade de três termos.
> - Interpolar meios geométricos.
> - Calcular somas finitas, somas infinitas, somatórios e produtos.

## Conceito, razão e classificação

Uma sequência de termos não nulos é uma **progressão geométrica (PG)** quando o quociente entre cada termo e o anterior é constante. Esse quociente é a **razão q**:

    q = aₙ/aₙ₋₁

Em (5, 15, 45, 135), q = 3. Em (80, 40, 20), q = 1/2. Para achá-la, **divida** um termo pelo antecessor.

A classificação depende do primeiro termo e da razão. A tabela reúne os casos.

| Tipo | Condição | Exemplo |
| --- | --- | --- |
| Crescente | a₁ > 0 e q > 1, ou a₁ < 0 e 0 < q < 1 | (2, 6, 18) ou (−8, −4, −2) |
| Decrescente | a₁ > 0 e 0 < q < 1, ou a₁ < 0 e q > 1 | (9, 3, 1) ou (−1, −5, −25) |
| Constante | q = 1 | (7, 7, 7) |
| Alternante | q < 0 | (3, −6, 12, −24) |
| Estacionária | q = 0, a partir do 2º termo | (4, 0, 0) |

A definição por quociente exclui termos nulos; alguns livros admitem q = 0, gerando a sequência estacionária.

Uma razão maior que 1 não garante crescimento: com a₁ negativo, q > 1 torna os termos cada vez menores, como em (−2, −6, −18), que é decrescente.

## Termo geral e propriedades

Multiplicando a₁ por q repetidas vezes:

    aₙ = a₁ · qⁿ⁻¹

Para dois termos quaisquer, aₙ = aₖ · qⁿ⁻ᵏ.

> [!resolvido] Termo distante
> Em uma PG com a₁ = 3 e q = 2, calcule o 9º termo.
> a₉ = 3 · 2⁸ = 3 · 256.
> Resposta: 768.

> [!resolvido] Razão a partir de dois termos
> Em uma PG de razão positiva, a₃ = 12 e a₆ = 96. Determine q e a₁.
> a₆ = a₃ · q³, logo 96 = 12 q³ e q³ = 8.
> Então q = 2, e a₁ = 12/4 = 3.
> Resposta: q = 2 e a₁ = 3.

Cuidado com o expoente par: se a₃ = 12 e a₅ = 48, q² = 4 e há **duas** razões, 2 e −2.

### Três termos consecutivos

Em (x, y, z) em PG, o quadrado do termo central é o produto dos extremos:

    y² = x · z

Quando os termos são positivos, y é a **média geométrica** √(x · z). Em problemas com produto, escreve-se y/q, y e y · q, e o produto é y³.

> [!resolvido] Três números em PG
> Três números positivos em PG têm produto 216 e soma 26. Quais são?
> Com y/q, y e yq, o produto é y³ = 216, logo y = 6.
> A soma dá 6/q + 6 + 6q = 26, ou 6q² − 20q + 6 = 0, isto é, 3q² − 10q + 3 = 0.
> As raízes são q = 3 e q = 1/3.
> Resposta: os números são 2, 6 e 18.

Termos equidistantes dos extremos têm o mesmo produto: se m + n = p + r, então aₘ · aₙ = a_p · a_r. Em (1, 2, 4, 8, 16), 1 · 16 = 2 · 8 = 4 · 4.

## Progressões aritméticas e geométricas lado a lado

Antes de escolher a fórmula, é preciso olhar para a forma de passagem de um termo a outro. Se a quantidade somada é fixa, a lista é uma progressão aritmética. Se o fator multiplicado é fixo, é geométrica. A tabela compara as duas.

| Aspecto | Aritmética | Geométrica |
| --- | --- | --- |
| Passagem | Soma da razão | Produto pela razão |
| Termo geral | a₁ + (n − 1)r | a₁ · qⁿ⁻¹ |
| Termo central de três | Média aritmética | Quadrado igual ao produto |
| Exemplo | (4, 8, 12, 16) | (4, 8, 16, 32) |

O comportamento é muito diferente. A partir de 4 e 8, a lista aritmética chega a 40 no décimo termo, enquanto a geométrica chega a 2048. Já o termo de ordem n da lista geométrica (3, 6, 12, …) é 3 · 2ⁿ⁻¹, e o décimo vale 1536.

Um padrão de crescimento geométrico aparece quando uma informação se espalha. Se, em cada rodada, o número de novas pessoas que a recebem é o dobro do número de pessoas da rodada anterior, e a primeira rodada alcança 2, as rodadas têm 2, 4, 8, … pessoas. Depois de dez rodadas, o total notificado é 2 + 4 + … + 1024 = 2046. Olhar apenas para a última rodada daria 1024, que é só um termo.

## Interpolação geométrica

Para colocar k meios entre dois números, monta-se uma PG com k + 2 termos. A razão vem de:

    q^(k + 1) = último/primeiro

> [!resolvido] Três meios geométricos
> Interpole 3 meios geométricos positivos entre 5 e 405.
> São 5 termos e 4 saltos: q⁴ = 405/5 = 81.
> Como os meios são positivos, q = 3.
> A sequência é (5, 15, 45, 135, 405).
> Resposta: 15, 45 e 135.

Interpolar não exige conhecer a razão de antemão: ela é a raiz de índice k + 1 do quociente entre os extremos. Se k + 1 é par, há duas raízes opostas, e o enunciado define qual usar, por exemplo ao pedir meios positivos. Se k + 1 é ímpar, a razão real é única. Para 2 meios entre 4 e −108, temos q³ = −27, q = −3, e os meios são −12 e 36.

## Soma dos termos

### Soma finita

Para q ≠ 1:

    Sₙ = a₁ · (qⁿ − 1)/(q − 1)

Se q = 1, todos os termos são iguais e Sₙ = n · a₁. A dedução vem de subtrair Sₙ de q · Sₙ, o que cancela quase todos os termos.

> [!resolvido] Cadeia de avisos
> Em um aviso por telefone, 1 pessoa avisa 3, cada uma dessas avisa outras 3, e assim por diante. Contando a pessoa inicial como 1º nível, quantas pessoas há até o 6º nível?
> A PG é (1, 3, 9, 27, 81, 243).
> S₆ = 1 · (3⁶ − 1)/(3 − 1) = 728/2.
> Resposta: 364 pessoas.

> [!pegadinha] Termo e soma
> "Quantas pessoas no 6º nível" pede a₆ = 243. "Quantas ao todo até o 6º nível" pede S₆ = 364.

### Soma infinita

Quando **−1 < q < 1** (q ≠ 0), os termos se aproximam de zero e a soma de infinitos termos tem um valor finito:

    S = a₁/(1 − q)

Se |q| ≥ 1, a soma não converge. Em 6 + 3 + 3/2 + …, q = 1/2 e S = 6/(1 − 1/2) = 12. A figura mostra como as somas parciais se aproximam de 12 sem ultrapassá-lo.

```grafico Somas parciais se aproximando de 12
{"tipo": "linhas", "titulo": "Somas parciais de 6 + 3 + 1,5 + …", "eixoX": "número de termos", "eixoY": "soma", "series": [{"rotulo": "Sₙ", "x": [1, 2, 3, 4, 5, 6, 7], "y": [6, 9, 10.5, 11.25, 11.625, 11.8125, 11.90625]}, {"rotulo": "limite 12", "x": [1, 2, 3, 4, 5, 6, 7], "y": [12, 12, 12, 12, 12, 12, 12]}]}
```

As dízimas periódicas são somas infinitas. Em 0,2727…, a₁ = 0,27 e q = 0,01, e S = 0,27/0,99 = 3/11.

> [!resolvido] Bola que salta
> Uma bola cai de 9 m e, a cada salto, sobe 2/3 da altura anterior. Qual é a distância total percorrida até parar?
> A descida inicial vale 9. Depois, cada subida e descida se repetem: subidas 6, 4, …, com q = 2/3.
> A soma das subidas é 6/(1 − 2/3) = 18.
> Cada subida tem uma descida igual: total 9 + 2 · 18.
> Resposta: 45 m.

### Somas infinitas em figuras

Figuras que se subdividem produzem somas infinitas. Considere um quadrado de área 64 cm². Liga-se o ponto médio de cada lado e obtém-se outro quadrado com metade da área; o processo se repete sem parar. As áreas formam a PG (64, 32, 16, …), com q = 1/2, e a soma de todas elas tende a 64/(1 − 1/2) = 128 cm². Repare que a soma é o dobro da área inicial, mesmo com infinitos termos.

O mesmo raciocínio vale para perímetros, exceto que a razão muda: o lado de cada novo quadrado é o anterior dividido por √2, então os perímetros têm razão √2/2, também menor que 1, e a soma existe. Para representar o processo, basta escrever os três primeiros níveis, identificar a razão e conferir que seu módulo é menor que 1. Sem essa conferência, a fórmula dá um número sem sentido. Com q = 2, por exemplo, a₁/(1 − q) seria negativo para a₁ positivo, o que é impossível numa soma de parcelas positivas.

## Somatório

A notação de somatório abrevia somas longas. O símbolo Σ vem com o índice, o primeiro valor embaixo e o último em cima. A expressão "Σ de k = 1 até 5 de 2ᵏ" significa 2 + 4 + 8 + 16 + 32 = 62. É a soma dos cinco primeiros termos de uma PG com a₁ = 2 e q = 2.

Quando o termo é uma expressão linear em k, como 3k + 1, a soma é de uma PA. Quando é uma potência com k no expoente, é de PG. Identifique a₁, a razão e a quantidade de termos, que vale final − inicial + 1, antes de aplicar a fórmula. Na soma de k = 3 até 8 há 6 termos.

## Produto dos n primeiros termos

O produto dos n primeiros termos de uma PG é:

    Pₙ = a₁ⁿ · q^(n(n − 1)/2)

O expoente de q vem da soma 0 + 1 + … + (n − 1), uma PA. Em (2, 4, 8, 16), P₄ = 2⁴ · 2⁶ = 2¹⁰ = 1024. Quando os termos são positivos, também vale Pₙ = (a₁ · aₙ)^(n/2). Se a₁ ou q forem negativos, determine o sinal contando quantos termos são negativos.

O produto cresce muito depressa, por isso convém simplificar com potências. Em uma PG com a₁ = 1 e q = 3, o produto dos 5 primeiros termos é 3⁰ · 3¹ · 3² · 3³ · 3⁴ = 3¹⁰. Em quantidade ímpar de termos, o produto é o termo central elevado a n: em (2, 6, 18), o produto 216 é igual a 6³. Essa propriedade resolve problemas em que se conhece o produto e se quer o termo do meio.

## Mapa da seção

| Objetivo | Fórmula |
| --- | --- |
| Razão | aₙ/aₙ₋₁ |
| Termo geral | a₁ · qⁿ⁻¹ |
| Três termos | y² = x · z |
| Interpolar k meios | q^(k+1) = último/primeiro |
| Soma finita | a₁(qⁿ − 1)/(q − 1) |
| Soma infinita | a₁/(1 − q), com │q│ < 1 |
| Produto | a₁ⁿ · q^(n(n−1)/2) |

### Para fixar

- Na PG, o quociente entre termos consecutivos é constante.
- q negativa gera sinais alternados; q > 1 com a₁ negativo gera PG decrescente.
- aₙ = a₁ · qⁿ⁻¹.
- Em três termos, o central ao quadrado é o produto dos extremos.
- Interpolar k meios exige k + 1 saltos.
- A soma finita usa q ≠ 1; com q = 1, vale n · a₁.
- A soma infinita só existe quando │q│ < 1.
