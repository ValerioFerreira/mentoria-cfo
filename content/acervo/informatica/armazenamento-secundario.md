---
id: "informatica/armazenamento-secundario"
titulo: "Memória secundária e dispositivos de armazenamento"
objetivo: "Comparar os dispositivos de armazenamento magnéticos, ópticos e de estado sólido quanto a funcionamento, capacidade, velocidade e uso."
materias: ["informatica"]
base: [{"aula": "informatica/a14", "paginas": "101-120"}]
edital: ["geral:4.4"]
prerequisitos: ["informatica/unidades-medida-informacao"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-06"
fontes: ["SD Association, Capacity (SD/SDHC/SDXC/SDUC) — https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/ — consultado em 2026-11-24 (trechos de busca)", "Microsoft Learn, File System Functionality Comparison — https://learn.microsoft.com/en-us/windows/win32/fileio/filesystem-functionality-comparison — consultado em 2026-11-24 (trechos de busca)"]
notas: "Tamanho em cerca de 50% da referência, que inclui muitas questões comentadas e relatos históricos não reaproveitados. Aviso de cobertura: termos restantes são de enunciados e anedotas. As ordens de grandeza de tempo de acesso são aproximadas."
---

A memória secundária guarda programas e arquivos de forma permanente. É nela que ficam o sistema operacional, os documentos, as fotos e as cópias de segurança, mesmo com o computador desligado.

As provas cobram a classificação das mídias em magnéticas, ópticas e sólidas, as capacidades mais conhecidas, a comparação entre disco rígido e SSD e a posição de cada memória na hierarquia.

> [!objetivos]
> - Caracterizar a memória secundária e diferenciá-la da memória principal.
> - Descrever fitas, disquetes, discos rígidos, mídias ópticas e unidades de estado sólido.
> - Comparar HD e SSD em velocidade, custo e resistência.
> - Ordenar as memórias na hierarquia por velocidade, capacidade e custo.

## O que é a memória secundária

A **memória secundária**, também chamada de **auxiliar** ou **de massa**, é **não volátil**: conserva os dados sem energia. Tem capacidade muito maior e custo por byte muito menor que a memória principal, porém é mais lenta.

O processador não executa programas diretamente nela. Ao abrir um arquivo, o sistema o copia do armazenamento para a **RAM**; ao salvar, grava de volta. A memória secundária pode ser **fixa**, como o disco instalado no computador, ou **removível**, como o *pendrive*.

A comparação resume as diferenças.

| Aspecto | Memória principal (RAM) | Memória secundária |
| --- | --- | --- |
| Volatilidade | Volátil | Não volátil |
| Velocidade | Alta | Menor |
| Capacidade | Menor | Muito maior |
| Custo por byte | Maior | Menor |
| Função | Trabalho em andamento | Guarda permanente |

Pela tecnologia, o armazenamento divide-se em três famílias, como mostra o esquema.

```mermaid Famílias de armazenamento secundário
flowchart TD
  M[Memória secundária] --> G[Magnética]
  M --> O[Óptica]
  M --> S[Estado sólido]
  G --> G1[HD, fita e disquete]
  O --> O1[CD, DVD e Blu-ray]
  S --> S1[SSD, pendrive e cartão]
```

> [!pegadinha] Secundária não depende de RAM cheia
> O disco é usado o tempo todo para guardar arquivos e programas, e não apenas quando a RAM lota. O uso do disco para **complementar** a RAM é a **memória virtual**, um recurso específico.

### Capacidade, velocidade e durabilidade

Três medidas orientam a escolha de uma unidade:

- **capacidade**: quantidade de dados que cabe, em gigabytes ou terabytes;
- **taxa de transferência**: quanto se lê ou grava por segundo, em MB/s ou GB/s;
- **tempo de acesso**: demora até a unidade começar a entregar o dado pedido.

A taxa pesa na cópia de um arquivo grande, como um vídeo. O tempo de acesso pesa na abertura de muitos arquivos pequenos, como na inicialização do sistema. Os fabricantes anunciam a capacidade em prefixos decimais, de modo que o sistema pode exibir um número um pouco menor que o da embalagem.

Nenhuma mídia dura para sempre. Calor, umidade, quedas, campos magnéticos, riscos na superfície e desgaste dos chips reduzem a vida útil. Dados importantes precisam de **cópias** em mais de um lugar e de verificação periódica.

## Armazenamento magnético

Nas mídias magnéticas, os dados são gravados pela orientação de pequenas regiões magnetizadas, lidas e alteradas por um **cabeçote**.

### Fita magnética

A **fita** é uma tira plástica coberta de material magnetizável. Seu **acesso é sequencial**: para chegar a um dado, é preciso avançar a fita até ele. Em compensação, oferece grande capacidade a **baixo custo por byte** e longa conservação, e por isso é usada em ***backups*** e arquivamento. O padrão mais difundido hoje é o **LTO** (*Linear Tape-Open*), com cartuchos de muitos terabytes; formatos antigos incluem DAT, DDS e DLT.

Por exemplo, o setor de documentação de um setor grava anualmente uma cópia dos registros em fita e a guarda em outro prédio. Raramente precisa ler, e quando precisa pode esperar a localização sequencial.

### Disquete

O **disquete** (disco flexível, ou *floppy disk*) usava um disco magnético fino em um envoltório. Os tamanhos foram 8, 5,25 e 3,5 polegadas; o mais conhecido, de 3,5 polegadas, guardava **1,44 MB**. Está obsoleto.

### Disco rígido

O **HD** (*Hard Disk*) ou **HDD** (*Hard Disk Drive*), chamado também de **disco rígido** ou *winchester*, é formado por um ou mais **pratos** rígidos revestidos de material magnético, que giram em alta rotação. Cabeçotes presos a um **braço** movem-se sobre as superfícies sem tocá-las.

Os pratos são organizados assim:

| Estrutura | O que é |
| --- | --- |
| Trilha | Círculo concêntrico na superfície |
| Setor | Divisão da trilha, menor unidade física de leitura |
| Cilindro | Conjunto de trilhas de mesma posição em todos os pratos |
| *Cluster* | Grupo de setores que o sistema aloca de uma vez |

A figura mostra trilhas e um setor em um prato.

```svg Trilhas e setores em um prato de disco rígido
<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif">
<circle cx="200" cy="160" r="140" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
<circle cx="200" cy="160" r="105" fill="none" stroke="#2563eb" stroke-width="2"/>
<circle cx="200" cy="160" r="70" fill="none" stroke="#2563eb" stroke-width="2"/>
<circle cx="200" cy="160" r="25" fill="#5b6778"/>
<path d="M200 135 L200 20" stroke="#d4301f" stroke-width="2" fill="none"/>
<path d="M218 142 L299 61" stroke="#d4301f" stroke-width="2" fill="none"/>
<path d="M226 74 L400 60" stroke="#0e1b2e" fill="none"/>
<text x="406" y="64" font-size="14" fill="#0e1b2e">Setor</text>
<path d="M305 160 L400 160" stroke="#0e1b2e" fill="none"/>
<text x="406" y="164" font-size="14" fill="#0e1b2e">Trilha</text>
<path d="M222 172 L400 250" stroke="#0e1b2e" fill="none"/>
<text x="406" y="254" font-size="14" fill="#0e1b2e">Eixo de rotação</text>
</svg>
```

O desempenho depende de partes mecânicas. O tempo de acesso soma o **tempo de busca** (mover o braço até a trilha) e a **latência rotacional** (esperar o setor passar sob o cabeçote). As rotações típicas são **5.400** e **7.200 rpm**, com modelos de 10.000 e 15.000 rpm em servidores.

> [!resolvido] Latência média de um disco
> Um disco gira a 7.200 rpm. Quanto se espera, em média, pelo setor?
> Uma volta leva 60 / 7.200 s, cerca de 8,33 ms.
> Em média espera-se meia volta: **cerca de 4,17 ms**.

Os HDs oferecem muitos terabytes a baixo custo. São sensíveis a **quedas** e vibração, sobretudo quando ligados. Há modelos **externos**, ligados por USB, usados em cópias de segurança.

### Fragmentação

Com o uso, partes de um mesmo arquivo ficam espalhadas pelo disco: é a **fragmentação**, que obriga o cabeçote a fazer mais deslocamentos. A **desfragmentação** reorganiza os blocos para deixá-los contíguos. No Windows, a ferramenta **Desfragmentar e Otimizar Unidades** faz esse serviço nos HDs; nos SSDs, ela envia o comando de otimização apropriado.

> [!atencao] Não confunda limpeza e desfragmentação
> **Desfragmentar** reorganiza arquivos no HD e **não** libera espaço. Apagar arquivos desnecessários é tarefa de **limpeza**. Desfragmentar um **SSD** da forma tradicional não traz ganho e gasta gravações.

### Interfaces do disco

Dentro do computador, o disco rígido costuma ligar-se à placa-mãe por um cabo de dados **SATA** e outro de energia. Em computadores antigos, usava-se a interface paralela **IDE** (PATA), de cabo largo. Servidores empregam também **SAS**. Os formatos físicos mais comuns são o de **3,5 polegadas**, em computadores de mesa, e o de **2,5 polegadas**, em notebooks e em unidades externas.

> [!pegadinha] Interface não é tipo de memória
> **SATA**, **IDE** e **SAS** são **interfaces** de ligação, e não tipos de disco ou de memória. Um SSD também pode usar SATA.

## Armazenamento óptico

As mídias ópticas são discos lidos por um feixe de **laser**. A informação é representada por variações na superfície, que alteram o reflexo da luz.

### CD, DVD e Blu-ray

O **CD** surgiu para áudio e foi adaptado a dados. O **DVD** usa um laser de comprimento de onda menor e marcas mais próximas, o que aumenta a capacidade. O **Blu-ray** usa laser **azul-violeta**, ainda mais curto, e é o de maior capacidade entre os três.

| Mídia | Camada simples | Camada dupla |
| --- | --- | --- |
| CD | 650 a 700 MB | Não há versão usual |
| DVD | 4,7 GB | 8,5 GB |
| Blu-ray | 25 GB | 50 GB |

Há DVDs gravados nas duas faces, com capacidades maiores, e Blu-rays de três e quatro camadas (padrão **BDXL**), de 100 GB ou mais.

Um atalho: **CD** (700 MB), **DVD** (4,7 GB) e **Blu-ray** (25 GB) formam uma escada; com a segunda camada, o DVD vai a 8,5 GB e o Blu-ray a 50 GB.

### ROM, R e RW

O sufixo indica o que se pode fazer com o disco.

| Sufixo | Significado | O que permite |
| --- | --- | --- |
| ROM | Somente leitura | Já vem gravado de fábrica |
| R | Gravável | Grava uma vez em cada área, sem apagar |
| RW ou RE | Regravável | Grava, apaga e grava de novo |

Um disco **R** pode receber dados em várias **sessões** até encher, mas o que foi gravado não é apagado. Nos Blu-rays, a versão regravável é chamada **BD-RE**. O nome CD-ROM lembra a memória ROM pela ideia de somente leitura, mas o disco **não** é um chip de memória.

Um disco vendido sem conteúdo, popularmente chamado de **virgem**, é em geral do tipo R (*recordable*, gravável) ou RW (*rewritable*, regravável). A gravação é feita pelo laser da unidade, que altera uma camada sensível da mídia; nos discos fabricados já com conteúdo, as marcas são produzidas na própria prensagem.

> [!pegadinha] R grava, RW regrava
> **CD-R**: grava, **não apaga**. **CD-RW**: grava e **regrava**. A troca entre os dois é frequente.

> [!resolvido] Quantos discos são necessários
> Uma pasta de 12 GB precisa ser copiada para DVDs de camada simples.
> 12 / 4,7 = 2,55. Como não existe fração de disco, arredonda-se para cima: **3 DVDs**.
> Em um Blu-ray de 25 GB, tudo caberia em um só.

### Unidades e velocidade de leitura

A unidade óptica, o ***drive***, abriga o laser e o motor que gira o disco. As unidades costumam ler os formatos anteriores: um aparelho de Blu-ray, em geral, lê DVD e CD, mas um leitor de CD não lê DVD. A velocidade é expressa em múltiplos de uma taxa de referência: no CD, **1x** corresponde a cerca de 150 KB/s, de modo que um leitor 52x anuncia até cerca de 7,8 MB/s.

Gravar um disco é um processo chamado popularmente de **queimar** a mídia. Discos riscados ou expostos ao sol podem perder a leitura. Muitos computadores atuais já não trazem unidade óptica, e usa-se um modelo externo ligado por USB quando necessário.

## Armazenamento de estado sólido

Esses dispositivos guardam dados em chips de **memória *flash***, não volátil, **sem partes móveis**.

### SSD

O **SSD** (*Solid State Drive*, unidade de estado sólido) substitui o disco rígido em muitos computadores. Comparado ao HD:

| Critério | HD | SSD |
| --- | --- | --- |
| Tecnologia | Magnética, com peças móveis | Memória *flash* |
| Tempo de acesso | Maior | Muito menor |
| Resistência a impactos | Menor | Maior |
| Ruído e consumo | Maiores | Menores |
| Peso | Maior | Menor |
| Custo por gigabyte | Menor | Maior |
| Desgaste | Mecânico | Limite de gravações por célula |

Trocar o HD por um SSD costuma ser a melhoria mais perceptível em computadores antigos: o sistema inicia e abre programas bem mais depressa.

Por usar apenas circuitos eletrônicos, o SSD não tem componentes eletromecânicos: não há motor girando nem braço a posicionar. Por isso, o tempo de acesso praticamente não depende de onde o dado foi gravado, e a fragmentação afeta pouco o desempenho.

As células *flash* suportam um número limitado de gravações. A durabilidade é indicada pelo fabricante em **TBW** (terabytes que podem ser gravados), e o controlador distribui o desgaste. O comando **TRIM** informa ao SSD quais blocos deixaram de ser usados, mantendo o desempenho.

Quanto à ligação, o SSD pode usar a interface **SATA** ou o protocolo **NVMe** sobre o **PCI Express**, muito mais rápido. Os formatos incluem o de 2,5 polegadas e o **M.2**.

> [!pegadinha] SSD não é disco
> Apesar do hábito de chamá-lo de "disco", o **SSD não tem discos, braço nem cabeçote**. E ser mais rápido que o HD não o torna mais rápido que a **RAM**.

### Células e controlador

A memória *flash* dos SSDs é, em geral, do tipo **NAND**. Cada célula pode guardar um ou mais bits, o que dá origem às siglas abaixo.

| Tipo | Bits por célula | Tendência |
| --- | --- | --- |
| SLC | 1 | Mais durável e mais caro |
| MLC | 2 | Intermediário |
| TLC | 3 | Comum em computadores pessoais |
| QLC | 4 | Mais barato e com menor durabilidade |

Mais bits por célula aumentam a capacidade e reduzem o custo, mas tendem a diminuir a velocidade de escrita e o número de gravações suportadas. Um **controlador** interno decide onde gravar, corrige erros e mantém uma reserva de blocos para substituir os defeituosos.

Um SSD guardado por muito tempo sem energia pode perder carga nas células, sobretudo depois de muito uso. Para arquivamento prolongado, convém combiná-lo com outras mídias.

### Discos híbridos

O **SSHD** combina um disco magnético de grande capacidade com uma pequena quantidade de memória *flash*, usada para guardar o que é mais acessado. Busca juntar capacidade e agilidade, mas teve adoção limitada.

### Pendrive e cartões

O ***pendrive*** (*flash drive*) é um dispositivo portátil de memória *flash* com conector **USB**. É reconhecido automaticamente pelo sistema e permite ler, gravar e apagar.

Os **cartões de memória**, como SD e microSD, equipam câmeras e celulares. A capacidade determina a categoria.

| Categoria | Capacidade | Sistema de arquivos previsto |
| --- | --- | --- |
| SD | até 2 GB | FAT12 e FAT16 |
| SDHC | acima de 2 até 32 GB | FAT32 |
| SDXC | acima de 32 GB até 2 TB | exFAT |
| SDUC | acima de 2 TB até 128 TB | exFAT |

Um equipamento antigo, projetado apenas para SD ou SDHC, pode não reconhecer um cartão de categoria superior.

> [!atencao] Remova com segurança
> Antes de retirar uma unidade externa, use a opção de **ejetar** ou **remover com segurança**, sobretudo se houver gravação em andamento: a retirada brusca pode corromper arquivos.

## Organização e uso das unidades

### Partições e sistemas de arquivos

Uma unidade física pode ser dividida em **partições**, que o sistema trata como volumes separados, como C: e D:. Antes do uso, a partição é **formatada** com um **sistema de arquivos**, a estrutura que organiza nomes, pastas e espaços ocupados.

| Sistema | Característica |
| --- | --- |
| NTFS | Padrão do Windows, com permissões e arquivos grandes |
| FAT32 | Muito compatível; cada arquivo fica abaixo de 4 GB |
| exFAT | Para *pendrives* e cartões grandes, aceita arquivos maiores que 4 GB |
| ext4 | Comum no Linux |
| APFS | Usado pela Apple |

> [!resolvido] O vídeo que não copia
> Um vídeo de 6 GB não pode ser copiado para um *pendrive* de 64 GB, apesar do espaço livre.
> O *pendrive* está em **FAT32**, que não aceita arquivo de 4 GB ou mais.
> Formatar em **exFAT** ou NTFS resolve, mas a formatação **apaga** os dados: copie-os antes.

### Formatar e apagar

A **formatação** prepara a partição com um sistema de arquivos. A **formatação rápida** recria a estrutura de organização sem verificar toda a superfície; os dados antigos podem, em muitos casos, ser recuperados por programas especializados. A formatação completa é mais demorada.

Excluir um arquivo e esvaziar a **Lixeira** também não garante que o conteúdo desapareça de imediato: o sistema marca o espaço como livre, e o dado permanece até ser sobrescrito. Arquivos excluídos de um *pendrive* ou de uma unidade de rede, em regra, **não** vão para a Lixeira. Antes de descartar um equipamento, usa-se a eliminação segura, e nos SSDs os recursos próprios do fabricante, porque sobrescrever arquivos não atinge necessariamente todas as células.

> [!atencao] Pendrive e Lixeira
> Em regra, o arquivo apagado de um **pendrive** é removido **sem passar pela Lixeira** do Windows. Confirme antes de excluir.

A divisão em partições é registrada em uma tabela no início do disco. O padrão antigo, **MBR**, tem limites de tamanho e de quantidade de partições; o **GPT**, usado com computadores UEFI, suporta unidades muito maiores.

### Redundância e armazenamento remoto

O **RAID** combina vários discos para ganhar desempenho, tolerância a falhas ou ambos. O **RAID 0** distribui os dados entre os discos, é rápido e **não** protege contra falha; o **RAID 1** espelha os dados; o **RAID 5** distribui dados e informações de paridade e suporta a perda de um disco. RAID **não substitui o *backup***, pois uma exclusão ou um ataque atinge todas as cópias do conjunto.

Um **NAS** (*Network Attached Storage*) é um equipamento de armazenamento ligado à rede e compartilhado entre usuários. O armazenamento **em nuvem** guarda os arquivos em servidores acessados pela internet.

## Hierarquia de memórias

As memórias são organizadas em níveis pela velocidade, pela capacidade e pelo custo por byte. Do topo à base:

| Nível | Exemplo | Tempo de acesso (ordem) | Capacidade típica |
| --- | --- | --- | --- |
| 1 | Registradores | Menos de 1 ns | Bytes a poucos KB |
| 2 | *Cache* | Alguns ns | KB a MB |
| 3 | RAM | Dezenas de ns | GB |
| 4 | SSD | Dezenas a centenas de µs | Centenas de GB a TB |
| 5 | HD | Alguns ms | TB |
| 6 | Fita e discos ópticos | De ms a minutos | Muito grande, em várias mídias |

A hierarquia costuma ser representada por uma **pirâmide**: no alto, memórias minúsculas e rapidíssimas, cujos tempos se medem em nanossegundos; na base, mídias enormes e baratas, em que a espera pode chegar a segundos ou minutos. Os valores da tabela são ordens de grandeza, que variam com o modelo e a época.

O sistema combina os níveis para que o usuário perceba um conjunto ao mesmo tempo rápido e espaçoso. Os dados em uso sobem para os níveis altos, e os pouco consultados ficam nos de baixo. Um relatório aberto, por exemplo, sai do SSD para a RAM, e os trechos que o processador consulta repetidamente passam pela *cache* até os registradores. Quando o trabalho é salvo, o caminho é percorrido no sentido contrário.

Descendo na hierarquia, a **capacidade aumenta**, o **tempo de acesso aumenta** e o **custo por byte diminui**.

Alguns autores chamam fitas e discos ópticos de **memória terciária**, usada para arquivamento, mas a classificação mais comum os mantém na memória secundária.

> [!pegadinha] Tempo de acesso e velocidade
> **Tempo de acesso menor** significa **maior velocidade**. Subindo na hierarquia, o tempo de acesso **diminui** e o custo por byte **aumenta**.

## Escolhendo e comparando

Especificações de computadores reúnem vários tipos de memória em uma linha, como "processador com 6 MB de *cache*, 8 GB de RAM DDR4 e SSD de 256 GB". A leitura correta separa a *cache* (no processador, volátil), a RAM (memória principal, volátil) e o SSD (armazenamento permanente).

> [!exemplo] Planejando o acervo de imagens
> A seção de perícia precisa guardar por anos 3 TB de fotos pouco consultadas e abrir rapidamente os programas do dia. Um SSD recebe o sistema e os programas; um HD de grande capacidade guarda o acervo; e uma cópia em fita ou em outro local protege contra perdas.

Para comparar capacidades, converta tudo para a mesma unidade. Um disco de 1.000 GB é maior que um cartão de 900 GB, e um cartão de 1 TB supera um disco de 128 MB por muitas ordens de grandeza: o **tipo** da mídia não define a capacidade.

### Como resolver questões de comparação

Quando a alternativa compara dispositivos, convém seguir uma ordem. Identifique primeiro a **família** de cada um, magnética, óptica ou estado sólido, porque dela decorrem as características: só os dispositivos magnéticos e ópticos giram, e só os de estado sólido dispensam partes móveis. Depois confira a **possibilidade de gravação**, separando discos de somente leitura, graváveis e regraváveis. Por fim, compare **capacidades** já convertidas para a mesma unidade.

Desconfie de afirmações absolutas, como a de que uma mídia é indestrutível ou de que um dispositivo nunca perde dados. Também é comum o enunciado atribuir ao SSD pratos e cabeçotes, ou ao disco rígido a memória *flash*, trocando as descrições.

Termos parecidos também merecem atenção. **Armazenamento** não é **memória de trabalho**: um computador pode ter muito espaço livre no disco e, ainda assim, ficar lento por falta de RAM. E o **disco virtual** não é um aparelho: é um espaço, na memória, em um arquivo ou na rede, que o sistema apresenta como se fosse uma unidade.

## Mapa da seção

A tabela reúne cada dispositivo e sua marca.

| Dispositivo | Família | Destaque |
| --- | --- | --- |
| Fita | Magnética | Acesso sequencial e *backup* |
| Disquete | Magnética | 1,44 MB, obsoleto |
| HD | Magnética | Pratos, trilhas e setores |
| CD | Óptica | 700 MB |
| DVD | Óptica | 4,7 ou 8,5 GB |
| Blu-ray | Óptica | 25 ou 50 GB |
| SSD | Estado sólido | *Flash*, rápido e sem peças móveis |
| *Pendrive* e cartão | Estado sólido | Portáteis |

### Para fixar

- A memória secundária é não volátil, maior e mais lenta que a RAM.
- HD, disquete e fita são magnéticos; CD, DVD e Blu-ray são ópticos; SSD e *pendrive* são de estado sólido.
- A fita tem acesso sequencial e é usada em *backup*.
- O HD tem partes móveis e organiza dados em trilhas e setores.
- CD guarda cerca de 700 MB, DVD 4,7 GB e Blu-ray 25 GB por camada.
- Disco R grava sem apagar; RW ou RE permite regravar.
- O SSD é mais rápido, silencioso e resistente que o HD, porém mais caro por gigabyte.
- FAT32 não aceita arquivos de 4 GB ou mais.
- Na hierarquia, descer aumenta a capacidade e reduz o custo por byte e a velocidade.
