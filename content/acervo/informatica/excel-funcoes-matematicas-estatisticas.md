---
id: "informatica/excel-funcoes-matematicas-estatisticas"
titulo: "Excel: funções matemáticas e estatísticas"
objetivo: ""
materias: ["informatica"]
base: [{"aula": "informatica/a06", "paginas": "88-114"}]
edital: ["geral:7.2", "pcpe:2.2"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-68, AGENTE-MATC-71"
fontes: ["content/summaries/informatica/a06.json", "Microsoft. Funções do Excel (por categoria) — https://support.microsoft.com/pt-br/office/funções-do-excel-por-categoria-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb — consultado em 2026-11-02"]
notas: ""
costura: "pendente"
origem: [{"trecho": "informatica/a06/s06", "partes": ["Estrutura, Sintaxe e Argumentos das Funções Nativas", "Funções Matemáticas e Trigonométricas Essenciais"]}, {"trecho": "informatica/a06/s07", "partes": "todas"}]
blocos: [{"titulo": "Estrutura, Sintaxe e Argumentos das Funções Nativas", "trecho": "informatica/a06/s06"}, {"titulo": "Funções Matemáticas e Trigonométricas Essenciais", "trecho": "informatica/a06/s06"}, {"titulo": "Constantes Matemáticas, Potenciação e Funções de Arredondamento", "trecho": "informatica/a06/s07"}, {"titulo": "Família da Soma: Simples, Quadrática e Condicional", "trecho": "informatica/a06/s07"}, {"titulo": "Funções Estatísticas de Contagem: Numérica, de Valores e Condicional", "trecho": "informatica/a06/s07"}, {"titulo": "Medidas de Tendência Central: Média, Mediana e Moda", "trecho": "informatica/a06/s07"}, {"titulo": "Funções de Extremos: Mínimo, Máximo, Menor e Maior", "trecho": "informatica/a06/s07"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## Estrutura, Sintaxe e Argumentos das Funções Nativas

Enquanto uma fórmula aritmética manual pode tornar-se extensa e complexa, as funções nativas do Excel atuam como blocos padronizados de produtividade. Uma função representa uma rotina algorítmica embutida no código-fonte do programa, projetada para executar operações lógicas, matemáticas, estatísticas ou de texto mediante o fornecimento de parâmetros.

### Componentes Formais de uma Função

A invocação regular de qualquer função nativa obedece a uma ordem gramatical estrita:
1. **Sinal de Inicialização**: A digitação começa sempre pelo sinal de igualdade (`=`). Sem esse caractere, o programa trata a entrada como texto alfanumérico.
2. **Nome Canônico**: Vocábulo padronizado que identifica a rotina (como `SOMA`, `MEDIA`, `ARRED`, `RAIZ`). O aplicativo aceita letras maiúsculas ou minúsculas na digitação, convertendo-as automaticamente para maiúsculas após a confirmação.
3. **Parêntese de Abertura**: Delimita o início do bloco de parâmetros recebidos pela função.
4. **Lista de Argumentos**: Valores numéricos, textos, coordenadas de células ou expressões aninhadas que alimentam o cálculo.
5. **Parêntese de Fechamento**: Encerra a declaração formal da função. A ausência do parêntese final gera mensagens de correção automática pelo Excel.

```mermaid Anatomia funcional de uma rotina no Excel
flowchart LR
    Sinal["="] --> Nome["ARRED"]
    Nome --> Abre["("]
    Abre --> Arg1["Argumento 1:<br>25,786"]
    Arg1 --> Sep[";"]
    Sep --> Arg2["Argumento 2:<br>2"]
    Arg2 --> Fecha[")"]
```

### Separadores de Argumentos e Delimitadores de Intervalo

Um dos aspectos mais cobrados em avaliações de informática para carreiras públicas é a distinção funcional entre a pontuação de ponto e vírgula e a pontuação de dois-pontos:

- **Ponto e Vírgula (`;`)**: Exerce o papel de **separador de argumentos individuais independentes**. Ele instrui a rotina a avaliar valores isolados ou descontinuados. Pode ser lido mentalmente com o sentido aditivo da conjunção "e".
- **Dois-Pontos (`:`)**: Funciona como o **delimitador de intervalo contínuo**. Ele abrange todos os endereços físicos situados entre a primeira célula e a última célula da matriz retangular indicada. Pode ser lido mentalmente como a preposição "até".

> [!exemplo]
> Compare a execução das duas expressões na mesma tabela de efetivo:
> - A expressão `=SOMA(A1; A5)` processa apenas o valor alojado na célula `A1` e o valor alojado na célula `A5`. Os registros intermediários (`A2`, `A3` e `A4`) são ignorados.
> - A expressão `=SOMA(A1:A5)` processa o intervalo contínuo completo, somando os números presentes nas células `A1`, `A2`, `A3`, `A4` e `A5`.

### Funções que Não Exigem Parâmetros Internos

Embora a imensa maioria das funções demande o fornecimento de referências ou valores numéricos, o Excel dispõe de rotinas automatizadas que não requerem argumentos para operar. Nesses casos especiais, **a presença dos parênteses abertos e fechados continua sendo obrigatória**.

Duas rotinas destacam-se nesse padrão:
1. **Função `HOJE()`**: Consulta o relógio interno do sistema operacional e exibe a data presente na célula, atualizando-se a cada recálculo da planilha.
2. **Função `ALEATÓRIO()`**: Retorna um número fracionário randômico distribuído uniformemente no intervalo real maior ou igual a 0 e estritamente menor que 1.

```mermaid Rotinas sem parâmetros e obrigatoriedade de parênteses
flowchart TD
    SemArg["Funções Sem Argumentos"] --> F1["=HOJE()"]
    SemArg --> F2["=ALEATÓRIO()"]
    F1 --> Val1["Retorna a data atual do sistema operacional"]
    F2 --> Val2["Retorna número real aleatório entre 0 e 0,9999..."]
    Val1 --> Nota["Parênteses () vazios são indispensáveis"]
    Val2 --> Nota
```

> [!atencao]
> Digitar `=HOJE` sem os parênteses anexos resulta no erro gramatical `#NOME?`. O Excel interpreta a digitação isolada como um nome de intervalo indefinido e não como a invocação da rotina nativa.

## Funções Matemáticas e Trigonométricas Essenciais

A biblioteca matemática do Excel engloba dezenas de utilitários avançados. Para concursos de alto rendimento, o domínio das rotinas `ARRED`, `FATORIAL`, `RAIZ`, `ÍMPAR`, `MOD` e `MULT` é fundamental para antecipar questões práticas da banca examinadora.

### Função ARRED e as Potências de Dez

A função `ARRED` executa o arredondamento simétrico formal de um valor numérico de acordo com a quantidade de casas decimais estipulada pelo usuário. Sua sintaxe formal apresenta dois argumentos obrigatórios:
`=ARRED(número; núm_dígitos)`

O critério de corte segue a convenção matemática clássica:
- Se o primeiro algarismo descartado for **maior ou igual a 5**, o dígito retido imediatamente anterior é **acrescido de uma unidade** (arredondamento para cima).
- Se o primeiro algarismo descartado for **estritamente menor que 5** (de 0 a 4), o dígito retido é **mantido sem alteração** (arredondamento para baixo).

A grande peculiaridade explorada pelas bancas examinadoras reside na interpretação do segundo argumento (`núm_dígitos`):

1. **Parâmetro Positivo (`núm_dígitos > 0`)**: Calibra a precisão das frações decimais à direita da vírgula.
   - `=ARRED(8,154; 2)` resulta em `8,15` (o algarismo descartado 4 é inferior a 5).
   - `=ARRED(8,155; 2)` resulta em `8,16` (o algarismo descartado 5 força a elevação).
2. **Parâmetro Nulo (`núm_dígitos = 0`)**: Converte o número decimal no inteiro mais próximo, eliminando todas as casas fracionárias.
   - `=ARRED(4,49; 0)` retorna `4`.
   - `=ARRED(4,50; 0)` retorna `5`.
3. **Parâmetro Negativo (`núm_dígitos < 0`)**: Provoca o arredondamento em potências de dez situadas **à esquerda da vírgula**, calibrando dezenas, centenas ou milhares inteiros.
   - Com `-1`: Arredonda para a dezena mais próxima. O número `118` torna-se `120` (pois 8 eleva a dezena). O número `114` vira `110`.
   - Com `-2`: Arredonda para a centena mais próxima. O número `640` converte-se em `600` (40 é inferior a 50). O número `660` vira `700`.
   - Com `-3`: Arredonda para o milhar inteiro mais próximo. O número `7.400` vira `7.000`, enquanto `7.650` vira `8.000`.

| Expressão Digitada na Célula | Valor Base | Parâmetro de Dígitos | Análise da Regra Matemática | Resultado Final no Excel |
|---|---|---|---|---|
| `=ARRED(12,342; 2)` | 12,342 | 2 (Centésimos) | Dígito descartado é 2 (menor que 5) | `12,34` |
| `=ARRED(12,348; 2)` | 12,348 | 2 (Centésimos) | Dígito descartado é 8 (maior que 5) | `12,35` |
| `=ARRED(7,5; 0)` | 7,5 | 0 (Inteiro) | Primeiro decimal é 5 (eleva a unidade) | `8` |
| `=ARRED(173; -1)` | 173 | -1 (Dezena) | Unidade descartada é 3 (abaixo de 5) | `170` |
| `=ARRED(178; -1)` | 178 | -1 (Dezena) | Unidade descartada é 8 (eleva a dezena) | `180` |
| `=ARRED(1.450; -3)` | 1.450 | -3 (Milhar) | Centena descartada é 4 (abaixo de 5) | `1.000` |

> [!bizu]
> Memorize este esquema para o parâmetro num_dígitos de ARRED:
> - Dígito positivo: caminha para a direita, lapidando as casas decimais.
> - Dígito zero: corta na vírgula, transformando em número inteiro.
> - Dígito negativo: caminha para a esquerda, transformando algarismos de unidades e dezenas em zeros redondos.

### Função FATORIAL e Multiplicação Cumulativa

A rotina `FATORIAL` processa o cálculo clássico da análise combinatória. Ela determina o produto cumulativo de todos os números inteiros positivos situados entre a unidade e o algarismo informado como parâmetro.

Sua sintaxe estrutural resume-se a:
`=FATORIAL(número)`

Se o usuário fornecer um valor com casas decimais, o Excel trunca a parcela fracionária antes de processar o cálculo (considerando apenas a parte inteira).

Exemplos de avaliação:
- `=FATORIAL(3)`: Calcula a série `3 * 2 * 1`, resultando no número `6`.
- `=FATORIAL(4)`: Calcula a série `4 * 3 * 2 * 1`, totalizando `24`.
- `=FATORIAL(5)`: Calcula `5 * 4 * 3 * 2 * 1`, resultando em `120`.
- `=FATORIAL(0)`: Por definição matemática fundamental, o fatorial de zero equivale a `1`.

> [!atencao]
> Inserir valores numéricos negativos na função `FATORIAL` gera imediatamente o código de erro `#NÚM!`. A análise combinatória clássica não define fatorial para conjuntos de números reais estritamente negativos.

### Função RAIZ e o Tratamento de Números Negativos

A função `RAIZ` extrai o valor da raiz quadrada principal positiva do número contido em seu parâmetro:
`=RAIZ(número)`

Casos de cálculo regular:
- `=RAIZ(25)` resulta no algarismo `5`.
- `=RAIZ(81)` resulta no algarismo `9`.
- `=RAIZ(144)` resulta no algarismo `12`.
- `=RAIZ(0)` resulta no valor `0`.

Caso o operador forneça um número negativo como parâmetro direto, o Excel recusa o processamento e devolve o erro `#NÚM!`, visto que raízes pares de números negativos não pertencem ao conjunto dos números reais.

```mermaid Comportamento da função RAIZ perante sinais numéricos
flowchart TD
    Entrada["Argumento da Função RAIZ"] --> Positivo["Valor Positivo ou Zero:<br>=RAIZ(64)"]
    Entrada --> Negativo["Valor Negativo:<br>=RAIZ(-64)"]
    Positivo --> R1["Cálculo Correto:<br>Retorna 8"]
    Negativo --> R2["Erro Matemático:<br>Retorna #NÚM!"]
    Negativo --> Solucao["Tratamento com Função ABS:<br>=RAIZ(ABS(-64)) -> Retorna 8"]
```

> [!bizu]
> Para evitar o erro `#NÚM!` ao lidar com dados que possam oscilar para sinais negativos, os analistas aninham a função `ABS` (valor absoluto em módulo) no interior do parâmetro:
> `=RAIZ(ABS(A1))`
> Dessa forma, se a célula `A1` registrar `-49`, a rotina `ABS` converte a grandeza para `49`, permitindo que a raiz calcule o resultado final `7` sem falhas.

### Funções ÍMPAR e PAR no Afastamento do Marco Zero

O Excel conta com rotinas de arredondamento direcionadas expressamente para a obtenção de números pares ou ímpares:
- `=ÍMPAR(número)`: Arredonda o valor para cima, em direção ao número inteiro ímpar mais próximo.
- `=PAR(número)`: Arredonda o valor para cima, em direção ao número inteiro par mais próximo.

A expressão "para cima", na documentação técnica do aplicativo, significa **afastamento do marco zero**. Isso acarreta um comportamento assimétrico relevante quando se comparam grandezas positivas e negativas:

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
> Muita atenção com os números negativos! Candidatos desatentos costumam imaginar que `=ÍMPAR(-2)` resultaria em `-1`, por ser numericamente maior. Lembre-se sempre de que o algoritmo oficial do Excel afasta o número do marco zero. Portanto, `-2` desloca-se para `-3`, e `-4` desloca-se para `-5`.

### Função MOD e a Regra do Sinal do Divisor

A função `MOD` extrai o **resto da divisão inteira** entre dois números reais. Sua sintaxe formal apresenta dois argumentos obrigatórios:
`=MOD(dividendo; divisor)`

No caso elementar de números inteiros positivos, o funcionamento espelha a aritmética elementar:
- `=MOD(10; 3)`: Como 10 dividido por 3 resulta em quociente 3 com sobra de 1 unidade, o resultado é `1`.
- `=MOD(17; 5)`: Como 17 equivale a `5 * 3 + 2`, a rotina devolve `2`.
- `=MOD(20; 4)`: Sendo uma divisão exata sem resíduos, a função retorna `0`.

Contudo, questões elaboradas de prova inserem números com sinais opostos. Nesses casos, o cálculo do Excel obedece à equação matemática algorítmica:
`MOD(n; d) = n - d * INT(n / d)`

Dessa relação matemática decorre uma regra mnemônica de ouro para o concurseiro: **o sinal do resultado final da função MOD acompanha rigorosamente o sinal do divisor** (o segundo argumento).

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

> [!atencao]
> Fornecer o algarismo zero como divisor em `=MOD(número; 0)` provoca a paralisação do algoritmo e exibe o código de erro `#DIV/0!`, pois a divisão por zero é indefinida no cálculo computacional.

### Função MULT e o Produto em Lote

A função `MULT` calcula a multiplicação acumulada de todos os termos, números individuais ou intervalos de células fornecidos em seus parâmetros:
`=MULT(núm1; [núm2]; ...)`

A rotina equivale funcionalmente ao emprego repetitivo do operador aritmético asterisco (`*`), trazendo enorme comodidade operacional quando se multiplicam faixas matriciais extensas.

Comparações de produtividade:
- Digitação manual: `=A1 * A2 * A3 * A4 * A5`
- Digitação por função: `=MULT(A1:A5)`

Caso uma célula dentro do intervalo referenciado contenha texto alfanumérico ou esteja em branco, a função `MULT` simplesmente ignora essa célula durante a multiplicação, sem gerar erros de cálculo. Isso confere maior resiliência à planilha quando comparada à multiplicação manual por asterisco, que pode gerar o erro `#VALOR!` se encontrar células textuais.

## Constantes Matemáticas, Potenciação e Funções de Arredondamento

O Microsoft Excel disponibiliza funções matemáticas para manipulação de grandezas numéricas, constantes transcendentais e truncamentos inteiros. Dominar o comportamento dessas ferramentas evita armadilhas em cálculos aritméticos compostos.

A função `PI()` retorna o valor aproximado do número irracional pi com precisão de 15 dígitos decimais (`3,14159265358979`). Essa função não aceita nenhum argumento interno dentro de seus parênteses. Uma fórmula como `=PI()*10` multiplica a constante por dez. Caso o usuário tente inserir argumentos em `=PI(2)`, o Excel gera código de erro sintático. Na ordem de precedência operacional, a potenciação precede a multiplicação e a divisão, as quais precedem a adição e a subtração.

A função `POTÊNCIA(base; expoente)` eleva a base numérica ao expoente indicado, funcionando de maneira perfeitamente equivalente ao operador circunflexo (`^`). Dessa forma, a fórmula `=POTÊNCIA(3; 4)` produz exatamente o mesmo resultado que `=3^4`, cujo valor numérico é 81. Essa função aceita expoentes fracionários para o cálculo de raízes: a expressão `=POTÊNCIA(16; 1/2)` extrai a raiz quadrada de 16, resultando em 4.

| Função | Sintaxe Padrão | Exemplo Prático | Resultado | Comportamento Operacional |
| :--- | :--- | :--- | :--- | :--- |
| `PI` | `=PI()` | `=PI()` | `3,14159...` | Retorna pi com 15 dígitos; parênteses sempre vazios |
| `POTÊNCIA` | `=POTÊNCIA(base; exp)` | `=POTÊNCIA(2; 5)` | `32` | Eleva a base à potência especificada; equivale a `2^5` |
| `PAR` | `=PAR(número)` | `=PAR(35)` | `36` | Arredonda para longe do zero até o inteiro par mais próximo |
| `ÍMPAR` | `=ÍMPAR(número)` | `=ÍMPAR(4)` | `5` | Arredonda para longe do zero até o inteiro ímpar mais próximo |
| `TRUNCAR` | `=TRUNCAR(n; [casas])` | `=TRUNCAR(4,656; 2)` | `4,65` | Corta dígitos decimais sem efetuar arredondamento |
| `INT` | `=INT(número)` | `=INT(8,9)` | `8` | Arredonda para baixo até o inteiro imediatamente inferior |

A função `PAR(número)` arredonda o valor fornecido para longe do zero até alcançar o número inteiro par mais próximo. Se o valor for 1,5, o resultado será 2; se o número for 3, o resultado será 4; se o valor fornecido for negativo como -1, o resultado será -2. Por exemplo, a expressão `=PAR(35)/2` processa primeiro `PAR(35)`, que se converte em 36, e em seguida divide por 2, resultando no valor 18. A função `ÍMPAR(número)` segue idêntico princípio aritmético, direcionando o cálculo para o próximo número ímpar afastado do zero.

As funções `TRUNCAR` e `INT` produzem frequente confusão entre candidatos desatentos. A função `TRUNCAR(número; [número_dígitos])` simplesmente elimina os dígitos decimais excedentes sem avaliar se o próximo dígito é maior ou menor que cinco. Se o segundo argumento for omitido, ela elimina todas as casas decimais, preservando estritamente a parte inteira original. Por sua vez, a função `INT(número)` arredonda o valor estritamente para baixo, buscando o inteiro menor ou igual ao número testado.

> [!pegadinha]
> A divergência crítica entre `TRUNCAR` e `INT` manifesta-se nos números negativos. Enquanto para positivos ambos coincidem (`=TRUNCAR(8,9)` dá 8 e `=INT(8,9)` dá 8), nos números negativos o comportamento é diferente: `=TRUNCAR(-3,55)` resulta em -3, pois apenas descarta os decimais. Já `=INT(-3,55)` resulta em -4, pois -4 é o número inteiro imediatamente inferior a -3,55. Arredondar para baixo nos números negativos afasta o valor do zero.

> [!exemplo]
> Aplicação combinada de operadores: considere que a célula A1 armazene o valor 2 e a célula A2 armazene o valor 3. A fórmula `=POTÊNCIA(A1; A2) + TRUNCAR(7,89)` calcula inicialmente `POTÊNCIA(2; 3)`, que resulta em 8. Em seguida, processa `TRUNCAR(7,89)`, que resulta em 7. A soma final resulta no número 15.

> [!bizu]
> Ordem de precedência matemática no Excel: 1º Parênteses internos; 2º Operador de intervalo e interseção (`:`, espaço, `;`); 3º Negação numérica; 4º Porcentagem (`%`); 5º Potenciação (`^` ou `POTÊNCIA`); 6º Multiplicação e Divisão (`*` e `/`); 7º Adição e Subtração (`+` e `-`); 8º Concatenação (`&`); 9º Operadores relacionais de comparação (`=`, `>`, `<`, `>=`, `<=`, `<>`).

---

## Família da Soma: Simples, Quadrática e Condicional

O somatório de dados numéricos constitui a operação mais universal das planilhas eletrônicas. O Excel oferece desde a soma direta de células dispersas até somatórios com múltiplos critérios lógicos simultâneos.

A função `SOMA(núm1; [núm2]; ...)` aceita números literais, referências isoladas de células e blocos contínuos de intervalos. A sintaxe `=SOMA(B1; B2; B3)` é funcionalmente idêntica a `=SOMA(B1:B3)`. Quando se deseja referenciar estruturas inteiras, o Excel adota notações específicas: `=SOMA(A:C)` totaliza todos os valores contidos nas três colunas completas (A, B e C); `=SOMA(1:3)` totaliza os valores de todas as células das linhas 1, 2 e 3; e `=SOMA(A1:C1)` totaliza exclusivamente as três células da primeira linha.

A função `SOMAQUAD(núm1; [núm2]; ...)` calcula inicialmente o quadrado de cada argumento individual e, na sequência, realiza a soma desses quadrados intermediários. Dessa forma, a fórmula `=SOMAQUAD(5; 6)` executa o cálculo aritmético `(5^2) + (6^2) = 25 + 36`, devolvendo o valor consolidado 61.

```mermaid Família das Funções de Soma
flowchart TD
    SomaGen["Soma no Microsoft Excel"] --> S1["SOMA: Totalização direta de intervalos (A1:B10)"]
    SomaGen --> S2["SOMAQUAD: Soma dos quadrados individuais (a² + b²)"]
    SomaGen --> S3["SOMASE: Soma com 1 critério (intervalo; critério; [soma])"]
    SomaGen --> S4["SOMASES: Soma com múltiplos critérios (soma; int1; crit1; ...)"]
```

*Figura 1: Panorama e especialização funcional da família de funções de soma no Excel.*

Quando o somatório depende do atendimento de uma condição lógica prévia, utilizam-se as funções `SOMASE` e `SOMASES`. A estrutura posicional de seus argumentos exige memorização técnica rigorosa pelo candidato.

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
> Mecânica do somatório condicional unitário: imagine uma planilha onde a coluna A liste os postos de bombeiros militares ("Posto Norte", "Posto Sul") e a coluna B informe o quantitativo de ocorrências atendidas. Para somar as ocorrências apenas do "Posto Sul", utiliza-se `=SOMASE(A2:A9; "Posto Sul"; B2:B9)`. Caso se queira somar diretamente os valores da coluna B que superem 15 atendimentos, dispensa-se o terceiro argumento: `=SOMASE(B2:B9; ">15")`.

> [!bizu]
> Passo a passo para interpretar soma condicional: 1º Localize o que deve ser somado; 2º Identifique os critérios e seus operadores; 3º Conte os critérios (se houver apenas um teste, use `SOMASE`; se houver múltiplos testes simultâneos, use `SOMASES`); 4º Certifique-se de que os critérios textuais e comparativos estejam entre aspas duplas.

> [!pegadinha]
> Intervalo único no `SOMASE`: quando a fórmula traz apenas `=SOMASE(B2:C5; "<7")`, sem o terceiro argumento, ela soma unicamente os números contidos no próprio retângulo de B2 até C5 que sejam estritamente menores que 7. Candidatos costumam errar achando que falta argumento obrigatório.

---

## Funções Estatísticas de Contagem: Numérica, de Valores e Condicional

No trabalho diário com grandes bancos de dados, surge a necessidade frequente de quantificar registros em vez de somar seus conteúdos numéricos. O Excel dispõe de uma série estruturada de funções iniciadas pelo prefixo `CONT`.

A função `CONT.NÚM(valor1; [valor2]; ...)` contabiliza exclusivamente as células que contêm valores numéricos válidos. As datas e os horários são tratados internamente pelo Excel como números de série sequenciais, sendo, portanto, contabilizados normalmente por essa função. Células preenchidas com textos alfanuméricos, valores lógicos booleanos inseridos diretamente na planilha ou mensagens de erro são sumariamente ignoradas.

A função `CONT.VALORES(valor1; [valor2]; ...)` contabiliza qualquer célula que não esteja vazia. Ela computa números, datas, horários, cadeias de texto, códigos de erro e valores lógicos. Uma célula contendo um simples espaço em branco ou fórmula que retorne texto vazio (`""`) é considerada não vazia e entra na contagem. Para identificar células sem qualquer conteúdo, utiliza-se a função complementar `CONTAR.VAZIO(intervalo)`.

```mermaid Tipologia das Funções de Contagem
flowchart LR
    Cont["Contagem no Excel"] --> CN["CONT.NÚM: Apenas números e datas"]
    Cont --> CV["CONT.VALORES: Qualquer célula não vazia"]
    Cont --> CZ["CONTAR.VAZIO: Células sem preenchimento"]
    Cont --> CS["CONT.SE: 1 critério (int; critério)"]
    Cont --> CSS["CONT.SES: Múltiplos critérios simultâneos"]
```

*Figura 2: Árvore de decisão para escolha da função de contagem adequada no Excel.*

A função `CONT.SE(intervalo; critérios)` conta a quantidade de células dentro de um intervalo delimitado que cumprem uma condição específica. Os critérios de texto ou que envolvam operadores relacionais matemáticos devem figurar obrigatoriamente delimitados entre aspas duplas, tais como `">50"`, `"<0"` ou `"Aprovado"`.

A função `CONT.SES(intervalo_critérios1; critérios1; [intervalo_critérios2; critérios2]; ...)` estende o poder analítico da contagem condicional, permitindo fixar múltiplos pares de intervalos e critérios associados. Todos os critérios devem ser satisfeitos simultaneamente na mesma posição relativa de linha para que a ocorrência seja incrementada no contador.

| Função | O que contabiliza | O que ignora | Exemplo Típico |
| :--- | :--- | :--- | :--- |
| `CONT.NÚM` | Números inteiros, decimais, datas e horas | Textos, células vazias e códigos de erro | `=CONT.NÚM(A1:A10)` |
| `CONT.VALORES` | Todas as células preenchidas (texto, número, erro) | Células estritamente em branco | `=CONT.VALORES(A1:A10)` |
| `CONTAR.VAZIO` | Células sem nenhum dado registrado | Qualquer célula com caractere ou fórmula | `=CONTAR.VAZIO(A1:A10)` |
| `CONT.SE` | Células que atendem a um critério determinado | Células fora do critério estipulado | `=CONT.SE(B2:B20; ">=18")` |
| `CONT.SES` | Células que cumprem múltiplos critérios sob E | Células que falham em ao menos um teste | `=CONT.SES(A1:A10; "Sim"; B1:B10; ">5")` |

> [!bizu]
> Distinção conceitual em provas: jamais confunda `CONT.SE` com `SOMASE`. O `CONT.SE` calcula a frequência de registros (quantas células atendem ao teste), aceitando apenas dois argumentos. O `SOMASE` calcula a magnitude cumulativa dos valores (quanto somam os números das células aprovadas), aceitando até três argumentos.

> [!exemplo]
> Auditoria de relatórios de plantão: considere uma coluna de controle de viaturas operacionais. Os dias com saída de viatura registram o número de chamados atendidos (números), enquanto os dias sem operação trazem a anotação textual "Sem escala". Para quantificar os dias em que houve viatura em campo, utiliza-se `=CONT.NÚM(C2:C31)`. Caso se utilizasse `=CONT.VALORES(C2:C31)`, os dias com a anotação "Sem escala" seriam indevidamente computados.

> [!atencao]
> Delimitação de critérios no `CONT.SES`: todos os intervalos declarados em `=CONT.SES(A2:A10; "Sul"; B2:B10; ">10")` devem possuir rigorosamente a mesma quantidade de linhas e colunas. Se o primeiro intervalo abranger 9 linhas (A2:A10) e o segundo tentar abranger 10 linhas (B2:B11), o Excel retorna erro imediato de dimensão `#VALOR!`.

---

## Medidas de Tendência Central: Média, Mediana e Moda

A estatística descritiva no Excel organiza conjuntos de dados por meio de indicadores centrais de posição. O examinador explora as regras específicas de tratamento de dados nulos e não numéricos em cada uma dessas funções.

A função `MÉDIA(núm1; [núm2]; ...)` calcula a média aritmética simples, somando todos os valores numéricos presentes nos argumentos e dividindo o total apurado pela quantidade exata de números somados. As células contendo textos alfanuméricos ou células totalmente vazias são sumariamente desconsideradas do cálculo e não afetam o denominador da divisão. Por outro lado, a função `MÉDIAA(valor1; [valor2]; ...)` inclui valores lógicos e representações textuais na apuração: o texto alfanumérico recebe valor zero (0), a constante lógica `VERDADEIRO` equivale a um (1) e a constante `FALSO` equivale a zero (0), aumentando o denominador.

A função `MED(núm1; [núm2]; ...)` determina a mediana, isto é, o valor central que divide uma amostra ordenada em duas partes perfeitamente iguais. Ao processar a função, o Excel classifica internamente os números em ordem crescente:
1. Se a quantidade de elementos numéricos for ímpar, a mediana será exatamente o elemento posicionado no centro físico da distribuição.
2. Se a quantidade de elementos numéricos for par, a mediana corresponderá à média aritmética dos dois valores numéricos centrais.

Por exemplo, na amostra ímpar `{7; 2; 0; 1; 9}`, a ordenação gera `{0; 1; 2; 7; 9}`, resultando em `MED = 2`. Na amostra par `{6; 2; 1; 9}`, a ordenação gera `{1; 2; 6; 9}`, resultando na média dos dois termos centrais: `(2 + 6)/2 = 4`.

A função `MODO(núm1; [núm2]; ...)` — mantida nas versões recentes como `MODO.ÚNICO` para padronização internacional — identifica a moda amostral, isto é, o valor que ocorre com maior frequência repetida no conjunto de dados avaliado. Se nenhum número se repetir dentro do intervalo analisado, o Excel retorna o erro de dados não disponíveis `#N/D`.

| Medida Estatística | Função Excel | Lógica de Processamento | Comportamento com Texto |
| :--- | :--- | :--- | :--- |
| Média Aritmética | `MÉDIA` | Soma dividida pela contagem de números | Ignora células textuais e vazias |
| Média Abrangente | `MÉDIAA` | Inclui texto (0) e lógicos (V=1, F=0) | Computa texto no denominador com valor 0 |
| Mediana | `MED` | Valor central após ordenação crescente | Ignora células textuais e vazias |
| Moda Amostral | `MODO` / `MODO.ÚNICO` | Valor com maior repetição no conjunto | Requer ao menos uma repetição (`#N/D`) |
| Resto da Divisão | `MOD` | Operação matemática: resto inteiro | Não é função estatística de moda |

> [!pegadinha]
> Homonímia perigosa: não confunda a função estatística `MODO` com a função matemática `MOD(número; divisor)`. A função `MOD` não calcula a moda de um grupo numérico; ela calcula o resto da divisão inteira entre dois números. Por exemplo, a fórmula `=MOD(31; 9)` resulta no valor 4, pois 31 dividido por 9 resulta em quociente 3 com resto 4 (`31 = 3 * 9 + 4`).

> [!exemplo]
> Operações aritméticas com média: considere as células com os seguintes valores: A1=2, A2=5, B1=3 e B2=-2. A expressão complexa `=MÉDIA(A1:B2)^A1` resolve inicialmente a média aritmética do bloco de quatro células: `(2 + 5 + 3 - 2) / 4 = 8 / 4 = 2`. Na sequência, aplica a potenciação com base 2 elevada ao expoente contido em A1 (2), resultando em `2^2 = 4`.

> [!bizu]
> Comparativo `MÉDIA` versus `MÉDIAA`: se uma coluna possui os números 10 e 20, uma célula com o texto "Ausente" e uma célula vazia, `=MÉDIA` calcula `(10 + 20) / 2 = 15`. Já `=MÉDIAA` computa o texto como zero, calculando `(10 + 20 + 0) / 3 = 10`. Células verdadeiramente em branco permanecem ignoradas em ambas.

---

## Funções de Extremos: Mínimo, Máximo, Menor e Maior

A localização de elementos extremos e ordenados compõe outro bloco de frequente incidência nas avaliações de concurso público. O candidato deve diferenciar com rigor as funções absolutas das funções posicionais parametrizadas.

As funções `MÍNIMO(núm1; [núm2]; ...)` e `MÁXIMO(núm1; [núm2]; ...)` localizam, respectivamente, o menor e o maior valor numérico absoluto presente no conjunto de argumentos informado. Essas funções aceitam intervalos inteiros bem como números literais avulsos inseridos diretamente nos argumentos. Por exemplo, a fórmula `=MÁXIMO(A1:E4; 100)` varre toda a matriz bidimensional de A1 até E4 e compara o maior elemento encontrado contra a constante numérica 100, retornando o maior entre todos eles.

As funções `MENOR(matriz; k)` e `MAIOR(matriz; k)` fornecem valores extremos relativos condicionados ao argumento de ordem posicional `k`. O argumento `k` indica a posição hierárquica ordinal desejada a partir do extremo:
- `=MAIOR(intervalo; 1)` localiza o primeiro maior valor (equivalente a `MÁXIMO`).
- `=MAIOR(intervalo; 2)` localiza o segundo maior valor do conjunto.
- `=MENOR(intervalo; 1)` localiza o primeiro menor valor (equivalente a `MÍNIMO`).
- `=MENOR(intervalo; 3)` localiza o terceiro menor valor do conjunto.

```mermaid Comparativo entre Funções de Extremos
flowchart TD
    Extr["Valores Extremos no Excel"] --> Abs["Extremos Absolutos"]
    Extr --> Rel["Extremos Relativos (Parametrizados)"]
    
    Abs --> Max["MÁXIMO(intervalo): Maior valor absoluto"]
    Abs --> Min["MÍNIMO(intervalo): Menor valor absoluto"]
    
    Rel --> Mai["MAIOR(matriz; k): k-ésimo maior elemento"]
    Rel --> Men["MENOR(matriz; k): k-ésimo menor elemento"]
```

*Figura 3: Classificação e inter-relação das funções de extremos absolutos e relativos.*

A sintaxe de `MAIOR` e `MENOR` exige estritamente dois argumentos separados por ponto e vírgula. O primeiro argumento define o intervalo ou matriz de dados; o segundo argumento define o número inteiro correspondente ao índice ordinal `k`. Omitir o valor de `k` impede a aceitação da fórmula pelo programa. Além disso, inverter a ordem dos parâmetros, declarando `=MAIOR(2; A1:A10)`, dispara erro imediato de sintaxe no Excel.

| Função | Quantidade de Argumentos | Exigência do Argumento `k` | Equivalência Notável | Exemplo Prático |
| :--- | :--- | :--- | :--- | :--- |
| `MÍNIMO` | De 1 a 255 argumentos | Não utiliza argumento posicional | Equivalente a `=MENOR(int; 1)` | `=MÍNIMO(C5:E5)` |
| `MÁXIMO` | De 1 a 255 argumentos | Não utiliza argumento posicional | Equivalente a `=MAIOR(int; 1)` | `=MÁXIMO(C5:E5)` |
| `MENOR` | Estritamente 2 argumentos | **Obrigatório** como segundo argumento | Com k=1 reproduz o `MÍNIMO` | `=MENOR(A1:A10; 2)` |
| `MAIOR` | Estritamente 2 argumentos | **Obrigatório** como segundo argumento | Com k=1 reproduz o `MÁXIMO` | `=MAIOR(A1:A10; 3)` |

> [!bizu]
> Passo a passo infalível para resolver `MAIOR` e `MENOR`: quando a questão apresentar um conjunto disperso como `{14; 29; 5; 42; 18; 29}`, organize os valores em ordem crescente: `{5; 14; 18; 29; 29; 42}`. Se a questão pedir `=MAIOR(intervalo; 2)`, conte as posições a partir do final (o maior é 42, o segundo maior é 29). Se pedir `=MENOR(intervalo; 3)`, conte a partir do início (1º é 5, 2º é 14, 3º é 18). Valores repetidos ocupam posições ordinais consecutivas normais.

> [!atencao]
> Delimitadores de sintaxe em bancas examinadoras: certifique-se de que os argumentos estejam separados exclusivamente pelo ponto e vírgula. A banca frequentemente insere opções contendo caracteres inválidos como vírgulas isoladas em português, barras ou símbolos como `@` e `#` no lugar de separadores funcionais, tornando o item automaticamente incorreto.

> [!exemplo]
> Extração de extremos em listas desordenadas: no conjunto `{4; 9; 1; 7; 3}`, a fórmula `=MAIOR(A1:A5; 2)` busca o segundo maior número, retornando o valor 7. Já a fórmula `=MENOR(A1:A5; 3)` localiza o terceiro menor valor da distribuição ordenada `{1; 3; 4; 7; 9}`, devolvendo o valor 4.

---

[COSTURA: ## Mapa da seção e ### Para fixar]
