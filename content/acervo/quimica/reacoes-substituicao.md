---
id: "quimica/reacoes-substituicao"
titulo: "Reações de substituição"
objetivo: "Prever os produtos das substituições radicalares, nucleofílicas e eletrofílicas e reconhecer o que orienta cada uma."
materias: ["quimica"]
base: [{"aula": "quimica/a22", "paginas": "14-36"}]
edital: ["geral:3.5a", "geral:3.1d"]
prerequisitos: ["quimica/classificacao-reacoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-20"
fontes: ["W. Reusch, Virtual Textbook of Organic Chemistry (Michigan State University), Alkanes: reactivity — https://organicchemistrydata.org/reusch/virtualtext/alkane-reactivity/ — consultado em 2026-11-25", "W. Reusch, Virtual Textbook of Organic Chemistry, Alkyl Halide Reactivity — https://organicchemistrydata.org/reusch/virtualtext/alkyl-halide-reactivity-1/ — consultado em 2026-11-25", "W. Reusch, Virtual Textbook of Organic Chemistry, Electrophilic Substitution (aromatics) — https://organicchemistrydata.org/reusch/virtualtext/aromatic-reactivity-1/ — consultado em 2026-11-25", "W. Reusch, Virtual Textbook of Organic Chemistry, Disubstituted Rings and Nucleophilic Substitution — https://organicchemistrydata.org/reusch/virtualtext/aromatic-reactivity-2/ — consultado em 2026-11-25", "IUPAC Gold Book, thiols (T06359), sulfides (S06102) e sulfonic acids (S06118), resumo da busca — https://goldbook.iupac.org/terms/view/T06359 — consultado em 2026-11-25"]
notas: "Cerca de 4100 palavras frente à referência de 8150: o material-base tem muito texto introdutório, mecanismos repetidos e questões comentadas. Compostos sulfurados (edital 3.1d) tratados de forma curta, como funções obtidas por substituição."
---

Na reação de substituição, um átomo ou grupo sai do composto orgânico e outro ocupa o seu lugar. A cadeia e as ligações π costumam continuar iguais. O que varia é quem faz o ataque: um radical, um nucleófilo ou um eletrófilo. Essa escolha depende do substrato. Alcanos, haletos e anéis aromáticos seguem caminhos diferentes, e as provas exploram justamente essa diferença, além da posição em que o novo grupo entra.

> [!objetivos]
> - Reconhecer se uma substituição é radicalar, nucleofílica ou eletrofílica.
> - Prever o produto principal da halogenação de um alcano.
> - Obter álcoois, éteres, nitrilas, aminas, tióis e tioéteres a partir de haletos.
> - Comparar os mecanismos SN1 e SN2.
> - Orientar uma substituição no anel aromático com grupos já presentes.

## Três maneiras de substituir

O primeiro passo é olhar o substrato e perguntar onde há elétrons em excesso ou em falta.

- Um **alcano** é apolar e só tem ligações simples. Reage pouco. Precisa de uma espécie muito agressiva, um radical.
- Um **haleto de alquila** tem a ligação C–X polar. O carbono é δ+ e atrai um nucleófilo.
- Um **anel aromático** tem uma nuvem de elétrons π acima e abaixo do plano. Atrai um eletrófilo.

| Substrato | Quem ataca | Condição típica | Nome |
| --- | --- | --- | --- |
| Alcano | radical | luz ou calor | substituição radicalar |
| Haleto de alquila | nucleófilo | solvente polar | substituição nucleofílica |
| Anel aromático | eletrófilo | ácido de Lewis ou H₂SO₄ | substituição eletrofílica |

```mermaid Escolha do mecanismo a partir do substrato
flowchart TD
  A[Substrato] --> B{Que estrutura tem?}
  B -->|Alcano| C[Radicalar]
  B -->|Haleto de alquila| D[Nucleofílica]
  B -->|Anel aromático| E[Eletrofílica]
  C --> F[Luz ou calor]
  D --> G[Nucleófilo no carbono]
  E --> H[Eletrófilo no anel]
```

## Substituição radicalar em alcanos

### O que pode entrar

Um hidrogênio do alcano sai e entra outro grupo. As três reações mais citadas aparecem na tabela.

| Reação | Reagente | Grupo que entra | Produto |
| --- | --- | --- | --- |
| Halogenação | Cl₂ ou Br₂, luz | halogênio | haleto de alquila |
| Nitração | HNO₃, calor | NO₂ | nitroalcano |
| Sulfonação | H₂SO₄ concentrado, calor | SO₃H | ácido sulfônico |

As reações com alcanos exigem luz ultravioleta ou temperatura alta, porque precisam gerar radicais, espécies de alta energia. Entre os halogênios, o flúor reage com violência, o iodo praticamente não reage e cloro e bromo são os usados.

    CH₄ + Cl₂ → CH₃Cl + HCl   (luz)

Com excesso de cloro, a substituição continua e forma, em sequência, CH₂Cl₂, CHCl₃ e CCl₄. Há sempre mistura de produtos.

Ácidos sulfônicos de cadeia longa e seus sais são a base de muitos detergentes sintéticos, porque unem uma cauda apolar a um grupo muito solúvel em água.

### Mecanismo em cadeia

A halogenação ocorre em três fases.

1. **Iniciação**: a luz quebra a ligação Cl–Cl por homólise e gera dois radicais Cl·. É o passo que exige energia.
2. **Propagação**: o Cl· retira um H do alcano e forma HCl e um radical alquila. Esse radical ataca outra molécula de Cl₂, forma o haleto e libera um novo Cl·.
3. **Terminação**: dois radicais se encontram e se unem. A cadeia acaba.

    Cl₂ → 2 Cl·

    Cl· + CH₄ → HCl + CH₃·

    CH₃· + Cl₂ → CH₃Cl + Cl·

    CH₃· + CH₃· → C₂H₆

A união de dois radicais metila produz etano, um subproduto inesperado. Como o radical Cl· é recriado na propagação, uma única iniciação sustenta muitos ciclos. A reação é chamada reação em cadeia.

> [!pegadinha] Radical não é catalisador comum
> A luz só dá a partida. Os radicais se renovam na propagação e se perdem na terminação. Não há um catalisador que sai intacto, como o metal da hidrogenação.

### Nitração e sulfonação de alcanos

A lógica das outras duas reações é a mesma: um H sai e entra um grupo. Na **nitração**, o alcano reage com ácido nítrico a quente, em geral na fase de vapor. O produto é um nitroalcano, e a água é o outro produto. Na **sulfonação**, o alcano de cadeia longa reage com ácido sulfúrico concentrado e aquecido, formando um ácido sulfônico e água.

    CH₄ + HNO₃ → CH₃NO₂ + H₂O   (calor)

    R–H + H₂SO₄ → R–SO₃H + H₂O   (calor)

Repare que o grupo que entra se liga ao carbono pelo nitrogênio, no nitro, e pelo enxofre, no sulfônico. A água sai porque o OH do ácido se une ao H retirado do alcano. Em condições severas, a cadeia também pode se romper, e aparecem produtos com menos carbonos.

### Qual hidrogênio sai primeiro

A facilidade de retirar um H segue a estabilidade do radical formado: **terciário > secundário > primário**. O radical terciário é o mais estável. Por isso o H de um carbono mais substituído é substituído com preferência.

No propano, sob luz a 25 °C, a cloração dá cerca de 55% de 2-cloropropano e 45% de 1-cloropropano. A bromação é muito mais seletiva: cerca de 97% de 2-bromopropano. O bromo reage mais devagar e escolhe melhor o hidrogênio.

```molecula Produtos principais da monocloração e da monobromação do propano
[{"smiles": "CC(Cl)C", "rotulo": "2-cloropropano"}, {"smiles": "CCCCl", "rotulo": "1-cloropropano"}, {"smiles": "CC(Br)C", "rotulo": "2-bromopropano"}]
```

Além da posição, há a estatística. O propano tem seis H primários e só dois secundários. Mesmo assim, o produto secundário supera o primário na cloração, porque cada H secundário reage mais.

Hidrogênios alílicos (ao lado de uma dupla) e benzílicos (ao lado de um anel) são os mais fáceis de substituir. Os H presos diretamente ao anel aromático não saem por via radicalar.

> [!resolvido] Isômeros monoclorados
> Enunciado: quantos produtos monoclorados diferentes pode formar o 2-metilbutano, sem contar estereoisômeros?
> Passo 1: separe os hidrogênios equivalentes. A cadeia é (CH₃)₂CH–CH₂–CH₃.
> Passo 2: há quatro grupos distintos: as duas metilas do carbono 2 (equivalentes entre si), o CH, o CH₂ e a metila do fim.
> Passo 3: cada grupo gera um isômero.
> Resposta: quatro produtos.

> [!resolvido] Proporção de produtos pela reatividade
> Enunciado: na cloração de um propano, suponha que cada H secundário reaja 4 vezes mais que cada H primário. Qual é a fração de 2-cloropropano?
> Passo 1: há 6 H primários, cada um com peso 1: total 6.
> Passo 2: há 2 H secundários, cada um com peso 4: total 8.
> Passo 3: a soma dos pesos é 14. A fração do produto secundário é 8/14.
> Resposta: cerca de 57% de 2-cloropropano.

O método vale para qualquer alcano: multiplique o número de hidrogênios de cada tipo pela reatividade relativa, some e calcule as frações. Os números mudam com a temperatura e com o halogênio, por isso a questão sempre informa a razão a usar.

## Substituição nucleofílica em haletos

### Alvo e grupo de saída

No haleto de alquila, o halogênio puxa elétrons. O carbono fica δ+ e recebe o **nucleófilo**. O halogênio sai levando o par da ligação como ânion. É o **grupo de saída** (ou abandonador).

    CH₃–CH₂–Br + OH⁻ → CH₃–CH₂–OH + Br⁻

Um bom grupo de saída é uma base fraca, que acomoda bem a carga negativa. Entre os haletos, a facilidade de saída cresce no sentido F⁻ < Cl⁻ < Br⁻ < I⁻. A ligação C–F é tão forte que os fluoretos quase não reagem.

O nucleófilo pode ser um ânion (OH⁻, CN⁻) ou neutro com par livre (NH₃, H₂O). Com um nucleófilo neutro, o primeiro produto é um cátion, que depois perde um H⁺.

### O que se obtém

A tabela a seguir reúne as sínteses mais cobradas, com R para um grupo alquila qualquer.

| Reagente | Nucleófilo | Produto orgânico |
| --- | --- | --- |
| NaOH em água | OH⁻ | álcool, R–OH |
| NaOR' | R'O⁻ | éter, R–O–R' |
| NaCN | CN⁻ | nitrila, R–CN |
| NH₃ em excesso | NH₃ | amina, R–NH₂ |
| NaSH | HS⁻ | tiol, R–SH |
| NaSR' | R'S⁻ | tioéter, R–S–R' |
| R'C≡CNa | R'C≡C⁻ | alcino, R–C≡C–R' |
| R'COONa | R'COO⁻ | éster, R'COOR |

A obtenção de éter por haleto e alcóxido é conhecida como **síntese de Williamson**. A nitrila aumenta a cadeia em um carbono. Com amônia, pouca quantidade de reagente leva a aminas mais substituídas, porque a amina formada também é nucleófila.

> [!resolvido] Síntese de um éter
> Enunciado: que produto orgânico se forma entre o 1-bromopropano e o etóxido de sódio?
> Passo 1: o nucleófilo é CH₃CH₂O⁻, e o grupo de saída é o Br⁻.
> Passo 2: o oxigênio se liga ao carbono que tinha o bromo.
> Passo 3: monte a molécula CH₃CH₂–O–CH₂CH₂CH₃.
> Resposta: éter etílico e propílico (1-etoxipropano), com NaBr.

### O papel de cada parte

Em toda substituição nucleofílica há três peças: o substrato, com o carbono que será atacado; o nucleófilo, que entra; e o grupo de saída, que parte. Para escrever o produto, risque o halogênio e ligue o nucleófilo ao mesmo carbono. Depois combine o ânion que saiu com o cátion que veio junto com o nucleófilo, como Na⁺ e Br⁻. O sal inorgânico formado é muito estável e ajuda a deslocar a reação para os produtos.

Um ácido de Brønsted forte também favorece a saída quando o grupo é ruim. É por isso que álcoois e éteres reagem com HI ou HBr concentrados e quentes: o oxigênio é protonado e vira um grupo de saída neutro.

O haleto deve ser de preferência primário. Com haleto terciário, o alcóxido age como base e produz um alceno em vez do éter.

A amônia merece cuidado. A primeira troca dá o sal da amina primária, e o excesso de NH₃ retira o H⁺ e libera a amina. Como essa amina ainda tem par de elétrons, pode atacar outra molécula de haleto e gerar amina secundária, terciária e até sal de amônio quaternário. Um grande excesso de amônia favorece a amina primária.

### Força do nucleófilo

Um nucleófilo forte entrega o par de elétrons com facilidade. Três tendências ajudam a comparar. Primeiro, a espécie carregada é mais forte que a neutra do mesmo elemento: OH⁻ supera H₂O, e RS⁻ supera RSH. Segundo, ao descer uma família da tabela periódica, a nucleofilicidade costuma crescer, e por isso o enxofre ataca melhor que o oxigênio. Terceiro, ao longo de um período, ela diminui com o aumento da eletronegatividade: um átomo de nitrogênio é mais generoso com os elétrons que um de oxigênio.

Basicidade e nucleofilicidade andam juntas em muitos casos, mas não são a mesma coisa. A base é medida pela capacidade de capturar um H⁺ no equilíbrio. O nucleófilo é medido pela rapidez com que ataca um carbono. Um ânion volumoso pode ser base forte e nucleófilo fraco, porque o seu tamanho impede a aproximação. O solvente também muda a ordem, ao envolver mais ou menos o ânion.

> [!exemplo] Comparação rápida
> Entre metanol e metóxido (CH₃O⁻), o ânion é o nucleófilo mais forte. Entre metóxido e metanotiolato (CH₃S⁻), em metanol, o tiolato reage mais rápido.

### Compostos sulfurados

O enxofre está na mesma família do oxigênio, e há funções análogas.

| Função | Fórmula geral | Analogia | Destaque |
| --- | --- | --- | --- |
| Tiol (mercaptana) | R–SH | álcool | cheiro forte |
| Tioéter (sulfeto) | R–S–R' | éter | enxofre entre dois carbonos |
| Ácido sulfônico | R–SO₃H | ácido forte | base de detergentes |

Os tiolatos (RS⁻) são nucleófilos muito fortes. Por isso a troca de um halogênio por SR é rápida. A nomenclatura antiga "mercaptana" ainda aparece em questões, e a IUPAC a considera abandonada.

Pequenas quantidades de tióis são adicionadas a gases combustíveis sem cheiro. Assim, um vazamento numa cozinha do escritório é percebido pelo olfato.

### Álcoois viram haletos

O grupo OH é mau grupo de saída. Em meio ácido, ele é protonado e sai como água. O álcool reage com HX e vira haleto.

    (CH₃)₃C–OH + HCl → (CH₃)₃C–Cl + H₂O

A velocidade segue a ordem terciário > secundário > primário. No **teste de Lucas**, com HCl concentrado e ZnCl₂, o álcool terciário turva a solução quase de imediato, o secundário leva alguns minutos e o primário quase não reage à temperatura ambiente.

## Mecanismos SN1 e SN2

### Substituição bimolecular

A **SN2** tem uma só etapa. O nucleófilo ataca o carbono pelo lado **oposto** ao grupo de saída, enquanto a ligação C–X se rompe. Passa-se por um estado de transição, e não há intermediário. A velocidade depende das duas espécies:

    v = k·[RX]·[Nu]

O ataque por trás **inverte a configuração** do carbono, como um guarda-chuva virado pelo vento. Em um carbono quiral, um isômero R pode levar a um produto S. O espaço é decisivo: a ordem de reatividade é **metila > primário > secundário**, e o terciário praticamente não reage por SN2. Grupos volumosos perto do carbono bloqueiam o ataque.

### Substituição unimolecular

A **SN1** passa por duas etapas principais. Na primeira, lenta, o grupo de saída se desprende e gera um **carbocátion**. Na segunda, rápida, o nucleófilo ataca. Com um nucleófilo neutro, há ainda a perda de um H⁺.

    v = k·[RX]

A velocidade depende só do substrato. O carbocátion é plano, e o ataque pode vir dos dois lados. O resultado é uma mistura de configurações, a **racemização**, quase completa. A ordem de reatividade é **terciário > secundário > primário**. Substratos **alílicos e benzílicos** reagem bem por SN1, pois o cátion se estabiliza por ressonância.

### O que a velocidade revela

A lei de velocidade é a principal prova experimental do mecanismo. Imagine um ensaio em que se dobra a concentração do nucleófilo, mantendo o substrato. Se a velocidade dobra, o nucleófilo participa da etapa lenta, e o mecanismo é SN2. Se a velocidade não muda, ele só entra depois, e o mecanismo é SN1. O mesmo teste com o substrato dá aumento nos dois casos.

Do ponto de vista da energia, a SN2 tem uma única barreira, cujo topo é o estado de transição. A SN1 tem duas barreiras separadas por um vale, onde está o carbocátion. A primeira barreira é a mais alta e determina a velocidade.

```mermaid Etapas comparadas dos mecanismos SN1 e SN2
flowchart LR
  A[R-X e Nu] -->|SN2: uma etapa| B[Estado de transição]
  B --> C[Produto com inversão]
  A -->|SN1: sai X| D[Carbocátion]
  D -->|Nu ataca| E[Produto racêmico]
```

> [!resolvido] Lei de velocidade
> Enunciado: ao triplicar a concentração de um haleto terciário e dobrar a do nucleófilo fraco, a velocidade triplica. Qual é o mecanismo?
> Passo 1: o triplo do substrato triplica a velocidade: ordem 1 em RX.
> Passo 2: o nucleófilo dobrou e não houve efeito: ordem zero.
> Passo 3: v = k·[RX].
> Resposta: SN1.

### Quem favorece cada um

O quadro seguinte compara os fatores.

| Fator | SN1 | SN2 |
| --- | --- | --- |
| Etapas | duas ou mais | uma |
| Intermediário | carbocátion | não há |
| Substrato | terciário, alílico, benzílico | metila e primário |
| Nucleófilo | fraco, como água e álcool | forte, como CN⁻ e HS⁻ |
| Solvente | polar prótico | polar aprótico |
| Estereoquímica | racemização | inversão |

Solventes **próticos** (água, álcoois) têm H ligado a O ou N. Eles estabilizam o carbocátion e o ânion de saída, ajudando a SN1. Mas envolvem o nucleófilo com ligações de hidrogênio e o enfraquecem, atrapalhando a SN2. Solventes **apróticos polares**, como acetona e dimetilsulfóxido (DMSO), deixam o ânion livre e aceleram a SN2. Um nucleófilo carregado é em geral mais forte que o neutro do mesmo elemento.

> [!bizu] Número de moléculas no passo lento
> SN**1**: uma espécie no passo lento, o substrato. SN**2**: duas, substrato e nucleófilo.

> [!resolvido] Escolha do mecanismo
> Enunciado: o 2-bromo-2-metilpropano reage com água. Qual mecanismo predomina e qual é o produto?
> Passo 1: o carbono ligado ao Br é terciário.
> Passo 2: a água é nucleófilo fraco e solvente prótico.
> Passo 3: ambos favorecem o carbocátion.
> Resposta: SN1, com formação do 2-metilpropan-2-ol e HBr.

> [!pegadinha] Substrato terciário e base forte
> Um haleto terciário com base forte tende à eliminação, e não à SN2. A SN2 em carbono terciário é praticamente bloqueada pelo volume dos grupos.

### Substituição ou eliminação

Haletos em presença de base podem trocar o halogênio ou perder HX. O resumo abaixo indica a tendência.

| Condição | Tendência |
| --- | --- |
| Haleto primário e bom nucleófilo | substituição (SN2) |
| Base forte em álcool a quente | eliminação |
| Base diluída em água | substituição |
| Haleto terciário e base forte | eliminação |
| Temperatura alta | favorece a eliminação |

Os haletos **secundários** ficam no meio do caminho. Com um nucleófilo forte e pouco básico, como o CN⁻ ou o HS⁻, num solvente aprótico, tendem à SN2. Com uma base forte e volumosa em álcool quente, tendem à eliminação. Com água ou álcool, sem base, podem reagir lentamente por SN1, às vezes junto com a E1, que passa pelo mesmo carbocátion. Nesses casos, a questão quase sempre informa o meio, e é ele que decide.

### Haletos aromáticos e vinílicos

Quando o halogênio está ligado a um carbono de dupla ou de anel, a ligação C–X tem caráter parcial de dupla, por ressonância, e é mais curta e forte. Esses haletos resistem a SN1 e SN2. Mesmo assim, pode ocorrer a **substituição nucleofílica aromática**, quando há grupos que puxam elétrons, como o NO₂, em posição **orto ou para** em relação ao halogênio. O nucleófilo primeiro se adiciona ao anel, formando um intermediário aniônico estabilizado pelo NO₂, e depois o halogênio sai. Não se forma carbocátion no anel.

    Cl–C₆H₄–NO₂ + 2 NH₃ → H₂N–C₆H₄–NO₂ + NH₄Cl

Na troca de Cl por NH₂ no p-cloronitrobenzeno há adição seguida de eliminação. Não é SN1.

## Substituição eletrofílica aromática

### Por que substituir e não adicionar

O anel benzênico é muito estável porque seus elétrons π se deslocam pelos seis carbonos. Adicionar um reagente destruiria essa estabilidade. Trocar um H por outro grupo preserva o anel. Daí a preferência pela substituição.

Como o anel é estável, é preciso um **eletrófilo muito reativo**. Ele é preparado no próprio meio com a ajuda de um catalisador ácido.

| Reação | Reagente e catalisador | Eletrófilo | Entra no anel |
| --- | --- | --- | --- |
| Halogenação | Cl₂/FeCl₃ ou Br₂/FeBr₃ | Cl⁺ ou Br⁺ | Cl ou Br |
| Nitração | HNO₃/H₂SO₄ | NO₂⁺ | NO₂ |
| Sulfonação | H₂SO₄ concentrado ou fumegante | SO₃H⁺ ou SO₃ | SO₃H |
| Alquilação | R–Cl/AlCl₃ | R⁺ | grupo alquila |
| Acilação | R–COCl/AlCl₃ | R–CO⁺ | grupo acila |

O ácido de Lewis aceita um par de elétrons e separa o reagente. No FeCl₃, o ferro retira um Cl⁻ do Cl₂ e deixa o Cl⁺. Na nitração, o H₂SO₄, mais forte, protona o HNO₃, que perde água e vira NO₂⁺.

### Mecanismo em três etapas

1. Formação do eletrófilo.
2. Os elétrons π do anel atacam o eletrófilo e surge um carbocátion estabilizado por ressonância, o **íon arênio**. É a etapa lenta.
3. Uma base retira o H⁺ do mesmo carbono. O anel volta a ser aromático e o catalisador é regenerado.

    C₆H₆ + Br₂ → C₆H₅Br + HBr   (FeBr₃)

    C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O   (H₂SO₄)

    C₆H₆ + CH₃COCl → C₆H₅COCH₃ + HCl   (AlCl₃)

A sulfonação é reversível: com água e calor, o grupo SO₃H pode sair.

### Formação do eletrófilo

Cada reação difere sobretudo no primeiro passo. Observe como cada eletrófilo nasce.

    Cl₂ + FeCl₃ → Cl⁺ + FeCl₄⁻

    HNO₃ + 2 H₂SO₄ → NO₂⁺ + H₃O⁺ + 2 HSO₄⁻

    2 H₂SO₄ → SO₃H⁺ + HSO₄⁻ + H₂O

    R–Cl + AlCl₃ → R⁺ + AlCl₄⁻

    R–CO–Cl + AlCl₃ → R–CO⁺ + AlCl₄⁻

Na última etapa, o ânion complexo recebe o H⁺ do anel. O FeCl₄⁻ devolve o FeCl₃ e libera HCl. A mesma ideia vale para o AlCl₄⁻. Nas equações com Cl⁺ e R⁺, o íon costuma existir ligado ao catalisador, mas a representação simplificada resolve as questões.

Numa mistura de benzeno, cloreto de etila e AlCl₃, o eletrófilo é o cátion etila, e o produto é o etilbenzeno. Se o reagente fosse cloreto de acetila, o eletrófilo seria o cátion acetila e o produto, uma cetona aromática, a acetofenona.

### Limites das reações de Friedel e Crafts

Na **alquilação**, o produto fica mais reativo que o benzeno e tende a receber mais grupos. Excesso de benzeno reduz o problema. Carbocátions primários podem se rearranjar: o 1-cloropropano leva sobretudo ao isopropilbenzeno. Na **acilação**, o produto fica menos reativo, e a polissubstituição é rara. Anéis muito desativados, como o nitrobenzeno, não reagem bem.

## Grupos dirigentes

A explicação nasce do intermediário. Quando o eletrófilo se liga ao anel, a carga positiva se espalha pelas posições orto e para em relação ao carbono atacado. Se um grupo doador ocupa uma posição em que pode dividir essa carga, o intermediário fica mais estável, e esse caminho é mais rápido. Isso ocorre quando o ataque é em orto ou para ao grupo doador. Um grupo retirador faz o contrário: aumenta a carga num ponto já positivo. O ataque em meta evita essa vizinhança, por isso é o menos prejudicado.

Um grupo já presente no anel muda duas coisas: a velocidade da reação e a posição de entrada do novo grupo. As posições vizinhas ao grupo são **orto**, a seguinte é **meta** e a oposta é **para**.

| Grupo no anel | Efeito na reatividade | Orientação |
| --- | --- | --- |
| –NH₂, –NHR, –OH, –OR | ativa muito | orto e para |
| –R (metila, etila) | ativa pouco | orto e para |
| –F, –Cl, –Br, –I | desativa | orto e para |
| –NO₂, –CN, –SO₃H | desativa | meta |
| –CHO, –COR, –COOH, –COOR | desativa | meta |

**Ativador** é o grupo que doa densidade eletrônica ao anel e o torna mais rico. **Desativador** é o que retira. A doação pode vir de duas formas. O **efeito indutivo** age pelas ligações simples e perde força com a distância: grupos alquila doam, átomos eletronegativos retiram. A **ressonância** age pelo sistema π: um átomo com par livre ligado ao anel (N, O, halogênio) empurra elétrons e aumenta a carga negativa nas posições orto e para. Já os grupos com ligação dupla ou tripla a um átomo eletronegativo puxam elétrons e deixam orto e para mais positivas, restando a posição meta.

Os **halogênios** são a exceção que mais cai. O efeito indutivo retirador vence na reatividade, e eles desativam o anel. O par livre, porém, estabiliza o intermediário em orto e para, e eles dirigem para essas posições.

```mermaid Como classificar um grupo ligado ao anel
flowchart TD
  A[Grupo no anel] --> B{Átomo ligado tem par livre?}
  B -->|Halogênio| C[Desativa: orto e para]
  B -->|N ou O| D[Ativa: orto e para]
  B -->|Não| E{Puxa elétrons?}
  E -->|Sim| F[Desativa: meta]
  E -->|Não, é alquila| G[Ativa: orto e para]
```

> [!bizu] Sinal pelo vizinho
> Átomo ligado ao anel com **ligação múltipla** a O ou N (como em NO₂, CN, COOH) dirige para **meta**. Átomo ligado ao anel com **par livre** ou grupo alquila dirige para **orto e para**.

A nitração do tolueno dá principalmente o-nitrotolueno e p-nitrotolueno. Repetida em condições enérgicas, chega ao 2,4,6-trinitrotolueno (TNT), um explosivo. O fenol é tão ativado que reage com água de bromo sem catalisador e precipita o 2,4,6-tribromofenol. Já o nitrobenzeno nitra com dificuldade e recebe o segundo grupo em meta.

```molecula Produtos de nitração em anéis com grupos orientadores
[{"smiles": "Cc1ccccc1[N+](=O)[O-]", "rotulo": "o-nitrotolueno"}, {"smiles": "Cc1ccc([N+](=O)[O-])cc1", "rotulo": "p-nitrotolueno"}, {"smiles": "O=[N+]([O-])c1cccc([N+](=O)[O-])c1", "rotulo": "1,3-dinitrobenzeno"}]
```

Quando há dois grupos com orientações diferentes, vale em geral a orientação do **ativador mais forte**. O para costuma predominar sobre o orto quando o grupo é volumoso.

Comparar a velocidade de nitração de vários anéis é outro pedido frequente. A ordem, do mais para o menos reativo, é: fenol, metoxibenzeno (anisol), tolueno, benzeno, clorobenzeno e nitrobenzeno. O raciocínio é sempre o mesmo: quanto mais o grupo doa elétrons ao anel, mais rápida é a reação com o eletrófilo; quanto mais retira, mais lenta. Entre dois desativadores, o nitro é bem mais forte que um halogênio.

> [!resolvido] Posição de entrada
> Enunciado: onde entra o bromo na bromação do ácido benzoico, com FeBr₃?
> Passo 1: o grupo COOH tem C=O ligado ao anel e é desativador.
> Passo 2: desativadores desse tipo dirigem para meta.
> Passo 3: o Br⁺ ataca o carbono 3.
> Resposta: ácido 3-bromobenzoico.

### A ordem das etapas na síntese

Como o grupo presente orienta o seguinte, a ordem das reações muda o produto. Para obter o m-bromonitrobenzeno, nitra-se primeiro e só depois bromina-se: o NO₂ dirige o bromo para meta. Se a bromação vier antes, o Br dirige o nitro para orto e para, e o isômero obtido é outro.

> [!resolvido] Rota para o p-bromonitrobenzeno
> Enunciado: como obter o p-bromonitrobenzeno a partir do benzeno?
> Passo 1: o substituinte presente deve dirigir para a posição para. O bromo faz isso.
> Passo 2: faça a bromação do benzeno com Br₂ e FeBr₃.
> Passo 3: nitre o bromobenzeno com HNO₃ e H₂SO₄. Separe o isômero para do orto.
> Resposta: bromação seguida de nitração.

Grupos ativadores também permitem reações múltiplas. O anel do fenol e o da anilina são tão ricos que aceitam três bromos nas posições 2, 4 e 6. Anéis condensados, como o naftaleno e o antraceno, também sofrem substituição eletrofílica, com posições preferenciais próprias.

### Anel ou cadeia lateral

No tolueno, há dois lugares para o cloro, e a condição decide.

| Condição | Mecanismo | Onde entra | Produto típico |
| --- | --- | --- | --- |
| FeCl₃, no escuro | eletrofílico | anel | o- e p-clorotolueno |
| Luz ou calor, sem catalisador | radicalar | metila | cloreto de benzila |

> [!pegadinha] Tolueno com luz
> Com luz, o cloro substitui um H da metila e forma C₆H₅CH₂Cl. Com FeCl₃, entra no anel. A questão costuma trocar as condições.

## Mapa da seção

O quadro final liga o substrato ao caminho.

| Substrato | Mecanismo | Palavra-chave | Exemplo de produto |
| --- | --- | --- | --- |
| Alcano | radicalar | luz | haleto de alquila |
| Haleto primário | SN2 | uma etapa, inversão | álcool, nitrila |
| Haleto terciário | SN1 | carbocátion | álcool ou éter |
| Haleto aromático com NO₂ | adição e eliminação | ânion intermediário | nitroanilina |
| Aromático | eletrofílico | ácido de Lewis | nitrobenzeno |

### Para fixar
- Alcanos sofrem substituição radicalar com luz ou calor, em três fases: iniciação, propagação e terminação.
- A facilidade de substituição de H segue terciário, secundário e primário, e o bromo é mais seletivo que o cloro.
- Haletos de alquila sofrem substituição nucleofílica, e o iodeto é o melhor grupo de saída.
- SN2 tem uma etapa, depende de substrato e nucleófilo e inverte a configuração.
- SN1 passa por carbocátion, depende só do substrato e leva à racemização.
- Anéis aromáticos sofrem substituição eletrofílica, que preserva a aromaticidade.
- Grupos como OH, NH₂ e alquila ativam o anel e dirigem para orto e para.
- Halogênios desativam o anel, mas dirigem para orto e para.
- Grupos como NO₂, CN e COOH desativam e dirigem para meta.
- No tolueno, luz leva o halogênio à cadeia lateral, e ácido de Lewis leva ao anel.
