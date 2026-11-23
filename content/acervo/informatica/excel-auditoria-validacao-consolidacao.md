---
id: "informatica/excel-auditoria-validacao-consolidacao"
titulo: "Excel: auditoria de fórmulas, consolidação e validação de dados"
objetivo: ""
materias: ["informatica"]
base: [{"aula": "informatica/a06", "paginas": "152-162"}]
edital: ["geral:7.2", "pcpe:2.2"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-71"
fontes: ["Microsoft. Funções do Excel (por categoria) — https://support.microsoft.com/pt-br/office/funções-do-excel-por-categoria-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb — consultado em 2026-11-02"]
notas: ""
costura: "pendente"
origem: [{"trecho": "informatica/a06/s11", "partes": ["Auditoria de Fórmulas", "Consolidação de Dados", "Validação de Dados", "Quadro Sinóptico de Ferramentas e Recursos", "Questões Comentadas"]}]
blocos: [{"titulo": "Auditoria de Fórmulas", "trecho": "informatica/a06/s11"}, {"titulo": "Consolidação de Dados", "trecho": "informatica/a06/s11"}, {"titulo": "Validação de Dados", "trecho": "informatica/a06/s11"}, {"titulo": "Quadro Sinóptico de Ferramentas e Recursos", "trecho": "informatica/a06/s11"}, {"titulo": "Questões Comentadas", "trecho": "informatica/a06/s11"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## Auditoria de Fórmulas

À medida que uma pasta de trabalho cresce em complexidade, torna-se difícil identificar a origem exata de um valor ou medir o impacto de uma alteração em células periféricas. 

Para solucionar essa demanda, a guia **Fórmulas** do Microsoft Excel oferece o grupo **Auditoria de Fórmulas**. Esse conjunto de ferramentas disponibiliza diagnóstico visual, inspeção passo a passo e monitoramento contínuo.

```mermaid Auditoria de Formulas no Microsoft Excel
flowchart TD
    A["Guia Formulas: Grupo Auditoria"] --> B["Rastrear Precedentes"]
    A --> C["Rastrear Dependentes"]
    A --> D["Remover Setas"]
    A --> E["Avaliar Formula"]
    A --> F["Janela de Inspecao"]
    A --> G["Mostrar Formulas"]
```

### Rastrear Precedentes

O comando **Rastrear Precedentes** permite visualizar quais células fornecem informações diretamente para a célula selecionada. Ao acionar essa função, o Excel desenha vetores gráficos (setas azuis com uma pequena esfera na origem e uma ponta de seta na célula destino).

- **Células locais na mesma planilha**: o software exibe setas azuis contínuas apontando diretamente das células de entrada para a fórmula ativa.
- **Células em outras planilhas ou pastas de trabalho externas**: o Excel desenha uma linha tracejada preta conectada a um ícone estilizado de planilha eletrônica. Dê um clique duplo sobre a linha tracejada para abrir a caixa de diálogo "Ir Para", facilitando a navegação até o endereço externo.
- **Chamadas sucessivas**: cada clique subsequente no botão Rastrear Precedentes expande a análise em um nível precedente adicional na cadeia de cálculo.

> [!bizu]
> Guarde a regra prática para a prova: os **precedentes alimentam** a célula examinada. A seta nasce na célula fornecedora de dado e aponta diretamente para a fórmula que realiza o cálculo.

### Rastrear Dependentes

O comando **Rastrear Dependentes** executa o movimento inverso. Ele responde à seguinte pergunta: se o operador alterar o valor desta célula agora, quais fórmulas da planilha sofrerão impacto direto ou indireto?

- Ao clicar sobre uma célula com dado e acionar o botão, setas azuis partem da célula ativa em direção a todas as outras células que a utilizam como argumento de cálculo.
- Cliques sucessivos revelam os níveis de dependência indireta de segundo e terceiro graus.

### Remoção de Setas Gráficas

As setas de auditoria constituem camadas gráficas temporárias que sobrepõem as células. Elas não alteram valores, formatos ou fórmulas. 

Para limpá-las da interface, o operador utiliza o botão **Remover Setas**. O menu suspenso desse comando oferece três opções específicas:

1. **Remover Setas**: apaga todas as representações vetoriais presentes na planilha.
2. **Remover Setas Precedentes**: elimina somente as setas de precedência de um nível por clique.
3. **Remover Setas Dependentes**: elimina somente as setas de dependência de um nível por clique.

| Comando de Auditoria | Ação Visual Realizada | Sentido do Vetor |
|---|---|---|
| Rastrear Precedentes | Identifica as células que alimentam o cálculo | Da fonte de dados para a célula ativa |
| Rastrear Dependentes | Identifica as fórmulas que dependem da célula ativa | Da célula ativa para as fórmulas consumidoras |
| Remover Setas | Limpa as sobreposições gráficas da tela | Não possui sentido vetorial (exclusão) |
| Mostrar Fórmulas | Substitui resultados numéricos pelos textos das fórmulas | Alternância de modo em toda a planilha |
| Avaliar Fórmula | Abre caixa de diálogo para cálculo subexpressão a subexpressão | Execução incremental passo a passo |
| Janela de Inspeção | Painel fixo para monitorar células críticas de qualquer aba | Monitoramento desacoplado em tempo real |

### Avaliar Fórmula e Janela de Inspeção

O recurso **Avaliar Fórmula** atua como um depurador analítico. Ao clicar nesse botão, uma janela exibe a expressão completa da célula selecionada. 

A primeira subexpressão a ser calculada surge sublinhada. Ao pressionar o botão **Avaliar**, o Excel substitui o trecho sublinhado pelo seu resultado intermediário e avança para a próxima etapa lógica. Essa ferramenta é essencial para desvendar a causa de erros de cálculo complexos em fórmulas aninhadas.

A **Janela de Inspeção** permite adicionar células estratégicas de qualquer aba ou arquivo aberto a uma lista de observação permanente. Mesmo navegando em abas distantes, o usuário acompanha atualizações em tempo real no valor, na fórmula e no endereço da célula monitorada.

> [!exemplo]
> Suponha que a célula `D10` possua a fórmula `=SE(SOMA(A1:A5)>100; B1*2; C1/2)`. O recurso Avaliar Fórmula exibirá primeiro o sublinhado em `SOMA(A1:A5)`. Ao clicar em Avaliar, esse trecho torna-se um valor numérico (por exemplo, `120`). A expressão passa a exibir `=SE(120>100; B1*2; C1/2)`. O próximo passo avalia o teste lógico para `VERDADEIRO`, direcionando a execução final exclusivamente para `B1*2`.

---

## Consolidação de Dados

Em muitas organizações, cada unidade operacional alimenta sua própria planilha de controle mensal. No fim do ciclo, a administração central precisa consolidar esses números dispersos em um relatório unificado.

O Microsoft Excel disponibiliza para essa tarefa a ferramenta **Consolidar**, localizada na guia **Dados**, grupo **Ferramentas de Dados**.

```mermaid Fluxo da Consolidacao de Dados
flowchart LR
    A["Planilha Unidade Norte"] --> D["Ferramenta Consolidar"]
    B["Planilha Unidade Centro"] --> D
    C["Planilha Unidade Sul"] --> D
    D --> E["Tabela Resumo Unificada"]
```

### Funções Matemáticas de Consolidação

Embora a soma seja o procedimento padrão, a caixa de diálogo Consolidar permite aplicar diferentes operações matemáticas sobre as matrizes de entrada:

- **Soma**: totaliza os valores numéricos correspondentes de todas as referências.
- **Média**: apura a média aritmética dos valores mapeados.
- **Contagem**: contabiliza a quantidade de entradas numéricas inseridas.
- **Máximo e Mínimo**: extrai o maior ou o menor valor entre os intervalos combinados.
- **Produto**: multiplica os valores coincidentes.
- **DesvPad e DesvPadp**: calcula desvios-padrão amostrais e populacionais.
- **Var e Varp**: calcula variâncias estatísticas.

### Métodos de Agrupamento: Posição versus Rótulo

A consolidação de matrizes pode ser executada por dois métodos distintos:

1. **Consolidação por Posição**: adotada quando todas as planilhas de origem possuem idêntica estrutura dimensional. Por exemplo, a célula `B2` sempre contém o número de ocorrências de janeiro em todas as abas. O Excel soma o conteúdo da célula `B2` de cada planilha selecionada sem precisar ler cabeçalhos.
2. **Consolidação por Categoria (Rótulos)**: utilizada quando a ordem das linhas ou colunas varia entre as fontes. O usuário marca as opções **Linha superior** e/ou **Coluna esquerda**. O Excel lê os nomes das categorias e consolida os números com base na coincidência dos textos dos rótulos, mesmo que a ordem física seja completamente diferente.

```mermaid Metodos de Consolidacao de Matrizes
flowchart TD
    M["Metodos de Consolidacao"] --> P["Por Posicao"]
    M --> R["Por Rotulo / Categoria"]
    P --> P1["Exige estrutura de celulas identica"]
    P --> P2["Nao depende de nomes de cabecalho"]
    R --> R1["Usa Linha superior e/ou Coluna esquerda"]
    R --> R2["Alinha dados por correspondencia de texto"]
```

### A Opção Crítica: Criar Vínculos com Dados de Origem

Na parte inferior da janela de consolidação, existe a caixa de seleção **Criar vínculos com dados de origem**. Essa configuração é alvo frequente de bancas examinadoras.

- **Caixa desmarcada (Padrão)**: o Excel realiza uma consolidação **estática**. O software calcula os valores pontuais no momento da operação e grava apenas números fixos na planilha destino. Se os valores das planilhas de origem mudarem no futuro, a tabela consolidada permanecerá inalterada.
- **Caixa marcada**: o Excel realiza uma consolidação **dinâmica**. O programa constrói fórmulas de referência externa e organiza as linhas em uma estrutura de tópicos com botões de recolhimento e expansão (+ e -). Qualquer alteração nas matrizes originais será imediatamente refletida no resumo consolidado.

> [!pegadinha]
> Fique atento às questões de concurso: o Excel não permite marcar a opção "Criar vínculos com dados de origem" se a planilha de destino pertencer ao mesmo arquivo e fizer parte do intervalo de entrada. Além disso, se a opção estiver desmarcada, não há vínculo ativo: os dados consolidados tornam-se constantes numéricas estáticas.

| Característica da Consolidação | Vínculos Desmarcados (Estático) | Vínculos Marcados (Dinâmico) |
|---|---|---|
| Natureza dos dados finais | Constantes numéricas gravadas | Fórmulas com apontamento externo |
| Reação a mudanças na origem | Não atualiza; permanece congelado | Atualiza imediatamente |
| Estrutura visual gerada | Tabela simples bidimensional | Estrutura de tópicos agrupada (+ e -) |
| Desempenho do arquivo | Leve; sem conexões em segundo plano | Mais pesado por manter dependências ativas |

---

## Validação de Dados

A integridade analítica de uma base de dados depende da qualidade da digitação inicial. Permitir que operadores insiram valores fora da faixa estabelecida gera inconformidades que inviabilizam relatórios automatizados.

Para controlar o que pode ser inserido em uma célula, o Excel dispõe do recurso **Validação de Dados**, acessível na guia **Dados**, grupo **Ferramentas de Dados**.

```mermaid Estrutura da Caixa de Validacao de Dados
flowchart TD
    V["Validacao de Dados"] --> C["Guia Configuracoes"]
    V --> E["Guia Mensagem de Entrada"]
    V --> A["Guia Alerta de Erro"]
    C --> C1["Define o criterio aceito: inteiro, lista, data, etc."]
    E --> E1["Tooltip flutuante orientador ao selecionar a celula"]
    A --> A1["Estilo de interrupcao: Parar, Aviso ou Informacoes"]
```

### Critérios de Validação Disponíveis

Na guia **Configurações**, o avaliador define a regra que o dado digitado deve satisfazer:

1. **Qualquer valor**: configuração padrão de qualquer célula desprotegida; aceita qualquer conteúdo.
2. **Número inteiro**: limita a entrada a números inteiros dentro de operadores como *está entre*, *não está entre*, *é igual a*, *é maior do que* ou *é menor do que*.
3. **Decimal**: admite valores fracionários dentro de limites definidos.
4. **Lista**: cria uma lista suspensa de opções na célula. O usuário pode digitar os itens diretamente na caixa separados por ponto e vírgula (ex.: `Ativo;Inativo;Pendente`) ou selecionar um intervalo de células de suporte (ex.: `M1:M3`).
5. **Data e Hora**: restringe valores cronológicos a períodos autorizados.
6. **Comprimento do texto**: delimita a quantidade mínima e máxima de caracteres aceitos na célula (útil para validar matrículas funcionais e códigos padronizados).
7. **Personalizado**: permite inserir uma fórmula lógica que retorne `VERDADEIRO` ou `FALSO`. A digitação só será aceita se a expressão resultar em `VERDADEIRO`.

### Mensagem de Entrada

Na guia **Mensagem de Entrada**, o autor configura um título e uma mensagem descritiva. Quando a opção "Mostrar mensagem de entrada ao selecionar a célula" está ativada, um pequeno balão amarelo flutuante surge na tela assim que a célula recebe foco. 

Essa mensagem desempenha função estritamente orientadora, instruindo o operador antes mesmo que qualquer tecla seja pressionada.

### Alertas de Erro: Estilos e Graus de Severidade

Quando o usuário digita um valor que desrespeita a regra estabelecida na guia Configurações, o Excel aciona a guia **Alerta de Erro**. O comportamento do sistema dependerá obrigatoriamente do **Estilo** configurado.

Existem três estilos de alerta de erro, cada um com símbolo visual e comportamento operacional próprios:

```mermaid Estilos de Alerta de Erro na Validacao
flowchart TD
    S["Estilos de Alerta de Erro"] --> P["Parar: X Vermelho"]
    S --> W["Aviso: Exclamacao Amarela"]
    S --> I["Informacoes: i Azul"]
    P --> P1["Impede a digitacao. Botoes Repetir e Cancelar"]
    W --> W1["Pergunta se deseja continuar. Botoes Sim, Nao e Cancelar"]
    I --> I1["Apenas notifica o desvio. Botoes OK e Cancelar"]
```

No estilo **Parar (Stop)**, o ícone exibe um círculo vermelho com um X branco. A severidade é máxima e intransigente. O sistema bloqueia compulsoriamente a entrada do dado inválido. O dado não é aceito de maneira alguma na célula, oferecendo apenas os botões **Repetir** (reabre o campo para correção imediata) e **Cancelar** (restaura o conteúdo anterior da célula).

No estilo **Aviso (Warning)**, o ícone apresenta um triângulo amarelo com um ponto de exclamação. A severidade é intermediária e flexível. O sistema adverte o usuário de que o valor viola a regra, mas formula a pergunta: *"Deseja continuar?"*. O operador dispõe dos botões **Sim** (aceita o valor incorreto na célula), **Não** (reabre a célula para edição) e **Cancelar** (anula a digitação).

No estilo **Informações (Information)**, o ícone exibe um círculo azul com a letra "i" minúscula. A severidade é branda e puramente notificadora. O sistema apenas comunica a incompatibilidade da entrada, aceitando o dado mediante um clique no botão **OK** ou descartando-o com o botão **Cancelar**.

> [!atencao]
> As bancas examinadoras costumam afirmar que "toda validação de dados impede que valores incorretos sejam salvos na planilha". Isso é falso. Apenas o estilo **Parar** impede compulsoriamente a gravação de dados inválidos. Os estilos **Aviso** e **Informações** concedem ao usuário a faculdade de confirmar e manter o valor divergente na célula.

| Estilo de Alerta | Ícone Visual | Pergunta ao Usuário | Impede Gravação? | Botões Disponíveis |
|---|---|---|---|---|
| Parar | Círculo vermelho com "X" | Nenhuma (bloqueio definitivo) | Sim, obrigatoriamente | Repetir, Cancelar, Ajuda |
| Aviso | Triângulo amarelo com "!" | "Deseja continuar?" | Não (opcional) | Sim, Não, Cancelar, Ajuda |
| Informações | Círculo azul com "i" | Nenhuma (notificação) | Não (opcional) | OK, Cancelar, Ajuda |

### Identificação Posterior: Circular Dados Inválidos

Se uma célula receber dados incorretos por meio de operações de copiar e colar, ou se as regras de validação forem aplicadas após a planilha já ter sido alimentada, o Excel não disparará o alerta retroativamente de forma automática.

Para localizar inconsistências preexistentes, a lista suspensa do botão Validação de Dados oferece a função **Circular Dados Inválidos**. O programa desenha círculos ovais vermelhos em torno de todas as células que contenham valores divergentes das regras atuais. 

Para ocultar esses círculos da tela, basta selecionar a opção **Limpar Círculos de Validação**.

---

## Quadro Sinóptico de Ferramentas e Recursos

Para consolidar as distinções operacionais estudadas nesta seção, revise a matriz comparativa abaixo com foco nas pegadinhas clássicas de provas:

| Ferramenta do Excel | Localização na Faixa de Opções | Função Principal | Comportamento Relevante em Concursos |
|---|---|---|---|
| **Rastrear Precedentes** | Fórmulas > Auditoria de Fórmulas | Mapeia as células alimentadoras | Traça setas azuis contínuas (locais) ou linha preta tracejada com ícone (externas) |
| **Rastrear Dependentes** | Fórmulas > Auditoria de Fórmulas | Mapeia as fórmulas afetadas | Traça setas azuis partindo da célula selecionada rumo aos cálculos dependentes |
| **Avaliar Fórmula** | Fórmulas > Auditoria de Fórmulas | Depura expressões matemáticas | Resolve subexpressão por subexpressão de forma sublinhada e sequencial |
| **Consolidar Dados** | Dados > Ferramentas de Dados | Agrupa dados de várias planilhas | Marcar vínculos gera tópicos dinâmicos; desmarcar gera valores estáticos |
| **Validação de Dados** | Dados > Ferramentas de Dados | Restringe digitação nas células | Apenas o alerta Parar bloqueia; Aviso e Informações permitem aceitar |
| **Circular Dados Inválidos** | Dados > Ferramentas de Dados | Destaca divergências preexistentes | Circula células com linha oval vermelha sem alterar os dados inseridos |
| **Função VF** | Fórmulas > Financeira | Calcula o montante acumulado | `=VF(taxa; nper; pgto; [vp]; [tipo])`; desembolsos entram com sinal negativo |
| **Função VP** | Fórmulas > Financeira | Calcula o valor presente descontado | `=VP(taxa; nper; pgto; [vf]; [tipo])`; reflete o investimento inicial equivalente |

---

## Questões Comentadas

### Questão 1 (Adaptada)
Um analista de planejamento do Corpo de Bombeiros Militar precisa garantir que os operadores de uma planilha insiram os códigos de ocorrência estritamente com valores numéricos inteiros entre 100 e 500. Ele configurou a Validação de Dados correspondente, mas precisa assegurar que nenhum valor fora desse intervalo seja admitido em hipótese alguma na célula. Para atender a essa exigência intransigente, o estilo de alerta de erro escolhido na guia Alerta de Erro deve ser:
A) Aviso.
B) Informações.
C) Notificação.
D) Parar.
E) Bloqueio Condicional.

**Gabarito: D**

**Comentário detalhado:**
A questão cobra os níveis de severidade da Validação de Dados do Microsoft Excel. Existem apenas três estilos de alerta de erro: Parar, Aviso e Informações. O estilo **Parar** (Stop), representado por um círculo vermelho com um X branco, é o único que impede compulsoriamente a gravação de dados incorretos, oferecendo apenas os botões Repetir e Cancelar. Os estilos Aviso e Informações notificam o operador, mas permitem que ele confirme e mantenha o dado inválido na célula. O termo "Bloqueio Condicional" não existe como estilo de validação.

---

### Questão 2 (Adaptada)
Ao consolidar dados provenientes das planilhas das quatro diretorias regionais do órgão, o gestor utilizou o comando Dados > Consolidar. Ele selecionou os intervalos correspondentes e deliberadamente **não marcou** a opção "Criar vínculos com dados de origem". Dias após a operação, a Diretoria Regional Norte retificou seus dados de atendimento, alterando valores na sua planilha original. Considerando essa situação hipotética, o que ocorreu na planilha consolidada?
A) Os valores da planilha consolidada foram atualizados automaticamente em tempo real.
B) A planilha consolidada exibiu a mensagem de erro `#REF!` na coluna correspondente à Diretoria Norte.
C) Os valores da planilha consolidada permaneceram inalterados, pois a consolidação sem vínculos gera apenas valores estáticos.
D) O Excel converteu a tabela consolidada em uma estrutura de tópicos agrupada para aguardar autorização do usuário.
E) A planilha de origem da Diretoria Norte foi revertida ao seu estado anterior para evitar discrepâncias.

**Gabarito: C**

**Comentário detalhado:**
Quando a caixa de seleção "Criar vínculos com dados de origem" permanece desmarcada na ferramenta Consolidar, o Excel realiza uma cópia numérica estática com base no cálculo pontual do momento. Nenhuma fórmula de apontamento externo é criada. Por essa razão, modificações subsequentes nas planilhas de origem não produzem qualquer reflexo na tabela consolidada. Para que houvesse atualização dinâmica, seria mandatório marcar a caixa de seleção de vínculos.

---

### Questão 3 (Inédita)
Um militar estadual deseja projetar o capital acumulado ao final de 5 anos aplicando mensalmente a quantia constante de 500 reais em um fundo de previdência complementar remunerado à taxa de juros compostos de 0,5% ao mês. Os depósitos serão efetuados pontualmente no encerramento de cada mês, sem qualquer depósito inicial. No Microsoft Excel, a fórmula correta que calcula diretamente esse montante financeiro é:
A) `=VF(0,5%; 60; -500; 0; 0)`
B) `=VP(0,5%; 60; 500; 0; 1)`
C) `=VF(60; 0,5%; -500; 1; 0)`
D) `=TAXA(60; -500; 0; 34885)`
E) `=PGTO(0,5%; 60; -500; 0; 0)`

**Gabarito: A**

**Comentário detalhado:**
A função para calcular o montante acumulado ao final de uma série de aportes constantes sob juros compostos é a função `=VF(taxa; nper; pgto; [vp]; [tipo])`. Os parâmetros corretos são: taxa mensal de `0,5%`; número de períodos correspondente a 5 anos vezes 12 meses (`60`); depósito mensal negativo de `-500` (saída de caixa); valor presente inicial nulo (`0`); e tipo de vencimento postecipado no encerramento do mês (`0`). A alternativa A expressa perfeitamente todos os argumentos em sua devida ordem. A alternativa B utiliza incorretamente a função VP; a alternativa C inverte a ordem entre taxa e nper; e as alternativas D e E aplicam funções incompatíveis com o objetivo desejado.

---

[COSTURA: ## Mapa da seção e ### Para fixar]
