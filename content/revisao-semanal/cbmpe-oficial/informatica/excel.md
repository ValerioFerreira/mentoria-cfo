---
tema: "informatica/excel"
titulo: "Microsoft Excel"
disciplina: "informatica"
paginas: 2.75
secoes: ["informatica/excel-funcoes-matematicas-estatisticas", "informatica/excel-formulas-referencias", "informatica/excel-navegacao-impressao-pagina-inicial", "informatica/excel-guias-inserir-dados", "informatica/excel-interface-arquivos", "informatica/excel-graficos-filtros-tabelas-dinamicas", "informatica/excel-funcoes-financeiras", "informatica/excel-funcoes-logicas-texto-data", "informatica/excel-versoes", "informatica/excel-funcoes-pesquisa", "informatica/excel-auditoria-validacao-consolidacao", "informatica/excel-erros-macros-analise"]
---
```mapa
Microsoft Excel
- Interface e arquivos → 1
  - 1.048.576 linhas × 16.384 colunas (XFD)
  - .xlsx sem macros; .xlsm com macros !pegadinha
- Página Inicial e impressão → 2
  - Alt+= AutoSoma !decorar
  - mesclar guarda só a célula superior esquerda
- Fórmulas e referências → 3
  - : até; ; e; espaço interseção !cai
  - F4: $A$1, A$1, $A1, A1
- Funções → 4–6 e quadro de busca
  - INT × TRUNCAR nos negativos !cai
  - PROCX e ÍNDICE+CORRESP buscam à esquerda
  - SOMASE soma no fim; SOMASES no começo !pegadinha
  - PROCV busca na 1ª coluna
- Guias e análise → 7
  - F9 recalcula tudo; Shift+F9 a planilha
  - Ctrl+E preenchimento relâmpago
- Erros, auditoria e macros → 8
  - #REF! = célula excluída
  - só o estilo Parar bloqueia na validação
```

### Interface e formatos
A **barra de título** traz o nome do arquivo, a pesquisa e o Salvamento Automático (OneDrive); a de **acesso rápido** é personalizável. O arquivo é a **pasta de trabalho**; cada folha interna é uma **planilha** (`Shift+F11` insere outra). Cada planilha tem **1.048.576 linhas** e **16.384 colunas** (de A a **XFD**). A **Caixa de Nome** mostra a célula ativa e nomeia intervalos; a **Barra de Fórmulas** mostra a fórmula, enquanto a célula mostra o resultado. **Faixa de Opções**: guias, grupos e comandos (`Ctrl+F1` recolhe). A guia **Arquivo** abre o **Backstage**: salvar, exportar em PDF ou XPS (formato de documento fixo da Microsoft, semelhante ao PDF) e **Criptografar com Senha** (senha para abrir). **Formatos**: `.xlsx` é o padrão e **não guarda macros**; `.xlsm` guarda macros (VBA, *Visual Basic for Applications*); `.csv` é texto puro com valores separados (ponto e vírgula no Brasil) e perde fórmulas, formatação, gráficos e abas extras.

### Página Inicial, seleção e impressão
**Ponteiro**: cruz branca seleciona; seta de quatro pontas move; cruz preta fina (alça) preenche; seta dupla na divisa redimensiona. **Seleção**: `Shift` + clique pega o bloco contínuo; `Ctrl` + cliques, células alternadas; `Shift+Espaço` a linha; `Ctrl+Espaço` a coluna; `Ctrl+T` a planilha toda. A **barra de status** mostra o modo (Pronto, Digite, **Edita** com `F2`, Aponte) e, ao selecionar números, média, contagem e soma (sem gravar nada). **Colar Especial** (`Ctrl+Alt+V`): **Valores** troca fórmulas pelos resultados; **Transpor** troca linhas por colunas. **Mesclar e Centralizar** une células e guarda só o dado da **superior esquerda**. `Alt+=` insere a **AutoSoma**; `Ctrl+Shift+%` formata como porcentagem. Impressão: **Definir Área de Impressão** imprime só o bloco marcado; **Imprimir Títulos** repete linhas e colunas de cabeçalho em todas as folhas; as linhas de grade só saem se a opção Imprimir estiver marcada (Layout da Página).

### Fórmulas, operadores e referências !cai !wide
Fórmula começa com `=`; texto vai entre aspas duplas (sem elas, `#NOME?`); **constante** é valor digitado, que não recalcula. **Operadores**: `:` intervalo contínuo ("até": `A1:A10` = 10 células); `;` união ("e": `A1;A10` = 2 células); **espaço** = interseção (célula comum a dois intervalos); `&` junta textos; `<>` é "diferente de"; comparações devolvem VERDADEIRO ou FALSO. **Ordem**: parênteses, operadores de referência, negação (sinal de menos), `%`, `^`, `*` e `/`, `+` e `-`, `&`, comparação; mesmo nível, da esquerda para a direita: `=2+3*4` → 14; `=(2+3)*4` → 20. `A:A` é a coluna A inteira e `1:1`, a linha 1; dois números arrastados pela alça continuam a progressão (1 e 3 → 5, 7). Outra planilha: `=Plan2!A1` (no Calc, `Plan2.A1`).

| Referência | Ao copiar a fórmula | `F4` (ciclo) |
|---|---|---|
| `A1` relativa | linha e coluna mudam com o deslocamento (`=A1` em B1 copiada para B2 vira `=A2`) | 1º toque → `$A$1` |
| `$A$1` absoluta | nada muda | 2º toque → `A$1` |
| `A$1` mista | só a coluna muda (linha travada) | 3º toque → `$A1` |
| `$A1` mista | só a linha muda (coluna travada) | 4º toque → volta a `A1` |

### Funções matemáticas !wide
| Função | Exemplo → resultado | Regra |
|---|---|---|
| `ABS` | `=ABS(-9)` → 9 | tira o sinal |
| `ARRED` | `=ARRED(2,567;2)` → 2,57; `=ARRED(178;-1)` → 180 | casas negativas arredondam à esquerda da vírgula |
| `INT` × `TRUNCAR` | `=INT(-3,55)` → −4; `=TRUNCAR(-3,55)` → −3 | INT vai ao inteiro **abaixo**; TRUNCAR só **corta** |
| `PAR` / `ÍMPAR` | `=PAR(-3)` → −4; `=ÍMPAR(2)` → 3 | arredondam afastando do zero |
| `MOD` | `=MOD(10;3)` → 1; `=MOD(10;-3)` → −2 | resto da divisão, com o **sinal do divisor** |
| `FATORIAL`, `FATDUPLO` | `=FATORIAL(4)` → 24; `=FATDUPLO(6)` → 6 × 4 × 2 = 48 | FATDUPLO multiplica de 2 em 2 (`=FATDUPLO(7)` → 105) |
| `RAIZ`, `POTÊNCIA` | `=RAIZ(81)` → 9; `=POTÊNCIA(3;4)` → 81 | `POTÊNCIA(3;4)` = `3^4` |
| `SOMAQUAD` | `=SOMAQUAD(5;6)` → 25 + 36 = 61 | soma dos quadrados, não o quadrado da soma |
| `SOMASE` | `=SOMASE(A2:A10;"Oeste";B2:B10)` | intervalo de soma **por último** e opcional (sem ele, soma o próprio intervalo testado) |
| `SOMASES` | `=SOMASES(B2:B10;A2:A10;"Oeste";C2:C10;">5")` | intervalo de soma **primeiro** e obrigatório; todas as condições |

`;` separa argumentos e função sem argumento mantém os parênteses: `=HOJE()`, `=PI()`.

### Funções estatísticas e de pesquisa !cai
`CONT.NÚM` conta números e datas; `CONT.VALORES`, toda célula não vazia; `CONT.SE(B2:B20;">=18")` conta pelo critério; `CONT.SES` exige todos os critérios. `MÉDIA` ignora texto e vazias, mas **inclui o zero**; `MÉDIAA` trata texto como zero. Com 2, 4, 4 e 10: média 5, **mediana** (`MED`, valor central da lista ordenada) 4, **moda** (`MODO`, o mais repetido) 4; sem repetição, `MODO` dá `#N/D`. `MAIOR(dados;k)` e `MENOR(dados;k)` trazem o k-ésimo; com k = 1 equivalem a `MÁXIMO` e `MÍNIMO`. **PROCV**(valor; matriz; índice da coluna; `FALSO`): busca o valor na **1ª coluna** da matriz e devolve a coluna de número índice, contada dentro da matriz; `FALSO` = exata; omitido = aproximada (exige ordem crescente); não procura à esquerda.

### Funções lógicas, de texto, de data e financeiras !cai
`=SE(teste;se_verdadeiro;se_falso)`; `E` exige todas as condições e `OU`, ao menos uma; `SEERRO(fórmula;valor)` troca o erro por outro valor. Texto: `&` ou `CONCATENAR` juntam; `ESQUERDA`, `DIREITA`, `EXT.TEXTO` recortam; `PRI.MAIÚSCULA("joao silva")` → "Joao Silva" (inicial de cada palavra maiúscula, o resto minúsculo); Data: `HOJE()` dá a data e `AGORA()` data e hora; `DIA`, `MÊS`, `ANO` decompõem; `=DATA(ano;mês;dia)` monta a data e ajusta o excesso (`=DATA(2025;14;1)` → 01/02/2026); a data é um **número de série**, e o 1 é 01/01/1900; `DIA.DA.SEMANA` dá o número do dia (domingo = 1). **Financeiras**: `VF` (valor futuro: quanto terei), `VP` (valor presente: quanto vale hoje), `PGTO` (parcela), `TAXA`, `NPER` (número de períodos). Dinheiro que **sai** é negativo e o que **entra**, positivo; taxa e períodos na **mesma unidade** de tempo; `tipo` 0 = pagamento no fim do período, 1 = no início.

### Guias Inserir, Layout, Fórmulas e Dados
**Inserir**: **Tabela Dinâmica** (resume e cruza dados sem fórmulas, nas áreas Filtros, Linhas, Colunas e Valores; atualiza com `Alt+F5` ou **Atualizar Tudo**, `Ctrl+Alt+F5`); **Minigráficos** (Linha, Coluna, Ganhos e Perdas, dentro de uma célula); Link (`Ctrl+K`). **Layout da Página**: Temas (cores, fontes, efeitos) e opção de imprimir linhas de grade. **Fórmulas**: **Mostrar Fórmulas** (`` Ctrl+` ``) exibe as fórmulas no lugar dos resultados, sem alterar dados; `F9` recalcula a **pasta inteira** e `Shift+F9` só a **planilha ativa**. **Dados**: **Tipos de Dados** liga textos a dados on-line (Ações, Geografia, Moedas); **Preenchimento Relâmpago** (`Ctrl+E`) completa a coluna a partir de um padrão digitado; **Subtotal** exige a coluna ordenada antes; **Classificar** muda a posição das linhas; **Filtro** (`Ctrl+Shift+L`) oculta linhas sem apagar. **Modo de segurança** (sem suplementos): segurar `Ctrl` ao abrir o Excel ou `excel.exe /safe`.

### Erros, auditoria e macros
**Erros**: `#DIV/0!` divisão por zero ou célula vazia; `#VALOR!` tipo errado; `#NOME?` função escrita errado ou texto sem aspas; `#REF!` célula referenciada **excluída** (apagar só o conteúdo não gera o erro); `#N/D` valor procurado não encontrado; `#NÚM!` número inválido; `#####` coluna estreita ou data negativa. **Auditoria** (guia Fórmulas): **Rastrear Precedentes** mostra as células que alimentam a fórmula; **Rastrear Dependentes**, as fórmulas que usam a célula; **Validação de Dados** (guia Dados) restringe a digitação: só o estilo **Parar** bloqueia (Aviso e Informações deixam manter); **Circular Dados Inválidos** destaca o que já estava fora da regra. **Macro** grava e repete ações: `Alt+F8` lista as macros e `Alt+F11` abre o editor do VBA; salvar em `.xlsx` descarta as macros. A guia **Desenvolvedor** vem oculta: Arquivo > Opções > **Personalizar Faixa de Opções** > marcar Desenvolvedor.

### Quadro: funções de busca e gráficos
| Recurso | Exemplo → resultado | Regra |
|---|---|---|
| `PROCX` | `=PROCX("Silva";C2:C100;A2:A100;"Não cadastrado")` | procura em uma coluna e devolve de outra, **inclusive à esquerda**; exata por padrão; 4º argumento = texto se não achar |
| `ÍNDICE` + `CORRESP` | `=ÍNDICE(A2:A100;CORRESP("Silva";C2:C100;0))` | CORRESP dá a **posição** (0 = exata); ÍNDICE devolve o **conteúdo** nessa posição; busca à esquerda |
| `ESCOLHER` | `=ESCOLHER(2;"Ouro";"Prata";"Bronze")` → Prata | devolve o item de número indicado na lista |
| `ÚNICO` | `=ÚNICO(A1:A10)` | lista os valores **sem repetição** e se espalha (*derrama*) pelas células abaixo; Microsoft 365 e Excel 2021 |

**Gráficos**: colunas ou barras **comparam** categorias; linhas, **tendência no tempo**; pizza, **proporção do todo** (uma só série); dispersão (X, Y), **relação** entre duas variáveis.

### Quadro: grupos das guias do Excel
| Guia | Grupos (comandos que mais caem) |
|---|---|
| Página Inicial | Área de Transferência · Fonte · Alinhamento · Número · **Estilos** (**Formatação Condicional**, **Formatar como Tabela**, Estilos de Célula) · Edição (AutoSoma, Classificar e Filtrar, Localizar) |
| Fórmulas | **Biblioteca de Funções** (Inserir Função `Shift+F3`, AutoSoma) · **Nomes Definidos** (Gerenciador de Nomes `Ctrl+F3`) · **Auditoria de Fórmulas** (rastrear, Mostrar Fórmulas) · Cálculo (automático ou manual) |
| **Dados** | **Obter e Transformar Dados** (Power Query) · **Tipos de Dados** · **Classificar e Filtrar** · **Ferramentas de Dados** (Texto para Colunas, Preenchimento Relâmpago, Remover Duplicadas, Validação, Consolidar) · Previsão (Teste de Hipóteses) · **Estrutura de Tópicos** (Agrupar, Desagrupar, Subtotal) |
| Revisão | **Revisão de Texto** (Ortografia `F7`, Dicionário de Sinônimos, **Estatísticas da Pasta de Trabalho**) · **Proteger** (Proteger Planilha, Proteger Pasta de Trabalho) |
| Exibir | Modos de Exibição · Zoom · Janela (**Congelar Painéis**) · Macros |

**Classificar** (guia Dados) ordena pelo campo **Classificar em**: Valores da Célula, Cor da Célula, Cor da Fonte ou Ícone de Formatação Condicional.

### Não confunda
- **INT × TRUNCAR**: iguais nos positivos; nos negativos INT desce (−3,55 → −4) e TRUNCAR corta (−3).
- **SOMASE × SOMASES**: no SOMASE o intervalo de soma vem por último e é opcional; no SOMASES vem primeiro e é obrigatório.
- **`:` × `;`**: `=SOMA(A1:A10)` soma dez células; `=SOMA(A1;A10)` soma duas.
- **PROCV × PROCX**: PROCV só busca para a direita da 1ª coluna; PROCX busca em qualquer direção.
- **F9 × Shift+F9**: F9 recalcula toda a pasta de trabalho; Shift+F9, só a planilha ativa.
- **Referência relativa × absoluta**: a relativa se ajusta ao copiar; a absoluta (`$A$1`) fica fixa.
- **.xlsx × .xlsm × .csv**: .xlsx é o padrão sem macros; .xlsm guarda macros; .csv é texto puro e perde fórmulas e formatação.
