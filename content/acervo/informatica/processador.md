---
id: "informatica/processador"
titulo: "Processador (CPU)"
objetivo: "Explicar os componentes e o ciclo de instrução do processador e os fatores que determinam o seu desempenho, como clock, núcleos, cache e arquitetura."
materias: ["informatica"]
base: [{"aula": "informatica/a14", "paginas": "69-82"}]
edital: ["geral:5.2"]
prerequisitos: ["informatica/hardware-conceitos-bases"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-06"
fontes: ["Intel, Announcing a New Era of Integrated Electronics (Intel 4004) — https://www.intel.com/content/www/us/en/history/virtual-vault/articles/the-intel-4004.html — consultado em 2026-11-24 (trechos de busca)", "Arm, What is RISC? — https://www.arm.com/glossary/risc — consultado em 2026-11-24 (trechos de busca)"]
notas: "Tamanho na parte baixa da faixa: o texto-fonte tem muitas questões comentadas e analogias, não reaproveitadas."
---

O processador é o componente que executa as instruções dos programas. Tudo o que o computador faz, de abrir um documento a reproduzir um vídeo, passa por uma sequência enorme de operações simples realizadas por ele.

As provas pedem o nome e a função das partes internas, o significado de *clock* e de núcleo, a diferença entre as arquiteturas RISC e CISC e o sentido de um sistema de 32 ou 64 bits.

> [!objetivos]
> - Definir CPU e diferenciá-la do gabinete e do processador com vários núcleos.
> - Descrever unidade de controle, unidade lógica e aritmética e registradores.
> - Explicar o ciclo de instrução e o papel do *clock*.
> - Comparar fatores de desempenho, arquiteturas e tamanhos de palavra.

## O que é a CPU

A **CPU** (*Central Processing Unit*), ou **UCP** (unidade central de processamento), é a parte do computador que busca, interpreta e executa instruções. Fabricada em um chip de silício com bilhões de transistores, é também chamada de **microprocessador**. Ela se encaixa no **soquete** da placa-mãe e se comunica com a memória e os periféricos.

O primeiro microprocessador comercial foi o **Intel 4004**, lançado em 1971, que operava com 4 bits. Desde então, o número de transistores, a velocidade e a quantidade de bits cresceram continuamente. A observação de que a quantidade de transistores em um chip dobra aproximadamente a cada dois anos ficou conhecida como **lei de Moore**. É uma tendência histórica, não uma lei física.

No uso cotidiano há uma confusão frequente: chamar o **gabinete** de CPU. O gabinete é a caixa metálica que abriga a placa-mãe, a fonte e as unidades. A CPU é o chip.

> [!pegadinha] CPU não é o gabinete
> Alternativas que apresentam a CPU como "a caixa que protege os componentes" estão erradas. A CPU é o **processador**, instalado dentro do gabinete.

## Componentes internos

Em termos didáticos, o processador reúne três blocos principais, ao lado de uma memória *cache* muito rápida. A figura mostra a relação entre eles.

```mermaid Blocos internos do processador
flowchart TD
  UC[Unidade de controle] -->|sinais| ULA[Unidade lógica e aritmética]
  UC -->|sinais| REG[Registradores]
  REG <--> ULA
  CACHE[Memória cache] <--> REG
  CACHE <--> RAM[Memória principal]
```

A tabela resume a função de cada bloco.

| Componente | O que faz |
| --- | --- |
| Unidade de controle (UC) | Busca e decodifica instruções e coordena as outras unidades |
| Unidade lógica e aritmética (ULA) | Realiza cálculos e operações lógicas |
| Registradores | Guardam dados e instruções em uso imediato |
| *Cache* | Mantém perto do núcleo o que é usado com frequência |

### Unidade de controle

A **unidade de controle** (UC) dirige o funcionamento do processador. Ela **busca** a próxima instrução na memória, **decodifica** o que a instrução pede e gera os **sinais de controle** que acionam a ULA, os registradores e a comunicação com a memória e os dispositivos. Não faz as contas: ordena quem faz e quando.

Um exemplo: um programa soma o total de viaturas de dois setores. A UC identifica a instrução de soma, manda carregar os valores em registradores e aciona a ULA, que efetua a adição. O resultado é gravado no destino indicado.

A UC organiza o **fluxo** de dados: decide se uma informação deve seguir para a ULA, ser guardada em um registrador ou ir para a memória. Cada instrução traz o código da operação e indica os **operandos**, isto é, os valores sobre os quais a operação atua, ou onde encontrá-los.

### Unidade lógica e aritmética

A **ULA** (também chamada de UAL ou ALU) executa:

- operações **aritméticas**, como adição, subtração, multiplicação e divisão;
- operações **lógicas**, como E (*AND*), OU (*OR*), NÃO (*NOT*) e OU exclusivo (*XOR*);
- **comparações**, como verificar se um número é maior que outro;
- **deslocamentos** de bits.

Além do resultado, a ULA sinaliza condições, como resultado igual a zero ou estouro de capacidade, que a UC usa para decidir o próximo passo. Os processadores atuais têm várias unidades desse tipo, além de uma unidade para números com casas decimais, a **unidade de ponto flutuante** (FPU).

> [!pegadinha] Controlar ou calcular
> **Calcular e comparar** é da **ULA**. **Buscar, interpretar e coordenar** é da **UC**. A banca costuma descrever uma e nomear a outra.

### Registradores

Os **registradores** são pequenas áreas de armazenamento **dentro do núcleo**. São a memória **mais rápida** do computador, de capacidade muito pequena e **voláteis**: perdem o conteúdo sem energia. Os dados passam por eles para que a ULA possa operar.

Alguns registradores têm funções especiais:

| Registrador | Guarda |
| --- | --- |
| Contador de programa (PC) | Endereço da próxima instrução |
| Registrador de instrução (IR) | Instrução que está sendo executada |
| Acumulador | Resultados intermediários de operações |
| Registrador de endereço (MAR) | Endereço de memória a acessar |
| Registrador de dados (MBR ou MDR) | Dado lido ou a gravar |
| Registrador de estado (*flags*) | Condições do último resultado |

> [!bizu] A escada da velocidade
> Do mais rápido e menor para o mais lento e maior: **registradores**, ***cache***, **RAM** e **armazenamento secundário**.

## O ciclo de instrução

Uma **instrução** é uma operação elementar que o processador sabe executar, como carregar um valor, somar, comparar ou desviar para outro ponto do programa. Os programas escritos em linguagens de programação são traduzidos para esse **código de máquina**.

Cada instrução percorre um ciclo, repetido continuamente.

```mermaid Ciclo básico de uma instrução
flowchart LR
  B[Buscar] --> D[Decodificar]
  D --> E[Executar]
  E --> A[Armazenar]
  A --> B
```

1. **Busca**: a instrução cujo endereço está no contador de programa é lida da memória (em geral, do *cache*) para o registrador de instrução.
2. **Decodificação**: a UC interpreta o código e identifica a operação e os dados necessários.
3. **Execução**: a ULA ou outra unidade realiza a operação.
4. **Armazenamento**: o resultado é gravado em um registrador ou na memória.

> [!resolvido] Executando "somar dois valores"
> Suponha as instruções: carregar o valor 12, carregar o valor 30 e somar.
> Busca e decodificação identificam cada carga; os valores vão para dois registradores.
> Na instrução de soma, a ULA recebe 12 e 30 e produz **42**.
> O resultado é armazenado, e o contador de programa passa a apontar a instrução seguinte.

### Das linguagens ao código de máquina

O processador só entende o **código de máquina**, sequências de bits específicas de sua arquitetura. A linguagem **Assembly** representa essas instruções por abreviações legíveis, como as de carregar, somar, comparar e desviar. As linguagens de alto nível, como Python ou C, são traduzidas por um **compilador**, que gera o programa de uma vez, ou por um **interpretador**, que executa o código progressivamente. Uma única linha de alto nível pode se transformar em muitas instruções de máquina.

### Interrupções e multitarefa

Um dispositivo avisa o processador por meio de uma **interrupção**: o processador guarda **temporariamente** o ponto em que estava, executa uma rotina de atendimento e depois retoma o programa. É assim que uma tecla digitada é percebida sem que a CPU precise consultar o teclado o tempo todo.

Em um computador com um núcleo, vários programas parecem rodar juntos porque o sistema operacional alterna rapidamente o uso do processador entre eles. Esse revezamento é a **multitarefa**. Com vários núcleos, parte das tarefas realmente acontece ao mesmo tempo.

Assim, enquanto o supervisor Nunes digita um relatório, um arquivo é baixado e o antivírus faz uma verificação: o sistema divide o tempo dos núcleos entre esses processos.

### Pipeline

Para não deixar partes ociosas, os processadores sobrepõem as etapas de instruções diferentes, como em uma linha de montagem: enquanto uma é executada, a seguinte já está sendo decodificada e outra, buscada. A técnica é o ***pipeline***. Ela aumenta a quantidade de instruções concluídas por segundo, sem reduzir necessariamente o tempo de cada uma. Processadores **superescalares** conseguem ainda iniciar mais de uma instrução no mesmo ciclo.

## Clock e desempenho

### Frequência de operação

O ***clock*** é um sinal periódico que marca o ritmo do processador e sincroniza as operações. Sua frequência é medida em **hertz** (Hz), ciclos por segundo. Um processador de **3 GHz** gera 3 bilhões de ciclos por segundo.

    1 MHz = 10⁶ ciclos por segundo
    1 GHz = 10⁹ ciclos por segundo

Uma instrução pode consumir mais de um ciclo, e processadores modernos podem concluir várias por ciclo. A quantidade média de instruções por ciclo é chamada de **IPC**. Por isso o *clock* sozinho **não** mede o desempenho.

> [!resolvido] Duração de um ciclo
> Qual é a duração de um ciclo a 2 GHz?
> O período é o inverso da frequência: 1 / (2 × 10⁹) segundo.
> O resultado é 0,5 × 10⁻⁹ s, ou **0,5 nanossegundo**.

Muitos processadores variam a frequência conforme a necessidade. O **modo turbo** a eleva por um tempo, dentro de limites definidos pelo fabricante, e os modos de economia a reduzem. O ***overclock*** é a elevação feita pelo usuário **acima** da especificação: pode aumentar o desempenho, mas eleva o consumo e o calor, causa instabilidade, reduz a vida útil e pode afetar a garantia.

> [!pegadinha] Maior clock não garante mais velocidade
> Entre um chip de 3 GHz e outro de 2,5 GHz, o primeiro **pode perder**. Contam também a arquitetura, o número de núcleos, a *cache* e o tipo de tarefa.

### Núcleos e threads

Um **núcleo** (*core*) é uma unidade de processamento completa, com UC, ULA e registradores próprios. O processador **multinúcleo** (*multicore*) reúne dois ou mais núcleos em um mesmo chip, que executam tarefas em **paralelo**. Há os de dois (*dual-core*), quatro (*quad-core*), seis, oito ou muito mais núcleos.

Dobrar os núcleos **não** dobra a velocidade. O ganho depende de o programa conseguir dividir o trabalho. Uma tarefa que precisa ser feita passo a passo aproveita um núcleo por vez. Em compensação, vários núcleos permitem executar muitas tarefas ao mesmo tempo com frequências menores, o que ajuda a controlar o consumo e o calor.

O **multithreading simultâneo** faz um núcleo físico se apresentar ao sistema como dois processadores lógicos, aproveitando partes ociosas. Na Intel, a tecnologia é chamada de **Hyper-Threading**. Um processador de 8 núcleos com 2 *threads* cada aparece com 16 processadores lógicos, mas continua tendo 8 núcleos físicos. Vários processadores recentes combinam núcleos de **alto desempenho** e núcleos de **eficiência**, voltados ao baixo consumo.

> [!atencao] Núcleo físico e processador lógico
> O Gerenciador de Tarefas do Windows mostra os dois números. *Threads* adicionais **não** são núcleos extras.

### Cache do processador

A **memória *cache*** é uma memória muito rápida, entre os registradores e a RAM, que guarda dados e instruções usados com frequência. Costuma ter níveis: **L1**, o menor e mais rápido, junto de cada núcleo; **L2**, maior e um pouco mais lento; e **L3**, maior ainda, geralmente compartilhado entre os núcleos. Mais *cache* tende a reduzir as esperas pela memória principal.

### Outros fatores

A tabela reúne o que influencia o desempenho.

| Fator | Efeito |
| --- | --- |
| Arquitetura e geração | Define quanto se faz por ciclo |
| Frequência | Ritmo das operações |
| Núcleos e *threads* | Capacidade de paralelismo |
| *Cache* | Menos espera pela memória |
| Tamanho da palavra | Quantidade de bits tratados por vez |
| Refrigeração | Evita redução de velocidade por calor |

O processo de fabricação é descrito em **nanômetros**, referência da geração tecnológica. Valores menores costumam indicar mais transistores e menor consumo, mas o número não é uma medida direta de desempenho.

### Medidas de desempenho

Algumas siglas ajudam a comparar processadores, sem substituir testes com programas reais.

| Medida | Significado |
| --- | --- |
| Hz | Ciclos de relógio por segundo |
| IPC | Instruções concluídas por ciclo |
| MIPS | Milhões de instruções por segundo |
| FLOPS | Operações de ponto flutuante por segundo |
| *Benchmark* | Teste padronizado que gera uma pontuação |

Os **benchmarks** executam tarefas definidas e comparam resultados. Eles são mais úteis que um número isolado de catálogo, desde que o teste se pareça com o uso pretendido. Quem edita vídeo se beneficia de muitos núcleos; quem usa programas antigos de um só fluxo sente mais a velocidade de cada núcleo.

### Gargalos fora do processador

Um processador rápido pode ficar esperando. Pouca memória RAM obriga o sistema a recorrer ao disco, um armazenamento lento atrasa a abertura de arquivos e um barramento limitado restringe as transferências. O desempenho do computador resulta do **conjunto**. Antes de trocar a CPU, vale observar no Gerenciador de Tarefas qual recurso está no limite durante a lentidão.

> [!resolvido] Qual é o gargalo
> Em uma máquina, o uso de CPU fica perto de 15%, a memória está em 95% e o disco em atividade constante.
> O processador está ocioso; a falta de memória força trocas com o disco.
> A melhoria mais provável é **ampliar a RAM**, e não trocar o processador.

## Arquiteturas e palavra

### Conjunto de instruções

A **arquitetura do conjunto de instruções** define quais operações o processador entende, quais registradores usa e como acessa a memória. Programas compilados para uma arquitetura não rodam diretamente em outra sem tradução ou emulação.

Há duas filosofias clássicas de projeto.

| Característica | RISC | CISC |
| --- | --- | --- |
| Significado | *Reduced Instruction Set Computer* | *Complex Instruction Set Computer* |
| Conjunto de instruções | Reduzido e simples | Amplo, com instruções complexas |
| Tamanho das instruções | Em geral fixo | Variável |
| Ciclos por instrução | Em geral poucos | Frequentemente vários |
| Acesso à memória | Instruções próprias de carga e armazenamento | Várias instruções acessam a memória |
| Exemplos | ARM, RISC-V | x86 de Intel e AMD |

O **ARM** domina celulares e *tablets* pela eficiência energética e está presente também em notebooks. O **x86** domina computadores pessoais e servidores. Os processadores x86 atuais traduzem internamente instruções complexas em operações mais simples, de modo que as fronteiras entre as filosofias ficaram menos rígidas.

> [!pegadinha] Mais instruções não é mais velocidade
> É falso que um processador CISC seja **mais rápido** por ter **mais** instruções. RISC significa conjunto **reduzido**; CISC, **complexo**.

Um atalho: **R**ISC é **r**eduzido, e **C**ISC é **c**omplexo.

### Palavra: 32 e 64 bits

A **palavra** é a quantidade de bits que o processador trata naturalmente de uma só vez, relacionada ao tamanho dos registradores. Processadores comuns trabalham com **32** ou **64 bits**. Em um de 64 bits, cada registrador geral guarda 8 bytes.

Os sistemas de 32 bits da família x86 são chamados de **x86**; os de 64 bits, de **x64**. A tabela compara os dois.

| Aspecto | 32 bits | 64 bits |
| --- | --- | --- |
| Bytes por palavra | 4 | 8 |
| Endereços possíveis | 2³² | Até 2⁶⁴ em teoria |
| Memória endereçável usual | Cerca de 4 GB | Muito acima de 4 GB |
| Sistema que executa | Apenas de 32 bits | De 64 bits e, em geral, programas de 32 bits |

Na prática, o limite de endereços de um processador de 64 bits é menor que o teórico e depende do modelo e do sistema operacional. Um sistema de **64 bits** exige processador de 64 bits. Um sistema de 32 bits pode rodar nesse processador, mas sem aproveitar toda a memória. O Windows 11 é fornecido apenas para processadores de 64 bits.

> [!resolvido] Memória instalada em um sistema de 32 bits
> Um computador tem 8 GB de RAM e um Windows de 32 bits. Toda a memória será usada?
> Com 32 bits de endereço: 2³² bytes = 4.294.967.296 bytes = **4 GB**.
> Parte desse espaço ainda é reservada a dispositivos, e o sistema aproveita **menos** de 4 GB.

Para conferir o tipo no Windows, abra **Configurações > Sistema > Sobre**, ou digite `msinfo32` na caixa Executar (Windows + R).

### Virtualização

Os processadores atuais trazem recursos de apoio à **virtualização**, técnica que permite executar várias **máquinas virtuais** sobre o mesmo equipamento, cada uma com seu próprio sistema operacional. Um programa chamado **hipervisor** divide entre elas o processador, a memória e os dispositivos. As tecnologias da Intel (VT-x) e da AMD (AMD-V) fazem parte desse apoio e, em alguns computadores, precisam ser habilitadas no *firmware*. Um servidor virtualizado, por exemplo, pode hospedar o sistema de protocolo e o de escalas em máquinas separadas, aproveitando melhor o mesmo processador.

## Refrigeração e processadores especializados

### Calor

Ao operar, os transistores consomem energia e produzem calor. Para retirá-lo, usa-se uma cadeia: **pasta térmica** entre o chip e o **dissipador**, e o ***cooler*** (ventilador) que sopra ar sobre as aletas, ou um sistema líquido. Se a temperatura passa do limite, o processador **reduz a frequência** ou desliga o computador para se proteger.

O ***cooler*** apenas **resfria**: não fornece energia nem processa dados. A potência de projeto térmico, indicada pela sigla **TDP**, orienta o dimensionamento do sistema de resfriamento.

> [!pegadinha] Pasta térmica e cooler
> A **pasta térmica** melhora a **transferência de calor** entre o processador e o dissipador. Ela não cola as peças nem isola eletricamente como função principal.

### GPU, APU e outros

A **GPU** (unidade de processamento gráfico) tem muitos núcleos simples e executa a mesma operação sobre grande volume de dados, o que serve para gráficos e para cálculos massivos. O termo **APU** designa processadores da AMD que reúnem CPU e GPU no mesmo chip. Muitos chips atuais incluem ainda uma **NPU**, unidade dedicada a tarefas de inteligência artificial.

Os principais fabricantes de processadores para computadores pessoais são **Intel** (famílias Core e Core Ultra) e **AMD** (família Ryzen). Apple e Qualcomm produzem processadores com arquitetura ARM para notebooks.

### Como ler uma especificação

Anúncios costumam resumir o processador em uma linha, por exemplo "6 núcleos, 12 *threads*, 3,2 GHz, até 4,4 GHz em turbo, 18 MB de *cache* L3, soquete específico". Os dois primeiros números descrevem os núcleos físicos e os processadores lógicos; o seguinte é a frequência base; o turbo é o limite temporário em condições favoráveis; a *cache* indica a memória interna do último nível; e o soquete define em quais placas-mãe o chip encaixa.

O nome comercial também carrega pistas: a família, a faixa de desempenho e a geração. Um número maior dentro da mesma geração costuma indicar um modelo superior, mas comparar gerações ou fabricantes só pelo nome leva a erro.

## Mapa da seção

A tabela reúne os conceitos centrais.

| Conceito | Ideia principal |
| --- | --- |
| CPU | Executa as instruções |
| UC | Controla e coordena |
| ULA | Calcula e compara |
| Registradores | Memória mais rápida, dentro do núcleo |
| Ciclo | Busca, decodificação, execução e armazenamento |
| *Clock* | Ciclos por segundo, em hertz |
| Núcleo | Unidade de processamento completa |
| RISC e CISC | Instruções reduzidas ou complexas |
| x86 e x64 | 32 e 64 bits |
| Refrigeração | Pasta térmica, dissipador e *cooler* |

### Para fixar

- A CPU é o processador; o gabinete é só a caixa que abriga os componentes.
- A UC busca, decodifica e coordena; a ULA faz cálculos e operações lógicas.
- Registradores são voláteis e são a memória mais rápida do computador.
- O ciclo de instrução é busca, decodificação, execução e armazenamento.
- O *clock* é medido em hertz e não determina sozinho o desempenho.
- *Overclock* é operar acima da frequência especificada, com mais calor e risco.
- Processador multinúcleo tem dois ou mais núcleos no mesmo chip.
- RISC usa conjunto reduzido de instruções; CISC, conjunto complexo.
- Sistemas de 32 bits endereçam cerca de 4 GB de memória.
- O *cooler* e a pasta térmica servem para retirar calor do processador.
