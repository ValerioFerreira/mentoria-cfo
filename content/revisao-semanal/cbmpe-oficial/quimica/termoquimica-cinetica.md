---
tema: "quimica/termoquimica-cinetica"
titulo: "Termoquímica e cinética química"
disciplina: "quimica"
paginas: 1.15
secoes: ["quimica/termoquimica-entalpia", "quimica/velocidade-ordem-reacao", "quimica/energia-ativacao-fatores", "quimica/lei-de-hess-energia-ligacao"]
---
```mapa
Energia e velocidade
- Entalpia → 1
  - exotérmica: ΔH < 0 !cai
  - formação: produtos − reagentes !decorar
- Hess e ligações → 2
  - inverter troca o sinal !pegadinha
  - ligações: rompidas − formadas !pegadinha
- Velocidade → 3
  - ordem é experimental !pegadinha
  - 1ª ordem: meia-vida constante
- Ativação e fatores → 4
  - catalisador baixa Ea, não muda ΔH !cai
  - temperatura não muda Ea
```

### Calor e entalpia !wide
Calor é energia em trânsito; no calorímetro: `q = m·c·ΔT` sem mudança de fase (q calor em J, m massa em g, c calor específico em J/g·°C, água 4,18; ΔT em °C) e `q = m·L` na mudança de fase (L calor latente, J/g), com temperatura constante. Ex.: 100 g de água + 5 °C → q ≈ 2,1 kJ. Na química, `ΔU = q + w` (U energia interna; q e w positivos quando o sistema **recebe** calor e trabalho). Energia interna e entalpia são **funções de estado** (só dependem do início e do fim); calor e trabalho não. **Entalpia**: `H = U + P·V`; a pressão constante (processo isobárico), `ΔH` = calor trocado; a volume constante (isocórico), ΔU = calor trocado. **Exotérmica** libera calor, ΔH < 0 (combustão); **endotérmica** absorve, ΔH > 0. A equação termoquímica é proporcional: multiplicar a equação multiplica o ΔH; inverter troca o sinal. **Entalpia de formação** (ΔH°f): substância simples na forma mais estável (O₂, C grafite) tem ΔH°f = 0. `ΔH = ΣΔH°f(produtos) − ΣΔH°f(reagentes)`, com coeficientes. Ex.: CH₄ + 2 O₂ → CO₂ + 2 H₂O(l), ΔH°f = −75, −394 e −286 kJ/mol: ΔH = [−394 + 2(−286)] − (−75) = −891 kJ.

### Lei de Hess e energia de ligação
**Hess**: o ΔH não depende do caminho, é a soma dos ΔH das etapas. Ajuste as equações dadas (inverter troca o sinal; multiplicar multiplica o ΔH), some e cancele só substâncias iguais **no mesmo estado físico**. Ex.: C + O₂ → CO₂ (−394) e CO + ½ O₂ → CO₂ (−283); invertendo a 2ª e somando: C + ½ O₂ → CO, ΔH = −394 + 283 = −111 kJ. **Energia de ligação** (fase gasosa): romper absorve, formar libera; `ΔH ≈ Σ(rompidas) − Σ(formadas)`, valor aproximado (energias médias). Ex.: H₂ + Cl₂ → 2 HCl, com H–H 436, Cl–Cl 243, H–Cl 432 kJ/mol: 679 − 864 = −185 kJ.

### Velocidade e ordem de reação !cai
Velocidade = variação da concentração no tempo (reagente leva sinal negativo para dar valor positivo); a da reação é a de cada substância ÷ seu coeficiente: em N₂ + 3 H₂ → 2 NH₃, NH₃ a 0,4 mol/L·s → reação a 0,2. A instantânea é a inclinação da tangente à curva. **Lei**: `v = k·[A]^a·[B]^b` (k constante de velocidade; a e b ordens, achadas em **experimento**; só na **reação elementar**, a que ocorre numa só etapa, exatamente como escrita, igualam os coeficientes; **molecularidade** = número de partículas que colidem nessa etapa). Em `v = k[A]²`, dobrar [A] quadruplica v. k depende da temperatura, não das concentrações.

**Ordem 0**: reta em [A] × t, meia-vida `t½ = [A]₀/2k`, k em mol/L·s. **Ordem 1**: reta em ln[A] × t, `t½ = 0,693/k`, **constante**, k em 1/s. **Ordem 2**: reta em 1/[A] × t, `t½ = 1/(k·[A]₀)`, k em L/mol·s. Após n meias-vidas resta 1/2ⁿ: 80 g, 3 meias-vidas → 10 g.

### Energia de ativação e fatores
**Colisão eficaz**: choque com orientação adequada e energia mínima, a **energia de ativação** (Ea). O **complexo ativado** fica no topo da barreira; o **intermediário** é espécie real entre etapas. `ΔH = Ea(direta) − Ea(inversa)`: 50 e 80 kJ → ΔH = −30 kJ. Aceleram: maior **concentração** (ou pressão do gás: mais choques); maior **superfície** de contato (sólido em pó); maior **temperatura** (mais moléculas acima de Ea, sem mudar Ea); **catalisador** (outro caminho, com Ea menor; não altera ΔH nem o equilíbrio e não é consumido). Na reação em etapas, a **etapa lenta** define a lei de velocidade.

### Não confunda
- **Exotérmica × endotérmica**: a exotérmica libera calor (ΔH < 0); a endotérmica absorve (ΔH > 0).
- **Formação × energia de ligação**: com ΔH°f, faça produtos − reagentes; com energias de ligação, rompidas (reagentes) − formadas (produtos).
- **Temperatura × catalisador**: a temperatura dá mais energia às moléculas e não muda Ea; o catalisador baixa a Ea.
- **Ordem × coeficiente**: a ordem vem do experimento; só coincide com o coeficiente em reação elementar.
