---
tema: "informatica/calc"
titulo: "LibreOffice Calc"
disciplina: "informatica"
paginas: 1.8
secoes: ["informatica/calc-funcoes-logicas-texto-data-detetive", "informatica/calc-interface-menus", "informatica/calc-funcoes-matematicas", "informatica/calc-formulas-referencias", "informatica/calc-funcoes-estatisticas-pesquisa"]
---
```mapa
LibreOffice Calc
- Programa e menus → 1, 2
  - planilha livre, formato .ods
  - Detetive e Proteger planilha em Ferramentas !cai
- Fórmulas → 2
  - outra planilha: Planilha2.A1 !pegadinha
  - =-3^2 dá 9
- Atalhos → 3
  - Ctrl+F2 Assistente de funções !decorar
  - Ctrl+M limpa formatação direta
- Funções → 4, 5
  - SE com E, OU, NÃO !cai
  - PROCV na coluna, PROCH na linha
  - MED mediana, MODO moda, MOD resto !pegadinha
- Detetive e gráfico → 6
  - Shift+F9 precedentes, Shift+F5 dependentes !cai
  - assistente: tipo, intervalo, séries, elementos
```

### Menus do Calc !cai
| Menu | Comandos típicos |
|---|---|
| Arquivo | Novo, Abrir, Salvar, Exportar como PDF, Imprimir, Assinaturas digitais |
| Editar | Desfazer, Colar especial, Selecionar tudo, **Localizar e substituir**, Registro de alterações |
| Exibir | barras, cabeçalhos, **congelar** linhas e colunas, quebra de página, zoom |
| Inserir | imagem, **gráfico**, tabela dinâmica, função, anotação, hiperlink |
| Formatar | limpar formatação direta, células, **mesclar**, formatação condicional |
| Estilos | estilos de célula e de página |
| **Planilha** | inserir e excluir células, linhas, colunas e planilhas; renomear; preencher |
| **Dados** | **ordenar**, **autofiltro**, subtotais, **tabela dinâmica**, **validação**, consolidar, texto para colunas |
| **Ferramentas** | ortografia, autocorreção, atingir meta, **Detetive**, **Proteger planilha**, macros, opções |
| Janela / Ajuda | janelas abertas / ajuda (`F1`) |

**Proteger planilha** impede mudar as células protegidas, com senha opcional e liberação de ações (selecionar células, inserir ou excluir linhas e colunas).

### Programa, fórmulas e referências !wide
O **Calc** é a planilha do LibreOffice, software **livre**. Formato nativo `.ods` (ODF, *OpenDocument Format*, padrão aberto); abre e salva `.xlsx` do Excel e exporta PDF. Cada planilha tem 1.048.576 linhas e 16.384 colunas (até `XFD`). A **Caixa de nome** mostra a célula ativa; a **Linha de entrada**, a fórmula; o botão `fx` abre o Assistente de funções. Fórmula começa com `=`; texto vai entre aspas (sem elas, erro `#NOME?`); `;` separa argumentos e `:` é "até": `=SOMA(A1:A10)` soma 10 células, `=SOMA(A1;A10)` soma 2. **Interseção** `!`: só as células comuns aos dois blocos (`=SOMA(A1:B4!B3:C6)` soma B3 e B4). **União** `~`: junta os dois blocos numa referência só (`=SOMA(A1:A3~C1:C3)` soma as seis células). No Calc, `=-3^2` dá **9** (o sinal vem antes da potência). `$` fixa a referência ao copiar e `F4` alterna relativa, absoluta e mista. **Outra planilha**: `=Planilha2.A1` (ponto; no Excel, `Planilha2!A1`). **Alça de preenchimento** (quadradinho no canto da seleção): arrastada, copia a fórmula; com dois números selecionados, continua a progressão (2 e 4 → 6, 8).

### Atalhos do Calc !cai
| Atalho | Ação |
|---|---|
| `F2` | editar a célula |
| `Ctrl+F2` | Assistente de funções |
| `Ctrl+H` | Localizar e substituir |
| `Ctrl+X` / `Ctrl+C` / `Ctrl+V` | cortar / copiar / colar |
| `Ctrl+1` | Formatar células |
| `Ctrl+M` | limpar formatação direta (mantém dados e estilo) |
| `Ctrl+F8` | **realce de valores**: texto preto, números azuis, fórmulas verdes (só na tela) |
| `Ctrl+Home` | vai à célula A1 |
| `Ctrl+Shift+4` / `Ctrl+Shift+5` | moeda / porcentagem |
| `F9` | recalcular |

### Funções lógicas, de texto, de data e de busca !wide
| Função | Exemplo → resultado | Regra |
|---|---|---|
| SE, E, OU, NÃO | `=SE(B2>=7;"Aprovado";"Reprovado")`, B2 = 7,5 → Aprovado | E exige todas; OU, uma; NÃO inverte |
| ESQUERDA, DIREITA, PRI.MAIÚSCULA, `&` | `=DIREITA("Caruaru";4)` → uaru; `=PRI.MAIÚSCULA("serra talhada")` → Serra Talhada | sem a quantidade, extrai 1 caractere; `&` e CONCATENAR juntam textos |
| HOJE, AGORA, DIA, MÊS, ANO | `=HOJE()` → data; `=AGORA()` → data e hora | sem argumentos; data é número serial (dia zero 30/12/1899) |
| DIA.DA.SEMANA | 24/11/2026, terça → 3 | sem tipo: domingo 1 a sábado 7 |
| PROCV | `=PROCV("P30";B2:D5;3;FALSO)` → valor da 3ª coluna da linha de P30 | procura na **1ª coluna** da matriz; o **3** é o número da coluna devolvida, contado dentro da matriz; FALSO = exata |
| PROCH | `=PROCH("Mar";A1:F3;2;FALSO)` | procura na **1ª linha** e devolve a linha 2, na mesma coluna |

### Funções matemáticas e estatísticas !wide
| Função | Exemplo → resultado | Regra |
|---|---|---|
| ABS | `=ABS(-18)` → 18 | valor sem sinal |
| SOMAQUAD | `=SOMAQUAD(3;4)` → 9 + 16 = 25 | soma dos quadrados (não `(3+4)^2` = 49) |
| MDC | `=MDC(24;36)` → 12 | máximo divisor comum |
| TETO | `=TETO(23;5)` → 25 | sobe ao múltiplo indicado |
| MOD | `=MOD(29;6)` → 5; `=MOD(-7;3)` → 2 | resto, com o sinal do divisor |
| CONT.SE | `=CONT.SE(B2:B6;">=35")` → quantas células têm 35 ou mais | critério entre aspas |
| MED / MODO | {9, 6, 15, 6, 14}: mediana 9; moda 6 | MED ordena e pega o central; MODO, o mais repetido (empate: o menor) |
| MÁXIMO, MÍNIMO / MAIOR, MENOR | `=MAIOR(D1:D6;2)` → 2º maior | MÁXIMO e MÍNIMO dão o maior e o menor; em MAIOR e MENOR o 2º argumento é a **posição** k |

### Detetive, gráfico e tabela dinâmica
O **Detetive** (Ferramentas) só desenha setas; não altera nem protege. **Precedente** é a célula que a fórmula usa; **dependente**, a fórmula que a usa. `Shift+F9` rastreia precedentes; `Shift+F5`, dependentes. **Inserir > Gráfico** abre o assistente: tipo, intervalo, séries e elementos (título, eixos, legenda). **Tabela dinâmica** (Dados ou Inserir > Tabela dinâmica) resume uma base grande, cruzando campos em linhas, colunas e totais.

### Não confunda
- **Calc × Excel**: outra planilha é `Planilha2.A1` no Calc e `Planilha2!A1` no Excel (no Calc, `!` é interseção).
- **Interseção × união**: `!` pega só as células comuns aos dois blocos; `~` soma os dois blocos inteiros.
- **MED × MODO × MOD**: MED é mediana; MODO, moda; MOD, resto da divisão.
- **PROCV × PROCH**: PROCV procura na primeira coluna; PROCH, na primeira linha.
- **INT × TRUNCAR**: nos negativos, INT desce ao inteiro de baixo (−6,3 → −7) e TRUNCAR só corta (−6).
