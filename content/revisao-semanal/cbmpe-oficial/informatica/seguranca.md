---
tema: "informatica/seguranca"
titulo: "Segurança da informação"
disciplina: "informatica"
paginas: 2.6
secoes: ["informatica/firewall-proxy", "informatica/backup", "informatica/antimalware", "informatica/criptografia", "informatica/malwares-conceitos-virus", "informatica/worm-bot-trojan-spyware-rootkit", "informatica/ransomware-keylogger-outros", "informatica/certificado-digital-icp", "informatica/ataques-forca-bruta-dos-spoofing", "informatica/golpes-mitm-sql-injection", "informatica/phishing-engenharia-social", "informatica/seguranca-principios", "informatica/seguranca-conceitos-controles", "informatica/assinatura-digital-hash", "informatica/controle-acesso-classificacao", "informatica/autenticacao"]
---
```mapa
Segurança da informação
- Backup → 1
  - incremental limpa o atributo A; diferencial não !cai
  - regra 3-2-1
- Malwares → 2
  - vírus precisa de hospedeiro; worm não !cai
  - trojan não se replica !pegadinha
- Golpes e ataques → 3
  - pharming engana mesmo com a URL certa !pegadinha
  - DDoS usa botnet
- Defesas → 4, 5
  - firewall não remove vírus
  - quarentena isola e permite restaurar
- Criptografia e certificados → 6, 7
  - pública do destinatário: sigilo !cai
  - privada do emissor: assinatura
- Princípios e acesso → 8 e quadro de conceitos
  - CID: confidencialidade, integridade, disponibilidade !decorar
  - RBAC: permissão pelo cargo
  - 2 fatores de tipos diferentes
```

### Backup: tipos e atributo de arquivamento !wide
O **atributo de arquivamento** (bit A) marcado indica arquivo novo ou alterado, ainda sem cópia; o backup que "limpa" o bit A o desmarca.

| Tipo | Copia | Bit A | Restaurar exige |
|---|---|---|---|
| **Completo** (normal) | tudo o que foi selecionado | **limpa** | só ele |
| **Incremental** | o que mudou desde o **último backup** (completo ou incremental) | **limpa** | o completo + **todos** os incrementais; é o mais rápido de fazer e o mais lento de restaurar |
| **Diferencial** | tudo o que mudou desde o **último completo** (acumula) | **não limpa** | o completo + **o último** diferencial (2 mídias) |
| **Cópia** | tudo o que foi selecionado | não altera | cópia avulsa, fora da rotina |
| **Diário** | o que foi alterado **no dia** | não altera | |

Exemplo: completo no domingo e arquivos mudando todo dia. Na quinta, o incremental leva o que mudou desde quarta; o diferencial, tudo desde domingo. **Regra 3-2-1**: 3 cópias, em 2 tipos de mídia, 1 fora do local (*off-site* ou nuvem). **RTO** (objetivo de tempo de recuperação) é o tempo máximo tolerável parado; **RPO** (objetivo de ponto de recuperação), a perda máxima de dados aceitável (em tempo). A **Restauração do Sistema** do Windows **não** é backup e não recupera documentos; **teste** a restauração periodicamente. No Windows, o **Histórico de Arquivos** guarda versões das pastas pessoais e o **Backup e Restauração (Windows 7)** faz **imagem do sistema**.

### Malwares: quadro de diferenças !cai !wide
**Malware** é todo programa feito para causar dano, espionar ou invadir.

| Malware | Como age | Marca registrada |
|---|---|---|
| **Vírus** | infecta outro arquivo e precisa ser **executado**; partes: **infecção**, **ativação** (gatilho) e **carga útil** (o dano) | depende de **hospedeiro**; o **de boot** infecta a inicialização do disco |
| **Worm** | **propaga-se sozinho** pela rede, explorando falhas | não precisa de hospedeiro; consome banda e deixa a rede lenta |
| **Bot** | põe o computador sob comando remoto (zumbi) | a **botnet** (rede de zumbis) faz DDoS (negação de serviço distribuída) e envia spam |
| **Cavalo de Troia** (*trojan*) | disfarça-se de programa útil para ser executado pela vítima | **não se replica** |
| **Spyware** | coleta e envia dados do usuário em silêncio | **keylogger** grava as teclas; **screenlogger** fotografa a tela em volta do clique |
| **Rootkit** | ferramentas no núcleo (*kernel*) do sistema | **esconde** processos, arquivos e o próprio invasor |
| **Ransomware** | **locker** trava o aparelho; **crypto** cifra os arquivos | pede **resgate**; a defesa é *backup* offline (não pague) |

**Backdoor** abre porta escondida para o invasor voltar; **bomba lógica** dispara sob uma condição (data, evento); **sniffer** captura o tráfego da rede (a criptografia o anula); **zero-day** explora falha que o fabricante ainda não conhece; **adware** exibe propaganda e, na versão maliciosa, rastreia a navegação.

### Golpes e ataques !wide
| Golpe ou ataque | O que é |
|---|---|
| **Engenharia social** | manipula a confiança da pessoa para obter dados; **força bruta** tenta senhas por tentativa e erro |
| **Phishing** | mensagem falsa com página clonada para roubar credenciais; é **golpe**, não malware. **Spear phishing**: dirigido a um alvo pesquisado; **whaling**: a dirigentes; **smishing**: por SMS; **vishing**: por voz (telefone) |
| **Pharming** | corrompe o **DNS** (serviço que traduz nomes em endereços, ou o arquivo *hosts*): leva ao site falso **mesmo com a URL certa digitada** |
| **DoS** / **DDoS** | tira o serviço do ar (fere a **disponibilidade**) a partir de uma máquina / de muitas (botnet) |
| **Spoofing** / **man-in-the-middle** | falsifica a origem (IP ou remetente do e-mail) / intercepta a comunicação entre duas pontas sem que saibam; criptografia e VPN (rede privada virtual) neutralizam |
| **SQL injection** | insere comandos em SQL (linguagem de consulta a bancos de dados) em formulário sem validação; defesa: consultas parametrizadas |

### Antimalware !cai
O **antivírus** previne, detecta e remove. **Gerações**: 1ª compara **assinaturas** (cega ao inédito); 2ª usa **heurística** (antecipa ameaças novas, com mais **falsos positivos**); 3ª bloqueia **ações** em execução; 4ª combina camadas e inteligência artificial. A **quarentena** isola o suspeito e permite restaurá-lo (não é a lixeira). **Antispam** filtra mensagens (não as cifra). Antivírus: Defender, Norton, Avast. **E-mail suspeito** (urgência, saudação genérica, erros): não clique nem abra anexo; confirme pelo canal oficial.

### Firewall e proxy !cai
**Firewall** (hardware, software ou ambos) controla o tráfego entre redes segundo regras; **não substitui o antivírus** (barra a propagação de um worm, mas não o remove). Modo **restritivo** bloqueia o que não é permitido; **permissivo** libera o que não é proibido. **Filtro de pacotes** *stateless* (sem estado) analisa cada pacote isolado; o *stateful* (com estado) consulta também a tabela de conexões abertas. **Proxy** intermedia o acesso, filtra conteúdo e faz cache, mas não cifra como a VPN. **NGFW** (nova geração) inspeciona o conteúdo e reconhece aplicações. **DMZ** isola servidores públicos; **NAT** (tradução de endereços de rede) oculta os endereços internos atrás de um endereço público.

### Criptografia !wide
| | Simétrica | Assimétrica | Híbrida |
|---|---|---|---|
| Chaves | **uma** chave secreta compartilhada | **par**: pública (divulgada) e privada (só do dono) | assimétrica troca a chave de sessão; simétrica cifra os dados |
| Velocidade | **rápida** | lenta | rápida no volume |
| Algoritmos (nomes próprios) | **AES** (padrão atual; blocos de 128 bits; chaves de 128, 192 ou 256), DES e 3DES (antigos) | **RSA**, ECC (curvas elípticas), Diffie-Hellman | HTTPS, TLS, SSH (acesso remoto seguro) |
| Chaves para n pessoas | n·(n − 1)/2: 10 pessoas → 45 | 2·n: 10 pessoas → 20 | |
| Não repúdio | não garante | garante (assinatura) | |

Cifrar com a **chave pública do destinatário** dá **confidencialidade** (só a privada dele abre). Cifrar com a **chave privada do emissor** dá **autenticidade e não repúdio**.

### Assinatura digital e certificado digital
**Hash** resume qualquer mensagem num valor de tamanho fixo, sem volta; **SHA-256** é o padrão atual. **Assinatura digital** = hash cifrado com a **chave privada do emissor**; quem confere usa a **chave pública do emissor**. Garante **autenticidade, integridade e não repúdio**, **não** a confidencialidade. **Certificado digital** (padrão X.509) liga a chave pública ao titular: traz a chave pública, os dados do titular, a validade e a assinatura da **AC** (autoridade certificadora, que o emite), **nunca a chave privada**. **ICP-Brasil** (Infraestrutura de Chaves Públicas, Medida Provisória 2.200-2/2001): o **ITI** (Instituto Nacional de Tecnologia da Informação) opera a **AC-Raiz**; a **AR** (autoridade de registro) confere os documentos.

### Princípios e controle de acesso
**CID**: **confidencialidade** (só quem pode acessa; criptografia), **integridade** (não foi alterada; *hash*) e **disponibilidade** (acessível quando preciso; redundância, *backup*). **Autenticidade** prova o emissor; com a integridade, gera o **não repúdio** (o autor não pode negar). **Confiabilidade** não é confidencialidade. Acesso: **identificação** (dizer quem é), **autenticação** (provar) e **autorização** (o que pode fazer). Fatores: **conhecimento** (senha, PIN), **posse** (token, celular com código) e **inerência** (digital, face). **Dois fatores** exigem tipos diferentes: duas senhas não contam. **Controles**: **físicos** (catraca, sala-cofre, câmeras), **lógicos** (firewall, antivírus, senha, criptografia) e **administrativos** (política de segurança, termo de sigilo, treinamento).

### Quadro: conceitos, controles e modelos de acesso
| Termo | Sentido |
|---|---|
| **Ativo** | tudo o que tem valor e precisa de proteção (dados, servidores, pessoas, imagem) |
| **Vulnerabilidade** | fragilidade do ativo; sozinha não causa dano, precisa ser explorada |
| **Ameaça** | agente ou evento capaz de explorar a vulnerabilidade (perigo potencial) |
| **Risco** | probabilidade de a ameaça explorar a vulnerabilidade, combinada com o impacto |
| **Incidente** | evento confirmado que comprometeu a segurança |
| **DAC** (controle discricionário) | o **dono** do recurso concede e retira permissões (padrão do Windows e do Linux) |
| **MAC** (controle obrigatório) | o **sistema** decide por rótulos (confidencial, secreto) e níveis de habilitação |
| **RBAC** (controle por papéis) | a permissão segue o **cargo ou função**, não a pessoa |

### Não confunda
- **Vírus × worm × trojan**: vírus precisa de hospedeiro e execução; worm se espalha sozinho pela rede; trojan se disfarça de programa útil e não se replica.
- **Backup incremental × diferencial**: incremental copia desde o último backup e limpa o bit A (restaura com todas as mídias); diferencial copia desde o último completo e não limpa (restaura com 2).
- **Phishing × pharming**: phishing engana com mensagem e link falso; pharming corrompe o DNS e leva ao site falso mesmo com a URL certa.
- **Assinatura digital × criptografia para sigilo**: assinar usa a privada do emissor e garante autoria e integridade; sigilo usa a pública do destinatário.
- **Ameaça × vulnerabilidade**: a ameaça é o agente que ataca; a vulnerabilidade, a brecha do ativo.
- **Certificado A1 × A3**: A1 fica em software no computador, até 1 ano; A3 em token ou cartão, de 1 a 5 anos.
