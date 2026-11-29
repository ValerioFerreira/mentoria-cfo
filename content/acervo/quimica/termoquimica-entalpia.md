---
id: "quimica/termoquimica-entalpia"
titulo: "Termoquímica: calor, entalpia e reações endotérmicas e exotérmicas"
objetivo: "Relacionar calor, trabalho e entalpia, medir trocas de energia e calcular a variação de entalpia de reações e mudanças de estado."
materias: ["quimica"]
base: [{"aula": "quimica/a12", "paginas": "3-21"}]
edital: ["geral:2.2a"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 5.1 Energy Basics — https://openstax.org/books/chemistry-2e/pages/5-1-energy-basics — consultado em 2026-11-25", "OpenStax Chemistry 2e, 5.2 Calorimetry — https://openstax.org/books/chemistry-2e/pages/5-2-calorimetry — consultado em 2026-11-25", "OpenStax Chemistry 2e, 5.3 Enthalpy — https://openstax.org/books/chemistry-2e/pages/5-3-enthalpy — consultado em 2026-11-25"]
notas: "Cerca de 50% da referência (o material-base inclui introdução, repetições e comentários de questões). Aviso de cobertura por palavras de exemplos e frases do texto-base; conceitos cobertos com exemplos próprios."
---

Toda reação química troca energia com o que está ao redor. A queima de um combustível aquece a sala, e uma compressa química de emergência esfria a pele. A **termoquímica** mede essas trocas, em geral na forma de calor, e permite prever quanta energia um combustível fornece ou quanto calor um incêndio pode liberar.

> [!objetivos]
> - Distinguir sistema, vizinhança, temperatura, calor, trabalho e energia interna.
> - Aplicar a primeira lei da termodinâmica com os sinais corretos.
> - Calcular calor com capacidade calorífica, calor específico e calor latente.
> - Interpretar a variação de entalpia e classificar processos como endotérmicos ou exotérmicos.
> - Calcular entalpias de reação a partir de equações termoquímicas e de entalpias de formação.

## Sistema, energia e primeira lei

### Sistema e vizinhança

**Sistema** é a parte do universo que se escolhe estudar, como o conteúdo de um béquer. **Vizinhança** é todo o resto, de onde se observa a troca. A tabela classifica o sistema conforme o que atravessa sua fronteira.

| Sistema | Troca matéria | Troca energia | Exemplo aproximado |
| --- | --- | --- | --- |
| Aberto | sim | sim | panela destampada |
| Fechado | não | sim | garrafa de refrigerante lacrada |
| Isolado | não | não | garrafa térmica de boa qualidade |

Nenhum recipiente real é perfeitamente isolado. A garrafa térmica apenas retarda a troca.

### Temperatura, calor e trabalho

**Temperatura** mede o grau médio de agitação das partículas (energia cinética média). **Calor** é a energia térmica **em trânsito** entre corpos, por causa de uma diferença de temperatura. Ele passa espontaneamente do corpo mais quente para o mais frio, até o **equilíbrio térmico**. Um corpo não "contém calor": contém energia interna.

A **lei zero** afirma que, se A está em equilíbrio térmico com B, e B com C, então A e C também estão em equilíbrio entre si. Ela justifica o uso do termômetro.

As escalas se relacionam por T(K) = t(°C) + 273,15 e t(°C)/5 = (t(°F) − 32)/9. Uma **variação** de 1 °C equivale a uma variação de 1 K.

Para converter, uma febre de 39 °C equivale a 312,15 K e, pela fórmula, a 102,2 °F. O zero da escala kelvin, o zero absoluto, é o limite inferior de temperatura, e por isso a escala não usa o símbolo de grau nem admite valores negativos.

**Trabalho** é a transferência de energia associada a uma força que provoca deslocamento. Um gás que empurra um êmbolo realiza trabalho. A unidade de calor e trabalho no SI é o **joule** (J). Ainda se usa a **caloria**: 1 cal = 4,184 J. A "caloria" dos rótulos de alimentos é a quilocaloria (kcal).

> [!pegadinha] Temperatura não é calor
> Uma banheira morna tem muito mais energia térmica que uma faísca, apesar de a faísca estar em temperatura muito maior. Temperatura e quantidade de calor são grandezas diferentes.

### Energia interna e funções de estado

O trabalho mecânico é o produto da força pela distância percorrida na direção dela. Erguer um objeto de massa m a uma altura h exige trabalho m·g·h contra o peso. Um joule é o trabalho de uma força de um newton ao longo de um metro, ou 1 kg·m²/s². Um gás comprimido, uma mola apertada e uma bateria carregada têm capacidade de realizar trabalho que perdem ao se descarregar.

A **energia interna** (U) é a soma das energias das partículas do sistema. Seu valor absoluto não se mede, mas sua variação, ΔU, pode ser obtida.

Uma **função de estado** depende apenas do estado atual, e não do caminho. Energia interna, entalpia, entropia, pressão, volume e temperatura são funções de estado. **Calor e trabalho não são**: descrevem a transferência em um caminho específico. Subir um andar pela escada ou pela rampa muda o trabalho feito, mas não a altura final.

### Primeira lei da termodinâmica

A **primeira lei** é a conservação da energia:

    ΔU = q + w

A convenção usada na química toma o sistema como referência. A tabela mostra os sinais.

| Grandeza | Positiva quando | Negativa quando |
| --- | --- | --- |
| q (calor) | o sistema recebe calor | o sistema cede calor |
| w (trabalho) | o sistema sofre trabalho (compressão) | o sistema realiza trabalho (expansão) |

Num sistema **isolado**, ΔU = 0. Numa transformação **adiabática** (q = 0), ΔU = w. Com volume **constante**, não há trabalho de expansão, e ΔU = q.

Para um gás que se expande contra pressão externa constante, w = −P·ΔV.

> [!resolvido] Calor e trabalho
> **Enunciado:** um gás recebe 500 J de calor e se expande em 2,0 L contra pressão externa de 1,0 × 10⁵ Pa. Qual a variação da energia interna?
>
> **Raciocínio:** ΔV = 2,0 × 10⁻³ m³. w = −1,0 × 10⁵ × 2,0 × 10⁻³ = −200 J. ΔU = 500 + (−200).
>
> **Resposta:** ΔU = +300 J.

Três nomes descrevem o que se mantém fixo num processo. **Isotérmico** é o de temperatura constante, **isobárico** o de pressão constante e **isocórico**, ou isovolumétrico, o de volume constante. O adiabático, por sua vez, é o que não troca calor, e nele a temperatura pode variar bastante.

Atenção a livros de Física que escrevem ΔU = Q − τ, com τ sendo o trabalho **feito pelo gás**. A ideia é a mesma; muda a convenção do sinal.

## Medir o calor

### Capacidade calorífica e calor específico

A **capacidade calorífica** (C) é o calor necessário para variar a temperatura de um corpo em 1 K: C = q/ΔT. Ela depende da quantidade de matéria. Por massa, obtém-se o **calor específico** (c); por mol, a capacidade calorífica molar.

    q = m · c · ΔT
    ΔT = T final − T inicial

Para a água líquida, c ≈ 4,18 J/(g·K), ou 1 cal/(g·°C). Esse valor alto explica por que a água absorve muito calor e é eficiente no resfriamento. O gelo tem c ≈ 2,09 J/(g·K).

Em um conjunto isolado, o calor cedido por um corpo é recebido pelos outros:

    q(cedido) + q(recebido) = 0

> [!resolvido] Mistura de águas
> **Enunciado:** misturam-se 200 g de água a 80 °C com 300 g a 20 °C num recipiente isolado. Qual a temperatura final?
>
> **Raciocínio:** 200 · c · (T − 80) + 300 · c · (T − 20) = 0. Cancelando c: 500T = 16.000 + 6.000.
>
> **Resposta:** T = 44 °C.

### Calorimetria

O **calorímetro** é um recipiente isolado com termômetro. Num modelo simples, à pressão atmosférica (dois copos de isopor), o calor medido vale ΔH. Na **bomba calorimétrica**, de volume constante, o calor medido vale ΔU. O calor liberado pela reação é igual, com sinal contrário, ao absorvido pela solução e pelo calorímetro.

> [!resolvido] Calor de dissolução
> **Enunciado:** 4,0 g de NaOH (40 g/mol) são dissolvidos em 196 g de água num calorímetro de capacidade desprezível. A temperatura sobe 5,2 °C. Com c = 4,18 J/(g·°C), qual o ΔH de dissolução por mol?
>
> **Raciocínio:** a solução (200 g) absorve q = 200 · 4,18 · 5,2 ≈ 4.347 J. São 0,10 mol de NaOH. Por mol: 43,5 kJ. Como a solução aqueceu, a dissolução liberou calor.
>
> **Resposta:** ΔH ≈ −43,5 kJ/mol.

### Ler o sinal e o sentido da troca

Antes de calcular, decida quem ganha e quem perde energia. Se a solução do calorímetro esquenta, o calor saiu da reação e entrou na solução: a reação é exotérmica. Se esfria, a reação tirou calor da solução e é endotérmica. Em termos de sinais:

    q(reação) = −[q(solução) + q(calorímetro)]

Quando o enunciado informa a capacidade calorífica do calorímetro inteiro, o calor é C·ΔT, sem multiplicar pela massa. Quando dá o calor específico da solução, usa-se m·c·ΔT, com a massa da solução toda, soluto incluído.

> [!resolvido] Bomba calorimétrica
> **Enunciado:** a queima de 1,50 g de um composto (60 g/mol) numa bomba de capacidade calorífica 9,0 kJ/K eleva a temperatura de 24,0 °C para 27,5 °C. Qual a energia liberada por mol?
>
> **Raciocínio:** calor absorvido pelo aparelho: 9,0 × 3,5 = 31,5 kJ. n = 1,50 / 60 = 0,025 mol. Por mol: 31,5 / 0,025.
>
> **Resposta:** ΔU ≈ −1.260 kJ/mol (volume constante).

## Entalpia

Grande parte das reações ocorre à pressão constante, em frascos abertos. Define-se a **entalpia**:

    H = U + P·V

À pressão constante, e com trabalho apenas de expansão, a variação de entalpia é o próprio calor trocado: **ΔH = q_p**. Mede-se sempre a variação:

    ΔH = H(produtos) − H(reagentes)

### Processos exotérmicos e endotérmicos

No processo **exotérmico**, o sistema libera calor, a vizinhança aquece e **ΔH < 0**. São exemplos as combustões, a neutralização e a condensação. No **endotérmico**, o sistema absorve calor, a vizinhança esfria e **ΔH > 0**, como na fusão, na vaporização e na decomposição térmica do calcário.

Nos diagramas abaixo, a altura representa a entalpia.

```svg Diagramas de entalpia para reações exotérmica e endotérmica
<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg">
<line x1="40" y1="210" x2="270" y2="210" stroke="#0e1b2e" stroke-width="2"/>
<line x1="40" y1="210" x2="40" y2="20" stroke="#0e1b2e" stroke-width="2"/>
<line x1="60" y1="60" x2="130" y2="60" stroke="#2563eb" stroke-width="4"/>
<line x1="180" y1="170" x2="250" y2="170" stroke="#059669" stroke-width="4"/>
<line x1="155" y1="60" x2="155" y2="170" stroke="#d4301f" stroke-width="2" stroke-dasharray="5 4"/>
<path d="M149 158 L155 170 L161 158 Z" fill="#d4301f"/>
<text x="60" y="50" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">reagentes</text>
<text x="185" y="190" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">produtos</text>
<text x="165" y="115" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#d4301f">ΔH &lt; 0</text>
<text x="90" y="232" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">exotérmica</text>
<line x1="340" y1="210" x2="570" y2="210" stroke="#0e1b2e" stroke-width="2"/>
<line x1="340" y1="210" x2="340" y2="20" stroke="#0e1b2e" stroke-width="2"/>
<line x1="360" y1="170" x2="430" y2="170" stroke="#2563eb" stroke-width="4"/>
<line x1="480" y1="60" x2="550" y2="60" stroke="#059669" stroke-width="4"/>
<line x1="455" y1="170" x2="455" y2="60" stroke="#d4301f" stroke-width="2" stroke-dasharray="5 4"/>
<path d="M449 72 L455 60 L461 72 Z" fill="#d4301f"/>
<text x="360" y="190" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">reagentes</text>
<text x="485" y="50" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">produtos</text>
<text x="465" y="115" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#d4301f">ΔH &gt; 0</text>
<text x="390" y="232" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">endotérmica</text>
</svg>
```

Precisar de uma faísca não torna uma reação endotérmica. A faísca apenas fornece a energia de ativação, a barreira inicial que os reagentes precisam vencer. O sinal de ΔH depende só da diferença entre produtos e reagentes. O carvão, por exemplo, precisa ser aceso e depois queima sozinho, liberando muito mais energia do que a usada para acendê-lo.

### Equações termoquímicas

A **equação termoquímica** informa o balanço de átomos, o estado físico de cada substância e o ΔH correspondente:

    H₂(g) + ½ O₂(g) → H₂O(l)    ΔH = −286 kJ

Três regras permitem manipulá-la:

1. o ΔH se refere às quantidades escritas: ao **multiplicar** a equação, multiplica-se o ΔH;
2. ao **inverter** a equação, troca-se o sinal do ΔH;
3. o **estado físico** importa: formar vapor d'água libera cerca de 242 kJ, menos que formar líquido.

Assim, a decomposição de 2 mol de água líquida em hidrogênio e oxigênio exige +572 kJ. Os coeficientes fracionários são permitidos, porque representam mols.

> [!resolvido] Energia por massa
> **Enunciado:** a combustão do metano libera 890 kJ por mol. Quanto calor se obtém da queima completa de 80 g do gás (16 g/mol)?
>
> **Raciocínio:** n = 80 / 16 = 5,0 mol. q = 5,0 × 890 = 4.450 kJ.
>
> **Resposta:** 4.450 kJ liberados (ΔH = −4.450 kJ).

## Entalpia nas mudanças de estado

Mudar de estado também envolve energia. Na **fusão** (sólido para líquido), na **vaporização** (líquido para gás) e na **sublimação** (sólido para gás), o sistema absorve calor. Os processos inversos, solidificação, condensação e ressublimação, liberam a mesma quantidade, com sinal oposto.

Como a entalpia é função de estado:

    ΔH(sublimação) = ΔH(fusão) + ΔH(vaporização)

na mesma temperatura. Durante a mudança de estado de uma **substância pura**, a temperatura fica constante, porque a energia é usada para vencer atrações entre partículas. O calor por unidade de massa é o **calor latente** (L), e q = m · L. Para a água, a fusão pede cerca de 334 J/g e a vaporização, a 100 °C, cerca de 2.260 J/g.

O gráfico mostra o aquecimento de uma substância pura.

```grafico Curva de aquecimento de uma substância pura com dois patamares
{"tipo": "linhas", "titulo": "Temperatura em função do calor fornecido (esquemático)", "eixoX": "calor fornecido", "eixoY": "temperatura (°C)", "series": [{"rotulo": "aquecimento", "x": [0, 1, 3, 5, 9, 10], "y": [-20, 0, 0, 100, 100, 120]}]}
```

Para ler a curva, identifique cada trecho. A primeira rampa aquece o sólido. O primeiro patamar é a fusão, com sólido e líquido juntos. A segunda rampa aquece o líquido, e o segundo patamar é a ebulição, com líquido e vapor. A última rampa aquece o gás. O comprimento de um patamar no eixo do calor é proporcional a m·L: quanto maior a massa ou o calor latente, mais longo ele fica. Percorrida no sentido inverso, a curva de resfriamento mostra condensação e solidificação nas mesmas temperaturas.

O calor latente alto da água explica por que o suor refresca a pele ao evaporar e por que o vapor a 100 °C queima mais que a água líquida na mesma temperatura: ao condensar sobre a pele, o vapor ainda entrega cerca de 2.260 J por grama.

Misturas comuns não têm patamares. A **mistura eutética** tem temperatura constante só na fusão, e a **azeotrópica**, só na ebulição. Quanto mais íngreme a rampa, menor a capacidade calorífica daquele estado.

> [!resolvido] Do gelo à água morna
> **Enunciado:** que calor transforma 50 g de gelo a −10 °C em água líquida a 40 °C? (c do gelo = 2,09; c da água = 4,18 J/(g·°C); L de fusão = 334 J/g)
>
> **Raciocínio:** aquecer o gelo: 50 · 2,09 · 10 = 1.045 J. Fundir: 50 · 334 = 16.700 J. Aquecer a água: 50 · 4,18 · 40 = 8.360 J.
>
> **Resposta:** cerca de 26,1 kJ.

## Entalpia padrão e calores de reação

Para comparar valores, usa-se o **estado padrão**: pressão de 1 bar (cerca de 1 atm), substâncias na forma mais estável e soluções 1 mol/L, em geral a 25 °C. Indica-se ΔH°. A temperatura de referência não faz parte da definição e deve ser informada.

### Entalpia como altura num gráfico

Num diagrama de entalpia, cada patamar representa um conjunto de substâncias com os seus estados físicos. A diferença de altura entre dois patamares é o ΔH da passagem entre eles, e não depende do caminho. Seta para baixo indica liberação de calor, e seta para cima, absorção. Para o mesmo combustível, o patamar com água gasosa fica acima do patamar com água líquida, porque falta devolver o calor de condensação.

Um valor de ΔH sem equação, estado físico ou quantidade de matéria é incompleto. A expressão "libera 890 kJ" só faz sentido quando se informa que se trata da queima de 1 mol de metano com formação de água líquida.

### Entalpia de formação

A **entalpia padrão de formação** (ΔH°f) é a variação de entalpia ao formar **1 mol** de uma substância a partir das **substâncias simples** na forma mais estável:

    C(grafite) + 2 H₂(g) → CH₄(g)    ΔH°f = −74,8 kJ/mol

Por convenção, a ΔH°f de uma substância simples no estado mais estável é **zero**: O₂(g), H₂(g), N₂(g), C(grafite), Na(s), Fe(s). O **ozônio** e o **diamante** são substâncias simples menos estáveis e têm ΔH°f diferente de zero. Água e CO₂ são substâncias compostas.

A **decomposição** de um composto em suas substâncias simples é o inverso da formação, e seu ΔH tem o mesmo valor com sinal contrário. Se a formação do metano libera 74,8 kJ, decompor 1 mol exige 74,8 kJ.

Cuidado com o coeficiente: a equação H₂ + Cl₂ → 2 HCl não representa a formação do HCl, porque produz 2 mol. A equação de formação é ½ H₂ + ½ Cl₂ → HCl, e o ΔH dela é a metade do da primeira.

### Cálculo pela formação

    ΔH° = Σ n·ΔH°f(produtos) − Σ n·ΔH°f(reagentes)

A tabela traz valores usados nesta seção, em kJ/mol.

| Substância | ΔH°f |
| --- | --- |
| CO₂(g) | −393,5 |
| CO(g) | −110,5 |
| H₂O(l) | −285,8 |
| H₂O(g) | −241,8 |
| C₃H₈(g) | −103,8 |

> [!resolvido] Combustão do propano
> **Enunciado:** calcule ΔH° de C₃H₈(g) + 5 O₂(g) → 3 CO₂(g) + 4 H₂O(l).
>
> **Raciocínio:** produtos: 3 × (−393,5) + 4 × (−285,8) = −2.323,7 kJ. Reagentes: −103,8 + 5 × 0 = −103,8 kJ. ΔH° = −2.323,7 − (−103,8).
>
> **Resposta:** ΔH° ≈ −2.220 kJ por mol de propano.

### Combustão

O **calor de combustão** é o ΔH da queima completa de **1 mol** de uma substância em oxigênio. É sempre negativo. Na combustão **completa** de um composto com C, H e O, formam-se CO₂ e H₂O. Com oxigênio insuficiente, a combustão é **incompleta**, forma monóxido de carbono ou fuligem e libera menos energia.

Para comparar combustíveis, divide-se a energia pela massa (o **poder calorífico**). A tabela usa valores aproximados, com água líquida nos produtos.

| Combustível | kJ/mol | Massa molar | kJ/g |
| --- | --- | --- | --- |
| Hidrogênio | 286 | 2 g/mol | 143 |
| Metano | 890 | 16 g/mol | 56 |
| Propano | 2.220 | 44 g/mol | 50 |
| Etanol | 1.367 | 46 g/mol | 30 |

O etanol rende menos por grama porque já contém oxigênio, ou seja, está parcialmente oxidado.

> [!resolvido] Etanol pelas formações
> **Enunciado:** calcule o ΔH° de C₂H₅OH(l) + 3 O₂(g) → 2 CO₂(g) + 3 H₂O(l), com ΔH°f do etanol igual a −277,7 kJ/mol.
>
> **Raciocínio:** produtos: 2 × (−393,5) + 3 × (−285,8) = −1.644,4 kJ. Reagentes: −277,7 kJ. ΔH° = −1.644,4 + 277,7.
>
> **Resposta:** ΔH° ≈ −1.367 kJ por mol de etanol.

Se o problema pedir o calor liberado por certa massa, converta a massa em mols e multiplique. A queima de 230 g de etanol corresponde a 5,0 mol e libera cerca de 6.830 kJ. Se o dado for o volume de um líquido, a densidade fornece a massa antes da conversão em mols. Para gases, o volume molar nas condições informadas faz o mesmo papel.

### Outras entalpias

- **Entalpia de reação**: nome geral para o ΔH de qualquer reação escrita.
- **Neutralização**: para ácido forte com base forte, em solução diluída, cerca de −57 kJ por mol de água formada, porque a reação é sempre H⁺ + OH⁻ → H₂O.
- **Dissolução**: pode ser exotérmica, como a do NaOH, ou endotérmica, como a do nitrato de amônio, usado em compressas frias.
- **Ligação**: energia para romper um mol de ligações no estado gasoso; é sempre positiva.

> [!resolvido] Calor de neutralização
> **Enunciado:** misturam-se 100 mL de HCl 1,0 mol/L e 100 mL de NaOH 1,0 mol/L, ambos a 25,0 °C. Admitindo 200 g de solução, c = 4,18 J/(g·°C) e ΔH = −57 kJ por mol de água, qual a temperatura final num calorímetro ideal?
>
> **Raciocínio:** formam-se 0,10 mol de água, que liberam 5,7 kJ. ΔT = 5.700 / (200 × 4,18) ≈ 6,8 °C.
>
> **Resposta:** cerca de 31,8 °C.

Com o dobro dos dois volumes, o calor liberado dobra, mas a massa aquecida também, e a variação de temperatura quase não muda. Já ao dobrar apenas a concentração das duas soluções, o calor dobra para a mesma massa, e ΔT praticamente dobra.

## Mapa da seção

O esquema liga as grandezas e as formas de calculá-las.

```mermaid Caminhos para obter o calor e a variação de entalpia
flowchart TD
  A[Troca de energia] --> B[Mesma fase: q = m c ΔT]
  A --> C[Mudança de fase: q = m L]
  A --> D[Reação]
  D --> E[Calorímetro]
  D --> F[Entalpias de formação]
  D --> G[Equação termoquímica proporcional]
```

### Para fixar

- Calor é energia em trânsito; temperatura mede agitação média.
- ΔU = q + w; o que o sistema recebe é positivo.
- Calor e trabalho não são funções de estado; energia interna e entalpia são.
- À pressão constante, ΔH é o calor trocado; exotérmico tem ΔH negativo.
- Inverter a equação troca o sinal; multiplicar a equação multiplica o ΔH.
- Substância simples na forma mais estável tem ΔH de formação zero.
- ΔH da reação é a soma das formações dos produtos menos a dos reagentes, com os coeficientes.
- Durante a mudança de estado de substância pura, a temperatura não varia.
