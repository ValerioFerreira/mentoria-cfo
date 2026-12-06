---
id: "quimica/estados-fisicos-mudancas"
titulo: "Estados físicos e mudanças de estado"
objetivo: "Caracterizar os estados da matéria e interpretar mudanças de estado, curvas de aquecimento e diagramas de fases."
materias: ["quimica"]
base: [{"aula": "quimica/a05", "paginas": "29-40"}, {"aula": "quimica/a00", "paginas": "18-26"}]
edital: ["geral:1.7a"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-15"
fontes: ["OpenStax, Chemistry 2e, 10.3 Phase Transitions — https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 10.4 Phase Diagrams — https://openstax.org/books/chemistry-2e/pages/10-4-phase-diagrams — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 1.4 Measurements (densidades) — https://openstax.org/books/chemistry-2e/pages/1-4-measurements — consultado em 2026-11-25", "LibreTexts, Fractional Distillation of Non-ideal Mixtures (Azeotropes), trecho sobre etanol e água — https://chem.libretexts.org — consultado em 2026-11-25", "LibreTexts, Liquid-Solid Phase Diagrams: Tin and Lead, trecho sobre o eutético — https://chem.libretexts.org — consultado em 2026-11-25"]
notas: "Tamanho em cerca de 54% da referência: o material-base repete as mesmas definições em duas aulas e dedica páginas a questões comentadas; todos os tópicos estão cobertos. As evidências de reação ficam na seção de fenômenos físicos e químicos; o antigo bloco duplicado sobre dilatação anômala foi fundido ao primeiro (retirado de blocos)."
costura: "feita"
origem: [{"trecho": "quimica/a05/s02", "partes": "todas"}, {"trecho": "quimica/a00/s02", "partes": ["Diagrama de Fases: Equilíbrio e Pontos Notáveis"]}, {"trecho": "quimica/a00/s04", "partes": ["Dilatação Anômala da Água e de Outros Materiais"]}]
blocos: [{"titulo": "Os estados físicos fundamentais da matéria", "trecho": "quimica/a05/s02"}, {"titulo": "Distinção conceitual: temperatura, calor e energia interna", "trecho": "quimica/a05/s02"}, {"titulo": "O comportamento anômalo da água e a dilatação no congelamento", "trecho": "quimica/a05/s02"}, {"titulo": "Mudanças de estado físico: processos endotérmicos e exotérmicos", "trecho": "quimica/a05/s02"}, {"titulo": "As três modalidades de vaporização", "trecho": "quimica/a05/s02"}, {"titulo": "Determinação do estado físico a partir dos pontos de fusão e ebulição", "trecho": "quimica/a05/s02"}, {"titulo": "Curvas de aquecimento: substâncias puras versus misturas", "trecho": "quimica/a05/s02"}, {"titulo": "Diagrama de Fases: Equilíbrio e Pontos Notáveis", "trecho": "quimica/a00/s02"}]
---
Sólido, líquido e gasoso são formas de organização das mesmas partículas. Mudar de um estado para outro exige trocar energia ou alterar a pressão, sem transformar a substância. O assunto explica situações de escritório e de ocorrência: a água que absorve calor ao vaporizar, o cilindro de ar respirável, o botijão de gás liquefeito. Em acidentes com tanques de gás liquefeito aquecidos pelo fogo, a pressão interna sobe até romper o recipiente, com expansão violenta do vapor (fenômeno conhecido pela sigla BLEVE). As provas cobram os nomes das mudanças, o sentido do calor, as curvas de aquecimento e o diagrama de fases.

> [!objetivos]
> - Caracterizar os estados sólido, líquido e gasoso quanto à forma, volume e energia.
> - Compreender a distinção física rigorosa entre calor, temperatura e energia interna.
> - Explicar a dilatação anômala da água e suas consequências estruturais e ecológicas.
> - Classificar as mudanças de estado e diferenciar evaporação, ebulição e calefação.
> - Ler curvas de aquecimento e diagramas de fases e calcular o calor envolvido.

## Os estados físicos fundamentais da matéria

A matéria é tudo aquilo que possui massa e ocupa lugar no espaço. O estado de agregação resulta do balanço entre duas forças opostas:

1. **Forças de coesão atrativa:** decorrem das interações intermoleculares. Elas aproximam as partículas e mantêm o arranjo ordenado.
2. **Energia cinética de agitação térmica:** decorre da velocidade das partículas. Ela é proporcional à temperatura absoluta e tende a dispersar a matéria.

A matéria manifesta-se convencionalmente em três estados: sólido, líquido e gasoso. Sob temperaturas extremas, surge o plasma como quarto estado da matéria, caracterizado por elétrons livres e íons gasosos em alta energia.

```mermaid Balanço entre Coesão e Energia Cinética
flowchart LR
    A["Estado Sólido (Baixa Energia Cinética)"] -->|"Aquecimento"| B["Estado Líquido (Energia Intermediária)"]
    B -->|"Aquecimento"| C["Estado Gasoso (Alta Energia Cinética)"]
    A -.->|"Coesão Eletrostática Máxima"| A
    C -.->|"Agitação Térmica Supera a Coesão"| C
```

A seguir, cada estado é descrito pela organização, pelo movimento, pela forma e pela compressibilidade.

### Estado sólido

No estado sólido, as forças atrativas intermoleculares predominam sobre a agitação térmica.

- **Organização microscópica:** as partículas ficam muito próximas. Elas formam retículos cristalinos rígidos com distâncias mínimas.
- **Movimento:** as partículas não possuem translação livre. Elas realizam apenas vibrações ao redor de posições fixas de equilíbrio.
- **Forma e volume:** o sólido tem forma própria e volume fixo. Ele independe do formato do recipiente em que seja colocado.
- **Compressibilidade:** praticamente nula. Não existem espaços vazios apreciáveis entre as partículas no retículo.

### Estado líquido

No estado líquido, forças de atração e energia cinética encontram-se em equilíbrio dinâmico aproximado.

- **Organização microscópica:** as partículas continuam muito próximas. Porém, não há ordem rígida de longo alcance.
- **Movimento:** as partículas têm energia para deslizar e rolar umas sobre as outras de forma contínua. Isso confere fluidez ao líquido.
- **Forma e volume:** o líquido tem volume próprio e constante. Sua forma é variável, tendo a capacidade de assumir o formato de qualquer recipiente, frasco ou copo.
- **Compressibilidade:** muito baixa. O líquido resiste fortemente a reduções forçadas de volume sob pressão externa.

### Estado gasoso

No estado gasoso, a energia cinética supera amplamente as forças atrativas de coesão intermoleculares.

- **Organização microscópica:** as partículas ficam muito afastadas no espaço. As distâncias mútuas superam dezenas de vezes as dimensões atômicas.
- **Movimento:** as partículas movem-se com total liberdade e alta velocidade. O movimento é retilíneo, caótico e desordenado.
- **Forma e volume:** os gases possuem forma e volume variáveis. Eles expandem-se até ocupar todo o espaço volumétrico disponível.
- **Compressibilidade:** altíssima. Pelo grande espaço vazio entre as partículas, grandes volumes de gás cabem em cilindros pequenos. Isso ocorre nos cilindros de ar respirável dos servidores e botijões de GLP.

A tabela a seguir reúne essas diferenças.

| Característica | Estado Sólido | Estado Líquido | Estado Gasoso |
| :--- | :--- | :--- | :--- |
| Distância média entre partículas | Mínima (muito próximas) | Intermediária (próximas) | Máxima (muito afastadas) |
| Organização estrutural | Rígida e ordenada | Desordenada com mobilidade | Totalmente caótica |
| Liberdade de movimento | Apenas vibração | Translação e deslizamento | Movimento caótico livre |
| Forma | Própria e fixa | Variável (adota o frasco ou copo) | Variável (ocupa o ambiente) |
| Volume | Próprio e constante | Próprio e constante | Variável (expansível) |
| Compressibilidade | Quase nula | Muito baixa | Muito elevada |
| Energia cinética média | Menor | Intermediária | Maior |

```mermaid Comparação da Organização Espacial dos Estados
flowchart TD
    A["Sólido: Partículas Compactas em Posições Fixas"] --> B["Líquido: Partículas Próximas que Escoam"]
    B --> C["Gás: Partículas Esparsas com Movimento Caótico"]
```

## Distinção conceitual: temperatura, calor e energia interna

Três grandezas aparecem em quase todo item sobre mudança de estado.

1. **Temperatura:** mede a energia cinética média de agitação das partículas constituintes. Quanto maior a velocidade média das moléculas, maior a temperatura registrada no termômetro.
2. **Calor:** é a energia térmica em trânsito motivada exclusivamente por uma diferença de temperatura entre sistemas. O calor flui espontaneamente do corpo mais quente para o mais frio até o equilíbrio térmico. Um corpo não possui calor; ele recebe ou transfere calor.
3. **Energia interna:** é a soma de todas as energias microscópicas do sistema. Ela inclui a energia cinética de translação, rotação e vibração, somada à energia potencial das ligações químicas e interações intermoleculares.

### Calor sensível e calor latente

Quando o calor altera a temperatura sem mudar o estado, ele é chamado **calor sensível** e se calcula por:

    Q = m · c · ΔT

Nessa expressão, `m` é a massa, `c` é o calor específico e `ΔT` é a variação de temperatura. Quando o calor muda o estado à temperatura constante, é **calor latente**:

    Q = m · L

A letra `L` é o calor latente da mudança, ou seja, a energia por unidade de massa. Os valores abaixo, para a água a 1 atm, bastam para a maioria dos cálculos.

| Grandeza da água | Valor aproximado |
|---|---|
| Calor específico do gelo | 2,09 J/(g·°C) |
| Calor específico do líquido | 4,18 J/(g·°C) |
| Calor específico do vapor | 1,86 J/(g·°C) |
| Calor latente de fusão (0 °C) | cerca de 334 J/g |
| Calor latente de vaporização (100 °C) | cerca de 2.260 J/g |

O calor de vaporização é quase sete vezes o de fusão. Separar completamente as moléculas custa muito mais do que apenas desfazer a rede rígida do gelo. É por isso que a água, ao virar vapor, retira tanta energia de um material em chamas.

> [!atencao]
> **Constância Térmica na Mudança de Fase**
> Durante a mudança de estado de uma substância pura a pressão constante, a temperatura permanece perfeitamente fixa do início ao fim da transformação.
> Todo o calor fornecido é consumido para romper ou rearranjar interações intermoleculares (calor latente). A energia cinética média das partículas não muda durante essa etapa.

## O comportamento anômalo da água e a dilatação no congelamento

A maioria das substâncias presentes na natureza contrai-se ao resfriar e solidificar. Pela relação d = m / V, a redução de volume para uma mesma massa eleva a densidade da fase sólida, fazendo o sólido afundar no próprio líquido.

A água apresenta um comportamento inverso, denominado anomalia térmica da água:

- Entre 0 °C e 4 °C, ao ser aquecida sob pressão normal de 1 atm, a água sofre contração volumétrica em vez de dilatação.
- A água atinge volume mínimo e densidade máxima a exatamente 4 °C, onde sua densidade atinge 1,000 g/cm³ (ou 1.000 kg/m³).

Ao resfriar de 4 °C para 0 °C, ocorre uma profunda reorganização molecular:

1. Na água líquida, as moléculas movem-se com relativa desordem. Elas agrupam-se com grande proximidade espacial.
2. Ao congelar a 0 °C, cada molécula fixa-se em um arranjo tetraédrico rígido sustentado por 4 ligações de hidrogênio.
3. Essa estrutura cria um retículo hexagonal aberto com amplos espaços vazios no interior do cristal de gelo.

```mermaid Origem da Dilatação Anômala da Água
flowchart LR
    A["Água Líquida (4 °C): Empacotamento Máximo (d = 1,00 g/cm³)"] -->|"Resfriamento a 0 °C"| B["Gelo Sólido (0 °C): Retículo Hexagonal Aberto"]
    B --> C["Expansão Volumétrica de ~9% a 10%"]
    C --> D["Menor Densidade do Gelo (d ≈ 0,92 g/cm³) -> Gelo Flutua"]
```

Por causa dessa estrutura aberta, a mesma massa expande de 9% a 10% ao virar gelo:

- Para conter 100 litros de água líquida a 4 °C, são necessários aproximadamente 100 quilos de massa.
- Para conter os mesmos 100 litros com gelo a 0 °C, bastam cerca de 92 quilos de gelo (100 L × 0,917 kg/L ≈ 91,7 kg).

Como o gelo tem densidade menor (cerca de 0,92 g/cm³) que a água líquida (1,00 g/cm³), ele flutua na água líquida. É por essa razão que pedras de gelo flutuam em um copo com água, suco ou drinques servidos em casa.

### Repercussões operacionais e ecológicas da anomalia da água

Essa propriedade singular gera impactos práticos importantes:

- **Ruptura de recipientes:** uma garrafa de vidro cheia e tampada, esquecida no congelador, pode estourar. A água ocupa mais volume ao virar gelo e empurra as paredes rígidas. Em locais muito frios, canalizações de combate a incêndio cheias de água rompem pelo mesmo motivo, e por isso podem exigir drenagem ou proteção contra o congelamento.
- **Preservação de vida aquática:** no inverno rigoroso, a superfície de lagos atinge 0 °C e congela primeiro, formando uma camada de gelo flutuante. Como o gelo é um ótimo isolante térmico, ele retém o calor no fundo. No leito do lago, a água permanece líquida na temperatura de densidade máxima (4 °C), mantendo peixes e plantas vivos.

A água não é o único material que se expande ao solidificar. O gálio, o bismuto, o silício e o germânio também aumentam de volume nessa passagem. Eles são exceções à regra geral da contração.

> [!pegadinha]
> **Densidade da Água a 4 °C versus Gelo a 0 °C**
> A água líquida atinge sua densidade máxima a 4 °C.
> Ao congelar a 0 °C, ela expande e fica menos densa. Por isso, os blocos de gelo e icebergs flutuam com cerca de 90% do volume submerso e 10% emerso.

## Mudanças de estado físico: processos endotérmicos e exotérmicos

As mudanças de estado físico são fenômenos puramente físicos. A identidade molecular da substância química permanece intacta. Modificam-se apenas o espaçamento, o movimento e a energia das partículas.

As transições de fase dividem-se conforme o fluxo de calor:

1. **Processos endotérmicos:** ocorrem com absorção líquida de calor do meio externo (fusão, vaporização e sublimação).
2. **Processos exotérmicos:** ocorrem com liberação líquida de calor para o meio externo (solidificação, condensação e deposição).

```mermaid Nomenclatura das Transições de Fase
flowchart LR
    subgraph Endotérmico ["Processos Endotérmicos (Absorção de Calor)"]
        S1["Sólido"] -->|"Fusão"| L1["Líquido"]
        L1 -->|"Vaporização"| G1["Gás"]
        S1 -->|"Sublimação Direta"| G1
    end
    subgraph Exotérmico ["Processos Exotérmicos (Liberação de Calor)"]
        G2["Gás"] -->|"Condensação / Liquefação"| L2["Líquido"]
        L2 -->|"Solidificação"| S2["Sólido"]
        G2 -->|"Deposição / Ressublimação"| S2
    end
```

Veja o que caracteriza cada transição.

- **Fusão:** passagem do estado sólido para o líquido com absorção de calor. Ocorre no ponto de fusão (PF). Para a água a 1 atm, PF = 0 °C.
- **Solidificação:** passagem do líquido para o sólido com liberação de calor. Ocorre na mesma temperatura do ponto de fusão.
- **Vaporização:** passagem do líquido para o gasoso com absorção de calor. Pode ocorrer em qualquer temperatura, pela superfície (evaporação, como o suor que seca na pele a 37 °C); a ebulição, que envolve todo o líquido, ocorre no ponto de ebulição (PE). Para a água a 1 atm, PE = 100 °C.
- **Condensação ou liquefação:** passagem do gasoso para o líquido com liberação de calor. É comum falar em condensação para um vapor que volta a líquido e em liquefação quando um gás é transformado em líquido por frio ou pressão.
- **Sublimação:** passagem direta do sólido para o gasoso sem fase líquida intermediária. Exemplos: gelo seco (CO₂ sólido), naftalina e iodo.
- **Deposição ou ressublimação:** passagem direta do gasoso para o sólido com liberação de calor. Exemplo: formação de geada nas manhãs frias de inverno.

A tabela a seguir resume as seis transições.

| Mudança de Fase | Estado Inicial | Estado Final | Sentido Energético | Temperatura (Água a 1 atm) |
| :--- | :--- | :--- | :--- | :--- |
| Fusão | Sólido | Líquido | Endotérmico (ganha calor) | 0 °C (PF) |
| Solidificação | Líquido | Sólido | Exotérmico (perde calor) | 0 °C (PF) |
| Vaporização | Líquido | Gás | Endotérmico (ganha calor) | Ebulição a 100 °C (PE); evaporação em qualquer temperatura |
| Condensação / Liquefação | Gás | Líquido | Exotérmico (perde calor) | 100 °C no PE; o vapor também condensa abaixo dele |
| Sublimação | Sólido | Gás | Endotérmico (ganha calor) | À temperatura ambiente no CO₂ |
| Deposição / Ressublimação | Gás | Sólido | Exotérmico (perde calor) | Geada no inverno |

## As três modalidades de vaporização

A vaporização pode ocorrer por três mecanismos operacionais distintos que variam em velocidade e dinâmica térmica:

### Evaporação

É uma vaporização lenta, espontânea e suave. Ela ocorre exclusivamente na superfície livre do líquido.

- Acontece em qualquer temperatura na qual a substância permaneça líquida, abaixo do ponto de ebulição.
- Decorre do fato estatístico de que certas moléculas superficiais possuem energia cinética suficiente para escapar da atração das vizinhas.
- Exemplos: secagem de roupas no varal, poças de chuva secando no asfalto e suor corporal que resfria a pele ao evaporar.

### Ebulição

É uma vaporização rápida, turbulenta e vigorosa que envolve todo o volume líquido.

- Ocorre em temperatura fixa e determinada para dada pressão ambiente (ponto de ebulição).
- Inicia-se quando a pressão máxima de vapor do líquido iguala a pressão atmosférica circundante.
- Apresenta formação intensa de bolhas de vapor no interior do líquido, que sobem e se rompem na superfície. Exemplo: água em uma panela no fogão aquecida pela chama até 100 °C sob 1 atm.

### Calefação

É um processo de vaporização muito rápido, quase instantâneo e violento.

- Ocorre quando gotas de líquido tocam uma superfície sólida aquecida a temperatura muito superior ao ponto de ebulição do líquido.
- Uma camada delgada de vapor forma-se sob a gota, funcionando como colchão térmico que faz a gota deslizar e chiar enquanto evapora em frações de segundo. Exemplo: gotas de água espirradas sobre uma chapa metálica de fogão muito quente ou frigideira em brasa.

```mermaid Modalidades de Vaporização
flowchart LR
    A["Vaporização"] --> B["Evaporação: Lenta, Superficial, em Qualquer Temperatura"]
    A --> C["Ebulição: Rápida, Turbulenta, com Bolhas no Ponto de Ebulição"]
    A --> D["Calefação: Instantânea e Violenta sobre Superfície Superaquecida"]
```

### Pressão de vapor e ponto de ebulição

Em um recipiente fechado, parte do líquido evapora e parte do vapor volta a se condensar. Quando as duas velocidades se igualam, o vapor exerce uma pressão constante, a **pressão de vapor**. Ela cresce com a temperatura. Líquidos com atrações fracas entre as moléculas têm pressão de vapor alta e são chamados **voláteis**, como a acetona e o éter.

O líquido ferve quando a pressão de vapor se iguala à pressão exercida sobre ele. Daí duas consequências cobradas em prova. Se a pressão externa diminui, a ebulição ocorre em temperatura menor. Se a pressão aumenta, como em uma panela fechada, a temperatura de ebulição sobe. O **ponto de ebulição normal** é o medido sob 1 atm.

| Líquido (1 atm) | Ponto de ebulição | Volatilidade relativa |
|---|---|---|
| Acetona | cerca de 56 °C | alta |
| Etanol | cerca de 78 °C | média |
| Água | 100 °C | menor |

> [!bizu]
> **Pressão Atmosférica e Ebulição**
> O ponto de ebulição depende diretamente da pressão externa exercida sobre o líquido:
> - Ao nível do mar (1 atm): a água ferve a exatamente 100 °C.
> - Em altitudes elevadas (menor pressão, como La Paz): a água ferve abaixo de 100 °C (perto de 88 °C), tornando o cozimento mais demorado.
> - Na panela de pressão (cerca de 2 atm): a água ferve a cerca de 120 °C, acelerando expressivamente o cozimento de alimentos.

## Determinação do estado físico a partir dos pontos de fusão e ebulição

Para descobrir o estado físico de uma amostra em dada temperatura, usamos a régua térmica definida por PF e PE:

1. Se T < PF: a substância encontra-se no **estado sólido**.
2. Se PF < T < PE: a substância encontra-se no **estado líquido**.
3. Se T > PE: a substância encontra-se no **estado gasoso**.

```mermaid Régua Térmica de Estados Físicos
flowchart LR
    A["T < PF: Estado Sólido"] --> B["PF: Ponto de Fusão"]
    B --> C["PF < T < PE: Estado Líquido"]
    C --> D["PE: Ponto de Ebulição"]
    D --> E["T > PE: Estado Gasoso"]
```

A tabela a seguir traz dados de substâncias comuns e o estado de cada uma em duas temperaturas.

| Substância Química | Ponto de Fusão (°C) | Ponto de Ebulição (°C) | Estado a 25 °C (1 atm) | Estado a -4 °C (Freezer) |
| :--- | :--- | :--- | :--- | :--- |
| Ferro metálico | 1.538 | 2.862 | Sólido | Sólido |
| Cobre metálico | 1.085 | 2.562 | Sólido | Sólido |
| Água pura | 0 | 100 | Líquido | Sólido |
| Nitrogênio | -210 | -195,8 | Gasoso | Gasoso |
| Metanol | -97,6 | 64,7 | Líquido | Líquido |
| Etanol | -114,1 | 78,4 | Líquido | Líquido |
| Octano (gasolina) | -56,8 | 125,7 | Líquido | Líquido |
| Butano (gás) | -138,4 | -0,5 | Gasoso | Líquido |
| Metano | -182,5 | -161,6 | Gasoso | Gasoso |

> [!resolvido] Estado físico a partir de PF e PE
> Três substâncias puras apresentam os seguintes pontos sob 1 atm:
> - Amostra A: PF = 10 °C; PE = 110 °C.
> - Amostra B: PF = -37 °C; PE = 128 °C.
> - Amostra C: PF = 55 °C; PE = 179 °C.
> Determine o estado físico de cada uma a 25 °C e no freezer a -4 °C.
>
> **Resolução passo a passo:**
> 1. *A 25 °C:* A (líquido, pois 10 < 25 < 110); B (líquido, pois -37 < 25 < 128); C (sólido, pois 25 < 55).
> 2. *A -4 °C:* A (sólido, pois -4 < 10); B (líquido, pois -37 < -4 < 128); C (sólido, pois -4 < 55).
>
> **Conclusão:** A 25 °C, A e B são líquidas e C é sólida. A -4 °C, a substância A solidifica, B continua líquida e C continua sólida.

## Curvas de aquecimento: substâncias puras versus misturas

O comportamento térmico nas transições diferencia substâncias puras de misturas. Ao aquecer uma amostra com fornecimento constante de calor e pressão fixa, o gráfico de temperatura em função do tempo é a **curva de aquecimento**. No resfriamento, a curva é percorrida no sentido contrário, e os patamares aparecem nas mesmas temperaturas.

Em cada trecho inclinado, há um só estado e a temperatura sobe. Em cada patamar, há dois estados coexistindo e o calor é usado para a mudança. Quanto maior o calor latente e a massa, mais longo o patamar.

### Substância pura

Exibe dois patamares horizontais com temperatura rigorosamente constante:

1. Primeiro patamar (Fusão): sólido e líquido coexistem com temperatura constante (PF fixo).
2. Segundo patamar (Ebulição): líquido e vapor coexistem com temperatura constante (PE fixo).

```mermaid Curva de Aquecimento de Substância Pura
flowchart LR
    A["Aquecimento Sólido"] --> B["Patamar 1: Fusão a PF Constante"]
    B --> C["Aquecimento Líquido"]
    C --> D["Patamar 2: Ebulição a PE Constante"]
    D --> E["Aquecimento Gás"]
```

### Misturas comuns

Em misturas comuns (como água e sal de cozinha), as mudanças ocorrem em faixas variáveis de temperatura. Não existem patamares horizontais fixos durante o aquecimento.

### Misturas especiais: azeotrópicas e eutéticas

Duas misturas especiais simulam substâncias puras em uma das transições térmicas:

- **Mistura eutética:** possui ponto de fusão constante e ponto de ebulição variável. Exemplo: solda metálica (62% estanho e 38% chumbo, funde a 183 °C).
- **Mistura azeotrópica:** possui ponto de ebulição constante e ponto de fusão variável. Exemplo: etanol e água na proporção de cerca de 95,6% de etanol em massa, que ferve a 78,2 °C. Por isso, a destilação fracionada comum não ultrapassa esse teor de etanol.

A tabela a seguir compara as quatro curvas.

| Tipo de Amostra | Comportamento na Fusão | Comportamento na Ebulição | Exemplo Típico |
| :--- | :--- | :--- | :--- |
| Substância pura | Temperatura constante (PF fixo) | Temperatura constante (PE fixo) | Água pura destilada |
| Mistura comum | Faixa de temperatura variável | Faixa de temperatura variável | Água com sal de cozinha |
| Mistura eutética | Temperatura constante (PF fixo) | Faixa de temperatura variável | Solda de chumbo e estanho |
| Mistura azeotrópica | Faixa de temperatura variável | Temperatura constante (PE fixo) | Etanol e água (95,6% em massa) |

> [!esquema]
> **Resumo de Curvas de Aquecimento**
> - Dois patamares horizontais: substância pura.
> - Nenhum patamar horizontal: mistura comum.
> - Apenas o primeiro patamar constante (fusão): mistura eutética.
> - Apenas o segundo patamar constante (ebulição): mistura azeotrópica.

> [!exemplo]
> **Destilação Fracionada e o Azeótropo**
> O azeótropo etanol-água ferve a 78,2 °C, um pouco abaixo do etanol puro (cerca de 78,4 °C) e bem abaixo da água (100 °C).
> O vapor tem a mesma composição do líquido. Para obter etanol anidro é preciso outro recurso, como um agente desidratante.

> [!resolvido] Calor para transformar gelo em vapor
> **Enunciado.** Quanto calor é necessário para transformar 100 g de gelo a −10 °C em vapor a 100 °C, a 1 atm? Use os valores da tabela de calores da água.
>
> **Passo 1: aquecer o gelo até 0 °C.** Q₁ = 100 · 2,09 · 10 = 2.090 J.
>
> **Passo 2: fundir.** Q₂ = 100 · 334 = 33.400 J.
>
> **Passo 3: aquecer o líquido até 100 °C.** Q₃ = 100 · 4,18 · 100 = 41.800 J.
>
> **Passo 4: vaporizar.** Q₄ = 100 · 2.260 = 226.000 J.
>
> **Total.** 2.090 + 33.400 + 41.800 + 226.000 = **303.290 J**, cerca de 303 kJ. A vaporização responde sozinha por quase três quartos do total.

## Diagrama de Fases: Equilíbrio e Pontos Notáveis

O **diagrama de fases** é um gráfico de pressão (`P`, no eixo vertical) por temperatura (`T`, no eixo horizontal) de uma substância pura. Ele mostra em quais condições cada estado é estável.

### Regiões de Estabilidade e Curvas de Equilíbrio
- **Regiões de Fase Única**: grandes áreas do plano que representam condições de estabilidade exclusiva de um único estado (sólido em baixas temperaturas e altas pressões; líquido em condições intermediárias; gás/vapor em altas temperaturas e baixas pressões).
- **Linhas ou Fronteiras de Equilíbrio**: indicam combinações de pressão e temperatura sob as quais duas fases coexistem em equilíbrio dinâmico estável. Ao cruzar perpendicularmente uma linha no gráfico, a substância sofre a transição de fase correspondente:
  - **Curva Sólido-Líquido**: representa a linha de fusão e solidificação.
  - **Curva Líquido-Gás**: representa a linha de vaporização e condensação.
  - **Curva Sólido-Gás**: representa a fronteira direta de sublimação e deposição.

### Pontos Especiais do Diagrama
1. **Ponto Triplo (ou Ponto Tríplice)**: é o ponto onde convergem as três curvas de equilíbrio. Nele, sólido, líquido e gás coexistem em perfeito equilíbrio dinâmico a pressão e temperatura fixas. Em pressões abaixo do ponto triplo, **o líquido não pode existir**, ocorrendo apenas passagem direta sólido-gás (sublimação).
2. **Ponto Crítico**: marca o fim da curva de equilíbrio líquido-gás. A temperatura e a pressão desse ponto chamam-se temperatura crítica (`Tc`) e pressão crítica (`Pc`). Acima da temperatura crítica, é impossível liquefazer o gás unicamente por aumento de pressão mecânica.
3. **Fluido Supercrítico**: estado formado em pressões e temperaturas superiores às do ponto crítico. Cessa a distinção física entre líquido e gás: o fluido tem densidade de líquido, mas escoa e ocupa volumes com a viscosidade de um gás.

```mermaid Diagrama de Fases Pressao versus Temperatura
flowchart TD
    DIAG["Diagrama de Fases (P x T)"]
    DIAG --> SOL["Regiao Solida: Baixa T e Alta P"]
    DIAG --> LIQ["Regiao Liquida: Regiao Intermediaria"]
    DIAG --> GAS["Regiao Gasosa: Alta T e Baixa P"]
    DIAG --> TRIPLO["Ponto Triplo: Coexistencia simultanea de Solido, Liquido e Gas"]
    DIAG --> CRITICO["Ponto Critico: Fim da curva liquido-gas -> Fluido Supercritico"]
```

> [!bizu]
> **Interpretação das Trajetórias no Diagrama P × T**:
> - **Percurso Horizontal**: representa aquecimento ou resfriamento sob pressão constante (processo isobárico).
> - **Percurso Vertical**: indica compressão ou descompressão mecânica em temperatura constante (processo isotérmico). Cruzar uma linha de fronteira significa mudar o estado físico da matéria.

### Água e dióxido de carbono

As duas substâncias mais citadas têm diagramas de comportamento distinto. Na água, a linha entre sólido e líquido é levemente inclinada para a esquerda: um aumento de pressão abaixa a temperatura de fusão do gelo. No dióxido de carbono, como na maioria das substâncias, essa linha se inclina para a direita, e a pressão eleva o ponto de fusão.

| Ponto notável | Água | Dióxido de carbono |
|---|---|---|
| Ponto triplo | 0,01 °C e cerca de 0,6 kPa | pressão bem acima de 1 atm |
| Temperatura crítica | cerca de 374 °C | cerca de 31 °C |
| Inclinação sólido-líquido | negativa | positiva |

Como o ponto triplo do `CO₂` está acima da pressão ambiente, o gelo-seco não passa por líquido ao ar livre: ele sublima. Para obter `CO₂` líquido é preciso um recipiente sob pressão, como o cilindro de um extintor.

> [!resolvido] Leitura de um caminho no diagrama
> **Enunciado.** Uma substância, a pressão abaixo da do ponto triplo, é aquecida a pressão constante desde uma temperatura muito baixa. Que mudança ocorre?
>
> **Método.** Pressão constante é um caminho horizontal. Abaixo do ponto triplo, não há região líquida.
>
> **Resposta.** A linha horizontal cruza a curva sólido-gás: ocorre **sublimação**.

> [!atencao]
> **Diferença Conceitual entre Gás e Vapor**: sob a ótica da termodinâmica, a distinção reside estritamente na temperatura crítica (`Tc`) do material. O **vapor** é o estado gasoso de uma substância que se encontra a uma temperatura inferior à sua temperatura crítica (`T < Tc`); por esse motivo, o vapor pode ser condensado para o estado líquido mediante simples aumento de pressão isotérmica (compressão). Já o **gás** encontra-se a uma temperatura superior à temperatura crítica (`T > Tc`); logo, nenhuma compressão mecânica isolada consegue liquefazê-lo, sendo obrigatório resfriá-lo previamente abaixo de sua `Tc`.

## Mapa da seção

```mermaid Síntese dos Estados e Mudanças de Fase
flowchart TD
    A["Estados da Matéria"] --> B["Microscopia: Sólido (Rígido), Líquido (Fluido) e Gás (Caótico)"]
    A --> C["Anomalia da Água: Densidade Máxima a 4 °C e Gelo Hexagonal Aberto"]
    A --> D["Transições: Fusão, Solidificação, Vaporização e Sublimação"]
    A --> E["Vaporização: Evaporação (Lenta), Ebulição (Bolhas) e Calefação (Instantânea)"]
    A --> F["Curvas Térmicas: Substância Pura, Misturas Comuns, Eutéticas e Azeotrópicas"]
    A --> G["Diagrama P × T: Ponto Triplo e Ponto Crítico"]
```

### Para fixar
- Sólidos têm forma e volume próprios; líquidos têm volume próprio e forma variável; gases têm forma e volume variáveis.
- Durante a mudança de fase de substância pura a pressão constante, a temperatura permanece constante.
- Calor é energia em trânsito por diferença de temperatura; temperatura mede a agitação cinética média.
- A água atinge densidade máxima a 4 °C; ao congelar a 0 °C, sua rede hexagonal expande o volume e o gelo flutua.
- Fusão, vaporização e sublimação são processos endotérmicos; solidificação, condensação e deposição são exotérmicos.
- Evaporação ocorre na superfície em qualquer temperatura; ebulição é turbulenta no PE; calefação é instantânea ao contato térmico.
- Abaixo do PF a substância é sólida; entre PF e PE, líquida; acima do PE, gasosa.
- Substâncias puras exibem patamares horizontais fixos tanto na fusão quanto na ebulição.
- Misturas eutéticas fundem em temperatura constante; azeotrópicas fervem em temperatura constante.
- Pressão menor reduz o ponto de ebulição; no ponto triplo coexistem os três estados.
