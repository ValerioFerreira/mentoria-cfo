---
id: "quimica/pilhas"
titulo: "Pilhas: oxirredução, célula galvânica e potencial"
objetivo: "Identificar e balancear reações de oxirredução, descrever o funcionamento de uma pilha e calcular o seu potencial."
materias: ["quimica"]
base: [{"aula": "quimica/a14", "paginas": "3-18"}]
edital: ["geral:2.6a"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-18"
fontes: ["OpenStax, Chemistry 2e, 17.1 Review of Redox Chemistry — https://openstax.org/books/chemistry-2e/pages/17-1-review-of-redox-chemistry — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 17.2 Galvanic Cells — https://openstax.org/books/chemistry-2e/pages/17-2-galvanic-cells — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 17.4 Potential, Free Energy, and Equilibrium — https://openstax.org/books/chemistry-2e/pages/17-4-potential-free-energy-and-equilibrium — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 17.5 Batteries and Fuel Cells — https://openstax.org/books/chemistry-2e/pages/17-5-batteries-and-fuel-cells — consultado em 2026-11-25", "OpenStax, Chemistry 2e, Appendix L, Standard Electrode Potentials — https://openstax.org/books/chemistry-2e/pages/l-standard-electrode-half-cell-potentials — consultado em 2026-11-25"]
notas: ""
---

Uma pilha transforma energia química em energia elétrica. Ela faz isso separando, no espaço, duas metades de uma reação em que elétrons mudam de dono: em um ponto uma substância os entrega, em outro uma substância os recebe, e o caminho entre os dois passa por um fio. Para entender o dispositivo, é preciso dominar a oxirredução: contar elétrons, balancear equações e comparar a força com que cada espécie atrai elétrons. As provas cobram justamente essa cadeia: número de oxidação, agentes, polos, sentido da corrente e voltagem.

> [!objetivos]
> - Calcular o número de oxidação e reconhecer uma reação de oxirredução.
> - Indicar quem oxida, quem reduz, o agente oxidante e o agente redutor.
> - Balancear equações redox pelos métodos das semirreações e da variação do Nox.
> - Descrever uma célula galvânica, seus eletrodos, a ponte salina e a notação em diagrama.
> - Calcular o potencial de uma pilha e prever se a reação é espontânea.

## Oxidação, redução e número de oxidação

**Reação de oxirredução** (ou redox) é aquela em que há transferência de elétrons. A **oxidação** é a perda de elétrons; a **redução** é o ganho de elétrons. As duas acontecem sempre juntas, porque os elétrons perdidos por uma espécie precisam ser recebidos por outra.

Para enxergar essa transferência, usa-se o **número de oxidação** (Nox). Nos íons simples, ele é a própria carga: no Fe³⁺ o Nox é +3, no Cl⁻ é −1. Nas ligações covalentes, é a carga que o átomo teria se cada par compartilhado ficasse inteiramente com o átomo mais eletronegativo. É uma contabilidade, útil mesmo quando não existe íon de verdade.

Na oxidação o Nox **aumenta**; na redução o Nox **diminui**.

### Regras para achar o Nox

A tabela abaixo reúne os valores que servem de ponto de partida em quase todos os cálculos.

| Espécie ou elemento | Condição | Nox |
| --- | --- | --- |
| Substância simples (O₂, Fe, S₈, N₂) | sempre | 0 |
| Metais alcalinos e Ag | em compostos | +1 |
| Metais alcalino-terrosos e Zn | em compostos | +2 |
| Al | em compostos | +3 |
| Flúor | em compostos | −1 |
| Hidrogênio | com ametais; em hidretos metálicos | +1; −1 |
| Oxigênio | regra geral; peróxidos; superóxidos | −2; −1; −1/2 |
| Oxigênio ligado ao flúor | OF₂; O₂F₂ | +2; +1 |
| Halogênios (Cl, Br, I) | em haletos binários com metais | −1 |

Duas somas completam o método. Em uma substância neutra, os Nox de todos os átomos somam **zero**. Em um íon com vários átomos, somam **a carga do íon**.

Os elementos podem ter vários estados. Para os representativos, o maior Nox costuma ser o número de elétrons de valência, e o menor corresponde aos elétrons que faltam até oito, com sinal negativo. O cloro, por exemplo, vai de −1 (no NaCl) a +7 (no KClO₄).

> [!resolvido] Nox em um composto e em um íon
> Encontre o Nox do cromo no dicromato de potássio, K₂Cr₂O₇, e o do enxofre no íon sulfito, SO₃²⁻.
>
> No K₂Cr₂O₇, o potássio vale +1 e o oxigênio −2. A substância é neutra:
>
>     2·(+1) + 2·x + 7·(−2) = 0  →  2x = 12  →  x = +6
>
> No SO₃²⁻, a soma é igual à carga do íon:
>
>     x + 3·(−2) = −2  →  x = +4
>
> Resposta: cromo +6 e enxofre +4.

### Como reconhecer uma reação redox

Compare o Nox de cada elemento nos reagentes e nos produtos. Se algum Nox mudou, a reação é de oxirredução. Se nenhum mudou, ela não é, mesmo que forme precipitado, gás ou água.

Em reações de neutralização, de dupla troca e de precipitação, os íons apenas trocam de parceiro. Já a reação de um metal com um ácido liberando hidrogênio, a combustão e a decomposição que libera uma substância simples costumam ser redox. Quando uma substância simples aparece em um lado e o elemento está combinado no outro, houve mudança de Nox.

Compare duas reações parecidas. Na decomposição do carbonato de cálcio, CaCO₃ → CaO + CO₂, o cálcio fica +2, o carbono +4 e o oxigênio −2 nos dois lados: **não** há oxirredução. Já na queima do magnésio, 2 Mg + O₂ → 2 MgO, o magnésio vai de 0 a +2 e o oxigênio de 0 a −2: há oxirredução.

### Agente oxidante e agente redutor

Os nomes dos agentes se referem ao efeito que a espécie provoca na **outra**. Quem oxida (perde elétrons) provoca a redução do parceiro: é o **agente redutor**. Quem reduz (ganha elétrons) provoca a oxidação do parceiro: é o **agente oxidante**.

Considere um fio de zinco mergulhado em uma solução de sal de cobre:

    Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)

O zinco passa de 0 a +2: oxida e é o agente redutor. O Cu²⁺ passa de +2 a 0: reduz e é o agente oxidante. As espécies Zn²⁺/Zn e Cu²⁺/Cu formam dois **pares redox**: a forma oxidada e a forma reduzida do mesmo elemento.

> [!pegadinha] O agente é a espécie inteira
> Agente oxidante e redutor são **substâncias ou íons**, não átomos isolados. No KMnO₄ que reage reduzindo o manganês, o agente oxidante é o permanganato (ou o KMnO₄), e não "o Mn⁷⁺". E o agente oxidante é sempre quem **sofre redução**.

Algumas substâncias sofrem as duas transformações ao mesmo tempo. Na decomposição da água oxigenada, 2 H₂O₂ → 2 H₂O + O₂, parte do oxigênio vai de −1 a −2 e parte vai de −1 a 0. Esse caso se chama **desproporcionamento** (ou auto-oxirredução).

## Balanceamento de reações redox

Em uma equação redox, não basta igualar os átomos: a carga total também precisa ser igual nos dois lados, e o número de elétrons cedidos deve ser igual ao de elétrons recebidos.

### Método das semirreações

Separa-se a reação em uma **semirreação** de oxidação e outra de redução. Em meio ácido, a sequência é:

1. Escrever o esqueleto de cada semirreação.
2. Acertar os átomos diferentes de O e H.
3. Acertar o oxigênio com H₂O.
4. Acertar o hidrogênio com H⁺.
5. Acertar a carga com elétrons.
6. Multiplicar as semirreações para igualar os elétrons.
7. Somar e simplificar o que se repete dos dois lados.

Em meio básico, faz-se o mesmo e, no fim, soma-se aos **dois** lados um OH⁻ para cada H⁺ que sobrou. H⁺ e OH⁻ juntos viram água, e as águas repetidas são simplificadas.

> [!resolvido] Semirreações em meio ácido
> Balancear MnO₄⁻ + Fe²⁺ → Mn²⁺ + Fe³⁺, em meio ácido.
>
> Oxidação: Fe²⁺ → Fe³⁺ + e⁻
>
> Redução: o manganês já está acertado; faltam 4 H₂O à direita, depois 8 H⁺ à esquerda. A carga à esquerda fica +7 e à direita +2, logo entram 5 elétrons à esquerda:
>
>     MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O
>
> Multiplica-se a oxidação por 5 e soma-se:
>
>     MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O
>
> Conferência de carga: −1 + 10 + 8 = +17 à esquerda; +2 + 15 = +17 à direita.

> [!resolvido] Semirreações em meio básico
> Balancear MnO₄⁻ + SO₃²⁻ → MnO₂ + SO₄²⁻, em meio básico.
>
> Redução (como se fosse ácido): MnO₄⁻ + 4 H⁺ + 3 e⁻ → MnO₂ + 2 H₂O
>
> Oxidação: SO₃²⁻ + H₂O → SO₄²⁻ + 2 H⁺ + 2 e⁻
>
> Multiplica-se a redução por 2 e a oxidação por 3 (seis elétrons) e soma-se:
>
>     2 MnO₄⁻ + 3 SO₃²⁻ + 2 H⁺ → 2 MnO₂ + 3 SO₄²⁻ + H₂O
>
> Somam-se 2 OH⁻ aos dois lados. À esquerda formam-se 2 H₂O; simplificando com a água da direita:
>
>     2 MnO₄⁻ + 3 SO₃²⁻ + H₂O → 2 MnO₂ + 3 SO₄²⁻ + 2 OH⁻

### Método da variação do Nox

É útil em equações moleculares. Calcula-se quanto o Nox de cada elemento mudou, multiplica-se pelo número de átomos envolvidos e cruzam-se os totais para que os elétrons se compensem. Depois, o restante se acerta por tentativas.

> [!resolvido] Variação do Nox
> Balancear Cu + HNO₃ → Cu(NO₃)₂ + NO + H₂O.
>
> O cobre vai de 0 a +2 (perde 2 elétrons). O nitrogênio que forma NO vai de +5 a +2 (ganha 3). Para igualar em 6 elétrons: 3 Cu e 2 NO.
>
> Há ainda nitrogênio que **não mudou** de Nox: os 6 nitratos dos 3 Cu(NO₃)₂. O total de HNO₃ é 6 + 2 = 8, e o hidrogênio dá 4 H₂O:
>
>     3 Cu + 8 HNO₃ → 3 Cu(NO₃)₂ + 2 NO + 4 H₂O
>
> O oxigênio confere: 24 dos dois lados.

> [!atencao] Nem todo átomo do reagente muda
> No exemplo anterior, só 2 dos 8 HNO₃ atuam como oxidante. Os outros 6 fornecem o ânion do sal. Quem coloca o coeficiente do oxidante direto na equação, sem somar a parte que não reage por redox, erra o balanceamento.

## Célula galvânica

**Célula eletroquímica** é o dispositivo que liga uma reação redox a uma corrente elétrica. Há dois tipos. Na **célula galvânica** (pilha ou célula voltaica), uma reação espontânea produz corrente. Na **célula eletrolítica**, uma fonte externa força uma reação que não ocorreria sozinha.

Se o zinco for colocado diretamente na solução de Cu²⁺, os elétrons passam de um para o outro no contato, e a energia se perde como calor. A pilha separa as duas semirreações em compartimentos, chamados **semicélulas** ou meias-pilhas, e obriga os elétrons a dar a volta por um fio.

Cada semicélula (também dita **semipilha**) tem um **eletrodo** (o condutor sólido) em contato com um **eletrólito** (a solução com íons). A montagem clássica é a **pilha de Daniell**: zinco em solução de ZnSO₄ de um lado, cobre em solução de CuSO₄ do outro. O esquema abaixo mostra as partes e os sentidos de movimento.

```svg Pilha de Daniell com fio externo e ponte salina
<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif" font-size="13">
<rect x="0" y="0" width="600" height="340" fill="#ffffff"/>
<rect x="60" y="150" width="180" height="150" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
<rect x="360" y="150" width="180" height="150" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
<rect x="95" y="100" width="28" height="170" fill="#5b6778"/>
<rect x="477" y="100" width="28" height="170" fill="#d9640f"/>
<path d="M110 100 L110 45 L490 45 L490 100" fill="none" stroke="#0e1b2e" stroke-width="2"/>
<rect x="265" y="28" width="70" height="34" fill="#ffffff" stroke="#0e1b2e" stroke-width="2"/>
<text x="300" y="50" text-anchor="middle" fill="#0e1b2e">voltímetro</text>
<path d="M190 230 L190 115 L410 115 L410 230" fill="none" stroke="#e9a90c" stroke-width="22"/>
<text x="300" y="107" text-anchor="middle" fill="#0e1b2e">ponte salina</text>
<text x="190" y="135" text-anchor="middle" fill="#2563eb">← ânions</text>
<text x="410" y="135" text-anchor="middle" fill="#d4301f">cátions →</text>
<text x="185" y="38" text-anchor="middle" fill="#7c3aed">elétrons →</text>
<text x="60" y="92" fill="#0e1b2e">Zn: ânodo (−)</text>
<text x="540" y="92" text-anchor="end" fill="#0e1b2e">Cu: cátodo (+)</text>
<text x="150" y="285" text-anchor="middle" fill="#0e1b2e">ZnSO₄(aq)</text>
<text x="450" y="285" text-anchor="middle" fill="#0e1b2e">CuSO₄(aq)</text>
<text x="150" y="325" text-anchor="middle" fill="#0e1b2e">Zn → Zn²⁺ + 2 e⁻</text>
<text x="450" y="325" text-anchor="middle" fill="#0e1b2e">Cu²⁺ + 2 e⁻ → Cu</text>
</svg>
```

### Ânodo, cátodo e o que muda em cada um

O **ânodo** é o eletrodo onde ocorre oxidação. O **cátodo** é o eletrodo onde ocorre redução. Essas definições valem para qualquer célula. Já os **sinais** dependem do tipo: na pilha, o ânodo é o polo **negativo** (de onde os elétrons saem) e o cátodo é o polo **positivo** (para onde vão).

A comparação a seguir descreve a pilha de Daniell em funcionamento.

| Aspecto | Ânodo (Zn) | Cátodo (Cu) |
| --- | --- | --- |
| Processo | oxidação | redução |
| Polo na pilha | negativo | positivo |
| Massa do eletrodo | diminui | aumenta |
| Íons do metal na solução | concentração sobe | concentração cai |
| Íons vindos da ponte | ânions | cátions |

> [!bizu] Vogal com vogal, consoante com consoante
> **Â**nodo e **o**xidação começam com vogal; **c**átodo e **r**edução começam com consoante. Outro mnemônico é **CRAO**: cátodo reduz, ânodo oxida. Vale para pilha e para eletrólise; só os sinais dos polos trocam.

> [!resolvido] Massa consumida e massa depositada
> Em uma pilha de Daniell, o eletrodo de zinco perde 3,27 g. Quanto o eletrodo de cobre ganha? Use Zn = 65,4 g/mol e Cu = 63,5 g/mol.
>
> Zinco consumido: 3,27 / 65,4 = 0,050 mol, que libera 0,10 mol de elétrons. Cada Cu²⁺ recebe 2 elétrons, logo se depositam 0,050 mol de cobre.
>
>     massa = 0,050 · 63,5 ≈ 3,18 g

### Ponte salina

Com o funcionamento, a solução do ânodo ganha cátions (Zn²⁺) e ficaria positiva; a do cátodo perde cátions (Cu²⁺) e ficaria negativa. Esse desequilíbrio pararia a corrente quase de imediato. A **ponte salina** resolve o problema: é um tubo com um eletrólito inerte, como Na₂SO₄ ou KNO₃, em solução ou gel, com extremidades porosas.

Dela saem **ânions para o ânodo** e **cátions para o cátodo**. Essa migração fecha o circuito, comunica as duas semipilhas e mantém as soluções eletricamente neutras. Uma placa porosa que separa os dois líquidos cumpre a mesma função.

> [!pegadinha] Elétrons não passam pela ponte
> Os **elétrons** andam pelo fio externo, do ânodo para o cátodo. Pela ponte salina e pelas soluções passam **íons**. A ponte também não serve para aumentar a velocidade das semirreações, não troca elétrons e não é "bloqueio" de íons.

### Eletrodos inertes e diagrama de célula

Quando as duas formas do par são solúveis (Fe³⁺ e Fe²⁺) ou quando há gás (H₂, Cl₂), não existe um metal reagente para servir de contato. Usa-se um **eletrodo inerte**, de platina ou grafita, que apenas conduz os elétrons. Quando o próprio metal participa da reação, o eletrodo é chamado ativo.

O **diagrama de célula** resume a pilha em uma linha. As convenções são:

- o ânodo fica à esquerda e o cátodo à direita;
- uma barra (|) indica mudança de fase;
- espécies na mesma fase são separadas por vírgula;
- a barra dupla (||) representa a ponte salina.

Para a pilha de Daniell:

    Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s)

> [!resolvido] Leitura de um diagrama
> Descreva a célula Mg(s) | Mg²⁺(aq) || Fe³⁺(aq), Fe²⁺(aq) | Pt(s).
>
> À esquerda está o ânodo: Mg → Mg²⁺ + 2 e⁻. À direita está o cátodo, onde ocorre Fe³⁺ + e⁻ → Fe²⁺ na superfície da platina, que é inerte.
>
> Igualando os elétrons (cátodo vezes 2):
>
>     Mg(s) + 2 Fe³⁺(aq) → Mg²⁺(aq) + 2 Fe²⁺(aq)
>
> Os elétrons vão do magnésio para a platina pelo fio.

## Potencial da pilha

O **potencial** da célula, ou diferença de potencial (ddp), mede quanta energia cada unidade de carga recebe ao atravessar o circuito. Sua unidade é o volt: 1 V = 1 J/C. Quanto maior a diferença de "apetite" por elétrons entre os dois pares, maior a voltagem.

### Potencial padrão de redução

Não é possível medir o potencial de um eletrodo isolado. Por isso escolheu-se uma referência: o **eletrodo padrão de hidrogênio** (2 H⁺ + 2 e⁻ → H₂), com E° = 0 V. Os demais valores são medidos contra ele, nas condições padrão: solutos a 1 mol/L e gases a 1 bar, normalmente a 25 °C.

Os valores tabelados são **potenciais de redução**. A tabela traz alguns deles, arredondados a duas casas.

| Semirreação de redução | E° (V) |
| --- | --- |
| Li⁺ + e⁻ → Li | −3,04 |
| Mg²⁺ + 2 e⁻ → Mg | −2,37 |
| Al³⁺ + 3 e⁻ → Al | −1,66 |
| Zn²⁺ + 2 e⁻ → Zn | −0,76 |
| Fe²⁺ + 2 e⁻ → Fe | −0,45 |
| 2 H⁺ + 2 e⁻ → H₂ | 0,00 |
| Cu²⁺ + 2 e⁻ → Cu | +0,34 |
| Ag⁺ + e⁻ → Ag | +0,80 |
| Cl₂ + 2 e⁻ → 2 Cl⁻ | +1,36 |
| F₂ + 2 e⁻ → 2 F⁻ | +2,87 |

Para o ferro, muitas tabelas usam −0,44 V. Em prova, vale o dado do enunciado.

**Quanto maior o E° de redução, maior a tendência de ganhar elétrons.** A forma oxidada de um par com E° alto é um bom agente oxidante (F₂, Cl₂, Ag⁺). A forma reduzida de um par com E° baixo é um bom agente redutor (Li, Mg, Al). O gráfico compara alguns metais.

```grafico Potenciais padrão de redução de cinco pares metálicos
{"tipo": "barras", "titulo": "E° de redução (V)", "eixoX": "par redox", "eixoY": "E° (V)", "categorias": ["Mg²⁺/Mg", "Zn²⁺/Zn", "Fe²⁺/Fe", "Cu²⁺/Cu", "Ag⁺/Ag"], "series": [{"rotulo": "E°", "valores": [-2.37, -0.76, -0.45, 0.34, 0.80]}]}
```

### Cálculo da ddp

Numa pilha, o par de **maior** E° de redução fica no cátodo, e o de menor E° é obrigado a oxidar no ânodo. Usando os dois potenciais **de redução**, como estão na tabela:

    ΔE° = E°(cátodo) − E°(ânodo)

Também se pode somar o potencial de redução do cátodo ao potencial de **oxidação** do ânodo, que é o mesmo número com o sinal trocado. Use um dos caminhos, nunca os dois juntos.

> [!resolvido] Pilha de alumínio e cobre
> Calcule a ddp da pilha formada por Al³⁺/Al (E° = −1,66 V) e Cu²⁺/Cu (E° = +0,34 V) e escreva a reação global.
>
> O cobre tem o maior E°: cátodo. O alumínio é o ânodo.
>
>     ΔE° = 0,34 − (−1,66) = +2,00 V
>
> Ânodo (vezes 2): 2 Al → 2 Al³⁺ + 6 e⁻
>
> Cátodo (vezes 3): 3 Cu²⁺ + 6 e⁻ → 3 Cu
>
>     2 Al(s) + 3 Cu²⁺(aq) → 2 Al³⁺(aq) + 3 Cu(s)

> [!pegadinha] E° não se multiplica
> Ao multiplicar uma semirreação para igualar os elétrons, o potencial **não** é multiplicado. Ele é uma grandeza intensiva: energia por carga. No exemplo, usar 3 × 0,34 ou 2 × 1,66 está errado. A pilha de Daniell dá 0,34 − (−0,76) = 1,10 V, seja qual for o tamanho das placas.

### Espontaneidade e energia livre

Se ΔE° > 0, a reação é **espontânea** nas condições padrão e a montagem funciona como pilha. Se ΔE° < 0, ela não ocorre no sentido escrito: só acontece com energia fornecida de fora, e o sentido inverso é o espontâneo.

A ligação com a energia livre de Gibbs é:

    ΔG° = −n·F·ΔE°

Nela, n é o número de mols de elétrons transferidos e F ≈ 96 485 C/mol é a constante de Faraday. ΔE° positivo corresponde a ΔG° negativo. No exemplo do alumínio com cobre, n = 6, e ΔG° = −6 · 96 485 · 2,00 ≈ −1,16 × 10⁶ J, ou cerca de −1160 kJ.

Esse critério responde a um tipo comum de questão: "o metal reage com a solução?". Um metal desloca da solução os íons de um par com E° **maior** que o seu. Ferro mergulhado em solução de Cu²⁺ reage; prata mergulhada na mesma solução não reage.

> [!resolvido] Prever se há reação
> Uma lâmina de níquel (E° = −0,26 V) é colocada em solução de Zn²⁺ (E° = −0,76 V). Há reação?
>
> A reação proposta seria Ni + Zn²⁺ → Ni²⁺ + Zn: o zinco reduziria (cátodo) e o níquel oxidaria (ânodo).
>
>     ΔE° = −0,76 − (−0,26) = −0,50 V
>
> Como ΔE° é negativo, **não há reação** espontânea. O contrário, zinco em solução de Ni²⁺, ocorre.

### Fora das condições padrão

Quando as concentrações ou pressões não são padrão, o potencial muda. A **equação de Nernst**, a 25 °C, é:

    E = E° − (0,059/n)·log Q

Q é o quociente de reação, escrito com as concentrações dos produtos sobre as dos reagentes. Sólidos e líquidos puros não entram em Q. Por isso, aumentar a massa de um eletrodo sólido **não altera** a ddp.

> [!resolvido] Daniell com cobre diluído
> Calcule E da pilha Zn | Zn²⁺ (1,0 mol/L) || Cu²⁺ (0,010 mol/L) | Cu, com E° = 1,10 V.
>
> Q = [Zn²⁺]/[Cu²⁺] = 1,0/0,010 = 100, e n = 2.
>
>     E = 1,10 − (0,059/2)·2 = 1,10 − 0,059 ≈ 1,04 V
>
> Menos reagente no cátodo significa menor voltagem.

Durante o uso, os reagentes são consumidos, Q aumenta e a ddp cai. No equilíbrio, E = 0 e a pilha está descarregada. Duas semicélulas do mesmo par com concentrações diferentes também geram uma pequena voltagem: é a **pilha de concentração**.

## Pilhas e baterias do cotidiano

**Bateria** é uma célula galvânica, ou um conjunto delas ligadas em série, feita para um uso prático. As **primárias** são descartáveis, porque a reação não é revertida de modo útil. As **secundárias** são recarregáveis: durante a recarga, uma fonte externa força a reação inversa, ou seja, a bateria passa a funcionar como célula eletrolítica.

| Dispositivo | Ânodo | Cátodo (reage) | Tensão por célula | Recarga |
| --- | --- | --- | --- | --- |
| Pilha seca comum | Zn | MnO₂ (barra de grafita) | cerca de 1,5 V | não |
| Alcalina | Zn | MnO₂, meio com KOH | cerca de 1,4 a 1,5 V | em geral não |
| Chumbo-ácido | Pb | PbO₂, em H₂SO₄ | cerca de 2 V | sim |
| Níquel-cádmio | Cd | óxido de níquel | cerca de 1,2 V | sim |
| Íon-lítio | Li na grafita | óxido de cobalto e lítio | cerca de 3,7 V | sim |
| Célula a combustível | H₂ | O₂ | cerca de 1,2 V | abastecimento contínuo |

Na **pilha seca**, o recipiente de zinco é o ânodo e a barra de grafita é só o contato do cátodo; quem se reduz é o MnO₂, em uma pasta com NH₄Cl e ZnCl₂. A **alcalina** usa o mesmo par com hidróxido de potássio e entrega mais energia.

A **bateria de automóvel** tem seis células de 2 V em série, somando 12 V. Na descarga:

    Pb(s) + PbO₂(s) + 2 H₂SO₄(aq) → 2 PbSO₄(s) + 2 H₂O(l)

O ácido é consumido e a densidade da solução diminui, o que permite avaliar a carga. Chumbo e cádmio são metais tóxicos: essas baterias exigem descarte em coleta própria.

Na **célula a combustível**, os reagentes entram continuamente. A reação global é 2 H₂ + O₂ → 2 H₂O, a mesma da combustão, mas a energia sai em boa parte como eletricidade.

Pense em um rádio de equipe. Um rádio portátil usa uma bateria de íon-lítio de 7,4 V. Como cada célula fornece cerca de 3,7 V, há duas células ligadas em série. Ligadas em paralelo, a tensão seria de 3,7 V e a carga disponível, maior.

## Mapa da seção

O fluxo abaixo organiza a resolução de uma questão de pilha.

```mermaid Roteiro para resolver questões de pilha
flowchart TD
  A[Ler os potenciais] --> Q{O que a questão pede?}
  Q -->|Montar a pilha| B[Maior E° de redução: cátodo]
  B --> C[Menor E°: ânodo]
  C --> D[ΔE° = cátodo menos ânodo, sempre positivo]
  D --> H[Elétrons: ânodo para cátodo]
  Q -->|Testar uma reação dada| R[Cátodo = quem reduz na equação; ânodo = quem oxida]
  R --> S[ΔE° = cátodo menos ânodo]
  S --> E{ΔE° positivo?}
  E -->|sim| F[Reação espontânea]
  E -->|não| G[Não ocorre nesse sentido]
```

| Ideia | Regra |
| --- | --- |
| Oxidação | perde elétrons, Nox sobe, é o agente redutor |
| Redução | ganha elétrons, Nox desce, é o agente oxidante |
| Pilha | espontânea, ânodo (−), cátodo (+) |
| Ponte salina | ânions ao ânodo, cátions ao cátodo |
| Voltagem | ΔE° = E°(cátodo) − E°(ânodo) |
| Energia | ΔG° = −n·F·ΔE° |

### Para fixar

- Há oxirredução somente quando o Nox de pelo menos um elemento muda.
- O agente oxidante sofre redução; o agente redutor sofre oxidação.
- No balanceamento redox, igualam-se átomos, cargas e elétrons transferidos.
- O ânodo é sempre o local da oxidação e o cátodo o da redução; na pilha, o ânodo é negativo.
- Elétrons percorrem o fio do ânodo ao cátodo; íons atravessam a ponte salina.
- No diagrama de célula, o ânodo vem à esquerda e a barra dupla representa a ponte salina.
- Multiplicar uma semirreação não multiplica o potencial.
- ΔE° positivo indica reação espontânea e ΔG° negativo nas condições padrão.
