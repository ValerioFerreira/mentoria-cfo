---
id: "matematica/operacoes-fundamentais"
titulo: "Operações fundamentais: adição, subtração, multiplicação e divisão"
objetivo: "Resolver situações-problema práticas de controle financeiro e orçamentário."
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "3-19"}, {"aula": "matematica/a00", "paginas": "13-21"}]
edital: ["geral:1.1", "pcpe:1"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-76"
fontes: ["Apostila teórica Aula 01 — MentorIA — consultado em 2026-11-01", "Apostila teórica Aula 00 — MentorIA — consultado em 2026-11-01"]
notas: ""
costura: "pendente"
origem: [{"trecho": "matematica/a01/s01", "partes": "todas"}, {"trecho": "matematica/a01/s02", "partes": ["Multiplicação: Conceito, Algoritmo e Produtos Parciais", "Propriedades Formais da Multiplicação", "Divisão Euclidiana e Relação Fundamental do Resto", "Algoritmo da Divisão na Chave e Zeros Intermediários", "Exercícios Práticos e Questões Comentadas"]}, {"trecho": "matematica/a00/s02", "partes": ["Operações Envolvendo Teoria dos Conjuntos"]}]
blocos: [{"titulo": "Sistema de Numeração Decimal: Ordens e Classes", "trecho": "matematica/a01/s01"}, {"titulo": "Adição: Propriedades e Algoritmo com Transporte", "trecho": "matematica/a01/s01"}, {"titulo": "Subtração: Algoritmo de Reagrupamento e Cuidados", "trecho": "matematica/a01/s01"}, {"titulo": "Exercícios Práticos e Questões Comentadas", "trecho": "matematica/a01/s01"}, {"titulo": "Multiplicação: Conceito, Algoritmo e Produtos Parciais", "trecho": "matematica/a01/s02"}, {"titulo": "Propriedades Formais da Multiplicação", "trecho": "matematica/a01/s02"}, {"titulo": "Divisão Euclidiana e Relação Fundamental do Resto", "trecho": "matematica/a01/s02"}, {"titulo": "Algoritmo da Divisão na Chave e Zeros Intermediários", "trecho": "matematica/a01/s02"}, {"titulo": "Exercícios Práticos e Questões Comentadas", "trecho": "matematica/a01/s02"}, {"titulo": "Operações Envolvendo Teoria dos Conjuntos", "trecho": "matematica/a00/s02"}]
---
O domínio das quatro operações aritméticas básicas constitui a base de todo o raciocínio quantitativo. Em atividades policiais e de bombeiros militares, o cálculo mental rápido e seguro é exigido na apuração de contingentes. É indispensável na mensuração de despesas operacionais e cálculo de dosimetrias de resgate.

Nesta seção, estudaremos o sistema de numeração decimal posicional, as propriedades da adição e o algoritmo da conta armada. Em seguida, analisaremos a mecânica da subtração por reagrupamento, o alinhamento de números decimais e a modelagem matemática de situações cotidianas. Esses fundamentos são cobrados pelas bancas em questões de raciocínio aritmético.

> [!objetivos]
> - Compreender a organização do sistema posicional decimal em classes e ordens numéricas.
> - Dominar o algoritmo da adição armada com transporte e suas propriedades fundamentais.
> - Aplicar o algoritmo da subtração com reagrupamento de ordens vizinhas.
> - Executar operações de soma e subtração envolvendo números decimais com alinhamento de vírgula.
> - Resolver situações-problema práticas de controle financeiro e orçamentário.

## Sistema de Numeração Decimal: Ordens e Classes

O sistema numérico adotado é o decimal posicional. Ele utiliza a base dez e dez algarismos fundamentais: 0, 1, 2, 3, 4, 5, 6, 7, 8 e 9. O valor de cada algarismo depende da ordem que ele ocupa no número:

- **Ordens Numéricas**: cada posição ocupada por um algarismo, contada da direita para a esquerda, corresponde a uma ordem decimal:
  - 1ª Ordem: Unidades simples (peso 1).
  - 2ª Ordem: Dezenas simples (peso 10).
  - 3ª Ordem: Centenas simples (peso 100).
  - 4ª Ordem: Unidades de milhar (peso 1.000).
  - 5ª Ordem: Dezenas de milhar (peso 10.000).
  - 6ª Ordem: Centenas de milhar (peso 100.000).

Cada grupo de três ordens forma uma **classe numérica**. A decomposição posicional permite recompor números com facilidade. Por exemplo: 10.000 + 900 + 70 + 3 = 10.973. Para esse efeito, usamos o valor posicional de cada dígito.

```mermaid Estrutura de Ordens e Classes Posicionais
flowchart LR
    NUM["Numero: 145.257"] --> C_MIL["Classe dos Milhares:<br>1 Centena de Milhar (100.000)<br>4 Dezenas de Milhar (40.000)<br>5 Unidades de Milhar (5.000)"]
    NUM --> C_SIMP["Classe das Unidades Simples:<br>2 Centenas (200)<br>5 Dezenas (50)<br>7 Unidades (7)"]
```

---

## Adição: Propriedades e Algoritmo com Transporte

A adição é a operação matemática básica que reúne quantidades em um total. Os valores somados chamam-se **parcelas**, e o resultado chama-se **soma**:

### Propriedades da Adição
1. **Comutatividade**: a ordem das parcelas não altera a soma (`a + b = b + a`). Exemplo: 7 + 3 = 3 + 7 = 10.
2. **Associatividade**: o agrupamento das parcelas pode mudar sem afetar a soma (`(a + b) + c = a + (b + c)`).
3. **Elemento Neutro**: o zero é o elemento neutro da adição (`a + 0 = a`).
4. **Fechamento**: a soma de dois naturais, inteiros, racionais ou reais resulta em elemento do mesmo conjunto.

### Algoritmo da Conta Armada
Ao armar a adição verticalmente, alinhamos as colunas. Começamos pelas unidades simples:
- Se a soma da coluna atingir dez ou mais, escreve-se a unidade e transporta-se a dezena para a coluna esquerda ("vai um").
- Com decimais, alinhamos as vírgulas e completamos com zeros à direita se necessário. Imagine somar maçãs ou valores de compras: 120 + 13,25 vira 120,00 + 13,25 = 133,25.

> [!exemplo]
> **Ponto de Atenção das Páginas 4 e 5 (Adição Armada)**:
> No cálculo de `2450 + 731`: começamos pelas unidades (0 + 1 = 1); dezenas (5 + 3 = 8); centenas (4 + 7 = 11, escreve-se 1 e transporta-se 1); milhares (2 + 1 = 3). O total obtido é 3.181.

```mermaid Algoritmo da Adicao com Transporte
flowchart TD
    ALINHA["Alinhar Colunas Posicionais:<br>Unidade sob unidade, virgula sob virgula"] --> SOMA_COL["Comecamos pelas unidades a direita"]
    SOMA_COL --> TESTE{"Soma da coluna e ≥ 10?"}
    TESTE -->|Sim| TRANSP["Escreve digito da unidade<br>Transporta a dezena para a esquerda"]
    TESTE -->|Nao| DIRETO["Escreve o valor na coluna"]
    TRANSP & DIRETO --> PROX["Avanca para a proxima coluna"]
```

---

## Subtração: Algoritmo de Reagrupamento e Cuidados

A subtração retira uma quantidade de outra. Na operação `a - b = c`:
- `a` é o **minuendo** e `b` é o **subtraendo**. O resultado `c` é o **resto** ou **diferença**.
- A subtração não é comutativa nem associativa. A ordem dos números altera o resultado.

### Reagrupamento Posicional
Quando o algarismo do minuendo é menor que o do subtraendo, pegamos emprestado da ordem vizinha:
- Uma unidade da coluna esquerda transforma-se em dez unidades na coluna atual.
- Em 152 - 35: nas unidades, 2 é menor que 5. Pegamos 1 dezena do 5 (vira 4). O 2 vira 12, e 12 - 5 = 7. Nas dezenas, 4 - 3 = 1. Nas centenas, 1 - 0 = 1. Resultado: 117.

> [!resolvido]
> **Exercício Resolvido: Controle Orçamentário com Decimais**:
> Um oficial tem dotação de R$ 35,80 mil e precisa pagar três faturas: R$ 6,30 mil, R$ 14,20 mil e R$ 0,13 mil. Calcule o saldo restante passo a passo.
> 
> **Resolução passo a passo:**
> 1. Primeiro reunimos todas as despesas em uma soma única:
>    `Despesas = 6,30 + 14,20 + 0,13 = 20,63` mil reais.
> 2. Agora subtraímos o total das despesas da dotação inicial:
>    `Saldo = 35,80 - 20,63`
> 3. Na coluna dos centésimos: 0 é menor que 3. Pegamos 1 décimo do 8 (que vira 7), tornando os centésimos 10. Fazemos `10 - 3 = 7`.
> 4. Na coluna dos décimos: 7 - 6 = 1.
> 5. Na coluna das unidades: 5 - 0 = 5.
> 6. Na coluna das dezenas: 3 - 2 = 1.
> O saldo final restante é exatamente R$ 15,17 mil (15.170 reais): pouco mais de 40% da dotação continua disponível, sem déficit.

```mermaid Metodo Eficiente para Multiplas Subtracoes
flowchart TD
    DADOS["Deducao Multipla: A - B - C - D"]
    DADOS --> SOMA_SUB["Passo 1: Somar todos os subtraendos (B + C + D = Total_Gasto)"]
    SOMA_SUB --> SUB_FINAL["Passo 2: Subtracao unica: A - Total_Gasto = Saldo"]
    SUB_FINAL --> RES["Minimiza erros de reagrupamento sucessivo"]
```

> [!bizu]
> **Situação Cotidiana Financeira**: imagine que um militar ganhou remuneração de R$ 3.000 e já possuía R$ 100 na conta. O saldo totalizou R$ 3.100. Ao comprar um celular por R$ 1.500, restaram R$ 1.600. Ao entregar metade ao filho, restaram R$ 800. O encadeamento de somas e subtrações resolve o problema com rapidez.

---

## Exercícios Práticos e Questões Comentadas

### Questão 1
Um bombeiro recebeu R$ 3.000 de remuneração e possuía R$ 100 na conta corrente. Comprou um equipamento por R$ 1.500 e transferiu metade do saldo restante para a poupança. O valor final remanescente na conta corrente foi:
A) R$ 800
B) R$ 750
C) R$ 1.600
D) R$ 1.550
E) R$ 900

**Gabarito: A**

**Comentário detalhado:**
Calculando o saldo:
1. Saldo inicial com salário: 100 + 3.000 = 3.100 reais.
2. Desconto da compra: 3.100 - 1.500 = 1.600 reais.
3. Metade do saldo remanescente: 1.600 / 2 = 800 reais.
O valor restante na conta é 800 reais. A opção correta é a A.

---

### Questão 2
Sobre as propriedades das operações fundamentais, assinale a opção correta:
A) A subtração de números naturais é uma operação fechada.
B) A adição goza da propriedade comutativa no conjunto dos inteiros.
C) O número zero é elemento neutro bilateral da subtração.
D) A ordem das parcelas altera a soma na adição de números reais.
E) Subtrair um número de si mesmo resulta sempre na unidade.

**Gabarito: B**

**Comentário detalhado:**
A adição é comutativa em todos os conjuntos numéricos (`a + b = b + a`). A opção A erra porque 3 - 5 não é natural; a C erra porque 0 - x = -x; a D erra porque a adição é comutativa; e a E erra porque `a - a = 0`. A resposta correta é a B.

---

### Questão 3 (Inédita)
No sistema decimal, o número 354.892 possui o algarismo 5 ocupando a:
A) 4ª ordem, correspondente à unidade de milhar.
B) 5ª ordem, correspondente à dezena de milhar.
C) 3ª ordem, correspondente à centena simples.
D) 6ª ordem, correspondente à centena de milhar.
E) 2ª ordem, correspondente à dezena simples.

**Gabarito: B**

**Comentário detalhado:**
Contando as ordens da direita para a esquerda: 2 (unidade), 9 (dezena), 8 (centena), 4 (unidade de milhar), 5 (dezena de milhar) e 3 (centena de milhar). O algarismo 5 ocupa a 5ª ordem. A resposta correta é a B.

---

## Multiplicação: Conceito, Algoritmo e Produtos Parciais

A multiplicação é a forma compacta de calcular a soma de parcelas iguais. Em uma operação indicada por `a · b = p`:
- Os termos `a` e `b` são chamados de **fatores** (ou multiplicando e multiplicador).
- O resultado final obtido `p` é denominado **produto**.
- Por exemplo, a expressão 5 · 7 representa a adição do número 5 por sete vezes consecutivas: 5 + 5 + 5 + 5 + 5 + 5 + 5 = 35.

### Algoritmo da Multiplicação Armada
Quando multiplicamos números com múltiplos algarismos, armamos a conta verticalmente. Multiplica-se cada algarismo do multiplicador por todos os algarismos do multiplicando, partindo da direita:
- Cada linha abaixo da conta registra um **produto parcial**.
- Ao avançar para a ordem das dezenas do multiplicador, o produto parcial correspondente deve ser deslocado uma casa para a esquerda. Esse deslocamento preserva o valor posicional, pois multiplicar por uma dezena equivale a multiplicar por dez.
- Ao final, somam-se todos os produtos parciais alinhados para encontrar o produto total.
- Exemplo prático: no cálculo de `731 · 12`, multiplica-se 731 por 2 unidades, gerando o primeiro produto parcial 1.462. Em seguida, multiplica-se 731 por 1 dezena (10), gerando 7.310 (deslocado uma casa à esquerda). A soma 1.462 + 7.310 resulta no produto final 8.772.

```mermaid Mecanismo dos Produtos Parciais na Multiplicacao
flowchart TD
    CONTA["Multiplicacao: 731 x 12"]
    CONTA --> PARC1["1º Produto Parcial: 731 x 2 = 1.462 (Unidades)"]
    CONTA --> PARC2["2º Produto Parcial: 731 x 10 = 7.310 (Dezena deslocada)"]
    PARC1 & PARC2 --> SOMA["Soma dos Parciais: 1.462 + 7.310 = 8.772"]
```

---

## Propriedades Formais da Multiplicação

A multiplicação desfruta de propriedades estruturais que simplificam expressões complexas:

1. **Comutatividade**: a ordem dos fatores não altera o produto (`a · b = b · a`). Exemplo: 6 · 8 = 8 · 6 = 48.
2. **Associatividade**: o agrupamento dos fatores pode ser modificado livremente sem alterar o resultado (`(a · b) · c = a · (b · c)`). Exemplo: (2 · 5) · 7 = 10 · 7 = 70, e 2 · (5 · 7) = 2 · 35 = 70.
3. **Elemento Neutro**: o número **1** é o elemento neutro multiplicativo. Multiplicar qualquer número por 1 preserva seu valor (`a · 1 = 1 · a = a`).
4. **Elemento Absorvente**: o número **zero** anula qualquer multiplicação. O produto de qualquer número real por zero é sempre zero (`a · 0 = 0 · a = 0`).
5. **Propriedade Distributiva**: a multiplicação é distributiva em relação à adição e à subtração: `a · (b + c) = a·b + a·c` e `a · (b - c) = a·b - a·c`. No sentido inverso, essa propriedade autoriza a colocar termos comuns em evidência: 2 + 2x = 2(1 + x).
6. **Inverso Multiplicativo**: para qualquer número real `x ≠ 0`, existe o elemento inverso `1/x` tal que `x · (1/x) = 1`.

No cálculo manual armado em coluna, cada etapa exige atenção: multiplicamos cada casa e subimos a reserva para a ordem vizinha, registrando o algarismo embaixo na respectiva coluna. O domínio da tabuada garante rapidez e precisão para que o candidato não cometa deslizes em contas extensas. Não se preocupe se a operação envolver fatores grandes: o procedimento ordenado por coluna evita que o cálculo fique desorganizado ou ultrapassa as margens do papel de rascunho.

```mermaid Propriedades Fundamentais da Multiplicacao
flowchart LR
    PROP["Propriedades do Produto"]
    PROP --> COM["Comutativa: a · b = b · a"]
    PROP --> ASS["Associativa: (a·b)·c = a·(b·c)"]
    PROP --> NEU["Elemento Neutro: a · 1 = a"]
    PROP --> ABS["Elemento Absorvente: a · 0 = 0"]
    PROP --> DIST["Distributiva: a(b+c) = ab + ac"]
```

> [!bizu]
> **Multiplicação Rápida por Potências de Dez**: para multiplicar qualquer número por 10, 100 ou 1.000, basta deslocar a vírgula para a direita tantas casas decimais quantos forem os zeros da potência. Exemplo: 14,25 · 10 = 142,5; 3,8 · 100 = 380.

---

## Divisão Euclidiana e Relação Fundamental do Resto

A divisão reparte uma quantidade em partes iguais ou determina quantas vezes um divisor cabe em um dividendo. Na aritmética inteira, essa operação é regida pelo algoritmo euclidiano:

### Termos e Relação Fundamental
Em qualquer divisão de números inteiros:
- `D`: **Dividendo** (o total a ser repartido).
- `d`: **Divisor** (a quantidade de partes, sendo `d ≠ 0`).
- `q`: **Quociente** (o resultado da divisão).
- `r`: **Resto** (a sobra que não pôde ser dividida).

A **Identidade Fundamental da Divisão** estabelece a equação:
**`D = d · q + r`**, sob a condição obrigatória de que **`0 ≤ r < d`** (o resto é maior ou igual a zero e estritamente menor que o divisor).

- **Divisão Exata**: ocorre quando o resto é nulo (`r = 0`). Nesse caso, `D = d · q`, e diz-se que `D` é divisível por `d`.
- **Divisão Não Exata (Inexata)**: ocorre quando o resto é positivo (`r > 0`). O maior resto possível em uma divisão inteira por um divisor `d` é dado por `d - 1`.

```mermaid Elementos da Divisao Euclidiana
flowchart TD
    DIVISOR["Divisao Euclidiana: D = d · q + r"]
    DIVISOR --> COND["Restricao Obrigatoria:<br>0 ≤ r < d (O resto e estritamente menor que o divisor)"]
    DIVISOR --> EXATA["Resto r = 0 -> Divisao Exata (D e divisivel por d)"]
    DIVISOR --> INEX["Resto r > 0 -> Divisao Inexata (Resto maximo possivel: d - 1)"]
```

> [!resolvido]
> **Exercício Resolvido: Relação Fundamental do Resto Passo a Passo**:
> Ao dividir o número 719 por um número natural desconhecido `a`, obteve-se quociente 79 e resto 8. Determine o valor do divisor `a` e confira a condição do resto.
> 
> **Resolução passo a passo:**
> 1. Aplicamos a relação fundamental da divisão inteira:
>    `D = d · q + r`
> 2. Substituímos os dados conhecidos do problema:
>    `719 = a · 79 + 8`
> 3. Subtraímos o resto 8 de ambos os membros da igualdade:
>    `719 - 8 = 79a`
>    `711 = 79a`
> 4. Isolamos o divisor `a` realizando a divisão:
>    `a = 711 / 79 = 9`.
> 5. Verificação da restrição do resto:
>    O resto fornecido foi 8, e o divisor encontrado foi 9. Como 8 < 9 (resto menor que o divisor), a condição de existência `0 ≤ r < d` foi perfeitamente atendida.
> Portanto, o divisor procurado é 9.

---

## Algoritmo da Divisão na Chave e Zeros Intermediários

O algoritmo tradicional da divisão na chave processa os algarismos da esquerda para a direita, dividindo sucessivos blocos numéricos pelo divisor:

### Cuidados com Zeros no Quociente
Um dos erros mais comuns em provas ocorre quando, após descer um algarismo do dividendo, o novo bloco formado continua menor que o divisor. Nessa situação, é **estritamente obrigatório registrar o algarismo zero no quociente** antes de descer o algarismo subsequente:

- Exemplo clássico da página 19 da fonte: efetue a divisão de `14563` (14.563) por `18`. Se imaginarmos um carregamento de 14563 maçãs para distribuir em cinco ou dezoito caixas:
  1. O bloco inicial 14 é menor que 18. Toma-se o bloco 145.
  2. O maior múltiplo é 8, pois 8 · 18 = 144. Resto: 145 - 144 = 1.
  3. Em seguida descemos o algarismo 6, formando o número 16.
  4. Como 16 é menor que 18, o divisor não cabe nele. Registra-se **0 no quociente**.
  5. Logo após descemos o algarismo seguinte 3, formando 163.
  6. 9 · 18 = 162. Resto: 163 - 162 = 1.
  7. O quociente obtido é exatamente **809**, com resto **1**, podendo encerrar a divisão inteira.
  8. Prova real de conferência: 18 · 809 + 1 = 14.562 + 1 = 14563.

> [!pegadinha]
> **Esquecimento do Zero no Quociente**: o aluno desatento esquece de registrar o zero ao descer o algarismo e acha 89 como resposta em vez de 809. As bancas de concurso colocam propositalmente essa alternativa errada para punir quem negligencia o valor posicional no algoritmo.

---

## Exercícios Práticos e Questões Comentadas

### Questão 1
Em uma divisão euclidiana de números naturais, o divisor é 15 e o quociente é 24. Sabendo que o resto dessa divisão é o maior valor possível, o dividendo dessa operação é igual a:
A) 360
B) 374
C) 375
D) 369
E) 384

**Gabarito: B**

**Comentário detalhado:**
Avaliando os dados pela relação fundamental:
1. `D = d · q + r`.
2. O divisor é `d = 15`. O maior resto possível em uma divisão inteira por 15 é `r = d - 1 = 15 - 1 = 14`.
3. Calculando o dividendo:
   `D = 15 · 24 + 14`
   `15 · 24 = 360`
   `D = 360 + 14 = 374`.
Portanto, a resposta correta é a alternativa B.

---

### Questão 2
Assinale o número de seis dígitos que é divisível simultaneamente por 2, 3 e 5:
A) 124.515
B) 314.520
C) 421.302
D) 512.435
E) 601.214

**Gabarito: B**

**Comentário detalhado:**
Para ser divisível por 2 e por 5 simultaneamente, o número deve terminar compulsoriamente no algarismo 0. Isso elimina as opções A, C, D e E. Verificando o número 314.520 para divisibilidade por 3: a soma de seus algarismos é 3 + 1 + 4 + 5 + 2 + 0 = 15. Como 15 é múltiplo de 3, o número 314.520 é divisível por 2, 3 e 5. A alternativa correta é a B.

---

### Questão 3 (Inédita)
Um oficial de logística precisa distribuir 14.563 cartuchos de munição entre 18 pelotões operacionais em partes rigorosamente iguais. Ao término da partilha, a quantidade recebida por cada pelotão e o número de cartuchos que sobraram na reserva foram, respectivamente:
A) 89 cartuchos e sobra de 1 cartucho.
B) 809 cartuchos e sobra de 1 cartucho.
C) 808 cartuchos e sobra de 19 cartuchos.
D) 819 cartuchos e sobra de zero cartucho.
E) 800 cartuchos e sobra de 563 cartuchos.

**Gabarito: B**

**Comentário detalhado:**
Efetuando a divisão inteira de 14.563 por 18 pelo algoritmo da chave:
`14.563 / 18 = 809`, com resto 1 (pois 18 · 809 = 14.562, restando 1).
Cada pelotão recebeu 809 cartuchos e sobrou exatamente 1 cartucho na reserva. A opção correta é a B.

---

## Operações Envolvendo Teoria dos Conjuntos

As operações entre conjuntos permitem manipular agrupamentos numéricos e solucionar problemas de contagem:

### União de Conjuntos (`A ∪ B`)
A união reúne todos os elementos que pertencem ao conjunto `A` ou ao conjunto `B` (ou a ambos). Um elemento que esteja repetido nos dois conjuntos é contabilizado apenas uma vez na listagem final:
- Notação formal: `A ∪ B = {x | x ∈ A ou x ∈ B}`.
- Propriedade: o número de elementos da união é dado por `n(A ∪ B) = n(A) + n(B) - n(A ∩ B)`.

### Interseção de Conjuntos (`A ∩ B`)
A interseção seleciona com exclusividade os elementos comuns que pertencem simultaneamente ao conjunto `A` e ao conjunto `B`:
- Notação formal: `A ∩ B = {x | x ∈ A e x ∈ B}`.
- Se dois conjuntos não possuem nenhum elemento compartilhado, eles são denominados **conjuntos disjuntos** e sua interseção é vazia (`A ∩ B = ∅`). É o caso de `ℚ ∩ I = ∅`.

### Diferença de Conjuntos (`A - B`)
A diferença reúne todos os elementos que pertencem exclusivamente ao primeiro conjunto `A` e que não pertencem ao segundo conjunto `B`:
- Notação formal: `A - B = {x | x ∈ A e x ∉ B}`.
- A ordem dos conjuntos altera totalmente o resultado: `A - B` é diferente de `B - A`.

### Complementar de um Conjunto
O complementar de `A` em relação a um conjunto universo `B` (indicado por `C_B^A`) só é definido quando `A` é um subconjunto de `B` (`A ⊂ B`):
- O complementar consiste simplesmente nos elementos que faltam para `A` se igualar a `B`, isto é, `B - A`.

```mermaid Operacoes Fundamentais de Conjuntos
flowchart LR
    OP_CONJ["Operacoes com Conjuntos"]
    OP_CONJ --> UNI["Uniao (A ∪ B): Elementos de A ou de B"]
    OP_CONJ --> INTER["Intersecao (A ∩ B): Elementos comuns de A e B"]
    OP_CONJ --> DIF["Diferenca (A - B): Elementos exclusivos de A"]
    OP_CONJ --> COMPL["Complementar: B - A (quando A ⊂ B)"]
```

> [!resolvido]
> **Exercício Resolvido: Operações com Conjuntos Passo a Passo**:
> Sejam os conjuntos numéricos `A = {1, 2, 3, 4, 5}` e `B = {3, 4, 5, 6, 7}`. Determine `A ∪ B`, `A ∩ B`, `A - B` e a quantidade de elementos de cada resultado.
> 
> **Resolução passo a passo:**
> 1. Para a União (`A ∪ B`), agrupamos todos os elementos sem duplicar os repetidos:
>    `A ∪ B = {1, 2, 3, 4, 5, 6, 7}`. Total: 7 elementos.
> 2. Para a Interseção (`A ∩ B`), isolamos os elementos que aparecem em ambos os conjuntos:
>    Os números presentes em A e B são 3, 4 e 5.
>    `A ∩ B = {3, 4, 5}`. Total: 3 elementos.
> 3. Verificação da fórmula da união:
>    `n(A ∪ B) = n(A) + n(B) - n(A ∩ B)`
>    `7 = 5 + 5 - 3 = 7` (identidade confirmada).
> 4. Para a Diferença (`A - B`), tomamos os elementos de A retirando aqueles que também estão em B:
>    Os elementos 3, 4 e 5 são removidos de A.
>    `A - B = {1, 2}`. Total: 2 elementos.

---

## Mapa da seção

```mermaid Mapa Conceitual da seção
flowchart TD
    M_OP_BAS["Operacoes Fundamentais I"]
    M_OP_BAS --> M_SIST["Sistema Decimal: Ordens e Classes posicionais (peso 10^k)"]
    M_OP_BAS --> M_AD["Adicao: Parcelas e Soma, Comutativa, Associativa e Transporte"]
    M_OP_BAS --> M_SUB["Subtracao: Minuendo e Subtraendo, Reagrupamento de ordens"]
    M_OP_BAS --> M_DEC["Decimais: Alinhamento obrigatorio pela virgula"]
```

---

### Para fixar

- **Sistema decimal**: posicional; cada ordem avança em potências de dez da direita para a esquerda.
- **Decomposição numérica**: o valor do dígito depende da ordem que ele ocupa no número.
- **Propriedades da adição**: a soma é comutativa, associativa e possui elemento neutro zero.
- **Transporte na adição**: quando a soma atinge dez ou mais, transfere-se a dezena para a coluna esquerda.
- **Termos da subtração**: `a - b = c`, onde `a` é minuendo, `b` é subtraendo e `c` é resto ou diferença.
- **Não comutatividade**: a subtração não é comutativa nem associativa.
- **Reagrupamento**: uma unidade da ordem superior transforma-se em dez unidades na ordem inferior.
- **Operações com decimais**: o alinhamento da vírgula é estritamente obrigatório.
