---
id: "informatica/windows-janelas-explorador"
titulo: "Windows 11: janelas e painéis do Explorador de Arquivos"
objetivo: "Reconhecer as partes e os painéis do Explorador de Arquivos e organizar, alternar e encaixar janelas no Windows 11."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "40-61"}]
edital: ["geral:6.1", "pcpe:1.1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24"]
notas: "Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta. A página de suporte em português lista Ctrl+O para nova janela (provável erro de tradução); usado Ctrl+N. Filtros de busca em português não conferidos na interface."
---

A **janela** é a área retangular da tela em que o Windows exibe um programa, uma pasta ou uma caixa de diálogo. O **Explorador de Arquivos** é o programa que mostra unidades, pastas e arquivos em janelas, e serve de modelo para entender quase todas as outras. As provas apresentam a imagem ou a descrição de uma janela e perguntam o nome de cada parte, o efeito de um botão ou o atalho correspondente.

> [!objetivos]
> - Identificar as partes de uma janela do Explorador de Arquivos e a função de cada uma.
> - Navegar entre pastas pela barra de endereço, pelos botões e pelo painel de navegação.
> - Pesquisar arquivos a partir de uma pasta.
> - Distinguir os painéis de visualização e de detalhes.
> - Alternar e encaixar janelas por mouse e teclado.

## Anatomia de uma janela

O Explorador é aberto por **Windows + E** ou pelo ícone de pasta amarela. A figura esquemática mostra a disposição de suas partes.

```svg Partes da janela do Explorador de Arquivos
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif">
  <rect x="5" y="5" width="590" height="290" rx="8" fill="#ffffff" stroke="#0e1b2e"/>
  <rect x="5" y="5" width="590" height="34" fill="#f3f5f8" stroke="#0e1b2e"/>
  <text x="20" y="27" font-size="13" fill="#0e1b2e">Barra de título com guias</text>
  <text x="515" y="27" font-size="14" fill="#d4301f">_  □  X</text>
  <rect x="5" y="39" width="590" height="34" fill="#ffffff" stroke="#2563eb"/>
  <text x="20" y="61" font-size="13" fill="#0e1b2e">Botões de navegação e barra de endereço</text>
  <text x="455" y="61" font-size="13" fill="#2563eb">Caixa de pesquisa</text>
  <rect x="5" y="73" width="590" height="34" fill="#f3f5f8" stroke="#5b6778"/>
  <text x="20" y="95" font-size="13" fill="#0e1b2e">Barra de comandos: Novo, copiar, colar, Classificar, Exibir</text>
  <rect x="5" y="107" width="140" height="160" fill="#ffffff" stroke="#059669"/>
  <text x="75" y="185" font-size="13" text-anchor="middle" fill="#0e1b2e">Painel de navegação</text>
  <rect x="145" y="107" width="300" height="160" fill="#ffffff" stroke="#e9a90c"/>
  <text x="295" y="185" font-size="13" text-anchor="middle" fill="#0e1b2e">Área de conteúdo</text>
  <rect x="445" y="107" width="150" height="160" fill="#f3f5f8" stroke="#7c3aed"/>
  <text x="520" y="178" font-size="12" text-anchor="middle" fill="#0e1b2e">Painel de detalhes</text>
  <text x="520" y="196" font-size="12" text-anchor="middle" fill="#0e1b2e">ou de visualização</text>
  <rect x="5" y="267" width="590" height="28" fill="#f3f5f8" stroke="#0e1b2e"/>
  <text x="20" y="286" font-size="12" fill="#0e1b2e">Barra de status: quantidade de itens e seleção</text>
</svg>
```

Na parte central fica a **área de conteúdo**, que lista o que existe no local aberto. Embaixo, a **barra de status** informa o número de itens, quantos estão selecionados e o tamanho da seleção.

Nem toda janela é igual. A **janela de aplicativo** hospeda um programa ou uma pasta e costuma ter os três botões de controle. A **caixa de diálogo** é uma janela menor, aberta para pedir uma decisão ou um dado, como "Salvar como", "Imprimir" ou "Propriedades". Muitas vezes ela precisa ser respondida antes que o usuário volte à janela principal, e em geral não pode ser maximizada. Nela, **Tab** avança entre os campos, **Shift + Tab** volta, **Enter** aciona o botão destacado e **Esc** cancela.

O Explorador não deve ser confundido com o navegador de internet. O primeiro administra o que está armazenado em unidades e na nuvem sincronizada. O segundo acessa páginas da web, embora ambos tenham guias, botões de voltar e barra de endereço.

## Barra de título e guias

A **barra de título** é a faixa superior da janela. Em muitos programas ela mostra o nome do aplicativo ou do documento. No Explorador, abriga as **guias** (abas), cada uma com uma pasta diferente na mesma janela, como em um navegador. Arrastar uma área livre dessa faixa **move** a janela. Dois cliques nela alternam entre maximizada e restaurada.

As guias reduzem o número de janelas abertas. A tabela reúne seus atalhos.

| Atalho | Efeito |
| --- | --- |
| Ctrl + T | abre nova guia |
| Ctrl + W | fecha a guia ativa; se for a única, fecha a janela |
| Ctrl + Tab | vai para a próxima guia |
| Ctrl + Shift + Tab | volta à guia anterior |
| Ctrl + N | abre nova janela |

Por padrão, o Explorador abre na **Página Inicial**. Nas **Opções** (menu Ver mais), o usuário pode trocar o ponto de partida para **Este Computador**. Ali também se escolhe entre abrir itens com **um** ou **dois cliques** e se cada pasta abre na mesma janela ou em outra. Uma guia pode ser arrastada para fora da faixa, formando uma janela própria em versões recentes, e o botão direito sobre ela oferece fechar ou duplicar.

As cores da barra acompanham o modo claro ou escuro escolhido no sistema, e o usuário pode aplicar a cor de destaque às barras de título nas opções de personalização.

### Botões de controle

No canto superior direito há três botões:

- **Minimizar**: recolhe a janela para a barra de tarefas. O programa **continua em execução**.
- **Maximizar**: faz a janela ocupar a tela, mantendo visível a barra de tarefas. Quando já está maximizada, o botão vira **Restaurar**, que devolve o tamanho anterior.
- **Fechar**: encerra a janela. O atalho é **Alt + F4**.

O menu da janela, aberto por **Alt + Barra de espaços** ou pelo botão direito na barra de título, tem os comandos mover, tamanho, minimizar, maximizar e fechar, úteis para quem usa só o teclado. Uma janela que não está maximizada também pode ser **redimensionada** arrastando-se as bordas ou os cantos.

Exemplo: a telefonista Iracema copia fotos para um disco externo. Para liberar a tela, minimiza a janela, e a cópia prossegue.

> [!pegadinha] Minimizar não é fechar
> Minimizar apenas esconde a janela na barra de tarefas. **Fechar** encerra. A questão costuma dizer que o botão Minimizar finaliza o programa, o que é falso.

## Barra de comandos

O Windows 11 substituiu a **faixa de opções** (*ribbon*) do Explorador, com guias como Início, Compartilhar e Exibir, usada no Windows 10, por uma **barra de comandos** compacta. A faixa de opções continua em programas como os do pacote Office. A tabela descreve os comandos principais.

| Comando | Função |
| --- | --- |
| Novo | cria pasta, atalho ou documento no local aberto |
| Recortar, Copiar, Colar | movem ou duplicam pela área de transferência |
| Renomear | altera o nome (tecla F2) |
| Compartilhar | envia o item a pessoas ou aplicativos |
| Excluir | envia o item do disco local à Lixeira |
| Classificar | ordena por nome, data, tipo e outros critérios |
| Exibir | muda o modo de exibição e liga painéis |
| Ver mais (três pontos) | Selecionar tudo, Propriedades, Opções e outros |

Os botões mudam conforme o item selecionado. Uma imagem pode ganhar a opção de girar, e um arquivo compactado, a de extrair.

O botão direito sobre um item abre um **menu de contexto** enxuto. Os comandos mais comuns, como recortar, copiar, renomear, compartilhar e excluir, aparecem como pequenos ícones em uma fileira. Abaixo vêm opções como Abrir, Fixar e Propriedades. O item **Mostrar mais opções** revela o menu clássico, no qual muitos programas acrescentam os próprios comandos. **Shift + F10** abre o menu de contexto pelo teclado.

Exemplo: o almoxarife Genivaldo seleciona uma planilha e quer o comando de um antivírus que não aparece no primeiro menu. Ele escolhe Mostrar mais opções e encontra a verificação do arquivo.

### Modos de exibição

O menu **Exibir** oferece ícones extra grandes, grandes, médios e pequenos, **Lista**, **Detalhes**, **Blocos** e **Conteúdo**. O modo **Detalhes** mostra colunas como nome, data de modificação, tipo e tamanho. Clicar no título de uma coluna ordena a lista por ela, e um segundo clique inverte a ordem. Com **Ctrl** e a roda do mouse, o usuário aumenta ou reduz os ícones. Os atalhos **Ctrl + Shift + 1** a **8** trocam o modo; o 2 corresponde a ícones grandes e o 6, a detalhes.

No submenu **Exibir > Mostrar**, ligam-se o painel de navegação, os painéis de detalhes e de visualização, as **caixas de seleção de item**, as **extensões de nome de arquivo** e os **itens ocultos**.

Cada modo serve a uma necessidade. **Ícones grandes** e extra grandes mostram miniaturas, bons para fotos. **Lista** coloca muitos nomes na tela, sem informações extras. **Blocos** apresenta ícone com nome, tipo e tamanho. **Conteúdo** mostra cada item em uma linha larga, com alguns metadados. Nas colunas do modo Detalhes, o botão direito no cabeçalho permite acrescentar outras, e a divisória entre dois títulos ajusta a largura.

A exibição é lembrada por tipo de pasta. Assim, a pasta de imagens pode abrir com miniaturas, enquanto a de documentos abre em detalhes.

> [!atencao] Classificar, agrupar e exibir
> **Classificar** define a ordem, **Agrupar por** separa a lista em blocos e **Exibir** muda a aparência. Nenhum dos três altera os arquivos.

## Navegação: botões e barra de endereço

À esquerda da barra de endereço ficam quatro botões:

- **Voltar** (Alt + seta para a esquerda ou Backspace): vai ao local visitado **antes**;
- **Avançar** (Alt + seta para a direita): desfaz o retorno;
- **Acima** (Alt + seta para cima): sobe um **nível** na hierarquia, até a pasta que contém a atual;
- **Atualizar** (F5): relê o conteúdo.

A diferença entre Voltar e Acima é muito explorada. Imagine que o escrivão Lauro está em `C:\Ocorrencias` e abre, por um atalho, a pasta `D:\Arquivo\2025\Julho`. **Voltar** o leva a `C:\Ocorrencias`, de onde veio. **Acima** o leva a `D:\Arquivo\2025`, a pasta-mãe.

> [!pegadinha] Voltar segue o histórico
> **Voltar** refaz o caminho percorrido. **Acima** segue a estrutura das pastas. O resultado pode ser diferente.

### Barra de endereço

A **barra de endereço** exibe o caminho do local atual em segmentos clicáveis, a chamada **trilha de navegação** (*breadcrumb*). Clicar em um segmento salta para ele, e a seta entre segmentos lista as pastas vizinhas.

Um clique na área vazia dela, ou os atalhos **Alt + D** e **Ctrl + L**, transforma a trilha em **texto editável**. Dá para digitar ou colar um caminho, como `C:\Windows`, um endereço de rede, como `\\servidor\escalas`, ou o nome de um programa, como `cmd`, que abre na pasta atual. Ao digitar, o sistema sugere complementos. Copiar o texto é útil para informar a alguém onde está um arquivo.

Há ainda atalhos para quem prefere não usar o mouse. **F4** abre a lista da barra de endereço. **Enter** confirma o caminho digitado, e **Esc** desiste e devolve a trilha. Um caminho completo começa pela letra da unidade, seguida de dois-pontos e das pastas separadas por barras invertidas, como em `C:\Users\Public\Documents`. Caminhos de rede começam com duas barras invertidas, o nome do computador e o nome do compartilhamento.

Se o caminho não existir, o sistema avisa que não conseguiu localizá-lo e nada é criado.

## Caixa de pesquisa

No canto superior direito fica a **caixa de pesquisa** do Explorador. Atalhos: **Ctrl + E**, **Ctrl + F** ou **F3**. Ela procura **a partir da pasta aberta**, incluindo as subpastas. Para buscar em uma árvore inteira, abre-se primeiro a pasta de nível mais alto.

Exemplo: dentro de `Plantao` existem as subpastas `Escalas` e `Relatorios`. Buscar "julho" com `Escalas` aberta não encontra um arquivo guardado em `Relatorios`. A mesma busca feita em `Plantao` alcança as duas.

A pesquisa localiza nomes e, nos locais indexados, também **palavras do conteúdo**. O índice é um catálogo preparado pelo sistema para acelerar a resposta. Fora dele, a busca funciona, porém mais devagar. A tabela mostra recursos para refinar.

| Digitação | O que encontra |
| --- | --- |
| `*.pdf` | arquivos com extensão pdf |
| `escala?.docx` | nomes com um caractere no lugar do `?` |
| `ext:.xlsx` | arquivos por extensão |
| `tipo:imagem` | itens de uma categoria |
| `tamanho:>10MB` | arquivos maiores que o limite |
| `datamodificação:ontem` | alterados na data indicada |

O asterisco substitui qualquer sequência de caracteres. O botão de **opções de pesquisa** oferece os filtros sem digitação.

Durante a busca, a área de conteúdo passa a listar os resultados, com a pasta de origem de cada um. A barra de comandos ganha opções para restringir o escopo, por data, tipo ou tamanho, e para abrir o local do arquivo encontrado. Para encerrar, usa-se o X da própria caixa ou o botão Voltar. A busca apenas lista: ela não move nem copia os itens achados.

Exemplo: a documentalista Berenice sabe que o ofício citava a palavra "hidrante", mas esqueceu o nome do arquivo. Com a pasta Documentos aberta, ela digita o termo. Como o local é indexado, o sistema também examina o texto dos documentos.

## Painel de navegação

O **painel de navegação**, à esquerda, é o mapa de acesso rápido aos locais. As setas expandem e recolhem os níveis. A tabela apresenta os itens usuais.

| Item | Conteúdo |
| --- | --- |
| Página Inicial | pastas fixadas, favoritos e arquivos recentes |
| Galeria | fotos reunidas em linha do tempo |
| OneDrive | arquivos sincronizados com a nuvem |
| Pastas fixadas | Área de Trabalho, Downloads, Documentos, Imagens, Músicas, Vídeos |
| Este Computador | unidades de disco, pendrives e dispositivos |
| Rede | computadores e recursos compartilhados |

A Página Inicial ocupou o lugar do antigo **Acesso Rápido**, nome ainda usado para a lista de pastas fixadas. Para incluir uma pasta, usa-se o botão direito > **Fixar no Acesso Rápido**. Para retirá-la, **Desafixar do Acesso Rápido**. Retirar o item da lista **não exclui** a pasta.

Cada pasta padrão tem destino próprio: o navegador salva arquivos baixados em **Downloads**, editores costumam propor **Documentos**, e as capturas de tela salvas vão para uma subpasta de **Imagens**. As **bibliotecas**, que reúnem visualmente pastas de lugares diferentes, podem ser exibidas no painel pelas opções do Explorador. **Ctrl + Shift + E** expande as pastas da árvore.

> [!bizu] Três lugares para achar
> **Navegação** leva a locais, **endereço** mostra o caminho e **pesquisa** acha itens.

**Este Computador** merece destaque. Ele mostra as unidades com uma barra de espaço usado e livre, o que permite perceber que um disco está quase cheio. Pendrives e discos externos aparecem ali ao serem conectados, cada um com uma letra, como D: ou E:. Antes de removê-los, convém usar o comando **Ejetar**. Uma **unidade de rede mapeada** é uma pasta compartilhada que ganha letra própria e aparece no mesmo local.

O painel de navegação pode ser ocultado em Exibir > Mostrar, o que aumenta a área de conteúdo. A navegação continua possível pela barra de endereço e pelos botões. Arrastar um arquivo da área de conteúdo para uma pasta do painel também é uma forma de movê-lo ou copiá-lo.

## Painel de visualização e painel de detalhes

Os dois painéis são opcionais, ficam à direita e aparecem **um de cada vez**: ligar um desliga o outro. São ativados em **Exibir > Mostrar** ou por atalho.

O **painel de visualização** mostra o **conteúdo** do arquivo selecionado sem abrir o programa: a imagem, a primeira página de um PDF, o texto de um documento. A prévia depende do tipo de arquivo e, em alguns formatos, de um programa compatível instalado. Por segurança, o Windows pode bloquear a prévia de arquivos baixados da internet.

O **painel de detalhes** mostra **metadados**, isto é, dados sobre o arquivo: tipo, tamanho, datas de criação e modificação, autor, dimensões de uma foto, duração de um vídeo. Em alguns formatos, permite editar campos como título e marcas. Versões recentes o abrem também por um botão **Detalhes** na barra de comandos.

A tabela compara os dois.

| Aspecto | Visualização | Detalhes |
| --- | --- | --- |
| Mostra | o conteúdo | propriedades e metadados |
| Atalho | Alt + P | Alt + Shift + P |
| Uso típico | reconhecer o documento certo | conferir tamanho, data e autor |

Exemplo: entre cinco fotos de nomes parecidos, a perita Salete tecla **Alt + P** para ver cada imagem. Depois, com **Alt + Shift + P**, confere a data e as dimensões da escolhida.

Para ver todas as propriedades em uma caixa de diálogo, usa-se **Alt + Enter**.

> [!pegadinha] Alt + P e Alt + Shift + P
> **Alt + P** é a prévia do conteúdo. **Alt + Shift + P** são os detalhes. Os dois não ficam abertos ao mesmo tempo.

## Alternância entre janelas

A **janela ativa** é a que recebe a digitação, e fica à frente das outras. Para trocar, o usuário clica nela, clica no ícone da barra de tarefas ou usa o teclado. A tabela diferencia os atalhos.

| Atalho | Como se comporta |
| --- | --- |
| Alt + Tab | miniaturas; solta-se Alt para ativar a escolhida |
| Ctrl + Alt + Tab | miniaturas fixas na tela; setas e Enter |
| Windows + Tab | visão de tarefas, com áreas de trabalho virtuais |
| Alt + Esc | percorre as janelas na ordem de abertura, sem painel |

Em **Configurações > Sistema > Multitarefa**, o usuário define se o Alt + Tab mostra também **guias do navegador Edge** e quantas. A mesma página ativa o recurso de **agitar** a barra de título para minimizar as demais janelas. **Windows + Home** faz o mesmo pelo teclado: minimiza ou restaura todas, exceto a ativa.

No alternador do Windows 11, cada miniatura traz o título e um botão para fechar a janela. Com **Alt** pressionada, **Tab** avança, **Shift + Tab** retrocede e as setas também movem a seleção. Um toque rápido em Alt + Tab leva direto à janela usada antes, e repetir o gesto volta à anterior. Isso permite saltar entre dois documentos sem olhar o painel.

Exemplo: em uma conferência de dados, o furriel Anacleto copia um número da planilha, tecla Alt + Tab, cola no formulário e tecla Alt + Tab de novo para retornar.

## Encaixe de janelas

**Encaixar** (*Snap*) é posicionar janelas em partes da tela, sem ajustar o tamanho manualmente. Há três recursos com nomes parecidos.

- **Layouts de encaixe** (*Snap Layouts*): os modelos de divisão que aparecem ao pousar o ponteiro no botão Maximizar, ao teclar **Windows + Z** ou ao arrastar a janela ao topo da tela. Há arranjos com duas, três ou quatro regiões, conforme o tamanho do monitor.
- **Assistente de encaixe** (*Snap Assist*): depois que uma janela é encaixada, mostra as demais em miniatura para ocupar o espaço que sobrou.
- **Grupos de encaixe** (*Snap Groups*): o conjunto montado é lembrado e pode ser restaurado de uma vez pela barra de tarefas ou pelo Alt + Tab.

O esquema resume a sequência.

```mermaid Sequência do encaixe de janelas
flowchart LR
  A[Escolhe um layout] --> B[Assistente sugere janelas] --> C[Regiões ocupadas] --> D[Grupo lembrado]
```

Arrastar uma janela até a **borda lateral** a faz ocupar metade da tela; até um **canto**, um quarto. A tabela traz os atalhos de posição.

| Atalho | Efeito |
| --- | --- |
| Windows + seta para a esquerda ou direita | encaixa na metade correspondente |
| Windows + seta para cima | maximiza ou ajusta para cima |
| Windows + seta para baixo | restaura ou minimiza |
| Windows + Shift + seta para cima | estica a janela na altura da tela |
| Windows + Shift + seta lateral | leva a janela a outro monitor |

Exemplo: a redatora Nair compara dois relatórios. Ela encaixa o primeiro com Windows + seta para a esquerda e escolhe o segundo na sugestão do assistente.

O encaixe também funciona pelo arraste: puxar a janela maximizada pela barra de título a devolve ao tamanho anterior, e soltá-la na borda a encaixa. Quando duas janelas estão lado a lado, arrastar a divisória entre elas redimensiona as duas. Em **Configurações > Sistema > Multitarefa**, a opção de ajustar janelas pode ser desligada por inteiro ou em partes, como as sugestões do assistente.

> [!pegadinha] Layout ou assistente
> O **layout** é o modelo de divisão que o usuário escolhe. O **assistente** é a sugestão de janelas para o espaço vago.

## Mapa da seção

A tabela retoma as partes e os comandos.

| Parte ou ação | Função | Atalho |
| --- | --- | --- |
| Explorador | gerenciar arquivos | Windows + E |
| Guia nova | várias pastas na mesma janela | Ctrl + T |
| Barra de endereço | caminho editável | Alt + D |
| Pesquisa | busca na pasta e subpastas | Ctrl + E |
| Visualização | prévia do conteúdo | Alt + P |
| Detalhes | metadados | Alt + Shift + P |
| Layouts de encaixe | dividir a tela | Windows + Z |
| Fechar janela | encerrar | Alt + F4 |

### Para fixar
- Minimizar mantém o programa em execução, e Fechar encerra a janela.
- No Windows 11, o Explorador usa uma barra de comandos compacta e permite várias guias, abertas por Ctrl + T.
- O botão Voltar segue o histórico de navegação, e o botão Acima sobe um nível na hierarquia.
- Alt + D e Ctrl + L selecionam a barra de endereço para digitar um caminho.
- A pesquisa do Explorador procura na pasta aberta e em suas subpastas.
- Alt + P mostra o painel de visualização, e Alt + Shift + P, o de detalhes, um de cada vez.
- Ctrl + Alt + Tab mantém o alternador na tela, e Alt + Esc troca de janela sem exibi-lo.
- Windows + Z abre os layouts de encaixe, e o assistente de encaixe sugere janelas para o espaço livre.
