---
id: "informatica/windows-utilitarios"
titulo: "Windows 11: aplicativos utilitários, OneDrive e Edge"
objetivo: "Reconhecer os utilitários do Windows 11, o armazenamento no OneDrive e os recursos do navegador Microsoft Edge."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "155-169"}]
edital: ["geral:6.3", "geral:2.4", "geral:2.2", "pcpe:1.3", "pcpe:3.1", "pcpe:3.3", "pcpe:3.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Deprecated features in the Windows client — https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features — consultado em 2026-11-24", "Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24"]
notas: "Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta. WordPad (removido na 24H2) e Paint 3D (retirado da loja em 11/2024) aparecem no material-base como atuais. Cobertura 0,56: os termos ausentes são adjetivos e produtos fora do escopo."
---

**Utilitários** são os programas que acompanham o Windows para tarefas comuns: escrever um texto simples, editar uma imagem, calcular, capturar a tela, guardar arquivos na nuvem e navegar. Diferem das ferramentas administrativas, que ajustam o próprio sistema e costumam pedir permissões elevadas. As provas pedem o programa certo para cada tarefa.

> [!objetivos]
> - Diferenciar Bloco de Notas, WordPad e Paint.
> - Usar a Calculadora e a Ferramenta de Captura.
> - Explicar o armazenamento e a sincronização no OneDrive.
> - Reconhecer os recursos do navegador Microsoft Edge e as formas de pesquisar na web.

Todos podem ser abertos pela pesquisa do menu Iniciar ou fixados na barra de tarefas. Vários têm também um nome de comando para a caixa **Executar** (**Windows + R**), como `notepad` para o Bloco de Notas, `mspaint` para o Paint e `calc` para a Calculadora. Além deles, o Windows inclui aplicativos como **Fotos**, **Relógio** (com alarmes e sessões de foco) e um reprodutor de mídia para áudio e vídeo.

## Bloco de Notas

O **Bloco de Notas** é um editor de **texto simples**, que grava por padrão arquivos **.txt**. Texto simples tem só caracteres, sem informação de aparência. Por isso é usado para anotações rápidas, para abrir arquivos de configuração e de registro (.ini, .cfg, .log), para editar *scripts* e para **retirar a formatação** de um texto copiado de outro lugar.

No Windows 11, ele ganhou visual novo, modo escuro, **várias guias** na mesma janela, desfazer em vários níveis e verificação ortográfica. Versões recentes (a partir de 2025) acrescentaram formatação leve baseada em *Markdown*: **negrito**, itálico, *links*, listas e títulos, que podem ser desligados nas configurações do aplicativo. Mesmo assim, ele não tem fontes variadas por trecho nem imagens e segue bem mais simples que um processador de texto. Atalhos úteis: **Ctrl + S** (salvar), **Ctrl + F** (localizar) e **Ctrl + H** (substituir).

> [!atencao] Regra anterior
> Até 2025, o Bloco de Notas não aplicava negrito nem itálico: era só texto simples. Questões mais antigas o descrevem como editor sem nenhuma formatação.

Mudar a fonte no Bloco de Notas altera apenas a **exibição** de todo o texto: o arquivo .txt não guarda essa escolha.

Exemplo: a recepcionista Odete cola um trecho cheio de cores de uma página no Bloco de Notas, copia de novo e leva para o relatório sem estilos estranhos.

## WordPad

O **WordPad** foi o editor intermediário do Windows, presente desde o Windows 95. Permitia **formatar** texto, escolhendo fonte, tamanho, cor, alinhamento e listas, e inserir imagens. Trabalhava com **.rtf** (*Rich Text Format*), além de .docx, .odt e .txt. Não tinha corretor gramatical nem recursos avançados de um processador como o Word.

A Microsoft o declarou obsoleto em 2023 e o **removeu a partir do Windows 11, versão 24H2**. Em computadores com versões anteriores, ainda aparece. Questões antigas o apresentam como utilitário do sistema.

| Programa | Formatação | Extensão típica | Situação no Windows 11 |
| --- | --- | --- | --- |
| Bloco de Notas | texto simples | .txt | incluído |
| WordPad | básica | .rtf | removido na versão 24H2 |
| Microsoft Word | completa | .docx | vendido à parte (Microsoft 365 ou Office) |

> [!pegadinha] Word não é utilitário do Windows
> Word, Excel e Outlook são do pacote de escritório e **não vêm** como parte do sistema operacional.

## Paint

O **Paint** é o editor de **imagens** simples, para desenhar e fazer ajustes. Tem lápis, pincéis, balde de preenchimento, borracha, formas geométricas, texto, seleção, **cortar**, **redimensionar** e **girar**. Salva em formatos como **PNG, JPEG, BMP, GIF e TIFF**. A versão atual trouxe modo escuro, **camadas** e remoção de fundo.

| Formato | Característica |
| --- | --- |
| PNG | compressão sem perdas, admite transparência |
| JPEG | compressão com perdas, bom para fotografias |
| BMP | em geral sem compressão, arquivos grandes |
| GIF | até 256 cores, admite animação |

O **Paint 3D**, lançado no Windows 10, permitia criar desenhos e modelos em três dimensões. A Microsoft o descontinuou em 2024, retirando-o da loja em novembro daquele ano. Quem já o tinha instalado em versões anteriores pode encontrá-lo.

Exemplo: o sentinela Valdir precisa circular um item em uma imagem da tela. Ele a cola no Paint com Ctrl + V, desenha a marca e salva em PNG.

Uma diferença ajuda a escolher: o Paint trabalha com **pixels**, os pontos que formam a imagem. Ampliar muito uma figura pequena a deixa serrilhada. Para textos, ele insere caixas que, depois de aplicadas, passam a fazer parte da imagem e não podem mais ser editadas como texto.

## Calculadora

A **Calculadora** vai além das quatro operações. A tabela descreve os modos.

| Modo | Uso |
| --- | --- |
| Padrão | contas do dia a dia |
| Científica | potências, raízes, logaritmos, trigonometria |
| Programador | bases binária, octal, decimal e hexadecimal e operações lógicas |
| Gráfica | traçar e analisar funções |
| Cálculo de data | diferença entre datas, somar ou subtrair dias |
| Conversores | moeda, comprimento, peso, temperatura, energia, velocidade e outros |

Há **histórico** das contas e memória, e o teclado numérico funciona. A conversão de moedas busca taxas atualizadas pela internet.

Exemplo: para saber quantos dias separam duas datas de plantão, usa-se o **cálculo de data**. Para ver o número 255 em hexadecimal (FF), o modo **Programador**.

## Ferramenta de Captura

A **Ferramenta de Captura** (*Snipping Tool*) fotografa a tela. Ela reúne os recursos do antigo aplicativo de mesmo nome e do Captura e Esboço. O atalho **Windows + Shift + S** abre a seleção, com os modos **retângulo, janela, tela inteira** e **forma livre**. O recorte vai para a **área de transferência**, e uma notificação permite abrir o editor para anotar e salvar. O aplicativo oferece **atraso** de alguns segundos, útil para capturar menus abertos, e **gravação de vídeo** de uma região.

A tabela compara os atalhos de captura.

| Atalho | Resultado |
| --- | --- |
| Print Screen | copia a tela ou abre a seleção, conforme a configuração |
| Alt + Print Screen | copia somente a **janela ativa** |
| Windows + Print Screen | captura a tela inteira e **salva em arquivo**, na pasta Capturas de tela dentro de Imagens |
| Windows + Shift + S | escolhe a região a capturar |

> [!bizu] Copiar ou gravar
> Com **Windows** junto do Print Screen, a imagem vira **arquivo**. Com **Alt**, copia só a **janela**.

Exemplo: um fiscal precisa mostrar um erro de um programa. Ele tecla Windows + Shift + S, seleciona a mensagem, anota uma seta no editor e cola a imagem no chamado de suporte.

## OneDrive

O **OneDrive** é o serviço de **armazenamento em nuvem** da Microsoft. Nuvem significa que os dados ficam em servidores acessados pela internet. Integrado ao Windows 11, aparece como uma pasta no Explorador de Arquivos, ligada a uma conta Microsoft.

A **sincronização** mantém iguais a pasta local e a nuvem: o que se cria, altera ou exclui em um lado se reflete no outro. Assim, os arquivos podem ser abertos em outro computador, no celular ou no navegador.

```mermaid Sincronização de arquivos com o OneDrive
flowchart LR
  A[Computador] <--> N[OneDrive na nuvem]
  N <--> C[Celular]
  N <--> W[Navegador]
```

Recursos principais:

- **Arquivos sob Demanda**: mostra todos os itens, baixando cada um só quando aberto, o que poupa disco;
- **sempre manter neste dispositivo** e **liberar espaço**: escolha de quais ficam disponíveis sem internet;
- **backup de pastas** como Área de Trabalho, Documentos e Imagens;
- **histórico de versões** e **lixeira** do serviço, para voltar atrás dentro dos prazos;
- **compartilhamento** por *link*, com permissão de **visualizar** ou **editar**; algumas opções, como senha e validade, dependem de plano pago;
- **coautoria** em documentos do Microsoft 365.

O plano gratuito oferece **5 GB**; assinaturas ampliam o espaço, como os planos do Microsoft 365 com 1 TB ou mais por usuário.

Exemplo: a secretária Marli salva a ata na pasta do OneDrive. Em casa, sem pendrive, abre o mesmo documento pelo navegador. Se o apagar na máquina, ele sai também da nuvem, indo para a lixeira do serviço.

> [!pegadinha] Nuvem não é pendrive
> O OneDrive guarda e **sincroniza** pela internet. Excluir um item sincronizado repercute nos outros aparelhos. Ele não acelera a conexão nem configura roteador.

No Explorador de Arquivos, ícones ao lado do nome indicam se o item está só na nuvem, disponível no aparelho ou em sincronização. A sincronização precisa de internet para atualizar, mas os arquivos baixados podem ser editados sem conexão, e as mudanças são enviadas quando ela volta. É possível pausar a sincronização temporariamente e escolher quais pastas aparecem no computador. A guarda em nuvem ajuda contra defeito ou perda do equipamento, porém não substitui uma cópia independente, porque uma alteração indesejada também se propaga.

## Microsoft Edge

O **Edge** é o **navegador** padrão do Windows 11, sucessor do Internet Explorer. Navegador é o programa que acessa e exibe páginas da web. A versão atual usa o motor **Chromium**, o mesmo do Google Chrome, e aceita muitas extensões da loja daquele navegador, além das próprias. O usuário pode escolher outro como padrão.

| Recurso | Para que serve |
| --- | --- |
| Favoritos | guardar endereços |
| Sincronização | levar favoritos, histórico e senhas entre aparelhos com a mesma conta |
| Guias e grupos de guias | organizar várias páginas |
| Leitura avançada e em voz alta | ler sem distrações ou ouvir a página |
| Tradução | converter o idioma da página |
| Leitor de PDF | abrir e anotar documentos |
| SmartScreen | alertar sobre sites e downloads perigosos |
| Prevenção contra rastreamento | limitar rastreadores |
| Copilot | assistente de IA integrado |
| InPrivate | navegar sem guardar o histórico local |
| Modo Internet Explorer | abrir, dentro do Edge, sites antigos que só funcionam no Internet Explorer, já aposentado |

A janela **InPrivate** não salva histórico, cookies e dados de formulários depois de fechada, mas **não torna o usuário anônimo**: o provedor, a organização e os sites ainda podem ver a atividade. Arquivos baixados permanecem no computador.

A tabela traz atalhos do navegador.

| Atalho | Ação |
| --- | --- |
| Ctrl + T | nova guia |
| Ctrl + Shift + T | reabrir guia fechada |
| Ctrl + W | fechar guia |
| Ctrl + N | nova janela |
| Ctrl + Shift + N | janela InPrivate |
| Ctrl + H | histórico |
| Ctrl + J | downloads |
| Ctrl + D | adicionar aos favoritos |
| Ctrl + F | localizar na página |
| Ctrl + Shift + Delete | limpar dados de navegação |
| F5 | recarregar |

### Pesquisa na web

Um **sítio de busca**, como o Bing ou o Google, localiza páginas por palavras. A barra de endereços do Edge também pesquisa. Aspas pedem a **expressão exata**; o operador `site:` restringe a busca a um endereço; o sinal de menos exclui uma palavra. Por exemplo, `"manual de redação" site:gov.br` procura essa frase em páginas de órgãos públicos.

> [!atencao] InPrivate não esconde tudo
> A navegação privativa limpa vestígios **no aparelho**; não impede o rastreamento na rede.

## Mapa da seção

A tabela liga a tarefa ao programa.

| Tarefa | Programa |
| --- | --- |
| Texto sem formatação | Bloco de Notas |
| Texto formatado simples (versões antigas) | WordPad |
| Editar imagem | Paint |
| Converter bases e fazer contas | Calculadora |
| Capturar a tela | Ferramenta de Captura |
| Guardar e sincronizar na nuvem | OneDrive |
| Navegar | Microsoft Edge |

### Para fixar
- O Bloco de Notas edita texto simples, em geral .txt.
- O WordPad oferecia formatação básica e foi removido a partir do Windows 11 versão 24H2.
- O Paint edita imagens em formatos como PNG, JPEG, BMP e GIF, e o Paint 3D foi descontinuado.
- A Calculadora tem os modos padrão, científica, programador, gráfica, cálculo de data e conversores.
- Windows + Shift + S captura uma região, e Windows + Print Screen salva a tela em arquivo.
- O OneDrive sincroniza arquivos na nuvem e oferece Arquivos sob Demanda, com 5 GB gratuitos.
- O Edge usa o motor Chromium e é o navegador padrão do Windows 11.
- O modo InPrivate não guarda o histórico local, mas não garante anonimato.
