---
id: "informatica/perifericos-entrada-saida"
titulo: "Periféricos e dispositivos de entrada e saída"
objetivo: "Classificar os periféricos como de entrada, de saída ou híbridos e reconhecer as características de teclados, apontadores, impressoras, monitores e outros."
materias: ["informatica"]
base: [{"aula": "informatica/a14", "paginas": "19-43"}]
edital: ["geral:5.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-06"
fontes: ["Microsoft Learn, Portuguese (Brazil ABNT2) Keyboard e Portuguese (Brazil ABNT) Keyboard — https://learn.microsoft.com/en-us/globalization/keyboards/kbdbr_2 — consultado em 2026-11-24 (trechos de busca)"]
notas: "Tamanho em 50% da referência: o texto-fonte tem grande volume de questões comentadas e trechos repetidos."
---

Periféricos são os dispositivos que ligam o processador e a memória ao mundo externo. Eles recebem o que o usuário digita ou captura, mostram os resultados e trocam dados com outros equipamentos.

É o tema de hardware que mais rende questões diretas. A cobrança mais comum é classificar um dispositivo como de entrada, de saída ou de entrada e saída. Depois vêm os detalhes de teclado, mouse, impressora e monitor.

> [!objetivos]
> - Classificar os periféricos conforme o sentido do fluxo de dados.
> - Descrever teclados, dispositivos apontadores e equipamentos de captura.
> - Comparar os tipos de impressora e as unidades de resolução e velocidade.
> - Explicar pixel, resolução e tecnologias de monitor.

## Entrada, saída e dispositivos híbridos

As **operações de entrada e saída** (E/S, ou I/O, de *input/output*) são as trocas de dados entre o computador, formado por processador e memória, e o ambiente externo. O sentido do fluxo é visto sempre **do ponto de vista do computador**:

- **entrada**: o dado vai do meio externo para o computador;
- **saída**: o dado vai do computador para o meio externo;
- **entrada e saída** (híbrido ou misto): o dispositivo faz os dois caminhos.

O esquema abaixo representa esses três sentidos.

```mermaid Sentido dos dados em cada tipo de periférico
flowchart LR
  E[Entrada: teclado] --> C[Computador]
  C --> S[Saída: monitor]
  C <--> H[Híbrido: pendrive]
```

A tabela reúne os exemplos que mais aparecem.

| Entrada | Saída | Entrada e saída |
| --- | --- | --- |
| Teclado, mouse, *touchpad* | Monitor comum, projetor | Tela sensível ao toque |
| Scanner, leitor de código de barras | Impressora, *plotter* | Impressora multifuncional |
| Microfone, *webcam* | Caixas de som, fones | *Headset* (fone com microfone) |
| Mesa digitalizadora, leitor biométrico | Placa de vídeo | Modem, placa de rede |
| *Joystick* | Impressora 3D | *Pendrive*, disco externo, gravador de DVD |

Em muitas operações, como copiar arquivos grandes ou baixar dados, o processador passa boa parte do tempo esperando os periféricos. Diz-se então que o desempenho é **limitado por E/S**: o gargalo está no disco, na rede ou em outro dispositivo, e um processador mais rápido ajuda pouco.

> [!pegadinha] O que o usuário faz não define o tipo
> A *webcam* é usada em videoconferências, nas quais se vê e se é visto, mas ela só **capta** imagens: é dispositivo de entrada. Quem mostra a imagem dos outros participantes é o monitor. A classificação olha o que o aparelho faz, não a atividade em que ele é usado.

> [!bizu] Pergunte para onde vai o dado
> Se o dado **entra** no computador, é entrada; se **sai** para pessoas ou papel, é saída; se o mesmo aparelho faz as duas coisas, é híbrido.

> [!exemplo] A sala de situação
> Em uma central de comunicações, o operador digita no teclado e fala ao microfone (entradas). O mapa aparece em um painel projetado, e o alerta toca na caixa de som (saídas). O fone com microfone usado no atendimento é híbrido.

### Periféricos internos, externos e de armazenamento

Muita gente associa periférico a um aparelho que fica fora do gabinete. A posição física, porém, não é o critério principal. Há periféricos **externos**, como teclado e monitor, e dispositivos **internos**, como a placa de rede, a placa de som e a unidade de disco. Todos se comunicam com o processador e a memória por meio de controladores.

Os dispositivos de **armazenamento**, como disco rígido, SSD, *pendrive* e cartão de memória, também trocam dados nos dois sentidos. Por isso, em questões que oferecem apenas entrada, saída ou ambos, eles entram como **entrada e saída**. Algumas provas preferem uma categoria própria, de armazenamento: siga as opções que o enunciado apresentar.

Existem ainda dispositivos de **comunicação**, como modem e placa de rede, que ligam o computador a outros equipamentos. Quando a questão não cria essa categoria, eles também são híbridos.

> [!atencao] Processador e memória não são periféricos
> **Processador** e **memória principal** formam o núcleo do computador: são eles que os periféricos atendem. Uma alternativa que liste a memória RAM como dispositivo de entrada está errada.

## Teclado

O **teclado** é o principal dispositivo de entrada para digitar textos e comandos, por isso costuma ser chamado de unidade de entrada padrão. Cada tecla pressionada gera um código, que o sistema operacional traduz em um caractere ou em uma ação, conforme o idioma configurado.

### Padrões de disposição das letras

O padrão mais difundido é o **QWERTY**, nome formado pelas seis primeiras letras da fileira superior, lidas da esquerda para a direita. O padrão **Dvorak**, criado por August Dvorak, reposiciona as letras mais usadas em inglês para reduzir o movimento dos dedos, mas é pouco adotado.

No Brasil, os teclados seguem em geral o padrão QWERTY com os arranjos definidos pela Associação Brasileira de Normas Técnicas, conhecidos como **ABNT** e **ABNT2**.

A comparação abaixo mostra o que distingue esses nomes.

| Nome | O que indica | Observação |
| --- | --- | --- |
| QWERTY | Ordem das letras | Padrão mais usado no mundo |
| Dvorak | Ordem das letras alternativa | Pouco usado |
| ABNT | Arranjo brasileiro | Já traz a tecla Ç |
| ABNT2 | Arranjo brasileiro atualizado | Acrescenta a tecla AltGr |

A tecla **AltGr**, à direita da barra de espaço, aciona o terceiro símbolo impresso em algumas teclas, como ², ³, £, §, ª e º.

> [!pegadinha] Ç não é a diferença
> Os arranjos ABNT e ABNT2 têm a tecla **Ç**. A marca do ABNT2 citada nas provas é a **AltGr**. Também é falso afirmar que o teclado brasileiro "é Dvorak": ele é QWERTY.

### Grupos de teclas e conexões

Um teclado completo divide-se em grupos:

- **alfanumérico**: letras, números e sinais;
- **teclas de função**: F1 a F12, cujo efeito depende do programa (F1 costuma abrir a ajuda);
- **teclas modificadoras**: Shift, Ctrl, Alt e a tecla Windows, usadas em combinações;
- **navegação**: setas, Home, End, Page Up, Page Down, Insert e Delete;
- **teclado numérico**: bloco à direita, ativado por Num Lock.

Atalhos combinam teclas, como Ctrl + C para copiar e Ctrl + V para colar. Em teclados compactos, a tecla **Fn** ativa funções secundárias impressas nas teclas.

Quanto à ligação com o computador, os teclados atuais usam **USB** ou conexão sem fio, por receptor de rádio ou Bluetooth. Modelos antigos usavam os conectores redondos **DIN** e **PS/2** (também chamado de *mini-DIN*).

> [!atencao] Conector não é arranjo
> USB, PS/2 e DIN são **conectores**. QWERTY, Dvorak, ABNT e ABNT2 são **disposições de teclas**. Questões do tipo "exceto" misturam os dois grupos.

### Mecanismos de acionamento

Os teclados diferem também no mecanismo sob as teclas. No de **membrana**, uma camada flexível fecha o contato quando a tecla é pressionada; é barato e silencioso. No **mecânico**, cada tecla tem sua própria chave, o que aumenta a durabilidade e muda a sensação de digitação, a um custo maior. O **teclado virtual** é desenhado na tela e acionado por mouse ou toque, útil em celulares, em acessibilidade e em algumas páginas de banco.

O idioma configurado no sistema precisa corresponder ao arranjo físico. Se um teclado ABNT2 for configurado como inglês, os sinais e a cedilha saem trocados, embora o equipamento esteja em perfeito estado. A correção é feita nas configurações de idioma do sistema, escolhendo o layout certo.

## Dispositivos apontadores

Os sistemas com **interface gráfica**, baseada em janelas, ícones e menus, pedem um dispositivo que mova um ponteiro na tela e selecione itens. Esses são os **apontadores**.

### Mouse

O mouse converte o movimento da mão sobre uma superfície no movimento do ponteiro. Tem em geral dois botões e uma roda de rolagem. Na configuração padrão, o botão esquerdo seleciona e o direito abre o menu de contexto. Essa ordem pode ser invertida para canhotos.

As gerações se diferenciam pelo sensor:

- **de esfera** (mecânico): uma bola gira ao arrastar o aparelho e movimenta roletes internos; acumula sujeira;
- **óptico**: um LED ilumina a superfície e um sensor compara imagens sucessivas, sem peças móveis para o movimento;
- **a laser**: usa laser no lugar do LED, com maior sensibilidade e bom desempenho em mais tipos de superfície.

Existem modelos com fio (USB ou, nos antigos, PS/2) e sem fio. Entre os sem fio, o de **radiofrequência** usa um receptor próprio, em geral encaixado na porta USB e operando na faixa de 2,4 GHz. O de **Bluetooth** conecta-se ao receptor Bluetooth do computador, sem ocupar uma porta. Outros equipamentos na mesma faixa de frequência podem causar interferência.

A resolução do sensor é indicada em **dpi** ou **CPI**: quanto maior, mais o ponteiro anda para o mesmo deslocamento da mão.

### Outros apontadores

A tabela a seguir reúne os apontadores que aparecem como alternativas.

| Dispositivo | Como funciona |
| --- | --- |
| *Touchpad* ou *trackpad* | Superfície sensível ao toque, comum em notebooks |
| *Trackball* | Esfera na parte superior, girada com os dedos; o aparelho fica parado |
| *TrackPoint* | Pequeno botão direcional no meio do teclado |
| *Joystick* | Alavanca usada em jogos e em simuladores |
| Caneta óptica | Caneta que indica um ponto na própria tela compatível |
| Tela sensível ao toque | O dedo ou a caneta atua diretamente sobre a imagem |

> [!pegadinha] Touchpad e touchscreen
> O ***touchpad*** é uma superfície separada, que só recebe comandos: **entrada**. A ***touchscreen*** é a própria tela, que mostra imagem e recebe o toque: **entrada e saída**.

## Equipamentos de captura

Este grupo transforma elementos do mundo físico, como papel, imagem e som, em dados digitais. O processo de converter um sinal contínuo em números é a **digitalização**.

### Scanner e leitores

O **scanner** (digitalizador) faz a varredura de um documento: ilumina a folha, mede a luz refletida ponto a ponto e produz uma **imagem digital**. É dispositivo de entrada. Os modelos mais comuns são o **de mesa**, o **de mão** e o **de alimentação por folhas**, que puxa pilhas de documentos.

O resultado é uma imagem, mesmo quando a página só contém texto. Para obter texto editável, aplica-se o **OCR** (*Optical Character Recognition*, reconhecimento óptico de caracteres), programa que identifica as letras na imagem.

> [!exemplo] Do papel ao editor de texto
> O funcionário Rui digitaliza um ofício antigo. O scanner gera uma figura que não permite selecionar palavras. Depois de aplicar o OCR, o conteúdo vira texto, que pode ser corrigido em um editor. A conferência é necessária, porque o reconhecimento pode trocar caracteres parecidos.

Outros leitores de entrada são o de **código de barras**, o de **QR Code**, o de cartões e os **biométricos**, que captam características do corpo, como a impressão digital ou a face.

A qualidade da digitalização depende da **resolução**, indicada em dpi, e da **profundidade de cor**, a quantidade de bits usada em cada ponto. Maior resolução gera mais detalhes e arquivos maiores. Para um texto comum destinado ao OCR, costuma bastar uma resolução intermediária; ampliações de fotografias pedem valores mais altos.

O leitor de **código de barras** usa luz para ler a sequência de barras claras e escuras e a entrega como se fosse digitada. O **QR Code** é um código em duas dimensões, lido por câmeras. A **biometria** compara uma característica do usuário com um registro guardado, e serve para autenticar o acesso a aparelhos e salas.

### Mesa digitalizadora

A **mesa digitalizadora** é uma superfície sobre a qual se desenha com uma caneta própria. A posição da caneta é convertida em **pares de coordenadas** (x, y), e muitos modelos registram também a pressão aplicada. É muito usada em desenho, ilustração e projetos. Os modelos sem tela são dispositivos de entrada.

### Webcam e microfone

A **webcam** é uma câmera ligada ou integrada ao computador, que capta fotos e vídeo. O **microfone** capta vibrações sonoras e as converte em sinal elétrico, que a placa de som digitaliza. Ele é usado em gravações, comandos de voz e chamadas pela internet com a tecnologia **VoIP** (voz sobre IP). Os dois são dispositivos de **entrada**.

Na câmera, a qualidade é descrita pela resolução, em pixels ou megapixels, e pela quantidade de **quadros por segundo** (fps). No microfone, importam a sensibilidade e o direcionamento: alguns captam sons de todos os lados, outros privilegiam a fonte à frente e reduzem o ruído do ambiente. Muitos notebooks trazem câmera e microfone **integrados**, e o sistema operacional permite controlar quais programas podem usá-los, uma medida de privacidade.

## Impressoras e plotters

A **impressora** é um dispositivo de saída que registra textos e imagens em papel ou outro suporte. O resultado em papel é chamado de **cópia impressa** (*hard copy*). Divide-se em duas famílias: as de **impacto**, que batem contra uma fita com tinta, e as **sem impacto**, que formam a imagem por tinta, pó ou calor.

O mapa a seguir organiza os principais tipos.

```mermaid Tipos de impressora por forma de impressão
flowchart TD
  I[Impressoras] --> A[Com impacto]
  I --> B[Sem impacto]
  A --> M[Matricial]
  A --> G[Margarida e de linha]
  B --> J[Jato de tinta]
  B --> L[Laser e LED]
  B --> T[Térmica]
```

### Matricial

A **impressora matricial** tem uma cabeça com **agulhas** que batem contra uma fita entintada. Os pontos formam os caracteres. Como há impacto, ela imprime em várias vias de uma vez, com papel carbonado ou autocopiativo, e usa formulário contínuo. É barulhenta e tem baixa resolução, mas o custo por página é baixo. A velocidade costuma ser medida em **cps** (caracteres por segundo).

A **impressora de margarida** também é de impacto, mas usa uma roda com caracteres já moldados, como uma máquina de escrever. Ficou obsoleta.

### Jato de tinta

A impressora **jato de tinta** lança gotículas de tinta líquida sobre o papel por meio de orifícios na cabeça de impressão, que se move de um lado a outro. Há dois princípios de disparo:

- **térmico**: um aquecimento rápido forma uma bolha que expulsa a gota;
- **piezoelétrico**: um cristal se deforma com a corrente elétrica e empurra a tinta.

As coloridas combinam ciano (*cyan*), magenta, amarelo (*yellow*) e preto (*key*), o padrão **CMYK**. Podem usar cartuchos ou tanques de tinta. São silenciosas e reproduzem bem fotos. Os modelos de cartucho costumam ter preço de compra baixo e custo por página alto; os de tanque reduzem esse custo.

Problemas comuns são bicos entupidos, falhas de alinhamento e atolamento. O próprio equipamento oferece rotinas de **autoteste**, limpeza e alinhamento das cabeças.

### Laser e LED

A impressora **a laser** funciona como uma copiadora. Um feixe de laser desenha a página em um **cilindro fotossensível** carregado eletricamente. O **toner**, um pó fino que contém plástico e pigmento, adere às áreas marcadas, passa para o papel e é fixado pelo **fusor**, com calor e pressão. A impressora **LED** segue o mesmo processo, trocando o feixe de laser por uma fileira de LEDs.

A sequência resume o processo.

```mermaid Etapas da impressão a laser
flowchart LR
  C[Carregar cilindro] --> E[Expor com laser]
  E --> T[Aplicar toner]
  T --> P[Transferir ao papel]
  P --> F[Fundir com calor]
```

Esse processo oferece boa qualidade de texto, alta velocidade e custo por página geralmente menor que o do jato de tinta de cartucho, o que a torna comum em escritórios. O preço de compra costuma ser maior. Há modelos monocromáticos e coloridos.

> [!bizu] Cada tecnologia, um material
> **Matricial** usa **fita** e agulhas; **jato de tinta** usa tinta **líquida**; **laser** usa **toner** em pó e fusor; **térmica** usa **calor**.

### Térmica, multifuncional e 3D

A **impressora térmica** usa calor. Na forma direta, aquece um papel sensível, como o de comprovantes de caixa eletrônico e cupons, que desbota com o tempo. Na transferência térmica, o calor passa a tinta ou cera de uma fita (*ribbon*) para o suporte, como em etiquetas.

A **multifuncional** reúne impressora, scanner e copiadora no mesmo aparelho, às vezes com fax. Como também digitaliza, é classificada como dispositivo de **entrada e saída**.

A **impressora 3D** constrói objetos depositando ou solidificando material em camadas, a partir de um modelo digital. Como produz um objeto físico a partir de dados do computador, é tratada como dispositivo de saída.

> [!pegadinha] Multifuncional não é só saída
> A impressora comum é dispositivo de **saída**. A **multifuncional** é de **entrada e saída**, pois o scanner embutido envia dados ao computador.

### Plotter

O ***plotter*** é um dispositivo de **saída** para impressões em **grande formato**, como plantas arquitetônicas, mapas e projetos de engenharia. Os modelos clássicos desenham linhas contínuas com canetas; os atuais usam em geral jato de tinta sobre bobinas largas. Há ainda os de recorte, que cortam adesivos e outros materiais.

### Resolução e velocidade de impressão

A **resolução** é medida em **dpi** (*dots per inch*), ou **ppp** (pontos por polegada). Quanto maior, mais detalhes. A **velocidade** é medida em **ppm** (páginas por minuto) nas jato de tinta e laser, e em **cps** ou linhas por minuto em equipamentos de impacto.

A tabela mostra o que cada sigla mede.

| Sigla | Mede | Maior valor significa |
| --- | --- | --- |
| dpi ou ppp | Resolução | Mais detalhes |
| ppm | Páginas por minuto | Mais rapidez |
| cps | Caracteres por segundo | Mais rapidez |
| lpm | Linhas por minuto | Mais rapidez |

> [!resolvido] Largura de uma foto impressa
> Uma imagem tem 3.000 pixels de largura e será impressa a 300 pixels por polegada.
> Largura em polegadas: 3.000 / 300 = **10 polegadas**.
> Como uma polegada mede 2,54 cm, isso equivale a **25,4 cm**.

## Monitores e vídeo

O **monitor** é o dispositivo de saída padrão: apresenta as imagens geradas pelo adaptador de vídeo. Se a tela for sensível ao toque, passa a ser de entrada e saída. O **projetor** amplia a imagem sobre uma superfície e é dispositivo de saída.

### Cores e pixels

Telas **emitem luz** e usam o sistema **RGB** (*red, green, blue*: vermelho, verde e azul). Impressoras depositam pigmentos e usam o **CMYK**. Misturar as três luzes no máximo produz branco; a ausência delas produz preto.

O **pixel** (de *picture element*) é o menor elemento de uma imagem digital ao qual se atribui uma cor. A tela é uma grade de pixels, e cada um é formado por **subpixels** vermelho, verde e azul. Com 256 níveis por cor, ou 8 bits cada, são 24 bits por pixel:

    256 × 256 × 256 = 16.777.216 cores

### Resolução, densidade e outras medidas

A **resolução** é a quantidade de pixels na horizontal e na vertical, como 1920 × 1080. Em uma mesma tela, aumentar a resolução deixa ícones e textos menores e aumenta a área útil de trabalho. Em telas de matriz fixa, como as LCD, a imagem fica mais nítida na **resolução nativa**.

A tabela traz as resoluções na proporção 16:9.

| Nome comercial | Resolução em pixels |
| --- | --- |
| HD | 1280 × 720 |
| Full HD | 1920 × 1080 |
| Quad HD (QHD) | 2560 × 1440 |
| 4K (Ultra HD) | 3840 × 2160 |
| 8K (Ultra HD) | 7680 × 4320 |

> [!resolvido] Quantos pixels há em Full HD e em 4K
> Full HD: 1920 × 1080 = 2.073.600 pixels, cerca de 2 megapixels.
> 4K: 3840 × 2160 = 8.294.400 pixels.
> A tela 4K dobra a largura e a altura e, por isso, tem **quatro vezes** mais pixels.

Outras características cobradas:

- **tamanho**: medido na **diagonal** da tela, em polegadas (uma tela de 24 polegadas tem cerca de 61 cm);
- ***dot pitch*** (ou *pixel pitch*): distância entre pontos ou pixels vizinhos; **quanto menor, melhor** a nitidez;
- **taxa de atualização**: quantas vezes por segundo a imagem é redesenhada, em hertz (Hz);
- **tempo de resposta**: tempo que um pixel leva para mudar de cor, em milissegundos; quanto menor, menos rastro;
- **contraste**: relação entre o branco mais claro e o preto mais escuro;
- **proporção**: relação entre largura e altura, como 16:9.

> [!pegadinha] Menor ou maior
> Para **resolução**, taxa de atualização e contraste, valores maiores são melhores. Para ***dot pitch*** e **tempo de resposta**, valores **menores** são melhores.

### Tecnologias de tela

A comparação seguinte vai do tubo aos painéis atuais.

| Tecnologia | Como forma a imagem | Característica |
| --- | --- | --- |
| CRT (tubo de raios catódicos) | Feixe de elétrons atinge fósforo | Volumoso e de alto consumo |
| Plasma | Gás ionizado em pequenas células | Fino, para telas grandes; saiu de linha |
| LCD | Cristal líquido controla a luz de fundo | Fino e econômico |
| TFT (matriz ativa) | LCD com um transistor por subpixel | Melhor imagem e resposta que a matriz passiva |
| LED | LCD com luz de fundo de LEDs | Mais fino e econômico que o de lâmpadas fluorescentes |
| OLED | Cada pixel orgânico emite a própria luz | Preto profundo e alto contraste |

> [!pegadinha] Monitor LED ainda é LCD
> O monitor vendido como **LED** é, em geral, um painel de **cristal líquido** iluminado por LEDs. No **OLED**, os próprios pixels emitem luz e não há luz de fundo. E o CRT é a tecnologia **antiga**, não a substituta.

### Placa de vídeo

A **placa de vídeo** (adaptador gráfico) gera o sinal de imagem enviado ao monitor. Costuma ser listada entre os dispositivos de saída. Seu processador é a **GPU** (*Graphics Processing Unit*, unidade de processamento gráfico).

A solução gráfica pode ser:

| Aspecto | Integrada (*on-board*) | Dedicada (*off-board*) |
| --- | --- | --- |
| Onde fica | No processador ou na placa-mãe | Placa própria encaixada em um slot |
| Memória | Compartilha a memória RAM | Memória própria de vídeo (VRAM) |
| Desempenho e custo | Menores | Maiores |
| Uso típico | Escritório e navegação | Jogos, edição de vídeo e modelagem |

Placas dedicadas atuais encaixam-se no slot **PCI Express**. Em computadores antigos, o encaixe criado para vídeo era o **AGP** (*Accelerated Graphics Port*). A imagem segue para o monitor por saídas como **VGA** (analógica), **DVI**, **HDMI** e **DisplayPort**; as duas últimas levam também áudio.

### Projetor

O **projetor** (ou *datashow*, como é chamado no dia a dia) recebe o sinal de vídeo do computador e o amplia sobre uma tela ou parede. É dispositivo de **saída**, mesmo que a conversa na sala dependa dele. O fato de receber um sinal não o torna de entrada, porque a classificação considera o fluxo em relação ao computador.

As tecnologias mais citadas são a **LCD**, em que a luz atravessa pequenos painéis de cristal líquido, e a **DLP**, que a reflete em um conjunto de microespelhos. O brilho é medido em **lúmens**: quanto maior, melhor a projeção em salas claras.

O computador pode ser configurado para **duplicar** a mesma imagem na tela e no projetor ou para **estender** a área de trabalho, usando cada um como uma tela independente. No Windows, o atalho com a tecla Windows e a letra P abre essas opções.

## Comunicação, áudio e unidades de disco

### Modem e placa de rede

O **modem** (de **mo**dulador e **dem**odulador) adapta os sinais do computador ao meio de transmissão. **Modular** é converter o sinal digital em um sinal próprio para o canal; **demodular** é o caminho inverso. No acesso discado, o sinal trafegava como som analógico pela linha telefônica. Há modems para ADSL, para TV a cabo, para redes móveis (muitas vezes em formato USB) e equipamentos de fibra óptica que fazem papel semelhante. Muitos aparelhos domésticos reúnem modem e **roteador**, que distribui a conexão entre vários dispositivos.

Como envia e recebe dados, o modem é dispositivo de **entrada e saída**. A **placa de rede**, com ou sem fio, também é.

### Caixas de som e fones

As **caixas de som** e os **fones de ouvido** convertem o sinal elétrico em som: são dispositivos de **saída**. A **placa de som** faz a conversão entre sinais digitais e analógicos, tanto na reprodução quanto na captura. O ***headset***, que une fones e microfone, atua nos dois sentidos.

O som de um conjunto de caixas é descrito pela **potência**, em watts, e pela quantidade de canais. A notação 2.1 indica duas caixas laterais e um *subwoofer*, caixa destinada aos graves; 5.1 acrescenta caixas central e traseiras. Fones e caixas podem ser ligados por conector de áudio, USB ou Bluetooth, sem mudar a sua classificação como saída.

### Drive e driver

O ***drive*** é o equipamento que lê ou grava uma mídia, como a unidade de CD, DVD ou Blu-ray. Uma unidade que só **lê** discos funciona como entrada; um **gravador** lê e escreve, sendo de entrada e saída.

O ***driver*** é outra coisa: um **software** que faz a ponte entre o sistema operacional e um dispositivo específico. Impressoras, placas de vídeo e o próprio *drive* dependem de drivers.

> [!pegadinha] Uma letra muda tudo
> **Drive** é **hardware** (a unidade física). **Driver** é **software** (o programa de controle). Questões trocam um pelo outro.

### Tablet

O ***tablet*** é um computador portátil em forma de prancheta, operado principalmente por **tela sensível ao toque**, com dedos ou caneta. A tela recebe os comandos e mostra os resultados, por isso é de entrada e saída. Seus dados ficam em **memória flash**, que não se apaga sem energia.

## Como resolver questões de classificação

As questões costumam listar vários aparelhos e pedir o conjunto que contém só entradas, só saídas ou um híbrido. Um método rápido evita erros:

1. identifique o **dado principal** que o aparelho movimenta, como texto, imagem ou som;
2. veja o **sentido** em relação ao computador;
3. procure funções combinadas, como imprimir e digitalizar;
4. elimine a alternativa que tiver **um único** item fora da categoria pedida.

O fluxo seguinte organiza essa decisão.

```mermaid Decisão sobre o tipo de periférico
flowchart TD
  A[Envia dados ao computador?] -->|Sim| B{Também recebe?}
  A -->|Não| S[Saída]
  B -->|Sim| H[Entrada e saída]
  B -->|Não| E[Entrada]
```

> [!resolvido] Uma lista para analisar
> Enunciado: entre microfone, projetor, multifuncional e *plotter*, quais são apenas de saída?
> Microfone capta som: entrada. Multifuncional imprime e digitaliza: entrada e saída.
> Projetor e *plotter* só apresentam resultados: **são os dois de saída**.

O mesmo raciocínio resolve itens sobre equipamentos pouco comuns. Se o aparelho mede ou captura algo do ambiente, como um sensor ou um leitor, é entrada. Se produz um efeito percebido pelo usuário, como luz, som ou papel, é saída. Alguns controles de jogos vibram em resposta ao programa e, nesse caso, atuam também na saída; a questão, porém, costuma tratá-los como dispositivos de entrada.

## Mapa da seção

A tabela resume a classificação e a marca de cada grupo.

| Dispositivo | Classificação | Palavra-chave |
| --- | --- | --- |
| Teclado | Entrada | QWERTY, ABNT2, AltGr |
| Mouse e *touchpad* | Entrada | Ponteiro |
| Scanner | Entrada | Digitalização e OCR |
| Mesa digitalizadora | Entrada | Coordenadas |
| *Webcam* e microfone | Entrada | Imagem e som |
| Impressora | Saída | dpi e ppm |
| Multifuncional | Entrada e saída | Imprime e digitaliza |
| *Plotter* | Saída | Grande formato |
| Monitor | Saída | Pixel e resolução |
| Tela sensível ao toque | Entrada e saída | *Touchscreen* |
| Modem | Entrada e saída | Modulação |
| Caixa de som | Saída | Áudio |

### Para fixar

- A classificação em entrada ou saída é feita do ponto de vista do computador.
- Scanner, *webcam*, microfone e mesa digitalizadora são dispositivos de entrada.
- Multifuncional, tela sensível ao toque, modem e *pendrive* são de entrada e saída.
- ABNT e ABNT2 têm a tecla Ç; a AltGr caracteriza o ABNT2.
- Matricial usa agulhas; jato de tinta, tinta líquida; laser, toner e fusor.
- Resolução de impressão mede-se em dpi; velocidade, em ppm ou cps.
- Telas usam RGB; impressoras coloridas usam CMYK.
- Quanto menor o *dot pitch* e o tempo de resposta, melhor a imagem.
- *Drive* é equipamento; *driver* é programa.
