---
tema: "informatica/hardware"
titulo: "Hardware"
disciplina: "informatica"
paginas: 1.7
secoes: ["informatica/perifericos-instalacao", "informatica/perifericos-entrada-saida", "informatica/placa-mae-bios-barramentos", "informatica/armazenamento-secundario", "informatica/memorias", "informatica/processador", "informatica/hardware-conceitos-bases", "informatica/unidades-medida-informacao"]
---
```mapa
Hardware
- Periféricos → 1, 2
  - entrada, saída ou os dois !cai
  - driver é programa; drive é aparelho !pegadinha
  - Tipo C é conector, não velocidade
- Placa-mãe → 3
  - chipset: cérebro da placa-mãe !cai
  - BIOS/UEFI roda antes do sistema
  - POST testa; Setup configura
- Memórias → 4
  - RAM volátil × ROM não volátil !cai
  - SSD sem peças móveis
- Processador e bases → 5, 6
  - UC controla; ULA calcula !decorar
  - 1 byte = 8 bits; 1 KB = 1.024 bytes
```

### Periféricos: classificação !wide
A classificação é feita do ponto de vista do computador.

| Tipo | Envia ou recebe | Exemplos |
|---|---|---|
| Entrada | envia dados **ao** computador | teclado, mouse, *touchpad*, **scanner**, *webcam*, microfone, mesa digitalizadora |
| Saída | recebe dados **do** computador | **monitor**, impressora, *plotter* (impressão em grande formato), caixa de som |
| Entrada e saída | faz os dois | **tela sensível ao toque**, **multifuncional** (imprime e digitaliza), **modem**, *pendrive*, HD e SSD externos |

**USB** (barramento serial universal) liga com o computador ligado (*hot plug*), fornece energia e aceita até 127 aparelhos: USB 2.0 = 480 Mbps; USB 3.x = 5, 10 ou 20 Gbps; USB4 = 40 Gbps (80 na versão 2.0). O **Tipo C** é um **formato de conector**, não uma velocidade. **HDMI** (interface multimídia de alta definição) e **DisplayPort** (porta de vídeo digital) levam imagem e som digitais; **VGA** (matriz gráfica de vídeo) é vídeo analógico, sem som.

### Instalação de periféricos
**Driver** é o **programa** que permite ao sistema operacional usar o aparelho; **drive** é o equipamento (unidade de disco). **Plug and Play** (PnP, "conecte e use") detecta e instala o aparelho sozinho. O **Gerenciador de Dispositivos** (`Win+X` ou `devmgmt.msc`) lista o hardware e permite **atualizar, reverter** (voltar ao driver anterior que funcionava), desabilitar ou desinstalar drivers; triângulo amarelo indica problema. Tipos de aparelho: **mouse óptico** (LED e sensor, sem esfera); **teclado mecânico** (chave própria em cada tecla) × de membrana (mais barato e silencioso); **impressora matricial** (agulhas batem numa fita, imprime várias vias), jato de tinta (tinta líquida), laser (**toner** em pó) e térmica (calor). Impressoras: Configurações > Bluetooth e dispositivos > Impressoras e scanners.

### Placa-mãe e BIOS !cai
A **placa-mãe** interliga os componentes por **barramentos** e distribui energia. **On-board** é recurso integrado à placa (vídeo, som); **off-board**, placa instalada à parte. No **soquete** (*socket*) encaixa o processador; nos **slots** (encaixes), as placas de expansão e a memória. O **chipset** é o conjunto de chips que controla a troca de dados entre processador, memória e demais dispositivos: no modelo clássico, a **ponte norte** cuida de RAM e vídeo e a **ponte sul**, de discos, USB e áudio. A **BIOS** (sistema básico de entrada e saída) ou a **UEFI** (interface de firmware extensível unificada), sua sucessora, é **firmware** (programa gravado no hardware) que roda **antes** do sistema operacional: o **POST** testa o hardware na partida e o **Setup** configura a máquina; a **bateria** mantém o relógio e a memória de configuração **CMOS** (chip que guarda as escolhas do Setup). Barramentos **seriais**: **PCI Express** (placas de expansão e SSD **NVMe**, Non-Volatile Memory Express, protocolo feito para memória flash), **SATA** (ATA serial; ATA = Advanced Technology Attachment, padrão de conexão de discos: discos, cabo de dados de 7 pinos e de energia de 15) e USB; **paralelos** e antigos: IDE/PATA (Integrated Drive Electronics, o ATA paralelo dos discos antigos) e SCSI (Small Computer System Interface, usado em servidores). O HD grava em **trilhas** (círculos concêntricos) divididas em **setores** (menor unidade física).

### Memórias !cai !wide
| Memória | Volátil? | Papel |
|---|---|---|
| Registradores | sim | dentro da CPU; a mais rápida de todas |
| Cache (L1, L2, L3) | sim | entre a CPU e a RAM, menor e mais rápida que ela; L1 é a mais rápida |
| RAM | sim | memória principal: programas e dados **em uso**, leitura e escrita |
| ROM e flash | não | ROM: só leitura, guarda o *firmware*; flash (tipo de EEPROM, que se apaga eletricamente): *pendrive* e SSD |

Na RAM, a **DRAM** (dinâmica) guarda o bit num capacitor que precisa de recarga, é barata e forma a memória principal; a **SRAM** (estática) usa transistores sem recarga, é mais rápida e cara e forma a *cache*. **Memória virtual** usa o disco para suprir a falta de RAM. **Armazenamento secundário** é não volátil, maior e mais lento que a RAM: magnético (HD com pratos e partes móveis; **fita**, de acesso sequencial, para *backup*), óptico (CD ~700 MB, DVD 4,7 GB, Blu-ray 25 GB por camada) e estado sólido (**SSD** e *pendrive*, memória flash: o SSD é mais rápido e resistente que o HD, porém mais caro por GB).

### Processador (CPU)
A **CPU** (unidade central de processamento) é o processador; o gabinete é só a caixa. A **UC** (unidade de controle) busca, decodifica e coordena; a **ULA** (unidade lógica e aritmética) calcula e compara. Ciclo: **busca, decodificação, execução e armazenamento**. O **clock** (frequência, em hertz) não define sozinho o desempenho; **multinúcleo** tem 2 ou mais **núcleos** (unidades completas de processamento) no chip; *threads* (linhas de execução) são processadores **lógicos**: 8 núcleos com 2 *threads* cada aparecem como 16, mas seguem 8 físicos. **RISC** usa conjunto reduzido de instruções; **CISC**, complexo. **Hardware** é a parte física; **software**, os programas.

### Unidades e bases numéricas
**Bit** (0 ou 1) é a menor unidade; **1 byte = 8 bits**; cada degrau (KB, MB, GB, TB) vale 1.024. **B** é byte (arquivos, memórias); **b** é bit (rede, em **bps**, bits por segundo): 100 Mbps ÷ 8 = 12,5 MB/s. **n bits** dão **2ⁿ** combinações (8 bits → 256). **Decimal → binário**: divida por 2 e leia os restos de trás para frente: 13 → 1101; de volta, 8 + 4 + 0 + 1 = 13. Hexadecimal usa 0 a 9 e A a F (1 algarismo = 4 bits). A **palavra** é quantos bits o processador trata de uma vez: **32 bits** (x86) endereça cerca de 4 GB de RAM; **64 bits** (x64), muito mais.

### Não confunda
- **Driver × drive**: driver é o programa que faz o aparelho funcionar; drive é o próprio equipamento (unidade de disco).
- **RAM × ROM**: RAM é volátil, de leitura e escrita, guarda o que está em uso; ROM é não volátil, de leitura, guarda o firmware.
- **Núcleo × thread**: núcleo é físico; thread é processador lógico.
- **POST × Setup**: POST é o autoteste automático na partida; Setup é o programa em que o usuário configura a BIOS.
- **Bit × byte**: bit (b) mede velocidade de rede; byte (B, 8 bits) mede arquivos e memórias.
