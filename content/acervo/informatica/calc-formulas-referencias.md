---
id: "informatica/calc-formulas-referencias"
titulo: "Calc: operadores, constantes e referências"
objetivo: "Montar fórmulas respeitando a precedência dos operadores e prever o que muda nas referências quando são copiadas ou movidas."
materias: ["informatica"]
base: [{"aula": "informatica/a07", "paginas": "20-29"}]
edital: ["geral:7.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-04"
fontes: ["Ajuda do LibreOffice, Operadores no LibreOffice Calc — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060199.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Referenciar uma célula em outra planilha — https://help.libreoffice.org/latest/pt-BR/text/scalc/guide/cellreferences.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Cálculo automático de séries — https://help.libreoffice.org/latest/pt-BR/text/scalc/guide/calc_series.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Teclas de atalho para planilhas — https://help.libreoffice.org/latest/pt-BR/text/scalc/04/01020000.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Configuração detalhada para cálculos — https://help.libreoffice.org/latest/pt-BR/text/shared/optionen/detailedcalculation.html — consultado em 2026-11-24"]
notas: "Texto reescrito por inteiro (mantidos os títulos ## de blocos); removida a parte 'Exercícios Práticos e Questões Comentadas' (questões dentro da teoria), também retirada de blocos. ERRO DO VALIDADOR SEM SOLUÇÃO: 'não use LaTeX' é falso positivo da regra $...$ sobre referências de planilha ($A$1, $D$1, B$2, $Planilha2.A1) escritas em código; não há como ensinar referência absoluta sem elas. Todas as ocorrências acusadas são referências. O revisor precisa ajustar o validador (ignorar código entre crases e blocos) ou liberar a seção."
costura: "nenhuma"
origem: [{"trecho": "informatica/a07/s02", "partes": "todas"}]
blocos: [{"titulo": "Conceitos Básicos: Fórmulas versus Funções", "trecho": "informatica/a07/s02"}, {"titulo": "Constantes Numéricas e de Texto", "trecho": "informatica/a07/s02"}, {"titulo": "Operadores e Ordem de Precedência Algébrica", "trecho": "informatica/a07/s02"}, {"titulo": "Sistema de Referências: Relativas, Absolutas e Mistas", "trecho": "informatica/a07/s02"}, {"titulo": "Referências Absolutas e o Uso do Cifrão", "trecho": "informatica/a07/s02"}, {"titulo": "Referências Mistas e Referências Entre Planilhas", "trecho": "informatica/a07/s02"}, {"titulo": "Copiar e Colar versus Recortar e Colar", "trecho": "informatica/a07/s02"}]
---
Uma planilha vale pelo que calcula sozinha. Em vez de digitar totais, o usuário escreve **fórmulas** que leem outras células e se atualizam quando os dados mudam. Para isso é preciso dominar quatro peças: valores fixos, operadores, endereços de células e funções. As provas pedem o resultado de uma fórmula, a ordem das contas e, sobretudo, o endereço que aparece depois de copiar a fórmula para outro lugar.

> [!objetivos]
> - Distinguir fórmula, função, constante, operador e referência.
> - Calcular o resultado de fórmulas pela precedência dos operadores.
> - Prever o ajuste de referências relativas, absolutas e mistas ao copiar.
> - Escrever referências a intervalos, a outras planilhas e a outros arquivos.

## Conceitos Básicos: Fórmulas versus Funções

**Fórmula** é toda expressão que o Calc calcula. Ela começa com o sinal de igual (`=`), que avisa ao programa que o que vem depois é uma conta, e pode reunir valores, operadores, endereços e funções. Em `=B2*C2+15`, há duas referências, dois operadores e uma constante.

**Função** é uma fórmula pronta, com nome próprio, que recebe **argumentos** entre parênteses e devolve um resultado. Em `=SOMA(B2:B9)`, o nome é `SOMA` e o argumento é o intervalo `B2:B9`. Toda função usada sozinha numa célula faz parte de uma fórmula; o contrário não vale, pois há fórmulas sem função.

A tabela reúne os componentes que podem aparecer numa fórmula.

| Componente | O que é | Exemplo em `=SOMA(A1:A3)*2` |
|---|---|---|
| **Constante** | Valor digitado, que não é calculado | `2` |
| **Operador** | Símbolo que indica a conta | `*` e `:` |
| **Referência** | Endereço de célula ou intervalo | `A1:A3` |
| **Função** | Cálculo predefinido com nome | `SOMA` |

Se o texto digitado não começar com `=`, o Calc o trata como dado comum. Digitar `2+3` numa célula exibe o próprio texto; digitar `=2+3` exibe `5`. A célula mostra o resultado, e a linha de entrada mostra a fórmula. Para ver todas as fórmulas na grade, use `Ctrl+` seguido da tecla de crase, ou o menu *Exibir*.

Em resumo, a fórmula é o que o usuário monta, e a função é a ferramenta pronta que pode entrar nessa montagem.

## Constantes Numéricas e de Texto

**Constante** é um valor escrito diretamente, que só muda se alguém o editar. Numa fórmula como `=40+25+10`, o resultado só se altera quando a própria fórmula é modificada; já `=A1+A2+A3` acompanha as células. Uma expressão ou o resultado de uma expressão **não** é constante.

| Tipo de constante | Como se escreve | Exemplo |
|---|---|---|
| **Número** | Vírgula como separador decimal no padrão brasileiro | `1250,5` |
| **Texto** | Entre aspas duplas quando está na fórmula | `="Recife"` |
| **Lógica** | `VERDADEIRO` ou `FALSO` | `=VERDADEIRO` |
| **Data e hora** | Digitada na célula; vira um número serial | `24/11/2026` |

Os valores lógicos têm correspondência numérica: `VERDADEIRO` vale 1 e `FALSO` vale 0. Por isso, `=VERDADEIRO+VERDADEIRO` resulta em 2.

Sem aspas, o Calc entende uma palavra como nome de função ou de intervalo. `=Recife` gera o erro `#NOME?`, porque não há nada com esse nome. Quando um texto é usado numa conta, o resultado depende da configuração de conversão: na padrão, um texto que representa sem ambiguidade um número inteiro, como `"10"`, é convertido; um texto como `"abc"` produz `#VALOR!`.

Os erros mais comuns ajudam a achar o problema na fórmula, como mostra a tabela.

| Mensagem | Causa típica |
|---|---|
| `#NOME?` | Nome de função digitado errado ou texto sem aspas |
| `#VALOR!` | Tipo de dado inadequado para a conta |
| `#DIV/0!` | Divisão por zero ou por célula vazia |
| `#REF!` | Referência a uma célula que deixou de existir |
| `#N/D` | Valor não disponível, comum em pesquisas sem resultado |

Na fórmula, o texto vai entre **aspas duplas**, e o número, sem elas: `="5"` produz um texto, enquanto `=5` produz um número.

## Operadores e Ordem de Precedência Algébrica

**Operador** é o símbolo que diz qual cálculo fazer. O Calc tem quatro famílias.

| Família | Operadores | Resultado |
|---|---|---|
| **Aritméticos** | `+` `-` `*` `/` `%` `^` | Número |
| **Comparação** | `=` `<>` `>` `<` `>=` `<=` | `VERDADEIRO` ou `FALSO` |
| **Texto** | `&` | Texto unido |
| **Referência** | `:` `!` `~` | Conjunto de células |

Nos **aritméticos**, o `*` multiplica, o `/` divide, o `^` eleva a uma potência e o `%` divide por cem: `=200*15%` resulta em 30. O sinal `-` também indica número negativo.

Nos de **comparação**, `<>` significa "diferente de". Com 8 em `A1`, a fórmula `=A1>=8` devolve `VERDADEIRO`, e `=A1<>8` devolve `FALSO`.

O operador de **texto** `&` une conteúdos: `="Posto "&"Central"` resulta em `Posto Central`. O espaço precisa estar dentro das aspas.

Os operadores de **referência** merecem atenção:

- `:` é o **intervalo**, que vai de um endereço a outro: `A1:C2` tem seis células.
- `!` é a **interseção**: `=SOMA(A1:B4!B3:C6)` soma só as células comuns aos dois blocos, `B3` e `B4`.
- `~` é a **união** (concatenação de referências): junta dois blocos numa lista.

O **ponto e vírgula** (`;`) separa os argumentos de uma função. Em `=SOMA(B5;B8;B11:B13)`, são somadas as células B5, B8 e o bloco B11 a B13. Por isso é comum ler o `;` como "e" e o `:` como "até".

> [!pegadinha]
> `=SOMA(A1:A10)` soma **dez** células. `=SOMA(A1;A10)` soma **duas**. A troca de um sinal muda o resultado, e as alternativas costumam trazer os dois valores.

### Ordem de precedência

Quando há vários operadores, o Calc segue uma **ordem de prioridade**, mostrada da maior para a menor.

```mermaid Ordem de prioridade dos operadores
flowchart TD
  P["Parênteses"] --> R["Referência: : ! ~"]
  R --> N["Sinal negativo"]
  N --> PC["Porcentagem %"]
  PC --> E["Potência ^"]
  E --> M["Multiplicação e divisão"]
  M --> S["Soma e subtração"]
  S --> T["Texto &"]
  T --> C["Comparação"]
```

Operadores do mesmo nível são resolvidos da **esquerda para a direita**: `=100/5*2` é 40, e não 10. Isso vale também para a potência: `=2^3^2` calcula primeiro `2^3` e depois eleva 8 ao quadrado, resultando em 64.

> [!atencao] Sinal negativo antes da potência
> No Calc, o `-` que torna um número negativo tem prioridade sobre o `^`. Assim, `=-3^2` resulta em **9**, o quadrado de −3. Já `=0-3^2` resulta em −9, porque ali o `-` é subtração.

> [!resolvido] Precedência passo a passo
> Calcule `=4+6*3^2/9-1` no Calc.
> 1. Potência: `3^2 = 9`.
> 2. Multiplicação e divisão, da esquerda para a direita: `6*9 = 54` e `54/9 = 6`.
> 3. Soma e subtração: `4+6-1 = 9`.
>
> Resposta: **9**. Com parênteses, `=(4+6)*3` daria 30, contra 22 de `=4+6*3`.

Os parênteses são o único agrupador de prioridade: colchetes e chaves não servem para isso. Em `=SOMA(A1+A2/A3)`, a divisão vem primeiro; com 8, 12 e 4 nas três células, o resultado é 8 + 3 = 11.

## Sistema de Referências: Relativas, Absolutas e Mistas

**Referência** é o endereço de uma célula ou de um intervalo usado na fórmula. Em vez de copiar o número, a fórmula aponta para onde ele está. Se o conteúdo de `A1` mudar, todas as fórmulas que a citam recalculam.

A tabela mostra as formas de apontar para um bloco.

| Para referir | Escreva |
|---|---|
| A célula da coluna D, linha 4 | `D4` |
| Linhas 4 a 12 da coluna D | `D4:D12` |
| Colunas B a E da linha 7 | `B7:E7` |
| Um retângulo | `A1:C3` |
| A coluna H inteira | `H:H` |
| As linhas 3 a 6 inteiras | `3:6` |

### Referência relativa

A referência **relativa**, como `A1`, não guarda um lugar fixo: guarda a **distância** entre a célula da fórmula e a célula citada. Ao copiar a fórmula, essa distância se mantém, e o endereço se ajusta:

- copiada para **baixo**, o número da linha aumenta; para cima, diminui;
- copiada para a **direita**, a letra da coluna avança; para a esquerda, recua.

Numa planilha de lanches, `D2` contém `=B2*C2` (quantidade vezes preço). Copiada para `D3`, vira `=B3*C3`; copiada para `E2`, vira `=C2*D2`.

### Alça de preenchimento

A **alça de preenchimento** é o quadradinho no canto inferior direito da célula ou da seleção. Arrastá-la copia a fórmula, ajustando as referências relativas. Com dados comuns, ela cria **sequências**:

| Seleção inicial | Ao arrastar para baixo |
|---|---|
| Uma célula com 5 | 6, 7, 8, … (soma 1) |
| Duas células com 5 e 8 | 11, 14, 17, … (soma 3) |
| Uma célula com `Segunda-feira` | Os demais dias, em ordem |
| Qualquer valor com `Ctrl` pressionado | Cópia, sem sequência |

Com dois ou mais números selecionados, o Calc segue o **padrão aritmético** entre eles. Arrastar para cima ou para a esquerda faz a sequência diminuir. O duplo clique na alça preenche até o fim do bloco de dados vizinho.

> [!pegadinha]
> No Calc, arrastar **um** número sozinho **soma 1** a cada célula. Para apenas repetir o valor, segure `Ctrl`. Em outras planilhas o comportamento padrão pode ser o contrário.

## Referências Absolutas e o Uso do Cifrão

Às vezes uma parte da conta deve ficar parada: a alíquota, a cotação ou o valor da diária, guardado numa única célula. Para isso usa-se a **referência absoluta**, marcada com o **cifrão** (`$`):

- `$` antes da **letra** fixa a coluna;
- `$` antes do **número** fixa a linha;
- `$D$1` fixa as duas, e o endereço não muda em nenhuma cópia.

Suponha que `D1` guarde um adicional de 20% e que a coluna A tenha os soldos. Em `B2` escreve-se `=A2*$D$1`. Ao arrastar até `B10`, a primeira parte passa a `A3`, `A4`, …, `A10`, mas `$D$1` se repete em todas as linhas.

```mermaid Cópia de fórmula com referência absoluta
flowchart LR
  B2["B2: =A2*$D$1"] --> B3["B3: =A3*$D$1"]
  B2 --> B4["B4: =A4*$D$1"]
  B2 --> C2["C2: =B2*$D$1"]
```

Sem o cifrão, a cópia desceria para `D2`, `D3` e assim por diante, células vazias, e os resultados sairiam zerados. O erro típico é esquecer o `$` justamente no valor que se repete.

> [!bizu]
> Com o cursor sobre o endereço na linha de entrada, a tecla **`F4`** alterna entre os tipos de referência (`A1`, `$A$1`, `A$1`, `$A1`). O mesmo comando está no menu *Planilha*. Materiais antigos citam `Shift+F4`; o padrão atual é `F4`, e `Shift+Ctrl+F4` abre as fontes de dados.

## Referências Mistas e Referências Entre Planilhas

Na referência **mista**, só uma das duas partes é fixa.

| Forma | Fica fixo | Muda ao copiar |
|---|---|---|
| `$A1` | A coluna A | A linha |
| `A$1` | A linha 1 | A coluna |
| `$A$1` | Coluna e linha | Nada |
| `A1` | Nada | Coluna e linha |

O método de resolução é sempre o mesmo: meça quantas colunas e quantas linhas a fórmula andou e aplique o deslocamento apenas ao que não tem cifrão.

> [!resolvido] Cópia com referências mistas
> A célula `C3` contém `=$A1+B$2` e é copiada para `E6`.
> 1. Deslocamento: de C para E são **+2 colunas**; de 3 para 6 são **+3 linhas**.
> 2. `$A1`: a coluna é fixa; a linha anda 3. Fica `$A4`.
> 3. `B$2`: a coluna anda 2; a linha é fixa. Fica `D$2`.
>
> Resposta: `E6` recebe **`=$A4+D$2`**.

A referência mista é indispensável em tabelas de dupla entrada. Para montar uma tabuada com os fatores na coluna A e na linha 1, basta escrever `=$A2*B$1` em `B2` e arrastar para os dois lados.

### Outras planilhas e outros arquivos

Para usar uma célula de **outra planilha** do mesmo arquivo, o Calc escreve o nome da planilha, um **ponto** e o endereço: `=Planilha2.A1`. Nomes com espaço vão entre aspas simples: `='Frota Norte'.B5`. Quando a referência é criada clicando, o Calc costuma gravar `$Planilha2.A1`, em que o `$` fixa a planilha.

Um intervalo que atravessa várias planilhas usa dois-pontos entre os endereços completos: `=SOMA(Planilha1.A1:Planilha3.A1)` soma a célula `A1` das três.

Para **outro arquivo**, o endereço traz o caminho entre aspas simples, o sinal `#`, a planilha, o ponto e a célula, como em `'file:///C:/Dados/frota.ods'#$Planilha1.B2`. O Calc monta essa referência quando se clica no outro documento aberto durante a digitação.

A notação nativa do Calc separa planilha e célula com **ponto**. O ponto de exclamação (`Planilha2!A1`) é a notação do Excel, que o Calc só adota se a sintaxe de fórmulas for alterada nas opções. No Calc nativo, `!` é o operador de interseção.

## Copiar e Colar versus Recortar e Colar

Copiar e mover produzem efeitos diferentes sobre as referências.

| Operação | O que acontece com a fórmula levada |
|---|---|
| **Copiar** (`Ctrl+C`) e colar (`Ctrl+V`) | Referências relativas se ajustam; as com `$` ficam |
| **Recortar** (`Ctrl+X`) e colar | A fórmula vai **igual**, sem ajuste |
| Arrastar a alça de preenchimento | Mesmo efeito de copiar |

Exemplo: `C1` contém `=A1+B1`. Copiada para `C5`, vira `=A5+B5`. Recortada e colada em `C5`, continua `=A1+B1`.

Há ainda o caso inverso: mover a célula **citada**. Se o conteúdo de `A1` for recortado e colado em `G8`, a fórmula que apontava para `A1` passa a apontar para `G8`, e o resultado não muda. Inserir linhas ou colunas também faz o Calc atualizar os endereços. Já **excluir** a célula citada deixa a fórmula sem destino e gera o erro `#REF!`.

> [!pegadinha]
> Questões que falam em **recortar** ou **mover** a fórmula pedem a fórmula **inalterada**. O ajuste das referências relativas só acontece na cópia. Leia o verbo antes de calcular.

## Mapa da seção

O esquema liga os conceitos.

```mermaid Mapa de fórmulas e referências
flowchart TD
  F["Fórmula começa com ="] --> C["Constantes: número, texto, lógico"]
  F --> O["Operadores"]
  O --> P["Parênteses, sinal, %, ^, * /, + -, &, comparação"]
  F --> R["Referências"]
  R --> T["Relativa, absoluta, mista (F4)"]
  R --> E["Outra planilha: Planilha2.A1"]
  R --> M["Copiar ajusta; mover não"]
```

### Para fixar

- Toda fórmula começa com `=`; função é um cálculo pronto com nome e argumentos entre parênteses.
- Texto em fórmula vai entre aspas duplas; sem elas, surge o erro `#NOME?`.
- Dois-pontos indica intervalo, `;` separa argumentos, `!` é interseção e `~` é união.
- A ordem é: parênteses, referências, sinal negativo, porcentagem, potência, multiplicação e divisão, soma e subtração, `&` e comparação.
- No Calc, `=-3^2` resulta em 9.
- Ao copiar, a referência relativa se ajusta ao deslocamento e a parte com `$` fica fixa.
- `F4` alterna entre referência relativa, absoluta e mista.
- Outra planilha se referencia com ponto, como em `Planilha2.A1`.
- Recortar e colar leva a fórmula sem alterar as referências.
