---
id: "informatica/windows-arquivos-pastas"
titulo: "Windows 11: gerenciamento de arquivos e pastas"
objetivo: "Nomear, organizar, selecionar, copiar, mover, excluir, recuperar e localizar arquivos e pastas no Windows 11."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "116-137"}]
edital: ["geral:5.1", "geral:6.2", "geral:6.5", "pcpe:1.2", "pcpe:1.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24", "Naming Files, Paths, and Namespaces — https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file — consultado em 2026-11-24"]
notas: "Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta. O material-base lista COM como nome reservado no lugar de CON (corrigido pela documentação Win32). Arraste de executáveis e ícones do OneDrive não conferidos."
---

Gerenciar **arquivos** e **pastas** é criar, nomear, organizar, copiar, mover, excluir e encontrar o que está armazenado. No Windows 11, a ferramenta central é o **Explorador de Arquivos** (**Windows + E**), chamado Windows Explorer em versões antigas. É um dos temas práticos mais cobrados: as questões descrevem uma sequência de ações e perguntam onde o item foi parar.

> [!objetivos]
> - Diferenciar arquivo, extensão, pasta, unidade e caminho.
> - Aplicar as regras de nomes e criar, renomear e compactar itens.
> - Selecionar, copiar e mover com mouse e teclado, inclusive entre unidades.
> - Prever o efeito das exclusões e usar a Lixeira.
> - Localizar itens com a pesquisa, curingas e filtros.

## Arquivos

**Arquivo** é um conjunto de dados gravado com um nome: um texto, uma foto, uma música, um programa. O nome costuma ter duas partes separadas por ponto, como em `escala.docx`. O que vem depois do último ponto é a **extensão**, que indica o formato e ajuda o Windows a escolher o programa que o abre.

| Extensão | Tipo de conteúdo |
| --- | --- |
| .txt | texto simples |
| .docx / .odt | documento de texto |
| .xlsx / .ods | planilha |
| .pdf | documento portátil |
| .jpg / .png | imagem |
| .mp3 / .mp4 | áudio / vídeo |
| .exe / .msi | programa / instalador |
| .zip | arquivo compactado |
| .lnk | atalho |

A extensão não é obrigatória. Sem ela, ou quando nenhum programa está associado, o sistema mostra um ícone genérico e pergunta com o que abrir. Alterar a extensão ao renomear **não converte** o arquivo: apenas muda a indicação. O Windows avisa que o item pode ficar inutilizável.

Por padrão, o Explorador **oculta as extensões** de tipos conhecidos. Para vê-las, marca-se **Exibir > Mostrar > Extensões de nome de arquivo**. Isso ajuda a perceber golpes como um arquivo chamado `boleto.pdf.exe`, que parece documento e é programa.

> [!pegadinha] Renomear não converte
> Trocar `relatorio.docx` por `relatorio.pdf` não gera um PDF. Para converter, é preciso salvar ou exportar no novo formato.

Um arquivo ocupa espaço no disco em unidades próprias: o **byte** e seus múltiplos, como KB, MB e GB. Nas propriedades aparecem o **tamanho** do conteúdo e o **tamanho em disco**, que pode diferir um pouco porque o armazenamento é dividido em blocos. Há também as datas de criação, modificação e último acesso. Copiar um arquivo cria um novo item no destino, e editar a cópia não altera o original.

Para escolher o programa, o botão direito oferece **Abrir com**. A escolha pode valer uma única vez ou sempre. Programas **executáveis**, como os de extensão .exe, não são abertos por outro aplicativo: eles mesmos são executados. Por isso, anexos executáveis de origem desconhecida representam risco.

### Propriedades e atributos

**Alt + Enter**, ou o botão direito > **Propriedades**, mostra tipo, local, tamanho, datas e **atributos**. O atributo **Somente leitura** pede cuidado antes de alterar o arquivo; o **Oculto** esconde o item na exibição normal. Itens ocultos reaparecem com **Exibir > Mostrar > Itens ocultos**. Ocultar não protege com senha.

## Pastas, unidades e caminhos

**Pasta**, ou **diretório**, é o recipiente que organiza arquivos e outras pastas (**subpastas**). Os dois nomes são equivalentes: "diretório" vem do MS-DOS, sistema de comandos em texto, e "pasta" é o termo da interface gráfica. A organização é **hierárquica**, em forma de árvore. No topo fica a **raiz** da unidade, como `C:\`.

O esquema mostra uma árvore.

```mermaid Árvore de pastas de uma unidade
flowchart TD
  R[C:] --> U[Users]
  R --> W[Windows]
  R --> P[Program Files]
  U --> M[Marina]
  M --> D[Documentos]
  M --> B[Downloads]
  D --> F[ficha.docx]
```

Pasta não é arquivo: ela não tem conteúdo próprio além dos itens que reúne. Excluir ou mover uma pasta leva junto **tudo** o que está dentro dela, incluindo subpastas. Uma pasta pode ficar vazia, e duas subpastas de mesmo nome podem existir em locais diferentes, porque o caminho as distingue. Não é possível mover uma pasta para dentro dela mesma.

### Unidades

Cada dispositivo ou partição acessível recebe uma **letra**. As letras **A:** e **B:** eram reservadas a disquetes. **C:** costuma identificar a unidade do sistema. Pendrives, discos externos e unidades de rede recebem as letras seguintes, que podem ser alteradas no Gerenciamento de Disco. O nome mostrado ao lado, como "Dados", é apenas um **rótulo** e não faz parte do caminho.

### Caminhos

O **caminho** (*path*) é o endereço do item: unidade, pastas e nome, separados por **barra invertida**:

    C:\Users\Marina\Documentos\ficha.docx

Esse é um caminho **absoluto**, que parte da raiz. O **relativo** parte do local atual: estando em `Marina`, basta `Documentos\ficha.docx`. Um item na rede tem a forma `\\servidor\pasta\arquivo`.

Cada conta tem pastas padrão em `C:\Users\nome`, como Área de Trabalho, Documentos, Downloads, Imagens, Músicas e Vídeos. Já `C:\Windows` e `C:\Program Files` guardam o sistema e os programas, e não devem ser alteradas sem conhecimento. Em volumes com o sistema de arquivos **NTFS**, as permissões controlam quem lê, altera ou exclui.

### Sistemas de arquivos

O **sistema de arquivos** é o método usado para gravar e localizar dados numa unidade. O Windows instala-se em **NTFS**, que oferece permissões, criptografia e arquivos grandes. O **FAT32**, comum em pendrives antigos, é compatível com muitos aparelhos, mas não aceita um arquivo de **4 GB** ou mais. O **exFAT** supera esse limite e serve bem a mídias removíveis.

Exemplo: um vídeo de 6 GB não é copiado para um pendrive em FAT32, mesmo com 32 GB livres. O problema é o limite por arquivo, não o espaço.

## Regras para nomes

Nove caracteres são **proibidos** em nomes de arquivos e pastas.

| Caractere | Nome |
| --- | --- |
| `\` e `/` | barra invertida e barra |
| `:` | dois-pontos |
| `*` | asterisco |
| `?` | interrogação |
| `"` | aspas duplas |
| `<` e `>` | menor e maior que |
| barra vertical (*pipe*) | separa comandos no *Prompt* |

Eles têm função própria: a barra invertida separa pastas, os dois-pontos indicam a unidade, o asterisco e a interrogação são curingas de busca. Podem ser usados letras, números, espaços, acentos, hífen, sublinhado, parênteses, `@`, `#`, `&` e ponto.

> [!bizu] Os nove proibidos
> Lembre-se de três grupos: **barras** (`\ / |`), **busca** (`* ?`) e **sinais** (`: " < >`).

Outras regras:

- cada nome pode ter até **255 caracteres**;
- o caminho completo era limitado a cerca de **260 caracteres**; o Windows 10 e o 11 permitem ultrapassar isso com a opção de caminhos longos ativada em política ou no Registro;
- maiúsculas e minúsculas **não distinguem** nomes: `Plano.txt` e `plano.txt` não convivem na mesma pasta, em condições normais;
- um arquivo e outro com o mesmo nome e **extensão diferente** podem conviver;
- são **reservados**, mesmo com extensão, os nomes de dispositivos **CON, PRN, AUX, NUL**, **COM1** a **COM9** e **LPT1** a **LPT9**;
- nomes não devem terminar em ponto ou espaço.

Exemplo: o escrivão Josué tenta salvar `Ofício 12/2026`. O Windows recusa por causa da barra. `Ofício 12-2026` é aceito.

## Explorador de Arquivos e modos de exibição

O Explorador percorre unidades, pastas locais e de rede e o **OneDrive**, nuvem da Microsoft. O recurso **Arquivos sob Demanda** mantém itens apenas on-line até que sejam abertos, economizando disco. Um ícone indica a situação.

| Situação | Significado |
| --- | --- |
| Nuvem | disponível somente on-line |
| Círculo verde com marca clara | baixado e disponível no aparelho |
| Círculo verde cheio | mantido sempre no dispositivo |
| Setas circulares | sincronizando |

São **oito modos de exibição**: ícones extra grandes, grandes, médios e pequenos, **Lista**, **Detalhes**, **Blocos** e **Conteúdo**. Os quatro primeiros variam o tamanho. **Lista** dispõe nomes em colunas; **Detalhes** mostra colunas como data, tipo e tamanho, ordenáveis por um clique no título; **Blocos** traz ícone com informações ao lado; **Conteúdo** dedica uma linha a cada item, com metadados.

A forma de exibição não muda os arquivos, apenas o modo de vê-los. Para ordenar, usa-se **Classificar**; para separar em blocos por tipo ou data, **Agrupar por**. A exibição de extensões e de itens ocultos vale para o Explorador do usuário atual e pode ser desfeita a qualquer momento nos mesmos menus.

Nas **Opções** do Explorador escolhe-se se os itens abrem com um ou dois cliques e se cada pasta abre na mesma janela. O painel de navegação à esquerda permite saltar entre a Página Inicial, as pastas fixadas, Este Computador e a Rede. Várias guias na mesma janela, abertas com **Ctrl + T**, facilitam copiar de um local para outro.

## Seleção de itens

Antes de agir, é preciso **selecionar**. A tabela resume as técnicas.

| Técnica | Resultado |
| --- | --- |
| Um clique | seleciona um item |
| Arrastar um retângulo | seleciona os itens dentro dele |
| Clique, depois **Shift** + clique | seleciona o **intervalo** entre os dois |
| **Ctrl** + clique | acrescenta ou retira itens **alternados** |
| Shift + setas | estende a seleção pelo teclado |
| Ctrl + A | seleciona tudo na pasta |
| Caixas de seleção de item | marcação com o mouse, ativada em Exibir > Mostrar |

Para o teclado selecionar itens não vizinhos, usa-se **Ctrl** com as setas para se deslocar e **Barra de espaços** para marcar. Um clique em área vazia desfaz a seleção.

Exemplo: a conferente Tarsila precisa dos arquivos 1 a 20 e do 35. Ela clica no primeiro, faz Shift + clique no vigésimo e Ctrl + clique no 35.

A barra de status, no rodapé, confirma quantos itens foram selecionados e, para arquivos, o tamanho somado. Vale conferir antes de excluir em lote. As ações de copiar, mover, excluir e compactar valem para toda a seleção de uma vez.

## Criar, renomear e compactar

Para **criar**, usa-se o botão **Novo** do Explorador ou o botão direito em área vazia > **Novo**. A lista depende dos programas instalados. Uma pasta nova recebe o nome sugerido "Nova pasta"; o atalho é **Ctrl + Shift + N**.

Para **renomear**:

1. selecione o item;
2. tecle **F2**, use o botão Renomear, o menu de contexto, ou clique de novo no nome após uma pausa;
3. digite e confirme com **Enter** (**Esc** cancela).

Com vários itens selecionados, F2 renomeia todos com o mesmo nome base e números entre parênteses, como `foto (1)` e `foto (2)`. Um arquivo **aberto** em um programa pode não aceitar a alteração.

### Compactar

**Compactar** é reunir um ou mais itens em um arquivo, em geral menor. O Windows tem suporte nativo ao formato **ZIP**: botão direito > **Compactar em** (ou, no menu clássico, **Enviar para > Pasta compactada**). Para recuperar o conteúdo, usa-se **Extrair tudo**. Versões recentes também criam outros formatos, como 7z e TAR. Fotos e vídeos já comprimidos diminuem pouco.

O comando **Enviar para**, em Mostrar mais opções, também remete cópias a um pendrive, a Documentos ou cria um atalho na área de trabalho.

## Copiar e mover

**Copiar** cria um duplicado e mantém o original. **Mover** tira do lugar de origem e coloca no destino. As formas equivalentes estão na tabela.

| Operação | Teclado | Outros caminhos |
| --- | --- | --- |
| Copiar | Ctrl + C e Ctrl + V | botões ou menu: Copiar e Colar |
| Mover | Ctrl + X e Ctrl + V | botões ou menu: Recortar e Colar |
| Desfazer | Ctrl + Z | reverte a última operação reversível |

Um item **recortado** só sai da origem quando é colado. Antes disso ele aparece esmaecido, e **Esc** cancela. Colar de novo uma cópia na mesma pasta gera um item com "Cópia" no nome. Se já existir um arquivo de mesmo nome no destino, o Windows pergunta se deve substituir, ignorar ou manter os dois.

### Arrastar e soltar

O resultado do arraste **sem tecla** depende das unidades. A tabela é uma das mais cobradas.

| Arraste | Na mesma unidade | Entre unidades diferentes |
| --- | --- | --- |
| Sem tecla | **move** | **copia** |
| Com Ctrl | copia | copia |
| Com Shift | move | move |
| Com Alt | cria atalho | cria atalho |

A lógica é preservar dados: levar um arquivo do disco para o pendrive costuma significar fazer uma cópia. Arrastar com o **botão direito** abre um menu para escolher entre copiar, mover e criar atalho.

Exemplo: Tarsila arrasta `plano.docx` de `C:\Trabalho` para `C:\Arquivo`: o arquivo é movido. Depois o arrasta de `C:\Arquivo` para `E:\Backup`: agora há duas cópias.

> [!pegadinha] Mesma unidade ou outra
> Verifique as **letras** do caminho antes de responder. Pastas diferentes dentro de C: são a mesma unidade. Programas executáveis podem ter comportamento próprio, criando atalho.

### Área de transferência

Copiar e recortar usam a **área de transferência**, memória temporária. Com o **histórico** ativado (**Windows + V**), o Windows guarda até **25 itens**, permite fixar alguns e sincronizar entre aparelhos da mesma conta. Sem fixação, o histórico é apagado ao reiniciar. O pacote Office tem uma área própria, restrita a ele, com até **24 itens**.

Quando a cópia ou a movimentação é grande, o Windows exibe uma janela de progresso, com a opção de **pausar** ou **cancelar**. Se faltar espaço no destino, a operação não se completa e o sistema avisa. Um arquivo em uso por um programa pode não permitir a movimentação até ser fechado.

> [!resolvido] Onde ficaram as cópias
> A pasta `D:\Obras` contém `laudo.pdf`. O usuário copia o arquivo com Ctrl + C e cola em `D:\Envio`. Depois arrasta, sem tecla, o `laudo.pdf` de `D:\Envio` para `D:\Obras5`. Há quantas cópias e onde?
> Passo 1: a colagem cria a segunda cópia, em Envio. Passo 2: o arraste ocorre dentro da unidade D:, portanto **move**. Resposta: **duas** cópias, em `D:\Obras` e em `D:\Obras5`; Envio fica sem o arquivo.

## Excluir e a Lixeira

A **Lixeira** guarda temporariamente o que foi excluído de unidades locais, para possível **restauração**. A tabela mostra o destino conforme a ação.

| Ação | Destino |
| --- | --- |
| Delete ou Ctrl + D em disco local | Lixeira |
| Botão Excluir ou arrastar até a Lixeira | Lixeira |
| **Shift + Delete** | exclusão permanente, com confirmação |
| Shift ao arrastar até a Lixeira | exclusão permanente |
| Excluir em **pendrive** ou **unidade de rede** | exclusão permanente, em regra |
| Item maior que o espaço da Lixeira | oferecida a exclusão permanente |

Sobre a Lixeira:

- enquanto o item está lá, o **espaço não é liberado**;
- cada unidade local tem a própria área, com **tamanho máximo** ajustável nas propriedades;
- cheio o limite, os itens **mais antigos** são apagados;
- **Restaurar** devolve o item ao **local de origem**, recriando a pasta se preciso;
- **Esvaziar** remove tudo e libera o espaço;
- nas propriedades, dá para excluir sem passar por ela e pedir confirmação.

Um item dentro da Lixeira não é aberto diretamente: precisa ser restaurado. Unidades externas fixas, como alguns discos USB, podem ter Lixeira própria, enquanto mídias removíveis comuns não têm.

O **Ctrl + Z** não recupera o que foi apagado em definitivo. Ele atua sobre a última ação reversível, que pode ser outra, mais antiga.

> [!pegadinha] Shift + Delete
> A exclusão com **Shift** não passa pela Lixeira. Ctrl + Z não a desfaz. Recuperar exige cópia de segurança ou programas especializados, sem garantia.

Quando o conteúdo é sincronizado pelo **OneDrive**, há proteções adicionais. A exclusão de um item sincronizado se repete na nuvem, onde ele vai para a lixeira do serviço por um prazo. O OneDrive também guarda **versões anteriores**, o que permite voltar um documento ao estado de antes de uma alteração errada. Já o **Histórico de Arquivos**, configurado no Painel de Controle, copia periodicamente os arquivos pessoais para uma unidade externa ou de rede e permite restaurar versões. Sem cópia desse tipo, o que foi apagado em definitivo pode não ter volta.

## Localizar arquivos e pastas

A **caixa de pesquisa** do Explorador (**F3**, **Ctrl + F** ou **Ctrl + E**) procura na pasta aberta e nas subpastas. Para varrer o computador, abre-se **Este Computador** antes de digitar. Nos locais **indexados**, a busca é rápida e alcança o conteúdo de muitos documentos. A pesquisa do Explorador trabalha com os termos digitados e não aceita expressões regulares.

Os **curingas** substituem caracteres desconhecidos.

| Curinga | Substitui | Exemplo | Encontra | Não encontra |
| --- | --- | --- | --- | --- |
| `*` | qualquer quantidade, até nenhuma | `ata*.docx` | ata.docx, ata_maio.docx | pauta.pdf |
| `?` | um caractere | `sala?.txt` | sala1.txt, salaB.txt | sala10.txt |

Filtros e operadores refinam a busca.

| Expressão | Função |
| --- | --- |
| `tipo:imagem` ou `kind:picture` | categoria de arquivo |
| `ext:.pdf` | extensão |
| `datamodificação:esta semana` | período de alteração |
| `tamanho:>10MB` | tamanho |
| `"plano anual"` | expressão exata |
| `ata OR pauta` | um termo ou outro |
| `ata AND maio` | ambos os termos |
| `ata NOT rascunho` | exclui um termo |

Os operadores lógicos são escritos em **maiúsculas**. Os nomes dos filtros variam com o idioma do sistema.

Exemplo: para achar planilhas grandes de uma seção, abre-se a pasta dela e digita-se `ext:.xlsx tamanho:>5MB`.

> [!atencao] Onde a busca começa
> A busca só olha a pasta aberta e o que está **abaixo** dela. Um arquivo em pasta irmã ou superior fica de fora.

Os resultados mostram o caminho de cada item. Pelo botão direito, **Abrir local do arquivo** leva à pasta onde ele está guardado. A pesquisa pode ser salva para repetição posterior, e o X da caixa a encerra.

Os locais indexados são definidos nas configurações de pesquisa do Windows. Incluir muitas pastas torna a busca mais completa, mas exige mais trabalho do sistema na montagem do índice. A busca do menu Iniciar também encontra arquivos, porém a do Explorador permite delimitar a pasta de partida.

## Linha de comando

As mesmas tarefas podem ser feitas por texto no **Prompt de Comando**, aberto com **Windows + R** e `cmd`. A correspondência básica é esta.

| Comando | Ação |
| --- | --- |
| `cd` | muda de pasta |
| `dir` | lista o conteúdo |
| `md` ou `mkdir` | cria pasta |
| `rd` ou `rmdir` | remove pasta vazia; com `/s`, também o conteúdo |
| `copy`, `xcopy` | copiam arquivos; o segundo leva subpastas |
| `move` | move |
| `ren` | renomeia |
| `del` ou `erase` | exclui arquivos |
| `tree` | mostra a árvore |

Arquivos apagados com `del` **não vão para a Lixeira**.

Os comandos aceitam o caminho como argumento e entendem os curingas: `del *.tmp` apaga, na pasta atual, todos os arquivos com essa extensão. Caminhos com espaços precisam ir entre aspas, como em `cd "C:\Program Files"`. Para ver as opções de um comando, digita-se o nome seguido de `/?`. O antigo `deltree`, do MS-DOS, não existe no Windows atual; usa-se `rd /s`.

## Mapa da seção

A tabela reúne as regras decisivas.

| Situação | Regra |
| --- | --- |
| Nome inválido | nove caracteres: barras, curingas e sinais |
| Arraste na mesma unidade | move |
| Arraste entre unidades | copia |
| Ctrl, Shift, Alt | copiar, mover, atalho |
| Shift + Delete | sem Lixeira |
| Pendrive e rede | exclusão permanente |
| Renomear | F2 |
| Nova pasta | Ctrl + Shift + N |
| Curingas | `*` vários, `?` um |

### Para fixar
- A extensão indica o formato do arquivo, e trocá-la não converte o conteúdo.
- São proibidos em nomes os caracteres \ / : * ? " < > e a barra vertical.
- Sem tecla, arrastar move dentro da mesma unidade e copia entre unidades diferentes.
- Ao arrastar, Ctrl copia, Shift move e Alt cria atalho.
- Shift + clique seleciona um intervalo, e Ctrl + clique seleciona itens alternados.
- Shift + Delete exclui sem passar pela Lixeira, e Ctrl + Z não desfaz essa exclusão.
- Exclusões em pendrive e em unidade de rede são, em regra, permanentes.
- Na pesquisa, o asterisco representa vários caracteres e a interrogação, um só.
