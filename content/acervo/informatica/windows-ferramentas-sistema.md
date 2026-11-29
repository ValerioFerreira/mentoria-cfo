---
id: "informatica/windows-ferramentas-sistema"
titulo: "Windows 11: ferramentas do sistema"
objetivo: "Escolher a ferramenta do Windows 11 adequada para manutenção de discos, automação, segurança, processos, serviços e Registro."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "138-154"}]
edital: ["geral:6.3", "geral:6.2", "geral:3.7", "pcpe:1.2", "pcpe:1.3", "pcpe:1.4", "pcpe:3.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24"]
notas: "Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta."
---

O Windows 11 traz um conjunto de **ferramentas** para manter, diagnosticar e proteger o computador. As provas dão um problema, como um disco cheio, um programa travado ou uma tarefa que precisa rodar toda semana, e perguntam qual utilitário resolve. Também trocam as funções de ferramentas vizinhas, sobretudo antivírus e *firewall*.

> [!objetivos]
> - Diferenciar desfragmentação, otimização e limpeza de disco.
> - Descrever o Agendador de Tarefas.
> - Distinguir o *firewall* do antivírus e reconhecer os perfis de rede.
> - Usar o Gerenciador de Tarefas, o console de Serviços e o Editor do Registro.

## Ferramentas do Windows

A pasta **Ferramentas do Windows** reúne os utilitários administrativos e substituiu as antigas "Ferramentas Administrativas". Chega-se a ela pela pesquisa do menu Iniciar ou pelo Painel de Controle, em **Sistema e Segurança**. Várias ferramentas também têm um nome de comando, digitado na caixa **Executar** (**Windows + R**).

| Comando | Abre |
| --- | --- |
| `dfrgui` | Desfragmentar e Otimizar Unidades |
| `cleanmgr` | Limpeza de Disco |
| `taskschd.msc` | Agendador de Tarefas |
| `wf.msc` | Firewall com Segurança Avançada |
| `taskmgr` | Gerenciador de Tarefas |
| `services.msc` | Serviços |
| `regedit` | Editor do Registro |
| `devmgmt.msc` | Gerenciador de Dispositivos |
| `diskmgmt.msc` | Gerenciamento de Disco |
| `eventvwr.msc` | Visualizador de Eventos |
| `msinfo32` | Informações do Sistema |

O **Visualizador de Eventos** mostra os registros de erros e avisos do sistema. O **Gerenciamento de Disco** cria, formata e redimensiona partições. **Informações do Sistema** lista o *hardware* e o *software* instalados. **Monitor de Recursos** detalha o uso de processador, memória, disco e rede.

Muitas dessas ferramentas alteram o computador inteiro e, por isso, pedem permissão de **administrador**. Ao abri-las, o Windows pode exibir a janela de **Controle de Conta de Usuário**, que exige confirmação antes de uma mudança sensível. Um usuário comum consegue consultar parte das informações, mas não salvar alterações.

O **Gerenciador de Dispositivos** lista o *hardware* por categoria e permite atualizar, reverter, desativar ou desinstalar drivers. A **Restauração do Sistema** retorna a um ponto salvo, e a **Configuração do Sistema** (`msconfig`) ajusta opções de inicialização, usadas em diagnóstico. Nenhuma delas substitui a cópia de segurança dos documentos.

Exemplo: a impressora de etiquetas deixou de funcionar depois de uma atualização. O suporte abre o Gerenciador de Dispositivos, confere o aviso no aparelho e reverte o driver.

## Desfragmentar e Otimizar Unidades

Em um **HD** (disco rígido), os dados ficam em pratos giratórios, lidos por uma cabeça móvel. Com o uso, partes de um mesmo arquivo se espalham, e a leitura fica lenta: é a **fragmentação**. **Desfragmentar** é reorganizar os pedaços para que fiquem juntos. Ela não apaga arquivos nem aumenta o espaço livre de forma relevante.

Um **SSD** (unidade de estado sólido) não tem partes móveis, e a posição física dos blocos pouco afeta o tempo de acesso. Nele, o Windows executa a **otimização** com o comando **TRIM**, que informa à unidade quais blocos não estão mais em uso, preparando-os para novas gravações. Desfragmentar repetidamente um SSD só gasta sua vida útil.

| Aspecto | HD | SSD |
| --- | --- | --- |
| Operação indicada | desfragmentar | otimizar com TRIM |
| Objetivo | juntar fragmentos | liberar blocos para gravação |
| Efeito no conteúdo | nenhum arquivo apagado | nenhum arquivo apagado |

A janela lista as unidades, o tipo de mídia, a data da última execução e o estado. É possível **analisar**, **otimizar** na hora e **agendar** a execução periódica, que costuma vir ativada. A fragmentação é um fenômeno interno de cada **volume**: os pedaços de um arquivo não se espalham entre C: e D:.

> [!pegadinha] SSD não se desfragmenta
> A ferramenta é a mesma, mas a operação muda: **HD** recebe desfragmentação; **SSD**, TRIM.

Uma otimização pode demorar em um HD muito cheio, e o computador continua utilizável durante o processo, ainda que mais lento. Como a ferramenta não apaga dados, ela não resolve falta de espaço. Para um disco com defeito físico, também não é a solução: o caminho é verificar erros e garantir a cópia dos arquivos.

## Limpeza de Disco e Sensor de Armazenamento

A **Limpeza de Disco** procura arquivos dispensáveis para **liberar espaço**: temporários, arquivos temporários de internet, miniaturas, relatórios de erro, arquivos de registro e itens da Lixeira. O usuário escolhe a unidade, marca as categorias e confirma. O botão **Limpar arquivos do sistema** acrescenta itens como restos de atualizações e a instalação anterior do Windows. Depois de apagá-la, não é mais possível voltar à versão antiga.

A ferramenta clássica continua disponível, mas a Microsoft indica as **recomendações de limpeza** e o **Sensor de Armazenamento**, em **Configurações > Sistema > Armazenamento**. O sensor age **automaticamente**, conforme prazos definidos para temporários, Lixeira e Downloads.

Exemplo: o disco do computador da portaria está quase cheio. O encarregado Aristeu roda a Limpeza de Disco e libera vários gigabytes de temporários. Se o problema fosse lentidão por fragmentação em um HD, a ferramenta seria a desfragmentação.

> [!bizu] Espaço ou ordem
> **Limpeza** apaga o que sobra e ganha **espaço**. **Desfragmentação** arruma o que fica e ganha **velocidade**.

## Agendador de Tarefas

O **Agendador de Tarefas** executa ações **automaticamente**, em horário marcado ou quando algo acontece. Cada tarefa tem estas partes:

| Parte | Pergunta que responde | Exemplo |
| --- | --- | --- |
| Gatilho | quando? | todo dia às 7 h, ao entrar, ao iniciar o PC, em um evento |
| Ação | o quê? | iniciar um programa ou *script* |
| Condição | em que circunstância? | só se estiver ligado à tomada ou ocioso |
| Configurações | e se der errado? | repetir, limitar a duração, executar se perdeu o horário |

A janela organiza as tarefas em uma biblioteca em árvore, permite **importar e exportar** definições e mostra o resultado das execuções. Muitas tarefas do próprio Windows e de programas, como verificações e atualizações, já vêm agendadas.

Exemplo: a administradora Zenaide agenda um *script* de cópia de pastas para toda sexta-feira às 18 h, com a condição de o notebook estar na tomada.

Uma tarefa pode ser criada pelo assistente de **tarefa básica**, que pergunta o nome, o gatilho e a ação em passos, ou pela criação completa, com várias condições. Ela roda com as permissões da conta escolhida, e pode exigir privilégios elevados. Tarefas desativadas permanecem na biblioteca sem executar. Se o computador estiver desligado no horário, a opção de executar assim que possível evita que a rotina seja perdida.

## Firewall e antivírus

O **Firewall do Windows** (Windows Defender Firewall) **filtra o tráfego de rede** que entra e sai, conforme regras. Ele barra conexões não autorizadas, por programa, porta, protocolo ou endereço. Não examina arquivos em busca de vírus nem remove programas maliciosos já instalados.

A proteção contra *malware* (programas maliciosos) cabe ao **Microsoft Defender Antivírus**. Os dois são administrados no aplicativo **Segurança do Windows**.

| Aspecto | Firewall | Antivírus |
| --- | --- | --- |
| O que examina | conexões de rede | arquivos e processos |
| Ação típica | permitir ou bloquear | detectar, colocar em quarentena, remover |
| Exemplo | impedir acesso indevido a uma porta | achar um *trojan* em um anexo |

> [!pegadinha] Quem remove vírus
> **Remover** *malware* é tarefa do **antivírus**. O **firewall** controla a **comunicação** pela rede.

### Segurança Avançada e perfis

O console **Windows Defender Firewall com Segurança Avançada** permite criar **regras de entrada** (conexões que chegam) e **regras de saída** (que partem do computador), por programa, porta, protocolo e endereços IP, além de regras de segurança de conexão com **IPsec**, que autenticam e cifram a comunicação. Também oferece monitoramento e registro. Na configuração padrão, conexões de **entrada** sem regra de permissão são **bloqueadas**, e as de **saída** são permitidas, salvo regra contrária.

São três **perfis**, cada um com regras próprias.

| Perfil | Quando vale | Rigor |
| --- | --- | --- |
| Domínio | rede de organização autenticada por controlador de domínio | definido pela organização |
| Privado | rede confiável, como a de casa | permite descoberta e compartilhamento |
| Público | redes abertas, como aeroportos | o mais restritivo |

O Windows aplica o perfil conforme a rede. Para um aplicativo bloqueado, usa-se **Permitir um aplicativo pelo firewall**, o que é mais seguro que desligar a proteção. Em organizações, as regras podem ser impostas por **Política de Grupo**.

### Segurança do Windows

O aplicativo **Segurança do Windows** reúne a **proteção contra vírus e ameaças**, a proteção de contas, o firewall, o controle de aplicativos e do navegador (com o filtro **SmartScreen**, que avisa sobre sites e downloads suspeitos) e a segurança do dispositivo. No antivírus há verificação **rápida**, **completa**, **personalizada** e **offline**, esta executada antes de o Windows carregar. A **proteção em tempo real** examina os arquivos à medida que são usados. O **acesso controlado a pastas** dificulta que um *ransomware*, programa que sequestra arquivos, os altere. A proteção depende de **atualizações** das definições, e a prevenção inclui desconfiar de anexos, instalar só de fontes confiáveis e manter cópias de segurança.

O antispyware chamado Windows Defender surgiu no tempo do Windows Vista; a partir do Windows 8, passou a ser um antivírus completo.

## Gerenciador de Tarefas

O **Gerenciador de Tarefas** mostra o que está em execução e quanto consome. Abre-se por **Ctrl + Shift + Esc**, por **Windows + X**, pelo botão direito na barra de tarefas ou pela tela do **Ctrl + Alt + Del**. No Windows 11, as áreas ficam em um menu lateral.

| Área | O que permite |
| --- | --- |
| Processos | ver uso de CPU, memória, disco, rede e GPU; **Finalizar tarefa** |
| Desempenho | gráficos em tempo real dos componentes |
| Histórico de aplicativos | consumo acumulado de aplicativos |
| Aplicativos de inicialização | desativar o que abre com o Windows e ver o impacto |
| Usuários | sessões conectadas e consumo de cada uma |
| Detalhes | dados técnicos e prioridade de cada processo |
| Serviços | iniciar, parar e reiniciar serviços |

**Processo** é um programa em execução. **Finalizar** um processo travado dispensa reiniciar o computador, mas o que não foi salvo se perde. O **modo de eficiência** reduz a prioridade de um processo para poupar recursos. Desativar um item de inicialização **não o desinstala**.

Exemplo: a planilha do analista Rosalvo parou de responder. Ele tecla Ctrl + Shift + Esc, seleciona o programa em Processos e finaliza a tarefa.

As colunas da área Processos podem ser ordenadas por um clique, o que revela rapidamente quem consome mais memória ou disco. Um uso alto e passageiro é normal quando um programa abre. Já um valor alto e constante indica algo a investigar. Também é possível **iniciar uma nova tarefa**, digitando o nome de um programa, recurso útil quando a área de trabalho não responde.

## Serviços

**Serviço** é um programa que roda em **segundo plano**, em geral sem janela, para oferecer funções como impressão, rede e atualização. Muitos funcionam mesmo sem usuário conectado. No console **Serviços** (`services.msc`), pode-se iniciar, parar, pausar, retomar e definir o **tipo de inicialização**.

| Tipo | Quando inicia |
| --- | --- |
| Automático | junto com o sistema |
| Automático (atraso na inicialização) | pouco depois da carga inicial |
| Manual | quando algo o solicita |
| Desativado | não inicia |

Desativar um serviço essencial pode impedir funções do sistema. Por exemplo, sem o serviço de *spooler* de impressão, os documentos não chegam à impressora. Há dependências: um serviço pode precisar de outro.

## Editor do Registro

O **Registro** é um banco de dados **hierárquico** com configurações do sistema, dos programas, do *hardware* e dos usuários. O **Editor do Registro** (`regedit`) permite vê-lo e alterá-lo. A estrutura lembra pastas: **chaves** (e subchaves) contêm **valores**, de tipos como texto (REG_SZ), número (REG_DWORD, REG_QWORD) e binário (REG_BINARY).

São cinco chaves raiz.

| Chave raiz | Conteúdo geral |
| --- | --- |
| HKEY_CLASSES_ROOT | associações de arquivos e objetos |
| HKEY_CURRENT_USER | preferências do usuário conectado |
| HKEY_LOCAL_MACHINE | configurações da máquina |
| HKEY_USERS | perfis carregados |
| HKEY_CURRENT_CONFIG | perfil de *hardware* atual |

Um erro de edição pode causar instabilidade ou impedir a inicialização. Antes de mexer, **exporta-se** a chave (arquivo **.reg**) ou cria-se um **ponto de restauração**. Não há botão de desfazer geral.

> [!atencao] Mexer com cópia
> O Registro não é um antivírus nem um limpador. É a base de **configurações**, e alterá-lo exige cópia prévia.

## Mapa da seção

A tabela liga o problema à ferramenta.

| Problema | Ferramenta |
| --- | --- |
| HD lento por fragmentação | Desfragmentar e Otimizar |
| Disco cheio | Limpeza de Disco ou Sensor de Armazenamento |
| Rotina em horário certo | Agendador de Tarefas |
| Conexão indevida | Firewall |
| Arquivo malicioso | Microsoft Defender Antivírus |
| Programa travado | Gerenciador de Tarefas |
| Função em segundo plano | Serviços |
| Ajuste avançado | Editor do Registro |

### Para fixar
- Desfragmentar serve a discos rígidos, e a otimização de SSD usa o comando TRIM.
- A Limpeza de Disco libera espaço, e o Sensor de Armazenamento automatiza a tarefa.
- No Agendador de Tarefas, o gatilho define quando executar, e a ação, o que fazer.
- O firewall controla o tráfego de rede, e o antivírus detecta e remove programas maliciosos.
- Os perfis do firewall são Domínio, Privado e Público, sendo o público o mais restritivo.
- Ctrl + Shift + Esc abre diretamente o Gerenciador de Tarefas.
- Serviços rodam em segundo plano e podem iniciar de modo automático, atrasado, manual ou ficar desativados.
- O regedit edita o Registro, banco hierárquico de configurações com cinco chaves raiz.
