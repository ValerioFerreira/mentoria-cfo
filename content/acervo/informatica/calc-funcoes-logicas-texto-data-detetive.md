---
id: "informatica/calc-funcoes-logicas-texto-data-detetive"
titulo: "Calc: funções lógicas, de texto, de data e hora e ferramenta Detetive"
objetivo: "Resolver fórmulas lógicas, de texto e de data e usar o Detetive, o assistente de gráficos e os principais atalhos do Calc."
materias: ["informatica"]
base: [{"aula": "informatica/a07", "paginas": "50-64"}]
edital: ["geral:7.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-04"
fontes: ["Ajuda do LibreOffice, Funções lógicas — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060105.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Funções de texto — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060110.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Funções de data e hora — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060102.html — consultado em 2026-11-24", "Ajuda do LibreOffice, DIA.DA.SEMANA — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/func_weekday.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Detetive — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/06030000.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Assistente de gráfico — https://help.libreoffice.org/latest/pt-BR/text/schart/01/wiz_chart_type.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Teclas de atalho para planilhas — https://help.libreoffice.org/latest/pt-BR/text/scalc/04/01020000.html — consultado em 2026-11-24"]
notas: "Texto reescrito por inteiro (mantidos os títulos ## de blocos); removida a parte 'Exercícios Práticos e Questões Comentadas' (questões dentro da teoria), também retirada de blocos. Parte nova 'Atalhos de teclado do Calc' (em blocos) cobre as páginas-base de atalhos. Detetive: precedentes com Shift+F9 conforme a ajuda 7.0 a atual (material antigo traz Shift+F7). Gráficos e exportação resumidos; os recursos de tabela estão em calc-interface-menus."
costura: "nenhuma"
origem: [{"trecho": "informatica/a07/s05", "partes": "todas"}]
blocos: [{"titulo": "Funções Lógicas: SE, E e OU", "trecho": "informatica/a07/s05"}, {"titulo": "Funções de Texto: ESQUERDA, DIREITA, CONCATENAR e Ajuste de Caixa", "trecho": "informatica/a07/s05"}, {"titulo": "Funções de Data e Hora: HOJE, AGORA, DIA, MÊS, ANO e DIA.DA.SEMANA", "trecho": "informatica/a07/s05"}, {"titulo": "Conceitos Avançados: Detetive, Gráficos e Exportação", "trecho": "informatica/a07/s05"}, {"titulo": "Atalhos de teclado do Calc", "trecho": "informatica/a07/s05"}]
---
Além de somar e contar, uma planilha **decide**, ajusta textos e calcula prazos. Com as funções lógicas do LibreOffice Calc, uma célula responde "apto" ou "inapto"; com as de texto, um cadastro é padronizado; com as de data, descobre-se o dia da semana de um plantão. O programa ainda oferece o **Detetive**, que mostra de onde vem cada resultado, os gráficos e muitos atalhos. Tudo isso aparece em provas, sobretudo a função SE.

> [!objetivos]
> - Resolver fórmulas com SE, E, OU e NÃO, inclusive aninhadas.
> - Extrair, juntar e padronizar textos.
> - Interpretar datas como números e usar HOJE, AGORA, DIA, MÊS, ANO e DIA.DA.SEMANA.
> - Rastrear precedentes e dependentes e reconhecer as etapas de um gráfico.
> - Identificar os atalhos de navegação, edição e formatação.

## Funções Lógicas: SE, E e OU

Uma função lógica trabalha com **VERDADEIRO** e **FALSO**. Os testes usam os operadores de comparação (`=`, `<>`, `>`, `<`, `>=`, `<=`). Nesse contexto, o número **0** equivale a FALSO, e qualquer outro número, a VERDADEIRO.

### A função SE

`=SE(teste; valor_se_verdadeiro; valor_se_falso)` avalia o teste e devolve um de dois resultados. Textos vão entre aspas.

    =SE(B2>=7; "Aprovado"; "Reprovado")

Se `B2` tiver 7,5, a célula exibe `Aprovado`. Os dois últimos argumentos são opcionais: sem o terceiro, um teste falso faz a célula exibir `FALSO`.

Para mais de duas saídas, coloca-se um SE **dentro** de outro (aninhamento):

    =SE(B2>=9; "Ótimo"; SE(B2>=7; "Bom"; "Recuperar"))

O Calc testa de fora para dentro e para na primeira condição verdadeira. Com 9,3 sai `Ótimo`; com 8, `Bom`; com 5, `Recuperar`.

### E, OU e NÃO

Essas funções combinam ou invertem condições, quase sempre dentro do teste do SE.

| Função | Devolve VERDADEIRO quando | Exemplo | Resultado |
|---|---|---|---|
| **E** | **Todas** as condições são verdadeiras | `=E(5>2; 4=4)` | VERDADEIRO |
| **OU** | **Pelo menos uma** é verdadeira | `=OU(5<2; 4=4)` | VERDADEIRO |
| **NÃO** | A condição informada é falsa | `=NÃO(4=4)` | FALSO |

Há ainda o **XOU** (ou exclusivo) e o **SEERRO**, que devolve um valor alternativo quando a fórmula resulta em erro: `=SEERRO(A1/B1; 0)` evita a mensagem de divisão por zero.

> [!resolvido] Condições combinadas
> Em `A2` está o cargo `Auxiliar`, em `B2` o tempo de serviço `12` e em `C2` a nota `6`. Calcule `=SE(E(OU(A2="Técnico"; B2>=10); C2>=7); "Indicado"; "Aguardar")`.
> 1. `OU(A2="Técnico"; B2>=10)`: o primeiro é falso, o segundo é verdadeiro; resultado VERDADEIRO.
> 2. `C2>=7`: 6 não atende; FALSO.
> 3. `E(VERDADEIRO; FALSO)`: FALSO.
>
> Resposta: **Aguardar**.

> [!pegadinha]
> Trocar **E** por **OU** inverte o resultado de muitas fórmulas. "Menor de 6 **ou** maior de 59" pede OU; "entre 18 e 30" pede E. Um número não pode ser, ao mesmo tempo, menor que 6 e maior que 59.

## Funções de Texto: ESQUERDA, DIREITA, CONCATENAR e Ajuste de Caixa

Essas funções tratam cadeias de caracteres. Cada espaço também conta como caractere.

| Função | Faz | Exemplo | Resultado |
|---|---|---|---|
| `ESQUERDA(texto; n)` | Pega os `n` primeiros caracteres | `=ESQUERDA("Caruaru";3)` | Car |
| `DIREITA(texto; n)` | Pega os `n` últimos | `=DIREITA("Caruaru";4)` | uaru |
| `EXT.TEXTO(texto; início; n)` | Pega `n` caracteres a partir de uma posição | `=EXT.TEXTO("Caruaru";2;3)` | aru |
| `CONCATENAR(t1; t2; …)` | Junta textos | `=CONCATENAR("Posto";" ";"3")` | Posto 3 |
| `MAIÚSCULA(texto)` | Passa tudo para maiúsculas | `=MAIÚSCULA("olinda")` | OLINDA |
| `MINÚSCULA(texto)` | Passa tudo para minúsculas | `=MINÚSCULA("OLINDA")` | olinda |
| `PRI.MAIÚSCULA(texto)` | Maiúscula na primeira letra de cada palavra | `=PRI.MAIÚSCULA("serra talhada")` | Serra Talhada |
| `NÚM.CARACT(texto)` | Conta os caracteres | `=NÚM.CARACT("Boa Vista")` | 9 |
| `ARRUMAR(texto)` | Remove espaços sobrando | `=ARRUMAR("  Boa   Vista ")` | Boa Vista |

Em ESQUERDA e DIREITA, se `n` for omitido, o Calc extrai **um** caractere. O operador `&` faz o mesmo papel da CONCATENAR: `=A2&" "&B2` une o conteúdo de duas células com um espaço entre eles.

As funções podem ser **combinadas**. Com `maria souza` em `A1`, a fórmula `=DIREITA(PRI.MAIÚSCULA(A1);5)` primeiro produz `Maria Souza` e depois recorta `Souza`.

> [!pegadinha]
> `PRI.MAIÚSCULA` age em **todas** as palavras, inclusive nas preposições: "rio das flores" vira "Rio Das Flores". E quem escreve só a primeira letra da **frase** em maiúscula está errando o resultado.

## Funções de Data e Hora: HOJE, AGORA, DIA, MÊS, ANO e DIA.DA.SEMANA

O Calc guarda datas como **números seriais**: cada dia vale 1, contado a partir de uma data base. No padrão, o dia zero é **30/12/1899**; assim, 31/12/1899 é o número 1, e 01/01/1900, o número 2. A parte decimal representa a **hora**: 0,5 é meio-dia e 0,25 são seis da manhã.

Essa forma de guardar permite fazer contas. Se `A1` contém uma data, `=A1+30` informa a data 30 dias depois, e `=B1-A1` informa quantos dias separam duas datas. Se uma célula com data passa ao formato número, aparece o serial.

| Função | Devolve | Observação |
|---|---|---|
| `HOJE()` | Data atual | Sem argumentos; muda quando a planilha é recalculada |
| `AGORA()` | Data e hora atuais | Sem argumentos; idem |
| `DIA(data)` | Dia do mês, de 1 a 31 | Extrai uma parte da data |
| `MÊS(data)` | Mês, de 1 a 12 | Número, e não o nome |
| `ANO(data)` | Ano com quatro algarismos | Extrai uma parte da data |
| `DATA(ano; mês; dia)` | Monta uma data | Evita ambiguidade de formato |

`HOJE` e `AGORA` usam o relógio do computador. Para registrar uma data que não mude, digite o valor na célula, sem usar função.

Dentro de fórmulas, escreva a data com uma referência a célula ou com `DATA`. Digitada solta, como `24/11/2026`, ela seria lida como duas divisões. Entre aspas, o formato internacional `"2026-11-24"` é reconhecido sem ambiguidade.

### Dia da semana

`=DIA.DA.SEMANA(data; tipo)` devolve um número que representa o dia da semana. O segundo argumento define a contagem.

| Tipo | Numeração | Domingo vale |
|---|---|---|
| 1 ou omitido | 1 (domingo) a 7 (sábado) | 1 |
| 2 | 1 (segunda) a 7 (domingo) | 7 |
| 3 | 0 (segunda) a 6 (domingo) | 6 |

Há outros tipos, de 11 a 17, que mudam o dia inicial. Como 24/11/2026 é uma terça-feira, `=DIA.DA.SEMANA(DATA(2026;11;24))` devolve **3**, e com tipo 2 devolve **2**. O argumento também pode ser um serial: `=DIA.DA.SEMANA(3)` trata 3 como 02/01/1900, uma terça-feira, e devolve 3.

> [!pegadinha]
> No padrão, a semana começa no **domingo**, que vale 1; a segunda-feira vale **2**. Só mude essa leitura se a fórmula informar o tipo.

> [!atencao] Texto não é data
> Se a função de data receber um texto que o Calc não reconhece como data, o resultado é o erro `#VALOR!`.

## Conceitos Avançados: Detetive, Gráficos e Exportação

### Ferramenta Detetive

O **Detetive**, no menu *Ferramentas*, desenha setas que mostram as ligações entre fórmulas. Dois conceitos sustentam a ferramenta, ilustrados com a fórmula `=B5*2` escrita em `D10`:

- **Precedente** é a célula usada pela fórmula: `B5` é precedente de `D10`.
- **Dependente** é a célula cuja fórmula usa outra: `D10` é dependente de `B5`.

A seta parte do precedente, marcado por um ponto, e aponta para o dependente.

```mermaid Sentido da seta do Detetive
flowchart LR
  P["B5: precedente"] -->|seta| D["D10: =B5*2, dependente"]
```

| Comando | Efeito | Atalho |
|---|---|---|
| **Rastrear precedentes** | Mostra as células que alimentam a célula ativa | `Shift+F9` |
| **Rastrear dependentes** | Mostra as fórmulas que usam a célula ativa | `Shift+F5` |
| **Rastrear erro** | Liga a célula com erro às precedentes que o causam | — |
| **Remover precedentes** ou **dependentes** | Apaga um nível de setas | — |
| **Remover todos os rastros** | Apaga todas as setas | — |
| **Marcar dados inválidos** | Destaca valores fora das regras de validação | — |

Materiais antigos indicam `Shift+F7` para precedentes; a ajuda atual traz `Shift+F9`. O Detetive só desenha: não altera valores, não corrige fórmulas e não protege células.

> [!pegadinha]
> Questões atribuem ao Detetive a função de **proteger** planilhas ou de verificar ortografia. Proteção é *Ferramentas > Proteger planilha*; o Detetive apenas **rastreia** relações entre células.

### Gráficos

Selecionados os dados, use **Inserir > Gráfico**. O **assistente** tem quatro etapas:

1. **Tipo de gráfico**: colunas, barras, pizza, área, linhas, dispersão XY, entre outros.
2. **Intervalo de dados**: quais células e se a primeira linha ou coluna traz rótulos.
3. **Série de dados**: ajuste do intervalo de cada série e das categorias.
4. **Elementos do gráfico**: título, subtítulo, nomes dos eixos e legenda.

O gráfico permanece ligado às células e se atualiza quando os valores mudam. A pizza serve a partes de um todo; linhas, a evolução no tempo; colunas, a comparação entre categorias.

### Exportação

**Arquivo > Exportar como > Exportar como PDF** gera um documento para distribuição. É possível escolher o que exportar, como a seleção ou todo o arquivo, e definir senhas e permissões para abertura, impressão, alteração e cópia.

## Atalhos de teclado do Calc

A tabela reúne os atalhos de **movimento e seleção**.

| Atalho | Ação |
|---|---|
| `Home` / `End` | Primeira célula da linha / última coluna com dados |
| `Ctrl+Home` | Célula `A1` |
| `Ctrl+End` | Última célula com dados da planilha |
| `Ctrl+setas` | Salta para a borda de um bloco de dados |
| `Shift+Home` / `Shift+End` | Seleciona até o início / fim dos dados da linha |
| `Alt+Page Up` / `Alt+Page Down` | Uma tela à esquerda / à direita |
| `Ctrl+Page Up` / `Ctrl+Page Down` | Planilha à esquerda / à direita |
| `Ctrl+Shift+Page Up` ou `Page Down` | Soma a planilha vizinha à seleção |
| `Ctrl+*` (teclado numérico) | Seleciona o bloco de dados em volta da célula ativa |
| `Enter` num intervalo selecionado | Desce uma célula dentro da seleção |

Os atalhos de **edição e recálculo** vêm a seguir.

| Atalho | Ação |
|---|---|
| `F2` | Editar a célula |
| `F4` | Alternar o tipo de referência |
| `F5` | Navegador |
| `F7` / `Ctrl+F7` | Ortografia / dicionário de sinônimos |
| `F9` | Recalcular fórmulas modificadas |
| `Ctrl+Shift+F9` | Recalcular todas as planilhas |
| `Ctrl+F1` | Exibir a anotação da célula |
| `Ctrl+F2` / `Ctrl+F3` | Assistente de funções / definir nomes |
| `F12` / `Ctrl+F12` | Agrupar / desagrupar |
| `Esc` | Cancelar a entrada em andamento |

Para a **formatação**, use `Ctrl` com os números da fileira superior do teclado, e não os do teclado numérico.

| Atalho | Formato aplicado |
|---|---|
| `Ctrl+1` | Abre Formatar células |
| `Ctrl+Shift+1` | Duas casas decimais e separador de milhar |
| `Ctrl+Shift+2` | Científico (exponencial) |
| `Ctrl+Shift+3` | Data |
| `Ctrl+Shift+4` | Moeda |
| `Ctrl+Shift+5` | Porcentagem com duas casas |
| `Ctrl+Shift+6` | Padrão |
| `Ctrl+F8` | Realce de valores |
| `F11` | Estilos |

> [!bizu]
> Nos formatos, o `4` lembra o cifrão (**moeda**) e o `5`, o símbolo de **porcentagem**, como na posição desses sinais no teclado americano.

## Mapa da seção

O quadro relaciona o problema à ferramenta.

| Preciso de | Ferramenta |
|---|---|
| Decidir entre resultados | SE, com E, OU e NÃO |
| Recortar ou padronizar texto | ESQUERDA, DIREITA, MAIÚSCULA, PRI.MAIÚSCULA |
| Juntar textos | CONCATENAR ou `&` |
| Data de hoje e partes de uma data | HOJE, AGORA, DIA, MÊS, ANO |
| Dia da semana | DIA.DA.SEMANA |
| Ver de onde vem um resultado | Detetive |
| Representar dados em figura | Inserir > Gráfico |

### Para fixar

- SE devolve um valor quando o teste é verdadeiro e outro quando é falso.
- E exige todas as condições; OU se satisfaz com uma; NÃO inverte.
- ESQUERDA e DIREITA extraem um caractere quando a quantidade é omitida.
- PRI.MAIÚSCULA põe maiúscula na primeira letra de cada palavra.
- Datas são números seriais, e o dia zero padrão é 30/12/1899.
- HOJE devolve só a data; AGORA, data e hora; ambas sem argumentos.
- Em DIA.DA.SEMANA sem tipo, domingo é 1 e sábado é 7.
- No Detetive, `Shift+F9` rastreia precedentes e `Shift+F5`, dependentes.
- O assistente de gráfico segue tipo, intervalo, séries e elementos.
- `Ctrl+Shift+4` aplica moeda, e `Ctrl+Home` leva a `A1`.
