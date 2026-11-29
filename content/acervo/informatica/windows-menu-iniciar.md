---
id: "informatica/windows-menu-iniciar"
titulo: "Windows 11: menu Iniciar, pesquisa e visão de tarefas"
objetivo: "Usar o menu Iniciar, a pesquisa, a visão de tarefas e os painéis do canto direito da barra de tarefas do Windows 11."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "28-39"}]
edital: ["geral:6.1", "pcpe:1.1"]
prerequisitos: ["informatica/windows-area-trabalho"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24", "Personalizar a barra de tarefas no Windows — https://support.microsoft.com/pt-br/windows/experience/personalization/customize-the-taskbar-in-windows — consultado em 2026-11-24"]
notas: "Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta. Desenho novo do Iniciar (página única) descrito sem fonte específica."
---

O **menu Iniciar** é a porta de entrada para os programas, os arquivos e o desligamento do computador no Windows 11. Perto dele, na barra de tarefas, ficam a **pesquisa**, a **visão de tarefas** e os painéis de ajustes rápidos e de notificações. As questões cobram principalmente os atalhos, as opções de energia, os recursos das áreas de trabalho virtuais e a função de cada ícone.

> [!objetivos]
> - Reconhecer as partes do menu Iniciar e diferenciar as opções de energia.
> - Fazer buscas pela pesquisa do Windows.
> - Organizar janelas com a visão de tarefas e as áreas de trabalho virtuais.
> - Distinguir configurações rápidas, central de notificações e Copilot.

## Menu Iniciar

O botão **Iniciar**, com o logotipo de quatro quadrados, fica na barra de tarefas, centralizado por padrão. O menu pode ser aberto de três formas:

- clique no botão;
- tecla **Windows**, sozinha;
- combinação **Ctrl + Esc**.

A mesma tecla ou **Esc** fecha o menu.

> [!pegadinha] Combinações parecidas
> **Ctrl + Esc** abre o Iniciar. **Alt + Esc** alterna janelas na ordem em que foram abertas. **Ctrl + Shift + Esc** abre o Gerenciador de Tarefas.

### Regiões do menu

Comparado ao Windows 10, o menu do Windows 11 abandonou os **blocos dinâmicos** (*Live Tiles*), que mudavam de conteúdo dentro do menu. No desenho de lançamento, há as regiões descritas a seguir.

| Região | O que mostra |
| --- | --- |
| Caixa de pesquisa | no topo; ao digitar, começa a busca |
| Fixados | grade de ícones escolhidos pelo usuário |
| Todos os aplicativos | lista completa dos programas instalados, em ordem alfabética |
| Recomendado | arquivos recentes e aplicativos recém-instalados |
| Conta do usuário | trocar foto, bloquear, sair ou trocar de conta |
| Botão de energia | suspender, desligar e reiniciar |

Atualizações mais recentes reorganizaram o menu em uma única página rolável, com a lista completa agrupada por categoria ou por letra. As funções continuam as mesmas.

A área **Fixados** pode ter mais de uma página, percorrida pela rolagem. A área **Recomendado** acompanha o uso: mostra, por exemplo, um documento editado há pouco ou um programa instalado no mesmo dia. Quem não quer expor esse histórico desliga a exibição de itens recentes nas Configurações. Excluir um item das recomendações apenas o retira da lista; o arquivo continua na pasta.

Em **Todos os aplicativos**, a lista segue a ordem alfabética. Clicar em uma das letras abre um índice, que permite saltar direto para outra parte da relação. Pelo botão direito em um programa dessa lista, é possível fixá-lo, executá-lo como administrador, abrir o local do arquivo ou desinstalá-lo, conforme o tipo.

### Fixar e personalizar

**Fixar** é manter um item em local de acesso rápido. Um aplicativo pode ser fixado no Iniciar, na barra de tarefas ou nos dois. Basta clicar com o botão direito nele e escolher **Fixar em Iniciar** ou **Fixar na barra de tarefas**. No Iniciar, os ícones podem ser arrastados, movidos para o começo e agrupados em **pastas**, soltando um sobre o outro.

**Desafixar** só retira o ícone daquele local. Para remover o programa do computador, é preciso **Desinstalar**.

Em **Configurações > Personalização > Iniciar**, ajustam-se o espaço para fixados e recomendações, a exibição de itens recentes e as **pastas** que aparecem ao lado do botão de energia, como Configurações, Documentos e Downloads.

Exemplo: a auxiliar Benvinda usa todo dia a calculadora. Ela a fixa na barra de tarefas. Meses depois, desafixa o ícone, e o aplicativo continua disponível em Todos os aplicativos.

> [!atencao] Fixado não precisa estar aberto
> O ícone fixado permanece visível mesmo com o programa fechado. O ícone de um programa não fixado aparece na barra só enquanto ele estiver em execução.

### Ícones fixados na barra de tarefas

Na barra, um traço sob o ícone indica programa **em execução**. Ao pousar o ponteiro sobre ele, surgem miniaturas das janelas. O botão direito abre um menu com arquivos recentes, nova janela, opção de fechar e o comando de desafixar. A ordem dos ícones muda por arraste, e **Windows + 1** a **Windows + 9** acionam o item da posição correspondente.

### Opções de energia e sessão

O botão de energia oferece formas diferentes de interromper o uso. A tabela compara as principais.

| Opção | O que acontece | Programas abertos |
| --- | --- | --- |
| Suspender | baixo consumo; o estado fica na memória RAM | voltam como estavam |
| Hibernar | o estado vai para o disco e a máquina desliga | voltam como estavam |
| Desligar | encerra programas e sistema | são fechados |
| Reiniciar | encerra e inicia de novo | são fechados |
| Bloquear | protege a tela com senha | continuam rodando |
| Sair | encerra a sessão do usuário | são fechados |
| Trocar usuário | abre outra sessão sem encerrar a atual | continuam abertos |

**Hibernar** pode não aparecer no menu; é ativado nas opções de energia do Painel de Controle. Na suspensão, a falta total de energia pode fazer perder o que não foi salvo. Quando há atualização pendente, o menu mostra opções como **Atualizar e reiniciar**.

> [!bizu] Onde o trabalho dorme
> **Suspender** guarda na **RAM** (rápido e gasta um pouco de energia). **Hibernar** guarda no **disco** (sem gasto de energia).

Há ainda outros caminhos. **Windows + L** bloqueia a máquina. **Ctrl + Alt + Del** abre uma tela de segurança, com bloquear, trocar usuário, sair, alterar senha e Gerenciador de Tarefas. **Alt + F4**, com a área de trabalho em foco, abre a caixa de desligamento.

### Menu de link rápido

O botão direito no Iniciar, ou **Windows + X**, abre o menu de **link rápido**. Ele leva diretamente a ferramentas como Aplicativos instalados, Opções de energia, Gerenciador de Dispositivos, Gerenciamento de Disco, Terminal, Gerenciador de Tarefas, Configurações, Explorador de Arquivos, Executar e ao submenu **Desligar ou sair**.

Exemplo: antes de sair para o almoço, o analista Hermínio tecla Windows + L. Os relatórios seguem abertos e uma cópia longa de arquivos continua em andamento. Se ele tivesse escolhido **Sair**, a sessão e os programas seriam encerrados. Se uma colega precisar usar a máquina, ela escolhe a própria conta pela troca de usuário, sem fechar o trabalho dele.

## Pesquisa do Windows

A **pesquisa** localiza aplicativos, documentos, pastas, configurações, e-mails e resultados da internet em um só campo. Ela usa o serviço de busca do sistema para o conteúdo local e o buscador **Bing** para a web.

Pode ser aberta de várias maneiras:

- pelo campo ou ícone de lupa na barra de tarefas;
- por **Windows + S** ou **Windows + Q**;
- abrindo o menu Iniciar e digitando.

O painel mostra itens recentes antes da digitação. Depois, separa os resultados por categoria, com filtros como **Aplicativos, Documentos, Web, Configurações e Pastas**. Ao selecionar um aplicativo, aparecem ações como abrir, executar como administrador e fixar.

Exemplo: o estagiário Ariosto não lembra onde se muda a impressora padrão. Ele tecla Windows + S, digita "impressora" e abre direto a página de configuração sugerida.

A busca aceita parte do nome e tolera a digitação incompleta: digitar "calc" já oferece a Calculadora. Também resolve contas simples e consultas rápidas, como conversões, quando os resultados da web estão disponíveis. Antes de qualquer letra, o painel sugere aplicativos usados com frequência.

A pesquisa da barra de tarefas olha o computador todo que está indexado e a internet. Já a caixa de pesquisa do **Explorador de Arquivos** procura a partir da pasta aberta. Questões comparam esses dois alcances.

### Aparência e alcance

Nas configurações da barra de tarefas, a pesquisa pode ficar **oculta**, aparecer só como **ícone**, como ícone com rótulo ou como **caixa** de pesquisa.

O alcance se ajusta em **Configurações > Privacidade e segurança**, nas páginas de pesquisa. Lá se controlam o histórico, a pesquisa segura, o conteúdo de contas na nuvem e a **indexação**. Indexar é montar previamente um catálogo de nomes e conteúdos, para responder depressa. No modo **clássico**, o índice cobre bibliotecas e área de trabalho; no modo **aprimorado**, cobre o computador inteiro, com mais processamento no início.

> [!pegadinha] A busca não olha só nomes
> A pesquisa também pode achar palavras **dentro** de documentos indexados e abrir páginas de configurações. Não é limitada a nomes de arquivos.

## Visão de tarefas

A **visão de tarefas** exibe, em miniaturas, todas as janelas abertas na área de trabalho atual, inclusive as minimizadas, e a lista de áreas de trabalho virtuais. É aberta pelo ícone de dois retângulos sobrepostos ou por **Windows + Tab**. A tela permanece até o usuário escolher uma janela ou teclar Esc.

### Alternar janelas

A tabela compara as formas de alternância.

| Atalho | Comportamento |
| --- | --- |
| Alt + Tab | mostra miniaturas enquanto Alt está pressionada; ao soltar, ativa a escolhida |
| Ctrl + Alt + Tab | mantém as miniaturas na tela; escolhe-se com as setas e Enter |
| Windows + Tab | abre a visão de tarefas com as áreas de trabalho |
| Alt + Esc | passa de janela em janela na ordem de abertura, sem painel |

Na visão de tarefas, cada miniatura traz o nome da janela e um botão para fechá-la. O botão direito sobre a miniatura permite encaixá-la em um lado da tela ou movê-la para outra área de trabalho. A visão de tarefas não fecha nem reorganiza nada sozinha: ela mostra o que há aberto e deixa o usuário escolher. Quando há grupos de janelas encaixadas, o Alt + Tab pode apresentá-los como um conjunto.

### Áreas de trabalho virtuais

A **área de trabalho virtual** é um espaço separado, com seu próprio conjunto de janelas, no mesmo computador e na mesma conta. Serve para separar assuntos: uma para o expediente, outra para o curso, outra para lazer. Não cria outro usuário e não isola arquivos: os ícones da área de trabalho são os mesmos em todas.

O usuário pode **nomear** cada uma, dar a ela um **papel de parede** próprio, reordenar e mover janelas entre elas, arrastando a miniatura. Pelo botão direito, uma janela pode ser exibida em **todas** as áreas. A tabela traz os atalhos.

| Atalho | Ação |
| --- | --- |
| Windows + Ctrl + D | cria uma área de trabalho virtual |
| Windows + Ctrl + seta para a esquerda ou direita | muda de área |
| Windows + Ctrl + F4 | fecha a área em uso |

Fechar uma área **não fecha os programas**: as janelas passam para a área vizinha. Em **Configurações > Sistema > Multitarefa**, decide-se se a barra de tarefas e o Alt + Tab mostram janelas de todas as áreas ou só da atual.

Exemplo: a monitora Zuleide deixa o editor de textos e a planilha na primeira área, chamada "Escala". Cria a segunda, "Curso", com o navegador e o leitor de PDF. Ao trocar de área, a tela mostra só as janelas daquele assunto, e nada precisa ser fechado.

> [!pegadinha] Fechar a área não perde o trabalho
> Windows + Ctrl + F4 encerra o ambiente virtual, e não os aplicativos. **Alt + F4** é o atalho que fecha a janela ativa.

## Copilot

O **Copilot** é o assistente de **inteligência artificial** generativa da Microsoft. O usuário escreve ou fala em linguagem natural, e ele responde perguntas, explica conceitos, resume e redige textos, gera imagens e sugere ações. Nas primeiras versões no Windows 11, abria como painel lateral e executava ajustes do sistema, como ativar o modo escuro. Hoje funciona como **aplicativo**, com ícone na barra de tarefas. Em muitos computadores, **Windows + C** ou uma tecla própria o aciona; sem o Copilot disponível, o atalho pode abrir a pesquisa.

Ele ocupou o lugar da **Cortana**, assistente por voz do Windows 10, que a Microsoft descontinuou como aplicativo em 2023. As respostas de um assistente de IA podem conter erros e precisam de conferência, sobretudo com dados de serviço. Informações sigilosas não devem ser digitadas sem autorização.

O Copilot depende de internet e pode variar conforme a região, a conta e a política da organização, que tem como desativá-lo. Ele não é o mesmo produto que o **Microsoft 365 Copilot**, voltado ao trabalho com documentos, planilhas e mensagens do pacote de escritório por assinatura. O ícone do Copilot pode ser fixado ou retirado da barra como o de outros aplicativos.

## Configurações rápidas

As **configurações rápidas** formam um painel de ajustes imediatos, aberto pelo grupo de ícones de **rede, volume e bateria** ou por **Windows + A**. Contém botões como Wi-Fi, Bluetooth, modo avião, economia de energia, acessibilidade, luz noturna e transmissão para outra tela, além dos controles de **volume** e **brilho**. Quando há mídia tocando, aparecem os comandos de reprodução.

Cada botão mostra se o recurso está ligado. O botão direito abre a página correspondente nas Configurações. A engrenagem abre o aplicativo completo, e o usuário pode **editar** o painel para escolher e ordenar os botões.

Alguns botões têm uma seta que abre a lista de opções, como as redes sem fio ao alcance, os aparelhos Bluetooth pareados ou as saídas de som. Assim, escolher entre alto-falante e fone se resolve em dois cliques. Em notebooks, o painel mostra ainda o nível da bateria. Em computadores de mesa, podem não aparecer o controle de brilho nem o indicador de bateria, porque o sistema exibe o que o equipamento oferece.

Exemplo: em uma videoconferência do escritório, o agente Teobaldo tecla Windows + A, troca a saída de som para o fone de ouvido e liga o modo avião só depois de encerrar a chamada, pois esse modo corta as conexões sem fio.

## Data, hora e notificações

Clicar na **data e hora**, no canto direito, ou teclar **Windows + N**, abre a **central de notificações** e o **calendário**. As notificações vêm agrupadas por aplicativo. É possível abrir cada uma, dispensá-la ou usar **Limpar tudo**.

Dois recursos controlam as interrupções:

- **Não incomodar**: silencia os avisos, que ficam guardados na central. Pode ser ligado manualmente ou por regras automáticas, como horários ou durante apresentações.
- **Foco**: inicia um período de concentração com cronômetro, integrado ao aplicativo Relógio, e ativa o Não incomodar.

No Windows 10, o recurso equivalente se chamava **Assistente de foco**. As permissões de cada aplicativo são ajustadas em **Configurações > Sistema > Notificações**.

> [!atencao] Dois painéis diferentes
> **Windows + A** abre os ajustes rápidos. **Windows + N** abre as notificações e o calendário. No Windows 10, ambos ficavam reunidos na Central de Ações.

## Mapa da seção

A tabela relaciona cada recurso a seu atalho.

| Recurso | Atalho | Função |
| --- | --- | --- |
| Iniciar | Windows ou Ctrl + Esc | programas, arquivos e energia |
| Link rápido | Windows + X | ferramentas administrativas |
| Pesquisa | Windows + S | busca local e na web |
| Visão de tarefas | Windows + Tab | janelas e áreas virtuais |
| Nova área virtual | Windows + Ctrl + D | separar contextos |
| Configurações rápidas | Windows + A | rede, volume e brilho |
| Notificações | Windows + N | avisos e calendário |

### Para fixar
- O menu Iniciar abre pela tecla Windows ou por Ctrl + Esc.
- Desafixar retira o ícone do local, mas não desinstala o programa.
- A suspensão guarda o trabalho na memória RAM, e a hibernação o grava no disco.
- Windows + L bloqueia o computador sem fechar os programas.
- A pesquisa do Windows localiza aplicativos, arquivos, configurações e resultados da web.
- A visão de tarefas é aberta por Windows + Tab e mostra janelas e áreas de trabalho virtuais.
- Fechar uma área de trabalho virtual transfere as janelas para outra, sem encerrar os programas.
- Windows + A abre as configurações rápidas, e Windows + N, as notificações com o calendário.
