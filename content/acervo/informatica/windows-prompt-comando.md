---
id: "informatica/windows-prompt-comando"
titulo: "Prompt de Comando no Windows 11"
objetivo: "Reconhecer os comandos do Prompt de Comando para arquivos, rede e processos no Windows 11."
materias: ["informatica"]
base: [{"complemento": "inf-navegadores-cmd-perifericos.md", "parte": "2. Prompt de Comando (CMD) no Windows 11"}]
edital: ["geral:6.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-53"
fontes: ["KUROSE, James F.; ROSS, Keith W. Redes de Computadores e a Internet: Uma Abordagem Top-Down. 8. ed. São Paulo: Pearson, 2021. · Pearson · consultado em 2026-10-31", "TANENBAUM, Andrew S.; WETHERALL, David J. Redes de Computadores. 5. ed. São Paulo: Pearson, 2011. · Pearson · consultado em 2026-10-31"]
notas: ""
costura: "feita"
origem: [{"trecho": "informatica/c01/s01", "partes": ["Prompt de Comando no Windows 11"]}]
blocos: [{"titulo": "O que é e como abrir", "trecho": "informatica/c01/s01"}, {"titulo": "Arquivos e pastas", "trecho": "informatica/c01/s01"}, {"titulo": "Redirecionamento e encadeamento", "trecho": "informatica/c01/s01"}, {"titulo": "Utilitários de Diagnóstico de Rede", "trecho": "informatica/c01/s01"}, {"titulo": "Processos e sistema", "trecho": "informatica/c01/s01"}, {"titulo": "Atalhos de \"Executar\" (Win + R) que abrem ferramentas", "trecho": "informatica/c01/s01"}]
---
O Prompt de Comando permite operar o Windows digitando instruções, sem usar o mouse. Ele é útil para tarefas repetitivas, para diagnosticar a rede e para administrar processos. As provas apresentam um comando e perguntam o que ele faz, ou descrevem uma tarefa e pedem o comando certo.

> [!objetivos]
> - Abrir o Prompt de Comando e pedir ajuda sobre um comando.
> - Usar os comandos de arquivos e pastas, inclusive com curingas.
> - Redirecionar e encadear a saída de comandos.
> - Reconhecer os utilitários de rede e de processos.
## O que é e como abrir

O **Prompt de Comando** (`cmd.exe`) é o **interpretador de comandos** do Windows: o usuário digita instruções de texto e o sistema as executa. Para abrir: **Win + R**, digitar `cmd` e **Enter**; ou pesquisar "Prompt de Comando" no menu **Iniciar**. Para executar **como administrador**: botão direito > **Executar como administrador** (ou **Ctrl + Shift + Enter** ao abrir pela pesquisa do Iniciar).

No Windows 11 o Prompt de Comando costuma abrir dentro do **Terminal do Windows** (um aplicativo que reúne abas de Prompt de Comando, PowerShell etc.), mas o interpretador continua sendo o `cmd`.

**Regras gerais:**

- Os comandos **não diferenciam maiúsculas de minúsculas** (`DIR` = `dir`);
- Ajuda de qualquer comando: **`comando /?`** (ex.: `copy /?`) ou **`help`** para a lista geral;
- **Setas ↑ / ↓** repetem comandos digitados. **Tab** completa nomes de pastas e arquivos. **Ctrl + C** interrompe o comando em execução. **`cls`** limpa a tela. **`exit`** fecha o prompt;
- Caminhos com **espaços** vão entre **aspas**: `cd "C:\Meus Documentos"`.

## Arquivos e pastas

*Tabela 5: Descrição operacional.*
| Comando | Função | Parâmetros e exemplos |
|---|---|---|
| **`dir`** | **Lista** arquivos e pastas | `/a` (inclui ocultos) · `/s` (subpastas) · `/b` (só os nomes) · `/p` (pausa por página) · `/w` (várias colunas) · `/o:n` (ordena por nome) |
| **`cd`** (ou `chdir`) | **Muda** de pasta | `cd ..` (sobe um nível) · `cd \` (vai à raiz) · **`cd /d D:\pasta`** (muda também de **unidade**) |
| **`md`** (ou `mkdir`) | **Cria** pasta | `md Relatorios` |
| **`rd`** (ou `rmdir`) | **Remove** pasta | `rd pasta` (só se estiver **vazia**) · **`rd /s pasta`** remove a pasta **com todo o conteúdo** · `/q` não pede confirmação |
| **`copy`** | **Copia** arquivos | `copy a.txt D:\backup` · `/y` (sobrescreve sem perguntar) |
| **`xcopy`** | Copia **pastas e subpastas** | `xcopy origem destino /e /i /y` |
| **`robocopy`** | Cópia **robusta** (espelhamento, backup) | `robocopy origem destino /e` |
| **`move`** | **Move** arquivos ou pastas | `move a.txt D:\arquivo` |
| **`ren`** (ou `rename`) | **Renomeia** (não muda de pasta) | `ren velho.txt novo.txt` |
| **`del`** (ou `erase`) | **Exclui arquivos** (não remove pastas) | `/f` (força somente-leitura) · `/s` (subpastas) · `/q` (silencioso) |
| **`type`** | **Mostra** o conteúdo de um arquivo de texto | `type nota.txt` |
| **`tree`** | Mostra a **estrutura de pastas** em árvore | `tree /f` (inclui arquivos) |
| **`attrib`** | Exibe/altera **atributos** | `attrib +r arq.txt` (somente leitura) · `-r` · `+h` (oculto) · `+s` (sistema) |

> [!atencao] Comando Inexistente no Windows Moderno
> o **`DELTREE`** era do MS-DOS e do Windows 9x. **Não existe** no Windows 11 (nem desde o Windows NT/2000). Para apagar uma pasta com tudo dentro, use **`rd /s`** (ou `rmdir /s`). Se algum material de estudo listar `DELTREE` como comando atual, ele está **desatualizado**.

> [!atencao] Exclusão Permanente no Prompt
> `del` e `rd /s` **não enviam para a Lixeira**: a exclusão é definitiva. Em prova, "exclui permanentemente, sem passar pela Lixeira" é uma afirmação correta para esses comandos no Prompt.

**Curingas (*wildcards*)**: **`*`** substitui **vários** caracteres; **`?`** substitui **um** caractere.

- `dir *.txt` lista todos os arquivos terminados em `.txt`;
- `dir ?ota.txt` lista `nota.txt`, `rota.txt`, `mota.txt` etc. (uma letra qualquer no lugar do `?`), mas **não** `protota.txt`;
- `del rel*.docx` apaga todos os arquivos `.docx` cujo nome **começa** com `rel`.

> [!pegadinha] rd sem /s
> O comando rd sozinho só remove pasta vazia. Para apagar a pasta com tudo o que há dentro, é preciso rd /s. Também não existe deltree no Windows atual.

## Redirecionamento e encadeamento

*Tabela 6: Descrição operacional.*
| Símbolo | Significado | Exemplo |
|---|---|---|
| **`>`** | Envia a saída para um arquivo (**sobrescreve**) | `dir > lista.txt` |
| **`>>`** | Envia a saída para um arquivo (**acrescenta** ao final) | `echo fim >> lista.txt` |
| **`<`** | Lê a **entrada** de um arquivo | `sort < nomes.txt` |
| **Barra vertical** (pipe) | Passa a saída de um comando como entrada do próximo | Encadear ipconfig e find |
| **`&`** | Executa um comando **e depois** o outro | `cd .. & dir` |
| **`&&`** | Executa o segundo **só se o primeiro der certo** | `md teste && cd teste` |

## Utilitários de Diagnóstico de Rede
```mermaid Hierarquia de comandos de diagnostico de redes no Prompt
flowchart TD
    CMD["Diagnóstico de Rede no CMD"] --> IP["ipconfig /all: Mostra IP, Máscara, Gateway e MAC"]
    CMD --> Teste["ping: Testa Conectividade com Pacotes ICMP"]
    CMD --> Rota["tracert: Mapeia Saltos de Roteadores até o Destino"]
    CMD --> Nomes["nslookup: Consulta Servidores DNS"]
    CMD --> Portas["netstat -ano: Exibe Portas Abertas e Conexões Ativas"]
```


*Tabela 7: Descrição operacional.*
| Comando | Função | Parâmetros |
|---|---|---|
| **`ipconfig`** | Mostra a **configuração de IP** | `/all` (detalhes: MAC, DNS, DHCP) · `/release` (libera o IP) · `/renew` (renova) · **`/flushdns`** (limpa o cache DNS) |
| **`ping`** | **Testa a conectividade** com um host (envia pacotes ICMP) | `ping 8.8.8.8` · **`-t`** (contínuo) · **`-n 10`** (10 pacotes) |
| **`tracert`** | Mostra a **rota** (saltos) até o destino | `tracert www.gov.br` |
| **`nslookup`** | **Consulta DNS** (nome → IP) | `nslookup www.gov.br` |
| **`netstat`** | **Conexões** de rede e portas em uso | `-a` (todas) · `-n` (numérico) · `-o` (mostra o PID) · `-b` (programa) |
| **`getmac`** | Mostra o endereço **MAC** | |
| **`hostname`** | Mostra o **nome** do computador | |

## Processos e sistema

*Tabela 8: Descrição operacional.*
| Comando | Função | Exemplo |
|---|---|---|
| **`tasklist`** | **Lista** os processos em execução | |
| **`taskkill`** | **Encerra** processos | `taskkill /pid 1234 /f` · `taskkill /im notepad.exe /f` (`/f` força. `/im` = nome da imagem) |
| **`chkdsk`** | **Verifica o disco** (precisa ser **administrador**) | `chkdsk C: /f` (corrige erros) · `/r` (procura setores defeituosos) |
| **`sfc /scannow`** | **Verifica e repara arquivos do sistema** protegidos | (administrador) |
| **`dism`** | Repara a **imagem** do Windows | `dism /online /cleanup-image /restorehealth` |
| **`shutdown`** | Desliga/reinicia | `/s` desliga · `/r` reinicia · `/t 60` espera 60 s · **`/a` cancela** · `/l` encerra a sessão |
| **`systeminfo`** | Informações do **sistema** (versão, memória, hotfixes) | |
| **`whoami`** | Mostra o **usuário** atual | |
| **`ver`** | Mostra a **versão** do Windows | |
| **`date`** / **`time`** | Mostram/alteram data e hora | |
| **`echo`** | Exibe texto | `echo Olá` |
| **`title`** / **`color`** | Mudam título e cores da janela | |
| **`format`** | **Formata** uma unidade (apaga tudo!) | `format D: /fs:ntfs` |
| **`diskpart`** | Gerencia **discos e partições** (interativo) | |

## Atalhos de "Executar" (Win + R) que abrem ferramentas

*Tabela 9: Descrição operacional.*
| Digite | Abre |
|---|---|
| `cmd` | Prompt de Comando |
| `control` | **Painel de Controle** |
| `appwiz.cpl` | Programas e Recursos (desinstalar programas) |
| `ncpa.cpl` | Conexões de Rede |
| `devmgmt.msc` | **Gerenciador de Dispositivos** |
| `diskmgmt.msc` | Gerenciamento de Disco |
| `services.msc` | Serviços |
| `taskmgr` | Gerenciador de Tarefas (também **Ctrl + Shift + Esc**) |
| `msinfo32` | Informações do Sistema |
| `regedit` | Editor do Registro |



> [!bizu]
> O utilitário `ping` envia pacotes de eco do protocolo ICMP (Internet Control Message Protocol). O parâmetro `-t` dispara requisições contínuas até ser interrompido manualmente pelo comando Ctrl + C.

## Mapa da seção

A tabela reúne os comandos mais cobrados.

| Comando | Função |
| --- | --- |
| dir, cd, md, rd /s | Listar, mudar de pasta, criar e remover pasta com conteúdo |
| copy, xcopy, robocopy, move, ren, del | Copiar, mover, renomear e apagar arquivos |
| ipconfig /all, ping, tracert, nslookup, netstat | Diagnóstico de rede |
| tasklist, taskkill | Listar e encerrar processos |
| chkdsk, sfc /scannow | Verificar disco e reparar arquivos do sistema |

### Para fixar

- O comando seguido de /? mostra a ajuda dele.
- rd /s remove uma pasta com todo o conteúdo, e o antigo deltree não existe no Windows 11.
- O sinal > grava a saída num arquivo, substituindo o conteúdo, e >> acrescenta ao final.
- A barra vertical | envia a saída de um comando para outro.
- ping testa a comunicação com outro computador, e tracert mostra o caminho até ele.
- Arquivos apagados com del não vão para a Lixeira.