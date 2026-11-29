---
id: "informatica/excel-graficos-filtros-tabelas-dinamicas"
titulo: "Excel: gráficos, formatação condicional, filtros e tabelas dinâmicas"
objetivo: "Escolher o gráfico adequado e aplicar formatação condicional, classificação, filtros e tabelas dinâmicas no Excel."
materias: ["informatica"]
base: [{"aula": "informatica/a06", "paginas": "137-151"}]
edital: ["geral:7.2", "pcpe:2.2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-71, AGENTE-ESCRITA-03"
fontes: ["Microsoft. Funções do Excel (por categoria) — https://support.microsoft.com/pt-br/office/funções-do-excel-por-categoria-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb — consultado em 2026-11-02", "Microsoft. Criar uma Tabela Dinâmica para analisar dados da planilha — https://support.microsoft.com/pt-br/office/criar-uma-tabela-din%C3%A2mica-para-analisar-dados-da-planilha-a9a84538-bfe9-40a9-a8e9-f99134456576 — consultado em 2026-11-24"]
notas: "O atalho de criar Tabela (Ctrl+T ou Ctrl+Alt+T conforme o idioma) foi retirado por não ter sido confirmado."
costura: "feita"
origem: [{"trecho": "informatica/a06/s10", "partes": "todas"}]
blocos: [{"titulo": "Representação Gráfica no Excel: Taxonomia e Aplicações Práticas", "trecho": "informatica/a06/s10"}, {"titulo": "Mecanismos de Formatação Condicional no Excel", "trecho": "informatica/a06/s10"}, {"titulo": "Classificação de Dados e o Mecanismo de Autofiltro", "trecho": "informatica/a06/s10"}, {"titulo": "Estrutura e Operação das Tabelas Dinâmicas", "trecho": "informatica/a06/s10"}]
---
Uma planilha com centenas de linhas esconde o que importa. O Excel oferece quatro caminhos para revelar essa informação: desenhar os dados em **gráficos**, destacar células com **formatação condicional**, reordenar e **filtrar** registros e resumir tudo em **tabelas dinâmicas**. As provas perguntam qual gráfico serve a cada finalidade, o que um filtro faz com as linhas que não atendem ao critério e em qual área da tabela dinâmica cada campo deve entrar. As descrições seguem o Excel do Microsoft 365 em português.

> [!objetivos]
> - Escolher o tipo de gráfico conforme a finalidade da análise.
> - Dominar as regras de formatação condicional por realces, barras, escalas, ícones e fórmulas.
> - Aplicar a classificação multinível e o recurso de Autofiltro com ocultação temporária.
> - Montar uma tabela dinâmica com as áreas Filtros, Colunas, Linhas e Valores.

## Representação Gráfica no Excel: Taxonomia e Aplicações Práticas

Um gráfico transforma números em formas visuais e mostra padrões e tendências que passariam despercebidos na grade. Para criar um, selecione os dados e use a guia *Inserir*, grupo *Gráficos*. Como atalhos, `Alt + F1` insere um gráfico na própria planilha e `F11` cria um gráfico em uma folha separada.

O Excel oferece vários tipos de gráfico, cada um com uma finalidade:

1. **Gráficos de Colunas e Barras**: confrontam valores quantitativos discretos entre categorias independentes. No gráfico de colunas, os dados projetam-se verticalmente no eixo Y. Eles são ideais para comparar departamentos, unidades operacionais ou períodos cronológicos curtos. No gráfico de barras, a projeção é horizontal. Isso facilita a legibilidade quando os rótulos das categorias possuem nomes extensos.
2. **Gráficos de Linhas e Áreas**: retratam a evolução contínua de grandezas ao longo de uma escala temporal ordenada (dias, meses, anos). O gráfico de linhas conecta pontos sucessivos; o gráfico de áreas colore a região situada abaixo da linha. Isso enfatiza o volume acumulado da magnitude.
3. **Gráficos de Pizza e Rosca**: expressam a participação proporcional de partes componentes em relação a um todo consolidado correspondente a 100%. O gráfico de pizza aceita rigorosamente uma única série de dados numéricos. Por sua vez, o gráfico de rosca possui abertura central. Ele aceita múltiplas séries em anéis concêntricos.
4. **Gráficos de Dispersão (X, Y) e Bolhas**: relacionam duas variáveis numéricas, marcadas como pontos em um plano com dois eixos de valores. Servem para investigar se uma variável acompanha a outra. O gráfico de bolhas acrescenta uma terceira variável, representada pelo tamanho de cada bolha.
5. **Gráficos Estatísticos Especializados**:
   - *Histograma*: agrupa variáveis contínuas em faixas de distribuição de frequência (compartimentos ou *bins*). Isso ilustra a simetria da distribuição.
   - *Caixa e Caixa Estreita (boxplot)*: mapeia a dispersão de um conjunto numérico, evidenciando graficamente a mediana, o primeiro e o terceiro quartis e identificando valores atípicos discrepantes (*outliers*).
   - *Cascata (Waterfall)*: demonstra o efeito cumulativo de valores positivos adicionados e valores negativos subtraídos sobre um saldo inicial até atingir o total final. Esse formato é muito aplicado no setor financeiro.
   - *Treemap (Mapa de Árvore)* e *Explosão Solar (Sunburst)*: exibem dados hierárquicos e ramificações organizacionais por meio de retângulos proporcionais ou anéis divididos em setores.
   - *Radar*: plota valores de várias categorias em eixos que partem de um mesmo centro.
   - *Ações*: mostra a variação de preços, com máximo, mínimo e fechamento, e pode incluir a abertura.
   - *Superfície*: representa em três dimensões como um valor varia conforme duas outras variáveis, com cores para as faixas de valores, como em um mapa de relevo.
   - *Funil*: exibe quantidades que diminuem ao longo das etapas de um processo.
   - *Mapa*: pinta regiões geográficas conforme os valores.
6. **Gráfico de combinação**: reúne dois tipos em um só desenho, como colunas e linha, e permite um eixo secundário quando as escalas são muito diferentes.

O esquema agrupa os tipos pela pergunta que respondem.

```mermaid Tipos de gráfico por finalidade
flowchart TD
    Graf["Representação Gráfica no Excel"] --> Cat["Comparação entre Categorias"]
    Graf --> Evol["Evolução Temporal e Contínua"]
    Graf --> Comp["Composição de Partes de um Todo"]
    Graf --> Est["Análise Estatística e Dispersão"]
    
    Cat --> C1["Colunas (Vertical) e Barras (Horizontal)"]
    Evol --> L1["Linhas (Tendências) e Áreas (Volume Acumulado)"]
    Comp --> P1["Pizza (Série Única) e Rosca (Múltiplas Séries)"]
    Comp --> P2["Treemap e Sunburst (Hierarquias Proporcionais)"]
    Est --> E1["Dispersão X,Y e Bolhas (Correlação de Variáveis)"]
    Est --> E2["Histograma (Frequências) e Boxplot (Quartis/Outliers)"]
    Est --> E3["Cascata (Efeito Cumulativo de Entradas e Saídas)"]
```

O gráfico fica ligado às células de origem: quando um valor do intervalo muda, o desenho muda junto. Além disso, elementos estruturais como títulos, rótulos de dados, linhas de grade, legendas e eixos cartesianos podem ser individualmente formatados, redimensionados ou suprimidos por meio das guias contextuais Design do Gráfico e Formatar.

A tabela compara os tipos mais cobrados.

| Tipo de Gráfico | Orientação Estrutural | Finalidade Principal | Limitação / Exigência Crítica |
| :--- | :--- | :--- | :--- |
| **Colunas** | Barras verticais | Comparar valores entre categorias | Rótulos longos podem sobrepor-se |
| **Barras** | Barras horizontais | Comparar categorias com nomes longos | Inverte a leitura visual tradicional |
| **Linhas** | Pontos conectados por retas | Identificar tendências cronológicas | Exige ordenação temporal contínua |
| **Pizza** | Círculo dividido em fatias | Proporção de partes perante o todo | Restrito a **uma** série; valores positivos |
| **Rosca** | Anel com abertura central | Proporção de partes em anéis concêntricos | Permite mais de uma série simultânea |
| **Dispersão (X, Y)** | Pontos isolados em grade | Correlacionar duas variáveis contínuas | Eixo X deve conter valores numéricos |
| **Histograma** | Colunas contíguas de frequência | Analisar distribuição estatística | Agrupa valores em faixas automáticas |
| **Boxplot** | Diagrama de caixa com hastes | Mapear quartis, mediana e outliers | Exige amostras com dispersão suficiente |
| **Cascata** | Colunas flutuantes com totais | Demonstrar impacto de receitas e perdas | Ideal para conciliações financeiras |

> [!pegadinha]
> A restrição unissérie do gráfico de pizza: um item típico de prova afirma ser possível comparar o desempenho financeiro de três anos consecutivos em um único gráfico de pizza tradicional. Isso é falso. O gráfico de pizza aceita exclusivamente uma única série de dados numéricos. Para comparar mais de uma série em formato circular concêntrico, o Excel exige o gráfico de rosca.

Linhas acrescentadas **fora** do intervalo escolhido não entram sozinhas em um gráfico comum. Se a base for transformada em **Tabela** (*Inserir > Tabela*), o gráfico acompanha o crescimento dela. O **gráfico dinâmico** é ligado a uma tabela dinâmica: tem botões de filtro no próprio desenho e reflete o resumo depois que a tabela é atualizada.

## Mecanismos de Formatação Condicional no Excel

A **Formatação Condicional** muda a aparência das células (preenchimento, fonte, bordas ou ícones) conforme o conteúdo delas ou o resultado de uma fórmula. Se o dado muda, o destaque muda junto. O recurso localiza-se na guia Página Inicial, no grupo Estilos.

As regras de formatação dividem-se em quatro categorias fundamentais:

1. **Regras de Realce de Células e Valores Superiores/Inferiores**:
   - Permitem aplicar formatações imediatas baseadas em comparações relacionais: valores maiores que determinado patamar, menores que um piso, valores contidos em um intervalo fechado, datas ocorridas na última semana ou células contendo textos específicos (como colorir de vermelho termos contendo "Inapto" ou "Vencido").
   - A opção de valores superiores/inferiores permite realçar os 10 maiores itens, os 10% superiores, os 10 menores valores ou registros situados acima ou abaixo da média aritmética automática do intervalo.
2. **Barras de Dados**:
   - Desenham barras horizontais preenchidas diretamente no interior da própria célula. O comprimento gráfico da barra reflete a magnitude proporcional daquele número em relação ao maior e ao menor valor do intervalo selecionado. As barras podem adotar preenchimento sólido ou gradiente suave. Isso auxilia na comparação rápida de grandezas na grade.
3. **Escalas de Cores**:
   - Aplicam gradientes térmicos contínuos bicolores ou tricolores às células. O modelo tricolor mais frequente distribui cores de forma proporcional: tons de verde para os maiores valores da distribuição, tons de amarelo para os valores intermediários da mediana e tons de vermelho para os valores mais baixos da amostra.
4. **Conjuntos de Ícones**:
   - Classificam e distribuem símbolos gráficos (como semáforos tricolores, setas direcionais de tendência, bandeiras de alerta ou estrelas de avaliação) ao lado dos números. O sistema segmenta o conjunto em faixas percentuais configuráveis. (por exemplo, atribuir seta verde para o terço superior, seta amarela para a faixa intermediária e seta vermelha para o terço inferior).

O esquema lista as opções do menu.

```mermaid Categorias da formatação condicional
flowchart TD
    FC["Formatação Condicional (Página Inicial > Estilos)"] --> R1["Regras de Realce de Células: >, <, Entre, Texto, Datas"]
    FC --> R2["Valores Primeiros / Últimos: Top 10, Acima da Média"]
    FC --> R3["Barras de Dados: Barras proporcionais internas"]
    FC --> R4["Escalas de Cores: Gradientes térmicos bi ou tricolores"]
    FC --> R5["Conjuntos de Ícones: Semáforos, setas e bandeiras"]
    FC --> R6["Regras com Fórmulas: Equações lógicas personalizadas"]
```

Para cenários analíticos avançados que extrapolam os modelos pré-configurados, o Excel oferece a opção **Usar uma fórmula para determinar quais células devem ser formatadas**. Esse mecanismo permite construir testes lógicos personalizados que iniciam com o sinal de igual (`=`) e devolvem valor booleano verdadeiro ou falso.

A grande força da formatação por fórmula reside na possibilidade de colorir uma célula com base no valor armazenado em coordenadas totalmente diferentes. Por exemplo, para formatar a linha inteira de uma tabela de ocorrências caso a coluna D registre o status "Crítico", seleciona-se o intervalo de A2 até E100 e aplica-se a fórmula `=$D2="Crítico"`. O cifrão fixando a coluna D assegura que todas as colunas daquela linha avaliem a mesma célula de referência.

Todas as regras ativas na planilha são administradas por meio do **Gerenciador de Regras de Formatação Condicional** (Página Inicial > Estilos > Formatação Condicional > Gerenciar Regras). Esse painel possibilita criar, editar parâmetros numéricos, excluir estilos defasados e ajustar a **ordem hierárquica de prioridade**. Quando duas ou mais regras concorrentes incidem sobre a mesma célula, o Excel aplica a regra posicionada mais ao topo da lista de precedência, permitindo marcar a opção *Interromper se Verdadeiro* para suspender a execução de estilos subsequentes.

A tabela mostra o efeito e o gatilho de cada mecanismo.

| Mecanismo de Formatação | Elemento Visual Modificado | Critério de Disparo | Exemplo Prático |
| :--- | :--- | :--- | :--- |
| **Realce de Células** | Fundo, fonte ou borda | Teste relacional direto | Destacar em vermelho valores `< 0` |
| **Top / Bottom** | Formatação visual completa | Posição ordinal percentual | Realçar os 5% maiores valores |
| **Barras de Dados** | Barra horizontal na célula | Magnitude proporcional relativa | Comparar produtividade de viaturas |
| **Escalas de Cores** | Matiz térmico gradiente | Posição no espectro contínuo | Verde para altas notas, vermelho para baixas |
| **Conjuntos de Ícones** | Símbolo gráfico ao lado do dado | Enquadramento em percentis | Semáforo: verde `>=67%`, amarelo `>=33%` |
| **Fórmula Personalizada** | Qualquer estilo configurado | Expressão lógica com retorno booleano | `=$C2="Urgente"` formata a linha inteira |

> [!bizu]
> Referências relativas e absolutas em fórmulas de formatação: se você selecionar o bloco A2:D10 e desejar colorir a linha inteira quando a coluna B for maior que 100, a fórmula deve ser `=$B2>100`. O cifrão antes do B é estritamente obrigatório para travar a coluna de teste enquanto a regra varre as colunas A, B, C e D da mesma linha 2. A ausência do cifrão faz a referência deslocar-se, desconfigurando a pintura da tabela.

Regras que não conflitam entre si podem se acumular. Se uma pinta o fundo e outra muda a cor da fonte, as duas aparecem, desde que *Interromper se Verdadeiro* esteja desmarcado.

## Classificação de Dados e o Mecanismo de Autofiltro

Classificar muda a ordem das linhas. Filtrar esconde as linhas que não interessam no momento. São operações diferentes, e as provas trocam uma pela outra.

A **Classificação** reordena a disposição física das linhas da tabela segundo a grandeza ou atributo das colunas selecionadas. Há várias formas de classificar:
- **Classificação por Conteúdo**: ordena dados textuais em ordem alfabética (de A a Z ou de Z a A), dados numéricos em escala crescente (do menor para o maior) ou decrescente, e datas ou horários em ordem cronológica (do mais antigo para o mais novo ou vice-versa).
- **Classificação Multinível**: permite fixar critérios hierárquicos em cascata por meio da caixa de diálogo Classificar (guia Dados > grupo Classificar e Filtrar). Por exemplo, ordenar primeiro pelo Setor (ordem alfabética); entre pessoas do mesmo setor, pelo Cargo; e, persistindo o empate, pelo Tempo de Serviço, do maior para o menor.
- **Classificação por Atributos Visuais**: ordena linhas baseando-se na cor de preenchimento da célula, na cor da fonte aplicada ou no conjunto de ícones decorrente de formatação condicional, posicionando os itens destacados no topo ou na base da planilha.
- **Classificação por Listas Personalizadas**: permite ordenar termos que não seguem a ordem alfabética natural, como os meses do ano, os dias da semana ou categorias como "Pequeno", "Médio" e "Grande". Nas opções da janela *Classificar*, também é possível diferenciar maiúsculas de minúsculas e ordenar da esquerda para a direita.

O recurso de **Filtro** (Autofiltro), acionado pela guia Dados ou pelo atalho universal de teclado `Ctrl + Shift + L`, insere pequenas setas suspensas de menu nos cabeçalhos de cada coluna da tabela. Ao clicar na seta, o usuário pode selecionar valores pontuais por caixas de seleção, aplicar filtros de texto (como "contém", "começa com", "termina com"), filtros numéricos ("maior que", "está entre", "dez primeiros") ou filtros por cor.

O fluxograma acompanha o que acontece ao filtrar.

```mermaid Funcionamento do filtro
flowchart TD
    Tabela["Tabela Completa de Dados (Linhas 1 a 100)"] --> Filtro["Aplicação do Autofiltro (Ctrl + Shift + L)"]
    Filtro --> Criterio["Seleção do Critério: Município = 'Recife'"]
    Criterio --> Ocultacao["Ocultação Automática das Linhas Divergentes"]
    Ocultacao --> Exibicao["Exibição estrita das Linhas Aprovadas na Tela"]
    Exibicao -.->|"Números de linha ficam em azul e não contíguos"| Obs["Os dados ocultos permanecem intactos no arquivo"]
    Exibicao --> Limpar["Limpeza do Filtro: Restauração imediata de 100% das linhas"]
```

A tabela compara os comandos de organização.

| Recurso | Atalho / Caminho | Ação Executada na Grade | Impacto na Estrutura dos Dados |
| :--- | :--- | :--- | :--- |
| **Classificar Simples** | Dados > A-Z / Z-A | Reordena a posição das linhas | Modifica a sequência física original das linhas |
| **Classificar Avançado** | Dados > Classificar | Aplica múltiplos níveis hierárquicos | Permite múltiplos critérios e listas personalizadas |
| **Autofiltro** | `Ctrl + Shift + L` | Exibe apenas registros selecionados | **Oculta temporariamente** as linhas divergentes |
| **Limpar Filtro** | Dados > Limpar | Restaura a visibilidade completa | Reexibe as linhas ocultadas sem perdas |

> [!pegadinha]
> A pegadinha clássica sobre a exclusão de dados no filtro: itens de prova afirmam que o filtro "exclui definitivamente as linhas que não cumprem o critério", "apaga os dados não selecionados para economizar memória" ou "impede a digitação de novos dados". Todas essas afirmações são completamente falsas. O filtro **nunca exclui** registros; ele simplesmente **oculta temporariamente** as linhas que não satisfazem o critério da visualização na tela. A numeração das linhas na lateral esquerda passa a exibir números não contíguos grafados em azul (por exemplo, pulando da linha 4 direto para a linha 9), evidenciando que as linhas intermediárias continuam existindo e reaparecerão intactas ao se limpar o filtro.

> [!bizu]
> Filtro versus Validação de Dados: não confunda a função do Filtro com a Validação de Dados. O Filtro seleciona quais linhas já existentes na planilha serão visualizadas na tela. A Validação de Dados (guia Dados > grupo Ferramentas de Dados) restringe e controla o que o usuário tem permissão de digitar nas células, exibindo listas suspensas de preenchimento para impedir entradas incorretas.

## Estrutura e Operação das Tabelas Dinâmicas

A **Tabela Dinâmica** (*PivotTable*) resume, cruza e agrupa grandes bases sem que o usuário escreva fórmulas. Uma lista longa vira um relatório compacto e interativo. A base original não é alterada.

Para a tabela dinâmica funcionar bem, a base de origem deve seguir três cuidados:
1. Deve estar estruturada como uma tabela retangular homogênea, sem linhas ou colunas totalmente vazias no meio da área útil.
2. Cada coluna deve possuir um cabeçalho único e textual na primeira linha superior.
3. Cada coluna deve guardar um só tipo de dado; misturar textos e datas atrapalha o agrupamento e os cálculos.

A criação de uma Tabela Dinâmica dá-se pela guia Inserir no grupo Tabelas, selecionando a opção Tabela Dinâmica. Ao acionar o comando, o Excel abre o painel lateral **Campos da Tabela Dinâmica**, que lista todos os cabeçalhos da base original e disponibiliza quatro quadrantes funcionais fundamentais para arrastar e soltar os campos:

O esquema mostra as quatro áreas do painel de campos.

```mermaid Áreas da tabela dinâmica
flowchart TD
    Campos["Campos da Base Original\n(Região, Posto, Mês, Efetivo, Custo)"] --> Quad["Arraste para os Quatro Quadrantes"]
    
    Quad --> F["1. FILTROS (Filtro Global da Página)"]
    Quad --> C["2. COLUNAS (Cabeçalhos no Eixo Horizontal)"]
    Quad --> L["3. LINHAS (Categorias no Eixo Vertical)"]
    Quad --> V["4. VALORES (Cálculos e Sínteses Numéricas)"]
    
    F -.-> Relatorio["Geração Automática do Relatório de Dupla Entrada"]
    C -.-> Relatorio
    L -.-> Relatorio
    V -.-> Relatorio
```

Cada área tem um papel:
1. **Filtros (Filtro de Relatório)**: posiciona-se no topo da tabela gerada. Isso permite filtrar a análise por um critério global. (por exemplo, filtrar todo o relatório para exibir exclusivamente os dados do "Ano 2026").
2. **Linhas**: define os campos cujos valores únicos serão listados verticalmente, linha por linha, na lateral esquerda da tabela (por exemplo, dispor os nomes dos "Setores").
3. **Colunas**: define os campos que estruturarão os cabeçalhos horizontais das colunas da tabela dinâmica (por exemplo, dispor os "Trimestres").
4. **Valores**: quadrante onde se depositam as variáveis que sofrerão consolidação numérica e cálculos agregados na interseção de cada linha com cada coluna.

Por padrão do sistema, ao arrastar um campo para o quadrante **Valores**, o Excel adota automaticamente a função de consolidação **SOMA** caso o campo contenha dados estritamente numéricos. Caso o campo tenha textos, o Excel aplica a **CONTAGEM**.

Por meio da janela **Configurações do Campo de Valor**, é possível trocar o cálculo padrão por outro:
- `Média`: calcula a média aritmética dos registros agrupados.
- `Contagem`: apura o número total de ocorrências.
- `Mínimo` e `Máximo`: identifica os extremos daquele agrupamento.
- `Produto`: calcula a multiplicação cumulativa dos valores.
- `Desvio-Padrão` e `Variância`: mensura a dispersão estatística da amostra.
- Guia **Mostrar Valores Como**: exibe os números calculados em formato de porcentagens do total geral, porcentagens da linha ou porcentagens da coluna.

Além disso, a Tabela Dinâmica permite o agrupamento cronológico automático de datas (agrupando dias em meses, trimestres e anos com um clique direito), inserção de subtotais e totais gerais configuráveis, e aceita Formatação Condicional nas células do resumo. A **segmentação de dados** acrescenta botões de filtro sobre a planilha, e a **linha do tempo** filtra campos de data.

A tabela resume a posição e o padrão de cada área.

| Quadrante | Posição no Relatório | Função Analítica | Padrão Automático |
| :--- | :--- | :--- | :--- |
| **Filtros** | Topo da tabela | Filtragem global da amostra examinada | Exibe "(Tudo)" |
| **Linhas** | Eixo vertical esquerdo | Agrupamento de categorias em linhas | Lista valores distintos |
| **Colunas** | Eixo horizontal superior | Distribuição de categorias em colunas | Lista valores distintos |
| **Valores** | Miolo / Interseções | Realização de cálculos matemáticos e resumos | **SOMA** para números; **CONTAGEM** para textos |

> [!exemplo]
> Uma base com 10.000 linhas traz Município, Unidade, Tipo de Ocorrência e Quantidade. Com Unidade em Linhas, Tipo de Ocorrência em Colunas e Quantidade em Valores, o Excel monta o quadro com a soma de cada tipo por unidade, além dos totais por linha e por coluna.

> [!bizu]
> Atualização de Tabelas Dinâmicas: diferente das fórmulas comuns como `SOMA`, que se recalculam de forma automática instantânea quando um número da planilha é alterado, as Tabelas Dinâmicas não atualizam seus valores na tela automaticamente por padrão. Se você alterar um número na base de dados original, deve clicar com o botão direito sobre a Tabela Dinâmica e selecionar o comando **Atualizar** (ou pressionar o atalho `Alt + F5`).

## Mapa da seção

O esquema reúne os quatro recursos desta seção.

```mermaid Recursos de visualização e análise
flowchart TD
    Modulos["Análise no Excel"] --> G["Representação Gráfica"]
    Modulos --> FC["Formatação Condicional"]
    Modulos --> CF["Classificação e Filtros"]
    Modulos --> TD["Tabelas Dinâmicas"]
    
    G --> G1["Comparação: Colunas, Barras"]
    G --> G2["Composição: Pizza (1 série), Rosca (várias)"]
    G --> G3["Estatística: Histograma, Boxplot, Dispersão, Cascata"]
    
    FC --> FC1["Regras de Realce, Top 10 e Fórmulas personalizadas"]
    FC --> FC2["Elementos Visuais: Barras de dados, Escalas, Ícones"]
    FC --> FC3["Gerenciador de Regras: Prioridade e Interrupção"]
    
    CF --> CF1["Classificação: Alfabética, Numérica, Multinível, Cores"]
    CF --> CF2["Autofiltro: Ocultação temporária sem exclusão (Ctrl+Shift+L)"]
    
    TD --> TD1["Quatro Quadrantes: Filtros, Linhas, Colunas, Valores"]
    TD --> TD2["Funções de Resumo: SOMA (números) e CONTAGEM (textos)"]
    TD --> TD3["Comando Atualizar (Alt + F5) para sincronizar dados"]
```

### Para fixar

1. **Taxonomia dos gráficos**: colunas comparam categorias na vertical; barras comparam na horizontal; linhas evidenciam tendências temporais contínuas.
2. **Restrição da pizza**: o gráfico de pizza aceita rigorosamente uma única série numérica; comparações concêntricas de múltiplas séries utilizam o gráfico de rosca.
3. **Gráficos estatísticos**: o histograma agrupa dados em classes de frequência; o boxplot mapeia medianas, quartis e outliers; o cascata ilustra adições e subtrações cumulativas.
4. **Formatação condicional**: altera cores de fundo, fontes e bordas automaticamente com base em testes relacionais, barras de dados proporcionais, escalas térmicas e ícones.
5. **Formatação com fórmulas**: equações lógicas personalizadas iniciadas por `=` permitem formatar células com base nos valores contidos em colunas vizinhas (usando `$`).
6. **Gerenciador de regras**: administra a prioridade de execução das regras de formatação condicional, permitindo ordenar precedências e marcar *Interromper se Verdadeiro*.
7. **Classificação multinível**: permite ordenar tabelas por múltiplos níveis sucessivos de desempate, além de classificar por cores de célula e listas personalizadas.
8. **Mecanismo do Autofiltro**: oculta temporariamente da visualização as linhas que não cumprem o critério sem jamais excluir os dados do arquivo (`Ctrl + Shift + L`).
9. **Quadrantes da Tabela Dinâmica**: estrutura variáveis em quatro áreas: Filtros (escopo global), Linhas (eixo vertical), Colunas (eixo horizontal) e Valores (cálculo de síntese).
10. **Padrão em Valores**: adota automaticamente a função `SOMA` para campos numéricos e `CONTAGEM` para campos de texto, exigindo o comando `Atualizar` (`Alt + F5`) para refletir alterações da base.
