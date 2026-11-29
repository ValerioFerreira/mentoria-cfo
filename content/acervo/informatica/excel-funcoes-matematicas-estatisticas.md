---
id: "informatica/excel-funcoes-matematicas-estatisticas"
titulo: "Excel: funções matemáticas e estatísticas"
objetivo: "Calcular o resultado das funções matemáticas, de soma, de contagem, de média e de extremos mais cobradas no Excel."
materias: ["informatica"]
base: [{"aula": "informatica/a06", "paginas": "88-114"}]
edital: ["geral:7.2", "pcpe:2.2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-68, AGENTE-MATC-71, AGENTE-ESCRITA-03"
fontes: ["Microsoft. Funções do Excel (por categoria) — https://support.microsoft.com/pt-br/office/funções-do-excel-por-categoria-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb — consultado em 2026-11-02", "Microsoft. Função CONTAR.VAZIO — https://support.microsoft.com/pt-br/office/contar-vazio-função-contar-vazio-6a92d772-675c-4bee-b346-24af6bd3ac22 — consultado em 2026-11-24", "Microsoft. Função MODO — https://support.microsoft.com/pt-br/office/modo-função-modo-e45192ce-9122-4980-82ed-4bdc34973120 — consultado em 2026-11-24", "Microsoft. Função CONT.NÚM — https://support.microsoft.com/pt-br/office/cont-núm-função-cont-núm-a59cd7fc-b623-4d93-87a4-d23bf411294c — consultado em 2026-11-24"]
notas: "Repetições: PAR e ÍMPAR aparecem em duas partes da própria seção (reduzi a tabela repetida) e a ordem de precedência também é tema da seção de fórmulas e operadores."
costura: "feita"
origem: [{"trecho": "informatica/a06/s06", "partes": ["Estrutura, Sintaxe e Argumentos das Funções Nativas", "Funções Matemáticas e Trigonométricas Essenciais"]}, {"trecho": "informatica/a06/s07", "partes": "todas"}]
blocos: [{"titulo": "Estrutura, Sintaxe e Argumentos das Funções Nativas", "trecho": "informatica/a06/s06"}, {"titulo": "Funções Matemáticas e Trigonométricas Essenciais", "trecho": "informatica/a06/s06"}, {"titulo": "Constantes Matemáticas, Potenciação e Funções de Arredondamento", "trecho": "informatica/a06/s07"}, {"titulo": "Família da Soma: Simples, Quadrática e Condicional", "trecho": "informatica/a06/s07"}, {"titulo": "Funções Estatísticas de Contagem: Numérica, de Valores e Condicional", "trecho": "informatica/a06/s07"}, {"titulo": "Medidas de Tendência Central: Média, Mediana e Moda", "trecho": "informatica/a06/s07"}, {"titulo": "Funções de Extremos: Mínimo, Máximo, Menor e Maior", "trecho": "informatica/a06/s07"}]
---
Uma função é um cálculo pronto que o Excel oferece pelo nome. Você informa os dados entre parênteses e ela devolve o resultado. Esta seção trata das funções matemáticas, de soma, de contagem, de medidas centrais e de extremos. As provas raramente pedem só o nome da função. Elas mostram uma planilha e perguntam o valor que aparece na célula. Por isso, é preciso saber a ordem dos argumentos, o tratamento de textos e de células vazias e o comportamento com números negativos. Os nomes e separadores seguem o Excel em português do Brasil (Microsoft 365).

> [!objetivos]
> - Montar a sintaxe de uma função, com argumentos, intervalos e funções aninhadas.
> - Calcular o resultado de funções de arredondamento, resto, potência, raiz e módulo.
> - Aplicar `SOMA`, `SOMAQUAD`, `SOMASE` e `SOMASES` na ordem correta dos argumentos.
> - Diferenciar as funções de contagem e as medidas média, mediana e moda.
> - Obter o menor, o maior e o k-ésimo valor de um conjunto.

## Estrutura, Sintaxe e Argumentos das Funções Nativas

Somar cem células uma a uma, com o sinal de mais, é lento e sujeito a erro. A **função** resolve isso: é um cálculo pronto, identificado por um nome, que recebe dados (os **argumentos**, também chamados de parâmetros) e devolve um resultado. Há funções matemáticas, estatísticas, lógicas, de texto, de data e de pesquisa, entre outras categorias.

### Componentes Formais de uma Função

A escrita de uma função segue sempre a mesma ordem:
1. **Sinal de igualdade (`=`)**: é o sinal padrão de início de fórmula. Quem digita a fórmula começando por `+` ou `-` vê o Excel acrescentar o `=`. Sem nenhum desses sinais, a entrada é tratada como texto.
2. **Nome da função**: como `SOMA`, `MÉDIA`, `ARRED` ou `RAIZ`. O aplicativo aceita letras maiúsculas ou minúsculas na digitação, convertendo-as automaticamente para maiúsculas após a confirmação.
3. **Parêntese de abertura**: inicia a lista de argumentos.
4. **Argumentos**: números, textos entre aspas, referências a células ou outras funções.
5. **Parêntese de fechamento**: encerra a função. Se ele faltar, o Excel costuma propor a correção.

O esquema abaixo mostra as partes de uma fórmula com função.

```mermaid Anatomia de uma função no Excel
flowchart LR
    Sinal["="] --> Nome["ARRED"]
    Nome --> Abre["("]
    Abre --> Arg1["Argumento 1:<br>25,786"]
    Arg1 --> Sep[";"]
    Sep --> Arg2["Argumento 2:<br>2"]
    Arg2 --> Fecha[")"]
```

Os argumentos podem ser **constantes**, como em `=RAIZ(81)`, ou **referências**, como em `=RAIZ(A1)`. Quando uma função serve de argumento para outra, há **funções aninhadas**. Em `=RAIZ(RAIZ(81))`, o Excel calcula primeiro a raiz interna (9) e depois a raiz de 9, que é 3. O botão *Inserir Função* (`fx`, ao lado da barra de fórmulas, ou `Shift+F3`) ajuda a escolher a função e a informar os argumentos.

### Separadores de Argumentos e Delimitadores de Intervalo

A diferença entre ponto e vírgula e dois-pontos é um dos pontos mais cobrados:

- **Ponto e Vírgula (`;`)**: Exerce o papel de **separador de argumentos individuais independentes**. Ele instrui a rotina a avaliar valores isolados ou descontinuados. Pode ser lido mentalmente com o sentido aditivo da conjunção "e".
- **Dois-Pontos (`:`)**: Funciona como o **delimitador de intervalo contínuo**. Ele abrange todos os endereços físicos situados entre a primeira célula e a última célula da matriz retangular indicada. Pode ser lido mentalmente como a preposição "até".

> [!exemplo]
> Compare as duas fórmulas sobre a mesma coluna de efetivo:
> - A expressão `=SOMA(A1; A5)` processa apenas o valor alojado na célula `A1` e o valor alojado na célula `A5`. Os registros intermediários (`A2`, `A3` e `A4`) são ignorados.
> - A expressão `=SOMA(A1:A5)` processa o intervalo contínuo completo, somando os números presentes nas células `A1`, `A2`, `A3`, `A4` e `A5`.

### Funções que Não Exigem Parâmetros Internos

Algumas funções não precisam de argumento. Mesmo assim, **os parênteses continuam obrigatórios**. São exemplos `PI()`, `AGORA()`, `HOJE()` e `ALEATÓRIO()`.

Veja duas delas:
1. **Função `HOJE()`**: Consulta o relógio interno do sistema operacional e exibe a data presente na célula, atualizando-se a cada recálculo da planilha.
2. **Função `ALEATÓRIO()`**: devolve um número real sorteado, maior ou igual a 0 e menor que 1. Um novo número surge a cada recálculo da planilha (por exemplo, ao pressionar `F9`).

O esquema a seguir resume as duas funções.

```mermaid Funções sem argumentos e parênteses obrigatórios
flowchart TD
    SemArg["Funções Sem Argumentos"] --> F1["=HOJE()"]
    SemArg --> F2["=ALEATÓRIO()"]
    F1 --> Val1["Retorna a data atual do sistema operacional"]
    F2 --> Val2["Retorna número real aleatório entre 0 e 0,9999..."]
    Val1 --> Nota["Parênteses () vazios são indispensáveis"]
    Val2 --> Nota
```

> [!atencao]
> Digitar `=HOJE`, sem os parênteses, leva ao erro `#NOME?`. O Excel entende a palavra como um nome de intervalo que não existe.

## Funções Matemáticas e Trigonométricas Essenciais

A categoria *Matemática e Trigonométrica* reúne os cálculos numéricos básicos. A tabela abaixo situa essa categoria entre as demais da biblioteca de funções.

| Categoria | Para que serve | Exemplo |
| --- | --- | --- |
| Matemática e trigonométrica | Contas e arredondamentos | `ARRED` |
| Estatística | Contagens, médias e extremos | `CONT.SE` |
| Lógica | Testes e decisões | `SE` |
| Texto | Tratar cadeias de caracteres | `ESQUERDA` |
| Data e hora | Datas e prazos | `HOJE` |
| Pesquisa e referência | Localizar dados | `PROCV` |
| Financeira | Juros e prestações | `PGTO` |

### Função ABS e o Valor Absoluto

`=ABS(número)` devolve o **valor absoluto** (módulo), isto é, o número sem o sinal. Assim, `=ABS(-37)` e `=ABS(37)` devolvem 37, e `=ABS(0)` devolve 0. É útil para medir diferenças sem importar o sentido: se o combustível previsto está em A2 e o gasto em B2, `=ABS(A2-B2)` mostra o tamanho do desvio, para mais ou para menos.

### Função ARRED e as Potências de Dez

A função `ARRED` arredonda um número para a quantidade de dígitos que você indicar. Ela tem dois argumentos obrigatórios:
`=ARRED(número; núm_dígitos)`

O critério de corte segue a convenção matemática clássica:
- Se o primeiro algarismo descartado for **maior ou igual a 5**, o dígito retido imediatamente anterior é **acrescido de uma unidade** (arredondamento para cima).
- Se o primeiro algarismo descartado for **estritamente menor que 5** (de 0 a 4), o dígito retido é **mantido sem alteração** (arredondamento para baixo).

As provas exploram principalmente o segundo argumento (`núm_dígitos`):

1. **Parâmetro Positivo (`núm_dígitos > 0`)**: Calibra a precisão das frações decimais à direita da vírgula.
   - `=ARRED(8,154; 2)` resulta em `8,15` (o algarismo descartado 4 é inferior a 5).
   - `=ARRED(8,155; 2)` resulta em `8,16` (o algarismo descartado 5 força a elevação).
2. **Parâmetro Nulo (`núm_dígitos = 0`)**: Converte o número decimal no inteiro mais próximo, eliminando todas as casas fracionárias.
   - `=ARRED(4,49; 0)` retorna `4`.
   - `=ARRED(4,50; 0)` retorna `5`.
3. **Parâmetro Negativo (`núm_dígitos < 0`)**: Provoca o arredondamento em potências de dez situadas **à esquerda da vírgula**, calibrando dezenas, centenas ou milhares inteiros.
   - Com `-1`: Arredonda para a dezena mais próxima. O número `118` torna-se `120` (pois 8 eleva a dezena). O número `114` vira `110`.
   - Com `-2`: Arredonda para a centena mais próxima. O número `640` converte-se em `600` (40 é inferior a 50). O número `660` vira `700`.
   - Com `-3`: Arredonda para o milhar inteiro mais próximo. O número 7400 vira 7000, e 7650 vira 8000.

| Expressão Digitada na Célula | Valor Base | Parâmetro de Dígitos | Análise da Regra Matemática | Resultado Final no Excel |
|---|---|---|---|---|
| `=ARRED(12,342; 2)` | 12,342 | 2 (Centésimos) | Dígito descartado é 2 (menor que 5) | `12,34` |
| `=ARRED(12,348; 2)` | 12,348 | 2 (Centésimos) | Dígito descartado é 8 (maior que 5) | `12,35` |
| `=ARRED(7,5; 0)` | 7,5 | 0 (Inteiro) | Primeiro decimal é 5 (eleva a unidade) | `8` |
| `=ARRED(173; -1)` | 173 | -1 (Dezena) | Unidade descartada é 3 (abaixo de 5) | `170` |
| `=ARRED(178; -1)` | 178 | -1 (Dezena) | Unidade descartada é 8 (eleva a dezena) | `180` |
| `=ARRED(1450; -3)` | 1450 | -3 (Milhar) | Centena descartada é 4 (abaixo de 5) | `1000` |

Com número negativo, o módulo é arredondado e o sinal se mantém: `=ARRED(-2,5; 0)` devolve -3. Dentro da fórmula, não use ponto como separador de milhar.

> [!bizu]
> Em `ARRED`, o sinal do segundo argumento mostra a direção: **positivo** conta casas à direita da vírgula, **zero** pede um inteiro e **negativo** arredonda à esquerda da vírgula (dezena, centena, milhar).

### Função FATORIAL e Multiplicação Cumulativa

A função `FATORIAL` multiplica todos os inteiros de 1 até o número informado.

A sintaxe é:
`=FATORIAL(número)`

Se o usuário fornecer um valor com casas decimais, o Excel trunca a parcela fracionária antes de processar o cálculo (considerando apenas a parte inteira).

Exemplos de avaliação:
- `=FATORIAL(3)`: Calcula a série `3 * 2 * 1`, resultando no número `6`.
- `=FATORIAL(4)`: Calcula a série `4 * 3 * 2 * 1`, totalizando `24`.
- `=FATORIAL(5)`: Calcula `5 * 4 * 3 * 2 * 1`, resultando em `120`.
- `=FATORIAL(0)`: Por definição matemática fundamental, o fatorial de zero equivale a `1`.

> [!atencao]
> Número negativo em `FATORIAL` gera o erro `#NÚM!`, pois não existe fatorial de número negativo.

### Função RAIZ e o Tratamento de Números Negativos

A função `RAIZ` devolve a raiz quadrada positiva de um número:
`=RAIZ(número)`

Casos de cálculo regular:
- `=RAIZ(25)` resulta no algarismo `5`.
- `=RAIZ(81)` resulta no algarismo `9`.
- `=RAIZ(144)` resulta no algarismo `12`.
- `=RAIZ(0)` resulta no valor `0`.

Com número negativo, o resultado é o erro `#NÚM!`, pois não há raiz quadrada real de número negativo.

O esquema abaixo mostra o efeito do sinal do argumento.

```mermaid Função RAIZ conforme o sinal do número
flowchart TD
    Entrada["Argumento da Função RAIZ"] --> Positivo["Valor Positivo ou Zero:<br>=RAIZ(64)"]
    Entrada --> Negativo["Valor Negativo:<br>=RAIZ(-64)"]
    Positivo --> R1["Cálculo Correto:<br>Retorna 8"]
    Negativo --> R2["Erro Matemático:<br>Retorna #NÚM!"]
    Negativo --> Solucao["Tratamento com Função ABS:<br>=RAIZ(ABS(-64)) -> Retorna 8"]
```

Quando a célula pode conter um valor negativo e interessa só o módulo, aninhe as funções: se A1 vale -49, `=RAIZ(ABS(A1))` calcula a raiz de 49 e devolve 7.

### Funções ÍMPAR e PAR no Afastamento do Marco Zero

Duas funções arredondam sempre para um número par ou ímpar:
- `=ÍMPAR(número)`: Arredonda o valor para cima, em direção ao número inteiro ímpar mais próximo.
- `=PAR(número)`: Arredonda o valor para cima, em direção ao número inteiro par mais próximo.

Aqui, "para cima" significa **para longe do zero**. Por isso, o número positivo cresce e o negativo fica ainda mais negativo. Com zero, `=PAR(0)` devolve 0 e `=ÍMPAR(0)` devolve 1.

1. **Valores Positivos**: O número é deslocado rumo a uma grandeza positiva maior.
   - `=ÍMPAR(2)` resulta em `3`.
   - `=ÍMPAR(2,1)` afasta-se de zero e resulta em `3`.
   - `=ÍMPAR(3)` já é ímpar e permanece `3`.
   - `=PAR(3)` resulta em `4`.
   - `=PAR(3,2)` resulta em `4`.
2. **Valores Negativos**: O número é deslocado rumo a uma grandeza negativa ainda menor (mais distante do zero na reta numérica).
   - `=ÍMPAR(-2)` afasta-se do marco zero rumo ao infinito negativo, resultando em `-3`.
   - `=ÍMPAR(-2,1)` resulta em `-3`.
   - `=PAR(-3)` afasta-se do marco zero, resultando em `-4`.
   - `=PAR(-3,2)` resulta em `-4`.

| Expressão no Excel | Valor de Entrada | Condição Original | Direção de Deslocamento | Resultado Apurado |
|---|---|---|---|---|
| `=ÍMPAR(4)` | 4 | Par positivo | Afasta de zero | `5` |
| `=ÍMPAR(5)` | 5 | Ímpar positivo | Já é ímpar | `5` |
| `=ÍMPAR(5,2)` | 5,2 | Fracionário positivo | Próximo ímpar afastado de zero | `7` |
| `=ÍMPAR(-4)` | -4 | Par negativo | Afasta de zero rumo ao negativo | `-5` |
| `=ÍMPAR(-5)` | -5 | Ímpar negativo | Já é ímpar | `-5` |
| `=PAR(5)` | 5 | Ímpar positivo | Afasta de zero | `6` |
| `=PAR(-5)` | -5 | Ímpar negativo | Afasta de zero rumo ao negativo | `-6` |

> [!pegadinha]
> `=ÍMPAR(-2)` não devolve -1, embora -1 seja maior que -2. O Excel afasta o número do zero: -2 vira -3, e -4 vira -5.

### Função MOD e a Regra do Sinal do Divisor

A função `MOD` devolve o **resto da divisão** de um número por outro. Tem dois argumentos obrigatórios:
`=MOD(dividendo; divisor)`

Com inteiros positivos, vale a conta de divisão da escola:
- `=MOD(10; 3)`: Como 10 dividido por 3 resulta em quociente 3 com sobra de 1 unidade, o resultado é `1`.
- `=MOD(17; 5)`: Como 17 equivale a `5 * 3 + 2`, a rotina devolve `2`.
- `=MOD(20; 4)`: Sendo uma divisão exata sem resíduos, a função retorna `0`.

Com sinais opostos, o Excel segue esta relação:
`MOD(n; d) = n - d * INT(n / d)`

Dela vem a regra prática: **o resultado de `MOD` tem o sinal do divisor** (o segundo argumento), a menos que seja zero.

O esquema resume a regra do sinal.

```mermaid Regra de sinal da função MOD
flowchart TD
    ModExp["Função =MOD(dividendo; divisor)"] --> PosDiv["Divisor Positivo (+d)"]
    ModExp --> NegDiv["Divisor Negativo (-d)"]
    PosDiv --> RPos["Resultado será POSITIVO (+) ou zero"]
    NegDiv --> RNeg["Resultado será NEGATIVO (-) ou zero"]
```

> [!exemplo]
> Observe o comportamento com sinais opostos:
> - Expressão `=MOD(10; -3)`: O divisor é `-3` (negativo). O quociente real `10 / -3 = -3,333...` tem como parte inteira arredondada para baixo (`INT`) o valor `-4`. Aplicando a fórmula: `10 - (-3 * -4) = 10 - 12 = -2`. O resultado é `-2`. Note que o sinal do resultado seguiu o sinal do divisor `-3`.
> - Expressão `=MOD(-10; 3)`: O divisor é `3` (positivo). O quociente `-10 / 3 = -3,333...` gera `INT = -4`. Aplicando a fórmula: `-10 - (3 * -4) = -10 + 12 = 2`. O resultado é `2` (positivo).

Já `=MOD(número; 0)` devolve o erro `#DIV/0!`, pois não se divide por zero.

### Função MULT e o Produto em Lote

A função `MULT` multiplica entre si todos os números informados ou contidos nos intervalos:
`=MULT(núm1; [núm2]; ...)`

Ela equivale a repetir o operador asterisco (`*`) e é mais prática em intervalos longos.

Compare:
- Digitação manual: `=A1 * A2 * A3 * A4 * A5`
- Digitação por função: `=MULT(A1:A5)`

Dentro de um intervalo, `MULT` ignora células vazias e textos. Já na conta com asterisco, uma célula vazia vale zero (e zera o produto) e uma célula com texto não numérico gera `#VALOR!`.

## Constantes Matemáticas, Potenciação e Funções de Arredondamento

Este grupo reúne a constante pi, a potenciação e as duas funções que cortam casas decimais.

A função `PI()` devolve o número pi com 15 dígitos significativos (`3,14159265358979`) e não aceita argumento. `=PI()*10` multiplica a constante por dez. Se alguém digitar `=PI(2)`, o Excel recusa a fórmula e avisa que há argumentos demais.

A função `POTÊNCIA(base; expoente)` eleva a base numérica ao expoente indicado, funcionando de maneira perfeitamente equivalente ao operador circunflexo (`^`). Dessa forma, a fórmula `=POTÊNCIA(3; 4)` produz exatamente o mesmo resultado que `=3^4`, cujo valor numérico é 81. Essa função aceita expoentes fracionários para o cálculo de raízes: a expressão `=POTÊNCIA(16; 1/2)` extrai a raiz quadrada de 16, resultando em 4.

A tabela abaixo compara as funções deste grupo.

| Função | Sintaxe | Exemplo | Resultado | O que faz |
| --- | --- | --- | --- | --- |
| `PI` | `=PI()` | `=PI()*2` | 6,28318... | Constante pi, sem argumento |
| `POTÊNCIA` | `=POTÊNCIA(base; exp)` | `=POTÊNCIA(2; 5)` | 32 | Eleva a base ao expoente |
| `TRUNCAR` | `=TRUNCAR(n; [casas])` | `=TRUNCAR(4,656; 2)` | 4,65 | Corta casas sem arredondar |
| `INT` | `=INT(n)` | `=INT(8,9)` | 8 | Arredonda para o inteiro abaixo |

`PAR` e `ÍMPAR` também aparecem em contas compostas. Em `=PAR(35)/2`, o Excel calcula primeiro `PAR(35)`, que é 36, e depois divide por 2, obtendo 18.

As funções `TRUNCAR` e `INT` produzem frequente confusão entre candidatos desatentos. A função `TRUNCAR(número; [número_dígitos])` simplesmente elimina os dígitos decimais excedentes sem avaliar se o próximo dígito é maior ou menor que cinco. Se o segundo argumento for omitido, ela elimina todas as casas decimais, preservando estritamente a parte inteira original. Por sua vez, a função `INT(número)` arredonda o valor estritamente para baixo, buscando o inteiro menor ou igual ao número testado.

> [!pegadinha]
> A divergência crítica entre `TRUNCAR` e `INT` manifesta-se nos números negativos. Enquanto para positivos ambos coincidem (`=TRUNCAR(8,9)` dá 8 e `=INT(8,9)` dá 8), nos números negativos o comportamento é diferente: `=TRUNCAR(-3,55)` resulta em -3, pois apenas descarta os decimais. Já `=INT(-3,55)` resulta em -4, pois -4 é o número inteiro imediatamente inferior a -3,55. Arredondar para baixo nos números negativos afasta o valor do zero.

> [!exemplo]
> Aplicação combinada de operadores: considere que a célula A1 armazene o valor 2 e a célula A2 armazene o valor 3. A fórmula `=POTÊNCIA(A1; A2) + TRUNCAR(7,89)` calcula inicialmente `POTÊNCIA(2; 3)`, que resulta em 8. Em seguida, processa `TRUNCAR(7,89)`, que resulta em 7. A soma final resulta no número 15.

> [!bizu]
> Dentro de uma fórmula, vale a precedência: parênteses; operadores de referência (`:`, espaço, `;`); sinal de negativo; `%`; `^`; `*` e `/`; `+` e `-`; `&`; comparações (`=`, `<`, `>`, `<=`, `>=`, `<>`). A função é calculada antes de entrar na conta.

## Família da Soma: Simples, Quadrática e Condicional

Somar é a operação mais comum em planilhas. O Excel vai da soma direta até a soma com várias condições ao mesmo tempo.

A função `SOMA(núm1; [núm2]; ...)` aceita números literais, referências isoladas de células e blocos contínuos de intervalos. A sintaxe `=SOMA(B1; B2; B3)` é funcionalmente idêntica a `=SOMA(B1:B3)`. Quando se deseja referenciar estruturas inteiras, o Excel adota notações específicas: `=SOMA(A:C)` totaliza todos os valores contidos nas três colunas completas (A, B e C); `=SOMA(1:3)` totaliza os valores de todas as células das linhas 1, 2 e 3; e `=SOMA(A1:C1)` totaliza só as três células da primeira linha. O atalho `Alt` + `=` insere a AutoSoma.

Textos e valores lógicos que estão **em células** referenciadas são ignorados por `SOMA`. Já um número escrito como texto **direto na fórmula** é convertido: `=SOMA("3"; 2)` devolve 5.

A função `SOMAQUAD(núm1; [núm2]; ...)` calcula inicialmente o quadrado de cada argumento individual e, na sequência, realiza a soma desses quadrados intermediários. Dessa forma, a fórmula `=SOMAQUAD(5; 6)` executa o cálculo aritmético `(5^2) + (6^2) = 25 + 36`, devolvendo o valor consolidado 61.

O esquema abaixo compara as funções de soma.

```mermaid Família das funções de soma
flowchart TD
    SomaGen["Soma no Microsoft Excel"] --> S1["SOMA: Totalização direta de intervalos (A1:B10)"]
    SomaGen --> S2["SOMAQUAD: Soma dos quadrados individuais (a² + b²)"]
    SomaGen --> S3["SOMASE: Soma com 1 critério (intervalo; critério; [soma])"]
    SomaGen --> S4["SOMASES: Soma com múltiplos critérios (soma; int1; crit1; ...)"]
```

Para somar só o que atende a uma condição, usam-se `SOMASE` e `SOMASES`. A posição dos argumentos muda de uma para outra.

A função `SOMASE(intervalo; critérios; [intervalo_soma])` avalia exatamente uma condição. O primeiro argumento delimita o intervalo que será submetido ao teste do critério; o segundo argumento estabelece o teste lógico desejado; e o terceiro argumento, opcional, define as células cujos valores serão somados. Quando o terceiro argumento é omitido, o Excel soma diretamente os valores do próprio intervalo testado no primeiro argumento.

A função `SOMASES(intervalo_soma; intervalo_critérios1; critérios1; [intervalo_critérios2; critérios2]; ...)` permite aplicar dois ou mais critérios simultâneos sob a lógica booleana restritiva E (*AND*). Para que uma célula seja somada no total final, ela precisa atender concomitantemente a todas as condições estabelecidas nos pares subsequentes.

| Característica | Função `SOMASE` | Função `SOMASES` |
| :--- | :--- | :--- |
| Quantidade de critérios | Avalia rigorosamente **um** critério | Avalia **dois ou mais** critérios concomitantes |
| Posição do intervalo de soma | Declarado por **último** (terceiro argumento) | Declarado em **primeiro** lugar (obrigatório) |
| Obrigatoriedade da soma | Intervalo de soma é **opcional** | Intervalo de soma é **obrigatório** |
| Operador lógico implícito | Condição unitária | Operador booleano **E** (*AND*) entre os pares |

> [!atencao]
> Inversão posicional dos argumentos: no `SOMASE`, o intervalo com os números que serão somados localiza-se na última posição: `=SOMASE(A2:A10; "Oeste"; B2:B10)`. No `SOMASES`, o intervalo somado é obrigatoriamente antecipado para a primeiríssima posição da fórmula: `=SOMASES(B2:B10; A2:A10; "Oeste"; C2:C10; ">1000")`. Inverter essas ordens produz erro de sintaxe ou distorção completa dos resultados.

> [!exemplo]
> Mecânica do somatório condicional unitário: imagine uma planilha onde a coluna A liste os postos de funcionários ("Posto Norte", "Posto Sul") e a coluna B informe o quantitativo de ocorrências atendidas. Para somar as ocorrências apenas do "Posto Sul", utiliza-se `=SOMASE(A2:A9; "Posto Sul"; B2:B9)`. Caso se queira somar diretamente os valores da coluna B que superem 15 atendimentos, dispensa-se o terceiro argumento: `=SOMASE(B2:B9; ">15")`.

> [!bizu]
> Ache primeiro o que será somado e depois conte as condições: uma permite `SOMASE`; duas ou mais pedem `SOMASES`. Critérios de texto ou com sinal de comparação vão entre aspas.

> [!pegadinha]
> Intervalo único no `SOMASE`: quando a fórmula traz apenas `=SOMASE(B2:C5; "<7")`, sem o terceiro argumento, ela soma unicamente os números contidos no próprio retângulo de B2 até C5 que sejam estritamente menores que 7. Não falta argumento obrigatório.

## Funções Estatísticas de Contagem: Numérica, de Valores e Condicional

Muitas vezes interessa saber quantos registros existem, e não quanto somam. Para isso há as funções de contagem, quase todas iniciadas por `CONT`.

A função `CONT.NÚM(valor1; [valor2]; ...)` contabiliza exclusivamente as células que contêm valores numéricos válidos. Datas e horas são guardadas como números, por isso entram na contagem. Em células referenciadas, textos, valores lógicos (`VERDADEIRO`, `FALSO`) e erros são ignorados. Há uma diferença quando o valor é digitado direto na fórmula: `=CONT.NÚM(7; VERDADEIRO; "2")` devolve 3.

A função `CONT.VALORES(valor1; [valor2]; ...)` contabiliza qualquer célula que não esteja vazia. Ela computa números, datas, horários, cadeias de texto, códigos de erro e valores lógicos. Uma célula com um simples espaço, ou com fórmula que devolve texto vazio (`""`), também entra na contagem. A função `CONTAR.VAZIO(intervalo)` conta as células em branco. Atenção: ela **também conta** as células cuja fórmula devolve `""`. Zeros não são considerados vazios.

O esquema abaixo ajuda a escolher a função.

```mermaid Escolha da função de contagem
flowchart LR
    Cont["Contagem no Excel"] --> CN["CONT.NÚM: Apenas números e datas"]
    Cont --> CV["CONT.VALORES: Qualquer célula não vazia"]
    Cont --> CZ["CONTAR.VAZIO: Células sem preenchimento"]
    Cont --> CS["CONT.SE: 1 critério (int; critério)"]
    Cont --> CSS["CONT.SES: Múltiplos critérios simultâneos"]
```

A função `CONT.SE(intervalo; critérios)` conta a quantidade de células dentro de um intervalo delimitado que cumprem uma condição específica. Os critérios de texto ou que envolvam operadores relacionais matemáticos devem figurar obrigatoriamente delimitados entre aspas duplas, tais como `">50"`, `"<0"` ou `"Aprovado"`.

A função `CONT.SES(intervalo_critérios1; critérios1; [intervalo_critérios2; critérios2]; ...)` estende o poder analítico da contagem condicional, permitindo fixar múltiplos pares de intervalos e critérios associados. Todos os critérios devem ser satisfeitos simultaneamente na mesma posição relativa de linha para que a ocorrência seja incrementada no contador.

| Função | O que contabiliza | O que ignora | Exemplo Típico |
| :--- | :--- | :--- | :--- |
| `CONT.NÚM` | Números inteiros, decimais, datas e horas | Textos, células vazias e códigos de erro | `=CONT.NÚM(A1:A10)` |
| `CONT.VALORES` | Toda célula não vazia (inclui `""`) | Células sem conteúdo | `=CONT.VALORES(A1:A10)` |
| `CONTAR.VAZIO` | Células em branco e fórmulas que devolvem `""` | Números (inclusive zero), textos e erros | `=CONTAR.VAZIO(A1:A10)` |
| `CONT.SE` | Células que atendem a um critério determinado | Células fora do critério estipulado | `=CONT.SE(B2:B20; ">=18")` |
| `CONT.SES` | Células que cumprem múltiplos critérios sob E | Células que falham em ao menos um teste | `=CONT.SES(A1:A10; "Sim"; B1:B10; ">5")` |

> [!bizu]
> Não confunda `CONT.SE` com `SOMASE`. `CONT.SE` responde **quantas** células atendem ao teste e tem dois argumentos. `SOMASE` responde **quanto** somam os valores ligados a elas e tem até três.

> [!exemplo]
> Auditoria de relatórios de plantão: considere uma coluna de controle de viaturas operacionais. Os dias com saída de viatura registram o número de chamados atendidos (números), enquanto os dias sem operação trazem a anotação textual "Sem escala". Para quantificar os dias em que houve viatura em campo, utiliza-se `=CONT.NÚM(C2:C31)`. Caso se utilizasse `=CONT.VALORES(C2:C31)`, os dias com a anotação "Sem escala" seriam indevidamente computados.

> [!atencao]
> Delimitação de critérios no `CONT.SES`: todos os intervalos declarados em `=CONT.SES(A2:A10; "Sul"; B2:B10; ">10")` devem possuir rigorosamente a mesma quantidade de linhas e colunas. Se o primeiro intervalo abranger 9 linhas (A2:A10) e o segundo tentar abranger 10 linhas (B2:B11), o Excel retorna erro imediato de dimensão `#VALOR!`.

## Medidas de Tendência Central: Média, Mediana e Moda

As medidas de tendência central resumem um conjunto em um único valor. As provas exploram o que cada função faz com textos, células vazias e zeros.

A função `MÉDIA(núm1; [núm2]; ...)` calcula a média aritmética simples, somando todos os valores numéricos presentes nos argumentos e dividindo o total apurado pela quantidade exata de números somados. Células com texto e células vazias ficam fora da soma e da contagem. **Zero é número** e entra nas duas. A função `MÉDIAA(valor1; [valor2]; ...)` considera também textos e valores lógicos das células: texto vale 0, `VERDADEIRO` vale 1 e `FALSO` vale 0, e cada um aumenta o divisor.

A função `MED(núm1; [núm2]; ...)` determina a mediana, isto é, o valor central que divide uma amostra ordenada em duas partes perfeitamente iguais. Ao processar a função, o Excel classifica internamente os números em ordem crescente:
1. Se a quantidade de elementos numéricos for ímpar, a mediana será exatamente o elemento posicionado no centro físico da distribuição.
2. Se a quantidade de elementos numéricos for par, a mediana corresponderá à média aritmética dos dois valores numéricos centrais.

Por exemplo, na amostra ímpar `{7; 2; 0; 1; 9}`, a ordenação gera `{0; 1; 2; 7; 9}`, resultando em `MED = 2`. Na amostra par `{6; 2; 1; 9}`, a ordenação gera `{1; 2; 6; 9}`, resultando na média dos dois termos centrais: `(2 + 6)/2 = 4`.

A função `MODO(núm1; [núm2]; ...)` devolve a **moda**, o valor que mais se repete. Ela continua disponível por compatibilidade. As versões atuais oferecem `MODO.ÚNICO`, que devolve uma moda, e `MODO.MULT`, que devolve uma lista com várias modas empatadas. Se nenhum número se repetir, o resultado é o erro `#N/D`.

A tabela compara as medidas centrais e destaca o nome parecido de `MOD`.

| Medida Estatística | Função Excel | Lógica de Processamento | Comportamento com Texto |
| :--- | :--- | :--- | :--- |
| Média Aritmética | `MÉDIA` | Soma dividida pela contagem de números | Ignora células textuais e vazias |
| Média Abrangente | `MÉDIAA` | Inclui texto (0) e lógicos (V=1, F=0) | Computa texto no denominador com valor 0 |
| Mediana | `MED` | Valor central após ordenação crescente | Ignora células textuais e vazias |
| Moda Amostral | `MODO` / `MODO.ÚNICO` | Valor com maior repetição no conjunto | Requer ao menos uma repetição (`#N/D`) |
| Resto da Divisão | `MOD` | Operação matemática: resto inteiro | Não é função estatística de moda |

> [!pegadinha]
> Homonímia perigosa: não confunda a função estatística `MODO` com a função matemática `MOD(número; divisor)`. A função `MOD` não calcula a moda de um grupo numérico; ela calcula o resto da divisão inteira entre dois números. Por exemplo, a fórmula `=MOD(31; 9)` resulta no valor 4, pois 31 dividido por 9 resulta em quociente 3 com resto 4 (`31 = 3 * 9 + 4`).

Veja uma média usada dentro de outra conta: considere as células com os seguintes valores: A1=2, A2=5, B1=3 e B2=-2. A expressão `=MÉDIA(A1:B2)^A1` resolve primeiro a média aritmética do bloco de quatro células: `(2 + 5 + 3 - 2) / 4 = 8 / 4 = 2`. Na sequência, aplica a potenciação com base 2 elevada ao expoente contido em A1 (2), resultando em `2^2 = 4`.

> [!bizu]
> Comparativo `MÉDIA` versus `MÉDIAA`: se uma coluna possui os números 10 e 20, uma célula com o texto "Ausente" e uma célula vazia, `=MÉDIA` calcula `(10 + 20) / 2 = 15`. Já `=MÉDIAA` computa o texto como zero, calculando `(10 + 20 + 0) / 3 = 10`. Células verdadeiramente em branco permanecem ignoradas em ambas.

## Funções de Extremos: Mínimo, Máximo, Menor e Maior

Este grupo localiza o menor e o maior valor de um conjunto, ou o valor que ocupa certa posição.

As funções `MÍNIMO(núm1; [núm2]; ...)` e `MÁXIMO(núm1; [núm2]; ...)` localizam, respectivamente, o menor e o maior valor numérico absoluto presente no conjunto de argumentos informado. Essas funções aceitam intervalos inteiros bem como números literais avulsos inseridos diretamente nos argumentos. Por exemplo, a fórmula `=MÁXIMO(A1:E4; 100)` varre toda a matriz bidimensional de A1 até E4 e compara o maior elemento encontrado contra a constante numérica 100, retornando o maior entre todos eles.

As funções `MENOR(matriz; k)` e `MAIOR(matriz; k)` fornecem valores extremos relativos condicionados ao argumento de ordem posicional `k`. O argumento `k` indica a posição hierárquica ordinal desejada a partir do extremo:
- `=MAIOR(intervalo; 1)` localiza o primeiro maior valor (equivalente a `MÁXIMO`).
- `=MAIOR(intervalo; 2)` localiza o segundo maior valor do conjunto.
- `=MENOR(intervalo; 1)` localiza o primeiro menor valor (equivalente a `MÍNIMO`).
- `=MENOR(intervalo; 3)` localiza o terceiro menor valor do conjunto.

O esquema separa os dois tipos de função.

```mermaid Funções de extremos no Excel
flowchart TD
    Extr["Valores Extremos no Excel"] --> Abs["Extremos Absolutos"]
    Extr --> Rel["Extremos Relativos (Parametrizados)"]
    
    Abs --> Max["MÁXIMO(intervalo): Maior valor absoluto"]
    Abs --> Min["MÍNIMO(intervalo): Menor valor absoluto"]
    
    Rel --> Mai["MAIOR(matriz; k): k-ésimo maior elemento"]
    Rel --> Men["MENOR(matriz; k): k-ésimo menor elemento"]
```

A sintaxe de `MAIOR` e `MENOR` exige estritamente dois argumentos separados por ponto e vírgula. O primeiro argumento define o intervalo ou matriz de dados; o segundo argumento define o número inteiro correspondente ao índice ordinal `k`. Sem o `k`, o Excel não aceita a fórmula. A ordem não pode ser invertida: em `=MAIOR(2; A1:A10)`, o 2 seria lido como o conjunto de dados, e o resultado não seria o desejado. Se `k` for menor ou igual a zero, ou maior que a quantidade de números, o resultado é `#NÚM!`.

| Função | Quantidade de Argumentos | Exigência do Argumento `k` | Equivalência Notável | Exemplo Prático |
| :--- | :--- | :--- | :--- | :--- |
| `MÍNIMO` | De 1 a 255 argumentos | Não utiliza argumento posicional | Equivalente a `=MENOR(int; 1)` | `=MÍNIMO(C5:E5)` |
| `MÁXIMO` | De 1 a 255 argumentos | Não utiliza argumento posicional | Equivalente a `=MAIOR(int; 1)` | `=MÁXIMO(C5:E5)` |
| `MENOR` | Estritamente 2 argumentos | **Obrigatório** como segundo argumento | Com k=1 reproduz o `MÍNIMO` | `=MENOR(A1:A10; 2)` |
| `MAIOR` | Estritamente 2 argumentos | **Obrigatório** como segundo argumento | Com k=1 reproduz o `MÁXIMO` | `=MAIOR(A1:A10; 3)` |

> [!bizu]
> Para resolver `MAIOR` e `MENOR`, quando houver um conjunto disperso como `{14; 29; 5; 42; 18; 29}`, organize os valores em ordem crescente: `{5; 14; 18; 29; 29; 42}`. Se a questão pedir `=MAIOR(intervalo; 2)`, conte as posições a partir do final (o maior é 42, o segundo maior é 29). Se pedir `=MENOR(intervalo; 3)`, conte a partir do início (1º é 5, 2º é 14, 3º é 18). Valores repetidos ocupam posições ordinais consecutivas normais.

No Excel em português, a vírgula é o separador **decimal**. Os argumentos são separados por ponto e vírgula, e o intervalo é indicado por dois-pontos.

Em lista desordenada, o mesmo raciocínio vale: no conjunto `{4; 9; 1; 7; 3}`, a fórmula `=MAIOR(A1:A5; 2)` busca o segundo maior número, retornando o valor 7. Já a fórmula `=MENOR(A1:A5; 3)` localiza o terceiro menor valor da distribuição ordenada `{1; 3; 4; 7; 9}`, devolvendo o valor 4.

## Mapa da seção

O esquema abaixo ajuda a escolher a função pelo objetivo do cálculo.

```mermaid Escolha da função matemática ou estatística
flowchart LR
    Q{"O que calcular?"} --> S["Somar"]
    Q --> C["Contar"]
    Q --> M["Valor central"]
    Q --> E["Extremos"]
    S --> S1["SOMA, SOMASE, SOMASES"]
    C --> C1["CONT.NÚM, CONT.VALORES, CONT.SE"]
    M --> M1["MÉDIA, MED, MODO"]
    E --> E1["MÍNIMO, MÁXIMO, MENOR, MAIOR"]
```

A tabela reúne as funções numéricas e o resultado típico de cada uma.

| Função | Faz | Exemplo e resultado |
| --- | --- | --- |
| `ABS` | Tira o sinal | `=ABS(-9)` dá 9 |
| `ARRED` | Arredonda | `=ARRED(178; -1)` dá 180 |
| `INT` | Inteiro abaixo | `=INT(-3,55)` dá -4 |
| `TRUNCAR` | Corta casas | `=TRUNCAR(-3,55)` dá -3 |
| `PAR` e `ÍMPAR` | Afastam do zero | `=PAR(-3)` dá -4 |
| `MOD` | Resto | `=MOD(10; -3)` dá -2 |
| `FATORIAL` | Produto de 1 a n | `=FATORIAL(4)` dá 24 |
| `RAIZ` | Raiz quadrada | `=RAIZ(81)` dá 9 |
| `POTÊNCIA` | Potência | `=POTÊNCIA(3; 4)` dá 81 |
| `SOMAQUAD` | Soma dos quadrados | `=SOMAQUAD(5; 6)` dá 61 |

### Para fixar

- Ponto e vírgula separa argumentos; dois-pontos indica intervalo contínuo.
- Função sem argumento, como `HOJE()` ou `PI()`, exige os parênteses.
- `ARRED` com segundo argumento negativo arredonda à esquerda da vírgula.
- Nos negativos, `INT` vai para o inteiro abaixo e `TRUNCAR` apenas corta as casas.
- O resultado de `MOD` acompanha o sinal do divisor.
- `SOMASE` põe o intervalo de soma por último e opcional; `SOMASES` o põe primeiro e obrigatório.
- `CONT.NÚM` conta números e datas; `CONT.VALORES` conta toda célula não vazia.
- `MÉDIA` ignora texto e vazias, mas inclui zeros; `MÉDIAA` trata texto como zero.
- `MED` usa o valor central da lista ordenada; `MODO` sem repetição devolve `#N/D`.
- `MAIOR` e `MENOR` exigem o argumento `k`; com `k` igual a 1, repetem `MÁXIMO` e `MÍNIMO`.
