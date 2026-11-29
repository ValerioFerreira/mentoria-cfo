---
id: "informatica/windows-configuracoes-dispositivos-personalizacao"
titulo: "Windows 11: Configurações de dispositivos, rede, personalização e aplicativos"
objetivo: "Configurar periféricos, rede, aparência, aplicativos e contas pelas categorias do aplicativo Configurações do Windows 11."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "91-105"}]
edital: ["geral:6.3", "geral:6.2", "geral:5.5", "pcpe:1.2", "pcpe:1.3", "pcpe:1.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24", "Personalizar a barra de tarefas no Windows — https://support.microsoft.com/pt-br/windows/experience/personalization/customize-the-taskbar-in-windows — consultado em 2026-11-24"]
notas: "Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta. O nome da opção padrão de ajuste do fundo contém verbo recusado pelo validador; a opção foi descrita sem o nome."
---

O aplicativo **Configurações** do Windows 11, aberto por **Windows + I**, reúne em categorias os ajustes do computador. Esta seção trata das que cuidam dos **aparelhos conectados**, da **rede**, da **aparência**, dos **programas** e das **contas**. A pergunta típica descreve uma tarefa, como instalar uma impressora ou trocar o programa que abre um arquivo, e pede o caminho certo.

> [!objetivos]
> - Instalar e ajustar periféricos e impressoras.
> - Reconhecer as opções de rede e internet.
> - Mudar fundo, cores, tela de bloqueio, protetor de tela e fontes.
> - Gerenciar aplicativos instalados e padrões de abertura.
> - Identificar as páginas de contas e os tipos de usuário.

## Bluetooth e dispositivos

**Periférico** é o equipamento ligado ao computador para entrada, saída ou armazenamento de dados, como mouse, impressora, câmera e pendrive. A categoria **Bluetooth e dispositivos** os reúne. O **Bluetooth** é a tecnologia sem fio de curto alcance; **emparelhar** é apresentar um aparelho ao outro, o que se faz pelo botão **Adicionar dispositivo**.

| Página | Para que serve |
| --- | --- |
| Dispositivos | ver, adicionar e remover aparelhos |
| Impressoras e scanners | instalar, definir padrão, ver a fila |
| Dispositivos móveis | ligar o celular ao computador |
| Câmeras | ajustar webcams |
| Mouse e Touchpad | botão principal, velocidade, rolagem |
| Caneta e Windows Ink | escrita em telas sensíveis |
| Reprodução Automática | o que fazer ao inserir mídia removível |
| USB | avisos e economia de energia das portas |

Cada página mostra o estado do que está ligado. Em **Mouse**, por exemplo, o usuário troca o botão principal para quem é canhoto, regula a velocidade do ponteiro e define quantas linhas a roda rola. Em **Reprodução Automática**, escolhe a ação padrão para um pendrive ou cartão: abrir a pasta, importar fotos, perguntar sempre ou não fazer nada. Desativar a reprodução automática reduz o risco de um programa em mídia desconhecida ser executado sem querer. Em **Dispositivos móveis**, o celular vinculado permite ver fotos e mensagens no computador.

**Remover** um aparelho nessa categoria desfaz o cadastro dele no sistema. Para unidades de armazenamento, antes de desconectar, usa-se a opção de remover o *hardware* com segurança, que conclui as gravações pendentes.

### Instalação e drivers

A maioria dos aparelhos modernos é **Plug and Play** (conectar e usar): o Windows o reconhece e instala o **driver**, o programa que permite ao sistema comandar aquele modelo. Quando o reconhecimento falha, usa-se o driver do fabricante ou o Windows Update. O **Gerenciador de Dispositivos**, acessível por **Windows + X**, lista o *hardware*, sinaliza problemas e permite **atualizar, desativar, desinstalar ou reverter** um driver.

Atualizar um driver pode trazer correções. **Reverter** retorna à versão anterior quando a nova causa defeito, e desativar suspende o aparelho sem removê-lo. Um ponto de exclamação na lista indica problema a investigar.

### Impressoras

Em **Impressoras e scanners**, o botão **Adicionar dispositivo** procura impressoras ligadas por cabo ou rede; há opção manual para endereço IP ou impressora compartilhada. Ao selecionar uma delas, o usuário abre a **fila de impressão**, imprime uma **página de teste**, ajusta as **preferências** (papel, orientação, cor, frente e verso) e as propriedades.

A **impressora padrão** é a sugerida pelos programas. Para escolhê-la manualmente, é preciso desligar a opção em que o próprio Windows administra o padrão, que passa a ser a última usada.

Exemplo: o cartorário Evaristo manda três documentos e percebe erro no segundo. Ele abre a fila da impressora e cancela somente esse trabalho.

Uma impressora pode ser **local**, ligada ao próprio computador, ou **de rede**, usada por várias máquinas. Quem tem uma impressora local pode **compartilhá-la** nas propriedades dela, para que outros usuários da rede imprimam. Há ainda "impressoras" virtuais, como a que grava o documento em **PDF** em vez de enviá-lo ao papel.

> [!pegadinha] Padrão não é a única
> Pode haver várias impressoras instaladas, mas só **uma** é a padrão. O usuário continua podendo escolher outra na hora de imprimir.

## Rede e internet

Essa categoria mostra o estado da conexão e reúne os meios de acesso.

| Item | Função |
| --- | --- |
| Wi-Fi | procurar redes sem fio e conectar |
| Ethernet | conexão por cabo e seus parâmetros |
| VPN | acesso cifrado a uma rede privada pela internet |
| Hotspot móvel | compartilhar a conexão do computador |
| Modo avião | desligar de uma vez as comunicações sem fio |
| Proxy | usar um servidor intermediário no acesso |
| Conexão discada | acesso antigo por linha telefônica |
| Configurações avançadas | adaptadores e redefinição de rede |

Nas propriedades de uma conexão define-se o **perfil**. Em rede **pública**, o computador fica menos visível aos outros, opção indicada para aeroportos e cafés. Em rede **privada**, confiável, é possível descobrir aparelhos e compartilhar. Também ali se escolhe entre endereço **IP automático** (por DHCP, o serviço que distribui endereços) ou **manual**, e se informam servidores **DNS**, que convertem nomes de sites em endereços.

A **redefinição de rede** reinstala os adaptadores e devolve os componentes ao estado original, útil contra falhas persistentes.

Exemplo: em uma sala sem sinal sem fio, o instrutor Rutênio liga o notebook ao cabo de rede e ativa o **hotspot móvel**. Os celulares da equipe passam a navegar através do computador.

A **VPN** (rede privada virtual) cria um túnel cifrado até um servidor, usado para alcançar a rede de uma organização a partir de fora. O Windows permite cadastrar o provedor, o endereço e as credenciais. Já o **proxy** é um intermediário entre o computador e a internet, comum em organizações para filtrar acessos; pode ser detectado automaticamente, indicado por um *script* ou informado manualmente, com endereço e porta. A VPN cifra o caminho até a rede privada; o proxy, por si só, não garante essa cifragem.

> [!atencao] Modo avião e hotspot
> O **modo avião** corta as conexões sem fio. O **hotspot** faz o oposto: cria um ponto de acesso para outros aparelhos.

## Personalização

A categoria **Personalização** muda a aparência. O atalho é o botão direito na área de trabalho > **Personalizar**.

### Tela de fundo

Escolhe-se entre **imagem**, **cor sólida**, **apresentação de slides** e **Destaque do Windows**. Na apresentação, indica-se a pasta de fotos, o intervalo de troca, de um minuto a um dia, e a ordem aleatória. O **ajuste** define como a imagem se acomoda na tela.

| Ajuste | Efeito |
| --- | --- |
| Ajustar | mostra a imagem inteira, podendo sobrar borda |
| Ampliar | distorce para ocupar exatamente a tela |
| Lado a lado | repete a imagem em mosaico |
| Centralizar | mantém o tamanho no meio da tela |
| Estender | espalha a imagem por vários monitores |

Há ainda o ajuste padrão, que amplia a foto até cobrir a tela inteira sem distorcer, cortando as sobras.

O plano de fundo vale para a conta em uso. Uma foto qualquer também pode virar fundo pelo botão direito sobre ela, em **Definir como tela de fundo**. Com mais de um monitor, é possível escolher imagens diferentes para cada tela.

### Cores, temas e fontes

Em **Cores**, escolhe-se o modo **claro**, **escuro** ou **personalizado**. No personalizado, o modo do sistema e o dos aplicativos são definidos em separado. Ali também se ligam os **efeitos de transparência** e se escolhe a **cor de destaque**, manual ou extraída do fundo, aplicada se desejado ao Iniciar, à barra de tarefas e às barras de título e bordas.

**Temas** combinam fundo, cores, sons e ponteiro do mouse, e podem ser salvos ou baixados da Microsoft Store. A **Iluminação dinâmica** controla luzes de periféricos compatíveis.

**Fontes** são os desenhos de letra usados pelos programas. Na página própria, o usuário vê amostras e estilos, instala arquivos **.ttf** ou **.otf** arrastando-os, obtém outros na Store e desinstala o que adicionou.

> [!pegadinha] Resolução e fonte ficam em lugares diferentes
> **Resolução** e escala ficam em Sistema > Tela. **Cores**, fundo, temas e fontes ficam em **Personalização**.

### Tela de bloqueio e protetor de tela

A **tela de bloqueio** aparece quando a sessão está protegida, antes da senha. Pode exibir o Destaque do Windows, uma imagem ou uma apresentação, além do **status** de um aplicativo, como clima ou calendário. É possível usar a mesma imagem na tela de entrada.

O **protetor de tela** é a animação ou imagem que surge após um período de inatividade. O acesso fica na mesma página, no link de proteção de tela, que abre uma janela clássica. Define-se o modelo, o tempo de espera em minutos e se, ao retornar, será exigida a tela de entrada. Os arquivos de protetor usam a extensão **.scr**. A função original, evitar marcas em monitores antigos, perdeu importância; hoje serve sobretudo à privacidade, quando exige senha.

Exemplo: o protocolista Aurindo configura o protetor para cinco minutos com exigência de entrada. Se ele se ausentar, ninguém lê os documentos abertos.

### Entrada de texto, Iniciar e barra de tarefas

A Personalização também reúne a **entrada de texto** (teclado virtual, emojis, painel de digitação), o **Iniciar**, a **Barra de tarefas** e o **Uso do dispositivo**, em que se indica a finalidade da máquina, como estudo ou jogos, para receber sugestões. Idiomas e *layout* do teclado ficam em **Hora e idioma**.

## Aplicativos

A categoria **Aplicativos** cuida dos programas.

| Página | Função |
| --- | --- |
| Aplicativos instalados | listar, ordenar, modificar, mover e desinstalar |
| Configurações avançadas | origem permitida dos programas e arquivamento |
| Aplicativos padrão | escolher quem abre cada arquivo ou link |
| Aplicativos para sites | abrir endereços em um aplicativo |
| Reprodução de vídeo | qualidade e economia na exibição |
| Inicialização | programas que abrem junto com o Windows |

Em **Aplicativos instalados**, a lista pode ser ordenada por nome, tamanho ou data. O menu de cada item permite **desinstalar** e, em alguns, **reparar** ou **redefinir**. Excluir apenas o atalho ou os arquivos pela pasta não desinstala corretamente. A página de inicialização permite desligar o que atrasa a partida do sistema, sem desinstalar.

Em **Configurações avançadas** é possível restringir a instalação à **Microsoft Store**, apenas avisar ou liberar qualquer origem. **Arquivar** um aplicativo libera espaço mantendo os dados do usuário.

### Aplicativos padrão

O **aplicativo padrão** abre automaticamente um tipo de arquivo ou de endereço. Em **Configurações > Aplicativos > Aplicativos padrão**, escolhe-se:

- por **tipo de arquivo** (extensão), como .pdf ou .jpg;
- por **protocolo**, como `http`, `https` ou `mailto` (links de correio);
- pelo próprio **aplicativo**, vendo o que ele pode assumir.

Outro caminho é o botão direito no arquivo > **Abrir com > Escolher outro aplicativo**, marcando a opção de usar sempre.

Exemplo: ao instalar um leitor de PDF, a bibliotecária Cassilda associa a extensão .pdf a ele. As imagens continuam no visualizador anterior.

> [!bizu] Quem abre e quem inicia
> **Padrão** diz quem **abre** o arquivo. **Inicialização** diz quem **começa** junto com o sistema.

Um programa pode ser instalado a partir da Microsoft Store ou de um arquivo instalador, em geral com extensão **.exe** ou **.msi**. A instalação de programas que afetam todos os usuários pede autorização de administrador, em uma janela de confirmação. Convém obter instaladores apenas do fabricante ou da loja oficial, pois pacotes de origem duvidosa podem trazer programas maliciosos.

Exemplo: o escrevente Nicanor remove um programa antigo. Em vez de apagar a pasta em Arquivos de Programas, ele abre Aplicativos instalados, escolhe Desinstalar e deixa o próprio instalador retirar arquivos e registros.

## Contas

O Windows é **multiusuário**: várias contas podem existir no mesmo computador, cada uma com área de trabalho, documentos e preferências próprios. A categoria **Contas** tem estas páginas principais:

- **Suas informações**: nome e imagem;
- **Opções de entrada**: senha, PIN, Windows Hello e chaves de segurança;
- **E-mail e contas**, e **Acessar trabalho ou escola**;
- **Família** e **Outros usuários**: acrescentar pessoas e controles parentais;
- **Backup do Windows**: guardar pastas e preferências.

A tabela compara os dois tipos de identificação.

| Aspecto | Conta Microsoft | Conta local |
| --- | --- | --- |
| Identificação | endereço de e-mail | nome criado no computador |
| Sincronização entre aparelhos | sim | não |
| Serviços como OneDrive e Store | integrados | exigem entrada à parte |
| Dependência da internet | para sincronizar e recuperar a senha | nenhuma para entrar |

Quanto ao **privilégio**, o **administrador** instala programas, altera ajustes que afetam todos e gerencia contas. O usuário **padrão** usa os programas e muda as próprias preferências, mas precisa de autorização de administrador para mudanças no sistema. A antiga conta **Convidado** não é oferecida nas telas de criação de usuários do Windows 11.

Para acrescentar alguém, vai-se a **Configurações > Contas > Outros usuários > Adicionar conta**, ou à página Família para membros do grupo familiar.

> [!atencao] Menor privilégio
> Para o uso diário, a conta **padrão** é mais segura: um programa malicioso herda as permissões de quem o executa.

## Mapa da seção

A tabela liga a tarefa à categoria.

| Tarefa | Categoria |
| --- | --- |
| Parear fone, instalar impressora | Bluetooth e dispositivos |
| Conectar Wi-Fi, configurar VPN ou proxy | Rede e internet |
| Fundo, cores, temas, fontes, protetor | Personalização |
| Desinstalar ou definir padrão | Aplicativos |
| Criar usuário, escolher entrada | Contas |
| Resolução e escala | Sistema > Tela |

### Para fixar
- Plug and Play é o reconhecimento automático do aparelho, que depende de um driver.
- A impressora padrão é única e pode ser definida em Impressoras e scanners.
- Rede pública deixa o computador menos visível, e rede privada permite compartilhar em ambiente confiável.
- O hotspot móvel compartilha a conexão, e o modo avião desliga as comunicações sem fio.
- Fundo, cores, temas, tela de bloqueio e fontes ficam em Personalização.
- O protetor de tela entra após a inatividade e pode exigir a tela de entrada no retorno.
- Aplicativos padrão associa extensões e protocolos aos programas que os abrem.
- A conta padrão tem privilégios menores que a de administrador e é recomendada para o dia a dia.
