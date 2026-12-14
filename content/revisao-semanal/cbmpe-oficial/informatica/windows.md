---
tema: "informatica/windows"
titulo: "Windows 11"
disciplina: "informatica"
paginas: 2.85
secoes: ["informatica/windows-prompt-comando", "informatica/windows-janelas-explorador", "informatica/windows-arquivos-pastas", "informatica/windows-configuracoes-dispositivos-personalizacao", "informatica/windows-configuracoes-sistema", "informatica/windows-area-trabalho", "informatica/windows-menu-iniciar", "informatica/windows-painel-controle", "informatica/windows-configuracoes-contas-privacidade", "informatica/windows-ferramentas-sistema", "informatica/windows-administracao-seguranca", "informatica/windows-utilitarios", "informatica/windows-introducao"]
---
```mapa
Windows 11
- Prompt de Comando → 1
  - rd /s apaga pasta com conteúdo !cai
  - > substitui, >> acrescenta !pegadinha
  - del não usa a Lixeira
- Atalhos → 2
  - Win+E Explorador, Win+L bloqueia !decorar
  - Ctrl+Shift+Esc Gerenciador de Tarefas
- Arquivos e pastas → 3
  - arrastar: mesma unidade move, outra copia !cai
  - Shift+Delete sem Lixeira
- Configurações e Painel → 4
  - suspender: RAM; hibernar: disco
  - Painel de Controle continua no 11
- Ferramentas e segurança → 5
  - UAC pede autorização
  - Restauração do Sistema não volta documentos !pegadinha
- Utilitários → 6
  - WordPad saiu no 24H2
  - InPrivate não é anonimato
- Área de trabalho e contas → 7, 8
  - Maximizar mostra layouts de encaixe
  - padrão não instala para todos !cai
```

### Prompt de Comando (cmd) !wide
| Comando | Faz |
|---|---|
| `dir` / `cd` / `md` / `rd` | lista o conteúdo / muda de pasta (`cd ..` sobe um nível) / cria pasta / remove pasta **vazia**; `rd /s` remove a pasta **com todo o conteúdo** (o antigo `deltree` não existe mais) |
| `copy` / `xcopy` / `robocopy` | copia arquivos / copia pastas e subpastas / cópia robusta (espelhamento, *backup*) |
| `move` / `ren` / `del` | move / renomeia (sem mudar de pasta) / apaga **arquivos** (não pastas) **sem passar pela Lixeira** |
| `ipconfig /all` | configuração de rede: IP, MAC (endereço físico da placa), DNS; `/flushdns` limpa o cache de nomes |
| `ping` / `tracert` | testa se outro computador responde / mostra a **rota** (saltos) até ele |
| `nslookup` / `netstat` | consulta o DNS (nome → IP) / lista conexões e portas em uso |
| `tasklist` / `taskkill` | lista processos / encerra processo (`taskkill /im notepad.exe /f`) |
| `chkdsk` / `sfc /scannow` | verifica o disco (`/f` corrige) / verifica e repara arquivos do sistema (como administrador) |
| `cls` / `exit` | limpa a tela / fecha o prompt (`md` e `mkdir` são o mesmo comando) |
| Executar (`Win+R`) | `taskmgr` Gerenciador de Tarefas · `control` Painel de Controle · `taskschd.msc` Agendador de Tarefas · `devmgmt.msc` Gerenciador de Dispositivos · `services.msc` Serviços · `regedit` Registro · `cleanmgr` Limpeza de Disco · `dfrgui` Desfragmentar |

`comando /?` mostra a ajuda. **Redirecionamento**: `>` grava a saída num arquivo **substituindo** o conteúdo (`dir > lista.txt`); `>>` **acrescenta** ao final; a barra vertical (*pipe*) envia a saída de um comando para outro; `&&` roda o segundo só se o primeiro der certo.

### Atalhos do Windows 11 !cai !wide
| Atalho | Efeito | Atalho | Efeito |
|---|---|---|---|
| `Win` ou `Ctrl+Esc` | menu Iniciar | `Win+E` | Explorador de Arquivos |
| `Win+D` | mostra a área de trabalho | `Win+L` | bloqueia sem fechar os programas |
| `Win+I` | Configurações | `Win+X` | menu de link rápido (ferramentas administrativas) |
| `Win+S` | pesquisa | `Win+Tab` | visão de tarefas (janelas e áreas virtuais) |
| `Win+Ctrl+D` | nova área de trabalho virtual | `Win+A` / `Win+N` | configurações rápidas / notificações e calendário |
| `Win+V` | histórico da área de transferência (até 25 itens) | `Win+Z` | layouts de encaixe (dividir a tela) |
| `Win+Shift+S` | captura uma região da tela | `Win+Print Screen` | salva a tela inteira em arquivo |
| `Ctrl+Shift+Esc` | Gerenciador de Tarefas | `Alt+F4` | fecha a janela |
| `Win+P` | projetar: só PC, duplicar, estender, só 2ª tela | `Alt+Enter` | Propriedades do item |
| `Alt+Tab` | alterna janelas (solte para escolher) | `Ctrl+Alt+Tab` | alternador **fixo** na tela (setas e `Enter`) |

No Explorador: `Ctrl+T` nova guia; `Alt+D` ou `Ctrl+L` barra de endereço; `Ctrl+E` pesquisa (na pasta e subpastas); `Alt+P` painel de visualização e `Alt+Shift+P` de detalhes; `F2` renomeia; `Ctrl+Shift+N` nova pasta; `Shift`+clique seleciona um intervalo e **`Ctrl`+clique**, itens **alternados**.

### Arquivos, pastas e atalhos
**Arrastar sem tecla**: na **mesma unidade**, move; entre **unidades diferentes**, copia. Com tecla: `Ctrl` copia, `Shift` move, `Alt` cria atalho. **Shift+Delete** exclui sem passar pela Lixeira (e `Ctrl+Z` não desfaz); exclusão em *pendrive* ou unidade de rede também é, em regra, definitiva. **Para a Lixeira**: `Delete`, `Ctrl+D`, botão direito > Excluir ou arrastar até ela. Nomes não aceitam `\ / : * ? " < >` nem a barra vertical, e são **reservados** CON, PRN, AUX, NUL, COM1 a COM9 e LPT1 a LPT9. Na pesquisa, `*` vale vários caracteres e `?`, um. **Atalho** é arquivo `.lnk` com seta no ícone que só aponta para o destino: excluí-lo não apaga o arquivo nem desinstala o programa.

### Configurações e Painel de Controle
**Configurações** (`Win+I`) convive com o **Painel de Controle** (`control`). Rede **pública** deixa o PC menos visível; **privada** permite compartilhar. Conta **padrão** tem menos privilégios que a de administrador. **Escala** muda o tamanho dos elementos; **resolução**, a quantidade de pixels. **Suspender** guarda o trabalho na RAM; **hibernar** grava no disco. **Restaurar o PC** reinstala o Windows, mantendo ou não os arquivos pessoais. No Painel, Sistema e Segurança reúne Firewall, energia e BitLocker; Programas e Recursos desinstala.

### Ferramentas e segurança do sistema
**Desfragmentar** serve ao HD. **Firewall** filtra o tráfego de rede; o **Microsoft Defender** é o antivírus. **UAC** (Controle de Conta de Usuário) pede autorização para mudanças no sistema. **Restauração do Sistema** volta arquivos e ajustes do sistema a um ponto anterior, **sem** recuperar documentos. **Modo de Segurança** carrega só o essencial. **BitLocker** criptografa a unidade inteira. **FAT32** (sistema de arquivos antigo, comum em *pendrives*) não aceita arquivo de 4 GB ou mais; o NTFS (sistema de arquivos padrão do Windows) aceita. O **Agendador de Tarefas** roda ações sozinho: **gatilho** (quando: horário, logon, evento) + **ação** (o quê: programa ou *script*). A **Área Restrita** (*Sandbox*) é um Windows temporário em máquina virtual (**virtualização**: um computador simulado dentro do real, ativada no UEFI) para testar arquivos suspeitos; ao fechar, tudo se apaga (recurso das edições Pro e superiores, que também trazem o Hyper-V, o virtualizador da Microsoft).

### Utilitários e requisitos !cai
**Bloco de Notas** edita texto sem formatação (`.txt`); o **WordPad** saiu na versão **24H2** do Windows 11 (atualização do 2º semestre de 2024) e o **Paint 3D** foi descontinuado em 2024. **Sistema operacional** é o programa que administra a máquina e serve de base aos outros; **utilitário** é o programa de manutenção e apoio (limpeza, compactação, antivírus). A **Microsoft Store** é a loja oficial de aplicativos; também se instala por `.exe` ou `.msi`. **OneDrive**: nuvem com sincronização e 5 GB grátis. **Edge** (motor Chromium) é o navegador padrão; o **InPrivate** não guarda histórico local, mas não dá anonimato. O Windows 11 exige processador de **64 bits**, 4 GB de RAM, 64 GB de disco e **TPM 2.0** (chip de segurança).

### Área de trabalho e barra de tarefas
No Windows 11 os ícones da **barra de tarefas** ficam **centralizados** por padrão e podem ser alinhados à esquerda (Personalização > Barra de tarefas). O grupo de ícones de rede, volume e bateria abre as **Configurações rápidas** (`Win+A`: Wi-Fi, Bluetooth, modo avião, brilho). Pousar o ponteiro no botão **Maximizar** (ou `Win+Z`) mostra os **layouts de encaixe**, arranjos para dividir a tela. Botão direito na área de trabalho > **Exibir**: ícones grandes, médios ou pequenos, organizar automaticamente, alinhar à grade, mostrar ou ocultar ícones (não apaga nada); **Classificar por** muda a ordem.

### Contas, entrada e atualização !cai
**Administrador** instala programas, muda ajustes do sistema e gerencia contas; **usuário padrão** usa programas e ajusta o próprio **perfil** (área de trabalho, documentos e preferências próprios, em `C:\Users\nome`). Conta **local** existe só no PC; conta **Microsoft** (e-mail) sincroniza e dá acesso à loja e ao OneDrive. **Windows Hello** (Contas > Opções de entrada): entrada por **biometria** (rosto, digital) ou **PIN**, que só vale naquele aparelho. **Bloqueio dinâmico** bloqueia o PC quando o celular pareado por Bluetooth se afasta. **Windows Update** instala atualizações **de qualidade** (mensais, corrigem falhas) e **de recursos** (anuais, novidades).

### Quadro: onde fica cada ajuste
| Caminho | O que se ajusta |
|---|---|
| Configurações > Sistema > Tela | **vídeo**: resolução, escala, vários monitores, taxa de atualização |
| Configurações > Rede e internet | Wi-Fi, **VPN** (rede privada virtual: túnel cifrado até a rede da organização), proxy, rede pública ou privada |
| Configurações > Contas | contas, Opções de entrada (Hello, PIN, bloqueio dinâmico) |
| Configurações > Aplicativos | instalar, desinstalar, limitar a instalação à Microsoft Store |
| Painel de Controle (8 categorias) | Sistema e Segurança · Rede e Internet · Hardware e Sons · Programas · Contas de Usuário · Aparência e Personalização · Relógio e Região · Facilidade de Acesso |
| Painel > Rede e Internet > **Opções da Internet** | ajustes herdados do Internet Explorer: página inicial, cookies, segurança, proxy |
| Painel > Sistema e Segurança > **Ferramentas do Windows** | pasta dos utilitários administrativos (antigas Ferramentas Administrativas) |

### Não confunda
- **> × >>**: `>` grava a saída substituindo o arquivo; `>>` acrescenta ao final.
- **rd × del**: `rd` remove pasta (só vazia, salvo `rd /s`); `del` apaga arquivos, nunca pastas, e sem Lixeira.
- **ping × tracert**: ping só testa se o destino responde; tracert mostra cada salto do caminho.
- **Arrastar na mesma unidade × entre unidades**: na mesma, move; entre unidades, copia.
- **Suspender × hibernar**: suspender mantém o estado na RAM (precisa de energia); hibernar grava no disco e desliga.
- **Restauração do Sistema × Restaurar o PC**: a primeira volta o sistema a um ponto anterior; a segunda reinstala o Windows.
- **Exibir × Classificar por** (área de trabalho): Exibir muda tamanho e disposição dos ícones; Classificar muda a ordem.
- **Firewall × antivírus**: firewall controla o tráfego da rede; antivírus detecta e remove programas maliciosos.
