---
id: "informatica/excel-erros-macros-analise"
titulo: "Excel: tipos de erro, macros e análise de dados"
objetivo: "Identificar a causa dos erros de fórmula, usar macros com segurança e preparar dados para análise no Excel."
materias: ["informatica"]
base: [{"aula": "informatica/a06", "paginas": "170-181"}]
edital: ["geral:7.2", "pcpe:2.2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-71, AGENTE-ESCRITA-03"
fontes: ["Microsoft. Funções do Excel (por categoria) — https://support.microsoft.com/pt-br/office/funções-do-excel-por-categoria-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb — consultado em 2026-11-02", "Microsoft. Função TAXA — https://support.microsoft.com/pt-br/office/taxa-função-taxa-9f665657-4a7e-4bb7-a030-83fc59e748ce — consultado em 2026-11-24"]
notas: "O material-base manda habilitar a guia Desenvolvedor pela Central de Confiabilidade, o que está errado (é em Personalizar Faixa de Opções); mantive o caminho certo."
costura: "feita"
origem: [{"trecho": "informatica/a06/s12", "partes": ["Diagnóstico e Resolução de Códigos de Erro no Excel", "Macros e Automação em Visual Basic for Applications (VBA)", "Integração de Dados Externos via Conexão ODBC", "Higienização e Análise Exploratória de Dados (AED)", "Questões Comentadas"]}]
blocos: [{"titulo": "Diagnóstico e Resolução de Códigos de Erro no Excel", "trecho": "informatica/a06/s12"}, {"titulo": "Macros e Automação em Visual Basic for Applications (VBA)", "trecho": "informatica/a06/s12"}, {"titulo": "Integração de Dados Externos via Conexão ODBC", "trecho": "informatica/a06/s12"}, {"titulo": "Higienização e Análise Exploratória de Dados (AED)", "trecho": "informatica/a06/s12"}]
---
Quando uma fórmula falha, o Excel responde com um código iniciado por `#`, e cada código aponta uma causa. Para repetir tarefas, o programa grava **macros**. Para trabalhar com bases grandes ou sujas, conecta-se a bancos de dados e oferece ferramentas de limpeza e de análise. As provas pedem a causa de cada erro, o formato de arquivo que guarda macros, os atalhos do ambiente de programação e o efeito de comandos como *Remover Duplicatas*. As descrições seguem o Excel do Microsoft 365 em português.

> [!objetivos]
> - Associar cada código de erro à sua causa e à correção.
> - Gravar, executar e salvar macros, reconhecendo o papel do VBA.
> - Explicar para que serve a conexão ODBC.
> - Tratar células vazias e registros duplicados antes de analisar os dados.

## Diagnóstico e Resolução de Códigos de Erro no Excel

Nomes digitados errado, referências perdidas ou tipos de dados incompatíveis impedem o cálculo. Nesses casos, o Excel mostra um código iniciado pelo caractere `#`.

Saber o que cada código significa permite corrigir a fórmula sem tentativa e erro.

O esquema reúne os códigos mais cobrados.

```mermaid Códigos de erro do Excel
flowchart TD
    E["Códigos de erro"] --> E1["#DIV/0!: divisor zero ou vazio"]
    E --> E2["#VALOR!: tipo de dado incompatível"]
    E --> E3["#REF!: referência de célula excluída"]
    E --> E4["#NOME?: nome não reconhecido"]
    E --> E5["#N/D: valor não localizado"]
    E --> E6["#NÚM!: número inválido"]
    E --> E7["#NULO!: interseção vazia"]
    E --> E8["#####: coluna estreita ou data negativa"]
```

### O Alerta Visual `#####`

A célula preenchida com cerquilhas (`#####`) não indica erro de escrita na fórmula. É um aviso de que o valor não pode ser exibido.

Existem duas causas fundamentais para o surgimento de `#####`:
1. **Largura insuficiente da coluna**: a célula abriga um número formatado, uma data ou um percentual cujo comprimento visual excede a largura física da coluna. Para corrigir, basta dar um clique duplo sobre a divisória direita do cabeçalho da coluna (AutoAjuste) ou arrastá-la manualmente para a direita.
2. **Datas ou horas com valores negativos**: no sistema padrão de datação do Excel (base 1900), o aplicativo não admite a exibição de datas ou horas negativas. Se uma subtração de horários resultar em número negativo, a célula apresentará `#####` indefinidamente, independentemente da largura da coluna.

### O Erro `#DIV/0!` (Divisão por Zero)

O código `#DIV/0!` aparece quando uma fórmula tenta dividir um número por zero ou aponta para uma célula que se encontra totalmente em branco ou sem conteúdo numérico.

No Excel, uma célula vazia é interpretada como número zero quando utilizada em operações puramente matemáticas. Portanto, se a fórmula `=A1/B1` for executada com a célula `B1` em branco, o programa acusará `#DIV/0!`.

Para evitar que o código apareça em relatórios, use funções lógicas:
- Utilizando a função `SEERRO`: `=SEERRO(A1/B1; 0)` ou `=SEERRO(A1/B1; "Não aplicável")`.
- Utilizando a função `SE`: `=SE(B1=0; "Pendente"; A1/B1)`.

> [!atencao]
> Uma célula em branco no divisor vale zero e gera `#DIV/0!`. `SEERRO` esconde qualquer erro, inclusive um nome digitado errado; teste o divisor com `SE` quando quiser tratar só a divisão por zero.

### O Erro `#VALOR!` (Incompatibilidade de Tipos)

O erro `#VALOR!` manifesta-se quando um operador aritmético recebe argumentos de tipos conflitantes ou quando uma função espera determinado tipo de dado e recebe outro incompatível.

Ocorre comumente nas seguintes situações:
- Tentar somar algebricamente um numeral com uma cadeia de texto puro: `=10 + "viatura"`.
- Fornecer um texto alfanumérico longo para uma função que exige rigorosamente valores lógicos ou matrizes numéricas.
- Informar um texto onde a função espera um número, como em `=RAIZ("abc")`.

Para evitar o erro `#VALOR!` em somatórios, recomenda-se utilizar funções nativas em vez de operadores diretos. A expressão `=SOMA(A1; B1)` ignora células que contenham textos, ao passo que a fórmula direta `=A1 + B1` retornará `#VALOR!` se `B1` contiver texto.

### O Erro `#REF!` (Referência Inválida)

O código `#REF!` avisa que a coordenada de célula referenciada pela fórmula foi excluída fisicamente da pasta de trabalho ou perdeu sua validade referencial.

Situações típicas geradoras de `#REF!`:
- O usuário cria a fórmula `=A1 + B1 + C1`. Em seguida, clica com o botão direito sobre o cabeçalho da coluna `B` e aciona a opção **Excluir**. A fórmula é imediatamente convertida para `=A1 + #REF! + C1`, resultando no erro permanente `#REF!`.
- Copiar e colar uma fórmula com referências relativas para uma posição que extrapolaria os limites da grade da planilha (por exemplo, copiar uma fórmula que referencia uma célula acima para a linha 1).

> [!pegadinha]
> Limpar o conteúdo de uma célula (pressionando a tecla `Delete`) não gera `#REF!`. Ao apagar o conteúdo, a célula continua existindo na coordenada e passa a valer zero. O erro `#REF!` só se manifesta quando a célula, linha ou coluna é **excluída estruturalmente** da grade (ou movida de forma a romper o apontamento).

### O Erro `#NOME?` (Termo Desconhecido)

O erro `#NOME?` informa que o Excel não reconheceu uma palavra da fórmula.

As causas mais frequentes envolvem:
1. **Erro de digitação no nome de uma função nativa**: digitar `=SOM(A1:A10)` em vez de `=SOMA(A1:A10)`, ou `=PROCVV(...)` em vez de `=PROCV(...)`.
2. **Omissão de aspas duplas em textos**: digitar `=SE(A1=Aprovado; 1; 0)` sem aspas em torno da palavra "Aprovado". O Excel assume que "Aprovado" é o nome de um intervalo nomeado inexistente na planilha e dispara `#NOME?`.
3. **Erros ortográficos em intervalos nomeados**: referenciar uma tabela pelo nome `TabelaVendas` quando o nome formalmente cadastrado no Gerenciador de Nomes é `TabVendas`.

Já a falta dos dois-pontos, como em `=SOMA(A1 A10)`, não gera `#NOME?`: o espaço é lido como operador de interseção, e o resultado é `#NULO!`.

### O Erro `#N/D` (Dado Não Disponível)

O identificador `#N/D` (*Não Disponível* ou *Not Available*) surge predominantemente em funções de pesquisa e referência, como `PROCV`, `PROCH`, `PROCX` e `CORRESP`.

Indica que o valor procurado não foi encontrado na área de consulta.

Para contornar o impacto visual do erro `#N/D`, o operador utiliza:
- A função específica `É.NÃO.DISP()` em testes lógicos.
- A função `SEERRO()` para capturar qualquer anomalia.
- O argumento nativo `se_não_encontrado` da função moderna `PROCX`: `=PROCX(F1; A1:A50; B1:B50; "Não cadastrado")`.

### Os Erros `#NÚM!` e `#NULO!`

- **`#NÚM!`**: indica argumento numérico inválido ou resultado fora dos limites do Excel. Ocorre em `=RAIZ(-25)` ou quando um cálculo por tentativas, como o da função `TAXA`, não chega a uma resposta em 20 iterações.
- **`#NULO!`**: aparece quando a fórmula pede a interseção de dois intervalos que não têm célula em comum. No Excel, o operador de interseção é o caractere de **espaço em branco**. A fórmula `=SOMA(A1:B2 C3:D4)` resulta em `#NULO!`, pois as áreas `A1:B2` e `C3:D4` não se tocam.

A tabela liga código, causa e correção.

| Código de Erro | Causa Primária | Cenário Prático Típico | Ação Corretiva Recomendada |
|---|---|---|---|
| `#####` | Largura estreita ou data negativa | Número longo ou hora negativa | Ajustar largura da coluna ou corrigir datação |
| `#DIV/0!` | Divisão por zero ou célula vazia | Denominador nulo em divisões | Tratar com `=SEERRO()` ou verificar divisor |
| `#VALOR!` | Tipo de dado conflitante | Adição direta de texto com número | Converter dados ou utilizar funções nativas |
| `#REF!` | Coordenada excluída da grade | Coluna ou linha deletada da planilha | Restaurar coluna ou reescrever fórmula |
| `#NOME?` | Termo nominal não reconhecido | Função digitada errada ou texto sem aspas | Corrigir nome da função ou inserir aspas |
| `#N/D` | Valor não localizado na matriz | Registro inexistente em `PROCV`/`CORRESP` | Utilizar tratamento ou cláusula alternativa |
| `#NÚM!` | Número inválido ou cálculo infinito | Raiz de negativo ou iteração divergente | Validar limites e sinais dos argumentos |
| `#NULO!` | Interseção geométrica vazia | Espaço entre intervalos que não se tocam | Substituir espaço por ponto e vírgula |

## Macros e Automação em Visual Basic for Applications (VBA)

Quem monta o mesmo relatório toda semana repete os mesmos cliques. A macro faz essa repetição por você, com menos erros e resultado padronizado.

### O Que É uma Macro?

Uma **Macro** é uma sequência gravada de comandos e instruções que executa automaticamente ações previamente definidas pelo usuário. Ela permite que uma sequência complexa de dezenas de cliques e formatações seja disparada instantaneamente por meio de um único atalho de teclado ou clique em um botão gráfico.

O fluxo vai da gravação à execução.

```mermaid Criação e execução de uma macro
flowchart TD
    M["Tarefa repetitiva"] --> G["Exibir a guia Desenvolvedor"]
    G --> R["Gravar Macro"]
    R --> A["Executar as ações"]
    A --> S["Parar Gravação"]
    S --> C["Excel gera o código VBA"]
    C --> E["Salvar como .xlsm"]
    E --> X["Executar por atalho ou botão"]
```

### A Guia Desenvolvedor e o Atalho `Alt + F11`

Por padrão de instalação do Microsoft Office, a guia **Desenvolvedor** vem **oculta** na Faixa de Opções e precisa ser ativada. 

Para torná-la visível:
1. Acesse o menu **Arquivo** > **Opções**.
2. Clique em **Personalizar Faixa de Opções**.
3. Na coluna de guias principais, marque a caixa de seleção correspondente à guia **Desenvolvedor** e confirme com **OK**.

No grupo **Código** da guia Desenvolvedor, o usuário encontra os botões:
- **Visual Basic**: abre o editor integrado de desenvolvimento. O atalho para abri-lo é **`Alt + F11`**.
- **Macros**: lista as macros gravadas na pasta de trabalho e permite executá-las, editá-las ou excluí-las (atalho **`Alt + F8`**).
- **Gravar Macro**: inicia a gravação passo a passo de todas as ações executadas na interface.
- **Usar Referências Relativas**: define se a macro atuará nas coordenadas físicas fixas da gravação ou em relação à célula ativa.

> [!bizu]
> Memorize os dois atalhos centrais da automação: `Alt + F11` abre o editor do Visual Basic (VBE), enquanto `Alt + F8` abre a janela para executar ou gerenciar macros existentes.

Ao iniciar a gravação, o Excel pede o **nome da macro** (sem espaços), uma **tecla de atalho** opcional, o **local de armazenamento** (esta pasta de trabalho, uma nova pasta ou a Pasta de Trabalho Pessoal de Macros) e uma descrição. Tudo o que for feito depois é registrado até o comando *Parar Gravação*.

### Segurança e modo de segurança

Macros podem carregar código malicioso. Por isso, o Excel controla a execução delas na **Central de Confiabilidade** (*Arquivo > Opções*), em *Configurações de Macro*. Habilite apenas macros de origem conhecida.

Se o Excel travar por causa de um suplemento ou arquivo de inicialização, é possível abri-lo em **modo de segurança**: mantenha a tecla `Ctrl` pressionada ao iniciar o programa, ou use o comando `excel.exe /safe`.

### O Formato de Arquivo para Macros: `.xlsm`

A extensão do arquivo mostra se ele pode guardar macros:

- **`.xlsx`**: formato padrão do Excel moderno. Suporta planilhas, tabelas, fórmulas e gráficos, mas **bloqueia compulsoriamente** o armazenamento de códigos de macro. Se um usuário gravar uma macro em uma planilha comum e salvá-la como `.xlsx`, o Excel exibirá um aviso enfático e **descartará definitivamente todo o código VBA gravado**.
- **`.xlsm`**: Pasta de Trabalho Habilitada para Macro do Excel. É o formato usual para guardar macros e módulos de VBA.
- **`.xlsb`**: Pasta de Trabalho Binária do Excel. Também aceita macros e apresenta carregamento acelerado para matrizes de dados de grande porte.

> [!pegadinha]
> Um item clássico afirma que o formato padrão `.xlsx` preserva macros. Está errado. Para guardar macros, salve em um formato habilitado, como `.xlsm` ou `.xlsb`.

### O Ambiente Visual Basic for Applications (VBA)

Quando uma macro é gravada ou editada, o Excel converte as ações do usuário na linguagem de programação **VBA** (*Visual Basic for Applications*), uma variante do Visual Basic adaptada para automatizar os softwares do pacote Microsoft Office.

Ao pressionar `Alt + F11`, o usuário é apresentado ao ambiente VBE (*Visual Basic Editor*), composto por três áreas principais:

O esquema mostra as áreas do editor.

```mermaid Áreas do editor VBA
flowchart TD
    VBE["Ambiente VBE (Alt + F11)"] --> PE["Project Explorer"]
    VBE --> PW["Properties Window"]
    VBE --> CW["Code Window"]
    PE --> PE1["Pastas, planilhas e módulos"]
    PW --> PW1["Propriedades do item selecionado"]
    CW --> CW1["Código dos procedimentos Sub e Function"]
```

1. **Project Explorer**: painel hierárquico com pastas, abas de planilha e a pasta `Módulos` com os scripts de macro.
2. **Properties Window**: janela para configurar atributos visuais e operacionais de formulários e componentes.
3. **Code Window**: editor textual onde rotinas delimitadas por `Sub` e `End Sub` são escritas.

O VBA é uma linguagem de programação: tem variáveis, laços (`For...Next`), condições (`If...Then`) e caixas de diálogo (`MsgBox` e `InputBox`). Fórmulas calculam dentro das células; o VBA também formata, cria relatórios e interage com o usuário.

> [!exemplo]
> Uma macro simples pode ser escrita assim no editor: um procedimento que começa em `Sub Destacar()`, contém a instrução que pinta a seleção e termina em `End Sub`. Atribuída a um botão, ela repete a formatação com um clique.

## Integração de Dados Externos via Conexão ODBC

Grandes volumes de dados costumam ficar em um **Sistema Gerenciador de Banco de Dados** (SGBD), o programa que armazena e controla as bases, como Oracle, PostgreSQL, Microsoft SQL Server ou MySQL.

Para analisar esses dados sem digitá-los de novo, o Excel pode usar a tecnologia **ODBC**.

O esquema mostra o caminho entre a planilha e o banco.

```mermaid Caminho da conexão ODBC
flowchart LR
    A["Microsoft Excel"] <-->|Driver ODBC Padronizado| B["Gerenciador de Driver ODBC"]
    B <-->|Rede / TCP-IP| C["Banco de Dados Corporativo"]
```

### O Que É a Conectividade ODBC?

**ODBC** (*Open Database Connectivity*) é uma interface padronizada, lançada pela Microsoft, que permite a um aplicativo acessar bancos de dados de fabricantes diferentes.

A ligação depende de um **driver** do banco instalado no computador. Com ele, o Excel envia consultas, em geral em linguagem SQL, e recebe as tabelas para análise.

### Benefícios Operacionais da Conexão ODBC

- **Dados na origem**: a planilha consulta o banco sem que alguém precise copiar os registros à mão.
- **Atualização Dinâmica**: na guia **Dados**, o botão **Atualizar Tudo** (`Ctrl + Alt + F5`) sincroniza os números com a base remota.
- **Integração com Power Query**: no Excel moderno, o grupo **Obter e Transformar Dados** permite filtrar e transformar dados antes da carga na planilha.

## Higienização e Análise Exploratória de Dados (AED)

Dados recém-coletados costumam ter campos vazios, registros repetidos e grafias diferentes. Analisar sem corrigir isso leva a conclusões erradas.

A esse processo inicial dá-se o nome de **higienização** (*data cleaning*), etapa preparatória indispensável para a **Análise Exploratória de Dados** (AED ou *Exploratory Data Analysis - EDA*).

O fluxo mostra a ordem usual do trabalho.

```mermaid Limpeza e análise exploratória
flowchart LR
    A["Dados Brutos Incompletos"] --> B["Tratar células vazias"]
    B --> C["Remover duplicatas"]
    C --> D["Estatística descritiva"]
    D --> E["Tabelas dinâmicas e gráficos"]
```

### Tratamento de Células Vazias e Incompletas

Registros nulos ou em branco comprometem cálculos de médias aritméticas e filtros consolidados. O Excel oferece ferramentas dedicadas para localizar e tratar essas ocorrências:

1. **Localização Rápida**: por meio do atalho `Ctrl + G` (comando *Ir Para*), clicando no botão **Especial** e marcando a opção **Em branco**. O Excel seleciona simultaneamente todas as células vazias da tabela. Digitando um valor e confirmando com `Ctrl + Enter`, todas recebem o mesmo conteúdo.
2. **Funções Lógicas e Estatísticas**:
   - `=ÉCÉL.VAZIA(célula)`: retorna `VERDADEIRO` se a coordenada especificada estiver completamente sem dados.
   - `=CONTAR.VAZIO(intervalo)`: totaliza a quantidade de células vazias dentro de uma matriz delimitada.
3. **Filtragem por Vazios**: os filtros de coluna incluem a opção "(Vazias)" na lista de seleção, o que isola os registros incompletos.
4. **Formatação Condicional**: uma regra com a fórmula `=ÉCÉL.VAZIA(A2)` colore as células sem conteúdo.
5. **Substituição por fórmula**: `=SE(A2=""; "Sem registro"; A2)` mostra um texto padrão em outra coluna quando A2 está vazia.

### Identificação e Remoção de Registros Duplicados

Um mesmo registro lançado duas vezes infla somas e contagens.

Há várias formas de tratar duplicidades:
- **Identificação Visual via Formatação Condicional**: na guia Página Inicial, o comando *Regras de Realce das Células > Valores Duplicados* pinta as células com registros repetidos com fundo colorido, permitindo auditoria visual antes da exclusão física.
- **Exclusão Definitiva via Ferramenta Nativa**: na guia **Dados**, grupo Ferramentas de Dados, o botão **Remover Duplicatas** abre uma caixa de diálogo na qual o usuário seleciona quais colunas devem ser comparadas para atestar a identidade de um registro. O programa apaga as repetições posteriores, mantém a primeira ocorrência e informa quantas linhas foram removidas e quantas restaram.
- **Contagem com CONT.SE**: `=CONT.SE(A:A; A2)` maior que 1 mostra que o valor de A2 se repete.
- **Primeira ocorrência**: `=SE(CONT.SE(A$2:A2; A2)=1; "Único"; "Repetido")`, copiada para baixo, marca como único só o primeiro aparecimento. Depois, basta filtrar.
- **Tabela dinâmica**: colocando o mesmo campo em Linhas e em Valores, com contagem, os itens com total maior que 1 são repetidos.

> [!atencao]
> *Remover Duplicatas* **exclui** dados; o filtro e a formatação condicional apenas os escondem ou destacam. Confira as colunas escolhidas antes de confirmar.

### Padronização e relacionamento de dados

Antes da análise, `ARRUMAR` retira espaços excedentes e `SUBSTITUIR` troca caracteres indesejados. Funções como `ESQUERDA`, `DIREITA` e `DATA` ajudam a separar e a converter conteúdos. Para juntar informações de tabelas diferentes, usam-se funções de pesquisa, como `PROCV`, ou o **Power Query**, que importa, transforma e combina fontes externas.

### Métodos de Análise Exploratória de Dados (AED)

Com os dados limpos, a análise exploratória resume e mostra o comportamento deles:

- **Medidas de Tendência Central**: cálculo de `=MÉDIA()` e `=MED()` para compreender o centro da distribuição. Em distribuições assimétricas com valores extremos discrepantes (outliers), a mediana representa melhor o valor típico que a média.
- **Medidas de Dispersão**: uso de `=DESVPAD.A()` e `=DESVPAD.P()` para apurar a variabilidade em torno da média amostral.
- **Segmentação por Tabelas Dinâmicas**: cruzamento multifatorial instantâneo de categorias para identificar tendências e variações por época.
- **Representação Gráfica Diagnóstica**: geração de histogramas para visualizar a frequência dos dados em classes uniformes e diagramas de caixa (boxplots) para identificar visualmente discrepâncias e valores atípicos.

## Mapa da seção

A tabela resume os pontos cobrados de cada assunto.

| Assunto | Ponto central | Onde ou como |
| --- | --- | --- |
| Erros | Cada código indica uma causa | Célula com a fórmula |
| Macro | Grava e repete ações | Guia Desenvolvedor, `Alt + F8` |
| VBA | Linguagem das macros | Editor aberto com `Alt + F11` |
| Formatos | `.xlsx` não guarda macros | Usar `.xlsm` ou `.xlsb` |
| ODBC | Acesso a bancos de dados | Exige driver |
| Células vazias | Localizar e tratar | Ir Para Especial, filtro, funções |
| Duplicatas | Identificar ou excluir | Formatação, `CONT.SE`, Remover Duplicatas |
| Análise exploratória | Resumir e visualizar | Funções, tabela dinâmica, gráficos |

### Para fixar

- `#DIV/0!` indica divisão por zero ou por célula vazia.
- `#VALOR!` indica tipo de argumento inadequado; `#NOME?`, nome não reconhecido.
- `#REF!` surge quando a célula referenciada é excluída, e não quando o conteúdo é apagado.
- `#N/D` informa que o valor procurado não foi encontrado.
- `#NULO!` resulta de interseção sem células em comum; `#####` pede coluna mais larga ou indica data negativa.
- `Alt + F11` abre o editor do VBA e `Alt + F8` abre a lista de macros.
- Salvar em `.xlsx` descarta as macros.
- A conexão ODBC liga o Excel a bancos de dados por meio de um driver.
- *Remover Duplicatas* exclui as repetições e mantém a primeira ocorrência.
