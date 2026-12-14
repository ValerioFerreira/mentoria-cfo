---
tema: "informatica/writer"
titulo: "LibreOffice Writer"
disciplina: "informatica"
paginas: 1.5
secoes: ["informatica/writer-mala-direta-atalhos", "informatica/writer-arquivo-editar", "informatica/writer-exibir-inserir-formatar", "informatica/writer-estilo-tabela-ferramentas", "informatica/writer-interface"]
---
```mapa
LibreOffice Writer
- Programa → 1
  - .odt, abre e salva .docx
  - BrOffice foi o nome antigo no Brasil
- Menus → 2
  - Tabela, Formulário e Ferramentas !cai
  - espaçamento em Formatar > Parágrafo
- Seleção e mala direta → 3
  - 3 cliques frase, 4 parágrafo !pegadinha
  - mala direta em Ferramentas
- Atalhos → 4
  - Ctrl+B negrito, Ctrl+U sublinhado !cai
  - F12 numeração, Ctrl+F12 tabela !decorar
```

### Writer: programa e recursos !cai
O **Writer** é o editor de texto do LibreOffice, livre (no Brasil, entre 2006 e 2011, a suíte se chamou **BrOffice.org**). Formato nativo `.odt` (ODF, *OpenDocument Format*, norma ISO 26300); abre e salva `.docx` e `.doc` do Word. **Exportar diretamente como PDF** gera o arquivo sem abrir opções. A **Barra lateral** (`Ctrl+F5`) é o painel à direita com Propriedades (fonte, parágrafo), Página, Estilos, Galeria e Navegador. O **Navegador** (`F5`) lista títulos, tabelas, figuras e seções do documento e salta até eles com duplo clique. Nota de rodapé fica na base da página; nota de fim, no final do documento. Fórmula em tabela (`F2`) usa sinais angulares: `=<A1>+<B2>`. **Ortografia** (`F7`) marca erro ortográfico em vermelho e gramatical em azul; **Autocorreção** corrige digitação, não troca por sinônimo.

### Menus do Writer !wide
| Menu | Comandos típicos |
|---|---|
| Arquivo | Novo, Abrir, Salvar, Salvar como, **Exportar como PDF**, Assistentes, Imprimir |
| Editar | Desfazer, Refazer, Colar especial, **Localizar e substituir**, Registrar alterações |
| Exibir | **Marcas de formatação** (`Ctrl+F10`, mostra ¶, espaços e tabulações, que não se imprimem), Barra lateral, Navegador, réguas, barras de ferramentas, zoom |
| Inserir | quebra de página, imagem, **tabela**, seção, hiperlink, nota de rodapé, cabeçalho e rodapé, campo (número de página, data) |
| Formatar | caractere, **parágrafo** (recuos, **espaçamento entre linhas**: simples, 1,5, duplo), colunas, limpar formatação direta |
| Estilos | aplicar, gerenciar e criar estilos |
| **Tabela** | inserir tabela (`Ctrl+F12`), linhas, colunas, mesclar e dividir células, proteger células, fórmula (`F2`) |
| **Formulário** | onde se criam formulários: caixa de texto, caixa de seleção, botão de opção, caixa de listagem, modo de projeto |
| **Ferramentas** | ortografia, idioma, contagem de palavras, numeração de linhas, **mala direta**, autocorreção, opções |
| Janela / Ajuda | janelas abertas / ajuda (`F1`) |

**Número de página**: Inserir > Cabeçalho e rodapé e, dentro dele, Inserir > Campo > Número da página. **Desenho**: Inserir > Forma ou a barra Desenho (Exibir > Barras de ferramentas).

### Seleção e mala direta
Cliques no Writer: **2** selecionam a palavra, **3** a frase e **4** o parágrafo (no Word, 3 cliques já pegam o parágrafo). `Ctrl` + arrastar seleciona trechos alternados; `Alt` + arrastar seleciona bloco vertical. Arrastar move o texto; com `Ctrl`, copia. No menu Ferramentas, **Numeração de linhas** numera a margem da página e o **Assistente de Mala Direta** junta um modelo a uma fonte de dados (planilha, catálogo, banco `.odb`) e gera cartas ou e-mails personalizados em **5 etapas**: (1) documento inicial; (2) tipo, carta ou e-mail; (3) bloco de endereços; (4) linha de saudação; (5) ajuste de layout e conclusão.

### Atalhos: Writer × Word !wide
| Ação | Writer | Word (português) |
|---|---|---|
| Negrito / itálico / sublinhado | `Ctrl+B` / `Ctrl+I` / `Ctrl+U` | `Ctrl+N` / `Ctrl+I` / `Ctrl+S` |
| Novo / abrir | `Ctrl+N` / `Ctrl+O` | `Ctrl+O` / `Ctrl+A` |
| Salvar / Salvar como | `Ctrl+S` / `Ctrl+Shift+S` | `Ctrl+B` / `F12` |
| Selecionar tudo | `Ctrl+A` | `Ctrl+T` |
| Alinhar à esquerda / centro / direita / justificar | `Ctrl+L` / `Ctrl+E` / `Ctrl+R` / `Ctrl+J` | `Ctrl+Q` / `Ctrl+E` / `Ctrl+G` / `Ctrl+J` |
| Localizar / localizar e substituir | `Ctrl+F` / `Ctrl+H` | `Ctrl+L` / `Ctrl+U` |
| Limpar formatação direta | `Ctrl+M` | `Ctrl+Espaço` |
| Sobrescrito / subscrito | `Ctrl+Shift+P` / `Ctrl+Shift+B` | `Ctrl+Shift++` / `Ctrl+=` |

Só no Writer: `F12` lista numerada e `Shift+F12` marcadores; `Ctrl+F12` insere tabela; `F11` estilos e `Shift+F11` novo estilo; `Ctrl+1` a `Ctrl+3` títulos 1 a 3 (base do sumário); `Ctrl+F7` sinônimos; `Ctrl+F10` marcas de formatação; `Ctrl+Shift+J` tela inteira; `Ctrl+Alt+Shift+V` cola sem formatação; `Ctrl+Shift+F4` Fontes de dados; `Alt+F12` Opções. Em ambos: `Ctrl+Enter` quebra de página e `Shift+Enter` quebra de linha.

### Não confunda
- **Quebra de linha × quebra de página**: `Shift+Enter` muda de linha no mesmo parágrafo; `Ctrl+Enter` leva à página seguinte.
- **F12 no Writer × no Word**: no Writer liga a lista numerada; no Word abre o Salvar como.
- **Caixa de seleção × botão de opção** (formulário): a caixa admite várias escolhas; o botão de opção, uma só.
- **Nota de rodapé × nota de fim**: rodapé na base da página citada; fim no encerramento do documento.
