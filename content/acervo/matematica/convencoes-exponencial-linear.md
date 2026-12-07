---
id: "matematica/convencoes-exponencial-linear"
titulo: "Convenções exponencial e linear"
objetivo: "Calcular montantes com prazo fracionário pelas convenções exponencial e linear e usar tabelas de fatores."
materias: ["matematica"]
base: [{"aula": "matematica/a07", "paginas": "35-50"}]
edital: ["geral:1.7"]
prerequisitos: ["matematica/juros-compostos", "matematica/taxas-nominal-efetiva-equivalente"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 6.1 Exponential Functions (juros compostos com expoente) — https://openstax.org/books/college-algebra-2e/pages/6-1-exponential-functions — consultado em 2026-11-25"]
notas: "Convenção linear e tabela financeira são tópicos de matemática financeira; os fatores fracionários foram calculados e arredondados a seis casas nos exemplos. A leitura de tabela financeira (fator de acumulação) está incluída porque aparece no material-base das mesmas páginas. Cerca de 60% da referência. Aviso de cobertura: faltam números dos exemplos do material-base."
---
Nem todo prazo de uma aplicação é um número inteiro de períodos. Uma dívida a juros compostos ao mês pode vencer em dois meses e quinze dias. A parte que sobra precisa de uma regra de cálculo, e há duas: a **convenção exponencial** e a **convenção linear**.

Nesta seção você aprende a separar a parte inteira da parte fracionária do prazo, a calcular o montante pelas duas convenções, a compará-las e a ler uma tabela de fatores quando ela é fornecida.

> [!objetivos]
> - Converter o prazo para a unidade da taxa, separando parte inteira e fracionária.
> - Calcular o montante pela convenção exponencial.
> - Calcular o montante pela convenção linear.
> - Comparar os resultados e identificar qual convenção favorece o credor.
> - Ler tabelas de fatores de acumulação.

## O prazo fracionário

Antes de escolher a convenção, escreva o prazo na **unidade da taxa**. Com taxa mensal, o prazo é contado em meses; com taxa anual, em anos. Depois, separe:

    t = n + f

em que **n** é o número inteiro de períodos e **f** é a fração de período, com 0 ≤ f < 1.

Pelo ano comercial, o mês tem 30 dias e o ano, 360. A tabela seguinte mostra conversões usuais.

| Prazo | Unidade da taxa | n + f |
| --- | --- | --- |
| 2 meses e 15 dias | mês | 2 + 0,5 |
| 3 meses e 10 dias | mês | 3 + 1/3 |
| 5 meses e 18 dias | mês | 5 + 0,6 |
| 1 ano e 6 meses | ano | 1 + 0,5 |
| 2 anos e 3 meses | ano | 2 + 0,25 |

A fração é sempre o que falta dividido pelo tamanho do período: dias por 30, se o período é o mês; meses por 12, se é o ano.

> [!pegadinha]
> Não escreva 2 meses e 15 dias como 2,15 meses. Quinze dias são **meio** mês, ou 0,5. Do mesmo modo, 1 ano e 6 meses é 1,5 ano, e não 1,6.

## Convenção exponencial

Na **convenção exponencial**, o regime composto vale para todo o prazo, inclusive a fração:

    M = C · (1 + i)ⁿ⁺ᶠ = C · (1 + i)ⁿ · (1 + i)ᶠ

O fator fracionário é uma raiz. Para f = 0,5, vale (1 + i)^(1/2), a raiz quadrada de 1 + i. Para f = 1/3, é a raiz cúbica. Como essas raízes são difíceis à mão, o enunciado costuma fornecer o valor.

Essa convenção coincide com a **taxa equivalente**: o fator (1 + i)ᶠ é o montante de um capital unitário aplicado pela fração do período à taxa equivalente.

> [!resolvido]
> **Enunciado**: R$ 2.000 são aplicados a 10% ao mês por 2 meses e 15 dias, convenção exponencial. Use √1,1 = 1,048809.
>
> 1. Prazo: t = 2,5 meses.
> 2. Parte inteira: 1,1² = 1,21.
> 3. Fator total: 1,21 · 1,048809 = 1,269059.
> 4. M = 2.000 · 1,269059 = 2.538,12.
>
> **Resposta**: R$ 2.538,12.

> [!resolvido]
> **Enunciado**: R$ 10.000 a 8% ao ano por 1 ano e 6 meses, convenção exponencial. Use √1,08 = 1,039230.
>
> 1. t = 1,5 ano.
> 2. Fator: 1,08 · 1,039230 = 1,122369.
> 3. M = 10.000 · 1,122369 = 11.223,69.
>
> **Resposta**: R$ 11.223,69.

## Convenção linear

Na **convenção linear**, a parte inteira segue o regime composto e a **fração** é calculada em juros **simples** sobre o montante da parte inteira:

    M = C · (1 + i)ⁿ · (1 + i · f)

Primeiro se capitaliza o número inteiro de períodos. Depois se acrescenta a fração, com a taxa multiplicada pela fração. Não é preciso extrair raízes.

> [!resolvido]
> **Enunciado**: os mesmos R$ 2.000 a 10% ao mês por 2 meses e 15 dias, convenção linear.
>
> 1. Parte inteira: 2.000 · 1,1² = 2.420.
> 2. Fração: 1 + 0,10 · 0,5 = 1,05.
> 3. M = 2.420 · 1,05 = 2.541.
>
> **Resposta**: R$ 2.541.

> [!resolvido]
> **Enunciado**: R$ 3.000 a 4% ao mês por 3 meses e 10 dias, convenção linear. Use 1,04³ = 1,124864.
>
> 1. Montante inteiro: 3.000 · 1,124864 = 3.374,59.
> 2. Fração: f = 10/30 = 1/3, fator 1 + 0,04/3 ≈ 1,013333.
> 3. M = 3.374,59 · 1,013333 ≈ 3.419,59.
>
> **Resposta**: cerca de R$ 3.419,59.

A ordem importa pouco: como é um produto, multiplicar primeiro o fator inteiro ou o linear dá o mesmo resultado.

## Comparação entre as convenções

Para uma fração entre 0 e 1, o fator linear (1 + i · f) é **maior** que o exponencial (1 + i)ᶠ. Isso segue a regra geral de que, antes de um período completo, os juros simples rendem mais que os compostos. Portanto, a convenção linear sempre dá montante maior ou igual ao da exponencial, e a diferença só some se f = 0 ou se o prazo for inteiro.

A tabela compara os fatores da fração.

| Taxa | f | Linear | Exponencial |
| --- | --- | --- | --- |
| 2% | 0,5 | 1,010000 | 1,009950 |
| 5% | 0,5 | 1,025000 | 1,024695 |
| 10% | 0,5 | 1,050000 | 1,048809 |
| 10% | 1/3 | 1,033333 | 1,032280 |

```grafico Fator linear e fator exponencial para taxa de 60% por período
{"tipo": "funcao", "titulo": "Fatores entre 0 e 1 período (i = 60%)", "eixoX": "f", "eixoY": "fator", "dominio": [0, 1], "funcoes": [{"expr": "1+0.6*x", "rotulo": "linear"}, {"expr": "1.6**x", "rotulo": "exponencial"}]}
```

No gráfico, usamos uma taxa alta para ampliar a diferença. As curvas se encontram em f = 0 e f = 1, e no meio a linear fica acima.

```mermaid Roteiro para um prazo fracionário
flowchart TD
  A["Prazo na unidade da taxa"] --> B["Separar n e f"]
  B --> C["Exponencial: (1+i) elevado a n + f"]
  B --> D["Linear: (1+i) elevado a n, vezes (1 + i·f)"]
```

O credor se beneficia da convenção linear; o devedor, da exponencial. Se o enunciado não disser a convenção, verifique os dados fornecidos: se o enunciado dá o valor de uma raiz, como (1,02)^(1/2), ou de um fator com expoente fracionário, é sinal de que espera a exponencial, porque a linear não precisa desses valores.

> [!pegadinha]
> Na convenção linear, o termo i · f multiplica o **montante da parte inteira**, e não o capital original. Somar juros simples de meio mês sobre o capital inicial dá um valor menor que o correto.

## Capital, taxa e prazo fracionários

As fórmulas podem ser invertidas. Para achar o capital, divida o montante pelo fator total.

> [!resolvido]
> **Enunciado**: qual capital, a 10% ao mês e convenção linear, gera R$ 12.705 em 2 meses e 15 dias?
>
> 1. Fator: 1,21 · 1,05 = 1,2705.
> 2. C = 12.705 / 1,2705 = 10.000.
>
> **Resposta**: R$ 10.000.

Para a diferença entre os dois montantes de uma mesma aplicação, calcule cada um e subtraia. No exemplo de R$ 2.000, a diferença é 2.541 − 2.538,12 = 2,88 reais.

A taxa pode ser a incógnita. Se R$ 8.000 viram R$ 9.240 em 1 mês e 15 dias na convenção linear a uma taxa i, o fator é 9.240 / 8.000 = 1,155 e vale (1 + i)(1 + 0,5i) = 1,155. Testando i = 10%, temos 1,1 · 1,05 = 1,155, e a taxa é 10% ao mês. Sem testar, a equação é do 2º grau em i.

Para achar o prazo fracionário, calcule primeiro quantos períodos inteiros cabem no fator e depois descubra a sobra. Com 10% ao mês e fator linear 1,2705, a parte inteira é 2, pois 1,21 está abaixo e 1,331 acima. A sobra é 1,2705 / 1,21 = 1,05, então 1 + 0,1f = 1,05 e f = 0,5: o prazo é de 2 meses e meio.

## Tabela de fatores de acumulação

Quando a potência é trabalhosa, a prova traz uma tabela de fatores (1 + i)ⁿ. Em geral, a linha indica o número de períodos n e a coluna, a taxa i. A tabela abaixo é um trecho.

| n | 2% | 3% | 5% | 7% |
| --- | --- | --- | --- | --- |
| 2 | 1,0404 | 1,0609 | 1,1025 | 1,1449 |
| 4 | 1,0824 | 1,1255 | 1,2155 | 1,3108 |
| 8 | 1,1717 | 1,2668 | 1,4775 | 1,7182 |

Para usar: converta a taxa para a do período de capitalização, ache a linha do número de períodos e leia o cruzamento. Uma taxa nominal de 12% ao semestre com capitalização bimestral vira 4% ao bimestre. Já 6% ao trimestre com capitalização mensal correspondem a 2% ao mês (taxa proporcional, 6% ÷ 3, que é a taxa efetiva do mês; não é a taxa equivalente): para 8 meses, o fator é 1,1717. Um capital de R$ 5.000 resulta em 5.000 · 1,1717 = 5.858,50.

Se o prazo não está na linha, some expoentes: o fator de n = 6 é o produto do fator de 4 pelo de 2. Para 2%, 1,0824 · 1,0404 ≈ 1,1261. Não some os fatores nem multiplique um fator pelo número de períodos.

### Prazo fracionário com tabela

A tabela costuma trazer só expoentes inteiros. Quando o prazo é fracionário, use-a para a parte inteira e trate a fração conforme a convenção. Para R$ 4.000 a 5% ao mês por 4 meses e 12 dias, na convenção linear, a parte inteira vale 4.000 · 1,2155 = 4.862,00, e a fração é 12/30 = 0,4, com fator 1 + 0,05 · 0,4 = 1,02. O montante é 4.862 · 1,02 = 4.959,24.

Na exponencial, o mesmo problema exige o valor de 1,05 elevado a 0,4, que o enunciado teria de fornecer (cerca de 1,019708). O resultado, perto de 4.957,82, fica um pouco abaixo do linear, como se espera.

## Quando a tabela financeira aparece

Ao receber uma tabela financeira, localize também o que a questão pede: pagar uma dívida, resgatar uma aplicação ou achar o capital. O fator multiplica o capital para ir ao futuro e divide o montante para voltar ao presente. Em uma dívida de R$ 12.668 que vence em 8 meses, a 3% ao mês, o valor hoje é 12.668 / 1,2668 = 10.000. Confira sempre a coluna e a linha antes de usar o número.

Alguns enunciados trazem fatores parecidos, como 1,2668 e 1,2155, que pertencem a taxas diferentes. A leitura errada produz exatamente uma das alternativas oferecidas.

## Mapa da seção

A tabela resume as duas convenções.

| Item | Exponencial | Linear |
| --- | --- | --- |
| parte inteira | composta | composta |
| fração f | composta, (1 + i)ᶠ | simples, 1 + i · f |
| montante | C(1 + i)ⁿ⁺ᶠ | C(1 + i)ⁿ(1 + if) |
| resultado | menor | maior |
| conta | raiz ou tabela | multiplicação |

### Para fixar

- Escreva o prazo na unidade da taxa e separe a parte inteira n da fração f.
- Quinze dias com taxa mensal valem f = 0,5, com mês de 30 dias.
- Na exponencial, a fração também capitaliza no regime composto.
- Na linear, a fração rende juros simples sobre o montante da parte inteira.
- Para 0 < f < 1, o montante linear é maior que o exponencial.
- Sem prazo fracionário, as duas convenções coincidem.
- Em tabela de fatores, converta primeiro a taxa para o período de capitalização.
