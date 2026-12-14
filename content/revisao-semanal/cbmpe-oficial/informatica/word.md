---
tema: "informatica/word"
titulo: "Microsoft Word"
disciplina: "informatica"
paginas: 2.45
secoes: ["informatica/word-interface", "informatica/word-inserir-design", "informatica/word-layout-referencias-correspondencias", "informatica/word-recursos-avancados-atalhos", "informatica/word-revisao-exibir", "informatica/word-pagina-inicial", "informatica/word-guia-arquivo", "informatica/word-versoes"]
---
```mapa
Microsoft Word
- Interface → 1
  - guias > grupos > comandos
  - Arquivo (Backstage) não se personaliza !pegadinha
- Inserir e Design → 2
  - Ctrl+K link; Ctrl+Enter quebra de página
  - marca d'água na guia Design
- Atalhos → 3
  - Ctrl+N negrito, Ctrl+S sublinhado, Ctrl+B salvar !cai
  - Ctrl+O novo, Ctrl+A abrir, F12 salvar como !decorar
  - F7 abre o Editor (ortografia e gramática)
- Seleção e edição → 4
  - 3 cliques no texto: parágrafo !cai
  - pincel: duplo clique fixa
- Layout e Referências → 5, 6
  - quebra de seção para retrato e paisagem !cai
  - sumário exige estilos de título
  - mala direta: principal + fonte = mesclado
- Revisão e formatos → 7
  - Controlar Alterações na guia Revisão !cai
  - .docm guarda macros !decorar
```

### Interface e Faixa de Opções !cai
A **barra de título** traz o nome do arquivo, a caixa de pesquisa e os controles da janela (duplo clique maximiza ou restaura). A **barra de ferramentas de acesso rápido** tem, por padrão, Salvar (`Ctrl+B`), Desfazer (`Ctrl+Z`), Refazer (`Ctrl+R`) e o menu Personalizar. A **Faixa de Opções** (*Ribbon*) organiza **guias**, que reúnem **grupos**, que reúnem **comandos**; `Ctrl+F1` recolhe ou expande a faixa. A guia **Arquivo** abre o **Backstage** (tela de ações sobre o arquivo) e **não pode ser personalizada** como as outras. **Guias contextuais** (Design da Tabela e Layout da tabela, Formatar Imagem) só aparecem com o objeto selecionado. São **5 modos de exibição** (Layout de Impressão, Modo de Leitura, Layout da Web, **Estrutura de Tópicos**, que mostra os títulos em níveis com um marcador à esquerda de cada parágrafo para expandir, recolher e mover, e Rascunho), mas a **barra de status** mostra só 3 (Leitura, Impressão e Web), além de páginas, palavras e **zoom de 10% a 500%**. O **Microsoft 365** é assinatura em nuvem com atualização mensal; o Word 2019 trouxe tradução integrada e leitura em voz alta.

### Inserir e Design
**Inserir**: Folha de Rosto; Quebra de Página; **Tabela** (pode ser **aninhada**, dentro de uma célula de outra); Imagens, SmartArt (diagrama pronto), Gráfico e **Instantâneo** (captura uma janela aberta e a insere como figura); **Link**; **Indicador** (nomeia um ponto do texto para saltar a ele); **Referência Cruzada** (remete a título, tabela ou figura e se atualiza); Cabeçalho, Rodapé e Número de Página; **Partes Rápidas** (AutoTexto e campos; **campo** é um código que o Word preenche e atualiza sozinho, como data e número de página); **Letra Capitular** (inicial grande ocupando várias linhas). **Design**: **Temas** (cores, fontes e efeitos em todo o documento), **Marca d'Água**, **Cor da Página** e **Bordas de Página** (na guia Design desde o Word 2013). Em tabela, `=SUM(ABOVE)` soma as células acima e `=AVERAGE(LEFT)` faz a média das da esquerda; **Repetir Linhas de Cabeçalho** (Layout da tabela) repete o título em cada página.

### Atalhos do Word em português !cai !wide
| Grupo | Atalho → efeito |
|---|---|
| Arquivo | `Ctrl+O` novo · `Ctrl+A` abrir · `Ctrl+B` salvar · `F12` salvar como · `Ctrl+P` imprimir |
| Fonte | `Ctrl+N` negrito · `Ctrl+I` itálico · `Ctrl+S` sublinhado · `Ctrl+=` subscrito (H₂O) · `Ctrl+Shift++` sobrescrito (x²) · `Shift+F3` alterna maiúsculas e minúsculas · `Ctrl+Espaço` limpa a formatação direta (não tira o realce) |
| Parágrafo | `Ctrl+Q` esquerda · `Ctrl+E` centro · `Ctrl+G` direita · `Ctrl+J` justificado · `Ctrl+*` Mostrar Tudo (marcas ¶ e espaços, que não saem na impressão) |
| Edição | `Ctrl+T` seleciona tudo · `Ctrl+Shift+→` estende a seleção até o fim da palavra (`Shift+→`, um caractere) · `Ctrl+L` localizar · `Ctrl+U` substituir · `Ctrl+Z` desfazer · `Ctrl+R` ou `Ctrl+Y` refazer/repetir |
| Inserir e Referências | `Ctrl+Enter` quebra de página · `Ctrl+K` link (`Ctrl+clique` segue o link) · `Alt+Ctrl+F` nota de rodapé · `Alt+Ctrl+D` nota de fim · `Ctrl+F9` insere campo e `F9` atualiza |
| Revisão e Exibir | `F7` **Editor** (nome atual da verificação de ortografia e gramática, guia Revisão) · `Shift+F7` sinônimos · `Ctrl+Shift+E` controlar alterações · `Alt+F8` macros |

### Seleção, pincel e substituir
**No texto**: 2 cliques selecionam a palavra; **3 cliques, o parágrafo**. **Na margem esquerda**: 1 clique seleciona a linha, 2 o parágrafo, 3 o documento inteiro. O **Pincel de Formatação** (guia Página Inicial) copia o formato sem o texto: clique simples aplica uma vez; **duplo clique** o mantém ativo até `Esc`. **Estilos de Título** padronizam o texto e são exigidos pelo sumário automático.

### Mala direta
Guia **Correspondências**: **documento principal** (o texto comum) + **fonte de dados** (lista de destinatários) = **documento mesclado** (uma cópia por pessoa). Os campos aparecem entre `<<` e `>>` (`<<Nome>>`), e o comando final é **Concluir e Mesclar**.

### Layout e Referências
**Layout** (chamada "Layout da Página" até o Word 2013): Margens, **Medianiz** (espaço extra na margem interna ou superior para encadernar), Orientação e Quebras. **Quebra de seção** (Próxima Página, Contínuo, Página Par, Página Ímpar) é **necessária** para ter páginas em retrato e em paisagem no mesmo arquivo ou cabeçalhos diferentes. **Referências**: **sumário automático**, que depende dos **estilos de Título** aplicados antes; **nota de rodapé** (base da mesma página, números arábicos) × **nota de fim** (final do documento, romanos minúsculos); **índice remissivo** (termos em ordem alfabética, de entradas marcadas com `Alt+Shift+X`).

### Revisão, macros e formatos
**Controlar Alterações** (`Ctrl+Shift+E`) marca inserções sublinhadas e exclusões tachadas, para aceitar ou rejeitar; **Comparar** confronta duas versões e gera um **terceiro documento** com as diferenças. **Macro** é automação em VBA (*Visual Basic for Applications*), gerenciada por `Alt+F8`. Formatos: `.docx` é o padrão, sem macros (pacote ZIP de arquivos XML, *eXtensible Markup Language*, linguagem de marcação em texto); `.docm` guarda macros; `.dotx` e `.dotm` são modelos sem e com macros. Na impressão, o hífen indica intervalo e a vírgula separa: `1-3,7` imprime 1, 2, 3 e 7.

### Quadro: grupos das guias do Word
| Guia | Grupos (comandos que mais caem) |
|---|---|
| Página Inicial | **Área de Transferência** (Recortar, Copiar, Colar, **Pincel de Formatação**; guarda até 24 itens) · Fonte · Parágrafo · Estilos · Edição (Localizar, Substituir, Selecionar) · Voz (Ditar) |
| Inserir | Páginas (Folha de Rosto, Página em Branco, Quebra de Página) · Tabelas · Ilustrações (Imagens, Formas, SmartArt, Gráfico, Instantâneo) · **Links** (Link, Indicador, Referência Cruzada) · Comentários · Cabeçalho e Rodapé · **Texto** (Caixa de Texto, Partes Rápidas, WordArt, Letra Capitular) · Símbolos (Equação, Símbolo) |
| Design | Formatação do Documento (Temas, conjuntos de estilos) · Plano de Fundo da Página (Marca d'Água, Cor da Página, Bordas de Página) |
| Layout | Configurar Página (Margens, Orientação, Tamanho, Colunas, Quebras, Hifenização) · Parágrafo (recuo e espaçamento) · Organizar (Posição, **Quebra de Texto Automática**: alinhado, quadrado, justo, atrás ou na frente do texto) |
| Referências | **Sumário** · **Notas de Rodapé** · Citações e Bibliografia · **Legendas** · **Índice** |
| Correspondências | Criar (Envelopes, Etiquetas) · Iniciar Mala Direta · Gravar e Inserir Campos · Visualizar Resultados · Concluir |
| Revisão | **Revisão de Texto** (Editor `F7`, Dicionário de Sinônimos, Contagem de Palavras) · Fala (Ler em Voz Alta) · Acessibilidade · Idioma (Traduzir) · Comentários · **Controle** (Controlar Alterações; Exibir para Revisão: Marcação Simples, Todas as Marcações, Sem Marcação; Painel de Revisão) · Alterações (Aceitar, Rejeitar) · Comparar · Proteger (Restringir Edição) |
| Exibir | Modos de Exibição · Mostrar (Régua, Linhas de Grade, Painel de Navegação) · Zoom · Janela · Macros |

### Não confunda
- **Ctrl+S × Ctrl+B no Word**: `Ctrl+S` sublinha e `Ctrl+B` salva; no Writer é o inverso (`Ctrl+B` negrito, `Ctrl+S` salvar).
- **Ctrl+O × Ctrl+A**: `Ctrl+O` cria documento novo e `Ctrl+A` abre um existente (no Writer, `Ctrl+A` seleciona tudo).
- **3 cliques no texto × na margem**: no texto selecionam o parágrafo; na margem, o documento inteiro.
- **Pincel × Colar**: o Pincel (Área de Transferência) copia só o formato; Colar leva o conteúdo.
- **Quebra de página × quebra de seção**: a de página só passa à folha seguinte; a de seção cria uma parte com orientação, margens e cabeçalhos próprios.
- **Controlar alterações × Comparar**: o primeiro marca as mudanças enquanto se edita; o segundo confronta dois arquivos prontos num terceiro.
