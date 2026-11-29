---
id: "matematica/fracoes"
titulo: "Frações e problemas com frações"
objetivo: "Simplificar, comparar e operar frações e resolver problemas de frações de um total e de um restante."
materias: ["matematica"]
base: [{"aula": "matematica/a03", "paginas": "8-32"}]
edital: ["geral:1.1", "pcpe:3"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-79"
fontes: ["Iezzi, Gelson et al. Fundamentos de Matemática Elementar. São Paulo: Atual."]
notas: ""
costura: "feita"
origem: [{"trecho": "matematica/a03/s01", "partes": ["Estrutura, classificação e equivalência de frações", "Frações irredutíveis e simplificação contínua", "Operações de adição e subtração de frações", "Resolução guiada de problema contextualizado"]}, {"trecho": "matematica/a03/s02", "partes": "todas"}, {"trecho": "matematica/a03/s03", "partes": ["Modelagem algébrica de problemas com frações e saldos"]}]
blocos: [{"titulo": "Estrutura, classificação e equivalência de frações", "trecho": "matematica/a03/s01"}, {"titulo": "Frações irredutíveis e simplificação contínua", "trecho": "matematica/a03/s01"}, {"titulo": "Operações de adição e subtração de frações", "trecho": "matematica/a03/s01"}, {"titulo": "Resolução guiada de problema contextualizado", "trecho": "matematica/a03/s01"}, {"titulo": "Multiplicação de frações e simplificação cruzada", "trecho": "matematica/a03/s02"}, {"titulo": "Divisão de frações e frações empilhadas", "trecho": "matematica/a03/s02"}, {"titulo": "Métodos de comparação e ordenação de frações", "trecho": "matematica/a03/s02"}, {"titulo": "O conectivo \"de\" e a obtenção do todo a partir da fração", "trecho": "matematica/a03/s02"}, {"titulo": "Fração complementar e retiradas encadeadas de estoque", "trecho": "matematica/a03/s02"}, {"titulo": "Resolução guiada: consumo em etapas", "trecho": "matematica/a03/s02"}, {"titulo": "Modelagem algébrica de problemas com frações e saldos", "trecho": "matematica/a03/s03"}]
---
Fração representa partes de um todo dividido em partes iguais: em 3/8, o denominador 8 diz em quantas partes o todo foi dividido, e o numerador 3, quantas foram tomadas. Frações aparecem em quase todo problema de prova, sozinhas ou disfarçadas em porcentagens, razões e repartições. Esta seção reúne as operações e os problemas mais cobrados.

> [!objetivos]
> - Reconhecer frações equivalentes e simplificar até a forma irredutível.
> - Somar, subtrair, multiplicar e dividir frações.
> - Comparar e ordenar frações.
> - Resolver problemas de fração de um total, de um restante e de obtenção do todo.
## Estrutura, classificação e equivalência de frações

A fração a/b indica a divisão do numerador a pelo denominador b (com b ≠ 0). O denominador indica a partição do todo em partes iguais e o numerador quantifica as partes selecionadas.

As frações classificam-se em próprias (a < b, como 3/5), impróprias (a ≥ b, como 7/4) e aparentes (a é múltiplo de b, equivalendo a inteiro, como 12/3 = 4).

```mermaid Classificação das frações ordinárias
flowchart TD
    A["Frações Ordinárias a/b"] --> B["Próprias: a < b (valor < 1)"]
    A --> C["Impróprias: a ≥ b (valor ≥ 1)"]
    A --> D["Aparentes: a múltiplo de b (inteiro)"]
```

Frações equivalentes expressam o mesmo valor ou proporção. Multiplicando ou dividindo numerador e denominador pelo mesmo número não nulo, preserva-se a equivalência. Assim, 12/36 equivale a 1/3 (dividindo por 12) e 84/120 equivale a 7/10 (dividindo por 12). Visualmente, 2/6 de uma barra representa a mesma porção que 1/3.

## Frações irredutíveis e simplificação contínua

Uma fração é classificada formalmente como irredutível quando o numerador e o denominador são números primos entre si, também chamados de coprimos. Isso significa que o único divisor natural comum compartilhado simultaneamente por ambos os termos é o número 1. A apresentação da fração em sua forma irredutível é uma exigência sistemática nas alternativas de resposta dos concursos.

Para reduzir uma fração extensa à sua forma irredutível mais compacta, o estudante pode adotar dois procedimentos consagrados pela aritmética. O primeiro consiste nas divisões sucessivas por fatores primos comuns evidentes (como dividir repetidas vezes por 2, 3 ou 5). O segundo procedimento, mais veloz e direto, consiste em calcular previamente o Maior Divisor Comum (MDC) entre o numerador e o denominador e, em seguida, dividir ambos os termos de uma única vez por esse valor apurado.

| Fração original | Divisões sucessivas | Forma irredutível | Termos coprimos |
| :--- | :--- | :--- | :--- |
| 12/36 | ÷ 12 | 1/3 | 1 e 3 |
| 84/120 | ÷ 12 | 7/10 | 7 e 10 |
| 44/60 | ÷ 4 | 11/15 | 11 e 15 |
| 140/350 | ÷ 70 | 2/5 | 2 e 5 |

A identificação imediata da irredutibilidade poupa esforço mental expressivo durante a prova. Quando uma fração atinge um numerador que seja um número primo e que não divida o denominador (como 7/10 ou 11/15), a fração já se encontra obrigatoriamente irredutível, tornando desnecessária qualquer verificação posterior. Essa forma final simplificada torna a visualização da grandeza muito mais clara e agiliza multiplicações ou divisões em etapas seguintes.

## Operações de adição e subtração de frações

Para somar ou subtrair frações, os denominadores precisam ser equalizados, garantindo parcelas de mesma dimensão.

Quando os denominadores são idênticos, conserva-se a base e operam-se os numeradores. Havendo denominadores desiguais, determina-se previamente o MMC dos denominadores. Em seguida, divide-se o MMC pelo denominador de origem e multiplica-se o quociente pelo numerador respectivo.

Exemplos práticos de operação:
1. *Soma múltipla:* 2/3 + 1/5 + 7/10. O MMC(3, 5, 10) = 30.
   - Ajuste: (30/3) · 2 = 20; (30/5) · 1 = 6; (30/10) · 7 = 21.
   - Soma: (20 + 6 + 21) / 30 = 47/30 (irredutível).
2. *Subtração direta:* 44/60 - 20/30. Com denominador comum 60:
   - 44/60 - 40/60 = 4/60 = 1/15 (simplificada por 4).
3. *Operação combinada:* 1/6 + 3/8 + 7/10. Com MMC(6, 8, 10) = 120:
   - Numeradores ajustados: (20 + 45 + 84) / 120 = 149/120 (irredutível).

> [!pegadinha]
> Nunca some numeradores e denominadores isoladamente (como escrever que 1/2 + 1/3 = 2/5). A soma exige obrigatoriamente a padronização prévia dos denominadores pelo MMC.

## Resolução guiada de problema contextualizado

A análise passo a passo de um problema aplicado reforça as operações fracionárias.

> [!resolvido]
> **Questão contextualizada:** Um destacamento de servidores mobilizou seu efetivo em três frentes durante enchentes: 2/5 do efetivo atuaram no resgate de ilhados, 1/4 operou no transporte de mantimentos e 3/10 executaram contenções de encostas. A parcela restante permaneceu de prontidão no escritório. Qual fração do efetivo total permaneceu de prontidão?
>
> **Resolução passo a passo:**
> 1. *Conjunto total do efetivo:* Representa-se a totalidade do efetivo pela unidade inteira 1.
> 2. *Soma das frações mobilizadas:*
>    Soma = 2/5 + 1/4 + 3/10.
> 3. *Cálculo do MMC dos denominadores (5, 4, 10):*
>    MMC(5, 4, 10) = 20.
> 4. *Equalização com denominador 20:*
>    - 2/5 = 8/20 (pois 20 / 5 · 2 = 8).
>    - 1/4 = 5/20 (pois 20 / 4 · 1 = 5).
>    - 3/10 = 6/20 (pois 20 / 10 · 3 = 6).
> 5. *Total das frações em campo:*
>    Total em campo = (8 + 5 + 6) / 20 = 19/20.
> 6. *Cálculo da fração restante de prontidão:*
>    Fração no escritório = 20/20 - 19/20 = 1/20.
>
> Resposta: Apenas 1/20 do efetivo total do destacamento permaneceu no escritório.

> [!bizu]
> A fração restante ou complementar obtém-se subtraindo a fração conhecida da unidade inteira. Sabendo que 19/20 estavam empenhados, restava imediatamente 1/20 para atingir o total de 20/20.

## Multiplicação de frações e simplificação cruzada

A multiplicação de frações ordinárias realiza-se multiplicando numerador por numerador e denominador por denominador: (a/b) · (c/d) = (a · c) / (b · d). Não há cálculo de MMC na multiplicação fracionária. Contudo, multiplicar os valores diretamente quase sempre produz números extensos difíceis de simplificar no final da prova.

A técnica mais eficiente é o cancelamento cruzado prévio: qualquer numerador pode ser simplificado com qualquer denominador por divisores comuns antes de efetuar a multiplicação.

```mermaid Cancelamento cruzado em frações
flowchart LR
    A["Produto: 5/6 · 8/15"] --> B["Dividir 5 e 15 por 5 (restam 1 e 3)"]
    B --> C["Dividir 8 e 6 por 2 (restam 4 e 3)"]
    C --> D["Multiplicar termos reduzidos: 1/3 · 4/3"]
    D --> E["Resultado irredutível: 4/9"]
```

No produto (5/6) · (8/15), cancela-se 5 com 15 (restam 1 e 3) e 8 com 6 (restam 4 e 3). O resultado imediato é (1 · 4) / (3 · 3) = 4/9, dispensando simplificar 40/90. Em expressões com frações compostas como 1/6 + 3/8 + 7/10, o MMC(6, 8, 10) = 120 fornece (20 + 45 + 84) / 120 = 149/120.

| Operação proposta | Simplificações cruzadas aplicadas | Multiplicação direta | Resultado irredutível |
| :--- | :--- | :--- | :--- |
| (5/6) · (8/15) | 5 com 15 (÷5) e 8 com 6 (÷2) | (1/3) · (4/3) | 4/9 |
| (7/10) · (25/14) | 7 com 14 (÷7) e 25 com 10 (÷5) | (1/2) · (5/2) | 5/4 |
| (9/16) · (4/27) | 9 com 27 (÷9) e 4 com 16 (÷4) | (1/4) · (1/3) | 1/12 |
| (11/13) · (26/33) | 11 com 33 (÷11) e 26 com 13 (÷13) | (1/1) · (2/3) | 2/3 |

Nas frações irredutíveis, numerador e denominador não compartilham fatores primos (são primos entre si). Por exemplo, 90 = 2 · 3² · 5 e 91 = 7 · 13 não possuem fatores comuns; portanto, 91/90 já é irredutível, e a soma dos seus termos resulta em 91 + 90 = 181.

## Divisão de frações e frações empilhadas

Dividir uma fração por outra equivale a multiplicar a primeira fração pelo inverso da segunda fração: (a/b) ÷ (c/d) = (a/b) · (d/c), com c ≠ 0 e d ≠ 0. Inverte-se exclusivamente a segunda fração (o divisor).

Em frações empilhadas, o traço principal horizontal representa o sinal de divisão. Assim, (7/9) / (14/27) reescreve-se como (7/9) · (27/14). Ao simplificar 7 com 14 (restam 1 e 2) e 27 com 9 (restam 3 e 1), obtém-se diretamente 3/2.

```mermaid Divisão de frações empilhadas
flowchart TD
    A["Fração empilhada: (7/9) / (14/27)"] --> B["Identificar traço principal como divisão"]
    B --> C["Inverter a segunda fração: 7/9 · 27/14"]
    C --> D["Simplificar cruzado: 7 com 14 e 27 com 9"]
    D --> E["Resultado final: 3/2"]
```

Em expressões combinadas, resolvem-se multiplicações e divisões prioritariamente antes de somas e subtrações. Se um enunciado criar uma regra simbólica do tipo x # y = x / [x + x/y], coloca-se x em evidência no denominador: x + x/y = x(1 + 1/y) = x(y + 1)/y. A expressão simplifica-se para y / (y + 1), independendo do valor de x. Se y = 1/3, obtém-se (1/3) / (4/3) = 1/4.

## Métodos de comparação e ordenação de frações

Para determinar qual fração representa a maior grandeza em problemas de razões e proporções, utilizam-se três métodos consagrados:

1. *Método do menor denominador comum (MMC):* Iguala-se o denominador de todas as frações pelo MMC e compara-se apenas o numerador.
2. *Método da multiplicação cruzada:* Para frações a/b e c/d com termos positivos, se a · d > b · c, então a/b > c/d.
3. *Método da conversão decimal:* Divide-se o numerador pelo denominador, comparando os valores decimais obtidos.

| Frações para ordenar | Denominadores | MMC | Equivalentes equalizadas | Ordem crescente apurada |
| :--- | :--- | :--- | :--- | :--- |
| 3/4, 5/8, 7/12 | 4, 8, 12 | 24 | 18/24, 15/24, 14/24 | 7/12 < 5/8 < 3/4 |
| 2/3, 3/5, 5/8 | 3, 5, 8 | 120 | 80/120, 72/120, 75/120 | 3/5 < 5/8 < 2/3 |
| 4/7, 5/9 | 7, 9 (cruzado) | - | 4 · 9 = 36 e 7 · 5 = 35 | 5/9 < 4/7 |

Na verificação decimal de 3/4, 5/8 e 7/12, os valores 0,75, 0,625 e 0,5833... confirmam a ordenação crescente 7/12 < 5/8 < 3/4.

## O conectivo "de" e a obtenção do todo a partir da fração

Em problemas contextualizados, a preposição "de" indica multiplicação. Se uma barra de chocolate é dividida em 12 pedaços iguais, 1/4 dessa barra corresponde a 1/4 · 12 = 3 pedaços. Se uma pessoa recebe 1/4 da barra e entrega a metade a um colega, ele deu 1/2 de 1/4 = 1/8 da barra. Se a barra pesava 600 g, 1/4 equivale a 150 g. Em problemas de fatias, se alguém come 2 fatias de uma pizza de 12 pedaços e divide uma terceira fatia com Flávio, ele comeu 2/12 + 1/24 = 5/24 da pizza, enquanto Flávio comeu 1/24.

Quando o problema apresenta a parte numérica e requer o todo integral, divide-se o valor pela fração ou multiplica-se pelo inverso. Se 3/5 de uma remessa de mantimentos pesam 300g, cada quinta parte pesa 100g e a remessa total (5/5) pesará 5 · 100g = 500g. Para 900g ou 200g, o cálculo segue a mesma proporcionalidade direta.

> [!bizu]
> Atalho do inverso: para encontrar o total a partir da parte conhecida, multiplique o valor pelo inverso da fração. Se 3/5 correspondem a 300g: Total = 300 · (5/3) = 500g.

## Fração complementar e retiradas encadeadas de estoque

A fração complementar expressa a parcela que resta para atingir o todo unitário: 1 - a/b = (b - a)/b. Se foram consumidos 7/10 de um estoque de alimentos, restam 1 - 7/10 = 3/10.

Nas provas, é comum o encadeamento de frações que incidem sobre o remanescente em vez do total primitivo:
- *Frações sobre o total primitivo:* retiram-se 1/8, 1/6 e 1/4 de um estoque de alimentos de 480 kg. Somam-se as frações com MMC 24: 3/24 + 4/24 + 6/24 = 13/24. O consumo é 480 · (13/24) = 260 kg e restam 220 kg (11/24).
- *Frações sobre o remanescente:* se Paulo paga 1/4 de entrada de uma moto e financia 2/3 do restante, o financiado é 2/3 de 3/4 = 1/2 do total primitivo. A parcela final quitada representa o restante não financiado: 1/3 de 3/4 = 1/4 do total.

| Etapa | Base da fração | Cálculo efetuado | Parcela do montante primitivo |
| :--- | :--- | :--- | :--- |
| Entrada paga | Total primitivo | 1/4 do total | 1/4 (25%) |
| Saldo após entrada | Unidade menos entrada | 1 - 1/4 | 3/4 do total (75%) |
| Financiamento | Saldo restante | 2/3 de 3/4 | 1/2 do total (50%) |
| Parcela final | Restante do saldo | 1/3 de 3/4 | 1/4 do total (25%) |

> [!pegadinha]
> Ler "fração do restante" como "fração do total" gera distratores premeditados pela banca. Identifique sempre a palavra "restante" e aplique a fração complementar antes de calcular produtos sucessivos.

## Resolução guiada: consumo em etapas

A fixação dos conceitos consolida-se com a resolução de um caso prático de suprimentos operacionais.

> [!resolvido]
> **Questão contextualizada:** Uma reserva tática da Defesa Civil recebeu um lote de 1.800 litros de combustível para alimentação de viaturas e geradores. Na primeira semana de atendimento, foi consumido 1/6 desse volume inicial. Na segunda semana, os veículos consumiram 2/5 do combustível que sobrou após a primeira semana. Na terceira semana, foi consumida uma quantia equivalente a 1/3 do volume inicial do lote. Ao término da terceira semana, qual é o volume de combustível que ainda resta no depósito, em litros?
>
> **Resolução passo a passo:**
> 1. *Consumo da primeira semana (fração do lote primitivo):*
>    Consumo 1 = 1/6 · 1.800 L = 300 litros.
> 2. *Combustível restante após a primeira semana:*
>    Saldo 1 = 1.800 - 300 = 1.500 litros.
> 3. *Consumo da segunda semana (fração do restante):*
>    Consumo 2 = 2/5 · 1.500 L = 2 · 300 = 600 litros.
> 4. *Consumo da terceira semana (fração do lote primitivo inicial):*
>    Consumo 3 = 1/3 · 1.800 L = 600 litros.
> 5. *Consumo total acumulado:*
>    Total consumido = 300 L + 600 L + 600 L = 1.500 litros.
> 6. *Combustível remanescente no depósito:*
>    Volume restante = 1.800 L - 1.500 L = 300 litros.
>
> Resposta: Restam exatamente 300 litros de combustível na reserva tática.

## Modelagem algébrica de problemas com frações e saldos

A modelagem de problemas fracionários inicia-se definindo uma variável para a quantidade total desconhecida (como T). Cada etapa do enunciado é expressa em função dessa variável ou do saldo restante. Se de um total T um candidato cumpre 1/3, restam 2T/3. Se depois cumpre 2/3 do restante, essa parte é (2/3) · (2T/3) = 4T/9. O saldo final não resolvido é T - T/3 - 4T/9 = 2T/9. Se restam 100 questões, 2T/9 = 100 e T = 450.

Esse modelo resolve divisões familiares e escolhas de alunos. Por exemplo, Gérson, Gilson e Geraldo decidem partilhar uma coleção de miniaturas M em Manaus. Gérson recebe 2/5 de M, restando 3M/5. Gilson ganha 1/3 desse saldo, recebendo M/5. O saldo final de Geraldo é 2M/5 = 48 miniaturas, o que resulta em M = 120 e garante 24 para o segundo irmão. De modo similar, se em uma sala de alunos 1/3 torce por um clube, 1/4 torce pelo Nacional e os 35 alunos restantes não torcem, monta-se 5A/12 = 35, obtendo-se 84 alunos ao todo.

```mermaid Modelagem de saldos sucessivos
flowchart TD
    A["Total desconhecido: T"] --> B["Etapa 1: gasta-se 1/3 T (restam 2/3 T)"]
    B --> C["Etapa 2: gasta-se 2/3 do saldo = 4/9 T"]
    C --> D["Saldo final: T - 1/3 T - 4/9 T = 2/9 T"]
    D --> E["Equação com valor real: 2/9 T = 100, logo T = 450"]
```

## Mapa da seção

A tabela reúne as operações com frações.

| Operação | Como fazer | Exemplo |
| --- | --- | --- |
| Simplificar | dividir numerador e denominador pelo mesmo número | 18/24 = 3/4 |
| Somar e subtrair | igualar os denominadores pelo MMC | 1/4 + 1/6 = 3/12 + 2/12 = 5/12 |
| Multiplicar | numerador por numerador e denominador por denominador | 2/3 · 9/10 = 18/30 = 3/5 |
| Dividir | multiplicar pela inversa da segunda | 3/4 ÷ 1/2 = 3/4 · 2 = 3/2 |
| Fração de | multiplicar a fração pelo total | 2/5 de 60 = 24 |
| Todo a partir da parte | dividir a parte pela fração | se 3/7 valem 21, o todo é 49 |

### Para fixar

- Frações equivalentes representam a mesma quantidade, como 1/2 e 4/8.
- Para somar ou subtrair, os denominadores precisam ser iguais.
- Para dividir, multiplica-se a primeira fração pela inversa da segunda.
- Em problemas, a palavra "de" indica multiplicação: 2/3 de 90 é 60.
- A fração complementar de 3/8 é 5/8, porque as duas somam o todo.
- Retirar uma fração do restante exige recalcular sobre o que sobrou, e não sobre o total inicial.
- Com o mesmo numerador, a fração de menor denominador é a maior.