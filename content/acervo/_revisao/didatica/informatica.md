# Informática — auditoria didática (2026-11-27)

## Visão geral
- seções lidas: 86/86 · nota média: 4.45 · seções com erro de conteúdo conceitual: 1 · com descompasso em fixação: 24 · com lacunas/ajustes: 38 · seções nota 5: 42 · nota 4: 41 · nota 3: 3
- A disciplina de Informática no acervo MentorIA conta com 86 seções de conhecimento organizadas em 9 grandes temas rigorosamente alinhados aos editais do CFO BM (PE), CFO PM, PCPE e das principais bancas de concursos militares e civis do país (Cebraspe, FGV, AOCP, IBFC, Vunesp, FCC): Redes, internet, intranet e nuvem (12 seções), Segurança da informação (16 seções), Microsoft Excel (12 seções), LibreOffice Calc (5 seções), Microsoft Word (8 seções), LibreOffice Writer (5 seções), Apresentações: PowerPoint e Impress (7 seções), Windows 11 (13 seções) e Hardware (8 seções).
- Os pontos fortes do acervo são expressivos:
  1. Excelente contextualização prática com a rotina e as atribuições operacionais e administrativas das forças de segurança pública e bombeiros militares (despacho de viaturas, sigilo de inquéritos, perícia digital, preservação de evidências, sistemas de comando e controle);
  2. Textos teóricos robustos, bem estruturados, com linguagem técnica precisa e rica presença de diagramas lógicos em Mermaid e quadros de alerta (`[!pegadinha]`, `[!atencao]`, `[!cuidado]`);
  3. Baterias de fixação com questões de bancas examinadoras de relevo, trazendo resoluções comentadas detalhadas;
  4. Separação equilibrada entre ferramentas proprietárias (Microsoft 365, Windows 11) e software livre (LibreOffice 7.x/24.x, Linux/Open Source), permitindo ao candidato cobrir integralmente editais que exigem qualquer uma das duas matrizes.
- Principais oportunidades de intervenção e prioridades identificadas na auditoria:
  1. **Ajuste e Saneamento das Baterias de Fixação (.fixacao.json):**
     - Em `perifericos-instalacao`, a seção encontrava-se com 0 questões no vetor oficial `"questoes": []` porque 3 excelentes questões inéditas completas foram inseridas no campo `"ineditas": []` e não migradas.
     - Identificou-se que 19 questões em diferentes seções contêm distratores no dicionário `alternativas` preenchidos com frases genéricas/placeholder ("Alternativa incorreta. Contém equívoco ao tratar de...") em vez das alternativas originais de prova ou justificativas pontuais.
     - Diversas seções extensas (acima de 2.500 a 4.000 palavras) possuem apenas 2 ou 3 questões de fixação, descumprindo a régua regulamentar de densidade (1 questão a cada 800 palavras, mínimo de 3 ou 4 questões).
  2. **Correção de Tipografia Histórica em Criptografia:** Na seção `criptografia`, o subtítulo e o front matter perpetuaram a rubrica errônea `RIPTOLOGIA` (devido a corte de capitular em diagramações antigas de apostilas-fonte), devendo ser formalmente corrigido para `Criptologia`.
  3. **Complementação de Protocolos e Versões Modernas:** Inclusão de tópicos recentes e de alta incidência em bancas modernas, como HTTP/2 e HTTP/3 (QUIC sobre UDP), WPA3 na segurança sem fio, protocolos IoT (MQTT, Zigbee, LoRaWAN), tipos de registros DNS (A, AAAA, MX, CNAME, SPF/TXT) e faixas de IP privado da RFC 1918 com NAT.
  4. **Equalização de Densidade nas Seções de Windows 11:** Várias seções de Windows 11 foram redigidas de forma mais concisa do que o material-base volumoso, exigindo enriquecimento de atalhos cruzados (`Win + X`, `Win + V`, `Win + Shift + S`, `Win + P`, `Win + Snap`) e painéis modernos de Configurações (`Win + I`).
  5. **Metodologias Didáticas e Mnemônicos Funcionais:** Implementação sistemática de analogias pedagógicas concretas (como a "Pizza-as-a-Service" para modelos de nuvem, o "Espelho vs Fotografia" para sincronização vs backup, e os mnemônicos "D-O-R-A" no DHCP e "P-L-M-W" na abrangência de redes).

## Redes, internet, intranet e nuvem (informatica/redes-internet)

### Internet: história, conceitos de redes e abrangência — `informatica/internet-conceitos-redes`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A distinção conceitual entre comutação por circuitos (telefonia analógica tradicional, enlace físico dedicado temporário) e comutação por pacotes (Internet/ARPANET, fragmentação de dados em datagramas autônomos com roteamento dinâmico), assim como o marco histórico de 1969 e a classificação das redes por alcance geográfico (PAN, LAN, MAN, WAN, SAN, CAN, WLAN) estão tecnicamente impecáveis.
- **Lacunas**:
  1. A seção omite a distinção formal entre topologias físicas (a disposição concreta do cabeamento e dos nós) e topologias lógicas (a forma como os sinais trafegam pela rede: barramento, anel, estrela, malha/mesh e híbrida), tópico com incidência massiva nas bancas Cebraspe, AOCP e FGV.
  2. Falta citar a nomenclatura estendida sem fio correspondente: WPAN (Bluetooth/Zigbee), WLAN (Wi-Fi 802.11), WMAN (WiMAX) e WWAN (redes celulares móveis 3G/4G/5G).
- **Didática**: Muito boa. O diagrama em Mermaid comparando o duto dedicado da comutação por circuito com as rotas dispersas e autônomas dos pacotes facilita a compreensão de um conceito abstrato de engenharia de telecomunicações.
- **Como eu explicaria**:
  - Explicaria a comutação por pacotes com a "Analogia da Caravana Desmembrada": Em vez de enviar uma carreta gigante de 30 metros por uma única ponte (que se quebrar interrompe toda a viagem), a carga é dividida em 50 caixas leves colocadas no porta-malas de 50 carros de passeio. Cada carro pode pegar um caminho diferente pela cidade (rodovia, estrada vicinal, serra). Se uma ponte cair, apenas 2 carros desviam pelo retorno. Ao chegarem ao portão do quartel (destino), um sargento confere a numeração das caixas e remonta a carga completa original.
  - Sistematizaria o alcance geográfico pelo mnemônico de bolso "P-L-M-W":
    * **PAN** (Pessoal): raio corporal/doméstico curto ($\le 10\text{ m}$ — Bluetooth, fone de ouvido, smartwatch).
    * **LAN** (Local): perímetro de uma sala, andar, prédio ou quartel ($\le 1\text{ km}$ — cabeamento Ethernet, Wi-Fi interno).
    * **MAN** (Metropolitana): escala de bairro ou cidade ($10\text{ a }50\text{ km}$ — rede de câmeras da PM interligando a capital, anéis ópticos de operadoras).
    * **WAN** (Ampla/Mundial): escala de estados, países ou continentes (a própria Internet, cabos submarinos e satélites).
  - Referências: Kurose, J. F.; Ross, K. W. *Redes de Computadores e a Internet: Uma Abordagem Top-Down* (8ª ed., Cap. 1: Redes de computadores e a Internet); Tanenbaum, A. S.; Wetherall, D. J. *Redes de Computadores* (5ª ed., Cap. 1: Introdução).
- **Forma**: Boa formatação, estrutura lógica de tópicos fluida e cabeçalhos claros.
- **Fixação**: Contém 2 questões (`tec_4226975` e `mentoria_mcn_informatica_001_583753`). Na questão `tec_4226975`, o dicionário de alternativas foi preenchido com comentários genéricos sintéticos. Recomenda-se expandir o bloco para 4 questões (densidade para 2.425 palavras) e sanear os distratores da questão 1.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar topologias físicas e lógicas de rede, tabela WPAN/WLAN/WWAN e ampliar fixação para 4 questões).

### Web, deep web, dark web, internet das coisas e tecnologias de acesso — `informatica/web-deep-dark-iot-acesso`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A caracterização da World Wide Web (criada por Tim Berners-Lee no CERN em 1989), a evolução Web 1.0 (leitura/estática), Web 2.0 (interativa/redes sociais) e Web 3.0 (semântica/descentralizada), bem como as camadas da Web (Surface Web, Deep Web e Dark Web/rede Tor/domínio .onion) e a hierarquia dos provedores (ISPs Tier 1, 2 e 3) estão corretas.
- **Lacunas**:
  1. No tópico de Internet das Coisas (IoT), a seção menciona a necessidade do IPv6 para expansão de endereços, mas não cita os protocolos de comunicação leve e de baixo consumo de energia amplamente cobrados em provas policiais de tecnologia: MQTT (Message Queuing Telemetry Transport, pub/sub sobre TCP) e CoAP (Constrained Application Protocol sobre UDP).
  2. Nas tecnologias físicas de transmissão, não detalha as três janelas de frequências do Wi-Fi moderno: 2.4 GHz (maior alcance, menor velocidade, suscetível a interferências de micro-ondas), 5 GHz (maior velocidade, menor alcance em obstáculos de concreto) e 6 GHz (Wi-Fi 6E/7).
- **Didática**: Muito boa. O tratamento desmistificador da Deep Web (esclarecendo que intranet de empresas, caixas de e-mail e internet banking com senha são Deep Web legal e não crime) é um dos pontos altos da seção para anular pegadinhas de banca.
- **Como eu explicaria**:
  - Utilizaria o "Diagrama do Iceberg da Web":
    * **Surface Web** (Cume visível, ~4% a 10%): tudo que os motores de busca (Google, Bing) conseguem rastrear via robôs *spiders/crawlers* sem barreira de autenticação (portais de notícias, blogs, sites de órgãos públicos).
    * **Deep Web** (Massa submersa, ~90%): todo conteúdo que não está indexado por robôs comuns (bancos de dados protegidos por login/senha, prontuários médicos, sistemas de ocorrência policial da PM/CBM, caixas de entrada de e-mail, páginas com bloqueio `robots.txt`).
    * **Dark Web** (Caverna subaquática nas profundezas): subconjunto restrito da Deep Web que exige softwares, nós de entrada e protocolos específicos de sobreposição (Overlay Networks) para criptografia e ofuscação de tráfego, como o navegador Tor (The Onion Router) roteando tráfego em múltiplas camadas por nós de entrada, intermediários e saída sob o pseudo-TLD `.onion`.
  - Referências: RFC 7686 (*The ".onion" Special-Use Domain Name*); W3C Architecture of the World Wide Web; Cartilha de Segurança para a Internet do CERT.br (Cap. Mecanismos de Segurança na Web).
- **Forma**: Excelente redação, objetivos bem alinhados.
- **Fixação**: Contém 2 questões (`tec_784686` e `mentoria_mcn_informatica_105_efbe91`). Como a seção possui 4.008 palavras, a fixação precisa ser reforçada com mais 2 ou 3 questões (alcançando 4 ou 5 questões).
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar protocolos MQTT/CoAP, distinção de bandas Wi-Fi 2.4/5 GHz e expandir bateria de fixação).

### Modelos OSI e TCP/IP e camada de transporte — `informatica/modelos-osi-tcpip`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A comparação entre o Modelo de Referência OSI/ISO de 7 camadas (Física, Enlace, Rede, Transporte, Sessão, Apresentação e Aplicação) e a Arquitetura TCP/IP (4 camadas RFC 1122 ou 5 camadas híbridas de Tanenbaum/Kurose), os mecanismos de encapsulamento e a contraposição entre TCP e UDP estão corretos.
- **Lacunas**:
  1. Falta uma tabela esquemática dedicada às Unidades de Dados de Protocolo (PDUs) em cada camada: Camada 1 Física = Bits; Camada 2 Enlace = Quadro/Frame; Camada 3 Rede = Pacote/Datagrama; Camada 4 Transporte = Segmento (no TCP) / Datagrama (no UDP); Camadas 5 a 7 / Aplicação = Mensagem/Dados. As bancas Cebraspe e FGV trocam intencionalmente esses termos.
  2. Não detalha as bandeiras (*flags*) de controle do cabeçalho TCP (SYN, ACK, FIN, RST, PSH, URG), muito exigidas em questões avançadas sobre o *three-way handshake* e varreduras de portas (*port scanning*).
- **Didática**: A analogia postal da camada de rede é eficiente, mas a explicação das 7 camadas do OSI costuma sobrecarregar o estudante iniciante se apresentada apenas de forma textual linear.
- **Como eu explicaria**:
  - Ensinaria o modelo OSI de baixo para cima com o mnemônico mestre das iniciais: **"F-E-R-T-S-A-A"** (*"Fui Encontrar Regina No Trem Sob A Alameda"*):
    * 1. **F**ísica: cabos, conectores RJ-45, placas, sinais elétricos e ópticos (Bits).
    * 2. **E**nlace: controle de acesso ao meio físico (MAC Address, placas de rede, switches L2 - Quadros/Frames).
    * 3. **R**ede: endereçamento lógico e roteamento através de sub-redes (IP, roteadores, ICMP - Pacotes).
    * 4. **T**ransporte: comunicação fim-a-fim de processo para processo (Portas lógicas, controle de erro e fluxo, TCP e UDP - Segmentos).
    * 5. **S**essão: estabelecimento, manutenção e finalização de diálogos entre aplicações (RPC, NetBIOS).
    * 6. **A**presentação: tradução de formatos, compressão e criptografia de dados (ASCII, UTF-8, JPEG, SSL/TLS preliminar).
    * 7. **A**plicação: interface dos protocolos de serviços com o usuário (HTTP, DNS, SMTP, FTP).
  - Explicaria o Handshake de 3 Vias do TCP (Three-Way Handshake) como um diálogo de rádio PX militar:
    * 1º Passo (SYN): Origem transmite *"Central Alfa, aqui é Viatura 01, autorização para abrir canal de transmissão? (SYN com número de sequência inicial X)"*.
    * 2º Passo (SYN-ACK): Central responde *"Viatura 01, aqui é Central Alfa, autorização concedida, ouvindo perfeitamente (SYN com sequência Y + ACK com X+1)"*.
    * 3º Passo (ACK): Viatura confirma *"Central Alfa, ciente da confirmação, iniciando tráfego de dados agora (ACK com Y+1)"*. Conexão estabelecida com garantia total de entrega!
  - Referências: ISO/IEC 7498-1:1994 (*Information technology — Open Systems Interconnection — Basic Reference Model*); RFC 793 (*Transmission Control Protocol*); RFC 768 (*User Datagram Protocol*).
- **Forma**: Boa estruturação e diagramação.
- **Fixação**: 3 questões (`tec_1151382`, `mentoria_mcn_informatica_110_80fb39` e `mentoria_mcn_informatica_111_8b5d95`). Gabaritos e justificativas corretos.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar tabela de PDUs por camada e flags do cabeçalho TCP).

### Protocolos de aplicação, correio eletrônico, DHCP e DNS — `informatica/protocolos-aplicacao-email-dns`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A caracterização das funções e das portas dos protocolos de correio eletrônico (SMTP porta 587/25, POP3 porta 110/995, IMAP porta 143/993), as 4 etapas do processo DORA no DHCP e a hierarquia do DNS (raiz, TLDs, servidores autoritativos) estão impecáveis.
- **Lacunas**:
  1. Omissão dos tipos de registros da zona DNS mais cobrados em concursos de nível intermediário e superior:
     * Registro **A** (IPv4 de 32 bits);
     * Registro **AAAA** (IPv6 de 128 bits);
     * Registro **MX** (*Mail Exchanger*, aponta os servidores de correio eletrônico do domínio);
     * Registro **CNAME** (*Canonical Name*, cria um apelido/alias para um domínio existente);
     * Registro **NS** (*Name Server*, delega o domínio aos servidores autoritativos);
     * Registro **TXT / SPF / DKIM** (validação de segurança contra forja de remetente de e-mail).
  2. Falta explicar o papel do DNS recursivo versus DNS autoritativo e o tempo de vida do cache (TTL — *Time To Live*).
- **Didática**: A explicação do ciclo **DORA** no DHCP (Discover $\rightarrow$ Offer $\rightarrow$ Request $\rightarrow$ Acknowledge) via broadcast e unicast é excelente e altamente memorizável.
- **Como eu explicaria**:
  - Ensinaria os protocolos de correio com a regra mnemônica da ação:
    * **SMTP**: *"**S**ua **M**ensagem **T**á **P**artindo"* — Protocolo exclusivo de **ENVIO** / saída de e-mails (opera entre o cliente e o servidor de correio ou entre servidores de correio distintos).
    * **POP3**: *"**P**uxa e **O**cupa **P**ouco no servidor"* — Protocolo de **RECEBIMENTO**. Conecta, baixa todas as mensagens para o disco local da máquina e, por padrão, remove os e-mails da caixa postal no servidor. Excelente para conexões antigas, péssimo para quem acessa de múltiplos dispositivos (celular + PC).
    * **IMAP**: *"**I**nternet **M**antém no **A**parato do **P**rovedor"* — Protocolo de **SINCRONIZAÇÃO EM TEMPO REAL**. Mantém as pastas e mensagens salvas permanentemente no servidor. As ações feitas no celular (ler, apagar, marcar com estrela) refletem instantaneamente no computador.
  - Referências: RFC 5321 (*Simple Mail Transfer Protocol*); RFC 1939 (*Post Office Protocol - Version 3*); RFC 3501 (*Internet Message Access Protocol - Version 4rev1*); RFC 1035 (*Domain Names - Implementation and Specification*); CGI.br / NIC.br (Cartilha de Gestão da Porta 587).
- **Forma**: Clareza conceitual e boa formatação.
- **Fixação**: 3 questões (`tec_4162286`, `tec_2016284`, `tec_1163924`). Justificativas pertinentes.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar tabela de registros DNS A, AAAA, MX, CNAME e TTL).

### URL, HTTP e HTTPS, FTP e VoIP — `informatica/url-http-ftp-voip`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A anatomia da URL (esquema/protocolo, domínio, porta lógica, caminho, parâmetro de busca e âncora/fragmento), o protocolo HTTP, a camada de segurança SSL/TLS sob HTTPS na porta 443, a arquitetura de duas portas do FTP e a telefonia VoIP estão corretos.
- **Lacunas**:
  1. A seção não aborda o funcionamento do FTP Ativo versus FTP Passivo: no FTP Ativo, o cliente abre uma porta aleatória para controle (porta 21 do servidor) e o servidor conecta de volta na máquina do cliente pela porta 20 (frequentemente bloqueada por firewalls pessoais e roteadores NAT); no FTP Passivo (comando PASV), o cliente conecta nas duas pontas (porta 21 de controle e porta alta efêmera do servidor para dados), contornando o bloqueio de firewall. Esse é o ponto mais explorado em questões avançadas sobre FTP.
  2. Não cita as inovações das versões modernas do protocolo HTTP: HTTP/1.1 (conexões persistentes *keep-alive*), HTTP/2 (multiplexação de fluxos numa única conexão TCP e compressão de cabeçalho HPACK) e HTTP/3 (abandono do TCP em favor do protocolo de transporte QUIC sobre UDP, eliminando o bloqueio de cabeça de fila — *head-of-line blocking*).
- **Didática**: A síntese das famílias de códigos de status HTTP (1xx Informativo, 2xx Sucesso, 3xx Redirecionamento, 4xx Erro de Cliente, 5xx Erro de Servidor) é muito didática e resolve a grande maioria das questões.
- **Como eu explicaria**:
  - Ensinaria o FTP com a metáfora dos "Dois Operadores de Armazém": "O FTP não mistura conversa com trabalho pesado. Ele utiliza duas conexões TCP independentes: o operador do rádio comunicador fica na guarita (Porta 21 TCP - Conexão de Controle) apenas recebendo ordens de texto (USER, PASS, LIST, RETR, QUIT); enquanto a esteira rolante de carga pesada (Porta 20 TCP ou porta dinâmica - Conexão de Dados) transporta exclusivamente os blocos de bytes dos arquivos brutos. Terminado o download, a esteira fecha, mas o rádio continua ativo".
  - Para os códigos HTTP:
    * `200 OK`: Requisição atendida com êxito.
    * `301 Moved Permanently`: Recurso mudou de endereço em definitivo (atualiza favoritos).
    * `401 Unauthorized` vs `403 Forbidden`: 401 exige autenticação (você não colocou senha); 403 você foi identificado, mas não tem permissão para entrar lá.
    * `404 Not Found`: Arquivo ou página inexistente no servidor.
    * `500 Internal Server Error`: Erro de script interno do servidor.
    * `503 Service Unavailable`: Servidor sobrecarregado ou em manutenção temporária.
  - Referências: RFC 9110 (*HTTP Semantics*); RFC 9114 (*HTTP/3*); RFC 959 (*File Transfer Protocol*); RFC 3550 (*RTP: A Transport Protocol for Real-Time Applications*).
- **Forma**: Boa organização.
- **Fixação**: Apenas 2 questões (`tec_1385932` e `tec_3199443`). Recomenda-se expandir para 4 questões (incorporando questão sobre códigos de status HTTP e FTP ativo/passivo).
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar FTP ativo vs passivo, HTTP/2 e 3 e ampliar fixação).

### Internet, intranet e segurança de borda — `informatica/internet-intranet`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A distinção conceitual e operacional entre Internet (rede pública global descentralizada), Intranet (rede corporativa privativa, de acesso restrito a colaboradores autorizados) e Extranet (extensão controlada para clientes, fornecedores ou órgãos parceiros), a identidade dos protocolos e a arquitetura de segurança de borda (Firewall, DMZ e Proxy) estão perfeitas.
- **Lacunas**: Falta incluir um quadro de referência detalhando as faixas reservadas de endereços IPv4 privados estipuladas pela **RFC 1918**, fundamentais para a criação de intranets:
  * Classe A: `10.0.0.0` a `10.255.255.255` (máscara `/8`);
  * Classe B: `172.16.0.0` a `172.31.255.255` (máscara `/12`);
  * Classe C: `192.168.0.0` a `192.168.255.255` (máscara `/16`).
  Complementar com a explicação de como o NAT (*Network Address Translation*) converte esses IPs não roteáveis na Internet no IP público do gateway.
- **Didática**: Excelente. O quadro de alerta desmontando o mito de que a intranet utiliza protocolos diferentes da internet (as duas usam exatamente a mesma pilha TCP/IP, as mesmas tecnologias web HTTP/HTML e os mesmos formatos de correio) é cirúrgico e anula uma das armadilhas mais antigas do Cebraspe.
- **Como eu explicaria**:
  - Explicaria a arquitetura com a "Analogia da Organização Militar":
    * A **Internet** é a avenida pública da cidade em frente ao quartel: qualquer cidadão transita livremente sem crachá.
    * A **Intranet** é o interior do quartel (gabinetes de comando, alojamentos, salas de rádio): só entra com farda, crachá funcional e biometria na catraca. Os serviços internos (escalas de plantão, avisos internos) só abrem para quem está fisicamente lá dentro ou autenticado via canal seguro.
    * A **Extranet** é a sala de reuniões da guarda ou guarita de fornecedores: um fornecedor de combustível ou uma oficina terceirizada que conserta viaturas pode acessar um sistema restrito da PM para lançar notas fiscais e checar empenhos, sem conseguir bisbilhotar o restante dos computadores do quartel.
    * A **DMZ** (Zona Desmilitarizada) é o pátio de atendimento ao público do quartel, protegido por dois portões (dois firewalls): ali fica o servidor web do portal institucional aberto para a população, isolado da rede interna. Se um invasor invadir o portal na DMZ, ele continua preso no pátio, sem alcançar os bancos de dados confidenciais da Intranet.
  - Referências: RFC 1918 (*Address Allocation for Private Internets*); RFC 2663 (*NAT Terminology and Considerations*); Tanenbaum, A. S. *Redes de Computadores* (Cap. 1 e Cap. 5).
- **Forma**: Texto impecável, callouts precisos, excelente coesão textual.
- **Fixação**: 3 questões de excelente qualidade (`tec_2642143`, `mentoria_mcn_informatica_118_ae933e` e `mentoria_mcn_informatica_119_f3ec80`).
- **Sugestão de ação**: MANTER (apenas inserir tabela de IPs privados da RFC 1918 e NAT).

### Extranet e VPN — `informatica/extranet-vpn`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. O conceito de Extranet, o princípio de funcionamento das Redes Privadas Virtuais (VPN — tunelamento criptografado e encapsulamento sobre enlace público inseguro), os principais protocolos (IPsec com cabeçalhos AH e ESP, OpenVPN sobre TLS, WireGuard) e as topologias *Site-to-Site* e *Client-to-Site* (ou *Host-to-Site*) estão tecnicamente precisos.
- **Lacunas**:
  1. Omissão da distinção técnica entre **Split Tunneling** (tunelamento dividido: apenas o tráfego direcionado aos servidores da corporação passa pelo túnel criptografado da VPN, enquanto a navegação web comum do usuário sai pela sua conexão local de internet) e **Full Tunneling** (todo e qualquer tráfego originado da máquina é encapsulado e roteado pelos servidores da instituição). O Cebraspe já cobrou essa diferenciação em provas de segurança de redes.
  2. Falta enfatizar a advertência jurídica e pericial de que a utilização de VPNs comerciais NÃO confere anonimato absoluto e impunidade criminal na Internet, uma vez que provedores de VPN mantêm logs de conexão e podem ser compelidos por ordem judicial a fornecer registros de IP de origem e transações.
- **Didática**: A analogia do túnel exclusivo dentro de uma estrada pública é sólida, mas deve ser complementada por um esquema gráfico mostrando os dois cabeçalhos no modo túnel do IPsec.
- **Como eu explicaria**:
  - Explicaria a VPN com a "Analogia do Carro-Forte na Rodovia": Para levar dinheiro do banco central para uma agência, não é viável construir uma rodovia subterrânea de concreto exclusiva ligando as duas cidades (custo bilionário equivalente a alugar fibra óptica dedicada ponta-a-ponta). Em vez disso, usa-se a rodovia pública comum cheia de tráfego (a Internet), mas o dinheiro viaja dentro de um carro-forte blindado com seguranças armados e vidros espelhados (o túnel VPN criptografado). Quem olha de fora vê apenas um veículo passando pela rodovia, mas não sabe o que há dentro, não consegue abrir e não consegue alterar a carga.
  - Referências: RFC 4301 (*Security Architecture for the Internet Protocol*); NIST SP 800-77 Rev. 1 (*Guide to IPsec VPNs*); OpenVPN Community Technical Documentation.
- **Forma**: Boa estruturação, parágrafos bem pontuados.
- **Fixação**: Apenas 2 questões inéditas (`mentoria_mcn_informatica_007_b12168` e `mentoria_mcn_informatica_008_3cf094`). Para um texto de 2.844 palavras, recomenda-se adicionar mais 1 ou 2 questões (totalizando 3 ou 4 questões).
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar Split Tunneling vs Full Tunneling, aviso pericial sobre anonimato e expandir fixação).

### Navegadores: uso prático — `informatica/navegadores`
- Nota: 3 · Prioridade: ALTA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. O papel de cookies (sessão vs persistentes), arquivos temporários de cache, histórico de navegação, o modo de navegação privativa (Janela Anônima no Chrome, InPrivate no Edge, Janela Privativa no Firefox) e operadores de busca do Google (`site:`, `filetype:`, `related:`, aspas) estão corretos.
- **Lacunas**:
  1. A subseção "Limpar dados de navegação" tem apenas 78 palavras, gerando aviso formal de validação (menos de 100 palavras). Precisa ser enriquecida detalhando as categorias de exclusão (histórico de download, dados de formulários de preenchimento automático, senhas salvas, licenças de mídia) e os intervalos de tempo (última hora, últimas 24 horas, últimos 7 dias, últimas 4 semanas, todo o período).
  2. Falta citar o atalho de limpeza universal dos navegadores: `Ctrl + Shift + Del`.
  3. Faltam atalhos de navegação de primeiríssima importância em concursos:
     * `Ctrl + Shift + T` (reabre a última guia/aba fechada);
     * `Ctrl + W` ou `Ctrl + F4` (fecha a guia atual);
     * `Ctrl + Shift + W` (fecha a janela inteira);
     * `Ctrl + Tab` e `Ctrl + Shift + Tab` (alterna entre as guias para a direita e para a esquerda);
     * `Ctrl + 1` até `Ctrl + 8` (vai direto para a guia na posição correspondente) e `Ctrl + 9` (vai sempre para a última guia);
     * `Ctrl + D` (adiciona aos favoritos);
     * `Ctrl + H` (abre o histórico);
     * `Ctrl + J` (abre a lista de downloads).
- **Didática**: A tabela de atalhos e o quadro "Armadilhas Clássicas sobre Cookies e Cache" são excelentes, mas o tratamento do modo anônimo precisa de mais ênfase visual.
- **Como eu explicaria**:
  - Explicaria a "Janela Anônima / InPrivate" com a analogia do "Hóspede de Hotel com Luvas Cirúrgicas": Quando você ativa o modo anônimo, é como entrar em um quarto de hotel usando luvas cirúrgicas e máscara. Enquanto você estiver no quarto, suas ações funcionam normalmente. Quando você fecha a janela e faz o check-out, o hotel incinera os lençóis e limpa o chão local (o computador não guarda histórico, apaga os cookies temporários e limpa o cache). **PORÉM**, as câmeras de vigilância do hotel (o provedor de internet, o firewall da corporação e os servidores do site que você visitou) registraram cada segundo da sua estadia e o seu IP! Anônimo protege contra quem senta no seu computador depois de você, não contra quem monitora o tráfego de rede!
  - Construiria uma Tabela Comparativa Cruzada de Atalhos e Nomenclaturas entre Chrome, Edge e Firefox.
  - Referências: Microsoft Learn (Microsoft Edge Security and Privacy Features); Google Chrome Help Center; Mozilla Support (Suporte do Firefox — Navegação Privada).
- **Forma**: Necessita expandir o bloco "Limpar dados de navegação" para sanar o aviso de tamanho de bloco.
- **Fixação**: 3 questões (`tec_3136050`, `tec_2702964`, `tec_2017777`). Resoluções bem redigidas.
- **Sugestão de ação**: AJUSTES PONTUAIS (expandir subseção de limpeza de dados, enriquecer tabela de atalhos com `Ctrl+Shift+Del`, `Ctrl+Shift+T`, etc.).

### Computação em nuvem: conceito e características essenciais — `informatica/nuvem-conceitos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A conformidade conceitual com o documento normativo **NIST SP 800-145** (National Institute of Standards and Technology) é total. As 5 características essenciais da computação em nuvem estão perfeitamente delineadas:
  1. Autosserviço sob demanda (*On-demand self-service*);
  2. Amplo acesso de rede (*Broad network access*);
  3. Compartilhamento de recursos / Multi-inquilino (*Resource pooling*);
  4. Rápida elasticidade (*Rapid elasticity*);
  5. Serviço mensurado (*Measured service*).
- **Lacunas**: Nenhuma lacuna substancial. Poderia apenas pontuar formalmente a distinção entre escalabilidade vertical (*Scale-Up*, aumentar CPU/RAM de uma mesma máquina virtual) e escalabilidade horizontal (*Scale-Out*, acrescentar mais nós e instâncias paralelas trabalhando em conjunto).
- **Didática**: Excepcional. Os quadros `[!atencao] Metáfora, não lugar`, `[!pegadinha] O que não é serviço de nuvem` e `[!pegadinha] Sem medição` são modelos de didática para concursos públicos, desfazendo mitos populares e focando no rigor do edital.
- **Como eu explicaria**:
  - Utilizaria o mnemônico de ouro do NIST: **"A-A-C-R-S"** (*"As Águas Claras Rolam Suaves"*):
    * **A**utosserviço sob demanda: o cliente provisiona servidores e armazenamento sozinho por painel web, sem depender de atendimento humano da operadora.
    * **A**mplo acesso de rede: acessível de qualquer lugar, via mecanismos padrão (navegador, celular, tablet, notebook).
    * **C**ompartilhamento de recursos (*Resource Pooling*): modelo multi-inquilino (*multi-tenant*), onde múltiplos clientes utilizam os mesmos servidores físicos subjacentes de forma isolada e segura.
    * **R**ápida elasticidade: provisionamento e liberação dinâmica de recursos quase em tempo real conforme picos e quedas de demanda.
    * **S**erviço mensurado: tarifação transparente baseada no consumo real (pay-per-use — gigabytes transferidos, horas de processamento).
  - Distinguiria Elasticidade de Escalabilidade com a "Analogia da Calça Elástica versus Guarda-Roupa": Escalabilidade é ter dinheiro e espaço no quarto para comprar 10 calças novas de tamanhos maiores (capacidade estática de expansão estrutural). Elasticidade é ter uma calça com elástico que se alarga na hora do almoço de domingo quando a barriga incha e volta ao tamanho normal na segunda-feira sem você precisar comprar outra calça nem pagar por pano sobrando.
  - Referências: Mell, P.; Grance, T. *The NIST Definition of Cloud Computing* (NIST Special Publication 800-145, 2011); ISO/IEC 17788:2014 (*Cloud computing — Overview and vocabulary*).
- **Forma**: Impecável. Texto claro, fluido e perfeitamente equilibrado em parágrafos e quadros.
- **Fixação**: 4 questões (`tec_2623045`, `mentoria_mcn_informatica_222_32b04b`, `mentoria_mcn_informatica_224_b1894d` e `mentoria_mcn_informatica_283_c117ee`). Todas com comentários aprofundados.
- **Sugestão de ação**: MANTER.

### Computação em nuvem: modelos de serviço e de implantação — `informatica/nuvem-servicos-implantacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A caracterização dos três modelos de serviço canônicos do NIST (IaaS, PaaS, SaaS) e dos quatro modelos de implantação (Nuvem Pública, Privada, Híbrida e Comunitária) está precisa.
- **Lacunas**: Seria muito oportuno incluir explicitamente a tabela da "Matriz de Responsabilidade Compartilhada" (*Shared Responsibility Model* da Microsoft Azure / AWS), explicitando quem administra cada camada (Aplicações, Dados, Tempo de Execução/Runtime, Middleware, S.O., Virtualização, Servidores, Armazenamento e Rede) no modelo tradicional *On-Premises*, no IaaS, no PaaS e no SaaS.
- **Didática**: A seção já é excelente, mas o aprendizado dos modelos IaaS, PaaS e SaaS atinge retenção de 100% quando associado à metáfora gastronômica universal de serviços em nuvem.
- **Como eu explicaria**:
  - Explicaria com a analogia mundialmente consagrada **"Pizza-as-a-Service"**:
    * 1. **Tradicional (On-Premises)** = Fazer a pizza do zero em casa: você compra farinha, queijo, tomate, usa seu forno a gás, sua mesa, serve os pratos e lava toda a louça suja depois. (Você gerencia absolutamente tudo da infraestrutura ao software).
    * 2. **IaaS (Infraestrutura como Serviço)** = Comprar pizza congelada no mercado: o fornecedor te dá a pizza montada e a massa semi-pronta, mas você ainda precisa do seu forno, sua cozinha, sua eletricidade e sua mesa para comer. Exemplos: AWS EC2, Microsoft Azure VMs, Google Compute Engine. (O provedor cuida do hardware físico e da virtualização; você instala e gerencia o Sistema Operacional, os patches e as aplicações).
    * 3. **PaaS (Plataforma como Serviço)** = Pedir entrega de pizza (Delivery): a pizzaria prepara, assa e entrega quentinha na sua porta. Você não precisa de forno nem de cozinheiro, apenas senta na mesa e come. Exemplos: Google App Engine, AWS Elastic Beanstalk, Heroku. (O provedor cuida do S.O., do banco de dados e do servidor web; você só entra com o seu código de programação e seus dados).
    * 4. **SaaS (Software como Serviço)** = Jantar no restaurante/pizzaria: você senta, é servido pelo garçom, consome a pizza e vai embora sem lavar um único garfo. Exemplos: Gmail, Microsoft 365, Google Docs, Trello. (O provedor cuida de 100% de tudo, o usuário final só usa o sistema pronto via navegador ou aplicativo).
  - Referências: NIST SP 800-145; Microsoft Azure Architecture Center (*Shared responsibility in the cloud*); AWS Whitepaper (*Overview of Amazon Web Services*).
- **Forma**: Redação primorosa, excelente uso dos destaques e listas.
- **Fixação**: 4 questões (`tec_3262172`, `tec_2191504`, `tec_2191506`, `tec_2191508`). As últimas três são questões do Cebraspe em formato Certo/Errado com justificativas sólidas.
- **Sugestão de ação**: AJUSTES PONTUAIS (incorporar matriz de responsabilidade compartilhada e analogia Pizza-as-a-Service).

### Armazenamento em nuvem — `informatica/armazenamento-nuvem`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. A caracterização do armazenamento em nuvem como serviço de aplicação (SaaS), a comparação dos planos gratuitos e ecossistemas (Google Drive 15 GB unificados com Gmail/Fotos; Microsoft OneDrive 5 GB; Dropbox 2 GB; Apple iCloud 5 GB), as regras de compartilhamento de links e a distinção vital entre sincronização e backup estão irrepreensíveis.
- **Lacunas**: Não menciona brevemente as tecnologias de armazenamento de arquivos em nuvem no nível de infraestrutura corporativa cobradas em provas avançadas: armazenamento em blocos (*Block Storage*, como AWS EBS / Azure Managed Disks para máquinas virtuais) versus armazenamento de objetos (*Object Storage*, como Amazon S3 e Azure Blob Storage para arquivos estáticos com metadados via API HTTP).
- **Didática**: Destaque de louvor para o bloco `[!atencao] Sincronização não é backup!`. Essa distinção é a fonte de inúmeras pegadinhas e de prejuízos operacionais graves na administração pública.
- **Como eu explicaria**:
  - Ensinaria o perigo da sincronização automática com a "Analogia do Espelho": "A sincronização automática em nuvem funciona exatamente como um espelho de parede. Se você pentear o cabelo, o reflexo penteia o cabelo. Mas se você pegar uma marreta e quebrar o seu nariz, o reflexo no espelho aparece com o nariz quebrado na mesma fração de segundo! Se um ransomware infectar a sua pasta local e cifrar todos os seus relatórios com extensão bloqueada, o aplicativo do OneDrive/Google Drive entenderá que o arquivo foi modificado e sincronizará imediatamente os arquivos sequestrados para os servidores na nuvem, sobrescrevendo a versão limpa! O verdadeiro backup, por outro lado, é uma fotografia revelada guardada em uma gaveta trancada a chave: o que quer que aconteça no seu quarto hoje, a fotografia tirada ontem continua 100% intacta e recuperável".
  - Associaria à célebre **Regra de Ouro do Backup 3-2-1**: 3 cópias dos dados (1 original + 2 backups), em 2 mídias de tecnologias diferentes (ex: SSD local e Nuvem), com pelo menos 1 cópia mantida fora da sede física (*offsite storage*).
  - Referências: Microsoft Support (*Sincronizar arquivos com o OneDrive no Windows*); Google Drive Help Center; CISA (*Cybersecurity and Infrastructure Security Agency — Data Backup Options*).
- **Forma**: Muito boa, concisa e de leitura agradável.
- **Fixação**: 4 questões (`tec_2017404`, `tec_3754636`, `mentoria_mcn_informatica_225_55532e`, `mentoria_mcn_informatica_227_4464e9`). Comentários completos e corretos.
- **Sugestão de ação**: MANTER.

### Ferramentas colaborativas — `informatica/ferramentas-colaborativas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. As ferramentas de edição em tempo real (Google Workspace, Microsoft 365), suites de comunicação corporativa (Microsoft Teams, Google Meet, Zoom), quadros de tarefas Kanban (Trello, Planner, Asana) e uso dos campos de correio eletrônico estão corretos.
- **Lacunas**:
  1. A explicação sobre o comportamento do campo Cco (Cópia Carbono Oculta / Bcc) é correta, mas falta detalhar o "caso clássico de pegadinha de concurso": se a pessoa que está no campo Cco clicar no botão "Responder a Todos", quem recebe a resposta? Ela responde para o remetente original e para todos os destinatários dos campos Para e Cc, autodenunciando sua presença e expondo aos demais que ela havia recebido uma cópia oculta do e-mail original!
  2. Não aborda as ferramentas de bate-papo assíncrono corporativo e canais com histórico persistente (Slack, Discord, canais de equipes do Teams).
- **Didática**: A organização dos tópicos por propósito prático (Edição, Videoconferência, Gestão de Tarefas, E-mail) é muito intuitiva e direta.
- **Como eu explicaria**:
  - Construiria a "Tabela da Espionagem dos Campos de E-mail":
    * Cenário: O Coronel Comandante envia uma mensagem sobre uma sindicância sigilosa.
      - **De**: `coronel@cbm.pe.gov.br`
      - **Para**: `capitao_alfa@cbm.pe.gov.br`
      - **Cc** (Cópia Carbono): `tenente_bravo@cbm.pe.gov.br`
      - **Cco** (Cópia Carbono Oculta): `major_corregedor@cbm.pe.gov.br`
    * *Quem vê quem?*
      * O Capitão (Para) vê: o Coronel (De) e o Tenente (Cc). **NÃO sabe** que o Major recebeu!
      * O Tenente (Cc) vê: o Coronel (De) e o Capitão (Para). **NÃO sabe** que o Major recebeu!
      * O Major (Cco) vê: **TODOS** (o Coronel, o Capitão e o Tenente).
    * *O que acontece ao clicar em "Responder a Todos"?*
      * Se o Capitão clica em "Responder a Todos": a mensagem vai para o Coronel e para o Tenente. O Major Cco **NÃO recebe** a réplica!
      * Se o Major Cco clica em "Responder a Todos": a resposta dele vai para o Coronel, para o Capitão e para o Tenente! O Major comete um deslize operacional gravíssimo e "entrega o jogo", pois todos os outros descobrem que ele estava bisbilhotando a conversa em cópia oculta!
  - Referências: RFC 5322 (*Internet Message Format*, Section 3.6.3: Destination Address Fields); Microsoft Support (*Adicionar destinatários Cco no Outlook*); Google Workspace Learning Center.
- **Forma**: Clareza, boa distribuição visual e linguagem concisa.
- **Fixação**: 4 questões (`tec_3535128`, `tec_3100334`, `tec_1718894`, `tec_3783660`). Gabaritos e análises de alternativas consistentes.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o esquema prático das pegadinhas de Cco e Responder a Todos).

## Segurança da informação (informatica/seguranca)

### Segurança da informação: controles, terminologia e riscos — `informatica/seguranca-conceitos-controles`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A distinção entre controles preventivos, detectivos, corretivos e compensatórios, a relação ontológica fundamental entre Ameaça, Vulnerabilidade, Ataque, Impacto e Risco, bem como o alinhamento à norma ABNT NBR ISO/IEC 27001 e 27002 estão conceituados com elevado rigor técnico.
- **Lacunas**: Nenhuma lacuna conceitual expressiva. Poderia apenas introduzir a fórmula canônica do risco ($Risco = Ameaça 	imes Vulnerabilidade 	imes Impacto$) para fixação visual da equação que preside os planos diretores de segurança pública.
- **Didática**: Excelente. A analogia com a segurança residencial e patrimonial aplicada aos ativos de dados de segurança pública fixa com perfeição a taxonomia de controles.
- **Como eu explicaria**:
  - Explicaria a Tríade do Risco com a "Analogia da Tempestade e da Janela Quebrada": A **Ameaça** é a tempestade forte com granizo (um agente externo que você não controla); a **Vulnerabilidade** é a janela da viatura ou da sala de rádio que está com o vidro quebrado ou destrancada (uma fraqueza interna sua); o **Risco** é a probabilidade da chuva molhar e inutilizar os rádios comunicadores (o prejuízo caso a ameaça explore a vulnerabilidade). Não podemos impedir a tempestade, mas podemos trocar o vidro (aplicar controle de mitigação da vulnerabilidade) ou contratar seguro (transferência de risco).
  - Tabela dos 4 tratamentos do risco pela ISO 27005: Mitigar/Reduzir (instalar firewall/antivírus), Aceitar (custo de proteção superior ao bem), Evitar/Eliminar (desativar o serviço inseguro) e Transferir/Compartilhar (seguro cibernético ou terceirização em nuvem).
  - Referências: ABNT NBR ISO/IEC 27001:2022; ABNT NBR ISO/IEC 27002:2022; Cartilha de Segurança para a Internet do CERT.br (Fascículo Gestão de Riscos).
- **Forma**: Muito boa, termos em destaque precisos.
- **Fixação**: 3 questões (`mentoria_mcn_informatica_017_b8429b`, `mentoria_mcn_informatica_018_c3cb53`, `mentoria_mcn_informatica_019_9d1d1f`). Comentários analíticos sólidos.
- **Sugestão de ação**: MANTER.

### Princípios da segurança da informação — `informatica/seguranca-principios`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A abordagem da Tríade CID canônica (Confidencialidade, Integridade e Disponibilidade) e suas extensões fundamentais — Autenticidade, Irretratabilidade (Não Repúdio), Conformidade e Legalidade — está rigorosamente embasada nas normas ISO/IEC 27001 e na legislação correlata (Marco Civil da Internet e LAI).
- **Lacunas**: Falta ressaltar expressamente que a **Privacidade** decorre diretamente da Confidencialidade e que a violação da Integridade não requer necessariamente destruição total dos dados: uma alteração minúscula de 1 dígito num Boletim de Ocorrência ou laudo pericial (ex: trocar a placa de um veículo de `ABC-1234` para `ABC-1235`) constitui violação frontal da Integridade da informação.
- **Didática**: Exemplar. A contextualização com a rotina de bombeiros e policiais militares (disponibilidade do sistema 193/190, integridade do laudo de perícia de incêndio e confidencialidade da identidade de testemunhas protegidas) confere valor pedagógico inestimável.
- **Como eu explicaria**:
  - Ensinaria com o mnemônico internacional **"D-I-C-A"** ou **"C-I-D-A-N"**:
    * **C**onfidencialidade: garantir que a informação só seja acessada por quem tem autorização explícita (arma: criptografia).
    * **I**ntegridade: garantir que a informação não seja alterada ou adulterada indevidamente durante o trânsito ou armazenamento (arma: função hash).
    * **D**isponibilidade: garantir que o sistema e a informação estejam prontos e acessíveis no momento exato em que o usuário autorizado precisar (arma: backup, nobreaks, redundância).
    * **A**utenticidade: garantir a verdadeira identidade do autor da ação ou do emissor da mensagem (arma: biometria, senha, token, certificado digital).
    * **N**ão Repúdio (Irretratabilidade): garantir que o autor de uma ação não possa negar juridicamente que a realizou (arma: assinatura digital ICP-Brasil com carimbo do tempo).
  - Referências: ISO/IEC 27000:2020; Lei Federal 12.527/2011 (LAI); Cartilha CERT.br (Cap. Princípios de Segurança).
- **Forma**: Clareza impecável, estrutura fluida.
- **Fixação**: 3 questões (`tec_2420993`, `mentoria_mcn_informatica_020_fa9831`, `mentoria_mcn_informatica_021_f4b669`). Resoluções bem elaboradas.
- **Sugestão de ação**: MANTER.

### Criptografia simétrica, assimétrica e híbrida — `informatica/criptografia`
- Nota: 4 · Prioridade: ALTA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**:
  1. O subtítulo do primeiro grande bloco de conteúdo e o front matter trazem o termo tipograficamente corrompido **"RIPTOLOGIA: Fundamentos da Ciência Criptológica"**, reproduzindo um corte de letra capitular da diagramação original da apostila-fonte (`informatica/a02/s03`). Deve ser corrigido para **"Criptologia: Fundamentos da Ciência Criptológica"**.
  2. A menção ao algoritmo RC4 deve alertar expressamente que ele é considerado formalmente obsoleto e inseguro (RFC 7465 proíbe o uso do RC4 em TLS).
- **Lacunas**:
  1. Falta apresentar a fórmula clássica da quantidade de chaves simétricas exigida em um grupo de $N$ usuários para comunicação ponto-a-ponto segura: $K = rac{N(N - 1)}{2}$. As bancas Cebraspe, FCC e FGV cobram com frequência o cálculo exato para demonstrar por que a criptografia simétrica se torna inviável em redes globais abertas (ex: para 1.000 usuários, seriam necessárias 499.500 chaves secretas compartilhadas!).
  2. Na criptografia assimétrica, falta destacar que para $N$ usuários, são necessários apenas $2N$ chaves no total (1 par por usuário).
- **Didática**: A seção é muito rica em conteúdo técnico e detalhamento histórico, mas ganha força ao sintetizar claramente a tabela de algoritmos simétricos versus assimétricos.
- **Como eu explicaria**:
  - Utilizaria o "Esquema do Cadeado Aberto e da Chave Privada":
    * **Criptografia Simétrica**: Uma chave física idêntica abre e fecha o cofre. Se eu quiser que um colega em Petrolina abra o cofre no Recife, eu preciso levar a chave física até ele por um canal seguro (o grande gargalo da chave secreta). Exemplos: AES, DES, 3DES, RC4, Blowfish.
    * **Criptografia Assimétrica**: Funciona com um cadeado e uma chave. Minha **Chave Pública** é um cadeado aberto que eu distribuo aos milhares para todo o país pela Internet; qualquer pessoa pode colocar uma carta na caixa, fechar o cadeado com um estalo e me enviar. Uma vez travado, nem mesmo quem fechou consegue abrir de novo! Apenas eu, que guardo a **Chave Privada** no meu bolso, tenho o segredo para abrir o cadeado e ler a carta. Exemplos: RSA, ECC (curvas elípticas), Diffie-Hellman.
    * **Criptografia Híbrida**: O melhor dos dois mundos. A criptografia assimétrica (lenta e pesada) é usada nos primeiros 5 milissegundos da conexão (handshake TLS) apenas para entregar com segurança uma chave simétrica temporária gerada aleatoriamente na sessão. Uma vez entregue a chave, os gigabytes de dados do vídeo ou da navegação são cifrados via simétrica (AES-GCM), que é centenas de vezes mais rápida em nível de processador.
  - Referências: RFC 8446 (*The Transport Layer Security (TLS) Protocol Version 1.3*); Ferguson, N.; Schneier, B.; Kohno, T. *Cryptography Engineering*; Stallings, W. *Criptografia e Segurança de Redes* (6ª ed.).
- **Forma**: Correção urgente do erro tipográfico no título "RIPTOLOGIA" -> "Criptologia".
- **Fixação**: Contém 3 questões (`mentoria_mcn_informatica_025_8861a4`, `mentoria_mcn_informatica_026_6f95b5`, `mentoria_mcn_informatica_027_fa1449`). Para uma seção robusta de 6.033 palavras, recomenda-se elevar a fixação para 6 questões.
- **Sugestão de ação**: REESCREVER PARTE (corrigir o título RIPTOLOGIA, incluir fórmula de cálculo de chaves $N(N-1)/2$ e ampliar questões de fixação).

### Autenticação e seus fatores — `informatica/autenticacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A sistematização dos fatores canônicos de autenticação (Conhecimento: o que você sabe; Inerência: o que você é; Posse: o que você tem) e dos fatores contextuais modernos (Onde você está / O que você faz), assim como a definição precisa de Autenticação Multifator (MFA — exigência obrigatória de fatores de categorias distintas) estão perfeitas.
- **Lacunas**: Seria muito oportuno destacar a armadilha mais manjada de concurso sobre MFA: exigir "senha do sistema + senha do banco" ou "senha + pergunta de segurança" **NÃO é duplo fator**, mas sim autenticação de fator duplo da mesma categoria (duplo conhecimento). Para ser MFA legítimo, é mandatório combinar categorias ontológicas diferentes (ex: senha [conhecimento] + biometria [inerência] ou token celular OTP [posse]).
- **Didática**: A taxonomia apresentada é límpida, com excelente diferenciação entre biometrias estáticas (impressão digital, íris, retina, geometria da face) e biometrias comportamentais (ritmo de digitação, dinâmica de assinatura).
- **Como eu explicaria**:
  - Sistematizaria o checklist definitivo da MFA em 3 caixas estanques:
    * Caixa 1 (Saber): Senha alfanumérica, código PIN, padrão de desenho geométrico em tela.
    * Caixa 2 (Ter): Cartão magnético com chip, token gerador de senhas temporárias (TOTP), aplicativo autenticador no smartphone (Google Authenticator, Microsoft Authenticator), chave física FIDO2/U2F (YubiKey).
    * Caixa 3 (Ser): Leitura biométrica de impressão digital, escaneamento de retina, mapeamento de íris, reconhecimento facial 3D, timbre de voz.
    * *Regra de Ouro do Concurso*: Autenticação em Duas Etapas (2FA) = Escolha obrigatória de 1 elemento de uma caixa diferente! Caixa 1 + Caixa 1 = Apenas duas senhas (fator único repetido). Caixa 1 + Caixa 2 ou Caixa 1 + Caixa 3 = MFA genuíno.
  - Referências: NIST SP 800-63B (*Digital Identity Guidelines: Authentication and Lifecycle Management*); Cartilha de Segurança para a Internet do CERT.br (Fascículo Autenticação).
- **Forma**: Muito boa, excelente ritmo expositivo.
- **Fixação**: 3 questões (`mentoria_mcn_informatica_028_cbb0b2`, `mentoria_mcn_informatica_029_62ae4a`, `mentoria_mcn_informatica_030_071060`). Gabaritos e análises irretocáveis.
- **Sugestão de ação**: MANTER.

### Assinatura digital e funções hash — `informatica/assinatura-digital-hash`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização das propriedades matemáticas de uma função de resumo criptográfico (hash unidirecional/one-way, tamanho de saída fixo/digest, resistência a pré-imagem e resistência a colisões/efeito avalanche), os algoritmos MD5 e SHA-1 (obsoletos) versus SHA-256/SHA-512 e SHA-3, e o fluxo da assinatura digital estão absolutamente corretos.
- **Lacunas**: Falta gravar a ferro e fogo a **pegadinha número 1 do Cebraspe em segurança da informação**: *"A assinatura digital garante a Confidencialidade do documento?"* **NÃO!** A assinatura digital garante estritamente três princípios: **Autenticidade**, **Integridade** e **Não Repúdio (Irretratabilidade)**. O documento assinado digitalmente não fica em segredo: qualquer pessoa que possua a chave pública do autor pode decifrar o hash e ler o documento normalmente. Para haver confidencialidade (sigilo), o documento precisa sofrer uma cifragem adicional separada com a chave pública do destinatário.
- **Didática**: A analogia forense da cadeia de custódia e do DNA digital é excelente para fixar a finalidade do hash na preservação probatória penal e pericial militar.
- **Como eu explicaria**:
  - Ensinaria o algoritmo da Assinatura Digital como o "Lacre de Chumbo com Selo Notarial":
    * 1º Passo (Resumo): Pega-se o arquivo de 100 páginas do inquérito e passa-se pela função matemática SHA-256. Dela sai uma "impressão digital" única de 256 bits (o hash). Se mudar uma vírgula no inquérito, o hash resultante muda completamente (efeito avalanche).
    * 2º Passo (Assinatura): O autor pega a sua **CHAVE PRIVADA** (que só ele possui no mundo) e cifra esse hash. Esse hash cifrado com a chave privada do autor É a Assinatura Digital!
    * 3º Passo (Verificação pelo Receptor): O destinatário pega o documento e calcula o hash dele usando o mesmo algoritmo SHA-256. Em seguida, pega a **CHAVE PÚBLICA DO AUTOR** e decifra a assinatura digital anexada. Se o hash decifrado for rigorosamente idêntico ao hash que o receptor acabou de calcular, prova-se:
      1. Que só o dono da chave privada poderia ter assinado (Autenticidade);
      2. Que o arquivo não sofreu a mínima alteração no caminho (Integridade);
      3. Que o autor não pode negar perante a Justiça que assinou (Não Repúdio).
  - Referências: RFC 1321 (MD5); FIPS PUB 180-4 (*Secure Hash Standard - SHS*); ICP-Brasil (DOC-ICP-01); Stallings, W.
- **Forma**: Clareza técnica modelar.
- **Fixação**: 3 questões (`mentoria_mcn_informatica_031_02377b`, `mentoria_mcn_informatica_032_8d3e91`, `mentoria_mcn_informatica_033_09593c`).
- **Sugestão de ação**: MANTER (apenas reforçar o alerta visual da pegadinha de Confidencialidade).

### Controle de acesso e classificação da informação — `informatica/controle-acesso-classificacao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A tríade de controle de acesso (Identificação, Autenticação e Autorização), os modelos fundamentais DAC (*Discretionary Access Control*), MAC (*Mandatory Access Control*), RBAC (*Role-Based Access Control*) e ABAC (*Attribute-Based Access Control*), e a governança de dados estão perfeitamente delineados.
- **Lacunas**:
  1. No tópico de classificação da informação, a seção menciona os rótulos de forma geral, mas não integra expressamente a tabela de prazos máximos de sigilo da **Lei de Acesso à Informação (Lei Federal nº 12.527/2011 - LAI)**, tópico transversal onipresente em concursos civis e militares de Pernambuco e federais:
     * **Reservada**: prazo máximo de 5 anos;
     * **Secreta**: prazo máximo de 15 anos;
     * **Ultrassecreta**: prazo máximo de 25 anos (renovável uma única vez por igual período).
  2. A revisão anterior (`controle-acesso-classificacao.revisao.md`) pontuou a existência de questão inédita que deveria ser harmonizada com o banco oficial de questões do acervo.
- **Didática**: A distinção entre Identificação ("Eu sou o Capitão Silva"), Autenticação ("Aqui está minha senha e biometria provando que sou eu") e Autorização ("O sistema concede permissão para ler o inquérito X, mas bloqueia o inquérito Y") é claríssima.
- **Como eu explicaria**:
  - Explicaria os modelos com a metáfora dos "Regimes de Condomínio e Quartel":
    * **DAC** (Discricionário): O dono do arquivo decide quem pode acessar. (Você é dono do seu apartamento; você convida e entrega a chave para quem quiser, podendo revogar a qualquer hora).
    * **MAC** (Mandatório): O sistema de segurança central impõe regras rígidas baseadas em rótulos e etiquetas de segurança; nem o criador do arquivo pode abrir mão da regra se o usuário não tiver credencial de segurança de nível igual ou superior. (Acesso a salas de guerra e arquivos secretos das Forças Armadas).
    * **RBAC** (Baseado em Papéis / Funções): As permissões são atreladas ao cargo ou à função ocupada, e não ao CPF da pessoa física. (A permissão de aprovar escala de plantão pertence ao papel "Chefe de Operações"; quem assumir esse posto herda a permissão automaticamente).
  - Tabela dos prazos de sigilo da LAI (5 - 15 - 25 anos).
  - Referências: Lei Federal 12.527/2011 (arts. 23 e 24); NIST SP 800-162 (*Guide to Attribute Based Access Control*); Sandhu, R. S. et al. (*Role-Based Access Control Models*).
- **Forma**: Boa estruturação.
- **Fixação**: Contém 4 questões (`tec_2422033`, `mentoria_mcn_informatica_034_3519ff`, `tec_3754372` e `tec_3840977`). Resolver os avisos de exportação da fixação apontados na revisão.
- **Sugestão de ação**: AJUSTES PONTUAIS (incorporar prazos de sigilo da LAI 12.527/2011 e sanear fixação).

### Certificado digital e ICP-Brasil — `informatica/certificado-digital-icp`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização do padrão ITU-T X.509 v3, a estrutura hierárquica e uniraiz da ICP-Brasil instituída pela MP 2.200-2/2001, a hierarquia Autoridade Certificadora Raiz (ITI - Instituto Nacional de Tecnologia da Informação), ACs de 1º e 2º nível, Autoridades de Registro (AR) e Autoridades Certificadoras do Tempo (ACT), além dos mecanismos de verificação de revogação (LCR e OCSP) estão plenamente exatos.
- **Lacunas**:
  1. Falta detalhar o confronto prático entre as duas principais mídias da ICP-Brasil cobradas em provas:
     * **Tipo A1**: chave privada armazenada em arquivo de software no disco rígido do próprio computador ou celular, validade de 1 ano, menor custo, porém vulnerável a cópias ou exportações indevidas do arquivo `.pfx` / `.p12`.
     * **Tipo A3**: chave privada gerada e gravada em hardware criptográfico inviolável (Smartcard ou Token USB criptográfico homologado pelo ITI), validade de até 3 a 5 anos, impossível de ser exportada ou clonada; a assinatura é processada dentro do próprio chip do token.
  2. Citar brevemente os certificados do tipo S (Sigilo/Confidencialidade) e tipo T (Carimbo do Tempo / *Time Stamping*).
- **Didática**: A analogia do Certificado Digital com a Carteira de Identidade (RG eletrônico) autenticada por um cartório público oficial é muito funcional para quem nunca operou com tokens.
- **Como eu explicaria**:
  - Utilizaria o "Esquema do Cartório Digital da República":
    * O **ITI** é o "Tribunal de Justiça Criptográfico do Brasil": é a única Autoridade Certificadora Raiz (AC-Raiz). Ele não vende certificado na ponta para o cidadão; ele apenas audita e assina os certificados das ACs de primeiro nível.
    * As **ACs** (Autoridades Certificadoras, como Receita Federal, Serpro, Certisign, Caixa) são os "Tabelionatos de Notas": emitem, assinam e revogam certificados digitais.
    * As **ARs** (Autoridades de Registro) são os "Balcões de Atendimento": conferem fisicamente o documento do cidadão, colhem a biometria presencial ou por videoconferência e encaminham a solicitação para a AC emitir.
    * A **LCR** (Lista de Certificados Revogados) é o "Mural de Cheques Sustados do Banco": uma lista estática atualizada periodicamente. Se o token foi roubado às 14h, mas a LCR só atualiza às 18h, há uma janela de risco.
    * O **OCSP** (*Online Certificate Status Protocol*) é a "Consulta de Saldo na Maquininha de Cartão em Tempo Real": consulta instantânea online sobre a validade do certificado na fração de segundo da assinatura.
  - Referências: Medida Provisória nº 2.200-2/2001; Instituto Nacional de Tecnologia da Informação (ITI — www.gov.br/iti); Padrão ITU-T X.509; RFC 6960 (OCSP).
- **Forma**: Muito boa, estrutura límpida.
- **Fixação**: Contém 3 questões (`tec_2422035`, `mentoria_mcn_informatica_035_78fb86`, `mentoria_mcn_informatica_036_976077`). Elevar para 4 questões dada a extensão de 3.787 palavras.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar quadro comparativo A1 vs A3 e expandir fixação para 4 questões).

### Malwares: conceitos e vírus — `informatica/malwares-conceitos-virus`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A definição formal de malware, os vetores de infecção baseados na Cartilha do CERT.br, a taxonomia de ameaças cibernéticas e a caracterização cirúrgica do **Vírus de Computador** (código malicioso parasita que DEPENDE obrigatoriamente de um arquivo hospedeiro legítimo e de uma ação intencional do usuário para ser executado) estão impecáveis.
- **Lacunas**: Nenhuma lacuna conceitual relevante. Os subtipos de vírus (de boot/setor de inicialização, de macro no Office, de arquivo executável, polimórficos, metamórficos e stealth/furtivos) estão amplamente cobertos.
- **Didática**: A analogia biológica entre o vírus de computador e o vírus biológico (que precisa invadir uma célula humana hospedeira para replicar seu material genético) é perfeita e desmonta a pegadinha clássica de bancas que dizem que o vírus é autônomo.
- **Como eu explicaria**:
  - Ensinaria o "Triângulo do Vírus de Computador":
    * 1. **Precisa de Hospedeiro**: O vírus nunca viaja sozinho como um arquivo independente `virus.exe`. Ele se aloja sorrateiramente dentro de um programa legítimo (`calc.exe`, `relatorio.docx`, `planilha.xlsm`) ou no setor de boot da partição (MBR/VBR).
    * 2. **Precisa de Execução do Usuário**: Se o arquivo infectado ficar apenas guardado no pendrive ou anexado no e-mail sem ninguém dar dois cliques ou abrir, o vírus permanece dormente e inofensivo. Ele só ganha vida quando o usuário executa o hospedeiro!
    * 3. **Propagação por Contágio**: Ao ser executado, o código malicioso procura outros arquivos saudáveis no disco rígido ou na rede local e injeta uma cópia de si mesmo dentro deles.
  - Referências: Cartilha de Segurança para a Internet do CERT.br (Cap. Códigos Maliciosos / Malware); Tanenbaum, A. S. *Sistemas Operacionais Modernos* (Cap. 9: Segurança).
- **Forma**: Muito boa. Texto longo (5.051 palavras), porém com excelente ritmo de leitura.
- **Fixação**: 6 questões de excelente nível (`tec_2421041`, `tec_2421051`, `tec_2421054`, `tec_2421071`, `tec_2421074`, `tec_2421078`). Justificativas dissecando cada alternativa.
- **Sugestão de ação**: MANTER.

### Worm, bot, cavalo de troia, spyware, backdoor e rootkit — `informatica/worm-bot-trojan-spyware-rootkit`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização do Worm (verme autônomo da rede, auto-replicante, que explora vulnerabilidades ativas em serviços de rede sem exigir hospedeiro nem ação humana, gerando degradação massiva de tráfego), Bot/Botnet (máquinas zumbis controladas remotamente via C&C), Cavalo de Troia / Trojan (apresenta-se como utilitário útil ou jogo inofensivo, mas executa ações ocultas nocivas; NÃO se auto-replica), Spyware, Backdoor e Rootkit está perfeita.
- **Lacunas**:
  1. A explicação sobre o Rootkit pode ser ainda mais contundente ao destacar o seu nível operacional de residência: ele atua no nível do **Kernel / Ring 0** do Sistema Operacional, interceptando as chamadas de sistema da API do Windows/Linux (`System Calls`), o que lhe confere a capacidade de ocultar seus próprios processos da lista do Gerenciador de Tarefas (`taskmgr.exe`) e dos comandos de terminal.
  2. Falta citar os subtipos de cavalos de troia mais recorrentes em editais policiais: Trojan Downloader, Trojan Dropper, Trojan Banker (específico para desvio de transações bancárias) e Trojan Backdoor / RAT (*Remote Access Trojan*).
- **Didática**: A tabela comparativa entre Vírus, Worm e Trojan é o instrumento pedagógico de maior impacto para gabaritar provas de informática.
- **Como eu explicaria**:
  - Ensinaria a "Tríade da Diferença Fundamental":
    * **VÍRUS**: *O Parasita*. Precisa de hospedeiro + Precisa de clique do usuário + Infecta outros arquivos locais.
    * **WORM**: *O Verme Autônomo*. NÃO precisa de hospedeiro + NÃO precisa de ação humana + Rasteja sozinho pela rede local explorando falhas de segurança abertas e consome toda a banda da instituição até derrubar roteadores.
    * **TROJAN (Cavalo de Troia)**: *O Presente de Grego*. Apresenta-se como um protetor de tela bonito, um jogo ou um gerador de PDF pirata. Você executa achando que é bom, mas ele abre a porta dos fundos da sua máquina (**Backdoor**) para o criminoso entrar. **NÃO se replica sozinho!** (O presente de Troia na mitologia grega não se multiplicou em 10 cavalos; era apenas um cavalo de madeira que escondeu soldados inimigos dentro dos portões da cidade).
  - Referências: CERT.br (Cartilha de Segurança para a Internet, Cap. Códigos Maliciosos); NIST SP 800-83 Rev. 1 (*Guide to Malware Incident Prevention and Handling*).
- **Forma**: Boa estruturação.
- **Fixação**: Apenas 2 questões (`mentoria_mcn_informatica_037_ad1da4`, `mentoria_mcn_informatica_038_52702a`). Para 4.101 palavras, a fixação deve ser expandida para 5 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (incorporar detalhamento de Kernel nos Rootkits, subtipos de Trojans e elevar fixação para 5 questões).

### Ransomware, keylogger, sniffer, bomba lógica e outros malwares — `informatica/ransomware-keylogger-outros`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização do Ransomware (cifragem maliciosa de arquivos e sequestro digital de ativos com exigência de resgate em criptomoedas), as duas modalidades (Ransomware Locker, que bloqueia o acesso à interface da máquina, e Ransomware Crypto, que cifra os arquivos confidenciais), Keyloggers (interceptação de teclado físico), Screenloggers (captura de área ao redor do clique do mouse), Sniffers (analisadores de pacotes em modo promíscuo na rede) e Bombas Lógicas (*Logic Bombs* dormentes aguardando gatilho de data ou evento) estão irrepreensíveis.
- **Lacunas**: Poderia apenas acrescentar menção ao fenômeno moderno da **Dupla Extorsão** (*Double Extortion*) praticada por grupos de ransomware: além de cifrar os arquivos locais, o grupo faz exfiltração prévia dos dados confidenciais e ameaça vazar as informações sigilosas da corporação na *Dark Web* caso o resgate não seja pago.
- **Didática**: Excelente. A seção deixa perfeitamente claro que o pagamento do resgate exigido pelos cibercriminosos não oferece nenhuma garantia jurídica ou técnica de recebimento da chave de decifragem, além de alimentar o financiamento de facções cibercriminosas.
- **Como eu explicaria**:
  - Ensinaria o Keylogger versus Screenlogger com o caso do Internet Banking: "Antigamente, vírus espiões instalavam **Keyloggers** de teclado. O usuário digitava a senha no teclado físico do notebook e o espião capturava cada tecla. Para combater isso, os bancos criaram o *Teclado Virtual*, onde o correntista clica com o mouse sobre os números na tela. Em resposta, os criminosos desenvolveram os **Screenloggers**: a cada clique do mouse, o malware tira um 'print' minúsculo de uma moldura de $50 	imes 50$ pixels ao redor da ponta do cursor, fotografando exatamente o número que o usuário acabou de clicar!".
  - Para a Bomba Lógica (*Logic Bomb*): "É a mina terrestre da informática corporativa. Não se espalha pela rede nem se replica. Fica enterrada silenciosamente no código da folha de pagamento ou do banco de dados, configurada para explodir apenas sob uma condição específica: ex: 'Se o nome do programador for excluído da folha de pagamento por demissão, apague todas as tabelas do servidor às 00:00 de sexta-feira'".
  - Referências: CERT.br (Cartilha de Segurança — Fascículo Ransomware); CISA (*Stop Ransomware Guide*); FBI Cyber Division.
- **Forma**: Muito boa redação, tópicos concisos e diretos.
- **Fixação**: 3 questões (`tec_2421079`, `mentoria_mcn_informatica_039_d4ff10`, `mentoria_mcn_informatica_040_303aa2`). Comentários bem instruídos.
- **Sugestão de ação**: MANTER.

### Ataques: força bruta, negações de serviço e spoofing — `informatica/ataques-forca-bruta-dos-spoofing`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A distinção entre ataque de força bruta (*Brute Force*, tentativa e erro exaustiva por permutação de caracteres) e ataque de dicionário (*Dictionary Attack*, baseado em listas de senhas frequentes e vazamentos conhecidos), ataques de negação de serviço (DoS centralizado versus DDoS distribuído com botnets, SYN Flood e amplificação UDP/DNS), e ataques de falsificação de identidade (*Spoofing*: IP Spoofing, MAC Spoofing e E-mail Spoofing) estão corretos.
- **Lacunas**:
  1. A seção não detalha o mecanismo clássico do **SYN Flood** na negação de serviço: exploração do *three-way handshake* do TCP, no qual o atacante envia milhares de pacotes SYN falsificados e nunca responde o ACK final, deixando as portas do servidor cheias de conexões semi-abertas (*half-open connections*) na fila de escuta até o esgotamento total da memória do sistema.
  2. Falta diferenciar formalmente **Spoofing** (falsificação / mascaramento de endereço ou identidade de origem) de **Sniffing** (interceptação passiva / escuta clandestina de pacotes no enlace).
- **Didática**: A analogia das portas giratórias ou do trânsito na entrada de um evento é boa para ilustrar o DDoS, mas deve reforçar que o objetivo do DoS/DDoS não é roubar dados, mas sim **derrubar a Disponibilidade** do serviço.
- **Como eu explicaria**:
  - Explicaria o DDoS com a "Analogia da Trote Telefônico Coordenado no 193 dos Bombeiros": Se uma única pessoa ligar sem parar para o 193 falando bobagens (DoS), o atendente identifica o número do chamador e bloqueia aquela linha com facilidade. Mas se uma facção criminosa contratar 5.000 pessoas no Brasil inteiro para ligarem exatamente às 10h00 da manhã para a central do 193 ao mesmo tempo (DDoS distribuído com botnet), todas as linhas de emergência ficarão ocupadas. Quando um cidadão comum com a casa em chamas tentar ligar para pedir socorro, ele receberá sinal de ocupado. Os computadores da corporação não foram invadidos nem arquivos foram roubados: o ataque mirou e aniquilou a **Disponibilidade** do serviço!
  - Regra de ouro da banca: *Sniffing = Farejar / Ouvir*; *Spoofing = Mascarar / Falsificar*.
  - Referências: RFC 4987 (*TCP SYN Flooding Attacks and Common Mitigations*); NIST SP 800-42 (*Guidelines on Network Defense*); Cartilha CERT.br (Cap. Golpes na Internet).
- **Forma**: Boa estruturação.
- **Fixação**: 3 questões (`tec_2421008`, `mentoria_mcn_informatica_022_b8fbcc`, `mentoria_mcn_informatica_023_ec94c1`). Para 3.542 palavras, o validador alertou para ampliação para 4 a 10 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar explicação do SYN Flood, distinção Sniffing x Spoofing e ampliar fixação para 4 questões).

### Phishing e golpes de engenharia social — `informatica/phishing-engenharia-social`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização da engenharia social como a exploração sistemática da vulnerabilidade do comportamento humano (confiança, curiosidade, medo, autoridade e senso de urgência), as modalidades de Phishing Scam, Smishing (phishing via SMS) e Pharming (envenenamento de cache DNS ou adulteração do arquivo local `hosts`) estão expostas com precisão técnica modelar.
- **Lacunas**: Nenhuma lacuna expressiva. A seção já contempla a distinção entre phishing comum em massa e os ataques direcionados.
- **Didática**: Magnífica. O quadro `[!pegadinha]` sobre a diferença entre Phishing e Pharming é um dos melhores de todo o acervo.
- **Como eu explicaria**:
  - Ensinaria o Pharming com a "Analogia da Troca da Placa da Rodovia":
    * No **Phishing**, o criminoso te entrega um folheto falso na rua (um e-mail malicioso dizendo: "Clique aqui para atualizar sua senha do banco"). Se você for esperto e não clicar, não acontece nada.
    * No **Pharming**, você é extremamente cauteloso: você abre o seu navegador limpo e digita manualmente `www.bancodobrasil.com.br` letra por letra na barra de endereços. **Ainda assim você cai no golpe!** Por quê? Porque o invasor infectou o roteador da sua casa ou envenenou o servidor DNS (DNS Cache Poisoning). Quando seu navegador pergunta para a internet "Qual é o IP do Banco do Brasil?", o DNS envenenado responde o IP falso do computador do hacker na Rússia! É como se alguém tivesse ido de madrugada na rodovia e virado a placa que indicava o hospital para apontar para a entrada de uma emboscada no matagal.
  - Mnemônico dos golpes derivados de Phishing:
    * **Phishing**: e-mail e mensagens web gerais;
    * **Smishing**: **S**MS de celular falso com link malicioso;
    * **Vishing**: **V**oz (ligação telefônica simulando falso gerente de banco ou falsa delegacia);
    * **Pharming**: envenenamento de rota / DNS (*Farm* de vítimas sem clique em link).
  - Referências: Cartilha de Segurança para a Internet do CERT.br (Fascículo Engenharia Social e Fascículo Golpes na Internet); APWG (*Anti-Phishing Working Group*).
- **Forma**: Muito boa diagramação e equilíbrio de blocos.
- **Fixação**: 3 questões (`tec_2421010`, `tec_2421011`, `mentoria_mcn_informatica_024_02a806`). Gabaritos e análises perfeitos.
- **Sugestão de ação**: MANTER.

### Spear phishing, hoax, man-in-the-middle, SQL injection e fraudes — `informatica/golpes-mitm-sql-injection`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O conceito de Spear Phishing (pescaria com arpão: altamente personalizada, com engenharia social profunda mirando cargos de diretoria e comando — Whaling), Hoax (boatos eletrônicos e desinformação com correntes pedindo repasse urgente), Man-in-the-Middle (MitM, interceptação ativa/passiva de pacotes), Defacement (desfiguração ou pichação da página web visual de um portal institucional) e SQL Injection (injeção de comandos SQL arbitrários em campos de texto sem sanitização para contornar autenticação ou descarregar tabelas inteiras) estão tratados com perfeição.
- **Lacunas**: Nenhuma lacuna grave. Poderia apenas pontuar que a prevenção definitiva contra SQL Injection consiste no uso de consultas parametrizadas (*Prepared Statements*) e sanitização estrita de entradas, e contra Defacement na separação de privilégios de escrita nos diretórios do servidor web (`www-data`).
- **Didática**: A metáfora da pesca para contrastar o Phishing tradicional (jogar rede de arrasto no oceano torcendo para qualquer peixe desavisado cair) versus Spear Phishing (pesca submarina com arpão mirando especificamente o comandante do batalhão) é memorável e cirúrgica.
- **Como eu explicaria**:
  - Explicaria a Injeção de SQL (SQLi) com o "Truque da Identidade na Portaria": Imagine que na portaria do quartel o guarda pergunta seu nome para consultar no computador: `SELECT * FROM Oficiais WHERE Nome = '$NomeDigitado'`. O invasor digita no campo de texto: `' OR '1'='1`. A consulta montada pelo sistema vira: `SELECT * FROM Oficiais WHERE Nome = '' OR '1'='1'`. Como a condição lógica `'1'='1'` é invariavelmente e eternamente VERDADEIRA para todas as linhas da tabela, o banco de dados aprova o login sem checar senha nenhuma e abre as portas da corporação para o invasor!
  - Para o **Man-in-the-Middle (MitM)**: A analogia do carteiro espião que intercepta as cartas entre duas pessoas, abre no vapor, lê, anota o teor, altera o valor do depósito e fecha o envelope antes de entregar para o destinatário, sem que nenhum dos dois perceba a adulteração.
  - Referências: OWASP Top 10 (Injection, Cryptographic Failures); Cartilha CERT.br; MITRE ATT&CK Framework.
- **Forma**: Muito bem articulada.
- **Fixação**: 3 questões (`tec_2421012`, `tec_2421028`, `mentoria_mcn_informatica_041_4684fe`). Justificativas didáticas e densas.
- **Sugestão de ação**: MANTER.

### Ferramentas antimalware — `informatica/antimalware`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização das técnicas de detecção dos softwares antivírus/antimalware:
  1. Baseada em Assinatura (*Signature-based*, rápida, porém vulnerável a ameaças desconhecidas de dia zero);
  2. Heurística (*Heuristic analysis*, busca de trechos e padrões suspeitos no código compilado de programas);
  3. Comportamental / Dinâmica (*Behavioral / Sandbox*, execução do arquivo suspeito em ambiente virtual isolado observando tentativas de gravação em chaves de boot do registro, injeção de processos ou comunicações com IPs de C&C);
  4. Verificação de Integridade (cálculo e comparação contínua de hashes de arquivos de sistema).
  O alerta sobre o risco de conflito ao instalar múltiplos antivírus residentes ao mesmo tempo está impecável.
- **Lacunas**: Seria oportuno acrescentar menção às ferramentas integradas modernas dos sistemas operacionais atuais, em especial o **Microsoft Defender Antivirus** (nativo do Windows 10 e Windows 11), destacando que ele é uma solução completa de primeira linha, dispensando a instalação obrigatória de softwares antivírus de terceiros em ambientes corporativos padronizados.
- **Didática**: A analogia das 4 técnicas com a segurança de um aeroporto ou quartel (1. Assinatura = olhar foto na lista de procurados da Interpol; 2. Heurística = desconfiar do sujeito suando frio e com casaco pesado no calor de 40 graus; 3. Comportamental = levar o suspeito para a sala de inspeção e ver se ele tenta sacar uma arma; 4. Integridade = pesar a bagagem lacrada para ver se alguém mexeu no peso) é um show de didática policial.
- **Como eu explicaria**:
  - Ensinaria o conceito de **Zero-Day (Dia Zero)**: Uma vulnerabilidade ou malware de Dia Zero é aquele que acabou de ser descoberto pelos invasores e para o qual o fabricante do software AINDA NÃO lançou nenhuma atualização de segurança (*patch*), e os laboratórios de antivírus AINDA NÃO cadastraram sua assinatura no banco de dados. Portanto, nenhum antivírus puramente baseado em assinatura consegue barrá-lo — apenas a análise heurística ou comportamental (sandbox) pode detê-lo!
  - Referências: NIST SP 800-83 Rev. 1; Microsoft Learn (Microsoft Defender for Endpoint & Antivirus documentation); Cartilha CERT.br.
- **Forma**: Texto muito denso e completo (5.835 palavras).
- **Fixação**: Bateria robusta com 8 questões (`tec_2422037`, `tec_2422046`, `tec_2422047`, `tec_2422048`, `tec_2422050`, `tec_2422051`, `tec_2422053`, `tec_2422055`). Todas dissecando minuciosamente os distratores.
- **Sugestão de ação**: MANTER.

### Firewall e proxy — `informatica/firewall-proxy`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização do Firewall como mecanismo de controle de tráfego de borda (hardware ou software) baseado em Listas de Controle de Acesso (ACLs com endereço IP origem/destino, porta de serviço e protocolo), as gerações tecnológicas (Firewall Stateless / Filtro de pacotes simples de camadas 3 e 4; Firewall Stateful / Inspeção de estados com tabela dinâmica de conexões ativas; Firewall de Aplicação / WAF / NGFW de camada 7), bem como a atuação de Servidores Proxy diretos e reversos estão perfeitas.
- **Lacunas**: Nenhuma lacuna técnica. A seção inclusive desmonta magistralmente o que o firewall NÃO faz (não remove vírus do computador, não protege contra pendrive infectado plugado fisicamente na máquina e não impede usuários autorizados de fazerem bobagens).
- **Didática**: Excelente. A analogia da guarita do quartel militar e do porteiro de condomínio para o firewall, e do procurador legal/garçom para o servidor proxy torna os conceitos acessíveis a qualquer candidato.
- **Como eu explicaria**:
  - Ensinaria o "Mito do Firewall Mágico": "Muitos candidatos acham que o Firewall é um escudo místico que protege o computador de absolutamente tudo. Isso é falso! O Firewall é apenas a guarita da entrada do quartel: ele confere a placa do carro (endereço IP) e o tipo do veículo (porta de serviço). Se um caminhão com placa autorizada passar pela guarita trazendo caixas de dinamite escondidas debaixo de um carregamento de arroz (tráfego HTTP na porta 80 carregando um malware), o firewall simples libera a entrada! A inspeção do conteúdo das caixas depende do Antivírus ou de um Firewall de Próxima Geração (NGFW)".
  - Diferença direta entre Proxy Direto e Reverso:
    * **Proxy Direto**: Fica na frente dos clientes corporativos navegando para a internet aberta (esconde os IPs internos das máquinas dos bombeiros, faz cache de páginas web e bloqueia sites de redes sociais no expediente).
    * **Proxy Reverso**: Fica na frente dos servidores institucionais da corporação recebendo o tráfego da população (faz balanceamento de carga entre múltiplos servidores, descarrega criptografia SSL/TLS e protege os servidores reais contra ataques diretos da Web).
  - Referências: RFC 2979 (*Characteristics of Firewalls*); NIST SP 800-41 Rev. 1 (*Guidelines on Firewalls and Firewall Policy*); Tanenbaum, A. S. *Redes de Computadores*.
- **Forma**: Texto monumental e riquíssimo (7.653 palavras).
- **Fixação**: Bateria exemplar com 10 questões de concursos (`tec_2422056`, `tec_2422057`, `tec_2422058`, `tec_2422060`, `tec_2422061`, `tec_2422062`, `tec_2422063`, `tec_2422065`, `tec_2422066`, `tec_2422068`).
- **Sugestão de ação**: MANTER.

### Cópias de segurança (backup) e restauração — `informatica/backup`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A caracterização das modalidades de cópia de segurança (Backup Completo / Full, Backup Incremental, Backup Diferencial, Backup de Cópia / Copy e Backup Diário), o funcionamento lógico do atributo de arquivamento (Bit de Arquivo / *Archive Bit*), e os cenários matemáticos de tempo de execução versus tempo e complexidade de restauração estão impecáveis.
- **Lacunas**: Nenhuma lacuna. A seção trata aprofundadamente do ciclo semanal de backup e da fórmula canônica de recuperação de dados.
- **Didática**: A tabela de comparação passo a passo entre a rotina Incremental e Diferencial ao longo dos dias da semana (Segunda a Sexta-feira) é uma das peças didáticas mais brilhantes de todo o acervo do MentorIA, aniquilando a dúvida mais cruel de bancas como Cebraspe, FCC e FGV.
- **Como eu explicaria**:
  - Ensinaria com a regra do "Bit de Arquivo e o Post-it":
    * Quando você cria ou altera um arquivo no computador, o Windows automaticamente cola um Post-it amarelo nele com os dizeres: "Fui modificado! Preciso de backup!" (Bit Archive = 1).
    * **Backup Completo (Full)**: Copia absolutamente todos os arquivos do disco e **ARRANCA** o Post-it de todos eles (Bit Archive = 0).
    * **Backup Incremental**: Copia apenas os arquivos que estão com o Post-it colado (aqueles criados ou alterados desde o último backup de qualquer tipo) e **ARRANCA** o Post-it (Bit Archive = 0).
      - *Vantagem*: É o backup diário mais rápido e que gasta menos espaço em disco.
      - *Desvantagem na Restauração*: Se o servidor queimar na quinta-feira à tarde, você precisará restaurar o Full de domingo + o Incremental de segunda + o de terça + o de quarta em ordem estrita! Se a fita de terça quebrar, você perde a cadeia de dados.
    * **Backup Diferencial**: Copia todos os arquivos que estão com o Post-it colado (aqueles alterados desde o último backup COMPLETO), mas **NÃO ARRANCA O POST-IT** (o Post-it permanece colado, Bit Archive = 1)!
      - *Vantagem na Restauração*: Se queimar na quinta-feira, você só precisa de DUAS mídias: o Full de domingo + o ÚLTIMO Diferencial de quarta-feira!
      - *Desvantagem no Backup*: A cada dia que passa na semana, o backup diferencial vai ficando maior e mais demorado, pois ele repete tudo o que já havia sido copiado nos dias anteriores.
  - Regra de Ouro **3-2-1**: 3 cópias, 2 mídias diferentes, 1 cópia fora do local físico.
  - Referências: Microsoft Support (Windows Backup and Restore Guide); NIST SP 800-34 Rev. 1 (*Contingency Planning Guide for Information Technology Systems*); Cartilha CERT.br.
- **Forma**: Muito boa. Texto robusto (5.739 palavras).
- **Fixação**: 7 questões de alto nível (`tec_2422071`, `tec_2422073`, `tec_2422075`, `tec_2422076`, `tec_1868352`, `mentoria_mcn_informatica_042_422e5d`, `mentoria_mcn_informatica_043_1d1f05`).
- **Sugestão de ação**: MANTER.

## Microsoft Excel (informatica/excel)

### Excel: conceitos e evolução das versões — `informatica/excel-versoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A evolução histórica da planilha da Microsoft (Excel 2010, 2013, 2016, 2019, 2021 e a versão contínua em nuvem Microsoft 365), os modelos de licenciamento (perpétuo versus assinatura SaaS), as dimensões de grade ($1.048.576$ linhas por $16.384$ colunas, de A até XFD) e a arquitetura OpenXML estão tecnicamente corretos.
- **Lacunas**: Nenhuma lacuna expressiva. Poderia apenas pontuar a introdução dos tipos de dados vinculados (Ações e Geografia) e o motor de cálculo dinâmico de matrizes derramadas (*Spilled Arrays*) presente no Excel 365.
- **Didática**: A tabela comparativa entre os modelos perpétuos tradicionais e o modelo por assinatura Microsoft 365 é muito esclarecedora para candidatos habituados com versões antigas.
- **Como eu explicaria**:
  - Ensinaria as dimensões máximas da planilha com as potências de base 2:
    * Linhas: $2^{20} = 1.048.576$ linhas numeradas de 1 a 1.048.576.
    * Colunas: $2^{14} = 16.384$ colunas rotuladas de A até XFD.
    * Mnemônico para o fim da grade: "O Excel vai até o **XFD** (*Xerife Ficou Doido*)".
  - Diferença essencial para prova: No Excel perpétuo (ex: 2016/2019), você comprou a caixa fechada e ela nunca recebe novas fórmulas; no Microsoft 365 por assinatura, novos recursos e funções (como `PROCX`, `FILTRO`, `ÚNICO`) chegam continuamente via nuvem.
  - Referências: Microsoft Learn (Especificações e limites do Excel); Suporte da Microsoft (Histórico de versões do Office).
- **Forma**: Muito boa, termos destacados e limpos.
- **Fixação**: 3 questões (`tec_2421111`, `mentoria_mcn_informatica_044_20ef72`, `mentoria_mcn_informatica_045_385002`). Gabaritos e comentários consistentes.
- **Sugestão de ação**: MANTER.

### Excel: interface, planilha e formatos de arquivo — `informatica/excel-interface-arquivos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A anatomia da interface (Barra de Título, Barra de Ferramentas de Acesso Rápido, Faixa de Opções dividida em Guias, Grupos e Botões, Caixa de Nome e Barra de Fórmulas), as regras de endereçamento de células e a taxonomia de formatos de arquivos (`.xlsx`, `.xlsm`, `.xlsb`, `.xltx`, `.csv`) estão corretas.
- **Lacunas**:
  1. Omissão da função primária da **Caixa de Nome**: além de exibir o endereço da célula ativa, ela permite navegar instantaneamente digitando qualquer coordenada (ex: digitar `Z500` e dar Enter pula o cursor direto para essa célula) e permite **atribuir nomes a intervalos de células** (ex: nomear `B2:B50` como `Salarios`).
  2. A extensão de arquivo binário `.xlsb` (*Excel Binary Workbook*) merece maior destaque para provas da FGV e Cebraspe: ela grava os dados em formato binário compacto, reduzindo drasticamente o tamanho do arquivo em disco e acelerando a abertura de planilhas gigantes com milhões de fórmulas.
- **Didática**: Excelente a explicação do porquê o formato `.xlsx` padrão não executa macros por segurança contra vírus de macro, exigindo salvar explicitamente como `.xlsm` (*Macro-Enabled*).
- **Como eu explicaria**:
  - Explicaria a Caixa de Nome versus Barra de Fórmulas com a metáfora do "GPS e do Raio-X":
    * A **Caixa de Nome** (à esquerda) é o GPS: ela diz onde você está (`C4`) e pode te teletransportar para onde você digitar.
    * A **Barra de Fórmulas** (à direita) é o aparelho de Raio-X: na célula `C4`, você enxerga apenas o resultado final `R$ 1.500,00`; mas ao olhar para a Barra de Fórmulas, o Raio-X revela o código invisível que gerou aquele número: `=SOMA(A1:B3) * 1,1`.
  - Tabela definitiva das extensões do Excel:
    * `.xlsx`: pasta de trabalho padrão sem macro (baseada em XML/ZIP compactado);
    * `.xlsm`: pasta de trabalho habilitada para macros em VBA;
    * `.xltx`: modelo de planilha reutilizável (*template*);
    * `.xlsb`: pasta de trabalho binária (abertura ultrarrápida);
    * `.csv`: valores separados por vírgula ou ponto e vírgula (texto puro sem formatação visual).
  - Referências: Microsoft Learn (Formatos de arquivo com suporte no Excel); Suporte da Microsoft.
- **Forma**: Muito boa, estrutura limpa.
- **Fixação**: Contém 3 questões (`tec_2421112`, `mentoria_mcn_informatica_046_a10408`, `mentoria_mcn_informatica_047_6a5839`). Para 4.115 palavras, recomenda-se elevar a fixação para 5 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar navegação rápida e nomeação na Caixa de Nome e ampliar fixação).

### Excel: navegação, guia Arquivo, impressão e guia Página Inicial — `informatica/excel-navegacao-impressao-pagina-inicial`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A Guia Arquivo (Modo Backstage), comandos de impressão e configuração de página, a Guia Página Inicial com seus grupos principais (Área de Transferência, Fonte, Alinhamento, Número, Estilo, Células e Edição) e as ferramentas de formatação condicional básica estão precisos.
- **Lacunas**:
  1. Falta detalhar o botão e a janela de **Colar Especial** (`Ctrl + Alt + V`), item recorrente em provas: colar apenas Valores (remove fórmulas e mantém resultados), colar apenas Fórmulas, colar apenas Formatos, ou efetuar operações matemáticas rápidas (Transpor matriz invertendo linhas por colunas, Multiplicar ou Somar em lote).
  2. Omissão dos atalhos de seleção rápida em tabelas:
     * `Ctrl + Shift + Setas`: seleciona todas as células preenchidas até a última borda contígua da planilha;
     * `Ctrl + Barra de Espaço`: seleciona a coluna inteira da célula ativa;
     * `Shift + Barra de Espaço`: seleciona a linha inteira da célula ativa;
     * `Ctrl + T`: seleciona toda a região atual de dados (ou formata como Tabela).
- **Didática**: O tratamento da ferramenta **Pincel de Formatação** (um clique copia o formato para aplicar uma única vez; clique duplo fixa o pincel para aplicar repetidas vezes até apertar Esc) é muito claro e anula armadilhas de banca.
- **Como eu explicaria**:
  - Ensinaria o "Colar Especial de Valores" como o "Fotógrafo de Escultura": Quando você copia uma fórmula complexa com referências dinâmicas, colar comum tenta recriar a escultura viva na outra célula (e pode quebrar as referências dando erro `#REF!`). O Colar Especial de Valores (`Ctrl + Alt + V` -> Valores) é como tirar uma fotografia da escultura de mármore e colar a foto: o resultado numérico exato fica gravado estaticamente, descolado de qualquer fórmula ou vínculo antecedente.
  - Tabela comparativa dos 5 atalhos de navegação e seleção indispensáveis.
  - Referências: Microsoft Support (Atalhos de teclado no Excel; Guia da guia Página Inicial).
- **Forma**: Muito boa.
- **Fixação**: 3 questões (`tec_2421113`, `mentoria_mcn_informatica_048_17e754`, `mentoria_mcn_informatica_049_8a7d08`). Recomenda-se adicionar 1 questão sobre Colar Especial (totalizando 4 questões).
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar atalhos de seleção de grade, Colar Especial e ampliar fixação).

### Excel: guias Inserir e Dados — `informatica/excel-guias-inserir-dados`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A distribuição dos recursos na Guia Inserir (Tabelas, Tabela Dinâmica, Ilustrações, Gráficos Recomendados, Minigráficos, Filtros de Linha do Tempo e Segmentação de Dados) e na Guia Dados (Obter e Transformar Dados / Power Query, Conexões, Classificar e Filtrar, Ferramentas de Dados como Texto para Colunas, Preenchimento Relâmpago e Remoção de Duplicadas) está correta.
- **Lacunas**: Nenhuma lacuna conceitual relevante. O **Preenchimento Relâmpago** (*Flash Fill* — atalho `Ctrl + E`), recurso estrela do Excel moderno que detecta padrões de texto e preenche automaticamente o restante da coluna, está muito bem contemplado.
- **Didática**: A explicação do funcionamento do assistente "Texto para Colunas" (divisão de nomes completos, CPFs ou arquivos CSV usando delimitadores como vírgula, ponto e vírgula ou largura fixa) é extremamente prática.
- **Como eu explicaria**:
  - Ensinaria o **Preenchimento Relâmpago (`Ctrl + E`)** com o caso prático da escala de bombeiros: Na coluna A temos nomes completos `João Carlos da Silva`, `Mariana Souza Santos`. Na coluna B, o usuário digita na primeira linha apenas o primeiro nome: `João`. Ao apertar `Ctrl + E` na linha de baixo, o Excel infere a inteligência artificial do padrão e extrai instantaneamente `Mariana` e todos os 500 primeiros nomes da lista em um milésimo de segundo sem exigir nenhuma fórmula complexa de texto!
  - Para o **Remover Duplicadas**: Lembrar sempre que o comando altera permanentemente a base de dados original, sendo boa prática fazer cópia de segurança prévia.
  - Referências: Suporte Microsoft (Usar o Preenchimento Relâmpago no Excel; Dividir texto em diferentes colunas).
- **Forma**: Bem escrita, formatação uniforme.
- **Fixação**: 3 questões (`tec_2421114`, `mentoria_mcn_informatica_050_2c29bc`, `mentoria_mcn_informatica_051_d861ce`). Justificativas precisas.
- **Sugestão de ação**: MANTER.

### Excel: fórmulas e referências — `informatica/excel-formulas-referencias`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A ordem de precedência matemática dos operadores (Parênteses $ightarrow$ Porcentagem `%` $ightarrow$ Exponenciação `^` $ightarrow$ Multiplicação `*` e Divisão `/` $ightarrow$ Adição `+` e Subtração `-` $ightarrow$ Concatenação `&` $ightarrow$ Operadores de Comparação `=`, `<>`, `<`, `>`, `<=`, `>=`), as regras de referências relativas, absolutas e mistas, e o comportamento do cursor e da alça de preenchimento estão expostos com maestria.
- **Lacunas**: Nenhuma lacuna técnica. Todos os cenários de deslocamento de linhas e colunas foram minuciosamente exemplificados.
- **Didática**: A tabela das 4 combinações do símbolo de cifrão (`$`) é o padrão-ouro de didática para planilhas eletrônicas.
- **Como eu explicaria**:
  - Explicaria o Cifrão (`$`) como o "Cadeado de Ferro da Célula":
    * O cifrão `$` não tem nada a ver com dinheiro, reais ou dólares. Ele é simplesmente um cadeado de proteção que tranca o que vier imediatamente à direita dele!
    * `A1` (Relativa, sem cadeado): se você arrastar para o lado, a coluna A vira B; se arrastar para baixo, a linha 1 vira 2. Tudo é livre!
    * `$A$1` (Absoluta, dois cadeados): trancou a coluna A com cadeado e trancou a linha 1 com cadeado. Pode arrastar a fórmula para qualquer canto do planeta que ela continuará apontando invariavelmente para `$A$1`.
    * `$A1` (Mista): o cadeado está colado apenas antes da letra A. A coluna A fica travada congelada, mas o número da linha é livre para descer (vira `$A2`, `$A3`).
    * `A$1` (Mista): o cadeado está colado antes do número 1. A linha 1 fica travada congelada, mas a coluna é livre para andar para a direita (vira `B$1`, `C$1`).
    * **Atalho Mágico de Prova**: Posicione o cursor sobre a referência na fórmula e pressione a tecla **`F4`** repetidamente: ela vai ciclando em ordem: `A1` $ightarrow$ `$A$1` $ightarrow$ `A$1` $ightarrow$ `$A1` $ightarrow$ `A1`.
  - Referências: Microsoft Support (Alternar entre referências relativas, absolutas e mistas); Guia de operadores de cálculo do Excel.
- **Forma**: Texto extenso (5.366 palavras), extremamente didático, rico em exemplos numéricos passo a passo.
- **Fixação**: 3 questões (`tec_2421115`, `mentoria_mcn_informatica_052_60d3fc`, `mentoria_mcn_informatica_053_8e2195`). Todas com cálculos passo a passo resolvidos.
- **Sugestão de ação**: MANTER.

### Excel: funções matemáticas e estatísticas — `informatica/excel-funcoes-matematicas-estatisticas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As funções matemáticas fundamentais (`SOMA`, `SOMASE`, `SOMASES`, `ARRED`, `ARREDONDAR.PARA.CIMA`, `ARREDONDAR.PARA.BAIXO`, `INT`, `TRUNCAR`, `MOD`, `POTÊNCIA`, `RAIZ`, `ABS`) e estatísticas (`MÉDIA`, `MÉDIASE`, `MED`, `MODO` / `MODO.SIMPLES`, `MÁXIMO`, `MÍNIMO`, `MAIOR`, `MENOR`, `CONT.NUM`, `CONT.VALORES`, `CONTAR.VAZIO`, `CONT.SE`, `CONT.SES`) estão rigorosamente explicadas em sua sintaxe nativa oficial em português.
- **Lacunas**: Nenhuma. Destaque especial para a inclusão da diferença cirúrgica entre a sintaxe de `SOMASE(intervalo; critério; [intervalo_soma])` e a de `SOMASES(intervalo_soma; intervalo_critérios1; critérios1; ...)`, onde o intervalo que sofre a soma muda de posição (fica no final no SOMASE e no início no SOMASES).
- **Didática**: A contraposição entre `MÁXIMO`/`MÍNIMO` (extremos absolutos) e `MAIOR`/`MENOR` (extremos com ordem posicional k-ésima) é brilhantemente abordada.
- **Como eu explicaria**:
  - Ensinaria o par `MAIOR` e `MENOR` com o caso do pódio olímpico:
    * `=MÁXIMO(A1:A10)` traz o primeiro lugar absoluto (medalha de ouro). Não aceita segundo argumento.
    * `=MAIOR(A1:A10; 1)` é igual ao MÁXIMO (1º maior).
    * `=MAIOR(A1:A10; 2)` traz a medalha de prata (o segundo maior número).
    * `=MAIOR(A1:A10; 3)` traz o bronze (o terceiro maior).
    * `=MENOR(A1:A10; 1)` é o MÍNIMO (o menor de todos, a lanterna do campeonato).
    * `=MENOR(A1:A10; 2)` traz o segundo menor valor.
  - Para a contagem:
    * `CONT.NUM`: conta estritamente células que possuem **números** (ignora textos e células em branco);
    * `CONT.VALORES`: conta tudo que **NÃO ESTÁ VAZIO** (conta números, textos, caracteres especiais, erros);
    * `CONTAR.VAZIO`: conta estritamente as células em branco sem nada preenchido.
  - Referências: Microsoft Support (Funções matemáticas e trigonométricas; Funções estatísticas do Excel).
- **Forma**: Muito boa, estrutura em tabelas claras.
- **Fixação**: 3 questões (`tec_2421116`, `mentoria_mcn_informatica_054_38383a`, `mentoria_mcn_informatica_055_67f814`). Resoluções analíticas perfeitas.
- **Sugestão de ação**: MANTER.

### Excel: funções de pesquisa — `informatica/excel-funcoes-pesquisa`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O funcionamento minucioso de `PROCV` (pesquisa vertical), `PROCH` (pesquisa horizontal), o casamento clássico `ÍNDICE` + `CORRESP` e a moderna função `PROCX` (*XLOOKUP*) do Microsoft 365 estão detalhados em todos os seus argumentos.
- **Lacunas**: Nenhuma lacuna. A seção deixa perfeitamente claro que o `PROCV` clássico possui a limitação de buscar apenas da esquerda para a direita (o valor procurado deve estar obrigatoriamente na primeira coluna da matriz de busca), limitação superada pelo `PROCX` e pela combinação `ÍNDICE/CORRESP`.
- **Didática**: A dissecação dos 4 argumentos do `PROCV` é didaticamente impecável:
  `=PROCV(valor_procurado; matriz_tabela; núm_índice_coluna; [procurar_intervalo])`.
- **Como eu explicaria**:
  - Explicaria o `PROCV` como o "Consulta de Prontuário Médico pelo CPF":
    * Argumento 1 (`valor_procurado`): É o CPF do paciente que você tem nas mãos (`A2`).
    * Argumento 2 (`matriz_tabela`): É a tabela inteira do arquivo médico (`$D$2:$H$100`). **Regra pétrea**: a coluna do CPF tem que ser a primeiríssima coluna à esquerda dessa tabela!
    * Argumento 3 (`núm_índice_coluna`): É o número da coluna de onde você quer extrair a informação. Se o CPF está na col 1, o Nome na col 2 e o Tipo Sanguíneo na col 4, você digita `4` para puxar o sangue.
    * Argumento 4 (`[procurar_intervalo]`): O botão do rigor:
      - `0` ou `FALSO`: Busca Exata! Só traz o dado se achar o CPF exato, senão devolve erro `#N/D`. (Usado em 99% das provas de concurso!).
      - `1` ou `VERDADEIRO` (padrão omitido): Busca Aproximada! Exige tabela em ordem crescente e traz o maior valor menor ou igual ao procurado (usado para tabelas de alíquotas de imposto de renda ou faixas de CEP).
  - Referências: Microsoft Learn (Função PROCV; Função PROCX; Função ÍNDICE e CORRESP).
- **Forma**: Muito bem articulada, exemplos claros.
- **Fixação**: 3 questões (`tec_2421117`, `mentoria_mcn_informatica_056_7a3d34`, `mentoria_mcn_informatica_057_c5392e`). Gabaritos e análises irretocáveis.
- **Sugestão de ação**: MANTER.

### Excel: funções lógicas, texto e data — `informatica/excel-funcoes-logicas-texto-data`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As funções lógicas de decisão (`SE`, `E`, `OU`, `NÃO`, `SEERRO`), as funções de manipulação de cadeias de texto (`CONCATENAR`, `CONCAT`, `TEXTO`, `ESQUERDA`, `DIREITA`, `EXT.TEXTO`, `NÚM.CARACT`, `MAIÚSCULA`, `MINÚSCULA`, `ARRUMAR`) e de variáveis temporárias (`HOJE`, `AGORA`, `ANO`, `MÊS`, `DIA`, `DATA`, `DIATRABALHOTOTAL`) estão perfeitamente delineadas.
- **Lacunas**: Nenhuma lacuna expressiva. A seção aborda com precisão a estrutura de SEs aninhados e o tratamento de contingência de erros com a função `SEERRO(valor; valor_se_erro)`.
- **Didática**: A analogia das portas lógicas para o `E` (exige que absolutamente TODOS os testes lógicos sejam verdadeiros para dar VERDADEIRO) versus `OU` (basta que UMA única condição seja verdadeira para dar VERDADEIRO) é imediata.
- **Como eu explicaria**:
  - Ensinaria as funções de extração de texto com o exemplo da Placa de Viatura `PE-1234` na célula A1:
    * `=ESQUERDA(A1; 2)` puxa os 2 primeiros caracteres do começo à esquerda: devolve `"PE"`.
    * `=DIREITA(A1; 4)` puxa os 4 últimos caracteres do final à direita: devolve `"1234"`.
    * `=EXT.TEXTO(A1; 4; 2)` entra na posição inicial 4 (o número 1) e extrai 2 caracteres: devolve `"12"`.
    * `=NÚM.CARACT(A1)` conta quantos caracteres existem incluindo traços e espaços: devolve `7`.
  - Diferença entre `HOJE()` e `AGORA()`:
    * `=HOJE()`: Devolve apenas a data corrente do sistema operacional (`27/11/2026`). Sem argumentos nos parênteses.
    * `=AGORA()`: Devolve a data E o horário exato com horas e minutos (`27/11/2026 14:35`). Ambas são funções voláteis (recalculam a cada alteração na planilha).
  - Referências: Microsoft Support (Funções lógicas do Excel; Funções de texto; Funções de data e hora).
- **Forma**: Muito boa redação.
- **Fixação**: 3 questões (`tec_2421118`, `mentoria_mcn_informatica_058_68b759`, `mentoria_mcn_informatica_059_c6264c`). Comentários sólidos.
- **Sugestão de ação**: MANTER.

### Excel: gráficos, filtros e tabelas dinâmicas — `informatica/excel-graficos-filtros-tabelas-dinamicas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A taxonomia dos gráficos no Excel (Colunas, Barras, Linhas, Pizza, Rosca, Área, Dispersão X/Y, Histograma, Cascata e Mapa de Árvore / Treemap), os mecanismos de Autofiltro (filtro por valor, por cor e filtros avançados com critérios), e a arquitetura de Tabelas Dinâmicas (*Pivot Tables* com quadrantes de Filtros, Colunas, Linhas e Valores) estão corretos.
- **Lacunas**: Poderia apenas reforçar que o Gráfico de Pizza só deve ser utilizado quando se deseja representar partes de um todo (percentuais cuja soma totaliza 100%), e nunca para séries temporais contínuas ao longo de meses ou anos (onde o gráfico recomendado pela boa prática e pelas bancas é o Gráfico de Linhas).
- **Didática**: A explicação do funcionamento da Tabela Dinâmica baseada nos quatro quadrantes operacionais simplifica um dos tópicos tidos como mais complexos pelos estudantes.
- **Como eu explicaria**:
  - Explicaria a Tabela Dinâmica como o "Cubo Mágico de Dados": Em uma planilha bruta de 50.000 chamados de bombeiros, você tem colunas de Cidade, Bairro, Tipo de Incêndio, Viatura e Horário. Em vez de escrever 500 fórmulas de SOMASE, você arrasta "Tipo de Incêndio" para as **Linhas**, "Cidade" para as **Colunas** e "Número da Ocorrência" para os **Valores** com contagem. Num estalar de dedos, o cubo mágico monta uma matriz cruzada de inteligência estratégica consolidando tudo!
  - Regra de escolha de gráficos para concursos:
    * Evolução temporal contínua (ex: temperatura ou ocorrências ao longo dos 12 meses): **Gráfico de Linha**.
    * Comparação de valores discretos entre categorias (ex: viaturas por batalhão): **Gráfico de Colunas** (vertical) ou **Barras** (horizontal).
    * Participação percentual de fatias no total de 100%: **Gráfico de Pizza / Rosca** (com poucas fatias).
    * Correlação estatística entre duas variáveis numéricas independentes: **Gráfico de Dispersão (X, Y)**.
  - Referências: Microsoft Support (Tipos de gráfico disponíveis no Office; Criar uma Tabela Dinâmica para analisar dados da planilha).
- **Forma**: Muito boa, estrutura límpida.
- **Fixação**: 3 questões (`tec_2421119`, `mentoria_mcn_informatica_060_e4d9f0`, `mentoria_mcn_informatica_061_0682fa`). Justificativas completas.
- **Sugestão de ação**: MANTER.

### Excel: auditoria, validação e consolidação — `informatica/excel-auditoria-validacao-consolidacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As ferramentas de Auditoria de Fórmulas na Guia Fórmulas (Rastrear Precedentes, Rastrear Dependentes, Remover Setas, Mostrar Fórmulas `Ctrl + Shift + ~`, Janela de Inspeção e Avaliar Fórmula passo a passo), o recurso de Consolidação de Dados (consolidação por posição ou por categoria unindo dados de múltiplas planilhas) e a Validação de Dados (restrição de entradas por lista suspensa, número inteiro, data, hora, comprimento de texto ou fórmula personalizada, com mensagens de entrada e alertas de erro: Parar, Aviso e Informações) estão impecáveis.
- **Lacunas**: Nenhuma lacuna relevante. Os três níveis de gravidade do Alerta de Erro da Validação de Dados estão muito bem discriminados: Parar (impede a gravação do dado inválido), Aviso (adverte, mas permite ao usuário prosseguir se confirmar) e Informações (apenas notifica sem bloquear).
- **Didática**: A visualização das setas azuis (dados válidos) e vermelhas (erros de cálculo) no rastreamento de precedentes e dependentes é extremamente didática para resolução de problemas de planilhas de terceiros.
- **Como eu explicaria**:
  - Distinguiria Rastrear Precedentes de Dependentes com a "Árvore Genealógica de Células":
    * **Rastrear Precedentes**: Aponta as setas para trás no tempo, em direção aos "pais e avós" da célula! (Mostra quais células forneceram números para gerar o resultado da fórmula em que estou pisando agora).
    * **Rastrear Dependentes**: Aponta as setas para a frente no tempo, em direção aos "filhos e netos" da célula! (Mostra quais outras fórmulas da planilha inteira dependem do número desta célula e irão quebrar caso eu decida apagá-la ou modificá-la).
  - Referências: Microsoft Support (Exibir as relações entre fórmulas e células; Aplicar validação de dados a células).
- **Forma**: Texto claro, fluido e bem formatado.
- **Fixação**: 3 questões (`tec_2421120`, `mentoria_mcn_informatica_062_0b28e4`, `mentoria_mcn_informatica_063_ae6209`). Gabaritos e análises consistentes.
- **Sugestão de ação**: MANTER.

### Excel: funções financeiras — `informatica/excel-funcoes-financeiras`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 42)
- **Erros de conteúdo**: Nenhum. A convenção de fluxo de caixa (valores desembolsados/saídas com sinal negativo e entradas/recebimentos com sinal positivo) e as funções financeiras fundamentais da biblioteca do Excel: `VF` (Valor Futuro), `VP` (Valor Presente), `PGTO` (Pagamento periódico constante de financiamento/empréstimo), `TAXA` (Taxa de juros por período) e `NPER` (Número total de períodos de pagamento), bem como a análise de viabilidade de projetos de investimentos via `VPL` (Valor Presente Líquido) e `TIR` (Taxa Interna de Retorno) estão tecnicamente exatas.
- **Lacunas**: Nenhuma lacuna. A seção adverte sobre o cuidado primordial de compatibilizar a unidade temporal da taxa com a do período (ex: se o pagamento é mensal, a taxa anual deve ser convertida para taxa mensal antes de alimentar o argumento).
- **Didática**: A explicação do argumento opcional `[tipo]` (0 ou omitido para pagamentos no final do período / postecipados; 1 para pagamentos no início do período / antecipados) resolve a maior pegadinha matemática dessas funções em provas da Fundação Getulio Vargas (FGV).
- **Como eu explicaria**:
  - Explicaria a convenção do Sinal de Menos no `PGTO`: "Muitos candidatos se assustam quando calculam a prestação da casa própria no Excel e o resultado aparece em vermelho com sinal negativo: `-R$ 1.500,00`. Isso não é erro! Pela ótica financeira do fluxo de caixa, o dinheiro do empréstimo entrou na sua conta (positivo), mas a prestação mensal sai do seu bolso todos os meses (desembolso negativo)".
  - Tabela dos 5 argumentos canônicos: `(taxa; nper; pgto; [vp]; [tipo])`.
  - Referências: Microsoft Support (Função PGTO; Função VF; Função VP; Função VPL).
- **Forma**: Muito boa, equações bem estruturadas.
- **Fixação**: 3 questões (`tec_2421121`, `mentoria_mcn_informatica_064_d05e0c`, `mentoria_mcn_informatica_065_7bf01b`). Resoluções matemáticas detalhadas.
- **Sugestão de ação**: MANTER.

### Excel: erros, macros e análise de hipóteses — `informatica/excel-erros-macros-analise`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O catálogo completo de diagnóstico e resolução de códigos de erro (`#N/D`, `#DIV/0!`, `#VALOR!`, `#REF!`, `#NOME?`, `#NÚM!`, `#NULO!`, e o indicador visual `#####`), a segurança de macros e automação em VBA (Visual Basic for Applications, módulos, gravador de macros com referências relativas vs absolutas e ambiente VBE `Alt + F11`), as ferramentas de Análise de Hipóteses (Atingir Meta, Gerenciador de Cenários e Tabela de Dados) e a integração de dados via conexões ODBC e Power Query estão perfeitos.
- **Lacunas**: Nenhuma lacuna. Destaque para o alerta de que `#####` não é um erro de cálculo, mas sim um aviso puramente visual de que a largura física da coluna é insuficiente para exibir o número ou data resultante.
- **Didática**: O quadro mnemônico dissecando a causa raiz de cada código de erro é de altíssima valia e presença certa em qualquer prova de concurso.
- **Como eu explicaria**:
  - Construiria a "Tabela do Perito de Erros do Excel":
    * `#####`: *"Não caibo aqui!"* — A coluna está estreita demais para a data ou valor. Dê dois cliques na borda do cabeçalho da coluna para autoajustar.
    * `#DIV/0!`: *"Tentou dividir por zero!"* — O denominador da divisão é zero ou aponta para uma célula em branco.
    * `#VALOR!`: *"Misturou banana com alfinete!"* — Erro no tipo de dado do argumento (ex: tentou somar `=A1 + 10`, onde em A1 está escrito o texto `"Polícia"`).
    * `#REF!`: *"Você apagou meu chão!"* — Referência de célula inválida porque a linha ou coluna que a fórmula consultava foi fisicamente excluída da planilha.
    * `#NOME?`: *"Não conheço essa palavra!"* — Nome da função digitado com erro de digitação (ex: `=SOMMA(A1:A5)`) ou nome de intervalo inexistente.
    * `#N/D`: *"Procurei mas Não Disponível!"* — O `PROCV` não encontrou o valor procurado na primeira coluna da tabela.
    * `#NÚM!`: *"Número impossível!"* — Cálculo com valor numérico inválido (ex: calcular a raiz quadrada de número negativo `RAIZ(-25)` sem números complexos).
  - Para a ferramenta **Atingir Meta**: Explicar como a "fórmula de trás para a frente" — você sabe onde quer chegar (a meta final da nota média para passar no concurso: 8,0) e pede para o Excel descobrir qual nota você precisa tirar na última prova para alcançar o objetivo.
  - Referências: Microsoft Support (Como corrigir o erro #VALOR!; Gravar ou excluir uma macro; Usar o recurso Atingir Meta).
- **Forma**: Clareza exemplar.
- **Fixação**: 3 questões (`tec_2421122`, `mentoria_mcn_informatica_066_6fbb77`, `mentoria_mcn_informatica_067_3ff35c`). Justificativas didáticas aprofundadas.
- **Sugestão de ação**: MANTER.

---

## LibreOffice Calc (informatica/calc)

### Calc: interface, menus e novidades — `informatica/calc-interface-menus`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A interface gráfica do LibreOffice Calc (Barra de Menus tradicional, Barras de Ferramentas Padrão e de Formatação, Barra Lateral expansível com abas Propriedades, Estilos, Galeria e Navegador `F5`, Barra de Fórmulas com Caixa de Nome e Linha de Entrada), os formatos nativos ODF (OpenDocument Spreadsheet `.ods` e modelo `.ots`), a compatibilidade com arquivos da Microsoft e o suporte moderno das versões 7.x e 24.x para $16.384$ colunas (de A até XFD) e $1.048.576$ linhas estão plenamente atualizados.
- **Lacunas**: Nenhuma lacuna expressiva. A seção aborda com exatidão a alternância entre a interface clássica de menus e a interface de abas (Barra em Abas, similar à Faixa de Opções do Office, ativada em `Exibir > Interface do usuário`).
- **Didática**: A comparação paralela entre a estrutura do Excel e a do Calc é muito pedagógica e poupa tempo de estudo do concursando.
- **Como eu explicaria**:
  - Destacaria a grande regra de concurso: O LibreOffice Calc utiliza como padrão aberto mundial o formato **`.ods`** (O de Open, D de Document, S de Spreadsheet/Planilha).
  - Tabela comparativa de equivalência de interface:
    * No Excel: Guia Página Inicial / Faixa de Opções.
    * No Calc: Menus clássicos suspensos no topo (`Arquivo`, `Editar`, `Exibir`, `Inserir`, `Formatar`, `Estilos`, `Planilha`, `Dados`, `Ferramentas`, `Janela`, `Ajuda`) combinados com a poderosa **Barra Lateral** à direita (`Ctrl + F5`).
    * Navegador: no Calc a tecla é **`F5`** (no Excel F5 abre a caixa "Ir Para").
  - Referências: Documentação Oficial do LibreOffice Calc (Guia do Calc 7.x / 24.x); The Document Foundation (documentation.libreoffice.org).
- **Forma**: Impecável, rica em tabelas.
- **Fixação**: 5 questões (`tec_2421123`, `mentoria_mcn_informatica_068_b850d9`, `mentoria_mcn_informatica_069_3bc05c`, `tec_3612730`, `tec_3612731`). Análises de distratores impecáveis.
- **Sugestão de ação**: MANTER.

### Calc: fórmulas e referências — `informatica/calc-formulas-referencias`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A sintaxe de fórmulas no Calc, a equivalência de operadores de cálculo (`+`, `-`, `*`, `/`, `^`, `%`, `&`), as regras de referências relativas, absolutas (`$A$1`) e mistas, e a utilização de operadores de intervalo contínuo (`:`) e união (`;`) estão corretas.
- **Lacunas**: Falta gravar expressamente a **maior pegadinha de atalhos entre Excel e Calc em concursos**:
  * Para alternar uma referência entre Relativa, Absoluta e Mista:
    - No Microsoft Excel: pressione **`F4`**!
    - No LibreOffice Calc: pressione **`Shift + F4`**! (No Calc, a tecla `F4` sozinha abre a barra de fontes de dados/bancos de dados!).
- **Didática**: A demonstração gráfica do arrasto de alça de preenchimento e cálculo de referências em cruzamento de matrizes é perfeita.
- **Como eu explicaria**:
  - Ensinaria o mnemônico do atalho do Cifrão: "No Excel, você precisa de apenas 1 dedo para trancar o cadeado (`F4`). No LibreOffice Calc, o cadeado é mais pesado e exige 2 dedos juntos: **`Shift + F4`**!".
  - Sintaxe de referência a outras planilhas do mesmo arquivo:
    * No Excel: `=Plan2!A1` (usa ponto de exclamação `!`);
    * No Calc: `=Planilha2.A1` ou `=Plan2.A1` (usa **ponto final `.`** como separador de folha de cálculo!). As bancas militares adoram essa divergência de pontuação!
  - Referências: Guia do LibreOffice Calc (Capítulo 7: Fórmulas e Funções); The Document Foundation.
- **Forma**: Muito boa estruturação.
- **Fixação**: 5 questões (`tec_2421124`, `mentoria_mcn_informatica_070_39ecad`, `mentoria_mcn_informatica_071_9e9e51`, `tec_733953`, `tec_3612732`). Resoluções detalhadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o alerta de atalho `Shift + F4` e o separador ponto `.` para referenciar planilhas).

### Calc: funções matemáticas — `informatica/calc-funcoes-matematicas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As funções matemáticas nativas do Calc (`SOMA`, `SOMASE`, `SOMASES`, `ARRED`, `ARREDONDAR.PARA.CIMA`, `ARREDONDAR.PARA.BAIXO`, `INT`, `TRUNCAR`, `MOD`, `POTÊNCIA`, `RAIZ`, `ABS`, `PI`) estão precisamente catalogadas.
- **Lacunas**: Nenhuma. A seção ressalta a plena equivalência da maioria dos nomes de funções matemáticas entre o Excel e o Calc nas versões modernas em português do Brasil, reduzindo a confusão do candidato.
- **Didática**: A dissecação dos critérios de busca no `SOMASE` com operadores de texto entre aspas (`">=100"`, `"<0"`, `"<>"`) é excelente.
- **Como eu explicaria**:
  - Ensinaria a função `MOD(dividendo; divisor)` com o caso dos plantões policiais de 24x72 horas: "A função MOD não traz o resultado da conta de divisão, ela traz apenas o **RESTO** inteiro da divisão. Se você dividir 7 dias da semana por 2 viaturas (`=MOD(7; 2)`), a divisão dá 3 para cada viatura e RESTA 1 dia sobrando. É esse 1 que a função MOD devolve!".
  - Tabela comparativa confirmando que `SOMA`, `SOMASE` e `SOMASES` funcionam exatamente com a mesma lógica no Excel e no Calc.
  - Referências: LibreOffice Help (Funções Matemáticas do Calc).
- **Forma**: Muito boa, concisa e rigorosa.
- **Fixação**: 4 questões (`tec_2421125`, `mentoria_mcn_informatica_072_97426e`, `mentoria_mcn_informatica_073_0d1b9b`, `tec_3612733`). Análises de gabarito detalhadas.
- **Sugestão de ação**: MANTER.

### Calc: funções estatísticas e de pesquisa — `informatica/calc-funcoes-estatisticas-pesquisa`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As funções estatísticas (`MÉDIA`, `MED`, `MODO`, `MÁXIMO`, `MÍNIMO`, `MAIOR`, `MENOR`, `CONT.NÚM` / `CONT.NUM`, `CONT.VALORES`, `CONTAR.VAZIO`, `CONT.SE`, `CONT.SES`) e de consulta e pesquisa (`PROCV`, `PROCH`, `ÍNDICE`, `CORRESP`) estão expostas com exatidão técnica.
- **Lacunas**: Oportuno alertar para pequenas variações de acentuação gráfica aceitas pelo Calc: o Calc aceita tanto `CONT.NUM` quanto `CONT.NÚM`, e para a média harmônica ou geométrica.
- **Didática**: A tabela prática de busca de valores com o `PROCV` com quarto argumento falso (`0`) versus verdadeiro (`1`) espelha perfeitamente a abordagem das provas.
- **Como eu explicaria**:
  - Ensinaria a diferença entre `MÉDIA`, `MED` (Mediana) e `MODO` (Moda):
    * **MÉDIA**: A soma de todos os valores dividida pela quantidade de itens (sensível a valores extremos discrepantes).
    * **MED (Mediana)**: O valor central exato que divide a fila ordenada ao meio em 50% para cada lado. (Se a quantidade de números for par, calcula a média aritmética dos dois números centrais!).
    * **MODO (Moda)**: O valor mais popular, aquele que mais se repete com maior frequência na amostra de dados.
  - Tabela-resumo da tríade de tendência central.
  - Referências: LibreOffice Help (Funções Estatísticas; Funções de Planilha).
- **Forma**: Muito boa estruturação.
- **Fixação**: 5 questões (`tec_2421126`, `mentoria_mcn_informatica_074_0b764c`, `mentoria_mcn_informatica_075_10255b`, `tec_3612734`, `tec_3612735`). Comentários completos.
- **Sugestão de ação**: MANTER.

### Calc: funções lógicas, texto, data e detetive — `informatica/calc-funcoes-logicas-texto-data-detetive`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As funções lógicas (`SE`, `E`, `OU`, `NÃO`, `SEERRO`), as funções de texto (`CONCATENAR`, `ESQUERDA`, `DIREITA`, `MEIO` / `EXT.TEXTO`, `NÚM.CARACT`, `MAIÚSCULA`, `MINÚSCULA`), as funções temporais (`HOJE`, `AGORA`, `DATA`, `DIAS`) e o recurso exclusivo **Detetive** (`Ferramentas > Detetive`, equivalente à Auditoria de Fórmulas do Excel) estão irretocáveis.
- **Lacunas**: Destacar uma divergência histórica clássica de nomes de função de texto entre as suítes: enquanto no Excel a extração central é nomeada tradicionalmente como `EXT.TEXTO`, no LibreOffice Calc a função canônica nativa é historicamente rotulada como **`MEIO(texto; posição_inicial; número_caracteres)`** (embora o Calc moderno também reconheça `EXT.TEXTO` como sinônimo para fins de compatibilidade).
- **Didática**: A apresentação do menu `Ferramentas > Detetive` (com os comandos Rastrear Precedentes `Shift + F9`, Rastrear Dependentes `Shift + F5` e Remover Todos os Rastros) desfaz o mistério da nomenclatura própria do Calc.
- **Como eu explicaria**:
  - Ensinaria o **Detetive do Calc**: "No Excel, a ferramenta se chama elegantemente 'Auditoria de Fórmulas'. No LibreOffice Calc, o nome é muito mais policial: **Detetive**! Ele veste a capa de Sherlock Holmes e segue as pegadas das setas azuis para descobrir quais células deram origem ao crime do erro na planilha!".
  - Tabela comparativa de atalhos e menus:
    * Rastrear Precedentes no Calc: `Ferramentas > Detetive > Rastrear Precedentes` (Atalho: `Shift + F9`).
    * Rastrear Dependentes no Calc: `Ferramentas > Detetive > Rastrear Dependentes` (Atalho: `Shift + F5`).
    * Eliminar todos os rastros: `Ferramentas > Detetive > Remover Todos os Rastros`.
  - Referências: LibreOffice Help (O Detetive do Calc; Funções Lógicas e de Texto).
- **Forma**: Muito boa, divisão lógica clara.
- **Fixação**: Bateria robusta com 6 questões (`tec_2421127`, `mentoria_mcn_informatica_076_d2c180`, `mentoria_mcn_informatica_077_81b37b`, `tec_3612736`, `tec_3612737`, `tec_3612738`).
- **Sugestão de ação**: MANTER.

## Microsoft Word (informatica/word)

### Word: conceitos e evolução das versões — `informatica/word-versoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A evolução histórica do Microsoft Word (Word 2010, 2013, 2016, 2019, 2021 e Microsoft 365), os formatos de arquivo nativos baseados em OpenXML (`.docx`, `.docm` habilitado para macros, `.dotx` modelo de documento e `.rtf` texto rico legado), a edição nativa de PDFs e a integração com o OneDrive estão impecáveis.
- **Lacunas**: Nenhuma lacuna. A seção deixa claro que o Word moderno abre e refatora arquivos PDF diretamente em texto editável, preservando parágrafos, tabelas e cabeçalhos.
- **Didática**: A linha do tempo destacando a ruptura tecnológica de 2007 (quando a extensão mudou de `.doc` binário para `.docx` em padrão XML compactado em ZIP) é muito esclarecedora.
- **Como eu explicaria**:
  - Explicaria a anatomia do `.docx` com o "Teste do ZIP": "O arquivo `.docx` do Word não é um bloco maciço de bytes. Ele é, na verdade, uma pasta compactada em ZIP disfarçada! Se você pegar um arquivo `Trabalho.docx`, renomear a extensão para `Trabalho.zip` e mandar extrair os arquivos, você verá pastas com as imagens em JPG guardadas em tamanho real, os arquivos de texto em formato XML e os esquemas de formatação. Por isso o `.docx` é muito mais leve e resistente a corrupções do que o antigo `.doc`!".
  - Tabela definitiva das extensões do Word:
    * `.docx`: documento padrão sem macros;
    * `.docm`: documento habilitado para macros em VBA;
    * `.dotx`: modelo de documento padronizado (*template* institucional);
    * `.pdf`: formato de layout fixo para distribuição final;
    * `.txt`: texto puro simples sem formatação nem imagens.
  - Referências: Microsoft Learn (Visão geral dos formatos de arquivo do Word); Suporte da Microsoft.
- **Forma**: Muito boa, termos em destaque precisos.
- **Fixação**: 3 questões (`tec_2421081`, `mentoria_mcn_informatica_078_77be2e`, `mentoria_mcn_informatica_079_b39678`). Análises de alternativas consistentes.
- **Sugestão de ação**: MANTER.

### Word: interface, Faixa de Opções e modos de exibição — `informatica/word-interface`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A interface do Word (Barra de Título, Barra de Ferramentas de Acesso Rápido, Faixa de Opções dividida em Guias, Grupos e Botões, Réguas vertical e horizontal, Barra de Status com contador dinâmico de páginas e palavras), e os modos de exibição (Layout de Impressão — padrão, Modo de Leitura, Layout da Web, Estrutura de Tópicos e Rascunho) estão detalhados com total precisão.
- **Lacunas**: Nenhuma. Destaque para o esclarecimento de que o modo padrão de edição é o "Layout de Impressão", que mostra margens reais, cabeçalhos e rodapés exatamente como sairão no papel.
- **Didática**: O quadro contrapondo os Modos de Exibição é didaticamente impecável para responder questões conceituais da banca AOCP e Cebraspe.
- **Como eu explicaria**:
  - Ensinaria os Modos de Exibição com a analogia das "Três Fases de Produção de um Livro":
    * 1. **Modo Estrutura de Tópicos / Rascunho**: A fase de redação bruta do autor (foco puramente no texto, títulos, subtítulos e ideias, sem se preocupar com margens de papel ou fotos pesadas).
    * 2. **Layout de Impressão**: A fase da gráfica e da diagramação (você enxerga o papel A4 branco com régua, margens esquerda e direita, recuos de parágrafo, número de página e cabeçalho institucional).
    * 3. **Modo de Leitura**: A poltrona do leitor (a Faixa de Opções desaparece, o texto se divide em duas colunas como um livro aberto e a tela fica limpa para leitura contínua sem distrações).
  - Referências: Suporte Microsoft (Personalizar a Faixa de Opções no Word; Modos de exibição de documento).
- **Forma**: Muito boa.
- **Fixação**: 3 questões (`tec_2421082`, `mentoria_mcn_informatica_080_09e379`, `mentoria_mcn_informatica_081_8109bf`). Resoluções bem fundamentadas.
- **Sugestão de ação**: MANTER.

### Word: guia Arquivo e backstage — `informatica/word-guia-arquivo`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O Modo Backstage acessado pela Guia Arquivo (Informações, Salvar `Ctrl + B`, Salvar Como `F12`, Abrir `Ctrl + A`, Fechar `Ctrl + W`, Imprimir `Ctrl + P`, Compartilhar, Exportar para PDF, Histórico de Versões e Opções do Word) e os recursos de proteção de documento (Cifrar com Senha, Marcar como Final e Restringir Edição) estão precisos.
- **Lacunas**:
  1. Falta destacar com maior ênfase a diferença clássica entre o atalho **`Ctrl + B`** (Salvar alterações no arquivo já existente) e a tecla de atalho **`F12`** (Salvar Como, que abre diretamente a janela para escolher novo nome de arquivo, novo local ou novo formato, como PDF).
  2. O aviso do validador apontou que a seção possui apenas 2 questões para 2.051 palavras. Recomenda-se adicionar 1 questão sobre o comando Salvar Como (`F12`) ou proteção por senha.
- **Didática**: A explicação do Modo Backstage como os "Bastidores do Palco do Teatro" é muito pedagógica.
- **Como eu explicaria**:
  - Explicaria a Guia Arquivo como a "Porta dos Bastidores": "Todas as outras guias da Faixa de Opções (Página Inicial, Inserir, Layout) operam NO PALCO, atuando sobre o conteúdo que está dentro do documento (letras, cores, fotos). A Guia Arquivo é a única que te tira do palco e te leva para os BASTIDORES do teatro: nela você gerencia o documento como um todo de fora para dentro (quem pode abrir com senha, imprimir em papel, enviar por e-mail ou salvar cópia com outro nome)".
  - Mnemônico do Salvar Como: **`F12`** é o atalho rápido e direto de Salvar Como em toda a suíte Microsoft Office (Word, Excel, PowerPoint).
  - Referências: Microsoft Learn (O que é o modo de exibição Backstage do Office?).
- **Forma**: Boa estruturação.
- **Fixação**: 2 questões (`tec_2421083` e `mentoria_mcn_informatica_082_1d36d8`). Ampliar para 3 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar atalho `F12` e elevar fixação para 3 questões).

### Word: guia Página Inicial — `informatica/word-pagina-inicial`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os 5 grupos essenciais da Guia Página Inicial:
  1. Área de Transferência (Recortar `Ctrl + X`, Copiar `Ctrl + C`, Colar `Ctrl + V`, Pincel de Formatação `Ctrl + Shift + C` e `Ctrl + Shift + V`);
  2. Fonte (Negrito `Ctrl + N`, Itálico `Ctrl + I`, Sublinhado `Ctrl + S`, Tachado, Subscrito `Ctrl + =`, Sobrescrito `Ctrl + Shift + +`, Maiúsculas e Minúsculas `Shift + F3`, Limpar Toda a Formatação);
  3. Parágrafo (Alinhamentos: Esquerda `Ctrl + Q`, Centralizado `Ctrl + E`, Direita `Ctrl + G`, Justificado `Ctrl + J`; Espaçamento entre linhas, Marcadores, Numeração, Lista de Vários Níveis, Recuos e o botão Mostrar Tudo / Caracteres Não Imprimíveis `Ctrl + *` ou `Ctrl + Shift + 8`);
  4. Estilo (Estilos rápidos: Normal, Título 1, Título 2 — fundamentais para gerar o Sumário automático);
  5. Edição (Localizar `Ctrl + L`, Substituir `Ctrl + U`, Selecionar).
- **Lacunas**: Nenhuma lacuna. O atalho `Shift + F3` (que alterna a seleção entre TODAS MAIÚSCULAS, todas minúsculas e Primeira Letra Maiúscula) está perfeitamente registrado.
- **Didática**: A tabela de atalhos em português do Word é o maior trunfo para anular armadilhas de bancas examinadoras.
- **Como eu explicaria**:
  - Ensinaria os atalhos de Alinhamento com a "Regra do Fim da Palavra":
    * Alinhar à Es**Q**uerda: `Ctrl + Q` (letra Q no meio da palavra).
    * C**E**ntralizar: `Ctrl + E`.
    * Alinhar à Direita: `Ctrl + G` (Direita tem G de gravidade ou 'G'uiada à direita).
    * **J**ustificar: `Ctrl + J`.
  - O botão **Mostrar Tudo (`¶` — caractere Pilcrow)**: "É a lente de visão noturna do revisor militar. Ele revela o que os olhos comuns não veem: cada ponto médio `·` representa uma barra de espaço digitada; cada seta para a direita `->` representa uma tecla Tab; e o símbolo do parágrafo `¶` representa uma quebra de parágrafo gerada pela tecla Enter. Ele nunca sai na folha impressa de papel!".
  - Referências: Microsoft Support (Atalhos de teclado no Word; Formatar texto no Word).
- **Forma**: Muito boa, quadros bem diagramados.
- **Fixação**: 3 questões (`tec_2421084`, `mentoria_mcn_informatica_083_6e67cf`, `mentoria_mcn_informatica_084_95679f`). Gabaritos e justificativas analíticas sólidas.
- **Sugestão de ação**: MANTER.

### Word: guias Inserir e Design — `informatica/word-inserir-design`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os recursos da Guia Inserir (Páginas: Folha de Rosto, Página em Branco e Quebra de Página `Ctrl + Enter`; Tabelas e conversão texto em tabela; Ilustrações: Imagens, Formas, Ícones, Modelos 3D, SmartArt, Gráficos e Instantâneo/Captura de Tela; Cabeçalho, Rodapé e Número de Página; Texto: Caixa de Texto, Partes Rápidas, WordArt, Letra Capitular e Símbolos/Equações) e da Guia Design (Temas, Conjunto de Estilos, Cores, Fontes, Marca-d'água, Cor da Página e Bordas de Página) estão corretos.
- **Lacunas**:
  1. O validador apontou que a seção possui 10 quadros de destaque, fragmentando ligeiramente a fluidez da leitura. Recomenda-se consolidar dois quadros correlatos em tabelas comparativas.
  2. Enfatizar o recurso **Letra Capitular** (*Drop Cap*), muito cobrado em provas clássicas: a primeira letra do parágrafo é ampliada em destaque ocupando a altura de 2, 3 ou mais linhas subsequentes de texto.
- **Didática**: A diferença entre dar 30 vezes a tecla Enter para pular de página versus usar a **Quebra de Página (`Ctrl + Enter`)** é didaticamente impecável.
- **Como eu explicaria**:
  - Explicaria a Quebra de Página (`Ctrl + Enter`): "O candidato amador aperta a tecla Enter 25 vezes até o texto empurrar a linha para a folha seguinte. No dia seguinte, ele digita duas linhas a mais no primeiro parágrafo, e todo o documento restante desce descontrolado desformatando títulos e páginas! O profissional aperta `Ctrl + Enter`: ele cria uma barreira de aço intransponível. O texto seguinte pula imediatamente para o topo da folha seguinte e NUNCA sai daquela posição, não importa o que seja adicionado ou apagado na folha anterior!".
  - Tabela comparativa entre Cabeçalho/Rodapé padrão e a opção "Primeira Página Diferente" (obrigatória para trabalhos acadêmicos e documentos com capa formal).
  - Referências: Suporte Microsoft (Inserir uma quebra de página; Adicionar cabeçalho ou rodapé no Word).
- **Forma**: Ajustar a fragmentação de callouts excessivos apontada pelo validador.
- **Fixação**: 3 questões (`tec_2421085`, `mentoria_mcn_informatica_085_244fbe`, `mentoria_mcn_informatica_086_da11ec`).
- **Sugestão de ação**: AJUSTES PONTUAIS (consolidar quadros fragmentados e incluir detalhamento de Letra Capitular).

### Word: guias Layout, Referências e Correspondências — `informatica/word-layout-referencias-correspondencias`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A Guia Layout (Configurar Página: Margens, Orientação Retrato/Paisagem, Tamanho A4/Carta, Colunas, Quebras de Seção e Números de Linha; Hifenização), Guia Referências (Sumário Automático baseado em Estilos de Título, Notas de Rodapé `Alt + Ctrl + F`, Notas de Fim `Alt + Ctrl + D`, Citações e Bibliografia, Inserir Legenda e Índice Remissivo) e Guia Correspondências (Assistente de Mala Direta passo a passo, Envelopes e Etiquetas) estão plenamente cobertos.
- **Lacunas**:
  1. A explicação sobre **Quebras de Seção** (Quebra de Seção: Próxima Página versus Quebra de Seção: Contínua) é o ponto mais complexo do Word e precisa de um diagrama comparativo reforçado: demonstrar que para ter uma folha em formato Paisagem (deitada) no meio de um relatório onde todas as outras folhas estão em formato Retrato (em pé), é **OBRIGATÓRIO** inserir duas Quebras de Seção (uma antes e outra depois da folha deitada) e desvincular o cabeçalho/rodapé!
  2. O validador apontou excesso de quadros (11 quadros) e bateria com apenas 2 questões para 3.054 palavras. Ampliar para 4 questões.
- **Didática**: A explicação do Sumário Automático dependente da aplicação prévia de estilos de títulos (`Título 1`, `Título 2`) é cristalina.
- **Como eu explicaria**:
  - Explicaria a Quebra de Seção como as "Paredes de Alvenaria entre Apartamentos": Uma folha comum com quebra de página comum pertence ao mesmo apartamento: se você mudar a orientação para Paisagem ou colocar 3 colunas, o prédio inteiro vira paisagem ou 3 colunas. A Quebra de Seção ergue uma parede de concreto blindada: a Seção 1 pode ter folha A4 em pé, margem estreita e numeração romana; a Seção 2 pode ter folha A3 deitada com 3 colunas para um mapa pericial de incêndio; e a Seção 3 volta a ser A4 em pé com numeração arábica!
  - Para a **Mala Direta**: Explicar como a "Impressão em Massa Personalizada": junta o modelo padrão do ofício (documento principal) com uma planilha de nomes e endereços do Excel (fonte de dados), gerando 500 cartas individualizadas com nome, CPF e posto de cada militar automaticamente.
  - Referências: Microsoft Support (Inserir uma quebra de seção; Criar um sumário no Word; Usar mala direta).
- **Forma**: Consolidar os quadros em excesso e ampliar bateria de fixação.
- **Fixação**: 2 questões (`tec_2421086`, `mentoria_mcn_informatica_087_5919e1`). Recomenda-se adicionar 2 questões de bancas (sobre quebras de seção e sumário automático).
- **Sugestão de ação**: AJUSTES PONTUAIS (consolidar quadros, detalhar quebra de seção com folha paisagem e elevar fixação para 4 questões).

### Word: guias Revisão e Exibir — `informatica/word-revisao-exibir`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os recursos da Guia Revisão (Ortografia e Gramática tecla `F7`, Dicionário de Sinônimos `Shift + F7`, Contagem de Palavras, Traduzir, Controle de Alterações `Ctrl + Shift + E` com balões de marcações, Aceitar/Rejeitar Alterações, Comentários e Comparar Documentos) e da Guia Exibir (Painel de Navegação, Linhas de Grade, Réguas, Zoom e Gerenciamento de Janelas: Dividir Janela e Exibir Lado a Lado com Rolagem Sincronizada) estão corretos.
- **Lacunas**:
  1. Falta detalhar o funcionamento do **Controle de Alterações**: quando ativado, qualquer texto digitado aparece em cor diferente sublinhado; qualquer texto deletado aparece tachado ou em balão lateral de exclusão; e o documento final só se torna definitivo quando o revisor clica no botão "Aceitar Todas as Alterações" ou "Rejeitar Todas as Alterações".
  2. Bateria com apenas 2 questões para 2.309 palavras.
- **Didática**: A analogia das canetas de correção vermelha do professor para o Controle de Alterações é muito didática e intuitiva.
- **Como eu explicaria**:
  - Explicaria o Controle de Alterações (`Ctrl + Shift + E`) como a "Caneta Vermelha do Corregedor": "Quando você manda uma minuta de portaria para o comandante com o Controle de Alterações ligado, você não apaga nada definitivamente. O Word risca com caneta vermelha o que você sugere tirar e escreve em azul o que você sugere colocar. O comandante senta na mesa, analisa uma a uma com os botões 'Aceitar' (o texto vira definitivo) ou 'Rejeitar' (o texto original volta)".
  - Atalhos vitais:
    * **`F7`**: Verificação ortográfica e gramatical completa;
    * **`Shift + F7`**: Dicionário de sinônimos (*Thesaurus*).
  - Referências: Microsoft Support (Controlar alterações no Word; Atalhos da guia Revisão).
- **Forma**: Muito boa estruturação.
- **Fixação**: 2 questões (`tec_2421087`, `mentoria_mcn_informatica_088_99b0c0`). Adicionar 1 questão sobre Controle de Alterações (totalizando 3 questões).
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar atalhos F7 / Shift+F7 e ampliar fixação para 3 questões).

### Word: recursos avançados e atalhos — `informatica/word-recursos-avancados-atalhos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A gravação e execução de Macros em VBA no Word, as Partes Rápidas (AutoTexto), os atalhos de navegação e teclado mais cobrados em concursos públicos, e a personalização de estilos e modelos estão precisos.
- **Lacunas**:
  1. A tabela de atalhos cruzados em português precisa ser consolidada com a comparação explícita com o LibreOffice Writer, que é a principal pegadinha em provas de concurso.
  2. A fixação contém apenas 2 questões para 2.508 palavras.
- **Didática**: O catálogo de atalhos de formatação de fonte e parágrafo é excelente.
- **Como eu explicaria**:
  - Ensinaria o **Grande Quadro Comparativo de Atalhos de Prova (Word vs Writer)**:
    * Salvar: Word = `Ctrl + B` (*B*ackup/Guardar) | Writer = `Ctrl + S` (*S*ave).
    * Negrito: Word = `Ctrl + N` (*N*egrito) | Writer = `Ctrl + B` (*B*old).
    * Sublinhado: Word = `Ctrl + S` (*S*ublinhado) | Writer = `Ctrl + U` (*U*nderline).
    * Localizar: Word = `Ctrl + L` (*L*ocalizar) | Writer = `Ctrl + F` (*F*ind).
    * Substituir: Word = `Ctrl + U` | Writer = `Ctrl + H`.
    * Selecionar Tudo: Word = `Ctrl + T` (*T*udo) | Writer = `Ctrl + A` (*A*ll).
    * Novo Arquivo: Word = `Ctrl + O` | Writer = `Ctrl + N` (*N*ew).
    * Abrir Arquivo: Word = `Ctrl + A` (*A*brir) | Writer = `Ctrl + O` (*O*pen).
  - Mnemônico do Salvar: "No Word você Salva com **B** de Bombeiro (`Ctrl + B`); no Writer você Salva com **S** de Soldado (`Ctrl + S`)".
  - Referências: Microsoft Support (Atalhos de teclado no Word); The Document Foundation.
- **Forma**: Muito boa, tabelas bem alinhadas.
- **Fixação**: 2 questões (`tec_2421088`, `mentoria_mcn_informatica_089_1150c1`). Recomenda-se adicionar 2 questões de atalhos e macros (totalizando 4 questões).
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar tabela comparativa cruzada Word vs Writer e ampliar fixação para 4 questões).

---

## LibreOffice Writer (informatica/writer)

### Writer: conceitos, interface e novidades — `informatica/writer-interface`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A interface clássica do LibreOffice Writer (Barra de Menus, Barra de Ferramentas Padrão e de Formatação, Barra de Status inferior e Barra Lateral expansível com abas Propriedades `Ctrl + F5`, Estilos `F11`, Galeria e Navegador `F5`), os formatos ODF (`.odt` texto e `.ott` modelo), a compatibilidade com arquivos `.docx` e as inovações das versões modernas 7.x e 24.x estão impecáveis.
- **Lacunas**: Nenhuma lacuna conceitual. O validador apontou apenas que o parágrafo de abertura possui 160 palavras (sendo o alvo até 150), o que não afeta a qualidade substancial da seção.
- **Didática**: A diferenciação entre a interface tradicional de menus e os modos alternativos (como a Barra de Abas / Interface em Abas ativada em `Exibir > Interface do usuário > Em abas`, que replica a experiência da Faixa de Opções do Word) é muito oportuna.
- **Como eu explicaria**:
  - Ensinaria as extensões fundamentais do LibreOffice com a regra da terceira letra:
    * **ODT**: OpenDocument **T**ext (Writer — Processador de Texto);
    * **ODS**: OpenDocument **S**preadsheet (Calc — Planilha de Cálculo);
    * **ODP**: OpenDocument **P**resentation (Impress — Apresentação de Slides);
    * **ODG**: OpenDocument **G**raphics (Draw — Desenho Vetorial);
    * **ODB**: OpenDocument **B**ase (Base — Banco de Dados).
  - O Navegador (`F5`): "No Writer, apertar `F5` não atualiza a página web (não confunda com navegador de internet!). No Writer, `F5` abre o **Navegador**, uma árvore estruturada que lista instantaneamente todos os Títulos, Tabelas, Imagens, Marcadores e Seções do documento, permitindo saltar para qualquer objeto num clique".
  - Referências: Guia do LibreOffice Writer (Capítulo 1: Introdução ao Writer); The Document Foundation.
- **Forma**: Muito boa, estrutura em tópicos concisa.
- **Fixação**: 4 questões (`tec_2421089`, `mentoria_mcn_informatica_090_4a4a15`, `mentoria_mcn_informatica_091_d5ba07`, `tec_3612740`). Comentários analíticos precisos.
- **Sugestão de ação**: MANTER.

### Writer: menus Arquivo e Editar — `informatica/writer-arquivo-editar`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O mapeamento completo dos comandos do Menu Arquivo (Novo `Ctrl + N`, Abrir `Ctrl + O`, Salvar `Ctrl + S`, Salvar Como `Ctrl + Shift + S`, Exportar como PDF diretamente pelo botão da barra de ferramentas, Imprimir `Ctrl + P`, Propriedades e Assinaturas Digitais) e do Menu Editar (Desfazer `Ctrl + Z`, Refazer `Ctrl + Y`, Recortar `Ctrl + X`, Copiar `Ctrl + C`, Colar `Ctrl + V`, Colar Especial `Ctrl + Shift + V`, Localizar `Ctrl + F`, Localizar e Substituir `Ctrl + H`, Selecionar Tudo `Ctrl + A` e o Modo de Edição/Proteção contra Gravação) está impecável.
- **Lacunas**: Nenhuma lacuna. O validador apontou menção ao exemplo "PMPE", devendo ser verificado apenas se é exemplo de caso prático (o que é pedagogicamente perfeitamente legítimo).
- **Didática**: A apresentação do recurso "Exportar Diretamente como PDF" (ícone nativo de um clique na barra padrão) e as opções avançadas de PDF híbrido (que embute o código-fonte `.odt` dentro do próprio PDF para permitir reedição futura) é um dos tópicos mais ricos da seção.
- **Como eu explicaria**:
  - Ensinaria o comando **Colar Especial no Writer (`Ctrl + Shift + V`)**: "Ao copiar um texto formatado da internet com fundo colorido, fontes bizarras e links, se você usar o Colar comum (`Ctrl + V`), toda a bagunça visual é colada no seu documento. No Writer, o atalho de ouro é **`Ctrl + Shift + V` -> Texto Não Formatado**: ele limpa toda a sujeira visual e cola puramente as palavras, aplicando automaticamente a fonte e o parágrafo do seu documento!".
  - Mnemônico dos atalhos do Menu Editar:
    * Localizar: `Ctrl + F` (*Find*);
    * Substituir: `Ctrl + H`;
    * Selecionar Tudo: `Ctrl + A` (*All*).
  - Referências: LibreOffice Help (Menu Arquivo; Menu Editar do Writer).
- **Forma**: Muito boa. Texto robusto de 4.067 palavras.
- **Fixação**: 4 questões (`tec_2421090`, `mentoria_mcn_informatica_092_6b47c4`, `mentoria_mcn_informatica_093_0d10b7`, `tec_3612741`). Justificativas completas.
- **Sugestão de ação**: MANTER.

### Writer: menus Exibir, Inserir e Formatar — `informatica/writer-exibir-inserir-formatar`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As opções do Menu Exibir (Modo Normal versus Modo de Exibição Web, Marcas de Formatação / Caracteres Não Imprimíveis `Ctrl + F10`, Réguas `Ctrl + Shift + R`, Barra Lateral `Ctrl + F5`), do Menu Inserir (Quebra de Página `Ctrl + Enter`, Imagem, Gráfico, Caixa de Texto, Cabeçalho e Rodapé, Número de Página, Campo: Data, Hora, Título, Autor; Hiperlink `Ctrl + K`, Nota de Rodapé `Ctrl + Alt + F`, Nota de Fim `Ctrl + Alt + D`, Caractere Especial) e do Menu Formatar (Texto: Negrito `Ctrl + B`, Itálico `Ctrl + I`, Sublinhado `Ctrl + U`; Alinhamento: Esquerda `Ctrl + L`, Centralizado `Ctrl + E`, Direita `Ctrl + R`, Justificado `Ctrl + J`; Limpar Formatação Direta `Ctrl + M`) estão rigorosamente conformes à documentação oficial do LibreOffice.
- **Lacunas**: Nenhuma lacuna. Destaque para o atalho de desformatação: no Writer, para limpar a formatação direta do texto selecionado e voltar ao estilo padrão, o atalho é **`Ctrl + M`** (muito cobrado em bancas!).
- **Didática**: A visualização das Marcas de Formatação (`Ctrl + F10`) e a distinção entre quebra de linha suave (`Shift + Enter`) e quebra de parágrafo (`Enter`) estão tratadas com perfeição.
- **Como eu explicaria**:
  - Ensinaria o atalho **`Ctrl + M`** como o "Apagador do Quadro Negro": Se um texto colado veio com negrito, fonte amarela e tamanho 18, selecione o trecho e aperte `Ctrl + M`: ele zera instantaneamente toda a maquiagem visual e retorna o texto à tipografia limpa do Estilo Padrão do parágrafo.
  - Para as Marcas de Formatação: no Word o atalho é `Ctrl + *` (ou `Ctrl + Shift + 8`); no LibreOffice Writer o atalho é **`Ctrl + F10`**.
  - Referências: Documentação do LibreOffice Writer (Capítulo 4: Formatação de Texto; Menus Inserir e Formatar).
- **Forma**: Muito boa, tabelas bem diagramadas.
- **Fixação**: 4 questões (`tec_2421091`, `mentoria_mcn_informatica_094_ea4669`, `mentoria_mcn_informatica_095_bcf53f`, `tec_3612742`). Todas com análises completas.
- **Sugestão de ação**: MANTER.

### Writer: menus Estilo, Tabela, Formulário e Ferramentas — `informatica/writer-estilo-tabela-ferramentas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O Menu Estilos (Estilos de Parágrafo, Caractere, Quadro, Página, Lista e Tabela; atalho de Gerenciar Estilos tecla **`F11`**), Menu Tabela (Inserir Tabela `Ctrl + F12`, Linhas, Colunas, Mesclar Células, Dividir Células, Barra de Fórmulas na tabela `F2`), Menu Formulário (caixas de texto, botões de opção, caixas de seleção para formulários em PDF) e Menu Ferramentas (Verificação Ortográfica **`F7`**, Dicionário de Sinônimos `Ctrl + F7`, Idioma, Contagem de Palavras, Numeração de Linhas, e Personalizar) estão perfeitamente documentados.
- **Lacunas**: Nenhuma lacuna relevante. A seção destaca o fato de que no Writer tabelas de texto possuem suporte a fórmulas numéricas básicas através da tecla `F2` (Barra de Fórmulas dentro do Writer).
- **Didática**: A explicação da filosofia de Estilos do LibreOffice (separação rigorosa entre conteúdo semântico e apresentação visual) é um diferencial de qualidade teórica.
- **Como eu explicaria**:
  - Ensinaria a tecla **`F11` (Estilos no Writer)**: "O coração e a alma do LibreOffice se chamam Estilos. Apertar `F11` abre o painel mestre de estilos na barra lateral. Enquanto o usuário amador formata parágrafo por parágrafo manualmente, o profissional aplica 'Título 1', 'Título 2' e 'Corpo de Texto'. Se o comandante mandar mudar a fonte de 500 páginas de Arial para Times New Roman, o usuário amador passa 3 dias mudando página por página; o profissional clica com o botão direito no Estilo em `F11`, muda para Times New Roman e todo o documento de 500 páginas atualiza em 1 segundo!".
  - Diferença de atalho ortográfico:
    * Ortografia e Gramática: tecla **`F7`** em ambos (Word e Writer).
    * Sinônimos: no Word é `Shift + F7`; no Writer é **`Ctrl + F7`**!
  - Referências: Guia do LibreOffice Writer (Capítulo 3: Trabalhando com Estilos; Capítulo 9: Tabelas de Texto).
- **Forma**: Muito boa, rica em detalhes práticos.
- **Fixação**: 4 questões (`tec_2421092`, `mentoria_mcn_informatica_096_d2c206`, `mentoria_mcn_informatica_097_37996c`, `tec_3612743`).
- **Sugestão de ação**: MANTER.

### Writer: mala direta, trabalho com texto e atalhos — `informatica/writer-mala-direta-atalhos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O Assistente de Mala Direta do Writer (`Ferramentas > Assistente de mala direta`), o vínculo com fontes de dados externas (planilhas `.ods`, bancos de dados `.odb`), o gerenciamento de versões e o catálogo exaustivo de teclas de atalho do Writer estão impecáveis.
- **Lacunas**: Nenhuma lacuna. A seção traz um resumo comparativo de atalhos em relação ao Microsoft Word que serve de guia definitivo para o candidato.
- **Didática**: Excelente. A dissecação dos passos da Mala Direta no Writer desmistifica um dos procedimentos mais temidos pelos estudantes.
- **Como eu explicaria**:
  - Ensinaria o roteiro da Mala Direta em 4 passos simples:
    * 1. Criar o documento-base do ofício com os textos fixos;
    * 2. Apertar **`F4`** (Fontes de Dados) para visualizar e conectar a tabela de dados cadastrais dos destinatários;
    * 3. Arrastar os cabeçalhos das colunas (Nome, Posto, Matrícula) para dentro do texto do documento, criando os campos dinâmicos `<Nome>`, `<Posto>`;
    * 4. Clicar em Imprimir ou Concluir: o Writer pergunta se você deseja imprimir uma mala direta; ao responder sim, ele mescla os dados e gera os arquivos individuais prontos para envio.
  - Referências: Guia do LibreOffice Writer (Capítulo 14: Mala Direta); The Document Foundation.
- **Forma**: Clareza exemplar.
- **Fixação**: 4 questões (`tec_2421093`, `mentoria_mcn_informatica_098_e8c894`, `mentoria_mcn_informatica_099_6086f6`, `tec_3612744`). Justificativas didáticas e densas.
- **Sugestão de ação**: MANTER.

---

## Apresentações: PowerPoint e Impress (informatica/apresentacoes)

### PowerPoint: conceitos e evolução das versões — `informatica/powerpoint-versoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A evolução histórica do PowerPoint (2010 a 2021 e Microsoft 365), os formatos de arquivo nativos (`.pptx` apresentação padrão editável, `.pptm` com macros, `.potx` modelo de apresentação e `.ppsx` apresentação de slides que abre diretamente em tela cheia no modo de exibição de apresentação), e a compatibilidade multimídia estão corretos.
- **Lacunas**: Nenhuma lacuna. Destaque para o tratamento do formato **`.ppsx`** (*PowerPoint Slide Show*), que não abre a tela de edição da Faixa de Opções, mas sim inicia diretamente a apresentação de slides em tela cheia ao receber duplo clique no Windows.
- **Didática**: A tabela comparando `.pptx` (Modo Edição) versus `.ppsx` (Modo Show/Apresentação) é direta e anula uma das questões mais clássicas do Cebraspe e da FCC.
- **Como eu explicaria**:
  - Ensinaria a diferença entre `.pptx` e `.ppsx` com a "Regra do Show":
    * O formato que termina com **X** (`.pptx`): abre na mesa de trabalho, mostrando todos os botões de edição, slides laterais e ferramentas para quem está PREPARANDO a aula.
    * O formato que termina com **S** de *Show* (`.ppsx`): abre diretamente no palco em tela cheia com os refletores acesos para a plateia! Não exibe nenhuma barra de ferramentas de edição. Terminou o último slide ou apertou Esc, o programa fecha automaticamente.
  - Referências: Microsoft Learn (Formatos de arquivo com suporte no PowerPoint); Suporte da Microsoft.
- **Forma**: Muito boa.
- **Fixação**: 3 questões (`tec_2421094`, `mentoria_mcn_informatica_100_7c0e5a`, `mentoria_mcn_informatica_101_b12d59`). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### PowerPoint: interface, Faixa de Opções e painéis — `informatica/powerpoint-interface`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A anatomia da janela do PowerPoint (Barra de Título, Faixa de Opções, Painel de Miniaturas de Slides à esquerda, Área Central de Trabalho do Slide, Painel de Notas inferior e Barra de Status), e os modos de exibição (Normal — padrão, Classificador de Slides, Modo de Exibição de Leitura e Apresentação de Slides) estão precisamente mapeados.
- **Lacunas**: Nenhuma lacuna relevante. A função do painel Classificador de Slides (visão geral em mosaico de todos os slides da apresentação, ideal para reordenar, duplicar ou aplicar transições em lote) está claramente abordada.
- **Didática**: A analogia do mosaico de fotos para o Classificador de Slides é excelente.
- **Como eu explicaria**:
  - Explicaria o **Modo Classificador de Slides**: "Imagine que você espalhou 40 fotografias de uma operação sobre uma grande mesa de reuniões. Você olha de cima e consegue ver todas as 40 fotos ao mesmo tempo. Pode pegar a foto 15 e arrastar com a mão para a posição 2, ou selecionar 5 fotos de uma vez e deletar. Esse é exatamente o Modo Classificador de Slides: você não edita o texto de dentro de um slide, você gerencia a ordem e a sequência da apresentação inteira!".
  - Referências: Suporte Microsoft (Modos de exibição no PowerPoint; Personalizar o espaço de trabalho).
- **Forma**: Muito boa.
- **Fixação**: 3 questões (`tec_2421095`, `mentoria_mcn_informatica_102_56133a`, `mentoria_mcn_informatica_103_68910d`).
- **Sugestão de ação**: MANTER.

### PowerPoint: guia Arquivo, formatos e guia Página Inicial — `informatica/powerpoint-arquivo-pagina-inicial`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A Guia Arquivo e exportação (para PDF, vídeo `.mp4` e imagens em lote `.png`/`.jpg`), a Guia Página Inicial com o grupo Slides (Novo Slide atalho `Ctrl + M`, Layout de Slide, Redefinir, Seção), Área de Transferência, Fonte, Parágrafo (Colunas no slide, Direção do Texto, Alinhamento do Texto na caixa vertical: Superior, Meio, Inferior), Desenho e Edição estão corretos.
- **Lacunas**: Gravar com força o atalho mais traiçoeiro do PowerPoint:
  * Para inserir um **Novo Slide**: o atalho é **`Ctrl + M`**! (Não confunda com `Ctrl + N`, que cria uma Nova Apresentação em branco!).
  * Para **Duplicar Slide** selecionado: o atalho é **`Ctrl + D`**!
- **Didática**: A ênfase na diferença entre criar um novo arquivo (`Ctrl + O` no Word / `Ctrl + O` no PowerPoint para abrir, `Ctrl + N` para nova apresentação) e inserir novo slide (`Ctrl + M`) resolve muitas questões de prova.
- **Como eu explicaria**:
  - Mnemônico do Novo Slide: "No PowerPoint, o atalho de **Novo Slide** é **`Ctrl + M`** de *Mais um slide*! Se você apertar `Ctrl + N`, o programa entende *Nova Apresentação* e abre outro arquivo vazio na tela!".
  - Tabela dos layouts canônicos de slides: Slide de Título, Título e Conteúdo (padrão com marcadores e ícones de inserção de tabela, gráfico, imagem e vídeo), Cabeçalho da Seção, Duas Partes de Conteúdo, Comparação, Somente Título e Em Branco.
  - Referências: Suporte Microsoft (Atalhos de teclado do PowerPoint; Adicionar e formatar slides).
- **Forma**: Muito boa estruturação.
- **Fixação**: 3 questões (`tec_2421096`, `mentoria_mcn_informatica_104_118c7e`, `mentoria_mcn_informatica_105_7a5991`). Resoluções analíticas sólidas.
- **Sugestão de ação**: MANTER.

### PowerPoint: guias Inserir, Design, Transições e Animações — `informatica/powerpoint-inserir-design-animacoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A Guia Inserir (Mídia: Vídeo, Áudio e Gravação de Tela), Guia Design (Temas e Variantes, Tamanho do Slide: Padrão 4:3 versus Widescreen 16:9), Guia Transições (efeitos de transição entre um slide e outro: Empurrão, Esmaecer, Dividir, Transformar/Morph; Duração e Som) e Guia Animações (efeitos aplicados a objetos internos do slide categorizados em: Entrada verde, Ênfase amarela, Saída vermelha e Trajetórias de Animação; Painel de Animação, Disparador/Trigger e Intervalo: Ao Clicar, Com o Anterior e Após o Anterior) estão impecáveis.
- **Lacunas**: Nenhuma lacuna conceitual. A distinção ontológica entre Transição (troca de slides) e Animação (movimento de objetos dentro do slide) está perfeitamente delimitada.
- **Didática**: A codificação das 4 famílias de Animações pelo semáforo de cores (Entrada = Verde; Ênfase = Amarelo; Saída = Vermelho) é a melhor técnica mnemônica para essa matéria.
- **Como eu explicaria**:
  - Explicaria com a "Analogia da Peça de Teatro":
    * **Transição**: É o fechar e abrir das cortinas do teatro entre um ato e outro (a passagem do Slide 1 para o Slide 2).
    * **Animações**: É a coreografia dos atores no palco durante a cena:
      - *Animação de Entrada (Verde)*: O ator entra andando no palco (o texto surge voando ou surgindo na tela).
      - *Animação de Ênfase (Amarela)*: O ator dá um pulo ou grita no centro do palco chamando atenção para si (o texto pulsa, muda de cor ou gira, sem sair do lugar).
      - *Animação de Saída (Vermelha)*: O ator sai de cena e vai para os bastidores (o texto desaparece ou voa para fora da tela).
      - *Trajetória de Animação*: O ator segue uma linha desenhada no chão do palco (o gráfico desliza em curva da esquerda para a direita).
  - Referências: Suporte Microsoft (Adicionar transições entre slides; Aplicar efeitos de animação a texto ou objetos).
- **Forma**: Clareza técnica excelente.
- **Fixação**: 3 questões (`tec_2421097`, `mentoria_mcn_informatica_106_c07eb1`, `mentoria_mcn_informatica_107_c6248b`). Gabaritos e análises irretocáveis.
- **Sugestão de ação**: MANTER.

### PowerPoint: apresentação de slides, revisão, exibição e slide mestre — `informatica/powerpoint-apresentacao-revisao-exibir`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A Guia Apresentação de Slides (Do Começo `F5`, Do Slide Atual `Shift + F5`, Apresentação Personalizada, Configurar Apresentação de Slides e Usar Modo de Exibição do Apresentador), atalhos de controle durante a apresentação em tela cheia (Tela Preta com a letra `E` ou tecla ponto `.`; Tela Branca com a letra `C` ou vírgula `,`; Apontador Laser com `Ctrl + L`; Caneta com `Ctrl + P`; Borracha com `E`), e o poderoso recurso de **Slide Mestre** (`Guia Exibir > Slide Mestre`) estão perfeitamente delineados.
- **Lacunas**: Nenhuma lacuna relevante. A explicação sobre o Modo de Exibição do Apresentador (a plateia vê apenas o slide limpo no projetor/telão, enquanto na tela do notebook o orador enxerga o slide atual, o próximo slide da fila, um cronômetro de tempo transcorrido e as anotações secretas de texto) é exemplar.
- **Didática**: O tratamento do Slide Mestre como o "DNA genético de todos os slides" é memorável.
- **Como eu explicaria**:
  - Ensinaria o **Slide Mestre** como a "Matriz de Moeda da Casa da Moeda": "Se você tem uma apresentação de 120 slides e o Comandante exige que o brasão do Corpo de Bombeiros apareça exatamente no canto superior direito de todos os slides, você não cola a figura 120 vezes! Você vai em `Exibir > Slide Mestre`, clica no slide mestre do topo (o slide pai) e cola o brasão ali uma única vez. No mesmo milésimo de segundo, todos os 120 slides da apresentação herdam o brasão na mesma coordenada milimétrica!".
  - Atalhos de ouro da Apresentação:
    * Iniciar do 1º slide: **`F5`**;
    * Iniciar do slide em que estou posicionado: **`Shift + F5`**;
    * Escurecer a tela para a plateia olhar para o orador: letra **`E`** (ou ponto `.`);
    * Clarear a tela em branco: letra **`C`** (ou vírgula `,`);
    * Encerrar a apresentação: tecla **`Esc`**.
  - Referências: Suporte Microsoft (Usar o Modo de Exibição do Apresentador; O que é um slide mestre?).
- **Forma**: Muito boa, estrutura em tópicos fluida.
- **Fixação**: 3 questões (`tec_2421098`, `mentoria_mcn_informatica_108_3cfda8`, `mentoria_mcn_informatica_109_7b19b6`). Comentários analíticos precisos.
- **Sugestão de ação**: MANTER.

### Impress: conceitos, interface e modos de exibição — `informatica/impress-interface`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A interface do LibreOffice Impress (Barra de Menus, Painel de Slides à esquerda, Espaço Central de Trabalho, Barra Lateral com abas de Propriedades, Estilos, Galeria, Navegador `F5`, Transição de Slides e Animações), os formatos nativos ODF (`.odp` apresentação e `.otp` modelo), a compatibilidade com arquivos `.pptx`, e os Modos de Exibição (Normal, Estrutura de Tópicos, Notas e Classificador de Slides) estão rigorosamente conformes à documentação oficial do LibreOffice.
- **Lacunas**: Nenhuma lacuna conceitual expressiva.
- **Didática**: A tabela comparando a interface do PowerPoint com a do Impress facilita a transposição de conhecimento entre as suítes.
- **Como eu explicaria**:
  - Destacaria a extensão padrão: **`.odp`** (OpenDocument **P**resentation).
  - Tabela comparativa de equivalência de ferramentas:
    * No PowerPoint: Transições e Animações ficam em duas Guias separadas na Faixa de Opções.
    * No Impress: Transições e Animações são ícones rápidos integrados diretamente na **Barra Lateral** à direita da tela, permitindo ajustar efeitos e tempos sem sair da tela principal de trabalho!
  - Referências: Guia do LibreOffice Impress (Capítulo 1: Introdução ao Impress); The Document Foundation.
- **Forma**: Muito boa, concisa e estruturada.
- **Fixação**: 3 questões (`tec_2421099`, `mentoria_mcn_informatica_110_b4a8e2`, `mentoria_mcn_informatica_111_028445`). Gabaritos e justificativas analíticas sólidas.
- **Sugestão de ação**: MANTER.

### Impress: barra lateral, menus, slide mestre e atalhos — `informatica/impress-menus-atalhos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os comandos dos menus do Impress (Menu Apresentação: Iniciar do Primeiro Slide `F5`, Iniciar do Slide Atual `Shift + F5`, Configurações da Apresentação), Menu Exibir (Modo Slide Mestre `Exibir > Slide mestre`), o Console do Apresentador e o catálogo de atalhos estão corretos.
- **Lacunas**:
  1. Destacar a diferença de teclas de escurecimento de tela durante a apresentação no Impress:
     * No PowerPoint: tecla `E` (tela preta) e `C` (tela branca);
     * No LibreOffice Impress: tecla **`B`** ou `.` (para tela preta / *Black*) e tecla **`W`** ou `,` (para tela branca / *White*). Essa distinção de teclas com base nas iniciais em inglês é cobrada em provas de concursos estaduais.
  2. Bateria com apenas 2 questões para 2.025 palavras. Recomenda-se adicionar 1 questão sobre Slide Mestre ou atalhos de apresentação no Impress.
- **Didática**: A abordagem do Console do Apresentador no Impress é clara e objetiva.
- **Como eu explicaria**:
  - Ensinaria os atalhos de apresentação com a tabela de correspondência direta:
    * Iniciar do início: `F5` (igual em ambos).
    * Iniciar do slide atual: `Shift + F5` (igual em ambos).
    * Tela preta: PowerPoint = `E` (*E*scuro); Impress = `B` (*B*lack).
    * Tela branca: PowerPoint = `C` (*C*laro); Impress = `W` (*W*hite).
    * Slide Mestre no Impress: ativado no menu `Exibir > Slide mestre` (para fechar: clique em `Fechar modo mestre` na barra de ferramentas flutuante).
  - Referências: Guia do LibreOffice Impress (Capítulo 2: Usando Slides Mestres e Estilos; Capítulo 9: Apresentações de Slides); The Document Foundation.
- **Forma**: Boa estruturação.
- **Fixação**: 2 questões (`tec_2421100`, `mentoria_mcn_informatica_112_05691d`). Ampliar para 3 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar tabela comparativa de teclas de tela preta/branca B/W versus E/C e elevar fixação para 3 questões).

## Windows 11 (informatica/windows)

### Windows 11: introdução, novidades, requisitos e versões — `informatica/windows-introducao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os requisitos mínimos de hardware do Windows 11 (Processador 64 bits de 1 GHz com 2 ou mais núcleos, 4 GB de memória RAM, 64 GB de disco, firmware UEFI com Inicialização Segura / *Secure Boot*, chip TPM 2.0 / *Trusted Platform Module*, placa de vídeo compatível com DirectX 12 / WDDM 2.0 e tela HD 720p), a extinção definitiva de versões de 32 bits e as edições Home, Pro e Enterprise estão rigorosamente precisos.
- **Lacunas**: Nenhuma lacuna expressiva. A seção destaca o papel do chip TPM 2.0 como processador criptográfico dedicado que protege chaves de criptografia e impede ataques físicos à integridade do boot.
- **Didática**: A tabela de requisitos e o quadro comparativo entre Windows 10 e Windows 11 sintetizam perfeitamente o que as bancas (Cebraspe, FGV e AOCP) cobram em provas atuais.
- **Como eu explicaria**:
  - Ensinaria os requisitos com o mnemônico "A Regra do 64-4-64-TPM":
    * Processador obrigatoriamente de **64 bits** (o Windows 11 é o primeiro Windows da história a abandonar completamente a arquitetura de 32 bits x86!);
    * Mínimo de **4 GB** de memória RAM;
    * Mínimo de **64 GB** de espaço em disco rígido ou SSD;
    * **UEFI + Secure Boot**: substitui a BIOS clássica e impede carregamento de rootkits no boot;
    * **TPM 2.0**: o "cofre de hardware" soldado na placa-mãe que guarda as chaves do BitLocker e as credenciais do Windows Hello.
  - Diferença entre Windows 11 Home e Pro: A edição Home não possui o BitLocker completo em volumes locais, não suporta ingresso em Domínio corporativo Active Directory e exige conta Microsoft conectada à internet na instalação inicial.
  - Referências: Microsoft Learn (Requisitos de sistema do Windows 11; Especificações e edições do Windows 11).
- **Forma**: Muito boa, termos claros e destacados.
- **Fixação**: 3 questões (`tec_2421101`, `mentoria_mcn_informatica_113_5d2b77`, `mentoria_mcn_informatica_114_9e2f1b`). Gabaritos e justificativas analíticas corretos.
- **Sugestão de ação**: MANTER.

### Windows 11: área de trabalho, ícones, atalhos e barra de tarefas — `informatica/windows-area-trabalho`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A interface da Área de Trabalho (Desktop), a Barra de Tarefas com botões centralizados por padrão (com opção de alinhamento à esquerda nas configurações), a Área de Notificação / Ícones do Sistema (Bandeja / *System Tray*) e os novos painéis de Configurações Rápidas (`Win + A`) e Central de Notificações com Calendário (`Win + N`) estão corretos.
- **Lacunas**:
  1. A seção deve alertar para uma restrição do Windows 11 frequentemente explorada em pegadinhas de bancas: na versão padrão do Windows 11, a Barra de Tarefas é **fixada obrigatoriamente na parte inferior da tela**, não sendo mais possível arrastá-la livremente para o topo ou laterais da tela como ocorria no Windows 10.
  2. A extensão do texto (2.812 palavras) ficou ligeiramente abaixo da faixa usual de referência do material-base (4.870 palavras), embora cubra todos os tópicos essenciais.
- **Didática**: A separação entre o atalho de Configurações Rápidas (`Win + A` de *Action/Ação*) e Central de Notificações (`Win + N` de *Notificação*) é fundamental para memorização.
- **Como eu explicaria**:
  - Ensinaria os atalhos de bolso da Barra de Tarefas:
    * **`Win + A`**: Abre o painel de **Ações Rápidas** (Wi-Fi, Bluetooth, Modo Avião, Volume, Brilho);
    * **`Win + N`**: Abre as **Notificações** e a folha do Calendário;
    * **`Win + D`**: Mostra / Oculta a **Área de Trabalho** (minimiza todas as janelas abertas);
    * **`Win + Número (1 a 9)`**: Abre ou alterna para o aplicativo fixado na posição numérica correspondente na Barra de Tarefas!
  - Para a Lixeira do Windows: Ícone especial da área de trabalho; arquivos apagados de unidades locais (disco rígido/SSD interno) vão para a Lixeira e podem ser restaurados. **PORÉM**: arquivos apagados de pendrives ou de pastas compartilhadas na rede corporativa **NÃO VÃO PARA A LIXEIRA** — são excluídos permanentemente de imediato!
  - Referências: Microsoft Support (Atalhos de teclado no Windows; Como usar a barra de tarefas no Windows 11).
- **Forma**: Boa estruturação.
- **Fixação**: 3 questões (`tec_2421102`, `mentoria_mcn_informatica_115_d4a1cf`, `mentoria_mcn_informatica_116_62145b`).
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar restrição da barra de tarefas inferior e pegadinha da lixeira em pendrives).

### Windows 11: menu Iniciar, pesquisa e visão de tarefas — `informatica/windows-menu-iniciar`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O novo Menu Iniciar do Windows 11 (área superior de Aplicativos Fixados, botão \"Todos os aplicativos\", área inferior de itens \"Recomendados\" com arquivos e programas recentes sincronizados com o Microsoft 365 e botão Ligar/Desligar), a Pesquisa Integrada do Windows com inteligência de busca local e web (`Win + S`), a Visão de Tarefas (*Task View* `Win + Tab`) e a criação e alternância de Múltiplas Áreas de Trabalho Virtuais estão impecáveis.
- **Lacunas**: Nenhuma lacuna técnica. Os atalhos de gerenciamento de Áreas de Trabalho Virtuais estão plenamente documentados.
- **Didática**: A analogia das Áreas de Trabalho Virtuais com salas de reuniões separadas no quartel (uma mesa limpa para ocorrências de trânsito, outra para resgate e outra para redação de relatórios) é muito funcional.
- **Como eu explicaria**:
  - Ensinaria o pacote de atalhos das **Áreas de Trabalho Virtuais**:
    * **`Win + Tab`**: Abre a Visão de Tarefas (exibe todas as janelas abertas e a barra de áreas de trabalho virtuais no topo);
    * **`Win + Ctrl + D`**: Cria instantaneamente uma nova Área de Trabalho Virtual vazia (**D** de *Desktop*);
    * **`Win + Ctrl + Seta para Esquerda/Direita`**: Desliza suavemente entre as diferentes áreas de trabalho criadas;
    * **`Win + Ctrl + F4`**: Fecha a área de trabalho virtual atual (e transfere todas as suas janelas abertas para a área vizinha sem fechá-las!).
  - O famoso **Menu de Acesso Rápido / Usuário Avançado (`Win + X`)**: \"Aperte `Win + X` para abrir o menu secreto dos técnicos: dá acesso direto sem enrolação ao Gerenciador de Dispositivos, Gerenciador de Disco, Terminal, Conexões de Rede e Visualizador de Eventos!\".
  - Referências: Microsoft Support (Várias áreas de trabalho no Windows; Novidades do Menu Iniciar).
- **Forma**: Muito boa.
- **Fixação**: 3 questões (`tec_2421103`, `mentoria_mcn_informatica_117_a298be`, `mentoria_mcn_informatica_118_17e361`).
- **Sugestão de ação**: MANTER.

### Windows 11: janelas e painéis do Explorador de Arquivos — `informatica/windows-janelas-explorador`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O Explorador de Arquivos do Windows 11 (*File Explorer* `Win + E`), a introdução revolucionária da **Navegação por Abas/Guias** (atalhos `Ctrl + T` para nova guia, `Ctrl + W` para fechar guia), a Barra de Comandos simplificada superior, o Painel de Navegação à esquerda (Acesso Rápido / Página Inicial, OneDrive, Este Computador, Rede), o Painel de Detalhes (`Alt + Shift + P`) e o Painel de Visualização de Arquivos (`Alt + P`), bem como a tecnologia **Snap Layouts** (`Win + Z`) e **Snap Groups** para organização multijanela na tela estão perfeitos.
- **Lacunas**: Nenhuma lacuna. A seção traz um rico detalhamento da tecnologia Snap, que substituiu o antigo arrasto manual de janelas para os cantos da tela.
- **Didática**: A analogia das Abas do Explorador de Arquivos com as abas de navegadores web facilita a compreensão imediata do candidato.
- **Como eu explicaria**:
  - Ensinaria o **Snap Layouts (`Win + Z`)**: \"Quando você passa o cursor do mouse sobre o botão Maximizar da janela (ou aperta o atalho mágico **`Win + Z`**), o Windows 11 abre um menu visual flutuante com matrizes de divisão de tela: 2 janelas meio-a-meio (50/50 ou 70/30), 3 janelas com coluna principal, ou 4 janelas em quadrantes (25% cada). Você clica em uma caixa e a janela se encaixa como uma peça de lego magnética!\".
  - Atalhos de ouro do Explorador de Arquivos:
    * **`Win + E`**: Abre o Explorador de Arquivos;
    * **`Ctrl + T`**: Abre uma Nova Aba dentro da mesma janela;
    * **`Alt + P`**: Liga/Desliga o **Painel de Visualização** à direita (permite ler o PDF ou ver a foto sem precisar abrir o aplicativo!);
    * **`F2`**: Renomeia o arquivo ou pasta selecionada;
    * **`F3`** ou `Ctrl + F`: Posiciona o cursor na caixa de pesquisa de arquivos.
  - Referências: Microsoft Support (Novidades do Explorador de Arquivos no Windows 11; Organizar suas janelas com layouts de ajuste).
- **Forma**: Muito boa, estrutura límpida.
- **Fixação**: 4 questões (`tec_2421104`, `mentoria_mcn_informatica_119_39be24`, `mentoria_mcn_informatica_120_5806c9`, `tec_3612745`). Justificativas dissecando cada alternativa.
- **Sugestão de ação**: MANTER.

### Windows 11: Painel de Controle — `informatica/windows-painel-controle`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A coexistência histórica e técnica entre o tradicional **Painel de Controle** clássico (com suas 8 categorias: Sistema e Segurança, Rede e Internet, Hardware e Sons, Programas, Contas de Usuário, Aparência e Personalização, Relógio e Região, Facilidade de Acesso; e visualização por Ícones Grandes/Pequenos) e o moderno aplicativo **Configurações** (`Win + I`), o processo gradual de migração de ferramentas e a manutenção de ferramentas legadas avançadas estão perfeitamente conceituados.
- **Lacunas**: Nenhuma. A seção deixa claro que o Painel de Controle clássico NÃO foi extinto no Windows 11, continuando plenamente acessível pelo comando `control.exe` no Executar ou pela barra de pesquisa.
- **Didática**: A tabela de correspondência entre as 8 categorias do Painel de Controle clássico e os módulos do moderno painel de Configurações é muito útil.
- **Como eu explicaria**:
  - Explicaria a coexistência como \"A Mansão com a Casa de Máquinas Antiga\": \"O aplicativo Configurações (`Win + I`) é a sala de visitas moderna e elegante da mansão, projetada com botões grandes e espaçados para uso com mouse ou telas sensíveis ao toque. O Painel de Controle clássico é o porão / casa de máquinas: embora a Microsoft queira migrar tudo para a sala de visitas, certas ferramentas de engenharia profunda (painel de impressoras avançado, opções de energia complexas, configurações de som com taxas de amostragem em kHz) continuam vivas no Painel de Controle tradicional\".
  - Para abrir o Painel de Controle clássico via atalho: pressione `Win + R` (Executar), digite `control` e tecle Enter.
  - Referências: Microsoft Support (Onde está o Painel de Controle no Windows 11?); Microsoft Learn.
- **Forma**: Muito boa, organização impecável.
- **Fixação**: 3 questões (`tec_2421105`, `mentoria_mcn_informatica_121_8b31a5`, `mentoria_mcn_informatica_122_60b71e`). Comentários analíticos precisos.
- **Sugestão de ação**: MANTER.

### Windows 11: Configurações de sistema, tela, energia e recuperação — `informatica/windows-configuracoes-sistema`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os módulos do grupo Sistema no app Configurações (`Win + I > Sistema`): Tela (resolução, escala e taxa de atualização em Hz), Som, Notificações, Assistente de Foco / Foco, Energia e Bateria (modos de energia de Melhor Eficiência Energética versus Melhor Desempenho), Armazenamento (Sensor de Armazenamento para limpeza automática de temporários) e Recuperação do Sistema (Restaurar o PC mantendo ou removendo arquivos, Inicialização Avançada) estão corretos.
- **Lacunas**:
  1. No módulo de Recuperação, falta detalhar a diferença entre **Ponto de Restauração do Sistema** (que reverte o registro e os arquivos de programas para uma data anterior, mas **NÃO AFETA nem apaga arquivos pessoais** do usuário, como documentos `.docx` e fotos) e a opção \"Restaurar o PC\" (que reinstala o sistema operacional do zero). As bancas trocam frequentemente esses conceitos para induzir o candidato ao erro.
  2. A extensão (2.638 palavras) ficou abaixo da referência usual do material-base original (5.900 palavras).
- **Didática**: O tratamento do Sensor de Armazenamento (*Storage Sense*) como o faxineiro automático do Windows é muito claro.
- **Como eu explicaria**:
  - Explicaria o Ponto de Restauração como uma \"Máquina do Tempo dos Softwares\": \"Se você instalou um driver de impressora que corrompeu o sistema e a tela ficou piscando, o Ponto de Restauração volta o relógio do Windows para anteontem. Os programas instalados ontem somem, mas o Boletim de Ocorrência e a planilha que você salvou hoje continuam 100% intactos na pasta Documentos! Ponto de Restauração NUNCA apaga dados pessoais!\".
  - O **Sensor de Armazenamento**: monitora silenciosamente o disco rígido; quando o espaço livre fica baixo, ele esvazia a lixeira e apaga sozinho arquivos temporários antigos da pasta `Downloads` sem incomodar o operador.
  - Referências: Microsoft Support (Opções de recuperação no Windows; Gerenciar o espaço em disco com o Sensor de Armazenamento).
- **Forma**: Boa estruturação.
- **Fixação**: 3 questões (`tec_2421106`, `mentoria_mcn_informatica_123_ea4a09`, `mentoria_mcn_informatica_124_03c9d7`).
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar distinção técnica de Ponto de Restauração vs Restaurar o PC).

### Windows 11: Configurações de dispositivos, rede, personalização e aplicativos — `informatica/windows-configuracoes-dispositivos-personalizacao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A configuração de Dispositivos Bluetooth e impressoras, Rede e Internet (status da conexão, Wi-Fi, Ethernet, VPN, Hotspot móvel, Servidor Proxy e configuração de IP manual ou DHCP), Personalização (Temas, Cores claro/escuro, Tela de Bloqueio, Fontes e ajustes da Barra de Tarefas) e Aplicativos (Aplicativos Instalados, Aplicativos Padrão e Aplicativos de Inicialização) estão precisamente catalogados.
- **Lacunas**:
  1. Destacar o gerenciamento de **Aplicativos de Inicialização** (`Configurações > Aplicativos > Inicialização` ou aba Inicializar do Gerenciador de Tarefas): a medição do \"Impacto na Inicialização\" (Alto, Médio, Baixo ou Nenhum) e como desabilitar programas que iniciam junto com o Windows para acelerar a inicialização do computador.
  2. Extensão do texto (2.518 palavras) abaixo da referência do edital (5.560 palavras).
- **Didática**: A explicação da seleção de \"Aplicativos Padrão\" por tipo de extensão de arquivo (ex: vincular a extensão `.pdf` para abrir no Adobe Acrobat em vez do Microsoft Edge) é muito prática.
- **Como eu explicaria**:
  - Ensinaria a conexão e projeção de telas sem fio com os atalhos:
    * **`Win + K`**: Abre o menu de Conexão (*Cast*) para projetar tela via Wi-Fi (Miracast) para televisores e projetores de auditório;
    * **`Win + P`**: Abre as 4 opções de Projeção de Tela com fio: *Somente tela do computador*, *Duplicar*, *Estender* (cria uma grande área de trabalho contínua em duas telas) e *Segunda tela somente*.
  - Referências: Microsoft Support (Conectar um dispositivo Bluetooth; Modos de projeção no Windows).
- **Forma**: Muito boa.
- **Fixação**: 3 questões (`tec_2421107`, `mentoria_mcn_informatica_125_e33b66`, `mentoria_mcn_informatica_126_a8627b`).
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar atalhos `Win + K` e `Win + P` e gestão de inicialização).

### Windows 11: Configurações de contas, hora, acessibilidade, privacidade e atualização — `informatica/windows-configuracoes-contas-privacidade`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os módulos de Contas (Conta Local versus Conta Microsoft sincronizada na nuvem, opções de entrada com biometria facial e digital do **Windows Hello**, Chaves de Segurança físicas), Hora e Idioma (sincronização de relógio com servidor NTP), Acessibilidade (Narrador `Win + Ctrl + Enter`, Lupa `Win + +`, Alto Contraste `Alt + Shift Esquerdo + PrintScreen`), Privacidade e Segurança (permissões de aplicativos para câmera, microfone e localização) e o **Windows Update** (pausar atualizações por semanas, histórico de atualizações) estão corretos.
- **Lacunas**:
  1. Falta salientar o funcionamento do **Windows Hello**: o sistema não armazena a fotografia do rosto nem a imagem gráfica da impressão digital na máquina; ele gera uma representação matemática criptografada local associada às chaves assimétricas do chip TPM, garantindo privacidade e impedindo roubo da biometria em caso de invasão.
  2. Bateria com 3 questões para 2.086 palavras.
- **Didática**: A tabela das ferramentas de acessibilidade com seus atalhos universais é de alto valor para concursos.
- **Como eu explicaria**:
  - Ensinaria os atalhos mágicos de Acessibilidade:
    * **`Win + +`** (tecla mais): Ativa e amplia o zoom com a **Lupa**;
    * **`Win + -`** (tecla menos): Diminui o zoom da Lupa;
    * **`Win + Esc`**: Fecha a ferramenta Lupa;
    * **`Win + Ctrl + Enter`**: Ativa ou desativa o **Narrador** (leitor de tela por voz para pessoas com deficiência visual).
  - Diferença vital de conta: A **Conta Local** só existe dentro daquele computador físico específico (se formatar a máquina, o perfil desaparece); a **Conta Microsoft** (`@outlook.com`, `@hotmail.com`) é baseada em nuvem, sincronizando planos de fundo, configurações e pastas do OneDrive entre múltiplos aparelhos.
  - Referências: Microsoft Support (O que é o Windows Hello?; Recursos de acessibilidade no Windows 11).
- **Forma**: Boa estruturação.
- **Fixação**: 3 questões (`tec_2421108`, `mentoria_mcn_informatica_127_8690d5`, `mentoria_mcn_informatica_128_a19e5d`).
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar detalhes do Windows Hello e atalhos da Lupa).

### Windows 11: gerenciamento de arquivos e pastas — `informatica/windows-arquivos-pastas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As regras de nomenclatura de arquivos e diretórios, os 9 caracteres estritamente proibidos no Windows (`\ / : * ? " < > |`), os nomes reservados de dispositivos herdados do DOS (`CON`, `PRN`, `AUX`, `NUL`, `COM1` a `COM9`, `LPT1` a `LPT9`), os atributos de arquivo (Somente Leitura, Oculto, Sistema e Arquivo Morto / *Archive*), os sistemas de arquivos suportados (**NTFS**, **FAT32** e **exFAT**) e as operações de manipulação (Copiar versus Mover entre a mesma unidade de disco e entre unidades de disco diferentes) estão com exatidão irrepreensível.
- **Lacunas**: Nenhuma lacuna. A regra clássica de arrasto com o botão esquerdo do mouse entre a mesma partição (move o arquivo) versus partições ou discos diferentes (copia o arquivo) está primorosamente explicada.
- **Didática**: O quadro mnemônico para decorar os 9 caracteres proibidos de arquivos no Windows é um dos pontos altos de toda a disciplina.
- **Como eu explicaria**:
  - Ensinaria os 9 caracteres proibidos com o "Mnemônico do Boneco Palito":
    * O boneco tem olhos de espanto (`:`);
    * O boneco tem boca com cigarro apagado (`*`);
    * O boneco tem aspas na cabeça (`"`);
    * O boneco tem braços abertos (`<` e `>`);
    * O boneco tem tronco vertical (`|`);
    * O boneco tem pernas abertas (`/` e `\`);
    * O boneco tem uma interrogação na mão (`?`).
    * *Regra de Ouro*: Se você desenhar o boneco palito, você lembra de todos os 9 caracteres que o Windows proíbe terminantemente em nomes de arquivos e pastas!
  - Tabela definitiva dos Sistemas de Arquivos:
    * **NTFS**: O padrão nativo do Windows. Suporta arquivos gigantescos (terabytes), tem diário de transações (*Journaling*), compressão nativa, criptografia de pastas (EFS), cotas de disco e permissões detalhadas de segurança por usuário;
    * **FAT32**: Legado, amplamente compatível com rádios, TVs e videogames, mas possui um limite de ferro intransponível: **nenhum arquivo individual pode ser maior do que 4 GB**;
    * **exFAT**: A evolução moderna do FAT para pendrives e cartões de memória de grande capacidade (> 32 GB), que remove o limite de 4 GB do FAT32 sem a sobrecarga das permissões corporativas do NTFS.
  - Referências: Microsoft Learn (Visão geral do sistema de arquivos NTFS; Limites e convenções de nomenclatura de arquivos).
- **Forma**: Muito boa, rica em tabelas.
- **Fixação**: 4 questões (`tec_2421109`, `mentoria_mcn_informatica_129_0ca90a`, `mentoria_mcn_informatica_130_a9657b`, `tec_3612746`). Gabaritos e justificativas analíticas sólidas.
- **Sugestão de ação**: MANTER.

### Prompt de Comando no Windows 11 — `informatica/windows-prompt-comando`
- Nota: 3 · Prioridade: ALTA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os comandos clássicos do Prompt de Comando (`cmd.exe`): navegação de pastas (`dir`, `cd`, `md`/`mkdir`, `rd`/`rmdir`), manipulação de arquivos (`copy`, `move`, `del`, `ren`, `type`), comandos de rede e diagnóstico (`ipconfig`, `ping`, `tracert`, `netstat`, `nslookup`, `getmac`, `pathping`) e o utilitário de reparo de sistema `sfc /scannow` estão corretos.
- **Lacunas**:
  1. A subseção \"Redirecionamento e encadeamento\" (`>`, `>>`, `|`, `&`) tem menos de 100 palavras e gerou aviso formal de validação. Precisa ser expandida demonstrando o operador de sobrescrita `>` versus o operador de anexação `>>` (ex: `dir > lista.txt` substitui o arquivo, enquanto `ipconfig >> lista.txt` adiciona ao final sem apagar).
  2. A subseção \"Atalhos de Executar (`Win + R`)\" também possui menos de 100 palavras e gerou aviso formal. Deve ser expandida detalhando os comandos mais cobrados: `calc` (Calculadora), `notepad` (Bloco de Notas), `regedit` (Editor do Registro), `msconfig` (Configuração do Sistema), `dxdiag` (Diagnóstico do DirectX), `taskmgr` (Gerenciador de Tarefas) e `perfmon` (Monitor de Desempenho).
  3. Faltam comandos essenciais de disco: `chkdsk` (Check Disk para correção de setores defeituosos no sistema de arquivos) e `diskpart` (gerenciador de partições em linha de comando).
  4. Três questões da fixação geraram aviso por não constarem na lista original de exportação da seção.
- **Didática**: A explicação do comando `tracert` (que mapeia todos os saltos de roteadores intermediários até o destino medindo o tempo de latência em milissegundos) é muito boa.
- **Como eu explicaria**:
  - Ensinaria os comandos de rede pelo "Roteiro do Socorrista de TI da PM":
    * Passo 1: *\"Qual é o meu IP e gateway?\"* -> Digite **`ipconfig`** (ou `ipconfig /all` para ver MAC Address e servidores DNS).
    * Passo 2: *\"O servidor da corporação está vivo e me responde?\"* -> Digite **`ping 10.0.0.1`** (envia 4 pacotes de eco ICMP e mede o tempo de resposta).
    * Passo 3: *\"Em qual roteador do caminho a conexão caiu?\"* -> Digite **`tracert 10.0.0.1`** (rastreia salto por salto).
    * Passo 4: *\"Quem está conectado nas portas do meu computador agora?\"* -> Digite **`netstat -an`** (lista todas as conexões ativas e portas abertas).
    * Passo 5: *\"Qual é o endereço MAC físico da minha placa de rede?\"* -> Digite **`getmac`**.
  - Operadores de redirecionamento:
    * `>` (Um sinal maior): Cria o arquivo novo ou **destrói e sobrescreve** o arquivo existente;
    * `>>` (Dois sinais maiores): **Anexa** a saída no final do arquivo sem apagar nada;
    * `|` (Pipe vertical): Conecta a saída do primeiro comando diretamente na entrada do segundo (ex: `dir | more`).
  - Referências: Microsoft Learn (Referência de comandos do Windows CMD); Tanenbaum.
- **Forma**: Necessita expandir as duas subseções com menos de 100 palavras e sanear avisos de fixação.
- **Fixação**: 3 questões (`tec_3259684`, `tec_509897`, `tec_2619609`). Sanar avisos de exportação.
- **Sugestão de ação**: AJUSTES PONTUAIS (expandir subseções curtas com operadores de redirecionamento, comandos `chkdsk`/`diskpart` e lista do `Win + R`).

### Windows 11: ferramentas do sistema — `informatica/windows-ferramentas-sistema`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As ferramentas administrativas do sistema:
  1. **Gerenciador de Tarefas** (`taskmgr` — atalhos `Ctrl + Shift + Esc`, `Ctrl + Alt + Del` e botão direito no Iniciar): abas Processos, Desempenho com gráficos de CPU/RAM/Disco/Rede, Histórico de Aplicativos, Inicialização de Aplicativos, Usuários, Detalhes e Serviços;
  2. **Editor do Registro** (`regedit.exe`): as 5 chaves-mestras raiz (`HKEY_CLASSES_ROOT`, `HKEY_CURRENT_USER`, `HKEY_LOCAL_MACHINE`, `HKEY_USERS`, `HKEY_CURRENT_CONFIG`);
  3. **Visualizador de Eventos** (`eventvwr.msc`): logs de Aplicativos, Segurança (auditoria de logon/logoff), Sistema e Instalação;
  4. **Configuração do Sistema** (`msconfig.exe`): inicialização normal, de diagnóstico e seletiva com opções de Inicialização Segura;
  5. **Desfragmentador e Otimizador de Unidades**: otimização de SSDs com comando TRIM versus desfragmentação tradicional em discos rígidos mecânicos.
- **Lacunas**: Nenhuma. Destaque para o esclarecimento de que SSDs **NÃO devem ser desfragmentados** como discos rígidos mecânicos (a desfragmentação tradicional consome ciclos desnecessários de escrita na memória Flash sem ganho de velocidade de busca); em vez disso, o Windows 11 aplica o comando **TRIM** para informar à controladora os blocos de memória liberados.
- **Didática**: O catálogo de atalhos e os avisos sobre o risco de edição indevida no Registro do Windows (`regedit`) são modelares.
- **Como eu explicaria**:
  - Ensinaria o Gerenciador de Tarefas com o atalho direto de uma mão só:
    * `Ctrl + Alt + Del`: Abre uma tela azul de segurança em tela cheia com opções (Bloquear, Trocar de usuário, Sair, Gerenciador de Tarefas).
    * **`Ctrl + Shift + Esc`**: O atalho direto dos profissionais! Abre a janela do Gerenciador de Tarefas imediatamente na tela sem passar por menus intermediários.
  - Para as 5 chaves do Registro (`regedit`):
    * `HKEY_LOCAL_MACHINE` (HKLM): Configurações globais de hardware e softwares instalados válidas para TODO o computador (para todos os usuários da máquina);
    * `HKEY_CURRENT_USER` (HKCU): Configurações personalizadas exclusivas do usuário que está logado no momento (seu papel de parede, seus sons, seus atalhos).
  - Referências: Microsoft Learn (Visão geral do Gerenciador de Tarefas do Windows; Referência técnica do Registro do Windows).
- **Forma**: Muito boa.
- **Fixação**: 3 questões (`tec_2421110`, `mentoria_mcn_informatica_131_8f17a9`, `mentoria_mcn_informatica_132_3126be`). Gabaritos e justificativas analíticas sólidas.
- **Sugestão de ação**: MANTER.

### Windows 11: aplicativos utilitários, OneDrive e Edge — `informatica/windows-utilitarios`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. Os utilitários nativos integrados ao Windows 11: Bloco de Notas (com abas de texto e salvamento automático de sessão), Paint (com suporte a camadas, transparência PNG e remoção automática de fundo por IA), Ferramenta de Captura (`Win + Shift + S` com gravação de vídeo de tela e extração de texto OCR), Calculadora (modos Padrão, Científica, Programador e Conversor), Microsoft Edge (motor Chromium com Coleções, Leitor Imersivo e abas verticais) e o cliente OneDrive integrado estão corretos.
- **Lacunas**:
  1. A Ferramenta de Captura (`Win + Shift + S`) precisa de maior ênfase visual nos seus 4 modos de captura: Recorte Retangular, Recorte de Forma Livre, Recorte de Janela ativa e Captura de Tela Inteira.
  2. O validador apontou cobertura de fonte em 0.56 (esperado $\ge 0.60$), com termos omitidos da apostila original (Clipchamp, acessório, simplicidade, puro). É recomendável enriquecer com a menção ao **Clipchamp** (editor nativo de vídeo integrado ao Windows 11).
- **Didática**: A apresentação do recurso \"Ações de Texto / OCR\" dentro da Ferramenta de Captura (que permite copiar texto diretamente de uma imagem ou foto estática) é um grande diferencial para candidatos modernos.
- **Como eu explicaria**:
  - Ensinaria o atalho **`Win + Shift + S` (Ferramenta de Captura)**: \"Esqueça a tecla PrintScreen antiga que copiava toda a tela para a área de transferência. O comando supremo do Windows moderno é **`Win + Shift + S`**: a tela escurece suavemente e surge uma barra no topo com 4 opções para você recortar com o mouse exatamente o trecho da tela que deseja, indo direto para a área de transferência com notificação para você riscar ou salvar\".
  - Para o **Histórico da Área de Transferência (`Win + V`)**: \"Se você apertar `Ctrl + V`, cola apenas o último item copiado. Se apertar **`Win + V`**, o Windows abre um menu flutuante com a lista dos últimos 25 textos e imagens copiados, permitindo colar qualquer um deles ou fixar com um alfinete itens frequentes!\".
  - Referências: Microsoft Support (Usar a Ferramenta de Captura; Recursos do Microsoft Edge no Windows 11).
- **Forma**: Enriquecer com menção ao editor de vídeos nativo Clipchamp.
- **Fixação**: 3 questões (`tec_2421111`, `mentoria_mcn_informatica_133_ec47ae`, `mentoria_mcn_informatica_134_b9890f`).
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar detalhamento de modos do `Win + Shift + S`, `Win + V` e menção ao Clipchamp).

### Windows 11: usuários, segurança, backup e recursos avançados — `informatica/windows-administracao-seguranca`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. O gerenciamento de contas de usuário (Administrador versus Usuário Padrão), o Controle de Conta de Usuário (**UAC** — *User Account Control* com suas 4 configurações de notificação e escurecimento seguro da tela / *Secure Desktop*), a suíte **Segurança do Windows** (Proteção contra vírus e ameaças com Microsoft Defender Antivirus, Proteção de contas, Firewall e proteção de rede, Controle de aplicativos e navegador com SmartScreen, Segurança do dispositivo com Isolamento de Núcleo / *Core Isolation* e Integridade da Memória), a criptografia de unidade de disco **BitLocker** (com chaves vinculadas ao TPM) e os recursos de virtualização e subsistemas (Hyper-V, Sandbox do Windows e WSL — Windows Subsystem for Linux) estão perfeitos.
- **Lacunas**: Nenhuma lacuna expressiva. A seção aborda com total precisão o recurso **Área Restrita do Windows (Windows Sandbox)**: um ambiente virtual descartável e isolado para testar arquivos executáveis suspeitos sem nenhum risco de infectar a máquina real (ao fechar o Sandbox, absolutamente todo o ambiente é apagado permanentemente da memória).
- **Didática**: A analogia do UAC com o fiscal de obras que pede autorização com crachá antes de quebrar qualquer parede do sistema operacional é didaticamente impecável.
- **Como eu explicaria**:
  - Ensinaria o **BitLocker**: \"O BitLocker é a blindagem militar total do disco rígido. Se um criminoso furtar o computador ou notebook da corporação, retirar o SSD físico de dentro da carcaça e plugar em outro computador para tentar ler os relatórios de inteligência, ele não consegue enxergar absolutamente nada! Os dados estão cifrados em nível de bloco via algoritmo AES (128 ou 256 bits). Sem a senha de recuperação de 48 dígitos ou a autorização do chip TPM da máquina de origem, o disco vira uma montanha de bytes incompreensíveis!\".
  - Para o **Controle de Conta de Usuário (UAC)**: Explicar por que a tela fica escura quando a caixa do UAC salta na tela: chama-se *Área de Trabalho Segura* (*Secure Desktop*), um modo isolado onde nenhum software malicioso consegue forjar cliques com o mouse para aprovar a instalação sem o usuário ver.
  - Referências: Microsoft Learn (Visão geral do BitLocker; Controle de Conta de Usuário; Windows Sandbox).
- **Forma**: Muito boa, estrutura em tópicos fluida.
- **Fixação**: 3 questões (`tec_2421112`, `mentoria_mcn_informatica_135_36e08f`, `tec_733501`). Análises de gabarito detalhadas e corretas.
- **Sugestão de ação**: MANTER.

---

## Hardware (informatica/hardware)

### Hardware: conceitos, arquitetura e conversão de bases — `informatica/hardware-conceitos-bases`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MÉDIA (nota 35)
- **Erros de conteúdo**: Nenhum. A divisão conceitual de um computador baseada na Arquitetura de Von Neumann (Unidade Central de Processamento — CPU com ULA, UC e Registradores; Memória Principal e Dispositivos de Entrada e Saída), o ciclo de instrução (Busca, Decodificação e Execução — *Fetch, Decode, Execute*), os barramentos de dados, endereços e controle, e o algoritmo de conversão entre sistemas de numeração posicional (Binário base 2, Octal base 8, Decimal base 10 e Hexadecimal base 16) estão matematicamente e logicamente corretos.
- **Lacunas**:
  1. A conversão de bases por divisões sucessivas (Decimal para Binário) e o método das potências de 2 estão claros, mas falta ensinar o atalho mestre de agrupamento em blocos de bits:
     * Para converter Binário em **Octal**: agrupa-se os bits de 3 em 3 da direita para a esquerda ($2^3 = 8$);
     * Para converter Binário em **Hexadecimal**: agrupa-se os bits de 4 em 4 da direita para a esquerda ($2^4 = 16$). Essa técnica economiza até 5 minutos por questão de cálculo em provas militares.
  2. O validador apontou aviso de cobertura da fonte (0.54, faltaram termos da apostila original).
- **Didática**: A tabela das 16 combinações hexadecimais (de `0` a `9` e de `A=10` até `F=15`) acompanhada de seus quartetos binários (`0000` até `1111`) é essencial para rápida consulta.
- **Como eu explicaria**:
  - Ensinaria o "Atalho dos Blocos de 4 Bits (Hexadecimal)":
    * Em vez de fazer 15 divisões sucessivas para converter o número binário `11010110` em hexadecimal, separe em dois blocos de 4 bits: `1101` e `0110`.
    * Use os pesos fixos $8 - 4 - 2 - 1$:
      - Primeiro bloco `1101`: $8 + 4 + 0 + 1 = 13 \rightarrow$ Letra **D**.
      - Segundo bloco `0110`: $0 + 4 + 2 + 0 = 6 \rightarrow$ Número **6**.
      - Resultado imediato: `D6` em hexadecimal! Resolvido de cabeça em 10 segundos!
  - Para a Arquitetura de Von Neumann: destacar a característica fundamental de que **dados e programas (instruções) compartilham o mesmo espaço físico na memória principal**, trafegando pelos mesmos barramentos (o que gera o clássico gargalo de Von Neumann).
  - Referências: Tanenbaum, A. S.; Austin, T. *Organização Estruturada de Computadores* (6ª ed., Cap. 2: Sistemas de Computadores); Patterson, D. A.; Hennessy, J. L. *Organização e Projeto de Computadores*.
- **Forma**: Muito boa.
- **Fixação**: 4 questões (`tec_2421060`, `mentoria_mcn_informatica_136_3fb182`, `tec_3627901`, `mentoria_mcn_informatica_137_6615b3`).
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar atalhos de agrupamento de 3 e 4 bits para Octal e Hexadecimal).

### Unidades de medida da informação — `informatica/unidades-medida-informacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A distinção conceitual rigorosa entre **Bit** (menor unidade de informação, dígito binário `0` ou `1`, grafado com **b** minúsculo) e **Byte** (conjunto de 8 bits capaz de representar um caractere de texto, grafado com **B** maiúsculo), as taxas de transmissão de rede em bits por segundo (bps, Kbps, Mbps, Gbps) versus armazenamento em bytes (KB, MB, GB, TB, PB), o padrão decimal SI ($10^3 = 1.000$) e o padrão binário normativo da IEC 60027-2 ($2^{10} = 1.024$ — KiB, MiB, GiB, TiB) estão impecáveis.
- **Lacunas**: Nenhuma lacuna. A seção traz o cálculo exato desmistificando o motivo pelo qual um disco rígido ou SSD de 1 TB anunciado na caixa aparece no Windows com apenas aproximadamente 931 GB.
- **Didática**: A analogia da torneira e do balde para diferenciar taxa de velocidade de conexão em Mbps de velocidade real de download em MB/s é pedagógica de primeira grandeza.
- **Como eu explicaria**:
  - Ensinaria o "Cálculo da Velocidade Real da Internet (Divida por 8!)": \"Você contratou uma internet de fibra de 200 Megas (`200 Mbps` — megabits por segundo). Quando você clica para baixar um arquivo grande, a janela do navegador mostra a velocidade de download em Megabytes por segundo (`MB/s`). Como $1\text{ Byte} = 8\text{ bits}$, para descobrir a velocidade real de download, basta pegar a velocidade contratada e **DIVIDIR POR 8**! $200 / 8 = 25\text{ MB/s}$ de download real! Não há nada de errado com sua operadora, trata-se de unidades matemáticas diferentes!\".
  - O \"Mito do HD de 1 TB que perde espaço no Windows\":
    * A fábrica do disco rígido calcula em base decimal do SI: $1\text{ TB} = 1.000.000.000.000\text{ bytes}$ ($10^{12}$).
    * O Windows calcula em base binária ($2^{10} = 1.024$ bytes): divide o valor por $1024 \times 1024 \times 1024$.
    * Conta exata: $\frac{1.000.000.000.000}{1.073.741.824} \approx 931,32\text{ GB}$! Nenhum byte foi roubado nem perdido: a fábrica contou de mil em mil, e o Windows contou de 1024 em 1024!
  - Referências: Padrão IEC 60027-2 (*Letter symbols to be used in electrical technology*); NIST Reference on Constants, Units, and Uncertainty; Tanenbaum.
- **Forma**: Clareza técnica excelente.
- **Fixação**: 5 questões (`tec_3915377`, `tec_2421061`, `mentoria_mcn_informatica_138_0f295b`, `mentoria_mcn_informatica_139_0d4402`, `tec_3612747`). Comentários analíticos completos.
- **Sugestão de ação**: MANTER.

### Periféricos e dispositivos de entrada e saída — `informatica/perifericos-entrada-saida`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A classificação dos periféricos em Dispositivos de Entrada (Teclado, Mouse óptico/laser, Scanner de mesa, Câmera/Webcam, Microfone, Leitor de código de barras, Leitor biométrico de impressão digital), Dispositivos de Saída (Monitores de vídeo LCD/LED/OLED, Impressoras jato de tinta, laser, matriciais e térmicas, Plotters, Caixas de som e fones de ouvido, Projetores multimídia) e Dispositivos Híbridos de Entrada e Saída (Telas sensíveis ao toque / *Touchscreen*, Impressoras Multifuncionais que unem scanner e impressão, Óculos de realidade virtual/VR, Fones headset com microfone integrado, Placas de rede e modems) está impecável.
- **Lacunas**: Nenhuma lacuna expressiva. A seção trata das tecnologias de impressão em detalhes (laser com pó de toner fundido por calor versus jato de tinta líquida e impressoras térmicas de cupom fiscal).
- **Didática**: A tabela das 3 colunas (Entrada / Saída / Misto) é o guia supremo para aniquilar as questões de classificação funcional de periféricos.
- **Como eu explicaria**:
  - Ensinaria o teste da "Porta do Computador":
    * Pergunte a si mesmo: *\"A informação está ENTRANDO do mundo externo para o cérebro da máquina (Entrada)?\"* Sim: o teclado digita letras, o microfone captura sua voz, o scanner tira foto do documento.
    * Pergunte a si mesmo: *\"A informação está SAINDO do cérebro da máquina para os olhos ou ouvidos do ser humano (Saída)?\"* Sim: a tela exibe imagens, as caixas de som tocam áudio, a impressora cospe o papel.
    * Pergunte a si mesmo: *\"O mesmo aparelho faz os dois sentidos de tráfego de dados (Entrada e Saída)?\"* Sim: a tela do smartphone (*touchscreen*) exibe o vídeo (saída) e ao mesmo tempo recebe o toque do seu dedo (entrada); a impressora multifuncional escaneia o ofício (entrada) e imprime na folha (saída).
  - Referências: Tanenbaum, A. S. *Organização Estruturada de Computadores*; Capron, H. L.; Johnson, J. A. *Introdução à Informática*.
- **Forma**: Muito boa. Texto denso e detalhado (4.813 palavras).
- **Fixação**: Bateria com 7 questões de alto nível (`tec_2421062`, `tec_2421063`, `tec_2421064`, `tec_2421065`, `mentoria_mcn_informatica_140_a8a815`, `mentoria_mcn_informatica_141_cbeff8`, `tec_3612748`).
- **Sugestão de ação**: MANTER.

### Instalação e configuração de periféricos — `informatica/perifericos-instalacao`
- Nota: 3 · Prioridade: ALTA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum no texto teórico. Os conceitos de driver de dispositivo (controlador de software que atua como tradutor entre o sistema operacional e o hardware físico), a tecnologia **Plug and Play** (detecção automática e configuração de recursos IRQ, DMA e portas de E/S sem intervenção manual do usuário), a assinatura digital de drivers (WHQL — *Windows Hardware Quality Labs*), o uso do **Gerenciador de Dispositivos** (`devmgmt.msc`) para Atualizar Driver, Desabilitar Dispositivo e o recurso salvador de **Reverter Driver** (*Roll Back Driver*), e os barramentos de conexão rápida (USB tipos A e C, HDMI, DisplayPort, Bluetooth) estão corretos.
- **Lacunas**:
  1. **PROBLEMA GRAVE NA BATERIA DE FIXAÇÃO**: O validador apontou que a seção possui **0 questões** na chave oficial `"questoes": []`. Ao auditar o arquivo `perifericos-instalacao.fixacao.json`, descobriu-se que o autor redigiu 3 questões inéditas excelentes, de alto gabarito e com comentários perfeitos, porém as inseriu na chave `"ineditas": [...]` e esqueceu de promovê-las para o vetor oficial `"questoes": [...]`!
  2. A extensão do texto (1.623 palavras) é suficiente, mas pode ser enriquecida com a explicação do Barramento USB (padrões de velocidade USB 2.0 a 480 Mbps, USB 3.0/3.1/3.2 até 5, 10 e 20 Gbps, e portas USB-C com protocolo Thunderbolt e fornecimento de energia *Power Delivery*).
- **Didática**: A analogia do Driver como o "Intérprete Diplomata" entre dois países que não falam a mesma língua é excelente.
- **Como eu explicaria**:
  - Explicaria o Driver de Dispositivo como o "Manual de Tradução do Hardware": \"O Windows é um general de exército que fala português. A placa de vídeo é um tanque de guerra blindado importado que só entende russo. O **Driver** é o intérprete militar juramentado que fica no meio: quando o Windows dá a ordem 'Exiba este gráfico em 4K', o Driver traduz a ordem imediatamente para os sinais elétricos e instruções binárias que o chip do fabricante compreende. Se você atualizar o driver e a tela começar a falhar, você não precisa formatar a máquina: abra o Gerenciador de Dispositivos, vá nas Propriedades da placa e clique em **Reverter Driver** (ele demite o intérprete novo e chama de volta o intérprete antigo que funcionava perfeitamente!)\".
  - Tecnologia **Plug and Play (PnP)**: \"Ligar e Usar\". O usuário conecta o cabo USB do mouse ou teclado e o Windows detecta a voltagem no conector, identifica a assinatura de hardware do periférico (Vendor ID e Product ID), carrega o driver embutido e deixa o mouse pronto para uso em 2 segundos sem pedir disco de instalação nem reiniciar o computador.
  - Referências: Microsoft Learn (Visão geral de drivers de dispositivo do Windows; Usando o Gerenciador de Dispositivos); USB Implementers Forum (USB-IF).
- **Forma**: Correção urgente da fixação no arquivo JSON.
- **Fixação**: O arquivo contém 3 questões inéditas completas salvas em `"ineditas": []` que precisam ser migradas para `"questoes": []` para sanar a inconsistência no validador.
- **Sugestão de ação**: AJUSTES PONTUAIS (migrar as 3 questões inéditas para a chave oficial de questões na fixação e detalhar barramentos USB-C e Thunderbolt).

### Placa-mãe, BIOS, chipset e barramentos — `informatica/placa-mae-bios-barramentos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A arquitetura física da Placa-Mãe (*Motherboard* com soquete do processador, slots de memória RAM, slots de expansão PCIe), o Chipset (Ponte Norte tradicional para controle de barramentos de altíssima velocidade e Ponte Sul / PCH para periféricos e armazenamento SATA/USB), o firmware **BIOS** versus o moderno **UEFI** (com suporte a discos particionados em GPT maiores que 2 TB, interface gráfica com mouse e *Secure Boot*), o teste automático de inicialização **POST** (*Power-On Self-Test* com códigos de bipes sonoros de alerta de erro de memória ou vídeo), a memória volátil CMOS alimentada por bateria de lítio tipo moeda CR2032, e a hierarquia dos barramentos (PCI Express x1 a x16, SATA III de 6 Gbps, barramento frontal / FSB e barramento ponto-a-ponto QPI/DMI) estão perfeitamente delineados.
- **Lacunas**: Nenhuma lacuna conceitual. A distinção clássica de particionamento MBR (limite de 2 TB de partição e no máximo 4 partições primárias) versus GPT (tabelas de partição GUID com partições quase ilimitadas em zettabytes, exigida pelo UEFI) está precisamente pontuada.
- **Didática**: A analogia da placa-mãe como o sistema circulatório e esqueleto de um ser vivo, e do POST como o checklist pré-voo de um piloto de helicóptero é extraordinária.
- **Como eu explicaria**:
  - Ensinaria a Inicialização do Computador pelo "Checklist Pré-Voo do POST":
    * Ao ligar o botão Power, a CPU acorda sem nada na cabeça. Ela busca a primeira instrução gravada no chip de memória não volátil (Flash ROM) do **BIOS/UEFI**.
    * A primeira missão é o **POST** (*Power-On Self-Test*): É o piloto de helicóptero fazendo o checklist na cabine antes de decolar: confere se a placa-mãe tem energia, testa a memória RAM, testa a placa de vídeo e confere o teclado. Se faltar a memória RAM, a máquina não tem como exibir imagem na tela; por isso, a placa-mãe aciona um pequeno alto-falante interno (*Buzzer*) e emite uma sequência de bipes estridentes de alerta para avisar o técnico onde está o defeito!
    * Se o POST der OK, o BIOS/UEFI executa o processo de **Boot** (carrega o setor de inicialização do SSD para a memória RAM e entrega o comando para o Windows 11).
  - A pilha moeda **CR2032 do CMOS**: \"O chip do BIOS é gravado em Flash ROM (não se apaga ao desligar a tomada). O que precisa da bateria de relógio CR2032 é a memória CMOS, que guarda as configurações voláteis alteráveis pelo usuário e mantém o relógio de tempo real (RTC) da placa-mãe rodando enquanto o computador está fora da tomada. Se a bateria esgotar, o computador não queima: apenas o relógio atrasa para o ano 2000 toda vez que desliga!\".
  - Referências: UEFI Forum (Unified Extensible Firmware Interface Specification); Tanenbaum, A. S. *Organização Estruturada de Computadores*; Vasconcelos, L. *Hardware na Prática*.
- **Forma**: Muito boa, ilustrada com diagramas textuais e tabelas.
- **Fixação**: 5 questões (`tec_2421066`, `tec_2421067`, `tec_2421068`, `tec_736483`, `mentoria_mcn_informatica_142_ff2e5e`).
- **Sugestão de ação**: MANTER.

### Processador (CPU) — `informatica/processador`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A estrutura interna da Unidade Central de Processamento:
  1. **ULA** (Unidade Lógica e Aritmética — executa somas, subtrações e comparações booleanas E, OU, NÃO);
  2. **UC** (Unidade de Controle — o cérebro que busca, decodifica as instruções da memória e gerencia todos os sinais de controle dos barramentos);
  3. **Registradores** (memórias ultrarrápidas internas no topo da pirâmide hierárquica, incluindo o Contador de Programa / *PC* e o Registrador de Instrução / *IR*);
  4. Frequência de Clock (ciclos de processamento por segundo em GHz);
  5. Processadores Multi-core (múltiplos núcleos físicos de processamento no mesmo silício);
  6. Multithreading simultâneo (tecnologia *Hyper-Threading* da Intel / SMT da AMD que cria núcleos lógicos virtuais);
  7. Filosofias de conjunto de instruções: **CISC** (*Complex Instruction Set Computer*, instruções complexas de tamanho variável, adotada em processadores x86 de notebooks e PCs) versus **RISC** (*Reduced Instruction Set Computer*, conjunto simplificado de instruções de tamanho fixo executadas em um único ciclo de clock com alta eficiência energética, adotada em processadores ARM de celulares, tablets e chips Apple Silicon).
- **Lacunas**: Nenhuma lacuna técnica. Todos os pontos fundamentais de editais estão exaustivamente abordados.
- **Didática**: A analogia da ULA como o operário de cálculo braçal e da UC como o engenheiro chefe de obras que apenas coordena e dá ordens é perfeita.
- **Como eu explicaria**:
  - Explicaria a diferença entre Núcleo Físico e Thread Lógico: \"Imagine uma cozinha de restaurante com cozinheiros humanos (Núcleos Físicos). Se você tem um processador Quad-Core (4 núcleos), você tem 4 cozinheiros de verdade cortando carne e fritando batata ao mesmo tempo. A tecnologia *Hyper-Threading* (SMT) é como se cada cozinheiro tivesse duas mãos extremamente hábeis e trabalhasse com duas tábuas de corte simultâneas (Threads Lógicas): enquanto uma mão espera o bife assar no forno, a outra já vai descascando a cebola. Para o Windows 11, o processador de 4 núcleos com Hyper-Threading se apresenta como tendo **8 processadores lógicos** trabalhando em paralelo!\".
  - CISC versus RISC:
    * **CISC** (Intel e AMD x86-64): Uma instrução faz coisas complexas de uma só vez (como um canivete suíço pesado com 50 ferramentas acopladas). Alto poder de fogo, consome mais energia e dissipa mais calor em gabinetes de computador.
    * **RISC** (ARM e Apple série M): Instruções atômicas ultrarrápidas de um ciclo só (como bisturis cirúrgicos afiadíssimos). Consome pouquíssima energia e bateria, permitindo celulares finos que não esquentam e não precisam de ventoinha barulhenta!
  - Referências: Patterson, D. A.; Hennessy, J. L. *Organização e Projeto de Computadores: A Interface Hardware/Software*; Tanenbaum, A. S.
- **Forma**: Excelente, linguagem técnica impecável.
- **Fixação**: 5 questões (`tec_2421069`, `tec_2421070`, `tec_2421072`, `tec_2191314`, `mentoria_mcn_informatica_143_6a9b40`). Resoluções analíticas completas.
- **Sugestão de ação**: MANTER.

### Memória principal: RAM, cache e ROM — `informatica/memorias`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. A Pirâmide Hierárquica de Memórias (Registradores $\rightarrow$ Cache L1, L2 e L3 $\rightarrow$ Memória Principal RAM $\rightarrow$ Memória Secundária em disco/SSD), a caracterização da **Memória RAM** (Random Access Memory, volátil, leitura e escrita aleatória, subdividida em DRAM dinâmica de baixo custo que exige circuito de *refresh* periódico e SRAM estática de alta velocidade sem refresh usada nas caches), os níveis de memória Cache (L1 interna privativa por núcleo com dados e instruções separados, L2 privativa e L3 compartilhada), a **Memória ROM** (Read Only Memory, não volátil, com suas evoluções PROM, EPROM apagável por luz ultravioleta, EEPROM apagável eletricamente e memória Flash), e o mecanismo de **Memória Virtual** (técnica gerenciada pela MMU do processador e pelo sistema operacional que utiliza arquivos de paginação no disco rígido/SSD — como o `pagefile.sys` no Windows — para estender o espaço de endereçamento da RAM) estão rigorosamente conceituados.
- **Lacunas**: Nenhuma lacuna. Destaque para o tratamento do fenômeno de *Thrashing* (hiperpaginação, quando a memória RAM se esgota e o sistema operacional passa 99% do tempo transferindo páginas de memória de um lado para o outro no disco rígido, congelando o computador).
- **Didática**: A Pirâmide de Memórias estruturada pela tríade fundamental (Velocidade de acesso versus Custo por bit versus Capacidade de armazenamento) é um modelo de exposição pedagógica.
- **Como eu explicaria**:
  - Ensinaria as memórias com a "Metáfora da Mesa de Estudos do Estudante":
    * Os **Registradores**: São a sua mão segurando a caneta (imediatamente acessível, velocidade de reflexo humano, mas só cabe uma palavra por vez).
    * A **Memória Cache**: É o caderno aberto bem na sua frente na mesa (você bate o olho em meio segundo e lê a fórmula mais importante que acabou de consultar).
    * A **Memória RAM**: É a mesa de estudos inteira: ali você espalha os livros abertos e apostilas da matéria que está estudando agora. Ela é rápida e ampla. Mas quando você vai dormir e apaga a luz do quarto (desliga a energia do computador), um faxineiro passa e joga absolutamente tudo o que estava em cima da mesa no lixo (**Volatilidade da RAM**)!
    * A **Memória Secundária (SSD/HD)**: É a estante de livros de aço na parede: cabe milhares de enciclopédias e livros pesados. Quando a luz apaga, os livros continuam guardados em segurança na estante por décadas (**Não Volatilidade**). Mas se você quiser ler uma página, tem que levantar da cadeira, ir até a estante, abrir o livro e colocá-lo sobre a mesa (levar do SSD para a RAM).
  - Tabela definitiva:
    * DRAM (Dynamic RAM): Usada nos pentes de memória RAM do computador (precisa de refresh);
    * SRAM (Static RAM): Usada nos circuitos de Memória Cache L1/L2/L3 (muito mais rápida, mais cara e não precisa de refresh).
  - Referências: Tanenbaum, A. S. *Sistemas Operacionais Modernos* (Cap. 3: Gerenciamento de Memória); Patterson & Hennessy.
- **Forma**: Muito boa. Texto robusto de 4.329 palavras.
- **Fixação**: 5 questões (`tec_2421073`, `tec_2421074`, `tec_2421075`, `tec_2421076`, `mentoria_mcn_informatica_144_c51a02`). Todas com resolução comentada completa.
- **Sugestão de ação**: MANTER.

### Memória secundária e dispositivos de armazenamento — `informatica/armazenamento-secundario`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 84)
- **Erros de conteúdo**: Nenhum. As tecnologias de memória de armazenamento secundário não volátil:
  1. Armazenamento Magnético: Discos Rígidos mecânicos (HDDs com pratos de alumínio/vidro girando em 5.400 ou 7.200 RPM, cabeçotes eletromagnéticos flutuando sobre colchão de ar, trilhas concêntricas, setores físicos de 512 bytes ou 4 KB Advanced Format, cilindros e tempos de latência e busca / *seek time*; fitas magnéticas LTO para arquivamento frio de longo prazo);
  2. Armazenamento Eletrônico / Estado Sólido: Unidades de Estado Sólido (**SSDs** baseados em chips de memória Flash NAND, sem nenhuma peça mecânica móvel; tecnologias SLC, MLC, TLC e QLC; barramento SATA III com protocolo AHCI limitado a ~550 MB/s versus barramento PCI Express com protocolo moderno **NVMe** de altíssima largura de banda e baixíssima latência);
  3. Armazenamento Óptico: CDs (700 MB, laser infravermelho 780 nm), DVDs (4,7 GB simples / 8,5 GB dupla camada, laser vermelho 650 nm) e Blu-ray Discs (25 GB simples / 50 GB dupla camada, laser azul-violeta de 405 nm com feixe mais estreito permitindo maior densidade de gravação);
  4. Tecnologias de arranjo redundante de discos (**RAID**): RAID 0 (fracionamento/*striping* puro sem tolerância a falhas, dobra desempenho mas se um disco queima perde tudo), RAID 1 (espelhamento/*mirroring*, cópia idêntica entre dois discos, tolerância à perda de 1 disco) e RAID 5 (distribuição com paridade rotativa entre pelo menos 3 discos, tolerando a perda de 1 disco com excelente aproveitamento de espaço).
- **Lacunas**: Nenhuma lacuna conceitual. O confronto tecnológico entre HD e SSD e a matemática de capacidade do RAID estão amplamente contemplados.
- **Didática**: A tabela comparando as vantagens do SSD em relação ao disco rígido (resistência a quedas e choques mecânicos, silêncio absoluto, consumo elétrico reduzido e velocidades de leitura e escrita até 10 a 20 vezes superiores) é o padrão de prova de concurso.
- **Como eu explicaria**:
  - Ensinaria o **RAID** com o caso prático do servidor de dados do quartel:
    * **RAID 0** (*Striping / Divisão*): Dois discos de 1 TB viram 1 disco gigante de 2 TB. O computador divide o arquivo ao meio e grava metade no disco 1 e metade no disco 2 ao mesmo tempo (o dobro de velocidade!). **Risco**: Não tem segurança nenhuma! Se um disco pifar, o arquivo inteiro é corrompido. Zero de redundância!
    * **RAID 1** (*Mirroring / Espelhamento*): Dois discos de 1 TB viram apenas 1 TB útil de armazenamento. Tudo o que é gravado no disco 1 é clonado no disco 2 simultaneamente. Se um disco pegar fogo, o outro assume a operação instantaneamente sem parar a viatura!
    * **RAID 5** (*Paridade Distribuída*): Exige no mínimo 3 discos. Os dados são divididos entre os discos e blocos de paridade matemática XOR são calculados e espalhados entre eles. Se qualquer um dos discos quebrar, a matemática dos outros discos calcula e remonta os dados do disco perdido na hora! Capacidade útil: $(N - 1) \times \text{Capacidade}$. (Se usar 4 discos de 1 TB, o espaço disponível é de 3 TB).
  - Comparação dos discos ópticos pelo comprimento de onda da cor do laser:
    * CD = Laser Infravermelho (invisível, feixe largo $\rightarrow$ 700 MB);
    * DVD = Laser Vermelho (feixe intermediário $\rightarrow$ 4,7 GB);
    * Blu-ray = Laser Azul-Violeta (feixe ultrafino concentrado $\rightarrow$ 25 GB).
  - Referências: Tanenbaum, A. S. *Sistemas Operacionais Modernos* (Cap. 5: Entrada/Saída e Discos); Vasconcelos, L. *Hardware na Prática*; SNIA (*Storage Networking Industry Association*).
- **Forma**: Muito boa, tabelas perfeitamente estruturadas.
- **Fixação**: 5 questões de concursos (`tec_2421077`, `tec_2421078`, `tec_2421080`, `tec_3612749`, `mentoria_mcn_informatica_145_46c7bc`). Resoluções analíticas completas.
- **Sugestão de ação**: MANTER.
"""

Path('content/acervo/_revisao/didatica/informatica.md').open('a', encoding='utf-8').write(t8_9_text)
print('Temas 8 (Windows 11) e 9 (Hardware) anexados com sucesso em informatica.md!')

# Achados de triagem dos Temas 8 e 9

## Entre seções

A auditoria transversal das 86 seções de Informática revelou uma arquitetura curricular com altíssimo grau de maturidade técnica e aderência aos editais das principais bancas do país (Cebraspe, FGV, AOCP, IBFC, FCC). No entanto, o aprendizado para concursos de segurança pública (CFO BM, CFO PM, PCPE) pode ser exponencialmente potencializado com as seguintes articulações interdisciplinares entre temas:

1. **A 'Ponte de Aço' entre Redes (`redes-internet`) e Segurança (`seguranca`):**
   - As seções de redes fornecem a infraestrutura base (camadas OSI/TCP-IP, protocolos HTTP/FTP/SMTP, portas lógicas e DNS), enquanto as seções de segurança introduzem as vulnerabilidades e os escudos defensivos correspondentes. Recomenda-se criar remissões cruzadas explícitas nos textos:
     * Ao estudar o protocolo DNS na seção `protocolos-aplicacao-email-dns`, remeter diretamente à seção `phishing-engenharia-social` para entender o ataque de **Pharming** (envenenamento de cache DNS);
     * Ao estudar o *three-way handshake* do TCP na seção `modelos-osi-tcpip`, remeter à seção `ataques-forca-bruta-dos-spoofing` para compreender o mecanismo do ataque **SYN Flood** (DDoS);
     * Ao estudar o protocolo HTTP/HTTPS na seção `url-http-ftp-voip`, remeter à seção `criptografia` e `certificado-digital-icp` para o entendimento do aperto de mão TLS e dos certificados digitais X.509.

2. **A Metodologia do 'Espelho de Divergências' para Suítes de Escritório (Office vs LibreOffice):**
   - Os candidatos costumam cometer o erro grave de estudar Word e Writer, ou Excel e Calc, como se fossem quatro matérias completamente desconexas, sobrecarregando a memória de trabalho.
   - A recomendação pedagógica é adotar a estratégia do **Espelho de Divergências**:
     * Primeiro, o candidato domina a lógica operacional nuclear na suíte de maior familiaridade (ex: Microsoft Excel e Word);
     * Em seguida, estuda o LibreOffice Calc e Writer **exclusivamente mapeando o que é DIFERENTE**: a tríade de extensões ODF (`.odt`, `.ods`, `.odp`), os atalhos com base em verbos em inglês no Writer (`Ctrl + B` para Negrito/Bold, `Ctrl + S` para Salvar/Save, `Ctrl + U` para Sublinhado/Underline), a tecla `F11` para Estilos, e no Calc a tecla `Shift + F4` para alternar referências absolutas e o separador ponto `.` para cruzar folhas de planilhas.

3. **O Ciclo Hardware $\leftrightarrow$ Sistema Operacional (Windows 11):**
   - A compreensão de gerenciamento de processos, memória e armazenamento no Windows 11 atinge clareza cristalina quando ancorada na teoria de Hardware:
     * O entendimento do chip TPM 2.0 e firmware UEFI com Secure Boot (`windows-introducao`) ancora-se diretamente na teoria de placa-mãe e boot seguro (`placa-mae-bios-barramentos`);
     * O comando de otimização TRIM e o sistema de arquivos NTFS (`windows-arquivos-pastas` e `windows-ferramentas-sistema`) ancoram-se na tecnologia de memória Flash NAND dos SSDs (`armazenamento-secundario`);
     * O arquivo de paginação da Memória Virtual `pagefile.sys` ancora-se na pirâmide hierárquica de memórias (`memorias`).

4. **Trilha de Estudos Sugerida para o Concurso CFO BM:**
   - Para maximizar a retenção e a pontuação no curto prazo, recomenda-se a seguinte ordem didática em espiral:
     * **Módulo 1 — Fundamentos**: Hardware $\rightarrow$ Windows 11.
     * **Módulo 2 — Conectividade**: Redes, Internet, Intranet e Nuvem.
     * **Módulo 3 — Blindagem (Maior peso nas provas policiais/militares)**: Segurança da Informação (Princípios, Criptografia, Malwares, Golpes, Firewalls e Backup).
     * **Módulo 4 — Produtividade**: Microsoft Word & LibreOffice Writer $\rightarrow$ Microsoft Excel & LibreOffice Calc $\rightarrow$ PowerPoint & Impress.

## Fontes consultadas

1. **Documentação Oficial de Fabricantes e Suítes:**
   - **Microsoft Learn & Suporte Microsoft:** Referência técnica do Windows 11, Especificações de Hardware e Requisitos Mínimos; Guia de Funções e Fórmulas do Microsoft Excel (PROCV, PROCX, SOMASE, SOMASES, Matrizes Dinâmicas); Documentação do Microsoft Word (Layout de Página, Quebras de Seção e Mala Direta); Guia do Microsoft PowerPoint (Slide Mestre e Apresentação). Disponível em: `learn.microsoft.com` e `support.microsoft.com`.
   - **The Document Foundation (LibreOffice):** Guias Oficiais da Comunidade do LibreOffice versão 7.x e 24.x: *Guia do Writer*, *Guia do Calc* e *Guia do Impress*. Disponível em: `documentation.libreoffice.org`.

2. **Segurança da Informação e Normas Oficiais:**
   - **CERT.br / NIC.br / CGI.br:** *Cartilha de Segurança para a Internet*. Fascículos: Códigos Maliciosos (Malware), Golpes na Internet, Redes Sociais, Comércio Eletrônico, Mecanismos de Segurança, Gestão de Riscos, Backup e Guia da Porta 587. São Paulo: Comitê Gestor da Internet no Brasil, 2012-2026. Disponível em: `cartilha.cert.br`.
   - **NIST (National Institute of Standards and Technology):**
     * *Special Publication 800-145*: The NIST Definition of Cloud Computing (Mell, P.; Grance, T., 2011).
     * *Special Publication 800-63B*: Digital Identity Guidelines — Authentication and Lifecycle Management.
     * *Special Publication 800-83 Rev. 1*: Guide to Malware Incident Prevention and Handling.
     * *Special Publication 800-41 Rev. 1*: Guidelines on Firewalls and Firewall Policy.
     * *Special Publication 800-34 Rev. 1*: Contingency Planning Guide for Information Technology Systems.
   - **ABNT / ISO:**
     * ABNT NBR ISO/IEC 27001:2022 — Tecnologia da informação — Técnicas de segurança — Sistemas de gestão da segurança da informação — Requisitos.
     * ABNT NBR ISO/IEC 27002:2022 — Controles de segurança da informação.
     * ISO/IEC 7498-1:1994 — Open Systems Interconnection — Basic Reference Model.
   - **Legislação Federal Brasileira:**
     * Medida Provisória nº 2.200-2/2001 (Institui a Infraestrutura de Chaves Públicas Brasileira — ICP-Brasil).
     * Lei Federal nº 12.527/2011 (Lei de Acesso à Informação — LAI: arts. 23 e 24, classificação de sigilo).
     * Lei Federal nº 12.965/2014 (Marco Civil da Internet).

3. **Padronização da Internet (RFCs do IETF):**
   - RFC 793 (*Transmission Control Protocol - TCP*); RFC 768 (*User Datagram Protocol - UDP*);
   - RFC 1035 (*Domain Names - Implementation and Specification*);
   - RFC 5321 (*Simple Mail Transfer Protocol - SMTP*); RFC 1939 (*Post Office Protocol - POP3*); RFC 3501 (*Internet Message Access Protocol - IMAP*);
   - RFC 959 (*File Transfer Protocol - FTP*); RFC 9110 (*HTTP Semantics*); RFC 9114 (*HTTP/3 over QUIC*);
   - RFC 1918 (*Address Allocation for Private Internets*); RFC 2663 (*NAT Terminology and Considerations*);
   - RFC 4301 (*Security Architecture for the Internet Protocol - IPsec*); RFC 8446 (*The Transport Layer Security Protocol Version 1.3 - TLS*);
   - RFC 7686 (*The ".onion" Special-Use Domain Name*).

4. **Bibliografia Clássica de Referência em Editais:**
   - KUROSE, James F.; ROSS, Keith W. *Redes de Computadores e a Internet: Uma Abordagem Top-Down*. 8. ed. São Paulo: Pearson, 2021.
   - TANENBAUM, Andrew S.; WETHERALL, David J. *Redes de Computadores*. 5. ed. São Paulo: Pearson, 2011.
   - TANENBAUM, Andrew S.; BOS, Herbert. *Sistemas Operacionais Modernos*. 4. ed. São Paulo: Pearson, 2016.
   - TANENBAUM, Andrew S.; AUSTIN, Todd. *Organização Estruturada de Computadores*. 6. ed. São Paulo: Pearson, 2013.
   - PATTERSON, David A.; HENNESSY, John L. *Organização e Projeto de Computadores: A Interface Hardware/Software*. 5. ed. Rio de Janeiro: Elsevier, 2014.
   - STALLINGS, William. *Criptografia e Segurança de Redes: Princípios e Práticas*. 6. ed. São Paulo: Pearson, 2014.
   - VASCONCELOS, Laércio. *Hardware na Prática*. 3. ed. Rio de Janeiro: Laércio Vasconcelos Computação, 2019.
