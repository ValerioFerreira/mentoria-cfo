---
id: "matematica/dizimas-periodicas"
titulo: "Dízimas periódicas e fração geratriz"
objetivo: "Encontrar a fração geratriz de dízimas periódicas simples e compostas e operar com elas."
materias: ["matematica"]
base: [{"aula": "matematica/a03", "paginas": "33-37"}]
edital: ["geral:1.1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-79"
fontes: ["Iezzi, Gelson et al. Fundamentos de Matemática Elementar. São Paulo: Atual."]
notas: ""
costura: "feita"
origem: [{"trecho": "matematica/a03/s03", "partes": ["Dízimas periódicas puras e frações geratrizes", "Dízimas periódicas mistas e método prático", "Operações combinadas e soma de dízimas periódicas", "Resolução guiada de problema contextualizado"]}]
blocos: [{"titulo": "Dízimas periódicas puras e frações geratrizes", "trecho": "matematica/a03/s03"}, {"titulo": "Dízimas periódicas mistas e método prático", "trecho": "matematica/a03/s03"}, {"titulo": "Operações combinadas e soma de dízimas periódicas", "trecho": "matematica/a03/s03"}, {"titulo": "Resolução guiada de problema contextualizado", "trecho": "matematica/a03/s03"}]
---
Uma dízima periódica é um número decimal infinito em que um grupo de algarismos, o período, se repete sem fim, como 0,333... ou 2,1454545.... Toda dízima periódica é um número racional e pode ser escrita como fração, chamada fração geratriz. As provas pedem essa conversão e contas que ficam fáceis depois dela.

> [!objetivos]
> - Identificar parte inteira, anteperíodo e período de uma dízima.
> - Obter a fração geratriz de dízimas simples e compostas.
> - Somar e comparar dízimas convertendo-as em frações.
## Dízimas periódicas puras e frações geratrizes

Dízima periódica é um número decimal infinito em que um bloco de algarismos se repete. Esse bloco é o período. A dízima é pura quando o período surge logo após a vírgula.

Na conversão para fração geratriz sem parte inteira, escreve-se o período no numerador e colocam-se no denominador tantos noves quantos forem os algarismos repetidos. Para 0,333..., usa-se 3/9 = 1/3. Para 0,4545..., obtém-se 45/99 = 5/11. Com repetições como 0,23232323..., a geratriz é 23/99. Com cinco algarismos periódicos como 0,6723467234..., escreve-se 67234/99999.

| Dízima pura | Período | Dígitos no período | Fração geratriz | Forma irredutível |
| :--- | :--- | :--- | :--- | :--- |
| 0,333... | 3 | 1 dígito | 3/9 | 1/3 |
| 0,4545... | 45 | 2 dígitos | 45/99 | 5/11 |
| 0,23232323... | 23 | 2 dígitos | 23/99 | 23/99 |
| 0,6723467234... | 67234 | 5 dígitos | 67234/99999 | 67234/99999 |

Com parte inteira, soma-se o valor inteiro: 5,333... = 5 + 1/3 = 16/3. O valor 0,999... equivale exatamente a 9/9 = 1.

## Dízimas periódicas mistas e método prático

A dízima é mista quando há algarismos não periódicos (antiperíodo) entre a vírgula e o período. A regra prática determina:
1. *Numerador:* subtrai-se do número formado pelo antiperíodo com o período a parte não periódica.
2. *Denominador:* colocam-se noves para cada dígito do período e zeros para cada dígito do antiperíodo.

| Dízima mista | Antiperíodo e período | Montagem prática | Fração obtida | Forma simplificada |
| :--- | :--- | :--- | :--- | :--- |
| 0,55333... | antiperíodo 55, período 3 | (553 - 55) / 900 | 498/900 | 83/150 |
| 0,60666... | antiperíodo 60, período 6 | (606 - 60) / 900 | 546/900 | 91/150 |
| 0,1666... | antiperíodo 1, período 6 | (16 - 1) / 90 | 15/90 | 1/6 |
| 6,4531212... | antiperíodo 453, período 12 | 6 + (45312 - 453) / 99000 | 6 + 44859/99000 = 638859/99000 | 212953/33000 |

> [!bizu]
> Regra do geratriz: Numerador = (até o fim do primeiro período) - (parte que não repete). Denominador = 9 para cada casa periódica e 0 para cada casa do antiperíodo. Em 0,60666..., calcula-se (606 - 60) / 900 = 546/900.

## Operações combinadas e soma de dízimas periódicas

Nunca multiplique ou divida diretamente dízimas em formato decimal. Converta sempre em frações geratrizes antes de operar.

Para somar dízimas como F = 0,8666..., G = 0,7111... e H = 0,4222...:
1. Separando partes exatas e periódicas: (0,8 + 0,7 + 0,4) + (1/10) · (6/9 + 1/9 + 2/9) = 1,9 + 0,1 = 2,0.
2. Por frações geratrizes: F = 78/90 = 13/15; G = 64/90 = 32/45; H = 38/90 = 19/45.
3. Denominador comum 45: 39/45 + 32/45 + 19/45 = 90/45 = 2.

> [!pegadinha]
> Alternativas de gabarito podem trazer frações geratrizes não simplificadas, como 546/900 ou 182/300 em vez de 91/150. Amplie ou simplifique frações antes de julgar a resposta ausente.

## Resolução guiada de problema contextualizado

Examinemos um problema envolvendo etapas sucessivas e decimais periódicos.

> [!resolvido]
> **Questão contextualizada:** Um programa de instrução técnica para novos integrantes da Defesa Civil foi planejado em três módulos sucessivos. No primeiro módulo, os servidores cumpriram 0,333... da carga total da capacitação. No segundo módulo, cumpriram 2/5 da carga restante após o primeiro módulo. O terceiro módulo reuniu 80 horas práticas de salvamento. Qual era a carga total planejada para a capacitação completa?
>
> **Resolução passo a passo:**
> 1. *Fração geratriz do primeiro módulo:*
>    0,333... = 3/9 = 1/3 da carga horária total C.
> 2. *Carga restante após o primeiro módulo:*
>    Saldo 1 = C - 1/3 C = 2/3 C.
> 3. *Carga cumprida no segundo módulo:*
>    Módulo 2 = (2/5) · (2/3 C) = 4/15 C.
> 4. *Fração do terceiro módulo:*
>    Saldo restante = C - 1/3 C - 4/15 C = (15/15 - 5/15 - 4/15) C = 6/15 C = 2/5 C.
> 5. *Cálculo da carga total:*
>    Como 2/5 C = 80 horas, tem-se 2 C = 400, o que determina C = 200 horas.
>
> Resposta: A capacitação completa possuía carga total de 200 horas.

## Mapa da seção

A tabela resume a montagem da fração geratriz, para a parte depois da vírgula.

| Tipo | Numerador | Denominador | Exemplo |
| --- | --- | --- | --- |
| Simples | o período | um 9 para cada algarismo do período | 0,454545... = 45/99 = 5/11 |
| Composta | anteperíodo seguido do período, menos o anteperíodo | um 9 por algarismo do período e um 0 por algarismo do anteperíodo | 0,1666... = (16 − 1)/90 = 15/90 = 1/6 |

### Para fixar

- Toda dízima periódica é um número racional e tem fração geratriz.
- Na dízima simples, o período vem logo depois da vírgula; na composta, há um anteperíodo antes dele.
- O denominador tem um 9 para cada algarismo do período e um 0 para cada algarismo do anteperíodo.
- A parte inteira se soma à fração obtida da parte decimal.
- 0,999... é igual a 1.
- Para somar dízimas, converta cada uma em fração antes de operar.