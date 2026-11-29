---
id: "informatica/memorias"
titulo: "Memória principal: RAM, cache e ROM"
objetivo: "Classificar as memórias do computador e distinguir RAM, cache e ROM quanto à volatilidade, velocidade, capacidade e função."
materias: ["informatica"]
base: [{"aula": "informatica/a14", "paginas": "83-100"}]
edital: ["geral:5.3"]
prerequisitos: ["informatica/hardware-conceitos-bases"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-06"
fontes: ["JEDEC, Main Memory: DDR SDRAM, HBM — https://www.jedec.org/category/technology-focus-area/main-memory-ddr-sdram — consultado em 2026-11-24 (trechos de busca)", "Microsoft Learn, Introduction to the page file — https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/introduction-to-the-page-file — consultado em 2026-11-24 (trechos de busca)"]
notas: "Tamanho próximo de 50% da referência: o texto-fonte repete conceitos e traz muitas questões comentadas e analogias. A seção ensina DDR5, ausente no texto-fonte."
---

A memória é onde o computador guarda os programas e os dados de que precisa. Há vários tipos, com velocidades, preços e capacidades muito diferentes, e cada um ocupa um lugar no funcionamento da máquina.

É um dos assuntos de hardware mais cobrados. As questões perguntam o que se perde quando a energia acaba, para que serve a *cache*, o que significa cada sigla da família ROM e como as memórias se comparam.

> [!objetivos]
> - Classificar memórias quanto à volatilidade, ao acesso e à hierarquia.
> - Descrever a memória RAM e as diferenças entre DRAM e SRAM.
> - Explicar a função e os níveis da memória *cache*.
> - Diferenciar ROM, PROM, EPROM, EEPROM e memória *flash*.
> - Reconhecer o que é memória virtual.

## Como a memória é organizada

Uma memória é um conjunto enorme de posições, cada uma identificada por um número, o **endereço**. Em geral, cada endereço guarda um byte. O processador faz dois tipos de operação:

- **leitura**: informa o endereço e recebe o conteúdo, que continua gravado;
- **escrita** (gravação): informa o endereço e o novo conteúdo, que substitui o anterior.

Três barramentos participam: o de **endereços** diz onde, o de **dados** transporta o conteúdo e o de **controle** indica se é leitura ou escrita.

Para comparar memórias, observam-se quatro características.

| Característica | Pergunta que responde |
| --- | --- |
| Capacidade | Quanto cabe? |
| Tempo de acesso | Quanto demora para entregar um dado? |
| Volatilidade | O conteúdo se mantém sem energia? |
| Custo por bit | Quanto custa cada unidade armazenada? |

Nenhuma tecnologia é a melhor nas quatro ao mesmo tempo. A memória muito rápida é cara e pequena; a muito grande é lenta. Por isso o computador **combina** vários tipos.

> [!exemplo] A mesa e o arquivo
> Em uma seção administrativa, o que está sobre a mesa é alcançado na hora, mas cabe pouco. O arquivo no fim do corredor guarda muito, porém exige deslocamento. A RAM e a *cache* fazem o papel da mesa; o disco, o do arquivo.

### Capacidade e endereços

A capacidade total depende da quantidade de endereços e do que cada um guarda. Com **n** linhas de endereço, existem 2ⁿ posições possíveis. Uma memória com 16 linhas, em que cada posição armazena um byte, tem 2¹⁶ = 65.536 bytes, ou 64 KB. Acrescentar uma única linha dobra o número de posições. Essa relação explica por que processadores antigos, com poucos bits de endereço, não conseguiam usar grandes quantidades de memória, mesmo que houvesse espaço físico para instalar mais módulos na placa.

A capacidade se expressa em bytes e múltiplos. É comum encontrar RAM em gigabytes, *cache* em kilobytes ou megabytes e o chip de *firmware* em poucos megabytes. Ao comparar duas especificações, converta antes os valores para a mesma unidade, para não julgar maior um número que apenas está escrito em uma unidade bem menor do que a outra.

## Classificações das memórias

### Volatilidade

A principal pergunta sobre qualquer memória é se ela conserva o conteúdo sem energia.

- **Volátil**: precisa de energia para manter os dados; ao desligar, tudo se perde. Exemplos: registradores, *cache* e RAM.
- **Não volátil**: mantém os dados sem energia. Exemplos: ROM, memória *flash*, disco rígido, SSD e discos ópticos.

Por exemplo, a agente Renata redige um relatório e ainda não salvou o arquivo quando falta luz: o texto estava apenas na RAM, volátil, e se perde. O que já havia sido gravado no disco permanece.

### Forma de acesso

No **acesso sequencial**, é preciso percorrer os dados em ordem até chegar ao desejado, como em uma fita magnética. No **acesso aleatório** (ou direto), qualquer posição pode ser alcançada diretamente, em tempo praticamente igual para todas. A RAM e a ROM são de acesso aleatório. Em discos, fala-se em acesso direto: vai-se à região desejada, mas o tempo varia com a posição.

### Primária e secundária

A **memória primária** é a que o processador acessa de forma direta para executar programas: RAM, *cache* e, em geral, a ROM. A **memória secundária** guarda grandes volumes de forma permanente, como discos e SSDs; seus dados precisam ser levados à RAM antes de serem processados. Os **registradores** ficam dentro do processador e são o topo da hierarquia.

A figura representa essa pirâmide.

```svg Pirâmide da hierarquia de memórias
<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif">
<polygon points="260,20 340,20 366,75 234,75" fill="#d4301f"/>
<polygon points="232,80 368,80 394,135 206,135" fill="#d9640f"/>
<polygon points="204,140 396,140 422,195 178,195" fill="#e9a90c"/>
<polygon points="176,200 424,200 450,255 150,255" fill="#2563eb"/>
<polygon points="148,260 452,260 478,315 122,315" fill="#5b6778"/>
<text x="300" y="53" text-anchor="middle" font-size="13" fill="#ffffff">Registradores</text>
<text x="300" y="113" text-anchor="middle" font-size="14" fill="#ffffff">Cache</text>
<text x="300" y="173" text-anchor="middle" font-size="14" fill="#0e1b2e">RAM</text>
<text x="300" y="233" text-anchor="middle" font-size="14" fill="#ffffff">SSD e disco rígido</text>
<text x="300" y="293" text-anchor="middle" font-size="14" fill="#ffffff">Fitas, discos ópticos e nuvem</text>
<text x="10" y="30" font-size="13" fill="#0e1b2e">Mais rápida</text>
<text x="10" y="48" font-size="13" fill="#0e1b2e">Mais cara por bit</text>
<text x="590" y="290" text-anchor="end" font-size="13" fill="#0e1b2e">Maior</text>
<text x="590" y="308" text-anchor="end" font-size="13" fill="#0e1b2e">capacidade</text>
</svg>
```

Quanto mais alto na pirâmide, maior a velocidade e o custo por bit, e menor a capacidade.

> [!pegadinha] Primária não é sinônimo de RAM
> A RAM costuma ser chamada de **memória principal**, e a categoria **primária** é mais ampla: inclui também a *cache* e a ROM. Muitas questões, porém, usam "principal" e "primária" como equivalentes; leia o conjunto das alternativas.

## Memória RAM

### Função

A **RAM** (*Random Access Memory*, memória de acesso aleatório) é a memória de trabalho do computador. Nela ficam o sistema operacional, os programas abertos e os dados em uso. É de **leitura e escrita** e **volátil**.

Quando se abre um programa, ele é copiado do armazenamento secundário para a RAM, de onde o processador o executa. Se a quantidade de RAM for insuficiente para as tarefas, o sistema passa a trocar dados com o disco e fica lento. Por isso, ampliar a RAM costuma melhorar o desempenho de máquinas sobrecarregadas, até o limite em que ela deixa de ser o gargalo.

> [!atencao] RAM não é armazenamento
> Um computador com "8 GB de memória e 512 GB de SSD" tem 8 GB de **RAM** (volátil, de trabalho) e 512 GB de **armazenamento** (permanente). Arquivos salvos não ficam guardados na RAM.

### Módulos

A RAM é vendida em **módulos**, os "pentes", encaixados em *slots* da placa-mãe. Dois formatos físicos aparecem nas provas:

- **SIMM** (*Single Inline Memory Module*): os contatos dos dois lados são ligados entre si, formando uma única linha de sinais; barramento de 32 bits nos modelos finais; obsoleto;
- **DIMM** (*Dual Inline Memory Module*): os contatos de cada lado são independentes; barramento de 64 bits; é o padrão atual.

Notebooks usam a versão compacta **SO-DIMM**. Em muitos modelos finos, a memória vem soldada e não pode ser ampliada.

Placas com **canal duplo** (*dual channel*) permitem que dois módulos sejam acessados em paralelo, aumentando a taxa de transferência. Convém usar pares de módulos iguais, nos encaixes indicados no manual.

### Quanto instalar e como conferir

A quantidade útil de RAM depende de três limites: o que a **placa-mãe** aceita, o que o **processador** consegue endereçar e o que o **sistema operacional** suporta. Um sistema de 32 bits endereça cerca de 4 GB, de modo que instalar mais que isso não traz ganho nele. O Windows 11, de 64 bits, tem como requisito mínimo 4 GB, e o uso com muitos programas pede mais.

No Windows, o **Gerenciador de Tarefas**, na guia Desempenho, mostra a memória instalada, a quantidade em uso e a velocidade dos módulos. Para verificar defeitos, há a ferramenta **Diagnóstico de Memória do Windows**, que reinicia o computador e testa a RAM.

Sinais de problema em um módulo incluem **bipes** na partida, travamentos, reinicializações e telas de erro. Antes de condenar a peça, desliga-se o equipamento, retira-se e reencaixa-se o módulo até as travas fecharem, e testa-se um pente por vez.

> [!resolvido] Ampliação de memória
> Um computador tem dois *slots*, um com 4 GB e outro livre; a placa aceita até 16 GB e módulos DDR4.
> Instalando um segundo módulo DDR4 de 4 GB, o total passa a 8 GB e ativa-se o canal duplo, se a placa o oferecer.
> Um pente **DDR5** não serviria, e **32 GB** ultrapassariam o limite informado pela placa.

### Frequência e latência

Duas medidas aparecem nas etiquetas dos módulos. A **taxa de transferência**, em MT/s, indica quantas transferências são feitas por segundo. A **latência**, muitas vezes indicada pela sigla **CL**, é o número de ciclos entre o pedido e o início da resposta. Taxa maior e latência menor favorecem o desempenho. Quando módulos de velocidades diferentes são combinados e a placa os aceita, o conjunto costuma operar na velocidade do **mais lento**.

### Dinâmica e estática

Há duas tecnologias principais de RAM.

A **DRAM** (RAM dinâmica) guarda cada bit em um **capacitor** associado a um transistor. O capacitor perde carga aos poucos, de modo que a memória precisa ser **recarregada** periodicamente (*refresh*). É compacta e barata, e por isso forma a memória principal.

A **SRAM** (RAM estática) guarda cada bit em um circuito de vários transistores, um ***flip-flop***, que mantém o valor enquanto houver energia, **sem recarga**. É muito mais rápida, porém ocupa mais espaço e custa mais. É usada na *cache*.

A comparação resume as diferenças.

| Característica | DRAM | SRAM |
| --- | --- | --- |
| Célula | Capacitor e transistor | Vários transistores |
| Precisa de *refresh* | Sim | Não |
| Velocidade | Menor | Maior |
| Custo por bit | Menor | Maior |
| Densidade | Alta | Baixa |
| Uso típico | Memória principal | *Cache* |
| Volátil | Sim | Sim |

> [!pegadinha] Estática também é volátil
> "Estática" quer dizer que **não precisa de recarga**, e não que guarda dados sem energia. Desligado o computador, **SRAM e DRAM perdem o conteúdo**.

Um atalho: a **D**RAM é **d**inâmica e **d**epende de recarga; a SRAM, rápida, fica na *cache*.

### SDRAM e família DDR

A **SDRAM** (*Synchronous DRAM*) trabalha sincronizada com o *clock* do barramento, de modo que o controlador sabe quando os dados estarão disponíveis. A versão **SDR** (*Single Data Rate*) faz uma transferência por ciclo. A **DDR** (*Double Data Rate*) faz **duas** transferências por ciclo, aproveitando a subida e a descida do sinal.

A família evoluiu em gerações, cada uma com maiores taxas e, em geral, menor tensão.

| Geração | Tensão nominal | Taxas típicas (MT/s) |
| --- | --- | --- |
| DDR | 2,5 V | 200 a 400 |
| DDR2 | 1,8 V | 400 a 800 |
| DDR3 | 1,5 V | 800 a 1.600 |
| DDR4 | 1,2 V | 1.600 a 3.200 |
| DDR5 | 1,1 V | 4.800 ou mais |

A sigla **MT/s** indica milhões de transferências por segundo. O padrão DDR5 foi publicado em 2020 e continua recebendo atualizações.

As gerações **não são compatíveis** entre si: o entalhe do módulo fica em posição diferente, e a placa-mãe aceita apenas o tipo para o qual foi projetada.

> [!resolvido] Taxa de um módulo
> Um módulo DDR4 de 3.200 MT/s tem barramento de 64 bits. Qual é a taxa máxima?
> 64 bits = 8 bytes por transferência. 3.200 milhões × 8 bytes = 25.600 milhões de bytes por segundo.
> Resultado: **25,6 GB/s**, valor teórico de um canal.

> [!atencao] Não se misturam gerações
> Um pente **DDR4** não funciona em *slot* **DDR3** ou **DDR5**. Antes de comprar, confira o tipo, a capacidade máxima e as frequências aceitas pela placa.

### Paridade e correção

Alguns módulos, voltados a servidores, trazem **ECC** (*Error-Correcting Code*), mecanismo que detecta e corrige erros simples de bits. Computadores domésticos geralmente usam memória sem ECC.

## Memória cache

### Para que serve

O processador é muito mais rápido que a RAM. Se precisasse esperar a memória principal a cada instrução, ficaria ocioso. A ***cache*** é uma memória pequena e muito rápida, normalmente do tipo **SRAM**, posicionada logicamente **entre o processador e a RAM**. Ela mantém cópias das instruções e dos dados usados com mais frequência ou que provavelmente serão usados em seguida.

O funcionamento aproveita o fato de os programas repetirem acessos e usarem posições vizinhas. Ao buscar uma informação, o controlador traz um bloco inteiro, antecipando os próximos pedidos.

- **Acerto** (*hit*): o dado está na *cache* e é entregue rapidamente.
- **Falha** (*miss*): o dado não está lá; busca-se no nível seguinte e, por fim, na RAM.

O fluxo abaixo mostra a procura.

```mermaid Procura de um dado nos níveis de memória
flowchart TD
  A[Processador pede um dado] --> L1{Está na L1?}
  L1 -->|Não| L2{Está na L2?}
  L2 -->|Não| L3{Está na L3?}
  L3 -->|Não| R[Busca na RAM]
  L1 -->|Sim| E[Entrega ao processador]
  L2 -->|Sim| E
  L3 -->|Sim| E
```

> [!resolvido] Tempo médio de acesso
> Em um exemplo simplificado, a *cache* responde em 2 ns e a RAM em 60 ns. A taxa de acerto é de 90%; nas falhas, o tempo é o da RAM.
> Tempo médio = 0,90 × 2 + 0,10 × 60 = 1,8 + 6 = **7,8 ns**.
> Quanto maior a taxa de acerto, mais o tempo médio se aproxima do da *cache*.

### Por que a cache funciona

Os programas não acessam a memória ao acaso. Existem dois padrões, chamados de **localidade**:

- **localidade temporal**: o que foi usado há pouco provavelmente será usado de novo, como a variável de um contador repetido;
- **localidade espacial**: posições vizinhas às usadas tendem a ser pedidas em seguida, como os itens de uma lista.

Ao trazer um **bloco** de posições e conservar os mais recentes, a *cache* atende à maior parte dos pedidos sem ir à RAM. O controle é feito pelo próprio hardware: o usuário e o programa não precisam mandar copiar nada.

Quando o processador **escreve** um dado, a memória principal também precisa ser atualizada. Há duas formas de fazer isso: gravar imediatamente nos dois lugares (*write-through*) ou atualizar a RAM só mais tarde, quando o bloco sai da *cache* (*write-back*). A primeira é mais simples e mantém as cópias iguais; a segunda reduz o tráfego.

### Níveis

Os processadores organizam a *cache* em níveis. Quanto **menor o número**, mais perto do núcleo, mais rápida e menor.

| Nível | Posição usual | Capacidade típica | Velocidade |
| --- | --- | --- | --- |
| L1 | Dentro de cada núcleo | Dezenas a centenas de KB | A maior |
| L2 | Junto de cada núcleo ou grupo | Centenas de KB a alguns MB | Alta |
| L3 | Compartilhada no chip | Vários a muitos MB | Menor que L2 |
| L4 | Rara, em alguns modelos | Maior | Menor que L3 |

A **L1** costuma ser dividida em uma área para instruções e outra para dados. Em computadores antigos, parte da *cache* ficava na placa-mãe; hoje está dentro do processador.

A latência cresce na ordem L1, L2, L3 e RAM.

> [!pegadinha] Mais lenta que a RAM, nunca
> A *cache* é **mais rápida** e **menor** que a RAM, e perde apenas para os **registradores**. Também é falso que ela sirva para guardar arquivos permanentemente ou que o usuário a amplie com pentes.

A palavra ***cache*** é usada ainda para outras reservas de acesso rápido, como o *cache* do navegador, que guarda no disco cópias de páginas, e o *buffer* de um SSD. A ideia é a mesma, guardar perto o que será pedido de novo, mas não se confunde com a *cache* do processador.

## Memória ROM

### Características

A **ROM** (*Read-Only Memory*, memória somente de leitura) é uma memória **não volátil** que, na forma original, recebe o conteúdo na fabricação e depois só é lida. Também permite acesso aleatório. Serve para guardar o que não pode se perder e muda pouco, como o ***firmware***: na placa-mãe, a BIOS, o autoteste de partida (POST) e o programa de configuração (Setup).

Não se amplia a ROM instalando módulos: ela vem integrada ao equipamento, com o tamanho necessário.

Ao ligar o computador, a RAM está vazia. O processador precisa de instruções já disponíveis, e elas estão em memória não volátil. Dali parte a inicialização, que depois carrega o sistema operacional na RAM.

### A família ROM

Com o tempo, surgiram variantes que podem ser gravadas ou regravadas. A tabela as compara.

| Tipo | Significado | Como se grava e apaga |
| --- | --- | --- |
| ROM de máscara | Gravada na fabricação | Não pode ser alterada |
| PROM | ROM programável | Gravada uma única vez pelo usuário |
| EPROM | *Erasable* PROM, programável e apagável | Apagada por luz ultravioleta, toda de uma vez |
| EEPROM | Apagável eletricamente | Apagada e regravada por eletricidade |
| *Flash* | Tipo de EEPROM | Apagada eletricamente em blocos |

A **PROM** vem "em branco" e recebe o conteúdo com um equipamento gravador; a gravação é irreversível. A **EPROM** tem uma janela de quartzo por onde entra a radiação ultravioleta, que apaga todo o chip antes de nova gravação. A **EEPROM** dispensa a luz: o apagamento é elétrico e pode atingir bytes individuais, sem retirar o chip da placa.

A **memória *flash*** é uma evolução da EEPROM que apaga em **blocos**, o que a torna mais rápida e barata para grandes capacidades. Está em *pendrives*, cartões de memória, SSDs e celulares, e no chip que guarda o *firmware* das placas atuais. Suas células suportam um número **limitado** de gravações.

A sequência ajuda a lembrar a evolução.

```mermaid Evolução das memórias somente de leitura
flowchart LR
  A[ROM] --> B[PROM] --> C[EPROM] --> D[EEPROM] --> E[Flash]
```

> [!pegadinha] E de elétrico
> **EPROM**: apagada por **ultravioleta**. **EEPROM**: apagada por **eletricidade** (o segundo E é de *electrically*). As alternativas costumam trocar as duas.

> [!atencao] Não volátil, mesmo regravável
> PROM, EPROM, EEPROM e *flash* **mantêm os dados sem energia**. Poder regravar não as torna voláteis.

### Flash no dia a dia

Como não perde o conteúdo e não tem peças móveis, a memória *flash* substituiu várias mídias. Nos **SSDs** (unidades de estado sólido), muitos chips de *flash* trabalham em paralelo, comandados por um controlador. A unidade liga-se ao computador por **SATA** ou, com o protocolo **NVMe**, pelo barramento **PCIe**, que é bem mais rápido. Nos celulares, ela guarda o sistema, os aplicativos e os arquivos.

Embora venha da família ROM, a *flash* é gravada rotineiramente pelo usuário. A expressão "somente de leitura" deixou de descrevê-la literalmente; o que a mantém no grupo é a **origem** da tecnologia e a **não volatilidade**.

Antes de gravar em uma área ocupada, a *flash* precisa **apagar o bloco** inteiro. O controlador administra essa operação e distribui as gravações entre os blocos, para que nenhum se desgaste antes dos demais. Essa técnica é chamada de **nivelamento de desgaste**.

## Memória virtual e outros conceitos

### Memória virtual

A **memória virtual** é uma técnica do sistema operacional que usa espaço do **armazenamento secundário** para complementar a RAM. Quando a memória física fica cheia, partes pouco usadas são movidas para um arquivo especial, no Windows o **arquivo de paginação** (`pagefile.sys`); no Linux, a área ou arquivo de ***swap***. Quando voltam a ser necessárias, são trazidas de volta.

O recurso permite abrir mais programas do que caberiam na RAM, mas o disco é muito mais lento. Trocas excessivas travam o computador, fenômeno conhecido como ***thrashing***.

> [!pegadinha] Memória virtual não é cache
> A **memória virtual** usa o **disco** para **aumentar** o espaço disponível, com perda de velocidade. A ***cache*** usa memória **muito rápida** para **acelerar** o acesso.

### Suspender, hibernar e desligar

A volatilidade explica a diferença entre três opções do menu de energia.

| Opção | Onde fica o trabalho aberto | Consome energia | Retorno |
| --- | --- | --- | --- |
| Suspender | Na RAM, que continua alimentada | Pouca | Muito rápido |
| Hibernar | Gravado no armazenamento secundário | Nenhuma | Mais lento |
| Desligar | Programas são encerrados | Nenhuma | Inicialização completa |

Na **suspensão**, uma queda de energia em um computador sem bateria faz perder o que não foi salvo, porque o conteúdo está na RAM. Na **hibernação**, o sistema copia a memória para um arquivo no disco (no Windows, `hiberfil.sys`) e desliga; ao religar, devolve o conteúdo à RAM.

> [!exemplo] Pausa no plantão
> O funcionário Caio precisa sair por alguns minutos e quer retomar rapidamente: suspender atende. Se o notebook vai ficar guardado por horas sem tomada, hibernar preserva o trabalho sem gastar a bateria.

### CMOS e registradores

Outras memórias aparecem junto desse assunto. A memória **CMOS** guarda as configurações da placa-mãe, é volátil e é alimentada por uma bateria. Os **registradores** ficam dentro do processador, são voláteis e são os mais rápidos. A **memória de vídeo** (VRAM) atende a placa gráfica, e o vídeo integrado reserva parte da RAM para isso.

Na leitura de um anúncio como "processador com 12 MB de *cache*, 16 GB de RAM DDR5 e SSD de 1 TB", os 12 MB são *cache* do processador, os 16 GB são memória principal volátil e o 1 TB é armazenamento permanente.

### Buffers e memória de dispositivos

Um ***buffer*** é uma área de memória que guarda dados temporariamente entre componentes de velocidades diferentes. A impressora, por exemplo, recebe o documento em sua própria memória e imprime no seu ritmo, liberando o computador. Um vídeo na internet também é pré-carregado em um *buffer* para evitar interrupções quando a conexão oscila.

Placas de vídeo dedicadas usam memórias rápidas próprias, como as da família **GDDR**, derivadas da DDR e voltadas a grandes volumes de transferência. Elas guardam texturas, imagens em formação e outros dados gráficos, sem disputar a RAM do sistema. Em soluções de **memória unificada**, comuns em alguns notebooks e celulares, o processador e a parte gráfica compartilham o mesmo conjunto de memória.

Roteadores, impressoras, televisores e outros aparelhos combinam os mesmos tipos: uma memória não volátil guarda o *firmware* e as configurações, e uma memória volátil serve ao funcionamento. É por isso que reiniciar o aparelho limpa estados temporários sem apagar o programa interno.

## Comparando as memórias

A tabela reúne as quatro memórias que mais disputam as alternativas.

| Memória | Volátil | Velocidade | Capacidade | Função |
| --- | --- | --- | --- | --- |
| Registradores | Sim | A maior | Mínima | Operandos em uso |
| *Cache* | Sim | Muito alta | Pequena | Acelerar o acesso à RAM |
| RAM | Sim | Alta | Média | Programas e dados abertos |
| ROM e *flash* | Não | Menor que a RAM | Pequena (na placa) | *Firmware* |

> [!resolvido] Uma ordenação cobrada
> Ordene, da mais rápida para a mais lenta: disco rígido, RAM, *cache* L2 e registradores.
> Registradores vêm antes de qualquer *cache*; a *cache* antecede a RAM; o disco é o mais lento.
> Resposta: **registradores, L2, RAM e disco rígido**.

### Armadilhas frequentes na comparação

Questões de comparação misturam capacidade, velocidade e permanência. Três verificações resolvem a maioria. Primeiro, pergunte se a memória é **volátil**: qualquer alternativa que atribua permanência à RAM ou volatilidade à ROM está errada. Segundo, confira a **ordem de velocidade**: registradores, *cache*, RAM e armazenamento secundário, nessa sequência. Terceiro, veja a **capacidade**, que cresce no sentido oposto ao da velocidade.

Cuidado também com os nomes comerciais. Quando um anúncio fala em "memória de 256 GB" em um celular, refere-se ao armazenamento em *flash*, e não à RAM, que aparece à parte e é bem menor. Da mesma forma, acrescentar um cartão de memória aumenta o espaço para arquivos, mas não a memória de trabalho do aparelho.

## Mapa da seção

A tabela resume os pares de sigla e ideia central.

| Termo | Ideia central |
| --- | --- |
| Volátil | Perde dados sem energia |
| RAM | Memória principal de leitura e escrita |
| DRAM | Dinâmica, com *refresh* |
| SRAM | Estática, rápida, usada na *cache* |
| DDR | Duas transferências por ciclo |
| *Cache* | Entre o processador e a RAM |
| ROM | Não volátil, guarda *firmware* |
| EPROM e EEPROM | Apaga por ultravioleta e por eletricidade |
| *Flash* | EEPROM apagada em blocos |
| Memória virtual | Disco complementa a RAM |

### Para fixar

- Registradores, *cache* e RAM são voláteis; ROM, *flash* e discos não são.
- A RAM guarda os programas e dados em uso e permite leitura e escrita.
- DRAM precisa de *refresh*; SRAM não precisa, mas também é volátil.
- DDR faz duas transferências por ciclo, e suas gerações não são compatíveis.
- A *cache* fica entre o processador e a RAM e é mais rápida e menor que ela.
- A L1 é a menor e mais rápida; a velocidade cai de L1 para L3.
- PROM grava uma vez; EPROM apaga com ultravioleta; EEPROM apaga eletricamente.
- A memória *flash* é um tipo de EEPROM usado em *pendrives* e SSDs.
- Memória virtual usa o armazenamento secundário para complementar a RAM.
