---
id: "informatica/excel-auditoria-validacao-consolidacao"
titulo: "Excel: auditoria de fórmulas, consolidação e validação de dados"
objetivo: "Auditar fórmulas, consolidar dados de várias planilhas e controlar a digitação com a validação de dados do Excel."
materias: ["informatica"]
base: [{"aula": "informatica/a06", "paginas": "152-162"}]
edital: ["geral:7.2", "pcpe:2.2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-71, AGENTE-ESCRITA-03"
fontes: ["Microsoft. Funções do Excel (por categoria) — https://support.microsoft.com/pt-br/office/funções-do-excel-por-categoria-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb — consultado em 2026-11-02", "Microsoft. Consolidar dados em várias planilhas — https://support.microsoft.com/pt-br/office/consolidar-dados-em-v%C3%A1rias-planilhas-007ce8f4-2fae-4fea-9ee5-a0b2c9e36d9b — consultado em 2026-11-24"]
notas: ""
costura: "feita"
origem: [{"trecho": "informatica/a06/s11", "partes": ["Auditoria de Fórmulas", "Consolidação de Dados", "Validação de Dados", "Quadro Sinóptico de Ferramentas e Recursos", "Questões Comentadas"]}]
blocos: [{"titulo": "Auditoria de Fórmulas", "trecho": "informatica/a06/s11"}, {"titulo": "Consolidação de Dados", "trecho": "informatica/a06/s11"}, {"titulo": "Validação de Dados", "trecho": "informatica/a06/s11"}]
---
Uma planilha só é confiável quando se sabe de onde vem cada número, como juntar dados espalhados e como impedir digitações erradas. Para isso, o Excel oferece três grupos de recursos: a **auditoria de fórmulas**, a ferramenta **Consolidar** e a **validação de dados**. As provas perguntam o sentido das setas de auditoria, o efeito de criar vínculos na consolidação e o que cada estilo de alerta permite ao usuário. Os caminhos de menu seguem o Excel do Microsoft 365 em português.

> [!objetivos]
> - Rastrear precedentes e dependentes e usar Avaliar Fórmula, Janela de Inspeção e Mostrar Fórmulas.
> - Consolidar dados por posição ou por categoria, com ou sem vínculos.
> - Configurar critérios, mensagem de entrada e alerta de erro na validação de dados.
> - Distinguir os estilos Parar, Aviso e Informações.

## Auditoria de Fórmulas

Em uma planilha grande, é difícil descobrir a origem de um valor ou o efeito de mudar uma célula. Para isso, a guia **Fórmulas** do Microsoft Excel oferece o grupo **Auditoria de Fórmulas**. Esse conjunto de ferramentas disponibiliza diagnóstico visual, inspeção passo a passo e monitoramento contínuo.

O esquema lista os comandos do grupo.

```mermaid Comandos de auditoria de fórmulas
flowchart TD
    A["Guia Fórmulas, grupo Auditoria"] --> B["Rastrear Precedentes"]
    A --> C["Rastrear Dependentes"]
    A --> D["Remover Setas"]
    A --> E["Avaliar Fórmula"]
    A --> F["Janela de Inspeção"]
    A --> G["Mostrar Fórmulas"]
```

Dois conceitos organizam o assunto. Célula **precedente** é a que alimenta uma fórmula. Célula **dependente** é a que contém uma fórmula que usa outra célula. Se D10 contém `=B5*2`, B5 é precedente de D10, e D10 é dependente de B5.

### Rastrear Precedentes

O comando **Rastrear Precedentes** permite visualizar quais células fornecem informações diretamente para a célula selecionada. Ao acionar essa função, o Excel desenha setas com um pequeno círculo na célula de origem e a ponta na célula da fórmula. As setas são azuis; quando uma célula envolvida no cálculo tem erro, aparecem setas vermelhas.

- **Células locais na mesma planilha**: o software exibe setas azuis contínuas apontando diretamente das células de entrada para a fórmula ativa.
- **Células em outras planilhas ou pastas de trabalho externas**: o Excel desenha uma linha tracejada preta conectada a um ícone estilizado de planilha eletrônica. Dê um clique duplo sobre a linha tracejada para abrir a caixa de diálogo "Ir Para", facilitando a navegação até o endereço externo.
- **Chamadas sucessivas**: cada clique subsequente no botão Rastrear Precedentes expande a análise em um nível precedente adicional na cadeia de cálculo.

> [!bizu]
> Guarde a regra prática para a prova: os **precedentes alimentam** a célula examinada. A seta nasce na célula fornecedora de dado e aponta diretamente para a fórmula que realiza o cálculo.

### Rastrear Dependentes

O comando **Rastrear Dependentes** executa o movimento inverso. Ele responde à seguinte pergunta: se o operador alterar o valor desta célula agora, quais fórmulas da planilha sofrerão impacto direto ou indireto?

- Ao clicar sobre uma célula com dado e acionar o botão, setas azuis partem da célula ativa em direção a todas as outras células que a utilizam como argumento de cálculo.
- Cliques sucessivos mostram os níveis indiretos de dependência.

### Remoção de Setas Gráficas

As setas de auditoria são desenhos temporários sobre as células. Não alteram valores, formatos nem fórmulas. 

Para limpá-las da interface, o operador utiliza o botão **Remover Setas**. O menu suspenso desse comando oferece três opções específicas:

1. **Remover Setas**: apaga todas as representações vetoriais presentes na planilha.
2. **Remover Setas Precedentes**: elimina somente as setas de precedência de um nível por clique.
3. **Remover Setas Dependentes**: elimina somente as setas de dependência de um nível por clique.

A tabela resume o que cada comando faz.

| Comando de Auditoria | Ação Visual Realizada | Sentido do Vetor |
|---|---|---|
| Rastrear Precedentes | Identifica as células que alimentam o cálculo | Da fonte de dados para a célula ativa |
| Rastrear Dependentes | Identifica as fórmulas que dependem da célula ativa | Da célula ativa para as fórmulas consumidoras |
| Remover Setas | Limpa as sobreposições gráficas da tela | Não possui sentido vetorial (exclusão) |
| Mostrar Fórmulas | Substitui resultados numéricos pelos textos das fórmulas | Alternância de modo em toda a planilha |
| Avaliar Fórmula | Abre caixa de diálogo para cálculo subexpressão a subexpressão | Execução incremental passo a passo |
| Janela de Inspeção | Painel fixo para monitorar células críticas de qualquer aba | Monitoramento desacoplado em tempo real |

### Avaliar Fórmula e Janela de Inspeção

O recurso **Avaliar Fórmula** mostra o cálculo por etapas. Ao clicar nesse botão, uma janela exibe a expressão completa da célula selecionada. 

A primeira subexpressão a ser calculada surge sublinhada. Ao pressionar o botão **Avaliar**, o Excel substitui o trecho sublinhado pelo seu resultado intermediário e avança para a próxima etapa lógica. Ajuda a achar a causa de erros em fórmulas aninhadas.

### Janela de Inspeção, Mostrar Fórmulas e Verificação de Erros

A **Janela de Inspeção** permite adicionar células estratégicas de qualquer aba ou arquivo aberto a uma lista de observação permanente. Mesmo navegando em abas distantes, o usuário acompanha atualizações em tempo real no valor, na fórmula e no endereço da célula monitorada.

> [!exemplo]
> Suponha que a célula `D10` possua a fórmula `=SE(SOMA(A1:A5)>100; B1*2; C1/2)`. O recurso Avaliar Fórmula exibirá primeiro o sublinhado em `SOMA(A1:A5)`. Ao clicar em Avaliar, esse trecho torna-se um valor numérico (por exemplo, `120`). A expressão passa a exibir `=SE(120>100; B1*2; C1/2)`. O próximo passo avalia o teste lógico para `VERDADEIRO`, direcionando a execução final exclusivamente para `B1*2`.

---

**Mostrar Fórmulas** exibe na grade o texto das fórmulas no lugar dos resultados, em toda a planilha. O atalho é `Ctrl` mais a tecla do acento grave. Acionado de novo, o comando volta a mostrar os valores. Nada é alterado nas células.

A **Verificação de Erros**, no mesmo grupo, percorre a planilha em busca de fórmulas com problema e oferece ajuda para corrigi-las.

## Consolidação de Dados

Imagine que cada unidade de uma repartição preencha a própria planilha mensal. Ao fim do período, é preciso reunir os números em um só resumo. **Consolidar** é combinar dados de várias planilhas, ou de vários arquivos, em uma área de destino.

O Microsoft Excel disponibiliza para essa tarefa a ferramenta **Consolidar**, localizada na guia **Dados**, grupo **Ferramentas de Dados**.

O fluxo mostra várias origens e um destino.

```mermaid Fluxo da consolidação de dados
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
- **Contagem**: conta as células preenchidas. Existe também a opção que conta apenas números.
- **Máximo e Mínimo**: extrai o maior ou o menor valor entre os intervalos combinados.
- **Produto**: multiplica os valores coincidentes.
- **DesvPad e DesvPadp**: calcula desvios-padrão amostrais e populacionais.
- **Var e Varp**: calcula variâncias estatísticas.

### Métodos de Agrupamento: Posição versus Rótulo

A consolidação de matrizes pode ser executada por dois métodos distintos:

1. **Consolidação por Posição**: adotada quando todas as planilhas de origem possuem idêntica estrutura dimensional. Por exemplo, a célula `B2` sempre contém o número de ocorrências de janeiro em todas as abas. O Excel soma o conteúdo da célula `B2` de cada planilha selecionada sem precisar ler cabeçalhos.
2. **Consolidação por Categoria (Rótulos)**: utilizada quando a ordem das linhas ou colunas varia entre as fontes. O usuário marca as opções **Linha superior** e/ou **Coluna esquerda**. O Excel lê os nomes das categorias e consolida os números com base na coincidência dos textos dos rótulos, mesmo que a ordem física seja completamente diferente.

O esquema compara os dois métodos.

```mermaid Métodos de consolidação
flowchart TD
    M["Métodos de consolidação"] --> P["Por posição"]
    M --> R["Por categoria (rótulos)"]
    P --> P1["Exige mesma estrutura de células"]
    P --> P2["Não depende de cabeçalhos"]
    R --> R1["Usa Linha superior e/ou Coluna esquerda"]
    R --> R2["Alinha dados pelo texto dos rótulos"]
```

### A Opção Crítica: Criar Vínculos com Dados de Origem

Na parte inferior da janela de consolidação, existe a caixa de seleção **Criar vínculos com dados de origem**. Essa opção é muito cobrada.

- **Caixa desmarcada (Padrão)**: o Excel realiza uma consolidação **estática**. O software calcula os valores pontuais no momento da operação e grava apenas números fixos na planilha destino. Se os valores das planilhas de origem mudarem no futuro, a tabela consolidada permanecerá inalterada.
- **Caixa marcada**: o Excel realiza uma consolidação **dinâmica**. O programa constrói fórmulas de referência externa e organiza as linhas em uma estrutura de tópicos com botões de recolhimento e expansão (+ e -). Qualquer alteração nas matrizes originais será imediatamente refletida no resumo consolidado.

> [!pegadinha]
> Consolidar não atualiza o resumo sozinho em qualquer caso. Com a opção desmarcada, não há vínculo: o destino guarda valores fixos. Os vínculos também não podem ser criados quando a origem e o destino estão na mesma planilha.

A tabela mostra o efeito de marcar ou não a opção.

| Característica da Consolidação | Vínculos Desmarcados (Estático) | Vínculos Marcados (Dinâmico) |
|---|---|---|
| Natureza dos dados finais | Constantes numéricas gravadas | Fórmulas com apontamento externo |
| Reação a mudanças na origem | Não atualiza; permanece congelado | Atualiza imediatamente |
| Estrutura visual gerada | Tabela simples bidimensional | Estrutura de tópicos agrupada (+ e -) |
| Desempenho do arquivo | Leve; sem conexões em segundo plano | Mais pesado por manter dependências ativas |

---

### Outras formas de reunir dados

A ferramenta *Consolidar* não é o único caminho. Fórmulas podem buscar valores em outras planilhas, e a **tabela dinâmica** resume bases extensas. O **Power Query** (guia *Dados*, grupo *Obter e Transformar Dados*) importa dados de pastas de trabalho, arquivos CSV, bancos de dados ou páginas da web. Ele permite limpar e combinar as fontes antes de carregá-las na planilha. Quando a origem muda, o resultado é refeito com o comando **Atualizar**.

## Validação de Dados

A qualidade de um relatório começa na digitação. Um valor fora da faixa ou um nome escrito de duas formas atrapalha somas, filtros e tabelas dinâmicas.

Para controlar o que pode ser inserido em uma célula, o Excel dispõe do recurso **Validação de Dados**, acessível na guia **Dados**, grupo **Ferramentas de Dados**.

A janela de validação tem três guias, mostradas no esquema.

```mermaid Guias da validação de dados
flowchart TD
    V["Validação de Dados"] --> C["Guia Configurações"]
    V --> E["Guia Mensagem de Entrada"]
    V --> A["Guia Alerta de Erro"]
    C --> C1["Define o critério: inteiro, lista, data"]
    E --> E1["Balão de orientação na célula selecionada"]
    A --> A1["Estilo: Parar, Aviso ou Informações"]
```

### Critérios de Validação Disponíveis

Na guia **Configurações**, escolhe-se a regra que o dado digitado deve satisfazer. Há também a caixa *Ignorar em branco*, que decide se a célula vazia é aceita.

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

O esquema compara os três estilos.

```mermaid Estilos de alerta de erro
flowchart TD
    S["Estilos de Alerta de Erro"] --> P["Parar: X vermelho"]
    S --> W["Aviso: exclamação amarela"]
    S --> I["Informações: i azul"]
    P --> P1["Bloqueia a entrada: Repetir, Cancelar"]
    W --> W1["Pergunta se deseja continuar: Sim, Não, Cancelar"]
    I --> I1["Apenas informa: OK, Cancelar"]
```

No estilo **Parar (Stop)**, o ícone exibe um círculo vermelho com um X branco. É o estilo mais rígido: o Excel bloqueia o dado inválido. A janela oferece apenas os botões **Repetir** (reabre o campo para correção imediata) e **Cancelar** (restaura o conteúdo anterior da célula).

No estilo **Aviso (Warning)**, o ícone apresenta um triângulo amarelo com um ponto de exclamação. É o estilo intermediário. O sistema adverte o usuário de que o valor viola a regra, mas formula a pergunta: *"Deseja continuar?"*. O operador dispõe dos botões **Sim** (aceita o valor incorreto na célula), **Não** (reabre a célula para edição) e **Cancelar** (anula a digitação).

No estilo **Informações (Information)**, o ícone exibe um círculo azul com a letra "i" minúscula. É o estilo mais brando. O sistema apenas comunica a incompatibilidade da entrada, aceitando o dado mediante um clique no botão **OK** ou descartando-o com o botão **Cancelar**.

> [!atencao]
> A afirmação "toda validação de dados impede valores incorretos" é falsa. Só o estilo **Parar** bloqueia a digitação de um dado inválido. Os estilos **Aviso** e **Informações** concedem ao usuário a faculdade de confirmar e manter o valor divergente na célula.

A tabela reúne o comportamento de cada estilo.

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

## Mapa da seção

A tabela reúne localização e ponto cobrado de cada ferramenta.

| Ferramenta | Onde fica | O que faz | Ponto cobrado |
| --- | --- | --- | --- |
| Rastrear Precedentes | Fórmulas, Auditoria | Mostra quem alimenta a fórmula | Seta chega à célula analisada |
| Rastrear Dependentes | Fórmulas, Auditoria | Mostra quem usa a célula | Seta sai da célula analisada |
| Avaliar Fórmula | Fórmulas, Auditoria | Calcula por etapas | Trecho sublinhado é o próximo |
| Janela de Inspeção | Fórmulas, Auditoria | Acompanha células de longe | Vale para outras abas |
| Mostrar Fórmulas | Fórmulas, Auditoria | Exibe o texto das fórmulas | Não altera dados |
| Consolidar | Dados, Ferramentas de Dados | Reúne várias origens | Vínculos tornam o resumo atualizável |
| Validação de Dados | Dados, Ferramentas de Dados | Restringe a digitação | Só o estilo Parar bloqueia |
| Circular Dados Inválidos | Menu da Validação | Destaca valores fora da regra | Não apaga nada |

### Para fixar

- Precedentes alimentam a célula; dependentes usam o valor dela.
- Remover as setas não altera valores nem fórmulas.
- Avaliar Fórmula resolve a expressão passo a passo, a partir do trecho sublinhado.
- Mostrar Fórmulas troca resultados por fórmulas na tela.
- A consolidação por posição exige a mesma disposição; a por categoria usa os rótulos.
- Sem vínculos, o resultado consolidado fica fixo; com vínculos, passa a ter fórmulas e tópicos.
- O estilo Parar bloqueia o dado inválido; Aviso e Informações permitem mantê-lo.
- A mensagem de entrada orienta antes da digitação; o alerta de erro reage depois dela.
- Circular Dados Inválidos localiza valores que já estavam fora da regra.
