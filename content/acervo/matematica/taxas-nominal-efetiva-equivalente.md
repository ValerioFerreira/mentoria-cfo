---
id: "matematica/taxas-nominal-efetiva-equivalente"
titulo: "Taxas nominal, efetiva e equivalente"
objetivo: "Converter taxas nominais em efetivas, calcular taxas equivalentes e comparar taxas em períodos diferentes."
materias: ["matematica"]
base: [{"aula": "matematica/a07", "paginas": "15-34"}]
edital: ["geral:1.7"]
prerequisitos: ["matematica/juros-compostos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 6.1 Exponential Functions (capitalização composta com n períodos) — https://openstax.org/books/college-algebra-2e/pages/6-1-exponential-functions — consultado em 2026-11-25"]
notas: "Inclui taxa real e inflação, úteis para comparar taxas; não há item de edital específico. Fatores calculados e arredondados. Cerca de 53% da referência, que repete conversões em questões comentadas. Aviso de cobertura: faltam números e índices dos exemplos de lá."
---
Contratos de crédito e aplicações anunciam taxas de muitas formas: "ao ano com capitalização mensal", "ao mês", "ao semestre". Para comparar propostas e calcular o montante, é preciso saber qual taxa realmente age em cada período e como mudar de uma unidade de tempo para outra.

Nesta seção você aprende a diferença entre taxa nominal e efetiva, a converter uma na outra, a calcular taxas equivalentes e proporcionais, a acumular taxas e a descontar a inflação.

> [!objetivos]
> - Distinguir taxa nominal de taxa efetiva pelo período de capitalização.
> - Converter taxa nominal em taxa efetiva por período e ao ano.
> - Calcular taxas equivalentes no regime composto.
> - Diferenciar taxa proporcional de taxa equivalente.
> - Acumular taxas e separar a taxa real da inflação.

## Taxa efetiva

A **taxa efetiva** é aquela cuja unidade de tempo coincide com a do **período de capitalização**, isto é, o intervalo em que os juros se somam ao saldo. Dizer "5% ao mês, capitalizados mensalmente" é o mesmo que dizer "5% ao mês". Quando a taxa aparece só com a unidade de tempo, entende-se que ela é efetiva.

São efetivas "8% ao trimestre, capitalização trimestral" e "15% ao ano, capitalização anual". É a taxa efetiva que entra na fórmula M = C(1 + i)ᵗ, com t contado em períodos de capitalização.

Para evitar confusão, é útil nomear as taxas pela unidade: i_mensal, i_bimestral, i_trimestral, i_semestral, i_anual. A letra indica o período em que ela age. Um capital de R$ 2.000 a 4% ao mês por 2 meses usa i_mensal = 0,04 e t = 2, com montante de 2.000 · 1,0816 = 2.163,20. Se a mesma questão trocasse o prazo para um trimestre, seria preciso t = 3, e não t = 1. Por isso, antes de calcular, escreva lado a lado a taxa, a sua unidade e o prazo na mesma unidade.

## Taxa nominal

A **taxa nominal** tem unidade de tempo **diferente** da capitalização, geralmente mais longa. Em "12% ao ano com capitalização mensal", o número 12% é só um rótulo: os juros se somam todo mês, a uma taxa que precisa ser calculada.

A tabela seguinte mostra exemplos e o período que vale.

| Enunciado | Tipo | Período de capitalização |
| --- | --- | --- |
| 3% ao mês, capitalização mensal | efetiva | mês |
| 24% ao ano, capitalização trimestral | nominal | trimestre |
| 18% ao ano, capitalização semestral | nominal | semestre |
| 10% ao bimestre, capitalização mensal | nominal | mês |
| 30% ao ano | efetiva | ano |

> [!pegadinha]
> Nunca use a taxa nominal direto em (1 + i)ᵗ. Quem manda é o **período de capitalização**: primeiro converta a taxa para esse período, depois conte o prazo nessa mesma unidade.

## Conversão da nominal em efetiva

A conversão é por **divisão proporcional**: reparte-se a taxa nominal pela quantidade de períodos de capitalização contidos na unidade da taxa.

    taxa do período = taxa nominal ÷ número de períodos

Uma taxa de 24% ao ano com capitalização trimestral tem 4 trimestres por ano, logo 6% ao trimestre. Para 18% ao ano capitalizados semestralmente, são 9% ao semestre. Se a taxa é nominal bimestral de 10% com capitalização mensal, cada bimestre tem 2 meses: 5% ao mês.

### Taxa efetiva anual

Conhecida a taxa do período, a efetiva anual é o acúmulo dos n períodos:

    taxa anual efetiva = (1 + i)ⁿ − 1

Em 12% ao ano capitalizados mensalmente, i = 1% ao mês e 1,01¹² ≈ 1,126825: a efetiva é 12,68% ao ano. Em 24% ao ano com capitalização trimestral, 1,06⁴ ≈ 1,2625, ou 26,25% ao ano.

| Nominal anual | Capitalização | Taxa do período | Efetiva anual |
| --- | --- | --- | --- |
| 18% | anual | 18% | 18,00% |
| 18% | semestral | 9% | 18,81% |
| 18% | trimestral | 4,5% | 19,25% |
| 18% | mensal | 1,5% | 19,56% |

Quanto mais frequente a capitalização, maior a taxa efetiva anual, para a mesma nominal. A efetiva só iguala a nominal quando há uma única capitalização no período.

> [!resolvido]
> **Enunciado**: um empréstimo de R$ 4.000 tem taxa de 36% ao ano, capitalizada mensalmente. Qual o montante após 3 meses? Use 1,03³ = 1,092727.
>
> 1. Taxa mensal: 36% ÷ 12 = 3%.
> 2. Prazo: 3 meses.
> 3. M = 4.000 · 1,092727 = 4.370,91.
>
> **Resposta**: R$ 4.370,91.

```mermaid Roteiro para usar uma taxa nominal
flowchart LR
  A["Ver o período de capitalização"] --> B["Dividir a taxa nominal"]
  B --> C["Contar o prazo nesse período"]
  C --> D["Aplicar M = C(1 + i)ᵗ"]
```

### Cadeia de conversões

Muitas questões pedem uma taxa em unidade diferente da capitalização. O caminho tem dois passos: **converter** a nominal na efetiva do período de capitalização e depois **igualar** essa efetiva ao período pedido, por potência ou raiz.

> [!resolvido]
> **Enunciado**: uma taxa nominal de 30% ao semestre é capitalizada bimestralmente. Qual a taxa efetiva semestral e a anual?
>
> 1. Um semestre tem 3 bimestres: 30% ÷ 3 = 10% ao bimestre.
> 2. Semestre: 1,1³ − 1 = 0,331, ou 33,1%.
> 3. Ano, com 2 semestres: 1,331² − 1 ≈ 0,7716, ou 77,16%.
>
> **Resposta**: 33,1% ao semestre e 77,16% ao ano.

Note que o ano também pode ser calculado direto, com 6 bimestres: 1,1⁶ ≈ 1,7716. Os dois caminhos coincidem.

A tabela a seguir mostra como a taxa de 5% por período se acumula.

| Períodos | Fator | Taxa acumulada |
| --- | --- | --- |
| 1 | 1,05 | 5% |
| 2 | 1,1025 | 10,25% |
| 3 | 1,157625 | 15,76% |
| 4 | 1,215506 | 21,55% |

## Taxas proporcionais e equivalentes

Duas taxas são **proporcionais** quando a razão entre elas é a razão entre os prazos: 3% ao mês é proporcional a 9% ao trimestre e a 36% ao ano. Duas taxas são **equivalentes** quando, aplicadas ao mesmo capital pelo mesmo prazo, produzem o **mesmo montante**.

No regime simples, taxas proporcionais são também equivalentes. No composto, **não são**: 3% ao mês durante um ano resultam em 1,03¹² ≈ 1,4258, ou 42,58% ao ano, bem acima de 36%.

> [!pegadinha]
> Em juros compostos, a conversão por divisão ou multiplicação só vale para passar de taxa **nominal** a efetiva do período. Para mudar o período de uma taxa **efetiva**, use potência ou raiz.

### Notação em fórmulas

Nos enunciados, é comum usar i_efetiva, i_nominal e i_equivalente. A conversão da nominal escreve-se como i_efetiva = i_nominal / k, em que k é o número de capitalizações dentro do período da taxa. Na forma decimal, 2,5% é 0,025. Para uma i_nominal de 5% ao semestre capitalizada trimestralmente, k = 2 e i_efetiva = 2,5% ao trimestre. A efetiva semestral é 1,025² − 1 = 0,050625, ou 5,0625%. Em enunciados, o índice também pode aparecer junto da letra (imensal, ibimestral, itrimestral, isemestral ou ianual), com o mesmo sentido.

### Fórmula da equivalência

Seja iₘ a taxa do período menor e iₙ a do maior, que contém k períodos menores. Então:

    1 + iₙ = (1 + iₘ)ᵏ

Do menor para o maior, **eleva-se** a k. Do maior para o menor, **extrai-se a raiz** de ordem k.

| Conversão | Cálculo | Exemplo |
| --- | --- | --- |
| mês para trimestre | (1 + i)³ − 1 | 3% vira 9,27% |
| mês para ano | (1 + i)¹² − 1 | 2% vira 26,82% |
| ano para semestre | √(1 + i) − 1 | 21% vira 10% |
| ano para bimestre | raiz sexta de (1 + i), menos 1 | ver exemplo abaixo |

> [!resolvido]
> **Enunciado**: qual a taxa semestral equivalente a 44% ao ano em juros compostos?
>
> 1. Um ano tem 2 semestres: 1 + i_a = (1 + i_s)².
> 2. 1,44 = (1 + i_s)², logo 1 + i_s = 1,2.
>
> **Resposta**: 20% ao semestre, e não 22%.

> [!resolvido]
> **Enunciado**: uma aplicação rende 2% ao mês. Qual a taxa equivalente ao quadrimestre? Use 1,02⁴ = 1,08243.
>
> 1. Um quadrimestre tem 4 meses.
> 2. 1,08243 − 1 = 0,08243.
>
> **Resposta**: cerca de 8,24% ao quadrimestre.

Quando o período pedido não contém um número inteiro do período dado, o expoente é fracionário. Para ir de 12% ao trimestre para a taxa de um semestre, k = 2: 1,12² − 1 = 25,44%. Para ir ao bimestre, k = 2/3 e o cálculo exige tabela ou calculadora: 1,12^(2/3) ≈ 1,0785.

Para conferir um resultado, aplique a taxa encontrada ao mesmo prazo original: se o montante coincide, as duas taxas são equivalentes. Esse teste não depende de fórmulas decoradas.

A tabela a seguir resume as taxas anuais equivalentes a algumas taxas mensais muito comuns.

| Taxa mensal | Anual proporcional | Anual equivalente |
| --- | --- | --- |
| 1% | 12% | 12,68% |
| 2% | 24% | 26,82% |
| 3% | 36% | 42,58% |
| 5% | 60% | 79,59% |

A diferença entre as duas colunas aumenta com a taxa. Em taxas pequenas, a aproximação proporcional parece boa, mas em taxas altas ela engana muito.

A mesma regra vale para prazos em dias. Pelo **ano comercial**, um mês tem 30 dias e o ano, 360. A taxa diária equivalente a 3% ao mês é a raiz trigésima de 1,03, menos 1, próxima de 0,0986% ao dia.

## Comparar propostas

A taxa efetiva é a régua comum. Duas condições nunca podem ser comparadas pelo número do anúncio se têm períodos ou capitalizações diferentes.

Para comparar taxas com capitalizações diferentes, leve todas ao mesmo período, em geral a efetiva anual. Um banco cobra 1,5% ao mês e outro cobra 19% ao ano. Como 1,015¹² ≈ 1,1956, o primeiro equivale a 19,56% ao ano, e o segundo, com 19%, é mais barato, embora o rótulo de 1,5% pareça pequeno.

Uma regra prática: no composto, a taxa do prazo maior é **maior** que a soma das taxas menores, e a taxa equivalente do prazo menor é **menor** que a divisão proporcional.

### Taxa embutida em uma compra a prazo

Quando o preço à vista tem desconto, quem paga mais tarde está pagando juros. Se um equipamento custa R$ 1.000 em 30 dias, mas sai por R$ 900 à vista, o comprador financia 900 e paga 1.000: a taxa do mês é 1.000 / 900 − 1 ≈ 11,11%. Ela é maior que os 10% do desconto, porque a base de cálculo é o valor à vista, menor que o preço cheio.

> [!resolvido]
> **Enunciado**: uma loja vende um item por R$ 600 à vista ou por R$ 636,54 para pagamento único em 2 meses. Qual a taxa mensal composta?
>
> 1. Fator total: 636,54 / 600 = 1,0609.
> 2. Raiz quadrada: 1 + i = 1,03.
>
> **Resposta**: 3% ao mês.

## Problema completo de conversão

Um problema típico junta a conversão com o cálculo do montante. O roteiro é: achar a taxa do período de capitalização, escrever o prazo na mesma unidade e só então aplicar a fórmula.

> [!resolvido]
> **Enunciado**: R$ 10.000 são aplicados a 20% ao ano, capitalizados semestralmente, por 18 meses. Qual o montante e a taxa efetiva anual?
>
> 1. Taxa semestral: 20% ÷ 2 = 10%.
> 2. Prazo: 18 meses equivalem a 3 semestres.
> 3. M = 10.000 · 1,1³ = 13.310.
> 4. Efetiva anual: 1,1² − 1 = 21%.
>
> **Resposta**: R$ 13.310 e 21% ao ano.

Se o prazo fosse de um ano, o montante seria 12.100, isto é, 10.000 · 1,21. Note que a taxa efetiva anual (21%) dá o mesmo resultado que dois semestres de 10%. Já usar 20% direto daria 12.000, que subestima o montante.

## Acumulação de taxas

Taxas sucessivas, iguais ou não, **multiplicam-se** em forma de fator:

    (1 + i total) = (1 + i₁) · (1 + i₂) · … · (1 + iₙ)

Aumentos de 5% e depois 3% resultam em 1,05 · 1,03 = 1,0815: 8,15%, e não 8%. Uma alta de 10% seguida de queda de 10% dá 1,1 · 0,9 = 0,99, perda de 1%.

A taxa **média** por período é a que, repetida, produz o mesmo total. Se o fator total de dois períodos é 1,44, a média é 20%, mesmo que as taxas tenham sido 12,5% e 28%, porque 1,125 · 1,28 = 1,44.

## Taxa aparente, taxa real e inflação

A **taxa aparente** (ou nominal de rendimento) é a anunciada. A **taxa real** desconta a **inflação** do período, o aumento médio dos preços. A relação é:

    (1 + aparente) = (1 + real) · (1 + inflação)

Quando o enunciado dá a taxa real e a inflação, faça o caminho inverso, multiplicando os fatores: real de 6% com inflação de 4% resulta em 1,06 · 1,04 = 1,1024, ou 10,24% aparente. Com rendimento de 15,5% e inflação de 5%, 1,155 ÷ 1,05 = 1,10. A taxa real é 10%, e não 10,5%. Se o rendimento for menor que a inflação, a taxa real é negativa, e o poder de compra cai.

> [!resolvido]
> **Enunciado**: uma aplicação rendeu 8% no ano em que a inflação foi de 4%. Qual a taxa real?
>
> 1. Fator real: 1,08 ÷ 1,04 ≈ 1,03846.
> 2. Subtraia 1.
>
> **Resposta**: cerca de 3,85% ao ano.

## Mapa da seção

A tabela resume cada tipo de taxa e como calculá-la.

| Tipo | Definição | Cálculo |
| --- | --- | --- |
| efetiva | mesma unidade da capitalização | usar direto |
| nominal | unidade diferente | dividir pelos períodos |
| proporcional | mesma razão que os prazos | multiplicar ou dividir |
| equivalente | mesmo montante | potência ou raiz |
| acumulada | taxas sucessivas | multiplicar fatores |
| real | descontada a inflação | dividir fatores |

### Para fixar

- Taxa efetiva tem a mesma unidade de tempo da capitalização.
- Taxa nominal se converte dividindo pelo número de períodos de capitalização.
- No regime composto, taxas proporcionais não são equivalentes.
- Equivalência: 1 + maior = (1 + menor) elevado ao número de períodos.
- Quanto mais capitalizações, maior a taxa efetiva anual para a mesma nominal.
- Taxas sucessivas se acumulam pelo produto dos fatores.
- A taxa real sai da divisão do fator aparente pelo fator de inflação.
