---
id: "matematica/operacoes-fundamentais"
titulo: "Operações fundamentais: adição, subtração, multiplicação e divisão"
objetivo: "Efetuar as quatro operações com naturais, inteiros e decimais e resolver problemas com divisão com resto e conjuntos."
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "3-19"}, {"aula": "matematica/a00", "paginas": "13-21"}]
edital: ["geral:1.1", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 1.1 Real Numbers: Algebra Essentials — https://openstax.org/books/college-algebra-2e/pages/1-1-real-numbers-algebra-essentials — consultado em 2026-11-25"]
notas: "Seção reescrita (texto anterior repetia exemplos do material-base e tinha trechos confusos); títulos ## dos blocos mantidos. Operações com conjuntos também aparecem, de passagem, na seção de conjuntos numéricos."
costura: "feita"
origem: [{"trecho": "matematica/a01/s01", "partes": "todas"}, {"trecho": "matematica/a01/s02", "partes": ["Multiplicação: Conceito, Algoritmo e Produtos Parciais", "Propriedades Formais da Multiplicação", "Divisão Euclidiana e Relação Fundamental do Resto", "Algoritmo da Divisão na Chave e Zeros Intermediários", "Exercícios Práticos e Questões Comentadas"]}, {"trecho": "matematica/a00/s02", "partes": ["Operações Envolvendo Teoria dos Conjuntos"]}]
blocos: [{"titulo": "Sistema de Numeração Decimal: Ordens e Classes", "trecho": "matematica/a01/s01"}, {"titulo": "Adição: Propriedades e Algoritmo com Transporte", "trecho": "matematica/a01/s01"}, {"titulo": "Subtração: Algoritmo de Reagrupamento e Cuidados", "trecho": "matematica/a01/s01"}, {"titulo": "Exercícios Práticos e Questões Comentadas", "trecho": "matematica/a01/s01"}, {"titulo": "Multiplicação: Conceito, Algoritmo e Produtos Parciais", "trecho": "matematica/a01/s02"}, {"titulo": "Propriedades Formais da Multiplicação", "trecho": "matematica/a01/s02"}, {"titulo": "Divisão Euclidiana e Relação Fundamental do Resto", "trecho": "matematica/a01/s02"}, {"titulo": "Algoritmo da Divisão na Chave e Zeros Intermediários", "trecho": "matematica/a01/s02"}, {"titulo": "Exercícios Práticos e Questões Comentadas", "trecho": "matematica/a01/s02"}, {"titulo": "Operações Envolvendo Teoria dos Conjuntos", "trecho": "matematica/a00/s02"}]
---
As quatro operações são a base de qualquer cálculo: somar efetivos, descontar despesas, calcular o consumo de uma frota ou repartir equipamentos entre equipes. As provas as cobram dentro de problemas escritos, em que é preciso escolher a operação certa, e também de forma direta, pelas propriedades.

Nesta seção você revê o sistema de numeração decimal e os algoritmos de adição, subtração, multiplicação e divisão, com números naturais, inteiros e decimais. Estuda também as propriedades de cada operação, a relação entre dividendo, divisor, quociente e resto e as operações entre conjuntos.

> [!objetivos]
> - Ler e decompor números segundo ordens e classes do sistema decimal.
> - Efetuar adição, subtração, multiplicação e divisão com naturais, inteiros e decimais.
> - Aplicar as propriedades das operações para simplificar cálculos.
> - Usar a relação D = d · q + r em problemas de divisão com resto.
> - Resolver problemas de união, interseção, diferença e complementar de conjuntos.

## Sistema de Numeração Decimal: Ordens e Classes

Usamos o **sistema decimal posicional**. Há dez algarismos (0 a 9), e o valor de cada um depende da posição que ocupa. Em 7.307, o primeiro 7 vale sete milhares e o último vale sete unidades.

Cada posição é uma **ordem**, contada da direita para a esquerda. Cada grupo de três ordens forma uma **classe**. A tabela a seguir mostra as seis primeiras ordens usando o número 482.915.

| Ordem | Nome | Algarismo em 482.915 | Valor |
| --- | --- | --- | --- |
| 1ª | unidades | 5 | 5 |
| 2ª | dezenas | 1 | 10 |
| 3ª | centenas | 9 | 900 |
| 4ª | unidades de milhar | 2 | 2.000 |
| 5ª | dezenas de milhar | 8 | 80.000 |
| 6ª | centenas de milhar | 4 | 400.000 |

A soma dos valores recompõe o número: 400.000 + 80.000 + 2.000 + 900 + 10 + 5 = 482.915. Essa escrita se chama **decomposição posicional**.

Cada algarismo tem um **valor absoluto** (ele mesmo) e um **valor relativo** (o valor na posição). No número 482.915, o algarismo 8 tem valor absoluto 8 e valor relativo 80.000.

Nos decimais, as ordens continuam à direita da vírgula: décimos (0,1), centésimos (0,01) e milésimos (0,001). Assim, 3,047 é 3 unidades, 0 décimos, 4 centésimos e 7 milésimos.

```mermaid Estrutura de ordens e classes
flowchart LR
  N["482.915"] --> M["Classe dos milhares: 482"]
  N --> U["Classe das unidades: 915"]
  M --> M1["4 centenas, 8 dezenas, 2 unidades"]
  U --> U1["9 centenas, 1 dezena, 5 unidades"]
```

> [!pegadinha]
> A questão pode pedir o **menor** número com certa quantidade de algarismos diferentes. O primeiro algarismo não pode ser zero. Com três algarismos distintos, o menor é 102, e não 012.

## Adição: Propriedades e Algoritmo com Transporte

A **adição** reúne quantidades. Os números somados são as **parcelas** e o resultado é a **soma**. Em 35 + 18 = 53, as parcelas são 35 e 18.

### Propriedades

- **Comutativa**: trocar a ordem das parcelas não muda a soma. Exemplo: 14 + 29 = 29 + 14 = 43.
- **Associativa**: mudar o agrupamento não muda a soma. Exemplo: (17 + 3) + 25 = 17 + (3 + 25) = 45.
- **Elemento neutro**: o zero. Para todo número a, vale a + 0 = a.
- **Fechamento**: a soma de dois naturais, inteiros, racionais ou reais continua no mesmo conjunto.

A comutativa e a associativa permitem escolher a ordem mais cômoda. Em 47 + 68 + 53, some primeiro 47 + 53 = 100 e depois 68, o que dá 168.

### Algoritmo da conta armada

Coloque unidade embaixo de unidade, dezena embaixo de dezena e, nos decimais, **vírgula embaixo de vírgula**. Some da direita para a esquerda. Quando a coluna chega a dez ou mais, escreva o algarismo das unidades e **transporte** a dezena para a coluna seguinte.

Para somar 3.768 + 954: nas unidades, 8 + 4 = 12, escreve-se 2 e vai 1. Nas dezenas, 6 + 5 + 1 = 12, escreve-se 2 e vai 1. Nas centenas, 7 + 9 + 1 = 17, escreve-se 7 e vai 1. Nos milhares, 3 + 1 = 4. A soma é 4.722.

Com decimais, complete com zeros para igualar as casas: 18,4 + 7,265 vira 18,400 + 7,265 = 25,665.

### Paridade e conjuntos numéricos

Um inteiro é **par** quando é divisível por 2 (forma 2k) e **ímpar** quando deixa resto 1 (forma 2k + 1). A tabela a seguir mostra o que acontece nas operações.

| Operação | par e par | ímpar e ímpar | par e ímpar |
| --- | --- | --- | --- |
| Soma ou diferença | par | par | ímpar |
| Produto | par | ímpar | par |

Assim, 8 + 6 = 14, 7 + 5 = 12 e 8 + 5 = 13. A soma de uma quantidade ímpar de números ímpares é ímpar, como em 3 + 5 + 7 = 15.

O fechamento muda quando entram os irracionais. A soma de dois irracionais pode ser racional: (5 + √2) + (5 − √2) = 10. Já um racional somado a um irracional é sempre irracional, como em 2 + √3.

### Adição de inteiros e a regra dos sinais

Com números negativos, valem duas regras:

1. **Sinais iguais**: some os valores absolutos e mantenha o sinal. Exemplo: (−12) + (−9) = −21.
2. **Sinais diferentes**: subtraia o menor valor absoluto do maior e use o sinal do número de maior valor absoluto. Exemplo: (+15) + (−40) = −25.

O **oposto** (ou simétrico) de a é −a, e a soma dos dois é zero. O **módulo** |a| é a distância de a até o zero, sempre não negativa: |−7| = 7.

> [!exemplo]
> Um reservatório de uma base está com saldo de −350 litros em relação ao nível de referência. Entram 500 litros. O novo saldo é (−350) + 500 = +150 litros: como os sinais diferem, subtraímos 350 de 500 e vale o sinal do maior.

## Subtração: Algoritmo de Reagrupamento e Cuidados

A **subtração** retira uma quantidade de outra ou mede a diferença entre duas. Em a − b = c, **a** é o **minuendo**, **b** é o **subtraendo** e **c** é a **diferença** (ou resto). A relação c + b = a serve de prova real.

A subtração **não é comutativa**: 9 − 4 = 5, mas 4 − 9 = −5. Também **não é associativa**: (20 − 8) − 3 = 9, enquanto 20 − (8 − 3) = 15. O zero só é neutro à direita: a − 0 = a, mas 0 − a = −a.

### Reagrupamento

Quando o algarismo de cima é menor que o de baixo, tomamos uma unidade da ordem à esquerda. Ela vale dez na ordem atual.

Em 4.213 − 1.857: nas unidades, 3 é menor que 7, então pegamos 1 dezena e fazemos 13 − 7 = 6. Nas dezenas sobrou 0, menor que 5: pegamos 1 centena e fazemos 10 − 5 = 5. Nas centenas sobrou 1, menor que 8: pegamos 1 milhar e fazemos 11 − 8 = 3. Nos milhares, 3 − 1 = 2. A diferença é 2.356. Prova: 2.356 + 1.857 = 4.213.

### Subtrair é somar o oposto

Com inteiros, transforme toda subtração em adição: a − b = a + (−b). Assim, 6 − (−4) = 6 + 4 = 10, e (−8) − 5 = −8 + (−5) = −13.

Antes de um parêntese, o sinal negativo troca o sinal de **todos** os termos: 30 − (12 − 5 + 2) = 30 − 12 + 5 − 2 = 21.

> [!resolvido]
> **Enunciado**: uma seção tem R$ 48,50 mil para o trimestre. Pagou R$ 9,75 mil de combustível, R$ 12,40 mil de manutenção e R$ 0,85 mil de material de limpeza. Quanto resta?
>
> 1. Reúna as despesas: 9,75 + 12,40 + 0,85 = 23,00 mil reais.
> 2. Subtraia do total: 48,50 − 23,00 = 25,50 mil reais.
> 3. Prova: 25,50 + 23,00 = 48,50.
>
> **Resposta**: restam R$ 25,50 mil (R$ 25.500).

Quando há várias retiradas, somar primeiro os subtraendos reduz o número de reagrupamentos. O esquema a seguir resume a abordagem.

```mermaid Saldo com varias despesas
flowchart LR
  A["Total disponível"] --> C["Saldo = total − soma das despesas"]
  B["Somar todas as despesas"] --> C
  C --> D["Prova: saldo + despesas = total"]
```

## Exercícios Práticos e Questões Comentadas

Os exercícios a seguir treinam decomposição, sinais e leitura de problema. Resolva antes de ver a resposta.

**1. Saldo encadeado.** Em uma conta há R$ 250. Entram R$ 1.900 de salário, saem R$ 720 de aluguel e metade do que sobrar vai para a poupança. Com o salário, o saldo é 250 + 1.900 = 2.150. Depois do aluguel, 2.150 − 720 = 1.430. A metade vale 715, e é esse valor que permanece na conta: **R$ 715**.

**2. Sinais.** Calcule (−18) + 25 − (−7) − 30. Troque cada subtração pela soma do oposto: −18 + 25 + 7 − 30. Os positivos somam 32 e os negativos somam −48. O resultado é 32 − 48 = **−16**.

## Multiplicação: Conceito, Algoritmo e Produtos Parciais

Multiplicar é somar parcelas iguais de modo curto. Em a · b = p, **a** e **b** são os **fatores** e **p** é o **produto**. Assim, 6 · 8 = 8 + 8 + 8 + 8 + 8 + 8 = 48.

Muitos problemas de contagem são multiplicações. Doze prateleiras com 15 capacetes cada somam 12 · 15 = 180 capacetes. Um pátio com 9 fileiras de 14 vagas tem 9 · 14 = 126 vagas.

### Algoritmo armado e produtos parciais

Multiplique cada algarismo do segundo fator por todo o primeiro, começando pela direita. Cada linha é um **produto parcial**. A linha da dezena é deslocada uma casa à esquerda, porque vale dez vezes mais. A da centena é deslocada duas casas.

Para 426 · 34: o produto por 4 unidades é 1.704. O produto por 3 dezenas é 12.780. A soma é 1.704 + 12.780 = 14.484.

```mermaid Produtos parciais de 426 vezes 34
flowchart TD
  C["426 × 34"] --> P1["426 × 4 = 1.704"]
  C --> P2["426 × 30 = 12.780"]
  P1 --> S["1.704 + 12.780 = 14.484"]
  P2 --> S
```

### Decimais e sinais

Nos decimais, multiplique como se não houvesse vírgula e depois conte as casas dos dois fatores. Em 2,4 · 0,35: 24 · 35 = 840; há 1 + 2 = 3 casas; o resultado é 0,840, ou seja, 0,84.

A tabela a seguir reúne o jogo de sinais, válido para multiplicação e divisão.

| Operandos | Resultado | Exemplo |
| --- | --- | --- |
| positivo e positivo | positivo | (+6) · (+7) = +42 |
| negativo e negativo | positivo | (−6) · (−7) = +42 |
| positivo e negativo | negativo | (+6) · (−7) = −42 |
| negativo e positivo | negativo | (−45) ÷ (+9) = −5 |

Com vários fatores, conte os negativos. Quantidade **par** de fatores negativos dá produto positivo; quantidade **ímpar** dá negativo. Um único fator zero anula o produto.

> [!bizu]
> Multiplicar por 10, 100 ou 1.000 desloca a vírgula uma, duas ou três casas para a **direita**; dividir desloca para a **esquerda**. Exemplo: 4,075 · 100 = 407,5 e 4,075 ÷ 10 = 0,4075.

### Cálculo mental

Quebrar um fator em partes facilita a conta. Para 25 · 36, faça 25 · 4 · 9 = 100 · 9 = 900. Para 19 · 45, faça (20 − 1) · 45 = 900 − 45 = 855. Multiplicar por 5 é multiplicar por 10 e dividir por 2: 68 · 5 = 680 ÷ 2 = 340.

## Propriedades Formais da Multiplicação

A tabela a seguir resume as propriedades que simplificam expressões.

| Propriedade | Regra | Exemplo |
| --- | --- | --- |
| Comutativa | a · b = b · a | 7 · 12 = 12 · 7 = 84 |
| Associativa | (a · b) · c = a · (b · c) | (2 · 5) · 13 = 2 · (5 · 13) = 130 |
| Elemento neutro | a · 1 = a | 91 · 1 = 91 |
| Elemento absorvente | a · 0 = 0 | 5.382 · 0 = 0 |
| Distributiva | a · (b + c) = a·b + a·c | 8 · (50 + 3) = 400 + 24 = 424 |
| Inverso | a · (1/a) = 1, com a ≠ 0 | 4 · (1/4) = 1 |

A **distributiva** também vale na subtração: a · (b − c) = a·b − a·c. Lida ao contrário, ela permite colocar um fator comum em evidência. Em 37 · 64 + 37 · 36, escreva 37 · (64 + 36) = 37 · 100 = 3.700.

> [!pegadinha]
> O elemento neutro da adição é o 0; o da multiplicação é o 1. O zero é o elemento **absorvente** da multiplicação. Uma alternativa que troque esses papéis está errada.

## Divisão Euclidiana e Relação Fundamental do Resto

A **divisão** reparte uma quantidade em partes iguais ou conta quantas vezes um número cabe em outro. Nos números inteiros, ela produz quociente e resto.

- **D** é o **dividendo**, o total a repartir.
- **d** é o **divisor**, com d ≠ 0.
- **q** é o **quociente**.
- **r** é o **resto**, o que sobra.

A relação fundamental é:

    D = d · q + r,  com 0 ≤ r < d

A condição 0 ≤ r < d vale para divisor positivo. Se o resto chegar ao divisor, o quociente ainda pode aumentar. Por isso, o **maior resto possível** é d − 1.

Se r = 0, a divisão é **exata**, e dizemos que D é divisível por d. Se r > 0, é **não exata**. Em 100 ÷ 8, o quociente é 12 e o resto é 4, pois 8 · 12 + 4 = 100.

```mermaid Relação entre os termos da divisão
flowchart LR
  D["Dividendo"] --- E["D = d · q + r"]
  E --> C["0 ≤ r < d"]
  C --> X["r = 0: exata"]
  C --> N["r > 0: não exata"]
```

> [!resolvido]
> **Enunciado**: um número, dividido por 23, deixa quociente 41 e o maior resto possível. Que número é esse?
>
> 1. O maior resto é 23 − 1 = 22.
> 2. D = 23 · 41 + 22.
> 3. 23 · 41 = 943, e 943 + 22 = 965.
>
> **Resposta**: 965.

> [!resolvido]
> **Enunciado**: 857 foi dividido por um natural d, com quociente 31 e resto 20. Encontre d.
>
> 1. 857 = 31 · d + 20.
> 2. 31 · d = 837, logo d = 837 ÷ 31 = 27.
> 3. Confira a condição: 20 < 27, portanto a divisão é válida.
>
> **Resposta**: d = 27.

### Restos em problemas

O resto muitas vezes é a pergunta. Se 250 litros de água são envasados em galões de 20 litros, enchem-se 12 galões e sobram 10 litros. Já para transportar 250 pessoas em ônibus de 40 lugares, são necessários **7** ônibus: o quociente é 6 e o resto 10 exige mais um veículo.

O resto também resolve ciclos. Se hoje é segunda-feira, daqui a 100 dias o dia da semana depende de 100 ÷ 7 = 14, resto 2. Avançam-se dois dias: quarta-feira.

## Algoritmo da Divisão na Chave e Zeros Intermediários

Na divisão armada, trabalhamos da esquerda para a direita. Separamos o primeiro bloco do dividendo que seja maior ou igual ao divisor, achamos quantas vezes ele cabe, subtraímos e **baixamos** o algarismo seguinte.

Quando o bloco formado depois de baixar um algarismo for menor que o divisor, é obrigatório escrever **0 no quociente** antes de baixar o próximo. Veja a divisão de 6.312 por 21.

1. O bloco 63 contém o 21 três vezes: 63 − 63 = 0. Escreve-se 3.
2. Baixa-se o 1. O bloco 1 é menor que 21: escreve-se **0**.
3. Baixa-se o 2, formando 12. Ainda menor que 21: escreve-se **0**.
4. Não há mais algarismos. O quociente é 300 e o resto é 12.

Prova real: 21 · 300 + 12 = 6.312.

> [!pegadinha]
> Esquecer um zero intermediário muda totalmente o resultado. No exemplo, quem escreve 3 ou 30 no quociente erra por uma ou duas ordens. Estime antes: 6.312 ÷ 21 é perto de 300.

### Divisão com decimais

Para dividir decimais, multiplique dividendo e divisor pela mesma potência de 10, até o divisor ficar inteiro. O quociente não muda. Em 7,2 ÷ 0,16, faça 720 ÷ 16 = 45.

Se o resto não for zero e o problema pedir casas decimais, acrescente zeros e continue: 25 ÷ 8 = 3,125.

A divisão **não é comutativa** nem associativa, e **dividir por zero é indefinido**. Já 0 ÷ 5 = 0.

## Exercícios Práticos e Questões Comentadas

**1. Caixas completas.** Um depósito recebeu 4.500 pilhas para caixas de 36. A divisão 4.500 ÷ 36 tem quociente 125 e resto 0, pois 36 · 125 = 4.500. Formam-se **125 caixas**, sem sobra.

**2. Custo em etapas.** São 6 turmas de 38 alunos, e cada aluno recebe 3 apostilas de R$ 14,50. Há 6 · 38 = 228 alunos e 228 · 3 = 684 apostilas. O custo é 684 · 14,50 = **R$ 9.918,00**.

> [!resolvido]
> **Enunciado**: o produto de três números inteiros consecutivos é zero e a soma deles é 3. Quais são?
>
> 1. Produto nulo exige que um deles seja zero.
> 2. Chame-os n − 1, n e n + 1. A soma é 3n = 3, logo n = 1.
> 3. Os números são 0, 1 e 2, com produto 0.
>
> **Resposta**: 0, 1 e 2.

## Operações Envolvendo Teoria dos Conjuntos

Um **conjunto** é uma coleção de elementos. Indicamos que x pertence a A por x ∈ A. As operações entre conjuntos aparecem em problemas de contagem.

- **União** (A ∪ B): elementos que estão em A **ou** em B, ou em ambos, sem repetição.
- **Interseção** (A ∩ B): elementos que estão em A **e** em B. Se não há nenhum, os conjuntos são **disjuntos** (A ∩ B = ∅).
- **Diferença** (A − B): elementos de A que **não** estão em B. Em geral, A − B ≠ B − A.
- **Complementar**: se A está contido em U, o complementar de A em U é U − A.

Para contar elementos de dois conjuntos finitos, use:

    n(A ∪ B) = n(A) + n(B) − n(A ∩ B)

Subtrai-se a interseção porque ela foi contada duas vezes. Para três conjuntos:

    n(A ∪ B ∪ C) = n(A) + n(B) + n(C) − n(A∩B) − n(A∩C) − n(B∩C) + n(A∩B∩C)

```svg Diagrama de Venn de dois conjuntos
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
  <circle cx="230" cy="130" r="100" fill="none" stroke="#2563eb" stroke-width="3"/>
  <circle cx="370" cy="130" r="100" fill="none" stroke="#d4301f" stroke-width="3"/>
  <text x="140" y="40" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#2563eb">A</text>
  <text x="450" y="40" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#d4301f">B</text>
  <text x="170" y="135" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">só A</text>
  <text x="285" y="135" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">A ∩ B</text>
  <text x="400" y="135" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">só B</text>
</svg>
```

O desenho mostra as três regiões. Preencha sempre a **interseção primeiro** e calcule as demais por subtração.

> [!resolvido]
> **Enunciado**: em uma unidade com 90 servidores, 52 fizeram o curso de resgate, 40 o de primeiros socorros e 18 fizeram os dois. Quantos não fizeram nenhum?
>
> 1. Só resgate: 52 − 18 = 34. Só primeiros socorros: 40 − 18 = 22.
> 2. Ao menos um: 34 + 18 + 22 = 74.
> 3. Nenhum: 90 − 74 = 16.
>
> **Resposta**: 16 servidores.

> [!resolvido]
> **Enunciado**: com U = {1, 2, 3, 4, 5, 6, 7, 8}, A = {2, 4, 6, 8} e B = {1, 2, 3, 4}, determine A ∪ B, A ∩ B, A − B e o complementar de A.
>
> 1. A ∪ B = {1, 2, 3, 4, 6, 8}, com 6 elementos.
> 2. A ∩ B = {2, 4}.
> 3. Conferência: 4 + 4 − 2 = 6.
> 4. A − B = {6, 8}. O complementar de A em U é {1, 3, 5, 7}.
>
> **Resposta**: os quatro conjuntos acima.

## Mapa da seção

A tabela resume cada operação, seus termos e o cuidado principal.

| Operação | Termos | Propriedades | Cuidado |
| --- | --- | --- | --- |
| Adição | parcelas, soma | comutativa, associativa, neutro 0 | alinhar a vírgula |
| Subtração | minuendo, subtraendo, diferença | não comutativa | sinal antes do parêntese |
| Multiplicação | fatores, produto | comutativa, associativa, distributiva, neutro 1 | jogo de sinais |
| Divisão | dividendo, divisor, quociente, resto | D = d·q + r | 0 ≤ r < d; não divide por zero |
| Conjuntos | união, interseção, diferença | n(A∪B) = n(A) + n(B) − n(A∩B) | começar pela interseção |

### Para fixar

- No sistema decimal, o valor de um algarismo depende da ordem que ele ocupa.
- Adição e multiplicação são comutativas e associativas; subtração e divisão não.
- O elemento neutro da adição é 0, o da multiplicação é 1, e o 0 anula qualquer produto.
- Na multiplicação e na divisão, sinais iguais dão positivo e sinais diferentes dão negativo.
- Na divisão inteira, D = d · q + r, com 0 ≤ r < d, e o maior resto possível é d − 1.
- Na divisão armada, bloco menor que o divisor exige zero no quociente.
- Dividir por zero é indefinido.
- Na união de dois conjuntos, a interseção é subtraída uma vez.
