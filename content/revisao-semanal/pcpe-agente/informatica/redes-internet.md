---
tema: "informatica/redes-internet"
titulo: "Redes, internet, intranet e nuvem"
disciplina: "informatica"
paginas: 3.05
secoes: ["informatica/navegadores", "informatica/internet-intranet", "informatica/modelos-osi-tcpip", "informatica/extranet-vpn", "informatica/web-deep-dark-iot-acesso", "informatica/url-http-ftp-voip", "informatica/nuvem-servicos-implantacao", "informatica/nuvem-conceitos", "informatica/ferramentas-colaborativas", "informatica/internet-conceitos-redes", "informatica/protocolos-aplicacao-email-dns", "informatica/armazenamento-nuvem"]
---
```mapa
Redes, internet e nuvem
- Navegadores → 1, 2
  - cookie é arquivo de dados, não vírus !pegadinha
  - privativa não dá anonimato !cai
  - Ctrl+Shift+T reabre a guia
- Internet × intranet → 3, 4
  - mesmos protocolos; muda quem acessa !cai
  - VPN: túnel cifrado sobre a internet
  - DMZ isola servidores públicos
- Modelos e transporte → 5
  - OSI 7 camadas; TCP/IP 4
  - TCP confiável × UDP rápido !cai
- Protocolos → 6
  - HTTP 80 × HTTPS 443 !decorar
  - POP3 baixa; IMAP sincroniza
  - DNS: nome → IP
- Web e acesso → 7
  - deep web não indexada; dark web exige Tor
  - lista de discussão chega ao e-mail de todos
- Nuvem e colaboração → 8, 9
  - IaaS, PaaS, SaaS !cai
  - escalabilidade planejada × elasticidade automática
  - sincronizar não é backup !pegadinha
```

### Dados do navegador e navegação privativa
**Cookie** é um pequeno **arquivo de dados** que o site grava no computador (login, carrinho, preferências e rastreamento); **não é vírus**. **Cache** é uma **cópia local** de partes das páginas para carregar mais rápido (`Ctrl+F5` recarrega ignorando o cache). **Histórico** é a lista de páginas visitadas (`Ctrl+H`). A **navegação privativa** (InPrivate no Edge e anônima no Chrome, `Ctrl+Shift+N`; janela privativa no Firefox, `Ctrl+Shift+P`) apaga histórico, cookies e dados de formulário **ao fechar**, mas **mantém os downloads** e **não torna o usuário anônimo** (o provedor e o site ainda veem o acesso). No Edge, os sites salvos são **favoritos**; no Chrome e no Firefox, **marcadores**. O **preenchimento automático** guarda endereços, formas de pagamento e, no **gerenciador de senhas**, as senhas (o cache não guarda senhas). **Extensões** (no Firefox, complementos) são pequenos programas que acrescentam funções ao navegador; instale só de fontes confiáveis. **Download** é baixar um arquivo da rede para o aparelho; **upload**, enviar do aparelho para a rede. **Hyperlink** (link) é o texto ou imagem que leva a outro endereço.

### Atalhos e busca na web
| Atalho | Efeito |
|---|---|
| `Ctrl+T` / `Ctrl+W` | nova guia / fecha a guia |
| `Ctrl+Shift+T` | **reabre** a última guia fechada |
| `Ctrl+N` | nova janela |
| `Ctrl+L`, `Alt+D` ou `F6` | seleciona a barra de endereços |
| `F5` / `Ctrl+F5` | atualiza / atualiza sem cache |
| `Ctrl+J` / `Ctrl+D` | downloads / adiciona aos favoritos |
| `Ctrl+Shift+Del` | limpa os dados de navegação |

**Busca**: `"aspas"` exigem a expressão exata; o sinal de menos exclui um termo (`funcionário -carnaval`); `site:gov.br` restringe a um domínio; `filetype:pdf`, ao tipo de arquivo.

### Internet, intranet e extranet !cai !wide
| Rede | Quem acessa | Tecnologia |
|---|---|---|
| **Internet** | qualquer pessoa: rede **pública** e mundial, de alcance WAN (rede de longa distância) | pilha TCP/IP (*Transmission Control Protocol/Internet Protocol*): HTTP, HTTPS, DNS, SMTP |
| **Intranet** | só os membros de **uma instituição**: rede **privada** e interna | **a mesma** da internet (páginas, protocolos, navegador); pode ficar isolada ou ligada à internet por firewall |
| **Extranet** | **parceiros e fornecedores externos** autorizados, por login | parte da intranet aberta pela internet de forma controlada |

A diferença entre elas **não é a tecnologia**, e sim **quem pode acessar**. O **servidor que trabalha de casa** acessa a intranet por **VPN**, não pela extranet. **Segurança de borda**: o **firewall** filtra as conexões entre redes; a **DMZ** (zona desmilitarizada) é um segmento intermediário que hospeda servidores públicos (site, e-mail) sem expor a intranet; o **proxy** intermedia o acesso da rede interna à web, com **cache**, filtro de endereços e registro. Acesso seguro segue **identificação** (quem diz ser), **autenticação** (prova: senha, MFA, autenticação de múltiplos fatores) e **autorização** (o que pode fazer).

### VPN: rede privada virtual
A **VPN** (*Virtual Private Network*) cria um **túnel** cifrado sobre a internet pública: o pacote original vai **encapsulado** dentro de outro, com novo cabeçalho. Protocolos: **IPsec** (segurança do IP, na camada de rede), com o **ESP** (carga de segurança encapsulada), que cifra, e o **AH** (cabeçalho de autenticação), que só autentica; **SSL/TLS** (o SSL é o antecessor do TLS; porta 443); **L2TP** (protocolo de túnel da camada 2), sem cifra própria, por isso usado com IPsec. **Site-to-site** liga redes inteiras por roteadores; **client-to-site** liga um usuário remoto por programa cliente.

### Modelos OSI e TCP/IP; TCP × UDP
**OSI**: 7 camadas (quadro abaixo); **TCP/IP**: 4 (acesso à rede, internet, transporte, aplicação). O **IP** cuida do endereçamento lógico e do roteamento por **melhor esforço**: não garante entrega nem ordem (quem garante é o TCP). A internet usa **comutação por pacotes**: os dados vão em pacotes que dividem as linhas com outros e podem seguir caminhos diferentes; na comutação por circuitos (telefone antigo), um caminho fica reservado durante toda a ligação. **IPv4**: 32 bits em 4 números decimais (192.168.0.1); **IPv6**: 128 bits em 8 grupos hexadecimais. **Portas** (0 a 65535) entregam o dado ao programa certo. **TCP** é **orientado à conexão** e confiável (aperto de mão em 3 vias: **SYN**, o pedido de conexão; **SYN-ACK**, o aceite; **ACK**, a confirmação); **UDP** é sem conexão nem garantia, mais **rápido** (voz, vídeo ao vivo).

### Protocolos de aplicação e portas !wide
| Protocolo | Função | Porta |
|---|---|---|
| **HTTP** (*Hypertext Transfer Protocol*) | transfere páginas, **sem criptografia** e sem estado (sessão mantida por cookies) | 80 |
| **HTTPS** | HTTP com **TLS** (protocolo de segurança da camada de transporte): cifra, garante integridade e autentica o site por **certificado digital** (cadeado) | 443 |
| **FTP** (*File Transfer Protocol*) | transfere arquivos em dois canais: controle e dados | 21 controle, 20 dados |
| **SMTP** (protocolo simples de transferência de correio) | **envia** e encaminha e-mails | 25, 587 |
| **POP3** (protocolo de correio, versão 3) | **baixa** as mensagens e, por padrão, as **apaga do servidor** | 110, 995 |
| **IMAP** (protocolo de acesso a mensagens da internet) | mantém as mensagens **no servidor**, sincronizadas em vários aparelhos | 143, 993 |
| **DNS** (sistema de nomes de domínio) | traduz **nome de domínio em endereço IP** | 53 (UDP; TCP em transferências) |
| **DHCP** (protocolo de configuração dinâmica de hosts) | atribui **automaticamente** IP, **máscara** (separa, no IP, a parte da rede da parte da máquina), **gateway** (roteador de saída da rede local) e DNS (fases DORA: Discover, Offer, Request, Ack) | 67 e 68, UDP |

**Códigos HTTP**: 2xx sucesso (200), 3xx redirecionamento, 4xx erro do **cliente** (404 não encontrado), 5xx erro do **servidor**. **Webmail** lê e-mail no navegador, sem programa instalado (Gmail, Outlook na web); o **cliente de e-mail** é programa instalado (Outlook, Thunderbird, eM Client). **Cco** (cópia oculta) esconde o destinatário dos demais. **URL** = esquema + domínio + porta + caminho + consulta (`?`) + fragmento (`#`); só esquema e domínio são obrigatórios; o `.br` não indica onde o servidor fica.

### Web, deep web e redes
A **internet** é a infraestrutura; a **Web** é um serviço de hipertexto sobre ela: **Web 1.0** estática, só leitura; **Web 2.0** social e colaborativa (redes sociais, wikis); **Web 3.0** semântica, máquinas interpretam o sentido dos dados. Para acessar: um **provedor** de acesso (ISP, empresa que liga o usuário à internet), um modem ou roteador e um navegador. **Surface web**: indexada pelos buscadores; **deep web**: não indexada (sistemas com senha); **dark web**: parte oculta em redes criptografadas como a **Tor**, que exige programa próprio. **IoT** (internet das coisas) liga objetos com sensores, apoiada no IPv6. **Cliente-servidor**: o cliente pede e o servidor responde; **P2P**: cada máquina é as duas coisas. Por alcance: **PAN** pessoal, **LAN** local, **MAN** metropolitana, **WAN** ampla. **Grupos de discussão** (fóruns e listas de discussão): os participantes publicam mensagens sobre um assunto e todos leem as respostas; na **lista**, a mensagem enviada ao endereço do grupo chega ao e-mail de todos os inscritos; o **moderador** pode aprovar ou barrar mensagens. A **Usenet** é a rede antiga de grupos de notícias.

### Computação em nuvem !cai
**Nuvem** oferece recursos pela internet, em centros de dados do provedor, com **pagamento por uso**. Características (NIST, instituto de padrões dos EUA): **autosserviço** sob demanda, **amplo acesso** pela rede, **agrupamento** de recursos, **elasticidade** e **serviço mensurado**. **Escalabilidade** é crescer de forma planejada, a médio prazo (vertical: máquina mais forte; horizontal: mais máquinas); **elasticidade** é ajustar-se na hora, de forma automática, às oscilações. **Vantagens**: menos custo com equipamento, manutenção e *backup* a cargo do provedor, acesso de qualquer lugar; **cuidados**: depende da internet e entrega dados a terceiro. **Serviço**: **IaaS** entrega infraestrutura (máquinas virtuais; o cliente cuida do sistema); **PaaS**, plataforma para desenvolver; **SaaS**, software pronto (webmail). **Implantação**: **pública** (qualquer contratante, não é "do governo"), **privada** (uma organização), **híbrida** (duas ou mais combinadas), **comunitária** (organizações com interesse comum). **Sincronizar não é backup**: a exclusão também é espelhada. 

### Ferramentas colaborativas e armazenamento !cai
O **Microsoft 365** reúne Word, Excel e PowerPoint (também *on-line*, no navegador), Outlook, **OneDrive** e **Teams** (chat, chamadas, reuniões e arquivos da equipe). No Teams, o **acesso externo** permite conversar com pessoas de outras organizações; o **acesso de convidado** põe alguém de fora **dentro de uma equipe**, vendo arquivos e conversas. O **Google Workspace** tem Gmail, Drive, Meet e Documentos; o **Zoom** é videoconferência com tela compartilhada e gravação. Espaço grátis: **Google Drive 15 GB** (dividido com Gmail e Fotos), **Dropbox 2 GB**, **OneDrive 5 GB**, **iCloud 5 GB**. A pasta **sincronizada** é espelhada na nuvem: só o que está nela (ou nas pastas escolhidas) sobe.

### Quadro: camadas do modelo OSI
| Camada | Função | Exemplos |
|---|---|---|
| 7 Aplicação | serviço ao usuário | HTTP, SMTP, DNS, FTP |
| 6 Apresentação | formato, compressão e criptografia dos dados | JPEG, ASCII |
| 5 Sessão | abre, mantém e encerra o diálogo | — |
| 4 Transporte | entrega de processo a processo, por **portas**; confiabilidade | TCP, UDP |
| 3 Rede | endereço lógico e **roteamento** | IP, ICMP (Internet Control Message Protocol, mensagens de controle e erro, usado pelo `ping`), roteador |
| 2 Enlace | quadros na rede local, endereço físico **MAC** | Ethernet, Wi-Fi, *switch* |
| 1 Física | bits como sinais no cabo, na fibra ou no ar | cabos, *hub* |

### Não confunda
- **Internet × intranet**: usam a mesma tecnologia; a internet é pública e a intranet, restrita aos membros da instituição.
- **Extranet × VPN**: extranet abre parte da intranet a parceiros externos; VPN é o túnel cifrado pelo qual o próprio servidor acessa a intranet de fora.
- **HTTP × HTTPS**: HTTP (porta 80) trafega sem criptografia; HTTPS (porta 443) cifra com TLS e autentica o site por certificado.
- **POP3 × IMAP**: POP3 baixa e, por padrão, apaga do servidor; IMAP mantém no servidor e sincroniza os aparelhos.
- **TCP × UDP**: TCP estabelece conexão e garante a entrega; UDP não garante, mas é mais rápido.
- **Deep web × dark web**: deep web é o que os buscadores não indexam; dark web é a parte oculta em redes como a Tor.
- **Acesso externo × convidado** (Teams): o externo só conversa; o convidado entra na equipe.
- **Sincronização × backup**: sincronizar espelha inclusive exclusões; backup guarda cópia independente para recuperar.
