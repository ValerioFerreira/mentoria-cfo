---
tema: "quimica/reacoes-e-calculos"
titulo: "Reações e cálculos químicos"
disciplina: "quimica"
paginas: 1.65
secoes: ["quimica/balanceamento-redox", "quimica/rendimento-pureza-excesso", "quimica/massa-atomica-leis-ponderais", "quimica/gases-ideais", "quimica/balanceamento-tentativas", "quimica/mol-massa-molar-volume-molar", "quimica/estequiometria", "quimica/formula-molecular", "quimica/classificacao-reacoes"]
---
```mapa
Cálculos químicos
- Reações e balanceamento → 1, 2
  - só se mudam coeficientes !pegadinha
  - elétrons cedidos = recebidos !cai
- Massa e mol → 3
  - n = m/M; 22,4 L nas CNTP !decorar
  - Lavoisier e Proust
- Gases → 4
  - T em kelvin !pegadinha
  - PV = nRT; Dalton
- Estequiometria → 5, 6
  - coeficiente = proporção em mol !cai
  - pureza → limitante → rendimento !cai
- Fórmulas → 7
  - mínima × n = molecular
```

### Tipos de reação e balanceamento por tentativas !cai
**Síntese** (A + B → AB, um só produto); **decomposição** (AB → A + B, um só reagente; pirólise por calor, fotólise por luz, eletrólise por corrente); **simples troca** (A + BC → AC + B, só se A for mais reativo que B: Cu, Ag e Au não deslocam o H dos ácidos); **dupla troca** (AB + CD → AD + CB, ocorre se formar precipitado, gás ou eletrólito fraco (substância que quase não se ioniza, como a água ou um ácido fraco); cloretos são solúveis, exceto os de Ag⁺, Pb²⁺ e Hg₂²⁺). Simples troca é sempre oxirredução; dupla troca não. **Balancear** é igualar os átomos de cada elemento mudando só os **coeficientes**; o índice faz parte da fórmula e nunca muda, e o índice fora do parêntese multiplica tudo dentro. Ordem: metal, ametal, C, H, O. O₂ ímpar: use fração e multiplique tudo (C₂H₆ + 7/2 O₂ → 2 CO₂ + 3 H₂O, vezes 2). Em equação iônica, igualam-se átomos e cargas. Use os menores inteiros.

### Balanceamento de oxirredução !wide
**Oxidação** = perda de elétrons, Nox (número de oxidação) **sobe**; **redução** = ganho, Nox **desce**; o **agente redutor** se oxida e o **oxidante** se reduz. Método: (1) ache quem oxida e quem reduz; (2) Δ = variação do Nox × número de átomos daquele elemento na fórmula; (3) **cruze** os Δ: o Δ de um vira coeficiente do outro, igualando elétrons cedidos e recebidos; (4) termine por tentativas. Calcule o Δ onde cada Nox está numa substância própria e acerte o resto por tentativas. Ex.: Cu + HNO₃ → Cu(NO₃)₂ + NO + H₂O. Cu 0 → +2 (Δ = 2); N +5 → +2 (Δ = 3). Cruzando: 3 Cu e 2 NO (o Δ do N vai no NO, onde está só o N que reduziu; o N que segue +5 no Cu(NO₃)₂ entra por tentativas); nitrogênio total 3·2 + 2 = 8 HNO₃; 8 H → 4 H₂O: `3 Cu + 8 HNO₃ → 3 Cu(NO₃)₂ + 2 NO + 4 H₂O` (24 O de cada lado). **Semirreações**: em meio ácido complete o O com H₂O e o H com H⁺; em meio básico, neutralize cada H⁺ com OH⁻, formando água.

### Massa, mol e leis ponderais !cai !wide
| Fórmula | Variáveis e exemplo |
|---|---|
| `n = m/M` | n mols; m massa (g); M massa molar (g/mol, mesmo número da massa em u, soma das massas atômicas da fórmula, inclusive a água de hidratação). 9 g de H₂O (M = 18) = 0,5 mol |
| `N = n·Nₐ` | N partículas; Nₐ = 6,02·10²³ por mol. 0,5 mol de H₂O = 3,01·10²³ moléculas e 1 mol de átomos de H (multiplique pelo índice) |
| `V = n·Vₘ` | Vₘ volume molar de gás: 22,4 L a 0 °C e 1 atm (CNTP), qualquer gás. 2 mol de CO₂ = 44,8 L |
| `d = m/V`; gás: `d = M/Vₘ` | densidade (1 g/mL = 1000 kg/m³); gás com M acima de 29 g/mol é mais denso que o ar |

**u** (unidade de massa atômica) = 1/12 da massa do carbono-12. **Massa atômica** do elemento = média ponderada dos isótopos (não é o número de massa, que conta prótons e nêutrons). **Lavoisier**: em sistema fechado a massa total se conserva. **Proust**: cada composto tem proporção fixa em massa (água: 1 g de H para 8 g de O; dobrar um reagente dobra os outros). **Proporções múltiplas** (Dalton): CO e CO₂ ligam a mesma massa de C a O na razão 1 : 2.

### Gases ideais
Temperatura **sempre em kelvin** (K = °C + 273). **Avogadro**: volumes iguais, na mesma pressão e temperatura, têm o mesmo número de moléculas. Massa fixa: `P₁V₁/T₁ = P₂V₂/T₂`. T constante, **Boyle**: `P·V` constante; P constante, **Charles**: V proporcional a T; V constante, **Gay-Lussac**: P proporcional a T. Pede mol ou massa, **Clapeyron**: `P·V = n·R·T` (P em atm, V em L, R = 0,082 atm·L/mol·K, T em K). Ex.: 2 mol a 300 K em 24,6 L → P = 2·0,082·300/24,6 = 2 atm. **Dalton** (mistura): pressão total = soma das parciais; `Pᵢ = xᵢ·P` (xᵢ fração molar = mols do gás ÷ mols totais). 1 mol de O₂ + 4 mol de N₂ a 5 atm: P(O₂) = 0,2·5 = 1 atm.

### Estequiometria
Todo cálculo parte da equação **balanceada**. Os coeficientes dão a proporção em **mol** (não em massa) e, entre gases nas mesmas condições, também em volume. Monte a regra de três com a mesma substância e unidade em cada coluna; líquido entra pela densidade, não por 22,4 L. Em reações sucessivas, some as equações cancelando o intermediário. Ex.: `N₂ + 3 H₂ → 2 NH₃`: 6 g de H₂ = 3 mol → 2 mol de NH₃ = 34 g. Sem aviso contrário, reagentes puros e rendimento de 100%.

### Pureza, limitante e rendimento
Ordem: **pureza → mols → limitante → teórico → rendimento**. Massa pura = amostra × teor; só ela entra na conta. **Limitante** = menor razão mols ÷ coeficiente; o outro sobra (excesso = fornecido − consumido). **Rendimento** = obtido ÷ teórico × 100; etapas sucessivas multiplicam os rendimentos; para uma meta com perdas, divida a meta pelo rendimento. Ex.: 250 g de calcário com 80% de CaCO₃ (M = 100): 200 g = 2 mol; `CaCO₃ → CaO + CO₂` dá 2 mol de CO₂ = 88 g; com 90% de rendimento, 79,2 g. Limitante: `2 H₂ + O₂ → 2 H₂O` com 4 mol de H₂ e 3 de O₂: 4/2 = 2 < 3/1 = 3, o H₂ limita, formam-se 4 mol de água e sobra 1 mol de O₂.

### Fórmulas percentual, mínima e molecular !wide
**Composição centesimal** = massa de cada elemento ÷ massa molar × 100. **Fórmula mínima** = menor proporção inteira: % (ou massa) → mols (÷ massa atômica) → divida pelo menor → arredonde (1,5 pede ×2; 1,33 pede ×3). **Fórmula molecular** = mínima × n, com `n = M ÷ M(mínima)`. Ex.: 40% C, 6,67% H, 53,3% O, M = 180 g/mol: C 40/12 = 3,33; H 6,67/1 = 6,67; O 53,3/16 = 3,33 → CH₂O (30 g/mol); n = 180/30 = 6 → C₆H₁₂O₆. Na combustão de amostra com C, H e O, o O sai por diferença de massas. Compostos diferentes podem ter a mesma fórmula molecular (isômeros); a estrutura de Lewis os distingue: cada par compartilhado é uma ligação, e os pares não usados são pares livres.

### Não confunda
- **Índice × coeficiente**: o índice (subscrito) define a substância e não se altera; o coeficiente (na frente) é o que se ajusta.
- **Número de massa × massa atômica**: o número de massa é inteiro (prótons + nêutrons de um isótopo); a massa atômica é a média ponderada dos isótopos.
- **Proporção em mol × em massa**: 2 H₂ + O₂ é 2 : 1 em mol, mas 4 g : 32 g em massa.
- **Limitante × excesso**: o limitante acaba e define o produto; o excesso sobra.
- **Fórmula mínima × molecular**: a mínima é a menor proporção (CH₂O); a molecular é o número real de átomos (C₆H₁₂O₆).
