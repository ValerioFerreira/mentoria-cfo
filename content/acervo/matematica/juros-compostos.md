---
id: "matematica/juros-compostos"
titulo: "Juros compostos"
objetivo: "Calcular montante, juros, capital, taxa e prazo no regime de juros compostos, usando fator de acumulação."
materias: ["matematica"]
base: [{"aula": "matematica/a07", "paginas": "3-14"}]
edital: ["geral:1.7"]
prerequisitos: ["matematica/juros-conceitos-regimes", "matematica/potenciacao-radiciacao"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 6.1 Exponential Functions (fórmula dos juros compostos) — https://openstax.org/books/college-algebra-2e/pages/6-1-exponential-functions — consultado em 2026-11-25"]
notas: "Taxas nominais e equivalentes e convenções para prazo fracionário têm seções próprias. Os fatores das tabelas foram calculados e arredondados a quatro casas. Cerca de 72% da referência. Aviso de cobertura: faltam números e nomes próprios dos exemplos do material-base."
---
No regime de juros compostos, os juros de cada período entram no saldo e passam a render também. É o chamado **juro sobre juro**. Esse é o regime comum em empréstimos, financiamentos, cartões de crédito e na maioria das aplicações.

Nesta seção você aprende a calcular o montante e os juros compostos, a descobrir o capital, a taxa e o prazo e a usar tabelas de fator de acumulação. Em uma frase: juro composto é crescimento por multiplicações repetidas, e não por somas iguais.

> [!objetivos]
> - Aplicar a fórmula do montante composto e separar os juros.
> - Calcular capital, taxa e prazo a partir da mesma fórmula.
> - Usar fatores de acumulação fornecidos em tabelas.
> - Comparar o crescimento composto com o simples.

## Montante no regime composto

Os elementos são os mesmos de qualquer operação: **capital** C (valor inicial), **taxa** i por período, **prazo** t em períodos e **montante** M (capital mais juros). Em cada período, o saldo é multiplicado por (1 + i). Depois de t períodos:

    M = C · (1 + i)ᵗ

O termo (1 + i)ᵗ é o **fator de acumulação** (ou fator de capitalização). A taxa entra em forma decimal: 2% é 0,02 e o fator mensal é 1,02.

A tabela a seguir mostra a evolução de R$ 1.000 a 10% ao mês.

| Mês | Saldo inicial | Juros do mês | Saldo final |
| --- | --- | --- | --- |
| 1 | 1.000,00 | 100,00 | 1.100,00 |
| 2 | 1.100,00 | 110,00 | 1.210,00 |
| 3 | 1.210,00 | 121,00 | 1.331,00 |

Os juros crescem a cada mês, porque a base de cálculo aumenta.

```mermaid Efeito da capitalização composta
flowchart LR
  A["C"] -->|"× (1 + i)"| B["C(1 + i)"]
  B -->|"× (1 + i)"| D["C(1 + i)²"]
  D -->|"× (1 + i)"| E["C(1 + i)³"]
```

### Progressão geométrica

Os saldos de cada período formam uma **progressão geométrica**: cada termo é o anterior multiplicado pela razão q = 1 + i. Com i > 0, a progressão é crescente. No exemplo, a razão é 1,1: o saldo 1.100 vira 1.210 e depois 1.331.

### Um atalho para o quadrado

A potência de expoente 2 aparece muito. Pelo quadrado da soma, (1 + x)² = 1 + 2x + x². Para fatores do tipo "um vírgula zero e um algarismo", primeiro se **dobra** o algarismo e depois se **eleva** ao quadrado, escrevendo cada resultado em duas casas. Para 1,04², o dobro é 08 e o quadrado é 16: 1,0816. Para 1,08², vêm 16 e 64: 1,1664. Para 1,03², dobre 3 (06) e eleve ao quadrado (09): 1,0609. Para 1,07²: dobro 14 e quadrado 49, logo 1,1449. Esse macete poupa tempo e evita erro de vírgula. Para taxas de dois algarismos, use a fórmula geral.

### Taxa e prazo na mesma unidade

Antes de calcular, taxa e prazo precisam falar da mesma unidade de capitalização. Taxa ao mês pede prazo em meses; taxa ao bimestre pede prazo em bimestres. Um prazo de um ano e meio com capitalização semestral é igual a 3 semestres. Faça essa conferência antes de calcular, pois o erro deste tipo é frequente.

> [!pegadinha]
> No regime composto, **não** se multiplica a taxa pelo prazo. Para 2% ao mês em 6 meses, o fator é 1,02⁶ ≈ 1,1262, e não 1 + 6 · 0,02 = 1,12. A diferença aumenta com o prazo.

> [!resolvido]
> **Enunciado**: R$ 5.000 são aplicados a 2% ao mês, em juros compostos, por 6 meses. Calcule montante e juros. Use 1,02⁶ = 1,1262.
>
> 1. M = 5.000 · 1,1262 = 5.631,00.
> 2. J = M − C = 5.631 − 5.000 = 631,00.
>
> **Resposta**: montante de R$ 5.631 e juros de R$ 631.

## Cálculo dos juros compostos

Os juros são a diferença entre montante e capital:

    J = M − C = C · [(1 + i)ᵗ − 1]

Não existe fórmula direta como J = C · i · t, que vale só nos juros simples. Por isso, calcula-se primeiro o montante. Para um único período, os dois regimes dão o mesmo resultado, pois o fator é 1 + i.

### Taxa acumulada

A **taxa acumulada** em t períodos é (1 + i)ᵗ − 1. Com 5% ao ano por 3 anos, o fator é 1,1576, e a taxa acumulada é 15,76%, maior que 3 · 5% = 15%. Com taxas diferentes, multiplicam-se os fatores: 4% e depois 5% dão 1,04 · 1,05 = 1,092, ou 9,2%.

## Encontrando capital, taxa e prazo

Todas as perguntas partem de M = C(1 + i)ᵗ. Isole o que falta.

| Quer achar | Relação | Operação |
| --- | --- | --- |
| capital C | C = M / (1 + i)ᵗ | divisão pelo fator |
| fator | (1 + i)ᵗ = M / C | divisão |
| taxa i | 1 + i = raiz t de M / C | radiciação |
| prazo t | tabela, tentativa ou logaritmo | comparação |

O **capital** também é chamado de **valor presente**: é quanto vale hoje uma quantia futura. A divisão pelo fator se chama **desconto** do montante até a data zero.

> [!resolvido]
> **Enunciado**: quanto aplicar hoje a 10% ao mês para ter R$ 13.310 em 3 meses?
>
> 1. Fator: 1,1³ = 1,331.
> 2. C = 13.310 / 1,331 = 10.000.
>
> **Resposta**: R$ 10.000.

> [!resolvido]
> **Enunciado**: um capital de R$ 8.000 vira R$ 9.680 em 2 meses. Qual a taxa mensal composta?
>
> 1. Fator: 9.680 / 8.000 = 1,21.
> 2. (1 + i)² = 1,21, logo 1 + i = 1,1.
>
> **Resposta**: 10% ao mês.

**Achar o prazo.** Em quantos meses R$ 2.000 viram R$ 2.662 a 10% ao mês? O fator é 2.662 / 2.000 = 1,331. Na sequência 1,1; 1,21; 1,331, ele ocupa a terceira posição: são **3 meses**.

### Prazo com logaritmo

Quando o fator não está na sequência, usa-se logaritmo: t = log(M/C) / log(1 + i). Para dobrar um capital a 5% ao período, t = log 2 / log 1,05 ≈ 0,3010 / 0,0212 ≈ 14,2. Se a capitalização ocorre ao fim de cada período, são necessários 15 períodos completos.

## Tabelas financeiras e fator de acumulação

As provas costumam fornecer o fator, porque a potência manual seria longa. A tabela abaixo mostra fatores (1 + i)ᵗ.

| t | 1% | 2% | 5% | 10% |
| --- | --- | --- | --- | --- |
| 1 | 1,0100 | 1,0200 | 1,0500 | 1,1000 |
| 2 | 1,0201 | 1,0404 | 1,1025 | 1,2100 |
| 3 | 1,0303 | 1,0612 | 1,1576 | 1,3310 |
| 4 | 1,0406 | 1,0824 | 1,2155 | 1,4641 |
| 6 | 1,0615 | 1,1262 | 1,3401 | 1,7716 |

Leia na linha do prazo e na coluna da taxa. Se o prazo é maior que a tabela, use as propriedades de potências: (1 + i)⁸ = (1 + i)⁴ · (1 + i)⁴. Com 5%, 1,2155² ≈ 1,4774.

Um fator da tabela vale para **uma** combinação de taxa e período. Não troque linha por coluna e não use o fator de 2 meses para um prazo de 2 bimestres sem converter a taxa.

> [!resolvido]
> **Enunciado**: uma dívida de R$ 12.000 é corrigida a 3% ao mês por 4 meses. Qual o valor? Use 1,03⁴ = 1,1255.
>
> 1. M = 12.000 · 1,1255.
> 2. M = 13.506.
>
> **Resposta**: R$ 13.506.

## Pagamentos parciais e saldo devedor

Quando parte de uma dívida é paga antes do fim, calcule o saldo **na data do pagamento**, subtraia o valor pago e continue a capitalização sobre o que **resta**. Os juros não se calculam sobre o capital original depois do abatimento.

> [!resolvido]
> **Enunciado**: um servidor toma R$ 6.000 emprestados a 5% ao mês. No fim do segundo mês, quitou parte da dívida, pagando R$ 3.615. Quanto deve no fim do quinto mês, sem outros pagamentos? Use 1,05² = 1,1025 e 1,05³ = 1,1576.
>
> 1. Saldo no fim do mês 2: 6.000 · 1,1025 = 6.615.
> 2. Após o pagamento resta 6.615 − 3.615 = 3.000.
> 3. Faltam três meses: 3.000 · 1,1576 = 3.472,80.
>
> **Resposta**: R$ 3.472,80.

Compras com pagamento futuro seguem a mesma regra. Se uma televisão custa R$ 2.000 à vista e a loja cobra 3% ao mês para pagamento único em dois meses, o valor é 2.000 · 1,0609 = 2.121,80. Para comparar propostas em datas diferentes, leve todas à mesma data, multiplicando para o futuro ou dividindo para o presente.

### Valores que diminuem

A mesma fórmula serve para perdas, com taxa negativa. Um bem que perde 10% do valor por ano vale, após 2 anos, C · 0,9² = 0,81C. Em R$ 50.000, restam R$ 40.500, e não R$ 40.000: a segunda perda incide sobre o valor já reduzido.

## Comparação com os juros simples

Nos juros simples, o montante cresce em linha reta: M = C(1 + it). Nos compostos, cresce como função exponencial. A tabela mostra R$ 1.000 a 10% ao período.

| Prazo | Simples | Composto |
| --- | --- | --- |
| 0,5 período | 1.050,00 | 1.048,81 |
| 1 período | 1.100,00 | 1.100,00 |
| 2 períodos | 1.200,00 | 1.210,00 |
| 3 períodos | 1.300,00 | 1.331,00 |

```grafico Montante simples e composto de 1.000 a 10% por período
{"tipo": "funcao", "titulo": "Montante ao longo do prazo", "eixoX": "t", "eixoY": "M", "dominio": [0, 6], "funcoes": [{"expr": "1000*(1+0.1*x)", "rotulo": "simples"}, {"expr": "1000*1.1**x", "rotulo": "composto"}]}
```

Há três regiões. Antes de um período, o **simples rende mais**. Em exatamente um período, empatam. Depois, o composto passa à frente e se distancia. Essa comparação supõe que o prazo fracionário seja calculado pela convenção exponencial, (1 + i)ᵗ com t não inteiro, como no gráfico; pela convenção linear, a parte fracionária é capitalizada a juros simples, e os dois regimes empatam em todo prazo até 1 período.

Uma dica de memória: para prazo **menor** que 1 período, o devedor paga mais no regime simples; para prazo **maior** que 1, paga mais no composto.

## Mapa da seção

A tabela reúne as fórmulas.

| Grandeza | Fórmula |
| --- | --- |
| montante | M = C(1 + i)ᵗ |
| juros | J = M − C |
| valor presente | C = M / (1 + i)ᵗ |
| taxa acumulada | (1 + i)ᵗ − 1 |
| prazo | log(M/C) / log(1 + i) |

### Para fixar

- No regime composto, os juros rendem juros: o saldo é multiplicado por (1 + i) a cada período.
- Taxa e prazo devem estar na mesma unidade de capitalização.
- Os juros são J = M − C; não existe J = C · i · t no composto.
- Taxas sucessivas se acumulam pela multiplicação dos fatores.
- Para achar o capital, divida o montante pelo fator de acumulação.
- Para achar a taxa, extraia a raiz do fator.
- Em um período, simples e composto coincidem; abaixo dele o simples rende mais (na convenção exponencial), e acima, o composto.
