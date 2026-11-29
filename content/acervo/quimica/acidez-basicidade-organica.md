---
id: "quimica/acidez-basicidade-organica"
titulo: "Acidez e basicidade dos compostos orgânicos"
objetivo: "Comparar a força de ácidos e bases orgânicos a partir da estrutura e reconhecer nucleófilos e eletrófilos."
materias: ["quimica"]
base: [{"aula": "quimica/a20", "paginas": "12-37"}]
edital: ["geral:3.4"]
prerequisitos: ["quimica/funcoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["UFSC, Química para Ciências Biológicas (material de curso, PDF), resumo das propriedades de funções orgânicas — https://uab.ufsc.br/biologia/files/2020/08/Qu%C3%ADmica-para-Ci%C3%AAncias-Biol%C3%B3gicas.pdf — consultado em 2026-11-25"]
notas: "Valores de pKa e pKb são os usuais de livros didáticos, arredondados, e NÃO foram reconferidos em fonte aberta nesta rodada (créditos de busca esgotados); o revisor deve conferi-los. Erros da fonte: escreve F2, Cl2, Br2 e I2 onde se trata dos ânions haleto; classifica o carbono sp como básico sem critério; corta ácidos fortes e fracos por faixas de pKa arbitrárias."
---

O vinagre azeda o paladar, o amoníaco irrita o nariz e a anilina é uma base muito mais fraca do que parece. Por trás dessas diferenças está a capacidade de uma molécula orgânica de **doar ou receber prótons**. Compreender o efeito da estrutura permite ordenar ácidos e bases sem decorar tabelas, habilidade muito cobrada em provas.

> [!objetivos]
> - Aplicar as teorias de Arrhenius, Brønsted-Lowry e Lewis a compostos orgânicos.
> - Usar Ka, pKa e pKb para comparar forças e calcular pH.
> - Explicar a acidez pela estabilidade da base conjugada.
> - Ordenar a basicidade de aminas, amidas e compostos aromáticos.
> - Distinguir nucleófilos de eletrófilos.

## Três teorias ácido-base

### Arrhenius

Para Arrhenius, **ácido** é a substância que, em água, produz **H⁺** como cátion (na prática, o íon hidrônio, H₃O⁺), e **base** é a que libera **OH⁻**. Nos ácidos, moléculas covalentes sofrem **ionização**; nas bases iônicas, como NaOH, os íons já existem e sofrem **dissociação**. A teoria depende da água e não explica por que a amônia é básica sem ter OH.

### Brønsted-Lowry

**Ácido** é o **doador de próton** (H⁺), e **base** é o **receptor**. Toda reação ácido-base é uma transferência de próton que forma um novo par: o ácido vira **base conjugada**, e a base vira **ácido conjugado**.

    CH₃COOH + H₂O → CH₃COO⁻ + H₃O⁺ (reversível)

Aqui o ácido acético e o acetato formam um par conjugado, assim como o hidrônio e a água. A água atua como **base**. Já em NH₃ + H₂O → NH₄⁺ + OH⁻, ela atua como **ácido**. Substâncias que se comportam dos dois modos são **anfóteras** ou anfipróticas. A glicina, H₂N−CH₂−COOH, é outro caso: a carboxila doa próton e o grupo amino recebe. Até um ácido pode agir como base diante de um ácido mais forte: o ácido nítrico recebe próton na presença de ácido sulfúrico.

> [!resolvido] Identificando pares conjugados
> **Enunciado:** em CH₃NH₂ + HCl → CH₃NH₃⁺ + Cl⁻, indique ácido, base e conjugados.
>
> **Raciocínio:** o HCl doa próton (ácido) e a metilamina recebe (base). O Cl⁻ é a base conjugada do HCl; o CH₃NH₃⁺, o ácido conjugado da amina.
>
> **Resposta:** pares HCl/Cl⁻ e CH₃NH₃⁺/CH₃NH₂.

### Lewis

**Ácido de Lewis** aceita um **par de elétrons** (tem orbital vazio ou centro deficiente), e **base de Lewis** doa um par. A ideia é mais ampla e inclui reações sem H⁺, como entre trifluoreto de boro e amônia:

    BF₃ + :NH₃ → F₃B−NH₃

O boro tem um orbital vazio e é o ácido; o nitrogênio, com par livre, é a base. Íons metálicos, AlCl₃, FeBr₃ e o H⁺ são ácidos de Lewis; NH₃, H₂O, aminas, éteres e OH⁻ são bases.

A tabela compara as teorias.

| Teoria | Ácido | Base |
| --- | --- | --- |
| Arrhenius | Libera H⁺ em água | Libera OH⁻ em água |
| Brønsted-Lowry | Doa H⁺ | Recebe H⁺ |
| Lewis | Recebe par de elétrons | Doa par de elétrons |

> [!pegadinha] Mais ampla não é igual
> Toda base de Brønsted tem um par de elétrons para doar, mas o BF₃ é ácido de Lewis sem ser de Brønsted. Um item que diga que ácido de Lewis precisa ter H está errado.

### Como reconhecer o papel de cada espécie

Para descobrir quem é quem em uma reação, acompanhe o hidrogênio e os pares de elétrons. Se um H⁺ mudou de molécula, a análise de Brønsted resolve: quem perdeu é ácido, quem ganhou é base. Se não há transferência de próton, mas surge uma ligação nova formada por um par que pertencia a uma só das espécies, a análise é de Lewis. A ligação criada assim chama-se **coordenada**, ou dativa.

Considere três situações de laboratório. Quando a água protona a amônia, a água doa o próton e é o ácido. Quando um íon Al³⁺ se cerca de moléculas de água, o metal recebe pares dos oxigênios: é ácido de Lewis, e a água é base. Quando o etóxido, CH₃CH₂O⁻, retira um próton do ácido acético, o etóxido é a base e forma etanol, enquanto o acetato é a base conjugada do ácido.

> [!resolvido] Quem é ácido de Lewis
> **Enunciado:** na reação entre o cloreto de alumínio e o éter etoxietano, quem recebe o par?
>
> **Raciocínio:** o alumínio do AlCl₃ tem apenas seis elétrons de valência e um orbital vazio; o oxigênio do éter tem pares livres.
>
> **Resposta:** o AlCl₃ é o ácido, e o éter é a base.

## Medindo a força

### Ka e pKa

Um ácido fraco HA ioniza parcialmente em água, num equilíbrio descrito pela **constante de acidez**:

    Ka = [H⁺]·[A⁻] / [HA]
    pKa = −log Ka

Quanto **maior o Ka**, **menor o pKa** e **mais forte** o ácido. Cada unidade de pKa vale um fator de dez. Ácidos fortes, como HCl, HBr, HI e H₂SO₄ (primeira ionização), ionizam quase por completo e têm pKa negativo; o HF, ao contrário, é fraco. Ácidos orgânicos, em geral, são fracos.

A reação ácido-base favorece o lado do **ácido mais fraco** (e da base mais fraca). Por isso um ácido de pKa menor desloca um próton para a base conjugada de um ácido de pKa maior.

| Composto | pKa aproximado |
| --- | --- |
| ácido tricloroacético | 0,7 |
| ácido fórmico | 3,8 |
| ácido benzoico | 4,2 |
| ácido acético | 4,8 |
| ácido carbônico (1ª) | 6,4 |
| fenol | 10 |
| água | cerca de 15,7 |
| etanol | 16 |
| etino | 25 |
| amônia | 38 |
| etano | cerca de 50 |

Os valores são de referência e variam um pouco conforme a fonte e a temperatura. A ordem é o que importa.

### Grau de ionização e direção do equilíbrio

O **grau de ionização** α é a fração das moléculas que se ioniza. Para ácidos fracos, vale aproximadamente Ka = C·α², e diluir a solução aumenta α sem mudar Ka. Para prever o sentido de uma reação, compare os pKa dos dois ácidos, o do reagente e o do produto. O equilíbrio se desloca para o lado do ácido de **maior pKa**, e a razão entre as constantes é 10 elevado à diferença dos pKa.

> [!resolvido] Para que lado vai a reação
> **Enunciado:** o fenol (pKa 10) reage com bicarbonato, formando ácido carbônico (pKa 6,4)?
>
> **Raciocínio:** o produto ácido seria mais forte que o fenol, então o equilíbrio fica do lado dos reagentes. A razão é da ordem de 10⁻⁴.
>
> **Resposta:** não de modo apreciável. Já o ácido acético (pKa 4,8) reage e libera CO₂.

Essa diferença permite separar misturas por extração: um ácido carboxílico passa para a fase aquosa com bicarbonato, o fenol só passa com NaOH, e um composto neutro permanece no solvente orgânico.

### Predominância conforme o pH

Quando o pH da solução é igual ao pKa, há metade de HA e metade de A⁻. Com pH acima do pKa, predomina a forma **desprotonada**; abaixo, a **protonada**. No estômago, de pH muito baixo, um ácido como o acetilsalicílico (pKa próximo de 3,5) permanece em grande parte neutro e atravessa membranas com mais facilidade. Uma amina, nesse meio, fica protonada, como cátion.

### Bases: Kb e pKb

Para uma base fraca B, B + H₂O → BH⁺ + OH⁻, vale Kb = [BH⁺]·[OH⁻] / [B]. Quanto **menor o pKb**, **mais forte** a base. Para um par conjugado a 25 °C: Ka × Kb = 10⁻¹⁴, ou **pKa + pKb = 14**. Logo, quanto mais forte um ácido, mais fraca sua base conjugada.

> [!resolvido] pH de um ácido fraco
> **Enunciado:** calcule o pH de uma solução 0,10 mol/L de um ácido com Ka = 1,0 × 10⁻⁵.
>
> **Raciocínio:** [H⁺]² = Ka × C = 10⁻⁵ × 10⁻¹ = 10⁻⁶, logo [H⁺] = 10⁻³ mol/L (a ionização é pequena).
>
> **Resposta:** pH = 3.

> [!resolvido] pH de uma base fraca
> **Enunciado:** uma amina 0,010 mol/L tem Kb = 1,0 × 10⁻⁶. Qual é o pH?
>
> **Raciocínio:** [OH⁻]² = 10⁻⁶ × 10⁻² = 10⁻⁸, [OH⁻] = 10⁻⁴, pOH = 4.
>
> **Resposta:** pH = 14 − 4 = 10.

> [!resolvido] Do Kb ao ácido conjugado
> **Enunciado:** o íon acetato tem Kb ≈ 5,8 × 10⁻¹⁰ e o fenóxido, Kb ≈ 7,7 × 10⁻⁵. Qual é o ácido mais forte: acético ou fenol?
>
> **Raciocínio:** base conjugada mais fraca indica ácido mais forte. Ka = Kw / Kb: o ácido acético fica com cerca de 1,7 × 10⁻⁵, e o fenol, 1,3 × 10⁻¹⁰.
>
> **Resposta:** o ácido acético.

## Por que um composto é mais ácido

A regra mais útil: **quanto mais estável a base conjugada, mais forte o ácido**. A estabilidade vem de espalhar ou acomodar bem a carga negativa. Os fatores principais seguem.

```mermaid O que estabiliza a base conjugada
flowchart TD
  E[Base conjugada estável] --> A[Átomo maior ou mais eletronegativo]
  E --> R[Ressonância]
  E --> I[Efeito indutivo retirador]
  E --> H[Orbital com mais caráter s]
```

### Tamanho do átomo e força da ligação

Descendo um **grupo** da tabela periódica, o átomo ligado ao H cresce, a ligação fica mais longa e fraca e a carga negativa se distribui em volume maior. Assim, HF < HCl < HBr < HI em acidez. Pela mesma razão, um tiol (R−SH) é mais ácido que o álcool correspondente.

### Eletronegatividade

Num mesmo **período**, a eletronegatividade decide: a carga negativa fica melhor no átomo mais eletronegativo. A acidez segue C−H < N−H < O−H < F−H. Por isso o metano é muito menos ácido que a amônia, e ela, que a água.

### Ressonância

Se a carga se **desloca** por vários átomos, a base conjugada é estabilizada. No **acetato**, a carga se divide igualmente entre dois oxigênios, em duas estruturas equivalentes; no **etóxido**, fica em um só. Por isso o ácido acético (pKa 4,8) é muito mais forte que o etanol (pKa 16).

No **fenóxido**, a carga se espalha do oxigênio para o anel, mas as estruturas com carga no carbono contribuem menos que as do acetato. Assim, a ordem de acidez é **etanol < fenol < ácido acético**.

```molecula Etanol, fenol e ácido acético
[{"smiles": "CCO", "rotulo": "etanol, pKa 16"}, {"smiles": "Oc1ccccc1", "rotulo": "fenol, pKa 10"}, {"smiles": "CC(=O)O", "rotulo": "ácido acético, pKa 4,8"}]
```

> [!pegadinha] Fenol não reage como álcool
> O fenol reage com solução de NaOH e forma fenóxido de sódio; o etanol praticamente não. Já o fenol comum não libera CO₂ com bicarbonato de sódio, que ácidos carboxílicos liberam.

### Efeito indutivo

O **efeito indutivo** é a transmissão de atração ou repulsão de elétrons pelas ligações σ. Grupos **retiradores** (−I), como F, Cl, Br, NO₂ e CN, espalham a carga do ânion e **aumentam** a acidez. Grupos **doadores** (+I), como alquilas, concentram carga e **diminuem** a acidez. O efeito:

- cresce com a **eletronegatividade** do substituinte: FCH₂COOH > ClCH₂COOH > BrCH₂COOH > CH₃COOH;
- cresce com o **número** de grupos: Cl₃CCOOH (0,7) > Cl₂CHCOOH (cerca de 1,3) > ClCH₂COOH (2,9) > CH₃COOH (4,8);
- **diminui com a distância**: o ácido 2-clorobutanoico é mais forte que o 3-cloro, e este, que o 4-cloro;
- explica por que o ácido fórmico é mais forte que o acético: o metil doa elétrons.

O gráfico mostra o efeito da quantidade de cloros.

```grafico Mais cloros, menor pKa
{"tipo": "barras", "titulo": "pKa dos ácidos cloroacéticos (aproximados)", "eixoY": "pKa", "categorias": ["acético", "cloroacético", "dicloroacético", "tricloroacético"], "series": [{"rotulo": "pKa", "valores": [4.8, 2.9, 1.3, 0.7]}]}
```

> [!resolvido] Ordenando ácidos halogenados
> **Enunciado:** ordene por acidez crescente: ácido 3-clorobutanoico, butanoico, 2-clorobutanoico e 4-clorobutanoico.
>
> **Raciocínio:** sem cloro, o butanoico é o mais fraco. Entre os clorados, quanto mais perto da carboxila, maior o efeito.
>
> **Resposta:** butanoico < 4-cloro < 3-cloro < 2-cloro.

### Hibridização

Quanto maior o **caráter s** do orbital que guarda o par da base conjugada, mais perto do núcleo ele fica e mais estável é o ânion. Assim, **etino (sp) é mais ácido que eteno (sp²), que é mais ácido que etano (sp³)**. Por isso alcinos terminais reagem com bases muito fortes, como o amideto de sódio.

### Solvatação

Moléculas do solvente se arrumam em volta do íon e o estabilizam por interações íon-dipolo. Grupos volumosos dificultam essa **solvatação** e reduzem um pouco a acidez. O efeito é menor que os anteriores, mas explica, por exemplo, por que o álcool terc-butílico é menos ácido que o metanol em água.

### Substituintes no anel aromático

Em fenóis e ácidos benzoicos, o substituinte pode agir por indução e por **ressonância**. Grupos **retiradores**, como nitro, carbonila e ciano, aumentam a acidez, sobretudo em posições orto e para, onde a ressonância alcança o oxigênio. Grupos **doadores**, como metil, −OCH₃ e −NH₂, reduzem. Halogênios doam pares por ressonância, mas retiram por indução, e o saldo é uma retirada fraca. O 4-nitrofenol (pKa cerca de 7) é muito mais ácido que o fenol, e o 4-metilfenol, um pouco menos ácido.

A tabela compara fenóis com um substituinte na posição para.

| Fenol | pKa aproximado | Efeito dominante |
| --- | --- | --- |
| 4-nitrofenol | 7,2 | Retirada por ressonância e indução |
| 4-clorofenol | 9,4 | Retirada fraca por indução |
| fenol | 10,0 | Referência |
| 4-metilfenol | 10,3 | Doação por alquila |

Com **vários** grupos retiradores, o efeito se acumula: o 2,4,6-trinitrofenol, o ácido pícrico, é um fenol de acidez comparável à de ácidos carboxílicos e até maior, apesar de não ter carboxila. A posição também conta. Um grupo nitro em meta atua principalmente por indução, porque a carga do fenóxido não chega por ressonância a essa posição; por isso o efeito é menor que em orto ou para.

### Roteiro para ordenar ácidos

Quando o enunciado dá um grupo de compostos, siga esta sequência. Primeiro, separe por função: ácido carboxílico, fenol, água, álcool, alcino terminal e amina, nessa ordem decrescente de acidez usual. Segundo, dentro da mesma função, compare substituintes: quantos grupos retiradores, qual a sua eletronegatividade e a que distância estão. Terceiro, se o átomo ligado ao hidrogênio for diferente, use período (eletronegatividade) ou grupo (tamanho). Por fim, confira se há ressonância adicional na base conjugada.

> [!resolvido] Ordem com várias funções
> **Enunciado:** coloque em ordem decrescente de acidez: etanol, ácido cloroacético, fenol, água e ácido acético.
>
> **Raciocínio:** os ácidos carboxílicos lideram, e o clorado vem antes pelo efeito indutivo. O fenol vem a seguir pela ressonância. Água (15,7) é um pouco mais ácida que o etanol (16), pois o etila doa densidade eletrônica.
>
> **Resposta:** cloroacético > acético > fenol > água > etanol.

Um item pode pedir a ordem das **bases conjugadas**. Basta inverter a lista: o ânion do ácido mais forte é a base mais fraca.

## Bases orgânicas

As principais bases orgânicas são **nitrogenadas**: o par não ligante do N aceita um próton. A força depende de quanto esse par está **disponível**.

### Aminas alifáticas

Grupos alquila doam densidade eletrônica ao N e estabilizam o cátion formado, e por isso as aminas são **mais básicas que a amônia**. Em água, o efeito de solvatação e o impedimento **estérico** competem com a indução: a dimetilamina costuma ser mais básica que a metilamina, mas a trimetilamina é mais fraca que a dimetilamina, e a trietilamina, que a dietilamina. Não ordene só pelo número de grupos.

| Base | pKb aproximado |
| --- | --- |
| dietilamina | 3,0 |
| etilamina | 3,3 |
| metilamina | 3,4 |
| trimetilamina | 4,2 |
| amônia | 4,75 |
| anilina | 9,4 |

Grupos retiradores diminuem a basicidade: a 2,2,2-trifluoroetilamina é bem mais fraca que a etilamina.

### Aminas aromáticas, amidas e heterociclos

Na **anilina**, o par do nitrogênio se desloca para o anel por ressonância e fica menos disponível: é base muito mais fraca que a ciclo-hexilamina. Grupos **doadores** no anel (−CH₃, −OCH₃) aumentam um pouco a basicidade; **retiradores** (−NO₂, halogênios) diminuem.

Nas **amidas**, o par se desloca para a carbonila, e o composto é praticamente neutro em água. Nos **heterociclos**, a **piridina** é base fraca, pois o par do N fica fora do sistema aromático e pode aceitar H⁺. No **pirrol**, o par faz parte da nuvem aromática, e a basicidade é muito fraca.

A ordem geral de basicidade é: **amida < anilina < amônia < amina alifática**.

```molecula Quatro bases nitrogenadas em ordem crescente
[{"smiles": "CC(N)=O", "rotulo": "etanamida"}, {"smiles": "Nc1ccccc1", "rotulo": "anilina"}, {"smiles": "N", "rotulo": "amônia"}, {"smiles": "CCN", "rotulo": "etilamina"}]
```

### Como justificar uma ordem de bases

Para comparar bases nitrogenadas, faça três perguntas. O par do nitrogênio está **comprometido** com ressonância, como em amidas, anilinas e pirrol? Se sim, a base é fraca. Há grupos que **doam** elétrons, como alquilas? Eles aumentam a basicidade. Há grupos que **retiram**, como halogênios ou carbonilas próximos? Eles a diminuem. Só depois considere o tamanho dos grupos e o solvente, que explicam inversões entre aminas secundárias e terciárias. A hibridização também conta: um par em orbital sp, como na nitrila, fica muito preso ao núcleo, e a nitrila é base fraquíssima, ao contrário do N sp³ de uma amina.

> [!resolvido] Comparando quatro nitrogenados
> **Enunciado:** ordene por basicidade crescente: etanonitrila, etanamida, piridina e etilamina.
>
> **Raciocínio:** a nitrila tem o par em orbital sp, e a amida o compartilha com a carbonila: ambas são bases muitíssimo fracas, sendo a nitrila ainda mais fraca. A piridina tem N sp², e a etilamina, N sp³ com grupo doador.
>
> **Resposta:** etanonitrila < etanamida < piridina < etilamina.

### Sais

Aminas reagem com ácidos formando **sais de amônio**: CH₃NH₂ + HCl → CH₃NH₃⁺Cl⁻. Muitos fármacos são vendidos como cloridratos, mais solúveis em água. A solução desse sal é **ácida**, porque o cátion cede H⁺.

> [!atencao] Sais de bases fracas
> O cátion de uma base fraca é um ácido conjugado de força apreciável. Sal de base fraca com ácido forte dá solução ácida.

## Substratos como ácidos e bases

Nas reações orgânicas, o composto que se transforma é chamado **substrato**. Sob a ótica de Lewis:

- **alcenos e alcinos** são **bases**: os elétrons π ficam expostos e atacam ácidos como o H⁺ ou o Br₂;
- **aldeídos, cetonas, álcoois e éteres** são bases pelo par livre do oxigênio, que pode ser protonado;
- **haletos de alquila** têm o carbono parcialmente positivo e agem como **ácidos** (eletrófilos), pois o halogênio sai como haleto, um bom **grupo de saída**.

Um mesmo composto pode mudar de papel conforme o parceiro. O etanol, diante de um ácido forte, recebe um próton no oxigênio e age como base; diante do sódio metálico, doa o próton do OH, formando etóxido e gás hidrogênio, e age como ácido. O alceno, diante de HBr, usa o par π para capturar o próton, formando um carbocátion que depois recebe o brometo. Em quase todos os mecanismos, uma seta curva indica o **par de elétrons** que sai de uma base e chega a um centro ácido.

## Nucleófilos e eletrófilos

**Nucleófilo** é a espécie rica em elétrons que **doa um par** a um centro deficiente; é uma base de Lewis. Pode ser um ânion (OH⁻, CN⁻, I⁻), uma molécula neutra com par livre (NH₃, H₂O) ou um sistema π. **Eletrófilo** é a espécie pobre em elétrons que **aceita o par**: H⁺, AlCl₃, carbocátions e o carbono de uma carbonila.

    CH₃Br + OH⁻ → CH₃OH + Br⁻

Nesta substituição, o OH⁻ é o nucleófilo, o carbono ligado ao Br é o eletrófilo e o Br⁻ sai.

Na **carbonila**, o oxigênio puxa os elétrons: o carbono fica δ+ e é atacado por nucleófilos; o oxigênio, δ−, pode ser protonado.

A tabela organiza exemplos frequentes.

| Tipo | Exemplos | Por que |
| --- | --- | --- |
| Nucleófilo aniônico | OH⁻, CN⁻, I⁻, RO⁻ | Carga negativa e par livre |
| Nucleófilo neutro | NH₃, H₂O, aminas, álcoois | Par livre |
| Nucleófilo π | alcenos, alcinos, aromáticos | Elétrons π expostos |
| Eletrófilo carregado | H⁺, NO₂⁺, carbocátions | Deficiência de elétrons |
| Eletrófilo neutro | AlCl₃, BF₃, C da carbonila | Orbital vazio ou carga parcial |

### Basicidade não é nucleofilicidade

A **basicidade** é uma propriedade de **equilíbrio**, medida por uma constante de equilíbrio. A **nucleofilicidade** é **cinética**: a velocidade com que a espécie ataca um carbono. As tendências costumam coincidir quando o átomo atacante é o mesmo ou do mesmo período: o ânion é melhor nucleófilo que a molécula neutra (OH⁻ > H₂O), e um alcóxido, melhor que um carboxilato.

Ao descer um grupo em solventes com H ligado a O, a ordem se inverte: **I⁻ > Br⁻ > Cl⁻ > F⁻** em nucleofilicidade, embora o F⁻ seja o mais básico. Os ânions pequenos ficam fortemente solvatados e precisam livrar-se de parte das moléculas do solvente antes de atacar; além disso, os grandes têm elétrons mais polarizáveis.

> [!pegadinha] Base forte, nucleófilo nem sempre forte
> Um enunciado que iguale "mais básico" a "mais nucleofílico" em qualquer caso está errado. No mesmo grupo, em solvente prótico, o mais básico dos haletos é o pior nucleófilo.

## Mapa da seção

A tabela resume as tendências.

| Fator | Efeito na acidez |
| --- | --- |
| Átomo maior no grupo | Aumenta |
| Mais eletronegativo no período | Aumenta |
| Ressonância na base conjugada | Aumenta |
| Grupo −I perto | Aumenta |
| Grupo alquila (+I) | Diminui |
| Mais caráter s | Aumenta |

### Para fixar

- Brønsted: ácido doa próton; Lewis: ácido recebe par de elétrons.
- pKa menor indica ácido mais forte; pKb menor, base mais forte; pKa + pKb = 14 para o par conjugado.
- Ácido forte tem base conjugada fraca e estável.
- Acidez comum: álcool < fenol < ácido carboxílico.
- Grupos retiradores de elétrons aumentam a acidez, com efeito menor quanto mais distantes.
- Basicidade comum: amida < anilina < amônia < amina alifática.
- Nucleófilo doa par; eletrófilo aceita; nucleofilicidade é cinética e basicidade é de equilíbrio.
