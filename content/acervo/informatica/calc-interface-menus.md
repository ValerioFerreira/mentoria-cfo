---
id: "informatica/calc-interface-menus"
titulo: "Calc: conceitos, interface e menus"
objetivo: "Identificar as características, as áreas da janela, os limites da planilha e os menus e atalhos do LibreOffice Calc."
materias: ["informatica"]
base: [{"aula": "informatica/a07", "paginas": "7-19"}]
edital: ["geral:7.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-04"
fontes: ["Ajuda do LibreOffice, Menus do Calc — https://help.libreoffice.org/latest/pt-BR/text/scalc/main0100.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Barra de fórmula — https://help.libreoffice.org/latest/pt-BR/text/scalc/main0206.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Barra de status — https://help.libreoffice.org/latest/pt-BR/text/scalc/main0208.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Teclas de atalho para planilhas — https://help.libreoffice.org/latest/pt-BR/text/scalc/04/01020000.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Teclas de atalho gerais — https://help.libreoffice.org/latest/pt-BR/text/shared/04/01010000.html — consultado em 2026-11-24", "Ajuda do LibreOffice, menus Dados e Planilha — https://help.libreoffice.org/latest/pt-BR/text/scalc/main0112.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Segurança na exportação em PDF — https://help.libreoffice.org/latest/pt-BR/text/shared/01/ref_pdf_export_security.html — consultado em 2026-11-24", "The Document Foundation, notas da versão 7.4 — https://wiki.documentfoundation.org/ReleaseNotes/7.4 — consultado em 2026-11-24", "LibreOffice, linha do tempo — https://www.libreoffice.org/libreoffice-timeline/ — consultado em 2026-11-24"]
notas: "Texto reescrito por inteiro (mantidos os títulos ## de blocos); removida a parte 'Exercícios Práticos e Questões Comentadas' (questões dentro da teoria), também retirada de blocos. Parte nova 'Tabelas de dados, destaque e exportação' (em blocos) cobre ordenação, filtros, tabela dinâmica, formatação condicional e exportação do item geral:7.5; gráficos ficam em calc-funcoes-logicas-texto-data-detetive. Alguns atalhos repetem os das seções de referências e de atalhos."
costura: "nenhuma"
origem: [{"trecho": "informatica/a07/s01", "partes": "todas"}]
blocos: [{"titulo": "Visão Geral e Conceitos Básicos do Padrão ODF", "trecho": "informatica/a07/s01"}, {"titulo": "Contexto Histórico da Suíte LibreOffice", "trecho": "informatica/a07/s01"}, {"titulo": "Anatomia da Interface e Barra de Ferramentas", "trecho": "informatica/a07/s01"}, {"titulo": "Estrutura da Planilha Eletrônica", "trecho": "informatica/a07/s01"}, {"titulo": "Barra de Status e Modos de Seleção", "trecho": "informatica/a07/s01"}, {"titulo": "Menus Operacionais e Comandos Essenciais", "trecho": "informatica/a07/s01"}, {"titulo": "Tabelas de dados, destaque e exportação", "trecho": "informatica/a07/s01"}]
---
O **LibreOffice Calc** é o programa de planilha eletrônica da suíte livre LibreOffice. Com ele se montam tabelas, fazem-se cálculos, criam-se gráficos e organizam-se listas, como a escala de plantão de uma equipe ou o controle de combustível de uma frota. As provas cobram o nome de cada parte da janela, os limites da planilha, o formato dos arquivos e o menu em que fica cada comando. Esta seção apresenta esse mapa do programa.

> [!objetivos]
> - Reconhecer as características do Calc, o formato aberto ODF e a origem da suíte.
> - Nomear as barras da janela e os elementos da barra de fórmulas.
> - Descrever linhas, colunas, células, intervalos, planilhas e seus limites.
> - Localizar os comandos nos onze menus e usar os atalhos mais cobrados.
> - Distinguir ordenação, filtro, tabela dinâmica, formatação condicional e exportação.

## Visão Geral e Conceitos Básicos do Padrão ODF

Uma **suíte de escritório** é um conjunto de programas que se complementam. O LibreOffice é mantido pela fundação *The Document Foundation* e é um **software livre**: qualquer pessoa pode usá-lo, copiá-lo, estudá-lo, modificá-lo e redistribuí-lo sem pagar licença. É **multiplataforma**, com versões para Windows, Linux e macOS, e tem interface traduzida para dezenas de idiomas.

O formato padrão de seus arquivos é o **ODF** (*Open Document Format*), um padrão aberto baseado em XML, mantido pela organização OASIS e adotado como norma internacional (ISO/IEC 26300). Como a especificação é pública, outros programas conseguem ler o arquivo, e o usuário não fica preso a um único fabricante. Cada programa tem a sua extensão, como compara a tabela.

| Programa | Para que serve | Extensão ODF | Correspondente na Microsoft |
|---|---|---|---|
| **Calc** | Planilha eletrônica | `.ods` | Excel (`.xlsx`) |
| **Writer** | Editor de texto | `.odt` | Word (`.docx`) |
| **Impress** | Apresentações | `.odp` | PowerPoint (`.pptx`) |
| **Draw** | Desenho vetorial | `.odg` | Visio |
| **Base** | Banco de dados | `.odb` | Access |

Há ainda o **Math**, editor de fórmulas matemáticas, que usa a extensão `.odf`. Um arquivo ODF é, por dentro, um pacote compactado que reúne arquivos XML.

O Calc também **abre e salva** arquivos do Excel (`.xls` e `.xlsx`) e arquivos de texto **CSV** (valores separados por vírgula ou por outro caractere), além de exportar a planilha em **PDF** e em **HTML**. Traz centenas de funções, gráficos em duas e três dimensões, tabelas dinâmicas e o recurso de **cenários**, que compara hipóteses do tipo "e se o preço do diesel subir?".

> [!atencao] Extensão do Calc
> O formato nativo do Calc é o **`.ods`** (*spreadsheet*, planilha). O `.odt` é do Writer e o `.odp` é do Impress. Salvar em `.xlsx` é possível, mas não é o formato padrão.

> [!pegadinha]
> A afirmação de que o Calc só abre arquivos `.ods` é **falsa**. Também é falso dizer que o Excel é o formato nativo dele. Abrir e salvar outros formatos é compatibilidade, não padrão.

## Contexto Histórico da Suíte LibreOffice

A suíte nasceu de um produto pago. O **StarOffice** foi criado pela empresa alemã Star Division. Em 1999, a **Sun Microsystems** comprou a empresa. No ano 2000, a Sun abriu o código do programa e deu origem ao projeto **OpenOffice.org**, alternativa gratuita ao pacote da Microsoft.

No Brasil, o projeto adotou o nome **BrOffice.org**, porque a marca parecida já estava registrada por outra empresa. Depois que a Oracle comprou a Sun, parte da comunidade de desenvolvedores criou a *The Document Foundation*, em setembro de 2010, e lançou o **LibreOffice**, uma ramificação (*fork*) do OpenOffice.org. A primeira versão, 3.3, saiu no início de 2011, e a comunidade brasileira deixou a marca BrOffice.org no mesmo ano.

A linha do tempo abaixo resume a sequência.

```mermaid Linha do tempo até o LibreOffice
flowchart LR
  A["StarOffice (Star Division)"] --> B["1999: compra pela Sun"]
  B --> C["2000: OpenOffice.org"]
  C --> D["No Brasil: BrOffice.org"]
  D --> E["2010: LibreOffice"]
```

## Anatomia da Interface e Barra de Ferramentas

Ao abrir o Calc sem arquivo, aparece um documento vazio com o nome provisório **Sem título 1**; um segundo documento novo recebe o número 2, e assim por diante. O nome definitivo é pedido no primeiro salvamento. O desenho mostra a posição das áreas principais da janela.

```svg Áreas principais da janela do Calc
<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="580" height="250" fill="#ffffff" stroke="#0e1b2e"/>
  <rect x="10" y="10" width="580" height="30" fill="#f3f5f8" stroke="#0e1b2e"/>
  <text x="24" y="30" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">Barra de título: Sem título 1</text>
  <rect x="10" y="40" width="580" height="28" fill="#ffffff" stroke="#0e1b2e"/>
  <text x="24" y="59" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">Barra de menus</text>
  <rect x="10" y="68" width="580" height="28" fill="#f3f5f8" stroke="#0e1b2e"/>
  <text x="24" y="87" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">Barras de ferramentas Padrão e Formatação</text>
  <rect x="10" y="96" width="110" height="30" fill="#ffffff" stroke="#d4301f"/>
  <text x="18" y="116" font-family="Public Sans, Arial, sans-serif" font-size="12" fill="#d4301f">Caixa de nome</text>
  <rect x="120" y="96" width="90" height="30" fill="#ffffff" stroke="#2563eb"/>
  <text x="128" y="116" font-family="Public Sans, Arial, sans-serif" font-size="12" fill="#2563eb">fx  Σ  =</text>
  <rect x="210" y="96" width="380" height="30" fill="#ffffff" stroke="#059669"/>
  <text x="220" y="116" font-family="Public Sans, Arial, sans-serif" font-size="12" fill="#059669">Linha de entrada</text>
  <rect x="10" y="126" width="580" height="78" fill="#ffffff" stroke="#0e1b2e"/>
  <text x="200" y="170" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778">Grade de células (colunas e linhas)</text>
  <rect x="10" y="204" width="580" height="28" fill="#f3f5f8" stroke="#0e1b2e"/>
  <text x="24" y="223" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">Abas das planilhas</text>
  <rect x="10" y="232" width="580" height="28" fill="#ffffff" stroke="#0e1b2e"/>
  <text x="24" y="251" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">Barra de status</text>
</svg>
```

### Barra de título e barra de menus

A **barra de título**, no alto, mostra o nome do arquivo e do programa e os botões de minimizar, maximizar e fechar. A **barra de menus**, logo abaixo, dá acesso aos comandos e pode ser personalizada.

### Barras de ferramentas

Por padrão aparecem a barra **Padrão** (Novo, Abrir, Salvar, exportar em PDF, Imprimir, Copiar, Colar, Desfazer) e a barra **Formatação** (tipo e tamanho de letra, negrito, alinhamento, formatos de número). Elas podem ficar **encaixadas** nas bordas ou **flutuantes**, e aceitam a inclusão e a retirada de botões. O menu *Exibir* mostra ou oculta cada uma.

### Barra de fórmulas

A **barra de fórmulas** fica acima da grade, em posição fixa: não vira barra flutuante. Pode ser ocultada ou exibida pelo menu *Exibir*. A tabela descreve seus elementos.

| Elemento | O que faz |
|---|---|
| **Caixa de nome** | Mostra a célula ativa (como `B4`), o intervalo ou o nome da área; aceita um endereço digitado para ir até ele |
| **Assistente de funções** (`fx`) | Abre a janela que lista funções e orienta o uso dos argumentos (`Ctrl+F2`) |
| **Selecionar função** (Σ) | Insere uma função, como a soma, e propõe o intervalo vizinho |
| **Função** (`=`) | Coloca o sinal de igual para começar uma fórmula |
| **Cancelar** e **Aceitar** | Aparecem durante a digitação para desfazer ou confirmar a entrada |
| **Linha de entrada** | Mostra o conteúdo real da célula e permite editá-lo |

O botão Σ é chamado em muitos materiais de botão **Soma**: com números acima da célula ativa, ele totaliza a coluna; sem eles, procura os números à esquerda. Enquanto se digita, os botões de soma e de função dão lugar a **Cancelar** e **Aceitar**.

> [!bizu]
> A célula mostra o **resultado**; a linha de entrada mostra a **fórmula**. Para editar dentro da própria célula, use `F2` ou o duplo clique.

## Estrutura da Planilha Eletrônica

O documento do Calc, muitas vezes chamado de **pasta de trabalho**, reúne uma ou mais **planilhas**. Cada planilha é uma grade:

- **Colunas** são verticais e identificadas por **letras**: `A`, `B`, …, `Z`, `AA`, …, até `XFD`.
- **Linhas** são horizontais e identificadas por **números**.
- **Célula** é o encontro de uma coluna com uma linha. O endereço traz a letra antes do número, sem espaço: `C7` está na coluna C e na linha 7.
- **Célula ativa** é a que está selecionada, destacada por uma moldura.
- **Intervalo** é um bloco de células, escrito com o primeiro e o último endereço separados por dois-pontos: `B2:D4` reúne nove células.

Os limites caem com frequência. A tabela os resume.

| Limite por planilha | Valor |
|---|---|
| Linhas | 1.048.576 |
| Colunas nas versões atuais (desde a 7.4) | 16.384 (de `A` até `XFD`) |
| Colunas em versões antigas | 1.024 (até `AMJ`) |

Clicar no cabeçalho da letra seleciona a coluna inteira; clicar no número seleciona a linha. Cada célula aceita texto, número, data, hora ou fórmula. Se os cabeçalhos sumirem, o menu *Exibir* os traz de volta.

> [!exemplo]
> Numa planilha de viaturas, `=SOMA(C2:C6)` soma cinco células, de C2 a C6. Já `=SOMA(C2;C6)` soma só duas, C2 e C6. O dois-pontos significa "até"; o ponto e vírgula separa os argumentos e, na leitura de prova, equivale a "e".

### Abas das planilhas

Abaixo da grade ficam as **abas**, com os nomes iniciais `Planilha1`, `Planilha2` e assim por diante. Pelo botão direito sobre a aba é possível **renomear**, **mudar a cor**, inserir, excluir, mover, copiar ou ocultar a planilha. Segurar `Ctrl` e clicar em várias abas seleciona várias planilhas ao mesmo tempo. `Ctrl+Page Down` vai para a planilha seguinte à direita, e `Ctrl+Page Up`, para a da esquerda.

## Barra de Status e Modos de Seleção

A **barra de status**, na base da janela, informa a situação do documento. O menu *Exibir* pode ocultá-la.

| Campo | Informação |
|---|---|
| Posição no documento | Planilha atual e total, como "Planilha 2 de 3" |
| Estilo de página | Estilo em uso; o duplo clique abre a edição |
| Idioma | Idioma do texto, usado na correção ortográfica |
| Modo de inserção | Inserir ou sobrescrever caracteres |
| Modo de seleção | Forma de marcar as células |
| Modificação e assinatura | Alterações não salvas e assinatura digital |
| Resumo da seleção | Por padrão, a **soma** das células marcadas |
| Zoom | Ampliação da tela |

Há quatro **modos de seleção**: o **padrão**, em que cada clique inicia nova seleção; o de **estender**, que amplia o intervalo até o ponto clicado; o de **adicionar**, que junta blocos separados sem segurar `Ctrl`; e o de **bloco**, que marca retângulos. A tecla `F8` liga e desliga o modo de seleção adicional.

O resumo da barra de status é útil para conferir um total: basta selecionar as células. O botão direito sobre o campo permite escolher outras medidas, como média ou contagem.

> [!pegadinha]
> O valor exibido na barra de status é só uma **consulta**. Ele não é gravado em célula nenhuma e desaparece quando a seleção muda. Para registrar o total na planilha é preciso uma fórmula.

## Menus Operacionais e Comandos Essenciais

A barra de menus do Calc traz, nesta ordem: **Arquivo, Editar, Exibir, Inserir, Formatar, Estilos, Planilha, Dados, Ferramentas, Janela e Ajuda**. O Writer não tem *Planilha* nem *Dados* e, em seu lugar, mostra menus como *Tabela*. Nomes como *Slide* pertencem ao Impress. A tabela indica o que procurar em cada um.

| Menu | Comandos típicos |
|---|---|
| **Arquivo** | Novo, Abrir, Salvar, Salvar como, Exportar, Exportar como PDF, Imprimir, Assinaturas digitais, Fechar |
| **Editar** | Desfazer, Refazer, Cortar, Copiar, Colar especial, Selecionar tudo, Localizar e substituir, Registro de alterações |
| **Exibir** | Barras de ferramentas, barra de fórmulas, barra de status, cabeçalhos, congelar linhas e colunas, quebra de página, tela inteira, zoom |
| **Inserir** | Imagem, gráfico, tabela dinâmica, função, anotação, hiperlink, caractere especial |
| **Formatar** | Limpar formatação direta, células, linhas e colunas, mesclar células, formatação condicional, estilo de página |
| **Estilos** | Aplicar, criar, atualizar e gerenciar estilos de célula e de página |
| **Planilha** | Inserir e excluir células, linhas, colunas e planilhas, renomear, ocultar, comandos de preenchimento, intervalos nomeados |
| **Dados** | Ordenar, filtros, definir intervalo, tabela dinâmica, validação, subtotais, consolidar, texto para colunas |
| **Ferramentas** | Ortografia, autocorreção, atingir meta, solver, **detetive**, cenários, proteger planilha, macros, opções |
| **Janela** | Nova janela, fechar janela, lista dos documentos abertos |
| **Ajuda** | Ajuda do LibreOffice (`F1`), informações de licença, atualizações, sobre o programa |

Os atalhos abaixo aparecem muito nas questões, no Windows e na instalação em português.

| Atalho | Ação |
|---|---|
| `Ctrl+O` / `Ctrl+S` | Abrir / Salvar |
| `Ctrl+Shift+S` / `Ctrl+P` | Salvar como / Imprimir |
| `Ctrl+Z` / `Ctrl+Y` | Desfazer / Refazer |
| `Ctrl+X`, `Ctrl+C`, `Ctrl+V` | Cortar, copiar, colar |
| `Ctrl+H` | Localizar e substituir |
| `F2` | Editar o conteúdo da célula |
| `Ctrl+1` | Janela Formatar células |
| `Ctrl+M` | Limpar formatação direta |
| `Ctrl++` / `Ctrl+-` | Inserir células / Excluir células |
| `Ctrl+F2` | Assistente de funções |
| `Ctrl+F8` | Realce de valores |
| `Ctrl+Shift+J` | Tela inteira |
| `F11` | Estilos |

Três comandos merecem explicação. **Limpar formatação direta** retira o que foi aplicado à mão, como negrito, cor ou borda, e mantém os dados e o estilo da célula. O **realce de valores** pinta, só na tela, o texto de preto, os números de azul e os resultados de fórmulas de verde. A **proteção de planilha** (*Ferramentas*) impede alterações nas células protegidas; a janela permite definir senha e liberar ações específicas, como selecionar células ou, nas versões recentes, inserir e excluir linhas e colunas.

> [!pegadinha]
> *Formulários* **não** é um menu da barra do Calc. E *Estilos* e *Planilha* são menus próprios: não confunda o menu *Planilha* (estrutura) com o menu *Formatar* (aparência).

## Tabelas de dados, destaque e exportação

Uma lista organizada, com uma linha de títulos e um registro por linha, pode ser tratada como uma **tabela de dados**. Os recursos ficam principalmente no menu *Dados*.

| Recurso | Efeito sobre os dados | Caminho |
|---|---|---|
| **Ordenar** | Reorganiza as linhas em ordem crescente ou decrescente por uma ou mais colunas | Dados > Ordenar |
| **Autofiltro** | Cria setas nos títulos para escolher o que exibir; as demais linhas ficam ocultas | Dados > Autofiltro |
| **Filtro padrão** | Filtra por condições combinadas, como "horas maiores que 40" | Dados > Mais filtros |
| **Subtotais** | Insere totais por grupo de uma lista ordenada | Dados > Subtotais |
| **Tabela dinâmica** | Resume uma base grande, cruzando campos em linhas, colunas e totais | Dados > Tabela dinâmica |
| **Validação** | Limita o que pode ser digitado, como notas de 0 a 10 | Dados > Validação |

Filtrar **não apaga** registros: apenas esconde as linhas que não atendem ao critério. Os números de linha ficam descontínuos, o que denuncia o filtro. Já a ordenação muda a posição das linhas.

A **formatação condicional** (*Formatar > Condicional*) aplica um estilo à célula quando uma condição é verdadeira, como pintar de vermelho o estoque abaixo de 5. As condições são avaliadas na ordem, e vale a primeira verdadeira; se o valor mudar, a aparência acompanha.

Para gerar um documento que não se pretende editar, use **Arquivo > Exportar como > Exportar como PDF** ou o botão de exportação direta. A janela de opções permite definir **senha para abrir** o arquivo e uma senha de permissões, que restringe impressão, alterações e cópia do conteúdo. Para entregar a planilha editável a quem usa outro programa, use *Salvar como* e escolha `.xlsx` ou CSV; o CSV guarda só o texto e os valores de **uma planilha**, sem formatação nem gráficos.

## Mapa da seção

O esquema reúne os pontos principais.

```mermaid Mapa da interface do Calc
flowchart TD
  C["LibreOffice Calc"] --> F["Software livre, formato ODF (.ods)"]
  C --> J["Janela"]
  J --> B["Título, menus, ferramentas"]
  J --> BF["Fórmulas: nome, fx, Σ, =, entrada"]
  J --> S["Status: planilha, seleção, soma, zoom"]
  C --> G["Grade: 1.048.576 linhas, 16.384 colunas"]
  C --> M["11 menus"]
  C --> D["Dados: ordenar, filtrar, resumir, validar"]
```

### Para fixar

- O Calc é a planilha do LibreOffice, software livre e multiplataforma; seu formato nativo é o `.ods`, e ele também abre e salva `.xlsx`.
- O LibreOffice surgiu em 2010 a partir do OpenOffice.org, que no Brasil se chamava BrOffice.org.
- Um documento novo se chama *Sem título 1* até ser salvo.
- A barra de fórmulas é fixa e tem Caixa de nome, Assistente de funções, Selecionar função, Função e Linha de entrada.
- Cada planilha tem 1.048.576 linhas e, nas versões atuais, 16.384 colunas, até `XFD`.
- O resumo da barra de status é apenas informativo e não grava nada na planilha.
- Os menus são Arquivo, Editar, Exibir, Inserir, Formatar, Estilos, Planilha, Dados, Ferramentas, Janela e Ajuda.
- `Ctrl+M` limpa a formatação direta, `Ctrl+1` abre Formatar células e `Ctrl+F8` realça os valores.
- Filtrar oculta linhas sem apagá-las; ordenar muda a posição delas.
