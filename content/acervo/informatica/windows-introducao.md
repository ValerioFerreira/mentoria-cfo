---
id: "informatica/windows-introducao"
titulo: "Windows 11: introdução, novidades, requisitos e versões"
objetivo: "Explicar o papel do sistema operacional e identificar novidades, requisitos mínimos e edições do Windows 11."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "8-13"}]
edital: ["geral:6.1", "pcpe:1.1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Requisitos de sistema e especificações do Windows 11 — https://www.microsoft.com/pt-br/windows/windows-11-specifications — consultado em 2026-11-24", "Encerramento do suporte ao Windows 10 (KB5066791) — https://support.microsoft.com/en-us/servicing/os/windows-10/2025/10/october-14-2025-kb5066791-os-builds-19044-6456-and-19045-6456 — consultado em 2026-11-24"]
notas: "Material-base dá junho e outubro de 2021 para o lançamento: adotado anúncio em junho e lançamento em outubro. Requisitos conferidos na página oficial. Datas das versões anteriores e limites de memória por edição não conferidos em fonte aberta."
---

O **Windows 11** é um sistema operacional da Microsoft para computadores pessoais, como computadores de mesa e notebooks, em casa e no trabalho. Sistema operacional é o programa que administra a máquina e serve de base para todos os outros programas. As questões costumam cobrar o papel desse sistema, os nomes das novidades da versão 11, os requisitos para instalá-la e as diferenças entre as edições.

> [!objetivos]
> - Explicar o que faz um sistema operacional e para que servem o núcleo e os drivers.
> - Reconhecer as principais novidades de interface e de recursos do Windows 11.
> - Identificar os requisitos mínimos de instalação.
> - Diferenciar as edições, sobretudo Home e Pro.

## O que é um sistema operacional

O **sistema operacional** é o conjunto de programas que faz a ligação entre o usuário, os aplicativos e o *hardware*, isto é, as peças físicas do computador. Ele entra em ação logo que a máquina é ligada e permanece ativo até o desligamento.

Suas tarefas principais são estas:

- distribuir o tempo do processador e o espaço da memória entre os programas abertos;
- permitir a **multitarefa**, que é o uso de vários programas ao mesmo tempo;
- controlar a entrada e a saída de dados, como teclado, tela, disco e impressora;
- organizar arquivos e pastas nos dispositivos de armazenamento;
- oferecer uma interface para que a pessoa dê ordens ao computador.

Um funcionário que digita um relatório enquanto ouve música e baixa um anexo usa a multitarefa. Quem decide quando cada programa é atendido é o sistema operacional.

### Núcleo, interface e drivers

O **núcleo** (*kernel*) é a parte central do sistema. Ele gerencia os recursos: processador, memória, dispositivos e processos (programas em execução). Uma falha grave nessa camada costuma interromper todo o computador e exibir uma tela de erro, conhecida popularmente como "tela azul".

A **interface** (*shell*) é a camada que recebe os comandos do usuário. Ela pode ser gráfica, com janelas, ícones e menus, ou textual, com comandos digitados. O Windows recebeu esse nome por causa das janelas (*windows*, em inglês) em que os programas aparecem.

O **driver** é um programa que traduz as ordens genéricas do sistema para a linguagem de um dispositivo específico. Quando o usuário manda imprimir, o sistema envia um pedido padronizado, e o driver da impressora o converte nos comandos daquele modelo. Assim, o autor de um editor de textos não precisa conhecer cada impressora existente. Hoje o Windows costuma reconhecer o equipamento conectado e instalar o driver sozinho.

O esquema abaixo resume o caminho de uma ordem.

```mermaid Caminho de uma ordem entre usuário e equipamento
flowchart LR
  U[Usuário] --> A[Aplicativo]
  A --> K[Núcleo do sistema]
  K --> D[Driver]
  D --> H[Dispositivo físico]
```

> [!pegadinha] Quem gerencia os recursos
> O componente que gerencia os recursos é o **núcleo**. A interface só interpreta os comandos. A memória é um recurso gerenciado, não o gerente.

### Dos cartões perfurados à multitarefa

Os primeiros computadores executavam um programa por vez, e as instruções entravam por cartões perfurados. Os sistemas operacionais surgiram para automatizar essa operação. No **processamento em lote**, várias tarefas eram enfileiradas e executadas em sequência, sem intervenção a cada passo. A multiplicação de periféricos levou, depois, ao uso de drivers e à padronização do acesso ao *hardware*.

## O Windows e o Windows 11

O Windows é um *software* **proprietário**: o código-fonte pertence à Microsoft e o uso depende de licença. Outros sistemas conhecidos são o macOS, da Apple, e as distribuições Linux, estas de código aberto. O Windows é o mais usado em computadores de mesa.

A tabela a seguir situa as versões recentes no tempo.

| Versão | Lançamento ao público |
| --- | --- |
| Windows Vista | janeiro de 2007 |
| Windows 7 | outubro de 2009 |
| Windows 8 | outubro de 2012 |
| Windows 10 | julho de 2015 |
| Windows 11 | outubro de 2021 (anunciado em junho) |

O Windows 11 foi construído sobre a mesma base do Windows 10. Por isso, quem usa o antecessor faz uma transição suave: muda principalmente o visual e entram recursos voltados à produtividade e à segurança. O suporte gratuito ao Windows 10, com atualizações de segurança, terminou em **14 de outubro de 2025**. Depois disso, há apenas programas de atualizações estendidas. O Windows 11 recebe uma grande atualização de recursos por ano, identificada por códigos como 24H2 e 25H2.

## Principais novidades

As novidades podem ser agrupadas em visual, organização do trabalho e recursos técnicos.

### Visual e navegação

- **Menu Iniciar centralizado**: o botão Iniciar e os ícones ficam no centro da barra de tarefas (o usuário pode voltar o alinhamento para a esquerda).
- **Cantos arredondados e transparências**: janelas com bordas suaves, efeitos translúcidos e animações discretas.
- **Temas e sons novos**: aparência clara ou escura e sons de sistema mais suaves.
- **Explorador de Arquivos renovado**: ícones novos e uma barra de comandos mais enxuta.
- **Configurações reorganizadas**: o aplicativo Configurações passou a ter categorias em uma coluna lateral, com pesquisa.
- **Widgets**: painel personalizável com previsão do tempo, notícias, agenda e outros cartões, aberto por **Windows + W**.

### Organização do trabalho

- **Layouts de encaixe** (*Snap Layouts*): ao pousar o ponteiro no botão Maximizar, ou ao teclar **Windows + Z**, surgem arranjos prontos para dividir a tela entre janelas.
- **Grupos de encaixe** (*Snap Groups*): o sistema lembra as janelas arrumadas juntas e permite voltar ao conjunto de uma vez pela barra de tarefas ou pelo alternador de janelas.
- **Áreas de trabalho virtuais**: vários ambientes separados no mesmo computador, cada um com nome e papel de parede próprios. Um para o serviço e outro para os estudos, por exemplo.
- **Várias telas**: o sistema lembra a posição das janelas quando um monitor é desconectado e ligado de novo.
- **Modo Foco**: silencia notificações por um período, com cronômetro ligado ao aplicativo Relógio.
- **Integração com o Microsoft Teams**: no lançamento havia um ícone de bate-papo na barra de tarefas. Atualizações posteriores mudaram essa integração.

### Recursos técnicos

- **Sensor de Armazenamento**: remove automaticamente arquivos temporários e itens antigos da Lixeira, conforme a configuração. Não é novidade do Windows 11: já existia no Windows 10 e foi mantido.
- **Auto HDR e DirectStorage**: recursos herdados dos consoles Xbox. O primeiro amplia cores e contraste em jogos compatíveis; o segundo reduz o tempo de carregamento em unidades SSD (armazenamento de estado sólido) rápidas.
- **Energia**: opções renovadas para prolongar a bateria de notebooks.
- **Processadores ARM**: melhor suporte a essa arquitetura, comum em aparelhos leves de alta autonomia.
- **Gerenciador de Tarefas redesenhado**: visual alinhado ao sistema, modo escuro e modo de eficiência para processos.
- **Indicadores de privacidade**: um ícone na barra de tarefas mostra quando o microfone está em uso.
- **Copilot**: assistente de inteligência artificial da Microsoft. Nas primeiras versões aparecia como painel lateral; depois passou a funcionar como aplicativo.
- **Aplicativos Android**: o Windows 11 chegou a executá-los por um subsistema próprio, mas a Microsoft **encerrou esse suporte em março de 2025**.

> [!pegadinha] Novidade que saiu de cena
> Uma questão antiga pode apresentar o suporte a aplicativos Android como recurso do Windows 11. Ele existiu, mas foi descontinuado.

## Requisitos mínimos

Para instalar o Windows 11, o computador precisa atender a um piso de *hardware* mais exigente que o do Windows 10. A tabela reúne os itens oficiais.

| Item | Exigência mínima |
| --- | --- |
| Processador | 64 bits compatível, 1 GHz ou mais, 2 ou mais núcleos |
| Memória RAM | 4 GB |
| Armazenamento | 64 GB ou mais |
| Firmware | UEFI com Inicialização Segura |
| Chip de segurança | TPM versão 2.0 |
| Vídeo e tela | DirectX 12 com driver WDDM 2.0; tela 720p acima de 9 polegadas |

O **UEFI** é o *firmware* moderno que inicia a máquina, substituto da antiga BIOS. A **Inicialização Segura** só permite carregar programas de partida assinados e confiáveis. O **TPM** (*Trusted Platform Module*) é um componente que guarda chaves de criptografia de forma protegida.

Exemplo: um computador antigo de uma seção administrativa tem processador de 32 bits e 8 GB de memória. Ele não recebe o Windows 11, mesmo com memória de sobra, porque o sistema **não tem versão de 32 bits**. Programas de 32 bits, porém, continuam funcionando no sistema de 64 bits.

A configuração inicial do **Windows 11 Home** exige conexão com a internet e **conta Microsoft**. A mesma exigência vale para o Pro configurado para uso pessoal.

> [!bizu] Os números do mínimo
> Pense em "1, 2, 4, 64": **1** GHz, **2** núcleos, **4** GB de memória e **64** GB de armazenamento. Some TPM **2.0** e arquitetura de **64** bits.

## Edições

A **edição** é o pacote de recursos licenciado. A base é a mesma; mudam as ferramentas disponíveis. A tabela compara as duas edições mais cobradas.

| Aspecto | Home | Pro |
| --- | --- | --- |
| Público | doméstico | profissionais e pequenas empresas |
| Criptografia BitLocker completa | não (há criptografia do dispositivo em aparelhos compatíveis) | sim |
| Editor de Política de Grupo | não | sim |
| Máquinas virtuais com Hyper-V | não | sim |
| Receber conexão de Área de Trabalho Remota | não (apenas conecta a outro PC) | sim |
| Memória e processadores | até 128 GB e 1 processador físico | até 2 TB e 2 processadores físicos |

O **modo S** é uma configuração restrita do Windows 11 Home, que só instala aplicativos da Microsoft Store e usa o Edge como navegador. É possível sair dele, mas não voltar depois.

Há ainda edições para necessidades específicas:

- **Pro para Estações de Trabalho**: máquinas de alto desempenho, com mais memória e processadores;
- **Enterprise**: grandes organizações, com recursos avançados de gerenciamento e segurança, licenciada por volume;
- **Education**: instituições de ensino;
- **SE**: versão simplificada para escolas;
- **IoT Enterprise**: equipamentos dedicados, como terminais de atendimento.

> [!pegadinha] Home não é Pro
> Itens como BitLocker completo, Política de Grupo, Hyper-V e hospedagem de Área de Trabalho Remota são do **Pro** para cima. Desconfie de afirmativa que os atribua à edição Home.

## Mapa da seção

O quadro abaixo reúne as ideias centrais.

| Tema | Ideia central |
| --- | --- |
| Sistema operacional | liga usuário, programas e *hardware* |
| Núcleo e drivers | o núcleo gerencia recursos; o driver traduz ordens ao dispositivo |
| Novidades | Iniciar centralizado, widgets, layouts de encaixe, áreas virtuais |
| Requisitos | 64 bits, 2 núcleos, 4 GB, 64 GB, UEFI, TPM 2.0 |
| Edições | Pro acrescenta BitLocker, Política de Grupo, Hyper-V e acesso remoto |

### Para fixar
- O núcleo (*kernel*) é o componente do sistema operacional que gerencia os recursos do computador.
- O driver faz a comunicação entre o sistema operacional e um dispositivo específico.
- O Windows 11 foi lançado em outubro de 2021 e parte da mesma base do Windows 10.
- O mínimo exige processador de 64 bits com 1 GHz e 2 núcleos, 4 GB de RAM e 64 GB de armazenamento.
- UEFI com Inicialização Segura e TPM 2.0 são requisitos, e não há versão de 32 bits do Windows 11.
- Os layouts de encaixe são acionados pelo botão Maximizar ou por Windows + Z.
- A edição Home não traz Política de Grupo, Hyper-V nem BitLocker completo.
- O suporte a aplicativos Android no Windows 11 foi encerrado em 2025.
