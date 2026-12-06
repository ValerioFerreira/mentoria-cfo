---
id: "quimica/separacao-misturas"
titulo: "Separação de misturas"
objetivo: "Escolher o método de separação adequado a cada mistura a partir do número de fases e das propriedades dos componentes."
materias: ["quimica"]
base: [{"aula": "quimica/a08", "paginas": "12-34"}]
edital: ["geral:1.1c"]
prerequisitos: ["quimica/materia-substancias-misturas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-15"
fontes: ["UNIFAP, Química I, Separação de misturas (material didático) — https://www2.unifap.br/unienem/files/2024/10/03-SEPARACAO-DE-MISTURAS.pdf — consultado em 2026-11-25", "LibreTexts, 2.10 Separating Mixtures — https://chem.libretexts.org/Bookshelves/Introductory_Chemistry/Introductory_Chemistry_(CK-12)/02%3A_Matter_and_Change/2.10%3A_Separating_Mixtures — consultado em 2026-11-25", "LibreTexts, Fractional Distillation of Non-ideal Mixtures (Azeotropes), trecho sobre etanol e água — https://chem.libretexts.org — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 11.5 Colloids — https://openstax.org/books/chemistry-2e/pages/11-5-colloids — consultado em 2026-11-25"]
notas: "Tamanho abaixo do material-base porque ele dedica muitas páginas a questões comentadas e a figuras de aparelhagem; todos os tópicos estão cobertos. O material-base descreve os flocos como materiais que flutuam; aqui ensinamos que na floculação do tratamento de água os flocos em geral sedimentam na decantação."
---
Quase tudo o que a natureza entrega vem misturado: água com barro, ar com poeira, minério com rocha, petróleo com água salgada. Separar misturas é isolar componentes sem transformá-los em outras substâncias, usando diferenças de propriedades. O assunto aparece em laboratório, no tratamento da água, no refino do petróleo e na cozinha. As provas pedem, quase sempre, o método certo para uma mistura descrita ou a ordem correta de várias operações.

> [!objetivos]
> - Escolher o método pela natureza da mistura e pela propriedade que diferencia os componentes.
> - Descrever os métodos para misturas heterogêneas e homogêneas.
> - Montar sequências de separação em misturas com três ou mais componentes.
> - Interpretar a extração por solvente e as etapas do tratamento de água.

## Como escolher o método

Antes de escolher, responda a duas perguntas. A mistura é **homogênea** (uma fase) ou **heterogênea** (duas ou mais)? E que **propriedade** distingue os componentes: tamanho das partículas, densidade, magnetismo, solubilidade, temperatura de fusão ou de ebulição?

Os processos de separação são, em regra, **físicos**: as substâncias saem como entraram. Métodos mecânicos aproveitam diferenças visíveis ou de movimento e costumam servir para sistemas heterogêneos. Métodos baseados em mudança de estado ou em solubilidade são necessários quando há uma só fase.

A tabela abaixo liga a propriedade explorada aos métodos mais comuns.

| Propriedade diferente | Métodos | Mistura típica |
|---|---|---|
| Tamanho ou aparência | catação, peneiração, filtração | cascalho e areia |
| Densidade | decantação, centrifugação, levigação, ventilação, flotação | água e óleo |
| Magnetismo | separação magnética | limalha de ferro e areia |
| Solubilidade | dissolução fracionada, extração, cristalização | sal e areia |
| Temperatura de fusão ou ebulição | fusão fracionada, destilações | água e acetona |
| Interação com um suporte | cromatografia | corantes de uma tinta |

```mermaid Escolha inicial do tipo de método
flowchart TD
    A["Mistura a separar"] --> B{"Quantas fases?"}
    B -->|"Duas ou mais"| H["Filtrar, decantar, centrifugar"]
    B -->|"Uma"| M["Destilar, evaporar, cristalizar, extrair"]
    H --> R["Fase restante homogênea?"]
    R -->|"Sim"| M
```

> [!bizu] Comece pelo que está visível
> Em misturas com várias fases, retire primeiro as fases que se separam mecanicamente. Só depois ataque a solução que sobrar, por destilação ou evaporação.

## Sólidos misturados com sólidos

Quando os componentes são sólidos, o método aproveita tamanho, densidade, magnetismo, solubilidade ou temperatura de mudança de estado.

### Métodos mecânicos

- **Catação**: retirada manual ou com pinça de pedaços distintos pela aparência ou pelo tamanho, como pedras no feijão ou recicláveis numa esteira de lixo.
- **Peneiração (tamisação)**: uma malha retém os grãos maiores e deixa passar os menores. É usada em obras para separar areia de cascalho.
- **Ventilação**: uma corrente de ar arrasta o componente menos denso, como as cascas que se soltam dos grãos beneficiados.
- **Levigação**: uma corrente de água arrasta o sólido menos denso e deixa o mais denso. É o princípio usado no garimpo para separar areia de partículas de ouro.
- **Separação magnética**: um ímã atrai os materiais ferromagnéticos, como ferro, níquel e cobalto. Latas de ferro saem; latas de alumínio ficam.

> [!pegadinha] Nem todo metal é atraído
> Alumínio, cobre e ouro não são atraídos por um ímã comum. Em uma mistura de limalha de ferro e pó de alumínio, o ímã separa apenas o ferro.

### Métodos que usam líquidos ou calor

- **Dissolução fracionada**: adiciona-se um solvente que dissolve apenas um dos sólidos. Em sal e areia, a água dissolve o sal; a areia é retida na filtração, e o sal volta por evaporação.
- **Flotação por densidade**: coloca-se a mistura em um líquido que não dissolve os sólidos e tem densidade intermediária. Um sólido flutua e o outro afunda. Serve para separar serragem e areia na água, ou tipos de plástico em salmoura.
- **Flotação com bolhas**: na mineração e no tratamento de água, injeta-se ar. As bolhas se prendem a partículas que repelem a água e as levam à superfície, onde se forma uma espuma removível.
- **Fusão fracionada**: aquece-se a mistura até que o componente de menor temperatura de fusão derreta e escoe, como o enxofre misturado à areia.
- **Sublimação**: aquece-se a mistura para que um sólido que sublima passe a vapor e depois volte a sólido numa superfície fria. É o caso do iodo misturado a areia.

A tabela a seguir compara os métodos para sólidos.

| Método | Diferença usada | Exemplo |
|---|---|---|
| Catação | aparência e tamanho | recicláveis no lixo |
| Peneiração | tamanho do grão | areia e brita |
| Ventilação e levigação | densidade, com ar ou água | casca e grão; ouro e areia |
| Separação magnética | atração por ímã | ferro e areia |
| Dissolução fracionada | solubilidade | sal e areia |
| Fusão e sublimação | temperatura e passagem a vapor | enxofre ou iodo com areia |

## Sólido em líquido e líquidos que não se misturam

Aqui a mistura é heterogênea, e há pelo menos uma fase líquida ou gasosa em que a outra está dispersa.

### Sedimentação, decantação e sifonação

Em repouso, as partículas mais densas descem: é a **sedimentação**. A **decantação** é a etapa seguinte, em que se retira o líquido de cima, o **sobrenadante**, inclinando o recipiente. Quando ele é retirado por um tubo que aproveita a diferença de nível, fala-se em **sifonação**. Muitos autores chamam o conjunto todo de decantação.

Para dois líquidos imiscíveis, usa-se o **funil de decantação**, também chamado funil de separação ou de bromo. Agita-se, deixa-se em repouso e abre-se a torneira inferior. Sai primeiro o líquido **mais denso**, que ficou embaixo. O menos denso permanece no funil.

> [!atencao] Quem fica embaixo
> Óleo, gasolina e hexano são menos densos que a água e ficam por cima. Solventes clorados, como o clorofórmio e o tetracloreto de carbono, são mais densos e ficam por baixo.

### Centrifugação

A **centrifugação** acelera a sedimentação girando a amostra em alta velocidade. O efeito equivale a uma gravidade muito maior, e partículas pequenas, que demorariam horas para descer, se depositam em minutos. É usada para separar as células do sangue do plasma e para retirar água da roupa na máquina de lavar.

### Filtração

Na **filtração**, a mistura passa por um material poroso que retém o sólido e deixa passar o fluido. O que atravessa é o **filtrado**; o retido é o resíduo. A coagem do café e o filtro de ar de um veículo são exemplos. Em cilindros e máscaras de ar, filtros retêm partículas de um gás.

- **Filtração simples**: o líquido atravessa o papel de filtro pela ação da gravidade. Dobrar o papel em pregas aumenta a área de contato e acelera o processo.
- **Filtração a vácuo**: usa o funil de Büchner e o frasco **kitassato**, ligado a uma bomba. A pressão reduzida dentro do frasco faz a pressão externa empurrar o líquido, e a filtração fica muito mais rápida. É indicada para sólidos finos ou quando se quer o sólido mais seco.

> [!pegadinha] Filtrar não separa solução
> Sal dissolvido atravessa o papel junto com a água. Uma solução não se separa por filtração, decantação nem centrifugação comum.

### Floculação

Partículas muito finas, como as que deixam a água turva, quase não sedimentam. Na **coagulação**, um reagente, como o sulfato de alumínio, neutraliza as cargas que as mantêm afastadas. Na **floculação**, agitação lenta faz as partículas se juntarem em **flocos** maiores, que depois são retirados por decantação ou flotação.

> [!resolvido] Escolher entre decantar e centrifugar
> **Enunciado.** Um laboratório de um hospital precisa separar, em poucos minutos, as células do sangue do plasma. Qual o método?
>
> **Análise.** O sangue é uma dispersão em que as células são mais densas que o plasma. A decantação demoraria muito. A filtração comum não é adequada para essa amostra.
>
> **Resposta:** centrifugação, que acelera a sedimentação pela rotação.

### Exemplos do dia a dia

Reconhecer o método em uma cena comum é um item frequente. O aspirador de pó retém a poeira em um filtro: filtração de um sólido em um gás. A caixa d'água acumula barro no fundo: sedimentação. A água que se despeja devagar para escorrer o arroz lavado é uma decantação. A nata que se separa do leite aquecido e deixado em repouso também sobe por diferença de densidade, em uma separação do mesmo tipo.

Para escolher, observe quem é o sólido, quem é o fluido e se as partículas têm tamanho suficiente para serem retidas ou para afundar em tempo razoável. Quando as partículas são muito pequenas, como em dispersões coloidais, filtros comuns deixam passar tudo. Nesse caso recorre-se à centrifugação, à coagulação ou a membranas com poros muito finos.

## Misturas homogêneas

Uma fase só não se separa por métodos mecânicos. É preciso explorar mudança de estado, solubilidade ou interação com um suporte.

### Evaporação e destilação simples

Na **evaporação**, deixa-se o solvente passar a vapor e se perder. Interessa só o sólido, como nas salinas, onde a água do mar evapora ao sol e deixa o sal.

Na **destilação simples**, o líquido ferve, o vapor passa por um **condensador** resfriado com água e é recolhido como **destilado**. Recuperam-se o solvente e o soluto. É o método para separar água de sal dissolvido. Ela também serve para dois líquidos com temperaturas de ebulição bem distantes.

A aparelhagem tem balão de destilação, termômetro, condensador, manta ou chapa de aquecimento e frasco coletor. A água de refrigeração entra pela parte baixa do condensador e sai pela alta, para que ele fique cheio.

### Destilação fracionada

Quando os líquidos miscíveis têm temperaturas de ebulição **próximas**, acrescenta-se uma **coluna de fracionamento** entre o balão e o condensador. Dentro dela, o vapor condensa e evapora várias vezes, enriquecendo-se no componente **mais volátil**, que chega primeiro ao condensador. Serve para acetona e água e, em escala industrial, para separar as frações do petróleo em torres. No petróleo, cada fração recolhida ainda é uma mistura de hidrocarbonetos com faixas de ebulição próximas.

```mermaid Etapas da destilação fracionada
flowchart LR
    B["Balão aquecido"] --> C["Coluna: condensa e reevapora"]
    C --> D["Vapor rico no mais volátil"]
    D --> E["Condensador"]
    E --> F["Destilado"]
```

Há um limite. Em uma **mistura azeotrópica**, vapor e líquido têm a mesma composição e a mistura ferve como substância pura. Etanol e água formam um azeótropo com cerca de 95,6% de etanol em massa, que ferve a 78,2 °C. Por isso, a destilação fracionada comum não produz etanol totalmente anidro.

> [!pegadinha] Fracionada não rompe azeótropo
> Um item que prometa separar completamente um azeótropo por destilação fracionada comum, sob a mesma pressão, está errado. São necessários outros recursos, como agentes desidratantes.

### Qual destilação escolher

A decisão depende do que está dissolvido e da distância entre as temperaturas de ebulição. A tabela abaixo organiza os três casos mais cobrados.

| Mistura | Exemplo | Destilação |
|---|---|---|
| Sólido não volátil em líquido | salmoura | simples: o sal fica no balão |
| Líquidos miscíveis, ebulições distantes | água e etilenoglicol (100 °C e cerca de 197 °C) | simples |
| Líquidos miscíveis, ebulições próximas | metanol e etanol (cerca de 65 °C e 78 °C) | fracionada |

Na destilação simples de dois líquidos, o primeiro destilado é rico no componente mais volátil, mas carrega um pouco do outro. Quanto mais próximas as temperaturas, pior a pureza, e a coluna passa a ser necessária. O termômetro fica no alto, junto à saída para o condensador, para medir a temperatura do vapor que está sendo recolhido.

Controle a taxa de aquecimento: se o líquido ferve com violência, gotas passam para o condensador e contaminam o destilado. Por isso colocam-se no balão **pérolas de vidro** ou pedras de ebulição, que ajudam a formar bolhas pequenas e regulares. Nunca se aquece um sistema totalmente fechado, porque a pressão do vapor pode romper o vidro.

### Destilação por arraste a vapor

Muitas substâncias aromáticas se decompõem se aquecidas até o próprio ponto de ebulição. No **arraste a vapor**, passa-se vapor de água por material vegetal, como cascas de laranja. O vapor leva junto os componentes voláteis pouco solúveis em água. Os vapores condensam, e o **óleo essencial** se separa da água por decantação. A mistura ferve abaixo de 100 °C, o que poupa o produto.

### Liquefação fracionada

Misturas gasosas, como o ar, podem ser **liquefeitas** por compressão e resfriamento intenso. Em seguida, aquece-se o líquido aos poucos, e cada gás é recolhido na sua temperatura de ebulição. O nitrogênio, que ferve a temperatura mais baixa, sai antes do oxigênio.

### Cristalização e solidificação fracionada

Na **cristalização**, o sólido impuro é dissolvido em solvente quente até formar solução concentrada. Ao esfriar devagar, ou ao evaporar o solvente, forma-se o cristal da substância principal, e as impurezas tendem a ficar na solução. A **cristalização fracionada** repete o processo ou usa solubilidades diferentes para obter sólidos um de cada vez.

Cristalização e **precipitação** diferem no ritmo. A cristalização é lenta e seletiva, gerando cristais organizados e mais puros. A precipitação é rápida, e o sólido pode arrastar impurezas.

Na **solidificação fracionada**, resfria-se uma mistura líquida até que o componente de maior temperatura de solidificação se torne sólido primeiro e possa ser separado.

### Cromatografia

Na **cromatografia**, uma fase **móvel** (líquido ou gás) carrega os componentes através de uma fase **estacionária** (papel, sílica). Cada componente interage de um modo e anda a uma velocidade própria. Em uma tira de papel com um ponto de tinta, mergulhada em álcool, os corantes sobem em alturas diferentes. É usada para identificar e separar pequenas quantidades de substâncias.

> [!esquema] Misturas homogêneas
> | Quero recuperar | Mistura | Método |
> |---|---|---|
> | só o sólido | sólido dissolvido | evaporação |
> | sólido e solvente | sólido dissolvido | destilação simples |
> | líquidos de ebulição próxima | líquidos miscíveis | destilação fracionada |
> | gases do ar | gases | liquefação fracionada |
> | pigmentos | solução de corantes | cromatografia |

## Extração por solventes

Na **extração**, um solvente retira seletivamente um componente de uma mistura. Se a matriz é sólida, fala-se em extração **sólido-líquido**, como a água quente que retira do pó os componentes do café. No laboratório, o **extrator Soxhlet** repete o processo: o solvente ferve, condensa sobre a amostra, enche a câmara e retorna ao balão por um sifão. O mesmo solvente é reaproveitado várias vezes.

Na extração **líquido-líquido**, os dois solventes precisam ser **imiscíveis**. Agita-se no funil de separação, o soluto passa para a fase em que é mais solúvel, e as fases são recolhidas separadamente. A divisão do soluto é descrita pelo **coeficiente de partição**:

    K = concentração na fase 2 / concentração na fase 1

Quanto maior `K`, maior a preferência do soluto pela fase 2. Várias extrações com porções pequenas retiram mais que uma única extração com todo o solvente.

> [!resolvido] Etanol retirado da gasolina pela água
> **Enunciado.** Em uma proveta, 50 mL de uma amostra de gasolina com etanol são agitados com 50 mL de salmoura. Após o repouso, a fase aquosa mede 65 mL. Qual o teor de etanol em volume na amostra?
>
> **Passo 1:** o etanol é mais solúvel na água e migra para a fase aquosa, que cresce 65 − 50 = 15 mL.
>
> **Passo 2:** teor = 15 / 50 = 0,30.
>
> **Resposta:** **30% de etanol** em volume. O ensaio ignora pequenas variações de volume na mistura.

> [!resolvido] Uma extração grande ou duas pequenas
> **Enunciado.** Há 1,0 g de soluto em 100 mL de água, e um solvente imiscível tem K = 4 (fase orgânica sobre fase aquosa). Compare uma extração com 100 mL com duas extrações de 50 mL.
>
> **Fórmula da fração que fica na água em cada extração:** f = V(água) / (K · V(org) + V(água)).
>
> **Uma vez:** f = 100 / (400 + 100) = 0,20. Extraem-se 0,80 g.
>
> **Duas vezes:** em cada uma, f = 100 / (200 + 100) = 1/3. Restam (1/3)² = 0,11 g, e extraem-se cerca de **0,89 g**.

> [!atencao] Condição para extrair
> O solvente extrator deve dissolver bem o soluto, não reagir com ele, não se misturar com o solvente original e ser fácil de remover depois, em geral por evaporação ou destilação.

Depois da extração, o soluto está dissolvido no novo solvente. Para obtê-lo isolado, evapora-se o solvente, que pode ser recuperado por destilação. A extração, portanto, costuma ser apenas a primeira etapa de uma sequência.

## Tratamento de água e sequências de separação

Uma estação convencional combina vários métodos em ordem. A tabela abaixo mostra o papel de cada etapa.

| Etapa | O que faz |
|---|---|
| Gradeamento | retém materiais grandes na captação |
| Coagulação | adiciona coagulante, como sulfato de alumínio |
| Floculação | agitação lenta forma flocos |
| Decantação | os flocos sedimentam nos tanques |
| Filtração | areia e carvão retêm partículas restantes |
| Desinfecção | o cloro elimina microrganismos |
| Fluoretação | adiciona flúor para prevenir cáries |

A desinfecção e a fluoretação não são métodos de separação: são tratamentos químicos acrescentados depois.

Nas sequências com vários componentes, siga a lógica: retire o que tem propriedade exclusiva (como o ferro com ímã), depois use a solubilidade, em seguida separe fases e, por último, trate a solução.

Ao ler um enunciado, escreva a lista de componentes e marque, ao lado de cada um, a propriedade que o distingue dos demais. A ordem correta costuma aparecer sozinha. Desconfie de alternativas que mandam destilar uma mistura com sólidos insolúveis antes de filtrar, ou que usam filtração para recuperar algo dissolvido.

> [!resolvido] Cinco componentes em um frasco
> **Enunciado.** Separe uma mistura de limalha de ferro, areia, sal de cozinha e água com óleo vegetal.
>
> **Passo 1:** passar o ímã e retirar o ferro.
>
> **Passo 2:** filtrar, para reter a areia (o sal está dissolvido na água).
>
> **Passo 3:** decantar o filtrado no funil de separação: o óleo, menos denso, fica acima da salmoura.
>
> **Passo 4:** destilar a salmoura para recuperar água e sal.
>
> **Resposta:** separação magnética, filtração, decantação e destilação simples, nessa ordem.

## Mapa da seção

```mermaid Métodos de separação por tipo de mistura
flowchart TD
    S["Separação de misturas"]
    S --> SS["Sólidos: catação, peneira, ímã, dissolução"]
    S --> HL["Heterogênea com líquido: decantar, centrifugar, filtrar"]
    S --> HO["Homogênea: evaporar, destilar, cristalizar"]
    S --> EX["Extração por solvente"]
    HL --> ETA["Água: coagular, flocular, decantar, filtrar"]
```

### Para fixar
- Escolha o método pelo número de fases e pela propriedade que diferencia os componentes.
- Decantação aproveita densidade; no funil de separação sai primeiro o líquido mais denso.
- Centrifugação acelera a sedimentação por rotação.
- Filtração retém sólido insolúvel e não separa soluções; a vácuo é mais rápida.
- Destilação simples separa sólido dissolvido ou líquidos de ebulição distante.
- Destilação fracionada separa líquidos de ebulição próxima, mas não rompe azeótropos.
- Arraste a vapor extrai substâncias voláteis sensíveis ao calor, como óleos essenciais.
- Liquefação fracionada separa os gases do ar.
- Extração líquido-líquido exige solventes imiscíveis.
- Na água tratada: coagulação, floculação, decantação, filtração e desinfecção.
