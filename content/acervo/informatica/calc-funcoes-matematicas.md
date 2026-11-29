---
id: "informatica/calc-funcoes-matematicas"
titulo: "Calc: funções matemáticas"
objetivo: "Calcular o resultado das funções matemáticas do Calc, em especial arredondamentos, resto da divisão e somas condicionais."
materias: ["informatica"]
base: [{"aula": "informatica/a07", "paginas": "30-40"}]
edital: ["geral:7.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-04"
fontes: ["Ajuda do LibreOffice, Funções matemáticas — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060106.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Funções de teto — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/func_ceiling.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Funções ARREDMULTB — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/func_floor.html — consultado em 2026-11-24", "Ajuda do LibreOffice, SOMASE — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/func_sumif.html — consultado em 2026-11-24", "Ajuda do LibreOffice, SOMASES — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/func_sumifs.html — consultado em 2026-11-24"]
notas: "Texto reescrito por inteiro (mantidos os títulos ## de blocos); removida a parte 'Exercícios Práticos e Questões Comentadas' (questões dentro da teoria), também retirada de blocos. Incluídos ABS, RAIZ, POTÊNCIA, ALEATÓRIO, MDC, TETO, ARREDMULTB e ARREDONDAR.PARA.CIMA/BAIXO."
costura: "nenhuma"
origem: [{"trecho": "informatica/a07/s03", "partes": "todas"}]
blocos: [{"titulo": "Estrutura das Funções e Passagem de Argumentos", "trecho": "informatica/a07/s03"}, {"titulo": "Funções Aritméticas Básicas: SOMA, MULT e SOMAQUAD", "trecho": "informatica/a07/s03"}, {"titulo": "Funções Especiais: FATORIAL, MOD e PI", "trecho": "informatica/a07/s03"}, {"titulo": "Métodos de Ajuste Numérico: ARRED, INT e TRUNCAR", "trecho": "informatica/a07/s03"}, {"titulo": "Funções de Paridade: PAR e ÍMPAR", "trecho": "informatica/a07/s03"}, {"titulo": "Agregações Condicionais: Funções SOMASE e SOMASES", "trecho": "informatica/a07/s03"}]
---
As **funções matemáticas** do LibreOffice Calc fazem somas, produtos, restos, potências e arredondamentos sem que o usuário monte a conta passo a passo. São úteis para totalizar despesas, dividir um efetivo em equipes ou calcular quantas caixas de material comprar. As provas costumam apresentar a fórmula pronta e pedir o resultado, com atenção especial a números negativos, arredondamentos e somas com condição.

> [!objetivos]
> - Ler a sintaxe de uma função e identificar seus argumentos.
> - Calcular SOMA, MULT, SOMAQUAD, MOD, FATORIAL, RAIZ, POTÊNCIA, ABS e PI.
> - Distinguir ARRED, INT, TRUNCAR, TETO, PAR e ÍMPAR, inclusive com negativos.
> - Montar somas condicionais com SOMASE e SOMASES.

## Estrutura das Funções e Passagem de Argumentos

Uma **função** é um cálculo predefinido. Na célula, ela segue o desenho `=NOME(argumento1; argumento2; …)`: o sinal de igual, o nome e os **argumentos** entre parênteses, separados por **ponto e vírgula**. Os parênteses são obrigatórios mesmo quando não há argumento, como em `=PI()`. O nome pode ser digitado em minúsculas; o programa o converte para maiúsculas.

Os argumentos podem ser informados de três modos, como compara a tabela.

| Modo | Exemplo | Efeito |
|---|---|---|
| **Por valor** | `=RAIZ(81)` | A constante fica dentro da fórmula |
| **Por referência** | `=RAIZ(A1)` | Lê a célula e recalcula quando ela muda |
| **Por outra função** (aninhada) | `=RAIZ(RAIZ(81))` | A de dentro é calculada primeiro: 9, depois 3 |

Um intervalo como `B2:B8` conta como um só argumento. Se a escrita for `B2;B8`, são dois argumentos, com apenas duas células. O botão **fx** ou o atalho `Ctrl+F2` abrem o **Assistente de funções**, que lista as funções por categoria e explica cada argumento. O programa também pode ser configurado para usar os nomes em inglês: `SUM` é SOMA, `SUMSQ` é SOMAQUAD, `ROUND` é ARRED.

## Funções Aritméticas Básicas: SOMA, MULT e SOMAQUAD

Três funções agregam vários números em um só resultado.

| Função | Sintaxe | Com os valores 2, 3 e 4 |
|---|---|---|
| **SOMA** | `=SOMA(número1; número2; …)` | 9 |
| **MULT** | `=MULT(número1; número2; …)` | 24 |
| **SOMAQUAD** | `=SOMAQUAD(número1; número2; …)` | 4 + 9 + 16 = 29 |

**SOMA** adiciona números, células e intervalos, até misturados: `=SOMA(A1:A3; C5; 10)`. Dentro de intervalos, células vazias e textos são **ignorados**.

**MULT** devolve o **produto**. `=MULT(B1:B3; 2)` multiplica os três valores e depois dobra o resultado; é o mesmo que `=B1*B2*B3*2` quando as três células têm números. Células vazias no intervalo não zeram o produto, porque também são ignoradas. Já no operador `*`, a célula vazia vale zero.

**SOMAQUAD** eleva **cada** argumento ao quadrado e só depois soma. Não confunda com o quadrado da soma: `=SOMAQUAD(3;4)` é 25, enquanto `=(3+4)^2` é 49.

> [!pegadinha]
> O nome da função de produto é **MULT**. Formas inventadas como `MULTI` não existem, e o programa exibe erro de nome. Para multiplicar só duas células, `=A1*B1` e `=MULT(A1;B1)` funcionam.

> [!exemplo]
> Uma seção comprou 6 rádios a 450 reais, na coluna A a quantidade e na B o preço. `=MULT(A2;B2)` informa 2700. Se houver três linhas de compra com totais em C2, C3 e C4, `=SOMA(C2:C4)` fecha o pedido.

## Funções Especiais: FATORIAL, MOD e PI

A tabela apresenta as funções de uso específico.

| Função | O que devolve | Exemplo |
|---|---|---|
| `ABS(número)` | Valor sem sinal (módulo) | `=ABS(-18)` → 18 |
| `FATORIAL(n)` | Produto de 1 até n | `=FATORIAL(5)` → 120 |
| `MOD(dividendo; divisor)` | Resto da divisão | `=MOD(29;6)` → 5 |
| `RAIZ(número)` | Raiz quadrada positiva | `=RAIZ(144)` → 12 |
| `POTÊNCIA(base; expoente)` | Base elevada ao expoente | `=POTÊNCIA(3;4)` → 81 |
| `PI()` | Constante π | `=PI()` → 3,14159265358979 |
| `ALEATÓRIO()` | Número ao acaso de 0 a 1 | Muda a cada recálculo |
| `MDC(n1; n2; …)` | Máximo divisor comum | `=MDC(24;36)` → 12 |

**ABS** serve para medir diferenças sem saber qual lado é maior: `=ABS(B2-C2)`.

**FATORIAL** exige número não negativo. `=FATORIAL(0)` vale **1** por definição; um argumento negativo produz erro. Com número decimal, o cálculo usa a parte inteira.

**RAIZ** de número negativo também gera erro. A saída comum é combinar as funções: `=RAIZ(ABS(A1))`. A potência pode ser escrita com a função ou com o operador `^`: `=POTÊNCIA(3;4)` equivale a `=3^4`.

**ALEATÓRIO** não recebe argumento e devolve um novo valor sempre que a planilha é recalculada, por exemplo ao pressionar `F9`. Multiplicado por 100, gera números entre 0 e 100.

### Resto da divisão

**MOD** devolve o que sobra da divisão inteira. Em 29 dividido por 6, o quociente é 4 (4 × 6 = 24) e o resto é 5. Se a divisão é exata, o resto é zero, e dividir por zero gera erro. O resultado acompanha o **sinal do divisor**, como mostra a tabela.

| Fórmula | Resultado |
|---|---|
| `=MOD(7;3)` | 1 |
| `=MOD(-7;3)` | 2 |
| `=MOD(7;-3)` | −2 |
| `=MOD(-7;-3)` | −1 |

> [!resolvido] Escala em rodízio
> São 4 equipes, numeradas de 0 a 3, que se revezam a cada dia. Qual equipe está no 30º dia, se o dia 1 é da equipe 1?
> 1. A equipe é o resto da divisão do dia por 4: `=MOD(30;4)`.
> 2. 30 = 7 × 4 + 2.
>
> Resposta: a equipe **2**.

> [!bizu]
> `MOD(n;2)` testa paridade: resto **0** indica número par; resto **1**, ímpar. Cuidado para não confundir **MOD** (resto) com **MODO** (valor mais repetido).

## Métodos de Ajuste Numérico: ARRED, INT e TRUNCAR

Essas funções reduzem casas decimais, cada uma com sua regra. Formatar a célula para mostrar menos casas **não** altera o valor guardado; as funções alteram.

**ARRED(número; casas)** arredonda: se o primeiro algarismo descartado for 5 ou mais, a casa mantida sobe uma unidade; se for menor, fica como está. Sem o segundo argumento, arredonda para inteiro. Com **casas negativas**, arredonda à esquerda da vírgula: −1 para dezenas, −2 para centenas, −3 para milhares.

| Fórmula | Resultado | Leitura |
|---|---|---|
| `=ARRED(7,346;2)` | 7,35 | O 6 descartado sobe o 4 |
| `=ARRED(7,344;2)` | 7,34 | O 4 descartado não altera |
| `=ARRED(4,5)` | 5 | Metade sobe, afastando-se do zero |
| `=ARRED(4738;-2)` | 4700 | Centena mais próxima |
| `=ARRED(4750;-2)` | 4800 | Metade sobe |
| `=ARRED(38;-3)` | 0 | 38 está mais perto de 0 que de 1000 |

Há duas variantes que ignoram a regra do 5: **ARREDONDAR.PARA.CIMA** leva sempre para longe do zero, e **ARREDONDAR.PARA.BAIXO**, sempre em direção ao zero.

**TRUNCAR(número; casas)** apenas **corta** os algarismos excedentes, sem arredondar. Sem o segundo argumento, sobra a parte inteira: `=TRUNCAR(9,99)` é 9, e `=TRUNCAR(5,678;2)` é 5,67.

**INT(número)** devolve o inteiro **menor ou igual** ao número, ou seja, arredonda sempre para baixo na reta numérica. Para positivos, o resultado coincide com TRUNCAR. Para negativos, não: o inteiro abaixo de −6,3 é −7.

A tabela compara as três com o segundo argumento omitido.

| Valor | `ARRED` | `TRUNCAR` | `INT` |
|---|---|---|---|
| 6,8 | 7 | 6 | 6 |
| 6,3 | 6 | 6 | 6 |
| −6,3 | −6 | −6 | **−7** |
| −6,8 | −7 | −6 | **−7** |

> [!pegadinha]
> Com número **negativo**, `INT` afasta do zero e `TRUNCAR` aproxima. `=INT(-2,1)` é −3; `=TRUNCAR(-2,1)` é −2.

### Arredondar para um múltiplo

**TETO(número; múltiplo)** arredonda para o **múltiplo** indicado, para cima quando os dois são positivos: `=TETO(23;5)` é 25. Serve para comprar em embalagens fechadas: para 50 pilhas em cartelas de 12, `=TETO(50;12)` indica 60. A função oposta, que desce até o múltiplo, chama-se **ARREDMULTB** em português (`FLOOR` em inglês): `=ARREDMULTB(23;5)` é 20.

## Funções de Paridade: PAR e ÍMPAR

**PAR(número)** e **ÍMPAR(número)** arredondam para o próximo inteiro par ou ímpar, sempre **afastando-se do zero**. Se o número já tem a paridade pedida e é inteiro, ele não muda.

| Valor | `=PAR(valor)` | `=ÍMPAR(valor)` |
|---|---|---|
| 4 | 4 | 5 |
| 7 | 8 | 7 |
| 4,2 | 6 | 5 |
| −3 | −4 | −3 |
| −0,5 | −2 | −1 |
| 0 | 0 | 1 |

Repare que `PAR(4,2)` não volta para 4, embora 4 seja o par mais próximo: o movimento é só para longe do zero. Nos negativos, "para longe do zero" significa um número menor, como de −3 para −4. As duas funções aceitam um único argumento; não há número de casas.

> [!bizu]
> Pense numa seta saindo do zero: **PAR** e **ÍMPAR** só andam no sentido da seta, até achar o primeiro inteiro da paridade pedida.

## Agregações Condicionais: Funções SOMASE e SOMASES

**SOMASE** soma apenas os valores que atendem a **uma** condição. A sintaxe é `=SOMASE(intervalo; critério; intervalo_de_soma)`:

1. **intervalo**: onde a condição é testada;
2. **critério**: a condição, que pode ser um número, um texto, uma célula ou uma comparação entre aspas, como `">=40"`;
3. **intervalo de soma** (opcional): de onde vêm os valores somados. Se for omitido, soma o próprio intervalo testado.

**SOMASES** aceita **várias** condições e muda a ordem: `=SOMASES(intervalo_de_soma; intervalo1; critério1; intervalo2; critério2; …)`. Só entra na conta a linha que cumpre **todas** as condições.

Considere o quadro de horas extras abaixo, usado nos exemplos.

| Linha | A (posto) | B (turno) | C (horas) |
|---|---|---|---|
| 2 | Cabo | Noite | 12 |
| 3 | Supervisor | Dia | 8 |
| 4 | Cabo | Dia | 6 |
| 5 | Supervisor | Noite | 10 |
| 6 | Cabo | Noite | 4 |

> [!resolvido] Somas com condição
> 1. Horas dos cabos: `=SOMASE(A2:A6;"Cabo";C2:C6)` soma 12 + 6 + 4 = **22**.
> 2. Lançamentos acima de 7 horas: `=SOMASE(C2:C6;">7")`, sem terceiro argumento, soma 12 + 8 + 10 = **30**.
> 3. Cabos no turno da noite: `=SOMASES(C2:C6;A2:A6;"Cabo";B2:B6;"Noite")` soma 12 + 4 = **16**.
> 4. Todos menos cabos: `=SOMASE(A2:A6;"<>Cabo";C2:C6)` soma 8 + 10 = **18**.

Os intervalos de teste e de soma devem ter o mesmo tamanho e começar na mesma linha, para que cada condição se refira ao valor correto. Para buscar o limite escrito em uma célula, una o operador ao endereço: `">"&E1`.

> [!pegadinha]
> No **SOMASE**, o intervalo de soma é o **último** argumento. No **SOMASES**, é o **primeiro**. As alternativas erradas trocam essas posições ou usam um critério de texto sem aspas.

## Mapa da seção

A tabela resume as funções e sua marca principal.

| Grupo | Funções | Marca para a prova |
|---|---|---|
| Agregação | SOMA, MULT, SOMAQUAD | Ignoram texto em intervalos |
| Cálculo | ABS, FATORIAL, RAIZ, POTÊNCIA, MDC, PI, ALEATÓRIO | `FATORIAL(0)` = 1 |
| Resto | MOD | Sinal do divisor |
| Corte e arredondamento | ARRED, TRUNCAR, INT, TETO | INT desce nos negativos |
| Paridade | PAR, ÍMPAR | Afastam do zero |
| Condição | SOMASE, SOMASES | Posição do intervalo de soma |

### Para fixar

- Argumentos são separados por ponto e vírgula, e os parênteses são obrigatórios.
- SOMA e MULT ignoram textos e células vazias de um intervalo.
- SOMAQUAD soma os quadrados, e não eleva a soma ao quadrado.
- MOD devolve o resto da divisão, com o sinal do divisor.
- ARRED com casas negativas arredonda para dezenas, centenas ou milhares.
- TRUNCAR só corta casas; INT vai ao inteiro de baixo, por isso diferem nos negativos.
- PAR e ÍMPAR arredondam sempre para longe do zero.
- TETO leva ao múltiplo indicado, para cima quando os valores são positivos.
- No SOMASE o intervalo de soma vem no fim; no SOMASES, no começo.
