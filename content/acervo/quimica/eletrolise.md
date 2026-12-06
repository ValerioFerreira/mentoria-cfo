---
id: "quimica/eletrolise"
titulo: "Eletrólise ígnea e aquosa"
objetivo: "Prever os produtos de eletrólises ígneas e aquosas e calcular massas, volumes, cargas e tempos pelas leis de Faraday."
materias: ["quimica"]
base: [{"aula": "quimica/a14", "paginas": "114-122"}]
edital: ["geral:2.6b"]
prerequisitos: ["quimica/pilhas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-18"
fontes: ["OpenStax, Chemistry 2e, 17.7 Electrolysis — https://openstax.org/books/chemistry-2e/pages/17-7-electrolysis — consultado em 2026-11-25", "OpenStax, Chemistry 2e, Appendix L, Standard Electrode Potentials — https://openstax.org/books/chemistry-2e/pages/l-standard-electrode-half-cell-potentials — consultado em 2026-11-25"]
notas: ""
---

Eletrólise é a reação de oxirredução provocada por uma corrente elétrica. Ela caminha no sentido contrário ao natural: consome energia elétrica para produzir substâncias que não se formariam sozinhas. É assim que a indústria obtém sódio, alumínio, cloro e soda cáustica, purifica cobre e reveste peças com cromo ou prata. As questões pedem os produtos formados em cada eletrodo, a comparação com a pilha e cálculos de massa, volume, carga ou tempo.

> [!objetivos]
> - Comparar a célula eletrolítica com a pilha quanto a espontaneidade, polos e reações.
> - Equacionar a eletrólise ígnea de um sal ou óxido fundido.
> - Prever os produtos da eletrólise em solução aquosa pela ordem de descarga dos íons.
> - Calcular massa, volume de gás, carga e tempo com a constante de Faraday.

## Eletrólise e célula eletrolítica

Na **célula eletrolítica**, uma fonte de corrente contínua força os elétrons a seguir o caminho oposto ao espontâneo. A reação forçada tem ΔE negativo e ΔG positivo, por isso só ocorre enquanto há fornecimento de energia. Em uma pilha comum, o Nox muda de forma espontânea; na eletrólise, muda porque a fonte empurra.

A fonte funciona como uma bomba de elétrons. Ela os injeta no eletrodo ligado ao seu polo negativo e os retira do eletrodo ligado ao polo positivo. No primeiro ocorre **redução** (é o cátodo); no segundo, **oxidação** (é o ânodo).

Para conduzir a corrente, os íons precisam se mover. Isso acontece em duas situações: com a substância **fundida** ou **dissolvida** em um solvente. Um sal sólido, com íons presos no retículo, não sofre eletrólise.

A tabela compara os dois tipos de célula.

| Aspecto | Pilha | Célula eletrolítica |
| --- | --- | --- |
| Reação | espontânea | forçada pela fonte |
| ΔE e ΔG | ΔE > 0 e ΔG < 0 | ΔE < 0 e ΔG > 0 |
| Energia | química vira elétrica | elétrica vira química |
| Cátodo (redução) | polo positivo | polo negativo |
| Ânodo (oxidação) | polo negativo | polo positivo |
| Elétrons no fio | ânodo para cátodo | ânodo para cátodo |

> [!pegadinha] O que troca é o sinal
> Nos dois dispositivos a redução ocorre no **cátodo** e a oxidação no **ânodo**. O que se inverte é a polaridade: na eletrólise, o cátodo é **negativo** e o ânodo é **positivo**. Os cátions migram para o cátodo e os ânions para o ânodo.

Como a reação é a inversa de uma reação espontânea, a fonte precisa de uma tensão **maior** que a ddp da reação oposta. Para decompor a água, o valor teórico é de cerca de 1,23 V, calculado nas condições padrão. Na prática aplica-se mais, e o excedente é o **sobrepotencial**, causado pela resistência das reações na superfície dos eletrodos.

Quando um aparelho é ligado ao carregador, a bateria opera como célula eletrolítica: a energia da tomada refaz os reagentes. Quando ele sai do carregador, a mesma célula volta a operar como pilha.

## Eletrólise ígnea

**Eletrólise ígnea** é a que ocorre com a substância fundida, sem água. Há apenas os íons do próprio composto, de modo que o resultado é previsível: o cátion vai ao cátodo e é reduzido, o ânion vai ao ânodo e é oxidado.

### Cloreto de sódio fundido

Aquecido até fundir, o NaCl libera Na⁺ e Cl⁻ móveis. As reações são:

    Cátodo (−): 2 Na⁺ + 2 e⁻ → 2 Na
    Ânodo (+):  2 Cl⁻ → Cl₂ + 2 e⁻
    Global:     2 NaCl(l) → 2 Na(l) + Cl₂(g)

Obtêm-se **sódio metálico** e **gás cloro**. O processo industrial, em uma célula chamada de Downs, usa cátodo de ferro e ânodo de grafita, e os produtos ficam separados para não voltarem a reagir.

Os átomos de cloro formados no ânodo se unem aos pares: por isso o produto é Cl₂, nunca um átomo de Cl isolado.

> [!resolvido] Equacionar uma eletrólise ígnea
> Escreva a eletrólise ígnea do cloreto de magnésio, MgCl₂.
>
> Íons presentes: Mg²⁺ e Cl⁻.
>
> Cátodo (−): Mg²⁺ + 2 e⁻ → Mg
>
> Ânodo: 2 Cl⁻ → Cl₂ + 2 e⁻
>
> Os elétrons já são iguais (2 e 2). Global: MgCl₂(l) → Mg(l) + Cl₂(g).

### Alumínio a partir da alumina

O alumínio é obtido da bauxita, minério do qual se extrai a alumina, Al₂O₃. A alumina funde acima de 2000 °C, o que sairia muito caro. Por isso, no **processo Hall-Héroult**, ela é dissolvida em **criolita** fundida (Na₃AlF₆), que reduz a temperatura de trabalho para perto de 960 °C. A criolita é o **fundente**: não é o minério que se quer decompor.

    Cátodo (−): 4 Al³⁺ + 12 e⁻ → 4 Al
    Ânodo:  6 O²⁻ → 3 O₂ + 12 e⁻
    Carbono do ânodo: 3 C + 3 O₂ → 3 CO₂
    Global: 2 Al₂O₃ + 3 C → 4 Al + 3 CO₂

O oxigênio queima os ânodos de grafita, que precisam ser trocados periodicamente. O alumínio líquido, mais denso, acumula-se no fundo. O gasto de eletricidade é alto, e por isso a reciclagem de latas poupa muita energia.

Metais muito reativos (alcalinos, alcalino-terrosos e alumínio) **não** se obtêm por eletrólise aquosa, porque a água é reduzida no lugar deles. Para esses metais, usa-se o composto fundido.

## Eletrólise em solução aquosa

Na solução aquosa competem os íons do soluto e a própria água, que pode ser reduzida ou oxidada. Em cada eletrodo, descarrega-se a espécie de **reação mais fácil**.

A autoionização da água, H₂O → H⁺ + OH⁻, é reversível e produz poucos íons. Nas equações, a redução e a oxidação da água podem ser escritas assim:

    Cátodo (−): 2 H₂O + 2 e⁻ → H₂ + 2 OH⁻
    Ânodo:  2 H₂O → O₂ + 4 H⁺ + 4 e⁻

### Ordem de descarga

Quando o enunciado não fornece potenciais, aplica-se a regra prática da tabela, que mostra qual espécie reage primeiro.

| Eletrodo | Reagem antes da água | Perdem para a água |
| --- | --- | --- |
| Cátodo (cátions) | Cu²⁺, Ag⁺, Au³⁺ e muitos metais menos reativos | metais alcalinos, alcalino-terrosos e Al³⁺ |
| Ânodo (ânions) | Cl⁻, Br⁻, I⁻ e S²⁻ | SO₄²⁻, NO₃⁻, PO₄³⁻ e F⁻ |

Assim, para Na⁺ ou Al³⁺ no cátodo sai H₂; para um ânion oxigenado ou fluoreto no ânodo sai O₂.

A ordem tem uma sutileza. Pelos potenciais padrão, a água seria oxidada um pouco mais facilmente que o cloreto. Mesmo assim, em soluções concentradas de NaCl, o sobrepotencial favorece a saída de cloro, e é essa a resposta esperada.

```mermaid Como decidir o que sai em cada eletrodo
flowchart TD
  A[Solução aquosa] --> B[Cátodo]
  A --> C[Ânodo]
  B --> D{Qual cátion?}
  D -->|1A, 2A ou Al³⁺| E[Água reduz: H₂]
  D -->|H⁺ de ácido| E2[H⁺ reduz: H₂]
  D -->|outro metal| F[Metal se deposita]
  C --> G{Cl⁻, Br⁻, I⁻ ou S²⁻?}
  G -->|sim| H[Ânion oxida]
  G -->|não: F⁻ ou oxigenado| I[Água oxida: O₂]
```

> [!resolvido] Prever os produtos em duas soluções
> Determine os produtos da eletrólise de NaCl(aq) com eletrodos inertes.
>
> Cátodo (−): Na⁺ perde para a água, logo sai H₂ e sobra OH⁻.
>
> Ânodo: Cl⁻ vence a água, logo sai Cl₂.
>
>     2 NaCl(aq) + 2 H₂O(l) → 2 NaOH(aq) + H₂(g) + Cl₂(g)
>
> Os íons Na⁺ e OH⁻ ficam em solução: ela se torna básica. É o processo **cloro-álcali**.
>
> Agora o CuSO₄(aq), com eletrodos de platina. No cátodo, o Cu²⁺ vence a água e deposita cobre. No ânodo, o SO₄²⁻ perde, e a água libera O₂.
>
>     2 CuSO₄(aq) + 2 H₂O(l) → 2 Cu(s) + O₂(g) + 2 H₂SO₄(aq)
>
> A solução fica ácida e perde a cor azul à medida que o Cu²⁺ acaba.

No sulfato de sódio, Na₂SO₄, nenhum dos íons do sal reage: a eletrólise é, na prática, a da água, 2 H₂O → 2 H₂ + O₂. O sal serve apenas para conduzir a corrente. A água pura, quase sem íons, conduz muito mal.

Na eletrólise da água, o volume de **H₂ é o dobro** do de O₂. O hidrogênio sai no cátodo, ligado ao polo negativo; o oxigênio, no ânodo.

### Eletrodos inertes e ativos

Eletrodos **inertes** (platina, grafita) apenas conduzem. Eletrodos **ativos** participam: quando um metal serve de ânodo e se oxida com facilidade, é ele que reage, e não a água nem o ânion.

É o que ocorre na **galvanoplastia**. Para pratear uma colher, ela é o cátodo; uma barra de prata é o ânodo; e a solução contém nitrato de prata. A prata do ânodo passa para a solução como Ag⁺ e se deposita na colher, sem que a concentração da solução mude muito. A mesma lógica aplica-se à cromagem, à niquelação e ao **refino eletrolítico do cobre**, em que o ânodo é cobre impuro e o cátodo recebe cobre de alta pureza.

## Leis de Faraday e cálculos

A quantidade de substância formada é proporcional à carga que atravessa a célula. A carga é o produto da corrente pelo tempo:

    Q = i · t     (Q em coulombs, i em ampères, t em segundos)

Um mol de elétrons transporta a **constante de Faraday**, F ≈ 96 500 C. Logo:

    n(e⁻) = Q / F

A proporção entre elétrons e produto vem da semirreação. Para depositar 1 mol de Ag⁺ são 1 mol de elétrons; de Cu²⁺, 2; de Al³⁺, 3. Para liberar 1 mol de H₂ ou Cl₂ são 2; de O₂, 4.

> [!bizu] Caminho dos cálculos
> Corrente e tempo dão a carga; a carga dá os mols de elétrons; a semirreação dá os mols do produto; a massa molar dá a massa. No sentido inverso, o mesmo trajeto resolve o tempo.

> [!resolvido] Massa depositada e tempo de operação
> Uma corrente de 5,0 A passa por 1930 s em solução de CuSO₄. Que massa de cobre se deposita? (Cu = 63,5 g/mol)
>
>     Q = 5,0 · 1930 = 9650 C
>     n(e⁻) = 9650 / 96 500 = 0,10 mol
>
> Cu²⁺ + 2 e⁻ → Cu, então há 0,050 mol de cobre:
>
>     m = 0,050 · 63,5 ≈ 3,18 g
>
> Agora o caminho inverso: quanto tempo uma corrente de 1,93 A leva para depositar 2,16 g de prata? (Ag = 108 g/mol)
>
> n(Ag) = 2,16 / 108 = 0,020 mol, e cada Ag⁺ recebe 1 elétron.
>
>     Q = 0,020 · 96 500 = 1930 C
>     t = Q / i = 1930 / 1,93 = 1000 s
>
> São cerca de 16 min 40 s.

### Células ligadas em série

Quando duas ou mais cubas estão **em série**, a mesma carga atravessa todas. Os mols de elétrons são iguais; a massa de cada metal depende da massa molar e do número de elétrons de seu íon.

> [!resolvido] Volume de gases e cubas em série
> Uma carga de 9650 C decompõe água. Calcule os volumes de H₂ e O₂ nas condições normais (0 °C e 1 atm), com 22,4 L/mol.
>
> n(e⁻) = 0,10 mol. Para H₂ são 2 elétrons: 0,050 mol, ou 1,12 L. Para O₂ são 4 elétrons: 0,025 mol, ou 0,56 L.
>
> A razão 2:1 se confirma.
>
> Em outra montagem, duas cubas em série depositam 1,08 g de prata na primeira. Quanto cobre se deposita na segunda? (Ag = 108; Cu = 63,5)
>
> Ag: 1,08 / 108 = 0,010 mol, portanto 0,010 mol de elétrons.
>
> Cu²⁺ usa 2 elétrons: 0,005 mol, ou 0,005 · 63,5 ≈ 0,32 g.

Se o rendimento não for de 100%, a massa obtida é o produto da massa teórica pela fração indicada no enunciado.

## Mapa da seção

A tabela reúne as três situações mais cobradas.

| Sistema | Cátodo (−) | Ânodo (+) |
| --- | --- | --- |
| NaCl fundido | Na | Cl₂ |
| NaCl em água | H₂ e OH⁻ na solução | Cl₂ |
| CuSO₄ em água, inerte | Cu | O₂ |
| Água com Na₂SO₄ | H₂ | O₂ |
| Prateação com ânodo de Ag | Ag deposita | Ag dissolve |

### Para fixar

- Eletrólise é redox forçada por corrente contínua, com ΔE negativo e ΔG positivo.
- Na eletrólise o cátodo é negativo e o ânodo é positivo, mas a redução continua no cátodo.
- Na via ígnea só há os íons do composto; na aquosa a água compete com eles.
- Alcalinos, alcalino-terrosos e alumínio não se depositam a partir de solução aquosa.
- A eletrólise de NaCl(aq) produz H₂, Cl₂ e NaOH.
- Na eletrólise da água, o volume de H₂ é o dobro do de O₂.
- Q = i·t e n(e⁻) = Q/F, com F ≈ 96 500 C/mol.
- Cubas em série recebem a mesma carga.
