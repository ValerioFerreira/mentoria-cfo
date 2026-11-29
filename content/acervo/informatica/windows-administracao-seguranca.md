---
id: "informatica/windows-administracao-seguranca"
titulo: "Windows 11: usuários, segurança, backup e recursos avançados"
objetivo: "Administrar contas, cópias de segurança, inicialização, discos e criptografia no Windows 11 e dominar os principais atalhos."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "170-186"}]
edital: ["geral:6.3", "geral:4.1", "geral:4.3", "pcpe:1.3", "pcpe:3.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24", "Deprecated features in the Windows client — https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features — consultado em 2026-11-24"]
notas: "Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta. Material-base manda usar F8 no Modo de Segurança e o caminho de backup do Windows 10; corrigidos."
---

Administrar o Windows 11 é decidir **quem** pode fazer o quê, **proteger** os dados contra perda e acesso indevido e **preparar discos** e a inicialização do computador. As questões costumam comparar tipos de conta, recursos de recuperação e sistemas de arquivos, além de cobrar atalhos de teclado.

> [!objetivos]
> - Diferenciar contas, privilégios, permissões e o Controle de Conta de Usuário.
> - Escolher o recurso de cópia ou restauração adequado.
> - Reconhecer o modo de segurança, a formatação, as partições e os sistemas de arquivos.
> - Explicar o BitLocker, a Área Restrita e a pasta AppData.
> - Dominar os principais atalhos.

## Usuários e permissões

Cada pessoa pode ter uma **conta**, com área de trabalho, documentos e preferências separados. Quanto ao poder, há dois tipos principais.

| Tipo | Pode | Não pode |
| --- | --- | --- |
| Administrador | instalar programas, mudar ajustes do sistema, gerenciar contas | não há restrição relevante, após a confirmação exigida |
| Usuário padrão | usar programas e ajustar o próprio perfil | alterar o que afeta o sistema ou outros usuários sem credencial de administrador |

Quanto à identificação, a **conta local** existe só no computador, e a **conta Microsoft**, ligada a um e-mail, sincroniza preferências e arquivos e dá acesso a serviços como a loja e o OneDrive.

A gestão é feita em **Configurações > Contas** e também em ferramentas como o **Gerenciamento do Computador** (`compmgmt.msc`) e a janela `netplwiz`. Em organizações, as contas costumam ser administradas de forma central, por **domínio** (Active Directory) ou pela identidade em nuvem Microsoft Entra ID.

### Permissões e Controle de Conta de Usuário

Em unidades **NTFS**, o botão direito > **Propriedades > Segurança** define quem pode **ler**, **gravar**, **modificar**, **executar** ou ter **controle total** sobre arquivos e pastas. Essas listas de permissões podem ser **herdadas** da pasta superior.

O **Controle de Conta de Usuário** (**UAC**) pede confirmação antes de mudanças que exigem privilégio. O administrador confirma com um clique; o usuário padrão precisa informar a credencial de um administrador. Um **controle deslizante** com quatro níveis vai de **sempre notificar** a **nunca notificar**. O nível intermediário superior é o padrão: avisa quando um aplicativo tenta alterar o computador.

Exemplo: o assistente Gonçalo, usuário padrão, tenta instalar um programa de mapas. O UAC pede a senha do administrador da seção. Sem ela, a instalação não prossegue.

> [!pegadinha] UAC não é antivírus
> O UAC **pede autorização** para alterações. Ele não examina arquivos nem remove programas maliciosos.

### Configurações básicas e privilégio

Nem todo ajuste exige administrador. As configurações básicas do ambiente, como **resolução da tela**, **cores**, **fontes**, **aparência**, **plano de fundo**, **protetor de tela** e escolha de **impressora** padrão, ficam no aplicativo Configurações e, em geral, valem para o perfil de quem as altera. Já instalar um driver, criar contas ou mudar a hora do sistema costuma pedir autorização. A organização pode bloquear ajustes por **Política de Grupo**, disponível para edição nas versões Pro e superiores.

Uma pasta compartilhada em rede combina duas camadas: a permissão do **compartilhamento** e a permissão **NTFS**. Vale a combinação mais restritiva. Por isso, liberar o compartilhamento não basta quando a permissão da pasta nega o acesso.

Exemplo: duas colegas usam o mesmo computador. Cada uma escolhe seu plano de fundo e não vê os documentos da outra. Uma pasta comum, criada pelo administrador com permissão de leitura para ambas, serve para os modelos de ofício.

## Área Restrita (Windows Sandbox)

A **Área Restrita do Windows** é um ambiente **isolado e temporário**: um Windows leve, em máquina virtual, para abrir arquivos suspeitos ou testar programas. **Ao fechar a janela, tudo o que foi feito ali é descartado**, e o sistema principal não é alterado.

- disponível nas edições **Pro, Enterprise e Education**, não na Home;
- precisa de **virtualização** ativada no UEFI/BIOS;
- é ligada em **Recursos do Windows** (recursos opcionais).

Exemplo: antes de instalar um conversor de origem duvidosa, a analista Hortência o testa na Área Restrita. Fechada a janela, nada permanece.

Para ligá-la, o usuário marca o recurso, confirma e reinicia o computador; depois ele aparece no menu Iniciar. A Área Restrita parte de uma instalação limpa, sem os programas do computador principal. Para analisar um arquivo, é preciso copiá-lo para dentro dela. Ela reduz o risco, mas não dispensa antivírus nem cautela.

## Backup e restauração

**Backup** é a cópia de segurança guardada **em local diferente do original**, como disco externo, servidor ou nuvem, para que o mesmo incidente não atinja as duas versões. Deve ser **periódico** e conferido: cópia que nunca foi restaurada pode falhar.

Quanto ao conteúdo, a cópia **completa** leva tudo; a **incremental** leva o que mudou desde o último backup de qualquer tipo; a **diferencial**, o que mudou desde o último completo.

| Recurso | O que protege | Observação |
| --- | --- | --- |
| Histórico de Arquivos | versões de arquivos pessoais | grava em unidade externa ou de rede |
| Backup e Restauração (Windows 7) | arquivos e **imagem do sistema** | ferramenta antiga, no Painel de Controle |
| Backup do Windows | pastas no OneDrive, aplicativos e preferências | usa conta Microsoft |
| OneDrive | sincroniza arquivos na nuvem | versões e lixeira por prazo |
| Restauração do Sistema | arquivos do sistema, drivers, programas e Registro | não é backup de documentos |
| Unidade de recuperação | pendrive para reparar ou reinstalar | usado quando o PC não inicia |

A **Restauração do Sistema** volta a um **ponto de restauração**, criado automaticamente (por exemplo, antes de certas instalações) ou à mão. Documentos, fotos e outros **arquivos do usuário ficam como estão**. Já o que foi instalado depois do ponto, como um driver ou um programa, pode desaparecer. A restauração pode ser desfeita.

Para recuperar dados, segue-se o método usado na cópia: versões pelo Explorador ou pelo Histórico de Arquivos, arquivos excluídos pela Lixeira ou pela lixeira do serviço de nuvem, imagem pelo ambiente de recuperação. Boas práticas pedem **mais de uma cópia**, em **meios diferentes**, uma delas fora do local.

> [!pegadinha] Ponto de restauração não guarda documentos
> Um relatório apagado **não volta** pela Restauração do Sistema. Ele depende de Lixeira, backup ou versões.

> [!bizu] Sistema ou dados
> **Ponto de restauração** conserta o **sistema**; **backup** salva os **dados**.

## Modo de Segurança

O **Modo de Segurança** inicia o Windows apenas com **drivers e serviços essenciais**. Serve para diagnosticar falhas, remover um programa ou driver problemático. Se o defeito **não aparece** nesse modo, a causa provavelmente está em um programa, serviço ou driver que não foi carregado.

No Windows 11, chega-se a ele por **Configurações > Sistema > Recuperação > Inicialização avançada** (ou **Shift + Reiniciar**) e depois **Solução de problemas > Opções avançadas > Configurações de inicialização > Reiniciar**. A tecla correspondente escolhe a variante.

| Opção | Tecla | Característica |
| --- | --- | --- |
| Modo de Segurança | 4 ou F4 | básico, sem rede |
| Com Rede | 5 ou F5 | inclui drivers e serviços de rede |
| Com *Prompt* de Comando | 6 ou F6 | abre a linha de comando no lugar da interface comum |

A antiga tecla **F8** durante a partida, comum em versões antigas, não funciona por padrão. Também é possível marcar a inicialização segura na ferramenta **Configuração do Sistema** (`msconfig`).

## Discos: partições, formatação e sistemas de arquivos

### Particionamento

**Particionar** é dividir um disco físico em áreas lógicas independentes, cada uma com aparência de unidade própria. Serve para separar sistema e dados ou instalar mais de um sistema (*dual boot*). O **Gerenciamento de Disco** (`diskmgmt.msc`) cria, exclui, reduz e estende partições e atribui letras; na linha de comando, há o `diskpart`. Alterar partições envolve risco: faça cópia antes.

### Formatação

**Formatar** é preparar uma unidade ou partição criando um **sistema de arquivos**. O conteúdo anterior deixa de estar acessível. Faz-se pelo botão direito na unidade > **Formatar** ou pelo Gerenciamento de Disco, escolhendo rótulo, sistema de arquivos e tamanho da unidade de alocação.

| Tipo | O que faz |
| --- | --- |
| Rápida | recria as estruturas do sistema de arquivos, sem varrer o disco; dados podem ser recuperáveis com programas |
| Completa | verifica setores defeituosos e apaga o conteúdo, dificultando a recuperação |

### Sistemas de arquivos

| Sistema | Uso típico | Característica marcante |
| --- | --- | --- |
| NTFS | disco do sistema | permissões, criptografia (EFS), compactação, registro de transações, arquivos muito grandes |
| FAT32 | mídias antigas e compatibilidade ampla | arquivo menor que **4 GB** |
| exFAT | pendrives e cartões grandes | supera 4 GB, compatível com vários sistemas |
| ReFS | ambientes corporativos | resistência a corrupção, em edições específicas |

Os sistemas do Linux, como ext4, não são lidos nativamente pela interface comum do Windows.

Exemplo: para levar um vídeo de 8 GB entre computadores Windows, o pendrive deve estar em **NTFS ou exFAT**. Em FAT32, a cópia falha.

## BitLocker

O **BitLocker** é a **criptografia de unidade inteira** do Windows, com algoritmo **AES** (chaves de 128 ou 256 bits). Se o notebook for furtado ou o disco removido, os dados ficam ilegíveis sem a chave. Está nas edições **Pro e superiores**; a Home pode ter a criptografia do dispositivo, mais simples, em aparelhos compatíveis.

Trabalha com o **TPM**, chip que guarda chaves e confere se a inicialização não foi adulterada. Sem TPM, pode ser configurado com senha ou chave em pendrive. Na ativação, o usuário salva a **chave de recuperação** na conta Microsoft, em arquivo ou impressa. Sem ela, um bloqueio por mudança de *hardware* pode impedir o acesso. O **BitLocker To Go** protege pendrives e discos externos com senha ou cartão inteligente.

> [!atencao] Criptografar não é copiar
> O BitLocker impede a **leitura** por estranhos. Ele não recupera arquivos apagados nem substitui o backup.

## Pasta AppData

A pasta **AppData**, **oculta**, fica no perfil de cada usuário (`C:\Users\nome\AppData`) e guarda configurações, *cache* e dados dos programas.

| Subpasta | Conteúdo |
| --- | --- |
| Local | dados presos àquele computador, como *cache* |
| LocalLow | dados de programas com permissões restritas |
| Roaming | dados que acompanham o perfil em redes de organização |

Para chegar, exibem-se os itens ocultos ou digita-se `%appdata%` (abre **Roaming**) na barra de endereços; `%localappdata%` abre **Local**. Apagar arquivos sem critério pode perder configurações ou danificar programas.

O conteúdo dessa pasta explica por que dois usuários do mesmo computador veem o mesmo programa com preferências diferentes: cada perfil tem a própria AppData. Quando um programa passa a falhar apenas para uma pessoa, o suporte costuma examinar essa área antes de reinstalá-lo. Em um *backup* completo do perfil, ela precisa ser incluída de propósito, pois a exibição normal a esconde.

## Atalhos essenciais

Os atalhos abaixo se referem à configuração em português, e alguns programas alteram o efeito das teclas.

| Atalho | Ação |
| --- | --- |
| Ctrl + C / X / V | copiar, recortar, colar |
| Ctrl + Z / Y | desfazer, refazer |
| Ctrl + A | selecionar tudo |
| Ctrl + Esc ou tecla Windows | menu Iniciar |
| Ctrl + Shift + Esc | Gerenciador de Tarefas |
| Ctrl + Alt + Del | tela de segurança |
| Alt + Tab | alternar janelas |
| Alt + F4 | fechar janela; na área de trabalho, desligar |
| Delete / Shift + Delete | Lixeira / exclusão permanente |
| F1 | ajuda |
| F2 | renomear |
| F3 | pesquisar na janela |
| F4 | lista da barra de endereços |
| F5 | atualizar |
| F6 | percorrer elementos da janela |
| F10 | ativar a barra de menus |
| F11 | tela cheia |
| Windows + D | mostrar ou ocultar a área de trabalho |
| Windows + M / Shift + M | minimizar tudo / restaurar |
| Windows + E / I / R | Explorador, Configurações, Executar |
| Windows + L | bloquear |
| Windows + P | projetar |
| Windows + A | configurações rápidas |
| Windows + Pause | Sistema, página Sobre |
| Windows + setas | encaixar, maximizar, minimizar |

**Windows + D** alterna entre mostrar a área de trabalho e devolver as janelas. **Windows + M** minimiza as janelas que aceitam o comando, e a restauração exige **Windows + Shift + M**.

## Mapa da seção

A tabela associa o problema ao recurso.

| Necessidade | Recurso |
| --- | --- |
| Autorizar mudança sensível | UAC |
| Testar arquivo suspeito | Área Restrita |
| Recuperar documento | Lixeira, backup, versões |
| Desfazer driver ou instalação | Restauração do Sistema |
| Iniciar com o mínimo | Modo de Segurança |
| Dividir o disco | Gerenciamento de Disco |
| Proteger disco furtado | BitLocker |
| Dados de programas | AppData |

### Para fixar
- O usuário padrão precisa de credencial de administrador para mudanças que afetam o sistema.
- O UAC pede autorização antes de alterações privilegiadas, e as permissões de arquivos dependem do NTFS.
- A Área Restrita descarta tudo ao ser fechada e não está na edição Home.
- Restauração do Sistema volta o sistema a um ponto anterior sem recuperar documentos apagados.
- O Modo de Segurança carrega apenas drivers e serviços essenciais, com opção de rede.
- A formatação apaga o conteúdo acessível e cria um sistema de arquivos.
- FAT32 não aceita arquivos de 4 GB ou mais, e NTFS e exFAT aceitam.
- O BitLocker criptografa a unidade inteira e exige guardar a chave de recuperação.
