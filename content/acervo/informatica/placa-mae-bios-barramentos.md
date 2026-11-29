---
id: "informatica/placa-mae-bios-barramentos"
titulo: "Placa-mãe, BIOS, chipset e barramentos"
objetivo: "Reconhecer os componentes da placa-mãe, explicar o papel da BIOS ou UEFI, da bateria e do chipset e distinguir os principais barramentos e portas."
materias: ["informatica"]
base: [{"aula": "informatica/a14", "paginas": "44-68"}]
edital: ["geral:5.4", "geral:5.5"]
prerequisitos: ["informatica/hardware-conceitos-bases"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-06"
fontes: ["USB-IF, USB Type-C Cable Logo Usage Guidelines — https://www.usb.org/sites/default/files/usb_type-c_cable_logo_usage_guidelines_jan26_final.pdf — consultado em 2026-11-24 (trechos de busca)", "PCI-SIG, PCI Express 6.0 Specification — https://pcisig.com/pci-express-6.0-specification — consultado em 2026-11-24 (trechos de busca)", "Microsoft Learn, perguntas sobre requisitos do Windows 11 (UEFI e inicialização segura) — https://learn.microsoft.com/en-us/answers/questions/6066253/upgrade-to-11 — consultado em 2026-11-24 (trechos de busca)"]
notas: "Tamanho próximo de 50% da referência: o texto-fonte tem muitas questões comentadas e características repetidas de barramentos obsoletos, tratados aqui em tabela. A tabela de portas e o diagnóstico complementam o texto-fonte; capacidades do PCI Express são aproximadas, por pista e por sentido."
---

A placa-mãe é a placa principal do computador. Nela se encaixam o processador, a memória e as placas de expansão, e por ela circulam os dados entre esses componentes e os periféricos.

As provas cobram os nomes e as funções do que está sobre a placa: o *firmware* que inicia a máquina, a memória de configuração mantida por uma bateria, o conjunto de chips controladores e os barramentos que ligam tudo.

> [!objetivos]
> - Identificar os componentes da placa-mãe e distinguir recursos integrados de placas avulsas.
> - Explicar a inicialização do computador com BIOS ou UEFI, POST e Setup.
> - Relacionar a memória CMOS, a bateria e o chipset às suas funções.
> - Comparar barramentos e portas, como PCI Express, SATA e USB.

## A placa-mãe

### O que é e o que faz

A **placa-mãe** (*motherboard* ou *mainboard*) é uma placa de circuito impresso com trilhas condutoras, chips e encaixes. Ela cumpre três funções:

- **interligar** os componentes, por meio dos barramentos;
- **distribuir energia**, recebida da fonte de alimentação, a vários deles;
- **abrigar controladores** e o *firmware* que preparam a máquina para funcionar.

O processador não faz parte fixa da maioria das placas de computadores de mesa: ele é instalado em um encaixe, e a mesma placa aceita alguns modelos compatíveis. Em muitos notebooks, por outro lado, o processador vem soldado.

A figura esquematiza os elementos mais comuns de uma placa de computador de mesa.

```svg Disposição esquemática de uma placa-mãe
<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif">
<rect x="10" y="10" width="580" height="320" rx="10" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
<rect x="30" y="30" width="90" height="170" rx="6" fill="#ffffff" stroke="#5b6778"/>
<text x="75" y="110" text-anchor="middle" font-size="13" fill="#0e1b2e">Portas</text>
<text x="75" y="130" text-anchor="middle" font-size="13" fill="#0e1b2e">externas</text>
<rect x="190" y="40" width="130" height="110" rx="6" fill="#ffffff" stroke="#d4301f" stroke-width="3"/>
<text x="255" y="90" text-anchor="middle" font-size="13" fill="#0e1b2e">Soquete do</text>
<text x="255" y="110" text-anchor="middle" font-size="13" fill="#0e1b2e">processador</text>
<rect x="370" y="30" width="18" height="150" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
<rect x="398" y="30" width="18" height="150" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
<text x="426" y="100" font-size="13" fill="#0e1b2e">Slots de RAM</text>
<rect x="60" y="225" width="250" height="22" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>
<text x="185" y="241" text-anchor="middle" font-size="12" fill="#0e1b2e">Slot PCI Express x16</text>
<rect x="60" y="265" width="80" height="22" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>
<text x="100" y="281" text-anchor="middle" font-size="12" fill="#0e1b2e">PCIe x1</text>
<rect x="360" y="215" width="90" height="70" rx="6" fill="#ffffff" stroke="#059669" stroke-width="2"/>
<text x="405" y="255" text-anchor="middle" font-size="13" fill="#0e1b2e">Chipset</text>
<circle cx="250" cy="295" r="22" fill="#ffffff" stroke="#e9a90c" stroke-width="3"/>
<text x="250" y="299" text-anchor="middle" font-size="11" fill="#0e1b2e">bateria</text>
<rect x="480" y="215" width="90" height="35" fill="#ffffff" stroke="#d9640f" stroke-width="2"/>
<text x="525" y="237" text-anchor="middle" font-size="12" fill="#0e1b2e">SATA</text>
<rect x="480" y="268" width="90" height="35" fill="#ffffff" stroke="#0e1b2e"/>
<text x="525" y="290" text-anchor="middle" font-size="12" fill="#0e1b2e">Firmware</text>
<rect x="485" y="40" width="30" height="120" fill="#ffffff" stroke="#d4301f"/>
<text x="530" y="180" text-anchor="middle" font-size="11" fill="#0e1b2e">energia</text>
</svg>
```

A tabela resume o papel de cada um desses elementos.

| Elemento | Função |
| --- | --- |
| Soquete | Recebe o processador |
| Slots de memória | Recebem os módulos de RAM |
| Slots de expansão | Recebem placas de vídeo, rede ou som |
| Chipset | Controla a comunicação entre componentes |
| Chip de *firmware* | Guarda a BIOS ou UEFI |
| Bateria | Mantém o relógio e a configuração |
| Conectores SATA e M.2 | Ligam as unidades de armazenamento |
| Conectores de energia | Recebem a alimentação da fonte |
| Portas externas | Ligam periféricos por fora do gabinete |

O **soquete** precisa ser compatível com o processador. Nos encaixes do tipo **LGA**, os pinos de contato ficam na placa; nos do tipo **PGA**, ficam no processador; nos **BGA**, o chip é soldado.

> [!exemplo] Compatibilidade antes da compra
> O coordenador Bruno quer trocar apenas o processador da máquina da seção. Antes de comprar, verifica no manual da placa-mãe o soquete e a lista de modelos aceitos. Um processador de outro soquete não encaixa, e um modelo muito novo pode exigir atualização do *firmware*.

### Energia, resfriamento e outras peças

A **fonte de alimentação** converte a corrente alternada da tomada nas tensões contínuas usadas pelos componentes, como 3,3 V, 5 V e 12 V. Ela não faz parte da placa-mãe, mas se liga a ela por um conector principal, de 24 pinos no padrão ATX, e por um conector adicional para o processador. A potência da fonte, em watts, precisa atender o consumo do conjunto, com folga.

O calor é inimigo dos circuitos. Sobre o processador instala-se um **dissipador**, peça metálica com aletas, geralmente com um ventilador (*cooler*). Entre o chip e o dissipador aplica-se **pasta térmica**, que preenche pequenas falhas e melhora a passagem do calor. Há também sistemas de resfriamento a líquido.

A placa traz ainda **capacitores**, que ajudam a estabilizar a energia, **conectores internos** para os botões e luzes do painel do gabinete, encaixes para ventiladores e, em modelos mais antigos, **jumpers**, pequenas peças que fecham contatos para escolher uma configuração.

> [!exemplo] Computador que desliga sozinho
> Na sala de rádio, uma máquina desliga depois de alguns minutos de uso. O técnico verifica a poeira no dissipador, o giro do ventilador e a pasta térmica antes de pensar em trocar peças: o superaquecimento faz o sistema se desligar para se proteger.

### Integrado ou avulso

Um recurso é ***on-board*** quando vem integrado à placa-mãe, e ***off-board*** quando é instalado à parte, em geral em um slot. A distinção vale para vídeo, som, rede e modem. Hoje, boa parte do vídeo integrado fica no próprio processador, mas as questões ainda usam o par de termos.

A comparação mostra as diferenças usuais.

| Critério | *On-board* | *Off-board* |
| --- | --- | --- |
| Custo | Menor | Maior |
| Desempenho | Em geral menor | Em geral maior |
| Recursos | Compartilha memória e processamento | Pode ter memória e processador próprios |
| Troca em caso de defeito | Difícil, pois é soldado | Basta substituir a placa |
| Expansão | Limitada | Maior flexibilidade |

> [!atencao] Integrado não significa inútil
> O vídeo integrado atende bem o uso de escritório e navegação. A placa dedicada se justifica quando o desempenho gráfico importa, como em jogos, modelagem e edição de vídeo.

Quanto ao tamanho, as placas de mesa seguem **fatores de forma**, padrões de dimensão e furação. Os mais conhecidos são, do maior para o menor, **ATX**, **microATX** e **Mini-ITX**. Placas menores cabem em gabinetes compactos, mas costumam oferecer menos slots.

## BIOS, UEFI e inicialização

### Firmware e BIOS

***Firmware*** é um programa gravado em memória não volátil que controla o hardware em baixo nível. Ele existe em impressoras, roteadores, televisores e muitos outros aparelhos, e pode ser atualizado sem trocar peças.

O principal *firmware* da placa-mãe é a **BIOS** (*Basic Input/Output System*, sistema básico de entrada e saída). É o primeiro programa executado quando o computador é ligado. Ele testa e prepara o hardware e entrega o controle ao carregador do sistema operacional.

Nos computadores antigos, a BIOS ficava em uma memória **ROM** (somente leitura). Hoje fica em **memória *flash***, também não volátil, que permite a atualização. Nas questões, a resposta tradicional para "onde fica a BIOS" continua sendo a ROM.

### POST e Setup

Dois programas ligados à BIOS são muito cobrados:

- **POST** (*Power-On Self Test*, autoteste de inicialização): verifica, assim que a máquina é ligada, se os componentes essenciais, como memória, vídeo e teclado, respondem. Falhas podem ser avisadas por **bipes** ou mensagens na tela.
- **Setup**: programa de configuração, em telas próprias, no qual se ajustam data e hora, a **ordem de inicialização** (qual unidade será usada primeiro), senhas e recursos da placa.

O acesso ao Setup é feito pressionando, logo no início, uma tecla indicada pelo fabricante, com frequência **Delete** ou **F2**.

> [!pegadinha] POST testa, Setup configura
> O **POST** é automático e faz **testes**. O **Setup** é usado pela pessoa para **configurar**. Alternativas costumam atribuir a um a função do outro.

### A sequência de boot

**Boot** é o processo que vai do ligar da máquina até o sistema operacional pronto. O fluxo abaixo mostra a ordem geral.

```mermaid Sequência de inicialização do computador
flowchart TD
  A[Ligar o computador] --> B[Firmware inicia o POST]
  B --> C[Procura a unidade de boot]
  C --> D[Carrega o gerenciador de boot]
  D --> E[Carrega o núcleo do sistema]
  E --> F[Tela de entrada do usuário]
```

No esquema tradicional, a BIOS lê o primeiro setor do disco, o **MBR** (*Master Boot Record*), que contém um pequeno código de partida e a tabela de partições. Esse código leva ao **carregador de inicialização** (*boot loader*), que inicia o **núcleo** (*kernel*) do sistema operacional.

A reinicialização a partir da máquina desligada é chamada de *boot* **a frio**; reiniciar com o computador já ligado é o *boot* **a quente**.

### UEFI

A **UEFI** (*Unified Extensible Firmware Interface*) é o padrão que substituiu a BIOS tradicional nos computadores atuais. No dia a dia, muita gente continua chamando a tela de configuração de "BIOS".

A tabela destaca as diferenças que aparecem em provas.

| Aspecto | BIOS tradicional | UEFI |
| --- | --- | --- |
| Interface | Texto, uso do teclado | Pode ser gráfica, com mouse |
| Tabela de partições típica | MBR | GPT |
| Tamanho de disco para boot | Limite de cerca de 2 TB | Muito maior |
| Segurança | Poucos recursos | Inicialização segura (*Secure Boot*) |
| Velocidade de partida | Menor | Em geral maior |

A **inicialização segura** permite carregar apenas programas de partida com assinatura digital confiável, o que dificulta a ação de códigos maliciosos instalados antes do sistema. O Windows 11 exige computador com *firmware* UEFI compatível com esse recurso.

## CMOS, bateria e chipset

### A memória de configuração

As escolhas feitas no Setup são guardadas em uma pequena memória, tradicionalmente construída com a tecnologia **CMOS** (*Complementary Metal-Oxide-Semiconductor*). Essa memória é **volátil**: precisa de energia para conservar os dados. Para que nada se perca com o computador fora da tomada, ela é alimentada por uma **bateria** na placa-mãe, em geral do tipo moeda CR2032.

A mesma bateria mantém funcionando o **relógio de tempo real**, que marca data e hora. Em placas recentes, parte das configurações é gravada em memória não volátil, mas o relógio continua dependendo da bateria.

> [!pegadinha] Programa de um lado, dados do outro
> O **Setup** é um programa gravado em memória **não volátil**. Os **dados** de configuração ficam, no modelo clássico, na memória **CMOS**, volátil e mantida pela bateria. CMOS não é um programa nem um processador.

> [!atencao] Sinais de bateria fraca
> Relógio **atrasado** ou que volta a uma data antiga e configurações do Setup **perdidas** após desligar indicam que a bateria precisa ser trocada.

### Chipset

O **chipset** é o conjunto de circuitos integrados da placa-mãe que controla a troca de dados entre o processador, a memória e os demais dispositivos. É ele, em conjunto com o soquete e o *firmware*, que define o que a placa suporta: modelos de processador, tipo e quantidade de memória, número de portas e slots.

Costuma-se dizer que o processador é o cérebro do computador e o chipset é o cérebro da placa-mãe.

No arranjo clássico, o chipset se divide em dois chips.

| Chip | Posição | O que controla |
| --- | --- | --- |
| Ponte norte (*northbridge*) | Perto do processador | Memória RAM e vídeo, os mais rápidos |
| Ponte sul (*southbridge*) | Mais afastada | Discos, USB, áudio e outros mais lentos |

Nos computadores atuais, o controlador de memória e várias ligações de vídeo passaram para **dentro do processador**. As funções restantes ficam em um único chip, equivalente à antiga ponte sul. As provas ainda cobram o modelo com as duas pontes.

> [!bizu] Norte é veloz
> **Norte**: perto do processador, memória e vídeo. **Sul**: periféricos e armazenamento.

## Barramentos

### Conceito e classificação

**Barramento** é o conjunto de vias elétricas, com regras de comunicação, que transporta sinais entre componentes. Pelo conteúdo que levam, distinguem-se o de **dados**, o de **endereços** e o de **controle**.

A capacidade depende da **largura**, quantidade de bits transferidos por vez, e da **frequência** de operação. De forma simplificada:

    taxa de transferência = largura em bytes × transferências por segundo

> [!resolvido] Taxa de um barramento paralelo
> Um barramento de 32 bits realiza 33 milhões de transferências por segundo. Qual é a taxa aproximada?
> 32 bits = 4 bytes. 4 × 33.000.000 = 132.000.000 bytes por segundo, cerca de **132 MB/s**.
> Com a frequência exata de 33,33 MHz, chega-se ao valor conhecido de 133 MB/s do PCI.

Quanto à posição, os barramentos podem ser:

| Tipo | Liga | Exemplos |
| --- | --- | --- |
| Do sistema (local) | Processador, memória e chipset | Barramento frontal (FSB), nos modelos antigos |
| De expansão (interno) | Placas à placa-mãe | ISA, PCI, AGP, PCI Express |
| De armazenamento | Discos e drives | IDE, SATA, SAS, SCSI |
| Externo | Periféricos ao computador | USB, FireWire, Thunderbolt |

### Largura do barramento de endereços

A largura do barramento de endereços determina quantas posições de memória podem ser indicadas. Com **n** linhas, são 2ⁿ endereços distintos. Se cada endereço identifica um byte, 32 linhas alcançam 2³² bytes, ou **4 GB**. É a origem do limite de memória associado a sistemas de 32 bits. A largura do barramento de **dados**, por sua vez, indica quantos bits trafegam em cada transferência.

### Interrupções e acesso direto à memória

Os dispositivos precisam avisar o processador quando têm algo a entregar. Esse aviso é a **interrupção** (*interrupt*, antigamente numerada por linhas chamadas IRQ). O processador suspende por um instante a tarefa atual, atende o pedido e retorna.

Para transferências volumosas, usa-se o **DMA** (*Direct Memory Access*, acesso direto à memória): um controlador move os dados entre o dispositivo e a memória sem que o processador precise copiar cada pedaço. A CPU apenas inicia a operação e é avisada ao final, ficando livre para outros cálculos.

### Transmissão serial e paralela

Na transmissão **paralela**, vários bits viajam ao mesmo tempo, em várias linhas. Na **serial**, os bits seguem um após o outro por uma linha ou por um par de fios.

Parece que a paralela deveria ser sempre mais rápida. Porém, em frequências altas, as linhas vizinhas interferem entre si e os bits podem chegar fora de sincronia. Por isso os padrões atuais, como PCI Express, SATA e USB, são **seriais** e atingem velocidades muito maiores que as antigas interfaces paralelas.

> [!pegadinha] Paralelo não é sinônimo de mais rápido
> **USB** e **SATA** são **seriais** e superam com folga os antigos barramentos paralelos, como o IDE.

### Slots de expansão antigos

Os padrões a seguir estão em desuso, mas ainda são citados como alternativas.

| Barramento | Largura | Característica |
| --- | --- | --- |
| ISA | 8 ou 16 bits | Antigo e lento, dos primeiros PCs |
| EISA | 32 bits | Extensão compatível com o ISA |
| VLB (VESA Local Bus) | 32 bits | Slot comprido, de vida curta |
| PCI | 32 ou 64 bits | Popularizou o *Plug and Play* em placas |
| AGP | 32 bits | Exclusivo para placa de vídeo |

O **PCI** (*Peripheral Component Interconnect*) foi usado por muitos anos para placas de som, rede e modem. Na versão mais comum, de 32 bits e 33 MHz, chega a cerca de 133 MB/s. Permitia que a própria placa conduzisse transferências de dados, recurso chamado *bus mastering*.

O **AGP** (*Accelerated Graphics Port*) criou um caminho dedicado ao vídeo 3D, com versões 1x, 2x, 4x e 8x, a última com cerca de 2,1 GB/s. A placa podia usar parte da memória RAM para guardar texturas.

### PCI Express

O **PCI Express** (PCIe) substituiu o PCI e o AGP. É um barramento **serial**, ponto a ponto, formado por **pistas** (*lanes*). Cada pista tem um caminho para enviar e outro para receber. Um slot pode reunir 1, 4, 8 ou 16 pistas, indicadas como **x1, x4, x8 e x16**. A placa de vídeo costuma usar o x16.

A cada geração, a taxa por pista praticamente dobra, como mostra a tabela com valores aproximados em um sentido.

| Geração | Por pista | Slot x16 |
| --- | --- | --- |
| 1.0 | 250 MB/s | 4 GB/s |
| 2.0 | 500 MB/s | 8 GB/s |
| 3.0 | cerca de 1 GB/s | cerca de 16 GB/s |
| 4.0 | cerca de 2 GB/s | cerca de 32 GB/s |
| 5.0 | cerca de 4 GB/s | cerca de 64 GB/s |
| 6.0 | cerca de 8 GB/s | cerca de 128 GB/s |

As gerações são compatíveis entre si, e a ligação funciona na velocidade do lado mais lento. Novas gerações continuam sendo publicadas.

> [!resolvido] Largura de um slot x4
> Um SSD usa um encaixe PCIe 3.0 com quatro pistas, a cerca de 1 GB/s cada.
> Taxa máxima aproximada: 4 × 1 GB/s = **4 GB/s** em cada sentido.

### Interfaces de armazenamento

Os discos e as unidades ópticas ligam-se à placa por interfaces próprias.

| Interface | Transmissão | Taxa máxima usual | Onde aparece |
| --- | --- | --- | --- |
| IDE, ATA ou PATA | Paralela | 133 MB/s | Computadores antigos |
| SATA I, II e III | Serial | 150, 300 e 600 MB/s | Computadores pessoais |
| SCSI | Paralela | até 640 MB/s | Servidores antigos |
| SAS | Serial | vários Gb/s | Servidores |

**IDE**, **ATA** e **PATA** designam, na prática de prova, a mesma família. O nome PATA (*Parallel ATA*) surgiu para diferenciá-la do **SATA** (*Serial ATA*), seu sucessor, de cabo mais fino. As taxas do SATA correspondem a 1,5, 3 e 6 gigabits por segundo no enlace.

O **SCSI** é um padrão tradicional de servidores, que encadeia vários dispositivos em um mesmo canal. O **SAS** (*Serial Attached SCSI*) é sua versão serial. Controladoras SAS costumam aceitar discos SATA, mas um disco SAS **não** funciona em porta SATA.

Há ainda o encaixe **M.2**, pequeno conector na própria placa. Ele recebe SSDs que podem usar o protocolo SATA ou o **NVMe**, que se comunica pelo PCI Express e é bem mais rápido.

> [!atencao] M.2 é formato, não velocidade
> Um SSD no encaixe **M.2** pode ser SATA, limitado a cerca de 600 MB/s, ou **NVMe**, muito mais veloz. O formato sozinho não define o desempenho.

## USB e outras portas

### USB

O **USB** (*Universal Serial Bus*) padronizou a ligação de periféricos. Suas características principais são:

- transmissão **serial**;
- ***Plug and Play***: o sistema reconhece o dispositivo conectado;
- ***hot swap*** ou *hot plug*: pode-se conectar e desconectar com o computador ligado;
- **fornecimento de energia** pelo mesmo cabo, em 5 volts no modo básico, com potências bem maiores no padrão *USB Power Delivery*;
- até **127 dispositivos** por controlador, com o uso de concentradores (*hubs*), que dividem a banda.

Os nomes das versões mudaram ao longo do tempo. A tabela reúne os valores nominais.

| Versão ou nome atual | Taxa nominal |
| --- | --- |
| USB 1.1 | 12 Mbps |
| USB 2.0 | 480 Mbps |
| USB 3.0 (USB 5Gbps) | 5 Gbps |
| USB 3.1 Gen 2 (USB 10Gbps) | 10 Gbps |
| USB 3.2 Gen 2x2 (USB 20Gbps) | 20 Gbps |
| USB4 | 40 Gbps, e 80 Gbps na versão 2.0 |

Um dispositivo de versão nova funciona em porta antiga compatível, na velocidade menor. Os conectores variam em formato: **Tipo A** (o retangular tradicional), **Tipo B** (comum em impressoras), as versões **Mini** e **Micro** e o **Tipo C**, reversível. O **Tipo C é um formato de conector**, não uma velocidade.

Para conviver com aparelhos diferentes, o USB prevê tipos de transferência: **de controle** (configuração), **por interrupção** (teclado e mouse, com resposta rápida), **isócrona** (áudio e vídeo contínuos) e **em massa** (*bulk*, grandes arquivos, sem prazo garantido).

> [!pegadinha] USB é serial e aceita conexão a quente
> Alternativas erradas dizem que o USB é paralelo, que exige reiniciar o computador ou que todo dispositivo dispensa *driver*. Muitos funcionam com controlador genérico, mas alguns pedem o do fabricante.

### Outras portas

A tabela seguinte apresenta portas que aparecem em alternativas.

| Porta | Uso principal |
| --- | --- |
| HDMI | Vídeo e áudio digitais |
| DisplayPort | Vídeo e áudio digitais |
| VGA | Vídeo analógico |
| DVI | Vídeo, digital ou analógico conforme o tipo |
| RJ-45 (Ethernet) | Rede com cabo |
| Thunderbolt | Dados, vídeo e energia em alta velocidade |
| FireWire (IEEE 1394) | Câmeras e equipamentos de áudio e vídeo, em desuso |
| PS/2 | Teclado e mouse antigos |
| Serial (RS-232) | Modems e equipamentos antigos |
| Paralela (LPT) | Impressoras antigas |

### Hubs, adaptadores e limites

Um **hub** USB multiplica as portas disponíveis, mas todos os dispositivos ligados a ele dividem a capacidade da porta de origem. Um disco externo e uma *webcam* no mesmo concentrador podem disputar banda, e aparelhos que consomem muita energia pedem um hub com fonte própria. O comprimento do cabo também tem limite: no USB 2.0, cada segmento chega a cerca de 5 metros, e as versões mais rápidas costumam exigir cabos mais curtos.

Um **adaptador** muda o formato do encaixe, como de DisplayPort para HDMI, porém não cria capacidade que a porta de origem não tem. O Thunderbolt, nas versões atuais, usa o conector **Tipo C**: o formato igual não garante que todo cabo ou porta ofereça os mesmos recursos. Antes de comprar um acessório, convém verificar o que a porta realmente suporta.

> [!exemplo] Escolhendo o cabo
> A técnica Lara quer levar imagem e som de um notebook até a televisão da sala de instrução com um só cabo. O HDMI atende. Com um cabo VGA, a imagem apareceria, mas o áudio precisaria de outra ligação.

## Instalar e configurar componentes

Montar ou ampliar um computador exige cuidados que também são conceitos de prova.

1. **Desligar** o equipamento e retirar o cabo de energia antes de abrir o gabinete.
2. Evitar a **descarga eletrostática**, tocando em uma superfície aterrada ou usando pulseira antiestática, e segurar as placas pelas bordas.
3. Encaixar o componente no soquete ou **slot** compatível, respeitando o sentido indicado pelos chanfros, sem forçar.
4. Fixar a peça e ligar os cabos de energia e de dados.
5. Ligar a máquina, conferir se o *firmware* reconhece o componente e instalar o **driver** no sistema operacional.

Componentes internos, como placas e módulos de memória, **não** são trocados com o computador ligado. Já dispositivos USB admitem conexão a quente.

O ***driver*** é o programa que permite ao sistema operacional controlar um dispositivo. Os drivers do **chipset** informam ao sistema como usar os controladores da própria placa. Com o ***Plug and Play***, o sistema detecta o hardware novo e procura o controlador adequado; quando não o encontra, recorre ao fornecido pelo fabricante. No Windows, o **Gerenciador de Dispositivos** lista os componentes e permite atualizar, reverter, desabilitar ou desinstalar drivers.

O próprio *firmware* da placa também recebe versões novas, em um procedimento chamado popularmente de **atualização de BIOS**. Ele corrige falhas e amplia a compatibilidade, mas uma interrupção no meio pode impedir a máquina de ligar. Por isso deve seguir as instruções do fabricante, com energia estável.

> [!atencao] Driver e firmware não são o mesmo
> O ***driver*** roda no **sistema operacional** e faz a comunicação com o dispositivo. O ***firmware*** fica gravado **no próprio equipamento** e funciona antes e independentemente do sistema.

### Diagnóstico na partida

Quando a máquina não completa a inicialização, o ponto em que ela para indica onde procurar a falha. A tabela relaciona sintomas comuns a causas prováveis.

| Sintoma | Causa provável |
| --- | --- |
| Nada acontece ao apertar o botão | Energia, fonte ou cabo |
| Bipes e tela preta | Falha detectada no POST, como memória mal encaixada |
| Aviso de ausência de unidade de boot | Ordem de inicialização errada ou disco não detectado |
| Data e hora reiniciadas | Bateria da placa fraca |
| Desligamentos após alguns minutos | Superaquecimento |

Os padrões de bipes variam entre fabricantes, de modo que o manual da placa é a referência para interpretá-los.

## Mapa da seção

A tabela reúne os pares de componente e função.

| Item | Essencial para a prova |
| --- | --- |
| Placa-mãe | Interliga e alimenta os componentes |
| *On-board* e *off-board* | Integrado à placa ou instalado à parte |
| BIOS ou UEFI | *Firmware* que inicia o computador |
| POST | Autoteste na partida |
| Setup | Programa de configuração |
| CMOS e bateria | Configuração e relógio |
| Chipset | Controla a comunicação na placa |
| PCI Express | Expansão serial em pistas |
| SATA e NVMe | Armazenamento |
| USB | Serial, *Plug and Play*, conexão a quente |

### Para fixar

- A placa-mãe interliga os componentes por barramentos e distribui energia.
- Recurso *on-board* é integrado; *off-board* é instalado à parte.
- A BIOS é um *firmware* em memória não volátil e executa antes do sistema operacional.
- O POST testa o hardware; o Setup configura a máquina.
- A bateria mantém o relógio e a memória de configuração CMOS.
- O chipset controla o fluxo de dados e define o que a placa suporta.
- Ponte norte atende memória e vídeo; ponte sul atende periféricos mais lentos.
- PCI Express, SATA e USB são barramentos seriais.
- IDE, ATA e PATA indicam a interface paralela antecessora do SATA.
- O USB permite conexão a quente, fornece energia e admite até 127 dispositivos.
