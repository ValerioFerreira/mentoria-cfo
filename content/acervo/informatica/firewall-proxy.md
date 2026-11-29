---
id: "informatica/firewall-proxy"
titulo: "Firewall e proxy"
objetivo: "Distinguir os tipos de firewall, o proxy, a VPN e o NGFW e aplicar as regras e os perfis do firewall do Windows."
materias: ["informatica"]
base: [{"aula": "informatica/a04", "paginas": "60-77"}, {"aula": "informatica/a12", "paginas": "145-148"}]
edital: ["geral:3.7", "pcpe:3.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-64"
fontes: ["CERT.br, Cartilha de Segurança para Internet 4.0, seção 7.8 (Firewall pessoal) — https://cartilha.cert.br/livro/cartilha-seguranca-internet.pdf — consultado em 2026-11-24", "Microsoft Learn, Windows Firewall — https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/ — consultado em 2026-11-24", "Microsoft Learn, Windows Firewall rules — https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/rules — consultado em 2026-11-24"]
notas: "A parte Firewall do Windows é nova e não está em blocos. Proxy x VPN toca informatica/extranet-vpn."
costura: "feita"
origem: [{"trecho": "informatica/a04/s03", "partes": "todas"}, {"trecho": "informatica/a04/s04", "partes": "todas"}]
blocos: [{"titulo": "Conceito Fundamental e Natureza do Firewall", "trecho": "informatica/a04/s03"}, {"titulo": "Modos Operacionais e Listas de Controle de Acesso (ACL)", "trecho": "informatica/a04/s03"}, {"titulo": "Técnicas de Controle Aplicadas por Firewalls", "trecho": "informatica/a04/s03"}, {"titulo": "Recursos e Funções Auxiliares dos Firewalls", "trecho": "informatica/a04/s03"}, {"titulo": "O Firewall de Host (Firewall Pessoal)", "trecho": "informatica/a04/s03"}, {"titulo": "Filtragem de Pacotes Estática (Stateless)", "trecho": "informatica/a04/s03"}, {"titulo": "Exercício resolvido sobre política restritiva", "trecho": "informatica/a04/s03"}, {"titulo": "Filtro de Estado de Sessão (Stateful Inspection)", "trecho": "informatica/a04/s04"}, {"titulo": "Servidores Intermediários: O Modelo Proxy", "trecho": "informatica/a04/s04"}, {"titulo": "Firewalls de Próxima Geração (NGFW)", "trecho": "informatica/a04/s04"}, {"titulo": "Exercício resolvido sobre inspeção de estado, proxy e NGFW", "trecho": "informatica/a04/s04"}]
---
O **firewall** é a barreira que controla o tráfego entre redes ou entre um computador e a rede, conforme regras de uma política de segurança. O **proxy** é o intermediário que faz pedidos em nome do usuário. As provas cobram as definições, os modos de operação, os tipos de filtragem e as confusões com antivírus e VPN. Nesta seção, você estuda também o firewall de host, os equipamentos de próxima geração e o firewall do Windows.

> [!objetivos]
> - Definir firewall, suas formas de implementação, posições na rede e funções auxiliares.
> - Distinguir os modos restritivo e permissivo e as quatro técnicas de controle.
> - Comparar filtragem de pacotes, inspeção de estado, proxy, WAF e NGFW.
> - Diferenciar o firewall do antivírus e o proxy da VPN.
> - Reconhecer os perfis e as regras do firewall do Windows.

## Conceito Fundamental e Natureza do Firewall

O termo **firewall** tem origem na engenharia civil, onde designa paredes corta-fogo construídas para confinar incêndios e impedir sua propagação entre edifícios adjacentes. Na arquitetura de redes, o firewall desempenha função análoga no plano lógico.

Ele estabelece um ponto de inspeção e bloqueio posicionado entre redes computacionais que possuem políticas de segurança e graus de confiança distintos.

### Definição Técnica e Formas de Implementação

Um firewall é um mecanismo de segurança composto por software, hardware ou pela combinação integrada de ambos. Sua atribuição primordial consiste em controlar, registrar, policiar e filtrar o tráfego de dados que transita entre redes distintas, autorizando ou barrando comunicações de acordo com uma política de segurança preestabelecida.

O dispositivo pode ser materializado em três formatos principais:

1. **Firewall em Hardware (Aparelho Dedicado / *Appliance*)**:
   Consiste em um equipamento físico especializado com arquitetura de processamento própria e sistema operacional otimizado para filtragem de altíssima velocidade. É instalado nas bordas de grandes redes corporativas para suportar volumes massivos de tráfego sem gerar gargalos de latência.
2. **Firewall em Software**:
   Consiste em uma aplicação instalada diretamente sobre o sistema operacional de um computador convencional ou servidor. Exemplos notórios incluem o *Windows Defender Firewall*, o *iptables/netfilter* em distribuições Linux e o *Packet Filter (PF)* em sistemas BSD.
3. **Soluções Híbridas Integradas**:
   Combinam módulos físicos de aceleração criptográfica com softwares avançados de gerenciamento em nuvem, oferecendo flexibilidade de configuração e alta capacidade de vazão.

| Forma de Implementação | Plataforma Operacional | Cenário Típico de Uso | Vantagem Central |
|---|---|---|---|
| **Hardware (*Appliance*)** | Equipamento físico proprietário dedicado | Borda perimetral de grandes redes corporativas | Altíssimo rendimento e independência do host |
| **Software Corporativo** | Instalado em servidores dedicados | Segmentação interna entre departamentos | Custo acessível e fácil adaptação lógica |
| **Software Pessoal (Host)** | Módulo integrado ao sistema operacional | Proteção individual de estações e computadores | Controle fino sobre aplicativos locais |

> [!pegadinha]
> **Pegadinha clássica de concurso:**
> As bancas adoram afirmar que firewalls existem *exclusivamente* como equipamentos físicos de hardware ou *exclusivamente* como programas de software.
> A afirmação é categoricamente incorreta. O firewall pode ser implementado exclusivamente em software, exclusivamente em hardware ou na forma híbrida de ambos os componentes operando conjuntamente.

O firewall não interrompe o fluxo normal: tudo o que respeita as regras continua a passar. Sistemas operacionais já trazem um firewall em software, como o Firewall do Windows e o *iptables/netfilter* do Linux, e roteadores domésticos costumam incluir essa função. Organizações com dados críticos investem em equipamentos dedicados. Os primeiros firewalls corporativos surgiram em roteadores, ponto natural de ligação entre redes.

### Distinção Essencial: Firewall versus Antivírus

Uma das confusões mais frequentes entre candidatos envolve as atribuições de firewalls e antivírus:

- **O que faz o Firewall**:
  O firewall atua como um porteiro da rede. Ele analisa o tráfego em trânsito e decide se uma conexão entre dois computadores deve ser autorizada ou descartada. Ele avalia parâmetros de rede (endereços IP, portas lógicas e protocolos) com base em regras de acesso. O firewall age de forma predominantemente **preventiva**.
- **O que faz o Antivírus**:
  O antivírus inspeciona arquivos e a memória do sistema procurando códigos maliciosos específicos (vírus, worms, trojans e spywares). Ele analisa o conteúdo de executáveis e documentos aplicando assinaturas e heurística. O antivírus atua na prevenção residente e na **desinfecção ativa**.

```mermaid Comparativo entre Firewall e Antivirus
flowchart LR
    subgraph TrafegoExterno["Tráfego de Rede da Internet"]
        P1["Pacote de Conexão IP:Porta"]
    end

    subgraph Perimetro["Barreira Perimetral"]
        FW["Firewall: Analisa Regras de Tráfego"]
    end

    subgraph HostInterno["Computador Local"]
        SO["Sistema Operacional"]
        AV["Antivírus: Analisa Arquivos e Código"]
    end

    P1 --> FW
    FW -->|"Conexão Permitida por Regra"| SO
    FW -->|"Conexão Não Autorizada"| LIXO["Pacote Descartado / Drop"]
    SO -->|"Arquivo Salvo em Disco"| AV
    AV -->|"Código Hostil Identificado"| QUAR["Isolamento em Quarentena"]
```

> [!atencao]
> Um firewall convencional não substitui o antivírus, assim como um antivírus não substitui o firewall.
> Se um usuário baixar um arquivo infectado com vírus por meio de uma conexão web autorizada (porta 443 com protocolo HTTPS), o firewall permitirá a passagem dos pacotes normalmente, pois a conexão atende às regras de navegação. Caberá exclusivamente ao software antivírus interceptar o arquivo baixado e impedir sua execução.

### Firewall de Borda versus Firewall Interno

A posição física e lógica do firewall define o seu escopo de proteção operacional:

1. **Firewall de Borda Perimetral**:
   Fica instalado na fronteira de transição entre a rede interna privada da organização e a Internet pública. Sua missão é barrar ataques externos, varreduras automatizadas de portas e tentativas de conexão direta a computadores internos.
2. **Firewall Interno (Compartimentação)**:
   Fica posicionado entre diferentes departamentos ou sub-redes da própria organização (por exemplo, isolando a rede de servidores do banco de dados corporativo da rede de estações de atendimento ao público). Ele impede que um invasor ou um computador contaminado por malware na recepção consiga propagar-se livremente pela intranet corporativa.

> [!pegadinha] Ataques internos
> Um firewall de borda controla o que vem de fora; um firewall interno também barra acessos indevidos dentro da própria rede. Alguns enunciados, porém, tratam o firewall só como proteção contra a Internet e afirmam que ele não protege contra ataques internos. Leia se o item fala de qualquer firewall ou do posicionamento na borda. A afirmação absoluta é falsa do ponto de vista técnico.

## Modos Operacionais e Listas de Controle de Acesso (ACL)

A eficácia de um firewall decorre da clareza e da lógica de sua **Política de Segurança da Informação**. As regras são codificadas sob a forma de uma **Lista de Controle de Acesso (ACL - *Access Control List*)**.

A tabela de regras é processada sequencialmente, de cima para baixo. Ao receber um pacote de dados, o firewall compara seus parâmetros com a primeira regra da lista:
- Se houver coincidência, a ação correspondente (*Allow/Permit* ou *Deny/Drop*) é aplicada de imediato, e o processamento é encerrado para aquele pacote;
- Se não houver coincidência, o dispositivo avança para a regra seguinte;
- Se nenhuma regra coincidir até o final da tabela, o firewall aplica a **regra padrão implícita** (*default rule*).

| Ordem | Ação | Protocolo | IP de Origem | Porta Origem | IP de Destino | Porta Destino | Justificativa Operacional |
|---|---|---|---|---|---|---|---|
| **1** | Permite | TCP | Rede Interna | Qualquer | Servidor Web | 443 | Autoriza navegação HTTPS segura |
| **2** | Permite | UDP | Rede Interna | Qualquer | Servidor DNS | 53 | Autoriza resolução de nomes |
| **3** | Bloqueia | TCP | Qualquer | Qualquer | Servidor BD | 3306 | Veda acesso externo ao banco de dados |
| **4** | Bloqueia | Qualquer | Qualquer | Qualquer | Qualquer | Qualquer | **Regra Padrão Implícita (Nega Tudo)** |

### Modo Restritivo (Lista Branca / Whitelist)

O **Modo Restritivo** é a abordagem recomendada pelas melhores práticas internacionais de segurança da informação:
- **Lógica Fundamental**: **Tudo o que não for expressamente permitido é bloqueado por padrão**.
- **Comportamento Operacional**: O firewall inicia sua configuração com todas as portas lógicas e protocolos rigorosamente fechados. O administrador libera pontualmente apenas os serviços vitais ao funcionamento da instituição.
- **Paralelo Jurídico**: Essa postura assemelha-se ao princípio da legalidade estrita que rege a Administração Pública, segundo o qual o gestor só pode fazer aquilo que a lei autoriza de forma expressa.

O modo restritivo é considerado tecnicamente superior em termos de segurança porque reduz a superfície de exposição a ataques. Portas desconhecidas ou serviços desnecessários permanecem bloqueados automaticamente.

### Modo Permissivo (Lista Negra / Blacklist)

O **Modo Permissivo** adota uma abordagem inversa:
- **Lógica Fundamental**: **Tudo o que não for expressamente proibido é permitido por padrão**.
- **Comportamento Operacional**: O firewall mantém todas as portas abertas por padrão, e o administrador cadastra regras específicas apenas para bloquear serviços reconhecidamente perigosos.
- **Paralelo Jurídico**: Assemelha-se à esfera das relações privadas dos cidadãos comuns, onde tudo o que a lei não proíbe é tacitamente permitido.

Essa postura oferece menor segurança operacional. Qualquer novo protocolo, serviço desconhecido ou variante de malware que utilize portas não listadas conseguirá transpor o dispositivo sem restrições.

> [!bizu]
> **Regra de ouro para a prova:**
> - Modo Restritivo = Lista Branca (*Whitelist*) = Bloqueia tudo por padrão e libera o essencial = **Mais seguro**;
> - Modo Permissivo = Lista Negra (*Blacklist*) = Libera tudo por padrão e bloqueia o conhecido = **Menos seguro**.
> As organizações corporativas e órgãos de segurança operam prioritariamente em modo restritivo.

## Técnicas de Controle Aplicadas por Firewalls

Para policiar o tráfego de maneira granular, a teoria de segurança de redes categoriza as intervenções do firewall em quatro técnicas principais de controle:

### Controle de Serviço

O **Controle de Serviço** determina quais aplicações e serviços de rede têm permissão para transitar pelo perímetro. Ele avalia o tipo de serviço por meio de endereços IP e números de portas lógicas (como liberar tráfego HTTP na porta 80 e HTTPS na porta 443, mas bloquear transferências de arquivos via FTP nas portas 20 e 21).

### Controle de Direção

O **Controle de Direção** estabelece o sentido no qual conexões de rede podem ser iniciadas. O firewall pode autorizar que computadores da rede interna iniciem conexões com servidores da Internet, mas bloquear sumariamente solicitações de conexão iniciadas de fora para dentro da rede corporativa.

### Controle de Usuário

O **Controle de Usuário** condiciona a liberação do tráfego à identidade do usuário que solicita o acesso. Costuma ser aplicado aos usuários de dentro do perímetro. Quando alcança usuários externos, exige autenticação segura prévia (como certificados digitais, senhas fortes e duplo fator de autenticação) antes de abrir a comunicação com sistemas sensíveis.

### Controle de Comportamento

O **Controle de Comportamento** regula a forma como um serviço autorizado é efetivamente utilizado pelos computadores. Por exemplo, o firewall pode permitir conexões a servidores web, mas barrar requisições que contenham scripts suspeitos ou comandos de ataque voltados a explorar falhas de injeção de banco de dados.

| Técnica de Controle | Critério Central de Decisão | Exemplo Prático de Aplicação |
|---|---|---|
| **Controle de Serviço** | Protocolo e porta lógica utilizada | Liberar tráfego DNS (porta 53 UDP) e barrar Telnet (porta 23) |
| **Controle de Direção** | Origem e sentido da inicialização do fluxo | Permitir navegação interna para a web e bloquear entrada externa |
| **Controle de Usuário** | Credenciais e privilégios de acesso | Autorizar acesso remoto à intranet apenas para Oficiais autenticados |
| **Controle de Comportamento** | Conteúdo e ações no serviço aceito | Bloquear comandos de alteração estrutural em formulários web |

## Recursos e Funções Auxiliares dos Firewalls

Com a complexidade crescente das infraestruturas de telecomunicações, os dispositivos de firewall incorporaram diversas funções auxiliares de rede:

1. **NAT (Network Address Translation)**:
   Mecanismo que traduz endereços IP privados internos não roteáveis (como a faixa 192.168.x.x ou 10.x.x.x) em um único endereço IP público válido para navegação na Internet. Além de economizar blocos de endereçamento IPv4, o NAT oculta a topologia e a numeração interna da rede corporativa contra sondagens de invasores.
2. **DMZ (Zona Desmilitarizada / *Demilitarized Zone*)**:
   Sub-rede perimetral intermediária que hospeda servidores corporativos de acesso público externo (como servidores de correio eletrônico, servidores web de portal institucional e servidores DNS). A DMZ fica isolada tanto da Internet quanto da rede interna confidencial. Se um servidor da DMZ for comprometido por invasores, o firewall impede o acesso direto à rede interna da instituição.
3. **VPN (Virtual Private Network) e Criptografia**:
   Módulos de conectividade segura que estabelecem túneis virtuais autenticados e criptografados sobre a infraestrutura da Internet. Permitem que viaturas em patrulhamento ou policiais em trabalho de campo acessem bases centrais de dados com total sigilo.
4. **Balanceamento de Carga e Alta Disponibilidade**:
   Distribui o volume de tráfego de entrada e saída entre múltiplos links de telecomunicações ou servidores concorrentes, evitando gargalos e assegurando redundância operacional contínua.
5. **Mecanismos Antispoofing**:
   Bloqueiam pacotes que contenham endereços IP de origem forjados (*IP spoofing*). O firewall descarta pacotes que chegam pela interface externa alegando falsamente pertencer à rede interna da instituição.

> [!exemplo]
> Em um escritório com dezenas de computadores, todos os nós da rede interna utilizam a faixa de IP privado `192.168.1.0/24`.
> Ao acessar um portal de notícias externo, o firewall com NAT substitui o endereço IP privado de origem do computador pelo endereço IP público institucional fornecido pela operadora.
> A resposta da página chega ao IP público, e o firewall encaminha os dados ao terminal interno que gerou a solicitação, mantendo oculta a numeração real das máquinas da instituição.

```mermaid Topologia de Rede com DMZ e Firewall
flowchart TD
    subgraph InternetExterna["Internet Pública"]
        User["Usuários Externos e Invasores"]
    end

    FW1["Firewall Perimetral"]

    subgraph DMZ_Area["Zona Desmilitarizada (DMZ)"]
        WebSrv["Servidor Web Institucional"]
        MailSrv["Servidor de Correio Eletrônico"]
        DnsSrv["Servidor DNS Público"]
    end

    subgraph RedeInterna["Rede Corporativa Interna"]
        BD["Bancos de Dados Confidenciais"]
        PC["Estações de Trabalho de Oficiais"]
    end

    User <--> FW1
    FW1 <--> DMZ_Area
    FW1 <--> RedeInterna
```

Além desses cinco recursos, firewalls podem oferecer **autenticação de usuários**, filtros de endereços (URL), de *spam* e de e-mails, bloqueio de certos ataques de negação de serviço (DoS) e filtragem na camada de enlace pelo **endereço MAC**. Quanto mais funções um equipamento acumula, mais complexa fica a administração e maior a chance de falha. Essas funções são acessórias: a razão de ser do firewall continua sendo o controle do tráfego.

## O Firewall de Host (Firewall Pessoal)

O **Firewall de Host** (também denominado comercialmente como firewall pessoal) é uma solução de software instalada diretamente no computador do usuário final. O exemplo mais difundido em órgãos públicos é o *Windows Defender Firewall*, integrado nativamente ao sistema operacional Windows.

### Atribuições e Benefícios do Firewall de Host

Enquanto o firewall de borda protege a rede corporativa como um todo, o firewall de host protege o nó individual:
- **Monitoramento de Portas Locais**: Fecha portas de comunicação que não estão sendo utilizadas por serviços legítimos, impedindo que invasores na rede local explorem vulnerabilidades de software.
- **Bloqueio de Comunicação Clandestina de Backdoors**: Se um cavalo de Troia for instalado na máquina por meio de engenharia social, ele tentará abrir uma conexão reversa para receber comandos externos. O firewall de host intercepta a tentativa do executável de comunicar-se com a rede e notifica o usuário ou bloqueia a saída.
- **Contenção da Propagação de Worms**: Os worms caracterizam-se pela replicação automática pela rede local explorando falhas em serviços ativos. O firewall de host bloqueia essas tentativas de conexão entre computadores vizinhos, confinando a infecção e protegendo estações adjacentes.

> [!esquema]
> **O que o firewall de host faz e não faz:**
> - **O que ele FAZ**:
>   1. Bloqueia conexões de entrada não solicitadas;
>   2. Controla quais programas locais podem enviar ou receber dados na rede;
>   3. Registra tentativas de invasão e endereços de origem;
>   4. Isola portas vulneráveis contra propagação de worms.
> - **O que ele NÃO FAZ**:
>   1. Não remove vírus ou trojans já instalados no disco rígido;
>   2. Não filtra mensagens de spam na caixa de e-mail;
>   3. Não detecta programas espiões em arquivos inativos;
>   4. Não alerta sobre páginas web falsas de phishing.

### Cuidados com o firewall pessoal

Além de registrar e bloquear acessos, um firewall pessoal que esteja bem configurado pode analisar o conteúdo das conexões, filtrar códigos maliciosos, barrar a comunicação entre um invasor e um programa já instalado e impedir que esse programa explore falhas de outros computadores. Para obter esse resultado:

1. Verifique a procedência do produto e se o fabricante é confiável.
2. Confirme que o firewall está ativo.
3. Configure o registro (*log*) para guardar o máximo de informações úteis, que ajudam a detectar tentativas de invasão e a rastrear o invasor.
4. Libere apenas os programas e as portas de que precisa.

Muitos antimalwares trazem firewall pessoal integrado. Mesmo assim, o firewall bloqueia a propagação de um *worm*, mas **não o elimina**: a remoção cabe ao antimalware.

## Filtragem de Pacotes Estática (Stateless)

A primeira geração de firewalls operava pelo mecanismo de **Filtragem de Pacotes Estática** (*Stateless Packet Filtering*).

Essa tecnologia atua nas camadas de Rede (camada 3) e Transporte (camada 4) do Modelo de Referência OSI e da arquitetura TCP/IP.

### Princípio da Filtragem Stateless

O filtro de pacotes estático examina cada pacote de dados que trafega pela interface de rede de forma **isolada e independente**:
- O dispositivo analisa exclusivamente os campos presentes no cabeçalho do pacote atual.
- Ele não mantém histórico de comunicações anteriores e não tem consciência de contexto. Ele não sabe se aquele pacote faz parte de uma conversa já autorizada ou se é um pacote isolado de sondagem.

Os parâmetros inspecionados em cada pacote incluem:
1. **Endereço IP de Origem e de Destino** (Camada de Rede);
2. **Número da Porta Lógica de Origem e de Destino** (Camada de Transporte, indicando serviços como HTTP 80, HTTPS 443, SSH 22);
3. **Tipo de Protocolo de Transporte** (TCP, UDP ou ICMP);
4. **Sinalizadores de Controle do TCP (*TCP Flags*)**, como os bits SYN, ACK, FIN e RST que indicam etapas de início e encerramento de sessão.

| Parâmetro no Cabeçalho | Camada do Modelo OSI | Exemplo de Valor Analisado | Utilidade na Regra |
|---|---|---|---|
| **Endereço IP Origem** | Camada 3 (Rede) | 200.180.10.5 | Identificar quem envia o pacote |
| **Endereço IP Destino** | Camada 3 (Rede) | 10.0.1.15 | Identificar o servidor interno alvo |
| **Porta de Destino** | Camada 4 (Transporte) | 443 (HTTPS) | Identificar o serviço solicitado |
| **Protocolo de Transporte** | Camada 4 (Transporte) | TCP / UDP / ICMP | Definir o método de tráfego |
| **Flags TCP** | Camada 4 (Transporte) | Bit ACK ativado / SYN desativado | Verificar pacotes de resposta |

### Vantagens e Limitações da Filtragem Estática

- **Vantagens**:
  A filtragem estática é extremamente veloz e consome pouca memória do equipamento, pois o dispositivo apenas lê alguns bytes de cabeçalho e aplica regras tabulares sem armazenar estados de conexão na RAM.
- **Limitações**:
  Ele também é difícil de administrar em redes complexas, não autentica usuários, registra poucas informações e tem problemas com pacotes fragmentados. Como não memoriza o fluxo, o filtro estático precisa abrir portas aleatórias de forma permanente para permitir o retorno de dados solicitados por usuários internos. Isso cria brechas exploráveis por invasores mediante falsificação de pacotes (*spoofing*) com a flag ACK ligada. Essa fraqueza motivou a criação dos filtros de estado de sessão (*stateful*).

## Exercício resolvido sobre política restritiva

A resolução estruturada de questões típicas consolida as distinções exigidas nos concursos da área de segurança.

> [!resolvido]
> **Questão Adaptada**
> Em uma instituição pública, a equipe técnica avaliou a segurança perimetral da rede interna. Constatou-se que a política de segurança adotada bloqueia todas as portas lógicas e serviços por padrão, liberando apenas portas expressamente justificadas pelos setores operacionais. Além disso, um servidor questionou se a presença do firewall tornaria desnecessária a instalação de antivírus nas estações de trabalho.
> 
> Com base na doutrina de segurança da informação:
> 1. Classifique a política operacional adotada pelo órgão (restritiva ou permissiva) e justifique sua escolha.
> 2. Explique por que a afirmação do servidor sobre a dispensa de antivírus é tecnicamente equivocada.
> 
> **Resolução Analítica Passo a Passo:**
> 
> 1. **Classificação da política operacional:**
>    - A instituição adotou o **Modo Restritivo** (baseado em Lista Branca ou *Whitelist*).
>    - Essa postura bloqueia todo o tráfego por padrão e autoriza apenas serviços expressamente permitidos pela administração. É considerada a mais segura por reduzir a superfície de ataque da rede institucional.
> 
> 2. **Equívoco sobre a dispensa de antivírus:**
>    - A afirmação é tecnicamente incorreta. O firewall atua na filtragem de conexões e pacotes entre redes segundo regras de portas e endereços IP, impedindo invasões não autorizadas.
>    - No entanto, o firewall não analisa o conteúdo binário profundo de arquivos recebidos por canais permitidos (como downloads autorizados via web ou e-mail).
>    - Se um usuário baixar um arquivo infectado por uma porta liberada, o firewall autorizará a passagem. Caberá exclusivamente ao software antivírus interceptar o arquivo malicioso e neutralizá-lo. As duas ferramentas são complementares.

## Filtro de Estado de Sessão (Stateful Inspection)

A filtragem estática (*stateless*) avalia cada pacote de maneira cega e individual, sem considerar o histórico das comunicações pregressas.

Em contraposição a essa limitação, o **Filtro de Estado de Sessão** (*Stateful Packet Inspection* - SPI) representa a segunda geração de arquitetura de firewalls. Ele introduz o conceito fundamental de **estado de conexão**.

### O Conceito de Sessão e a Tabela de Estados

Uma sessão de rede consiste em uma sequência estruturada e contínua de troca de mensagens bidirecionais entre dois computadores. No protocolo TCP, essa comunicação tem início formal por meio do aperto de mãos em três vias (*three-way handshake*): envio do pacote SYN pelo cliente, resposta SYN-ACK pelo servidor e confirmação final ACK pelo cliente.

O firewall stateful mantém na memória RAM uma estrutura dinâmica denominada **Tabela de Estados de Conexões** (*State Table*):
- Ao receber qualquer pacote de dados, o dispositivo não se limita a consultar a tabela de regras estáticas (ACL).
- Ele verifica simultaneamente se aquele pacote pertence a uma conexão legítima já iniciada e registrada na tabela de estados.
- Se o pacote fizer parte de uma conversa ativa autorizada, ele é liberado instantaneamente pelo processador, sem necessidade de reprocessar todas as regras da ACL.

```mermaid Ciclo de Conexao no Firewall Stateful
sequenceDiagram
    autonumber
    actor Cliente as Estação Interna
    participant FW as Firewall Stateful
    actor Servidor as Servidor Web Externo

    Cliente->>FW: Solicita conexão web (TCP SYN para porta 443)
    Note over FW: Consulta regras ACL:<br/>Permite saída HTTPS.<br/>Registra sessão na Tabela de Estados.
    FW->>Servidor: Encaminha SYN
    Servidor-->>FW: Responde com SYN-ACK
    Note over FW: Verifica Tabela de Estados:<br/>Pacote corresponde à sessão aberta.<br/>Entrada liberada dinamicamente!
    FW-->>Cliente: Entrega SYN-ACK
    Cliente->>FW: Confirma com ACK (Sessão Estabelecida)
    FW->>Servidor: Entrega ACK
```

### Sessões com mais de uma porta

Alguns serviços usam mais de uma conexão. No FTP em modo ativo, a porta 21 transporta os comandos de controle e a porta 20, os dados. O firewall com estado reconhece que a segunda conexão pertence à sessão já aberta. Ele consulta a tabela de regras **e** a tabela de estados: o pacote precisa ser permitido pela política e fazer parte de uma conexão válida.

### Vantagem Operacional sobre o Filtro Estático

A grande superioridade do firewall stateful reside no tratamento do tráfego de retorno:
- No filtro estático clássico, para permitir que um usuário interno receba a resposta de uma página web, o administrador precisava criar uma regra permanente abrindo portas aleatórias para tráfego externo. Essa abertura criava uma brecha permanente explorável por invasores.
- No firewall stateful, **portas de retorno são abertas dinamicamente apenas durante a vigência daquela sessão específica**.
- Quando a conexão é encerrada (por pacotes FIN ou RST) ou por tempo limite de inatividade (*timeout*), o firewall remove o registro da memória e fecha o canal.

> [!atencao]
> O firewall de inspeção de estado bloqueia sumariamente pacotes forjados que chegam da Internet com sinalizadores de resposta (como bits ACK ativados) se não houver um registro de solicitação correspondente na Tabela de Estados.
> Isso neutraliza ataques de varredura furtiva e invasões que tentam burlar o perímetro simulando pacotes de resposta.

> [!exemplo]
> Em um posto policial, um operador acessa o portal de boletins de ocorrência. O navegador abre a porta de origem efêmera 49152 para o servidor remoto na porta 443.
> O firewall stateful insere uma linha temporária em sua memória RAM contendo os endereços IP, as portas e a contagem de pacotes.
> Enquanto o funcionário consulta os registros, os pacotes vindos do servidor externo ingressam sem impedimentos.
> Ao fechar o navegador, o envio de pacotes de término (TCP FIN) encerra a sessão. O firewall apaga a entrada da tabela e veda a porta imediatamente.

| Critério de Comparação | Filtro de Pacotes Estático (*Stateless*) | Filtro com Estado de Sessão (*Stateful*) |
|---|---|---|
| **Critério de Decisão** | Analisa apenas o cabeçalho do pacote atual | Analisa cabeçalho e histórico na Tabela de Estados |
| **Tráfego de Retorno** | Exige portas permanentemente abertas | Abre portas de retorno temporária e dinamicamente |
| **Resistência a Spoofing** | Baixa resistência contra pacotes forjados | Alta resistência contra respostas forjadas |
| **Consumo de Memória** | Mínimo (não retém dados em memória) | Moderado (mantém tabela dinâmica de sessões na RAM) |
| **Camadas do Modelo OSI** | Atua nas camadas 3 (Rede) e 4 (Transporte) | Atua nas camadas 3 e 4 com consciência de fluxo |

## Servidores Intermediários: O Modelo Proxy

Enquanto os dispositivos de filtragem básica examinam segmentos nos níveis de rede e de transporte, o **Servidor Proxy** opera na **Camada de Aplicação (Camada 7 do Modelo OSI)**.

Também chamado de *Application-Level Gateway* (Gateway em Nível de Aplicação), o proxy funciona como um representante ou procurador posicionado entre os clientes internos e os servidores externos da Internet.

### Princípio da Intermediação Completa

Em uma rede com proxy, **não existe comunicação direta** entre a estação de trabalho do usuário e o servidor de destino na Internet:
1. O computador do usuário envia a requisição de página web ou arquivo diretamente para o servidor proxy local;
2. O proxy recebe o pedido, interrompe o circuito e analisa detalhadamente a solicitação segundo as políticas corporativas do órgão;
3. Se a requisição for permitida, o próprio proxy estabelece uma **segunda conexão de rede totalmente independente** com o servidor externo na Internet;
4. O servidor externo enxerga apenas o endereço IP do proxy, desconhecendo por completo o endereço IP da estação interna que gerou a demanda;
5. Ao receber a resposta externa, o proxy examina os dados e os repassa ao cliente solicitante.

```mermaid Fluxo de Intermediacao com Servidor Proxy
flowchart LR
    subgraph RedeInterna["Rede Local Protegida"]
        User["Estação do Usuário (IP Privado: 192.168.1.50)"]
    end

    subgraph Perimetro["Zona de Intermediação"]
        Proxy["Servidor Proxy Corporativo (IP: 200.180.10.1)"]
    end

    subgraph InternetPublica["Internet Externa"]
        Web["Servidor Web de Destino"]
    end

    User -->|"1. Conexão Interna A: Requisita URL"| Proxy
    Proxy -->|"2. Conexão Externa B: Busca recurso"| Web
    Web -->|"3. Retorna conteúdo ao IP do Proxy"| Proxy
    Proxy -->|"4. Entrega conteúdo à estação interna"| User
```

### Funções Primordiais do Servidor Proxy

O servidor proxy corporativo cumpre três atribuições técnicas de alta relevância:

1. **Filtragem de Conteúdo e Controle de Acesso**:
   Como opera na camada de aplicação, o proxy interpreta requisições HTTP e, quando configurado para inspecionar a conexão cifrada, também HTTPS. Ele bloqueia o acesso a sites proibidos com base em categorias temáticas (como redes sociais, jogos ou serviços de compartilhamento), analisa palavras-chave no corpo da URL e restringe tipos de arquivos baixados (como bloquear executáveis .exe e scripts maliciosos).
2. **Armazenamento em Memória Cache**:
   O proxy salva cópias locais de páginas web, imagens e arquivos frequentemente baixados pelos funcionários da instituição. Quando outro colaborador tenta acessar o mesmo conteúdo, o proxy entrega a cópia armazenada no cache local, sem precisar requisitar o dado novamente à Internet. Isso gera economia expressiva de largura de banda e reduz o tempo de carregamento das páginas.
3. **Auditoria, Relatórios e Mascaramento de IP**:
   O proxy mantém registros minuciosos (*logs*) de cada transação realizada, identificando quem acessou, qual página foi visitada, horário e volume de dados transferidos. Além disso, ao atuar como intermediário, mascara a estrutura interna da rede perante os servidores web visitados.

O filtro de pacotes não faz essa seleção: se bloquear a porta 80 ou a 443, derruba toda a navegação, pois não distingue um site de outro. Já o proxy decide pelo endereço, por palavras ou pelo tipo de arquivo. O cache dele também difere do cache do navegador: o do navegador serve a um só computador, e o do proxy, a todos os usuários da rede.

> [!atencao] Quando o proxy é firewall
> O proxy atua como firewall quando aplica controle de acesso e bloqueia conexões. Quando apenas repassa pedidos, é um intermediário. Ele pode servir tanto o acesso à Internet quanto o acesso a páginas da intranet. Existem ainda **firewalls híbridos**, que combinam filtragem de pacotes, estado e proxy.

Ao ocultar o endereço IP do usuário, um proxy público também favorece o anonimato. Isso ajuda quem precisa contornar censura, mas pode ser explorado por criminosos.

### Diferenciação Vital: Proxy versus VPN

Uma confusão muito recorrente em provas de concurso consiste em equiparar servidores proxy a redes privadas virtuais (VPN):

- **Servidor Proxy**:
  Tem como propósito central a intermediação de protocolos específicos (como navegação web via HTTP/HTTPS ou transferências FTP), o controle de acessos da organização e o ganho de desempenho via cache local. O proxy **não aplica criptografia ponta a ponta nativa** aos dados que trafegam pelo sistema.
- **VPN (Virtual Private Network)**:
  Tem como objetivo primordial criar um **túnel de comunicação seguro e integralmente criptografado** entre dois pontos através de uma rede pública. A VPN encapsula todo o tráfego de rede do dispositivo (camada 3), blindando dados confidenciais contra interceptação clandestina.

> [!pegadinha]
> **Pegadinha frequente de prova:**
> A banca examinadora costuma afirmar que o servidor proxy fornece criptografia integral e substitui a VPN na interligação de filiais.
> Isso é incorreto. O proxy atua no nível de aplicação para filtragem e cache. Para garantir o sigilo e a inviolabilidade criptográfica de comunicações remotas em trânsito, a ferramenta adequada e indispensável é a VPN.

### Web Application Firewall (WAF)

O **Web Application Firewall (WAF)** é uma categoria altamente especializada de firewall de aplicação projetada especificamente para resguardar **servidores web corporativos**:
- Enquanto o firewall perimetral tradicional analisa portas e o proxy filtra acessos de saída dos clientes, o WAF fica posicionado à frente dos servidores web institucionais para monitorar o tráfego de entrada HTTP/HTTPS.
- O WAF inspeciona o conteúdo das conversações em busca de ataques sofisticados contra aplicações web, tais como injeção de comandos SQL (*SQL Injection*), ataques de scripts entre sites (*Cross-Site Scripting* - XSS), inclusão remota de arquivos (*Remote File Inclusion*) e violações do protocolo HTTP.

| Ferramenta | Camada de Atuação | Sentido Típico do Tráfego | Função Primária de Segurança |
|---|---|---|---|
| **Firewall Stateful** | Camadas 3 e 4 (Rede e Transporte) | Entrada e Saída Perimetral | Controlar portas, IPs e fluxo de sessões ativas |
| **Servidor Proxy** | Camada 7 (Aplicação) | Saída (Clientes para Internet) | Filtrar navegação web, mascarar IPs e manter cache |
| **WAF** | Camada 7 (Aplicação HTTP/HTTPS) | Entrada (Internet para Servidor Web) | Proteger aplicações web contra SQL Injection e XSS |
| **VPN** | Camada 3 (Rede / Tunelamento) | Comunicação Ponto a Ponto | Criptografar todo o canal de dados em trânsito |

## Firewalls de Próxima Geração (NGFW)

O avanço dos ataques cibernéticos modernos superou as defesas perimetrais tradicionais. O tráfego de rede contemporâneo utiliza quase universalmente criptografia TLS/HTTPS na porta 443. Dessa forma, invasores conseguem encapsular arquivos maliciosos, vazamento de dados e comandos de controle dentro de túneis web comuns, tornando-os invisíveis para firewalls que inspecionam apenas números de portas lógicas.

Para responder a esse cenário de ameaças complexas, surgiram os **Firewalls de Próxima Geração (NGFW - *Next-Generation Firewall*)**.

### Pilares Tecnológicos do NGFW

O NGFW integra de forma coesa e nativa múltiplos motores de segurança em uma única plataforma de hardware de altíssimo desempenho:

1. **Inspeção Profunda de Pacotes (DPI - *Deep Packet Inspection*)**:
   Diferentemente dos firewalls anteriores que examinavam apenas os cabeçalhos, o NGFW analisa a **carga útil (*payload*)** de cada pacote de dados. Ele descompacta o tráfego, decodifica streams criptografados (inspeção SSL/TLS com terminação de certificados) e busca assinaturas de vírus, exploits e arquivos corrompidos em tempo real durante a transmissão.
2. **Controle Granular de Aplicações (*Application Visibility and Control*)**:
   O NGFW não se baseia em portas para deduzir qual serviço está operando. Ele identifica a **aplicação real** em execução independentemente da porta utilizada.
   Isso permite que o administrador de segurança configure regras sofisticadas: é possível autorizar o uso de uma aplicação corporativa específica e ao mesmo tempo bloquear recursos de transferência de arquivos ou bate-papo dentro dessa mesma aplicação.
3. **Integração Nativa de IPS (*Intrusion Prevention System*)**:
   O sistema traz embutido um motor de prevenção de intrusões capaz de correlacionar pacotes e neutralizar ataques cibernéticos em tempo real antes que eles atinjam os servidores internos.
4. **Consciência de Identidade e Contexto de Usuário (*User-ID*)**:
   As regras do NGFW não são vinculadas apenas a endereços IP voláteis. Elas associam o tráfego diretamente à identidade do usuário autenticado no serviço de diretório corporativo (como Microsoft Active Directory ou LDAP), considerando horário, dispositivo e postura de segurança do equipamento.
5. **Integração com Inteligência em Nuvem e Sandbox**:
   Ao interceptar um executável desconhecido, o NGFW encaminha uma cópia do arquivo para uma sandbox automatizada em nuvem. O arquivo é detonado em ambiente virtual isolado e, caso revele comportamento malicioso, uma nova assinatura é gerada e distribuída globalmente em minutos.

```mermaid Arquitetura de Inspecao Profunda no NGFW
flowchart TD
    A["Pacote Chega ao NGFW (Porta 443)"] --> B["Decodificação de Cabeçalhos e Sessão"]
    B --> C["Inspeção Profunda de Pacotes (DPI)"]
    C --> D["Identificação da Aplicação Real (Ex.: YouTube, WhatsApp)"]
    C --> E["Módulo IPS: Busca por Exploits e Vulnerabilidades"]
    C --> F["Antimalware de Borda: Varredura de Binários"]
    D --> G{"Conformidade com a Política do Usuário?"}
    E --> G
    F --> G
    G -->|"Tráfego Seguro e Autorizado"| H["Entrega ao Servidor / Estação"]
    G -->|"Ameaça ou Aplicação Proibida"| I["Descarte e Bloqueio Imediato"]
```

### Inspeção SSL/TLS e Descriptografia de Borda

A maior parte do tráfego atual trafega cifrada por TLS, sucessor do antigo SSL. Essa proteção assegura a privacidade dos usuários perante a rede pública. No entanto, ela também cria um ponto cego perigoso para as defesas institucionais. Os invasores utilizam canais HTTPS cifrados para ocultar vírus e comandos de ataque.

Para eliminar essa vulnerabilidade oculta, o NGFW implementa a **Inspeção SSL/TLS de Borda** (*SSL Offloading / SSL Decryption*):
- O dispositivo atua como uma autoridade certificadora intermediária de confiança instalada nas estações locais.
- Ao interceptar o aperto de mãos seguro, o firewall encerra a conexão com o servidor externo e abre outra conexão com o cliente interno.
- Os pacotes são descriptografados temporariamente na memória do firewall.
- Os motores de DPI e IPS realizam a leitura minuciosa da carga útil.
- Se o conteúdo estiver limpo, o firewall criptografa novamente os dados e os envia ao destinatário legítimo.

> [!esquema]
> **Fluxo de inspeção profunda de tráfego cifrado no NGFW:**
> 1. **Interceptação**: O firewall interrompe a sessão TLS na porta 443;
> 2. **Descriptografia**: O motor decodifica os pacotes em texto claro na memória protegida;
> 3. **Varredura DPI**: O módulo antivírus e o IPS examinam a carga útil em busca de códigos hostis;
> 4. **Identificação de Aplicação**: O sistema categoriza o serviço real independentemente da porta utilizada;
> 5. **Recriptografia**: O conteúdo é cifrado com o certificado corporativo e entregue ao usuário com total segurança.

### Limites e custos

A inspeção profunda consome recursos e, se mal planejada, cria gargalos. A administração exige equipe preparada. O sistema de prevenção de intrusões (**IPS**) age bloqueando o ataque, enquanto o sistema de detecção (**IDS**) apenas observa e alerta. Muitos NGFWs oferecem antivírus de rede como recurso adicional, mas ele **não substitui** o antivírus de cada máquina, responsável por vigiar o disco, os *pen drives* e os programas em execução.

> [!pegadinha] Antivírus no NGFW
> Não trate o antivírus como parte obrigatória de um NGFW. Os elementos característicos são a inspeção profunda, o controle de aplicações, a prevenção de intrusões e a identificação de usuários.

### NGFW versus UTM (Unified Threat Management)

As bancas examinadoras cobram frequentemente a distinção conceitual entre plataformas NGFW e sistemas UTM (*Gerenciamento Unificado de Ameaças*):

- **Plataformas UTM**:
  Surgiram como uma compilação de múltiplos softwares de segurança distintos (firewall, antivírus, antispam e filtro de conteúdo) empacotados em um único dispositivo para pequenas e médias empresas. Como executam múltiplos motores em série sobre hardware genérico, sofrem degradação severa de desempenho quando todos os filtros são ativados simultaneamente.
- **Plataformas NGFW**:
  São voltadas a ambientes grandes e complexos, enquanto o UTM é indicado a pequenas e médias organizações. Possuem arquitetura de processamento em paralelo com processadores dedicados (chips ASIC e processadores de rede multicore), garantindo que a inspeção profunda de pacotes, a prevenção de intrusões e a descriptografia SSL ocorram em velocidade de cabo (*wire-speed*), sem lentidão na rede institucional.

> [!bizu]
> **Síntese das 3 grandes famílias de firewalls perimetrais:**
> - **1ª Geração (Stateless)**: Olha apenas cabeçalhos isolados (camadas 3 e 4) sem guardar estado. Muito rápida, mas vulnerável a pacotes forjados.
> - **2ª Geração (Stateful)**: Mantém Tabela de Estados na memória RAM. Abre portas dinamicamente para retornos legítimos.
> - **3ª Geração / NGFW**: Examina a carga útil inteira (DPI), identifica aplicações reais na camada 7, integra IPS e correlaciona com a identidade do usuário.

## Exercício resolvido sobre inspeção de estado, proxy e NGFW

A análise de uma questão prática consolida os conceitos sobre proxies, firewalls stateful e NGFWs.

> [!resolvido]
> **Questão Adaptada - Analista de Tecnologia / Segurança Pública**
> Um órgão de segurança pública implementou um novo firewall de borda para substituir seu antigo filtro estático de pacotes. A nova solução mantém o registro de conexões ativas na memória RAM para gerenciar dinamicamente as respostas a solicitações internas. Além disso, a administração instalou um servidor proxy para os computadores administrativos e adotou recursos de NGFW para controlar aplicações web.
> 
> Com base na arquitetura de segurança descrita:
> 1. Qual é o nome técnico do mecanismo que utiliza o registro dinâmico de conexões na memória para autorizar retornos de tráfego?
> 2. Explique como o cache de um servidor proxy contribui para a otimização do uso da rede corporativa.
> 3. Como o recurso de inspeção profunda de pacotes (DPI) de um NGFW difere da filtragem de portas de um firewall tradicional?
> 
> **Resolução Analítica Passo a Passo:**
> 
> 1. **Mecanismo de registro dinâmico de conexões:**
>    - Trata-se do **Filtro de Estado de Sessão (*Stateful Packet Inspection* - SPI)**.
>    - Ele armazena as conversações ativas em uma Tabela de Estados na memória RAM. Quando pacotes de retorno chegam da Internet, o firewall verifica que pertencem a uma sessão já autorizada e permite sua entrada dinâmica, sem precisar manter portas estáticas abertas.
> 
> 2. **Contribuição do cache do proxy:**
>    - O servidor proxy armazena cópias locais de conteúdos web e arquivos frequentemente requisitados pelos usuários internos.
>    - Quando outro usuário solicita o mesmo recurso, o proxy atende a requisição diretamente a partir de sua memória cache local.
>    - Isso evita transferências redundantes pela Internet, liberando largura de banda para serviços operacionais críticos e acelerando o tempo de resposta das consultas.
> 
> 3. **DPI no NGFW versus filtragem tradicional por portas:**
>    - O firewall tradicional examina apenas cabeçalhos das camadas 3 e 4 (endereços IP e portas lógicas). Se a porta estiver autorizada (como a porta 443), o pacote passa sem que o firewall saiba qual conteúdo está dentro dele.
>    - O NGFW realiza a **Inspeção Profunda de Pacotes (DPI)**. Ele analisa a carga útil (*payload*) dos dados, decodifica tráfego criptografado e identifica a aplicação real em execução, bloqueando arquivos contaminados por malwares e comportamentos anômalos mesmo que trafeguem em portas comuns liberadas.

## Firewall do Windows: perfis e regras

O Windows traz um firewall em software, chamado nos sistemas atuais de **Microsoft Defender Firewall** ou Firewall do Windows. Ele filtra conexões de **entrada e de saída** por critérios como endereço IP, protocolo, porta e programa. Ele não faz varredura de arquivos: essa tarefa é do **Microsoft Defender Antivírus**. Os dois aparecem, como módulos distintos, no aplicativo **Segurança do Windows**.

Por padrão, o firewall **bloqueia conexões de entrada** que não tenham uma regra de permissão e **permite as de saída** que não tenham uma regra de bloqueio.

> [!atencao] Precedência das regras
> No Firewall do Windows, uma regra de permissão explícita supera o bloqueio padrão, mas uma **regra de bloqueio explícita prevalece sobre uma permissão conflitante**. Não há ordem numerada definida pelo administrador, diferentemente das listas processadas de cima para baixo em muitos equipamentos.

### Perfis de rede

O sistema aplica configurações diferentes conforme o perfil da rede, que a tabela a seguir compara.

| Perfil | Quando vale | Postura típica |
|---|---|---|
| Domínio | Computador ingressado em domínio e com controlador de domínio acessível | Regras definidas pela organização |
| Privado | Rede confiável, como a de casa | Permite descoberta e compartilhamento quando ativados |
| Público | Rede de café, aeroporto ou outro local aberto | Mais restritivo, para o computador não ficar visível |

O perfil de domínio é aplicado automaticamente e **não pode ser escolhido manualmente**. O usuário pode marcar uma rede como privada ou pública.

### Firewall do Windows com Segurança Avançada

A ferramenta **Windows Defender Firewall com Segurança Avançada** (comando `wf.msc`) permite criar **regras de entrada e de saída** detalhadas, por programa, porta, protocolo e endereço, para cada perfil. Também configura **regras de segurança de conexão** com **IPsec**, que autenticam e protegem a comunicação entre computadores, e mostra o monitoramento das regras e conexões. Em redes corporativas, as configurações podem ser distribuídas por Política de Grupo.

> [!exemplo]
> Uma servidora precisa impedir que um programa de planilhas envie dados para fora. No console avançado, ela cria uma regra de **saída** que bloqueia o executável nos três perfis. O antivírus continua a examinar os arquivos, porque a regra trata apenas da rede.

A tabela a seguir resume a evolução dos nomes, que às vezes aparece em enunciados.

| Versão | Windows Defender na versão | Firewall |
|---|---|---|
| Vista e 7 | Apenas *antispyware* | Firewall do Windows, separado |
| 8 e 8.1 | *Antimalware* completo | Firewall do Windows, separado |
| 10 e 11 | Antivírus (hoje Microsoft Defender) | Módulo distinto na Segurança do Windows |

## Mapa da seção

A tabela reúne as tecnologias estudadas, a camada em que atuam e o que as distingue.

| Tecnologia | Camadas | Marca distintiva |
|---|---|---|
| Filtro de pacotes (*stateless*) | Rede e transporte | Analisa cada pacote isoladamente |
| Inspeção de estado (*stateful*) | Rede e transporte | Mantém tabela de sessões |
| Proxy | Aplicação | Intermedeia, filtra conteúdo e faz cache |
| WAF | Aplicação | Protege aplicações web |
| NGFW | Várias, até a aplicação | Inspeção profunda, aplicações, IPS e usuários |
| Firewall pessoal | No próprio computador | Controla portas e programas locais |
| Firewall do Windows | No próprio computador | Perfis domínio, privado e público |
| VPN | Túnel entre pontos | Cifra o tráfego pela rede pública |

### Para fixar

- Firewall pode ser hardware, software ou os dois, e controla tráfego entre redes segundo regras.
- O modo restritivo bloqueia o que não é permitido; o permissivo libera o que não é proibido.
- Firewall não substitui antivírus: bloqueia a propagação de um *worm*, mas não o remove.
- DMZ isola servidores públicos, e NAT oculta os endereços internos.
- O filtro *stateless* não guarda estado; o *stateful* consulta regras e tabela de sessões.
- O proxy filtra por conteúdo e faz cache, mas não cifra o tráfego como uma VPN.
- O WAF protege aplicações web contra injeção SQL e XSS.
- O NGFW inspeciona o conteúdo, identifica aplicações e integra IPS.
- No Windows, a entrada é bloqueada e a saída é permitida por padrão, e o bloqueio explícito prevalece.
- O perfil de domínio é automático, e o público é o mais restritivo.
