---
tema: "quimica/equilibrio-quimico"
titulo: "Equilíbrio químico"
disciplina: "quimica"
paginas: 1.15
secoes: ["quimica/ph-poh", "quimica/hidrolise-tampao-ostwald", "quimica/constante-equilibrio", "quimica/deslocamento-equilibrio", "quimica/equilibrio-ionico-kps"]
---
```mapa
Equilíbrio
- Constante → 1
  - sólido e líquido puro fora de K !pegadinha
  - só a temperatura muda K !cai
- Le Châtelier → 2
  - compressão: lado com menos gás !cai
  - catalisador não desloca !pegadinha
- pH → 3
  - pH + pOH = 14 a 25 °C !decorar
- Ostwald, hidrólise e tampão → 4
  - pH = pKa quando [A⁻] = [HA] !cai
- Kps → 5
  - íon comum baixa a solubilidade
```

### Equilíbrio e constantes Kc e Kp !cai
Equilíbrio é **dinâmico**: as velocidades direta e inversa se igualam e as concentrações ficam constantes (não iguais). Para `aA + bB ⇌ cC + dD`: `Kc = [C]^c·[D]^d / ([A]^a·[B]^b)` (concentrações em mol/L no equilíbrio; produtos em cima, expoente = coeficiente). **Sólidos, líquidos puros e solvente não entram**. K só muda com a **temperatura**; catalisador não o altera. Inverter a equação inverte K (1/K); somar equações multiplica os K. **Quociente Q** (mesma expressão, fora do equilíbrio): Q < K, a reação avança no sentido direto; Q > K, no inverso. **Kp** usa as pressões parciais só dos gases: `Kp = Kc·(RT)^Δn` (R = 0,082 atm·L/mol·K; T em kelvin; Δn = mols gasosos dos produtos − dos reagentes); com Δn = 0, Kp = Kc. Ex.: N₂ + 3 H₂ ⇌ 2 NH₃: Kc = [NH₃]²/([N₂]·[H₂]³), Δn = 2 − 4 = −2.

### Princípio de Le Châtelier
O sistema perturbado se desloca para **reduzir o efeito** da perturbação. **Concentração**: adicionar uma substância favorece o lado oposto ao dela (retirar, o lado dela); sólido e líquido puro não deslocam. **Pressão** por compressão: favorece o lado com **menos mols de gás**; com mols iguais, nada muda; gás inerte a volume constante não desloca. **Temperatura**: aquecer favorece o sentido **endotérmico**, e é a única perturbação que muda K. **Catalisador**: não desloca, só faz chegar mais rápido. Ex.: N₂ + 3 H₂ ⇌ 2 NH₃, ΔH < 0: comprimir desloca para a amônia (4 → 2 mols de gás); aquecer desloca para os reagentes.

### pH e pOH !wide
A 25 °C, a água tem `Kw = [H⁺]·[OH⁻] = 10⁻¹⁴`; `pH = −log[H⁺]`, `pOH = −log[OH⁻]`, `pH + pOH = 14`. Neutro é [H⁺] = [OH⁻] (pH 7 só a 25 °C); ácido abaixo de 7, básico acima; cada unidade de pH = fator 10 em [H⁺]. Roteiro: (1) ácido e base reagem? calcule o excesso; (2) forte: concentração do íon direto (HCl 0,01 mol/L → pH 2; Ca(OH)₂ 0,005 mol/L → [OH⁻] = 0,01, o dobro, pOH 2, pH 12); (3) fraco: use Ka ou Kb: `[H⁺] ≈ √(Ka·F)` (F concentração do ácido, em mol/L); Ka = 10⁻⁵ e F = 0,1 → [H⁺] = 10⁻³, pH 3. Maior Ka, menor `pKa = −log Ka`, ácido mais forte. Par conjugado: `Ka·Kb = Kw`.

### Ostwald, hidrólise e tampão !cai !wide
**Ostwald**: `Ka = α²·F/(1 − α)` ≈ α²·F para α pequeno (α grau de ionização, fração das moléculas ionizadas). Diluir **aumenta α**, mas não muda Ka (ex. acima: α = 10⁻³/0,1 = 1%). **Hidrólise** de sal: o íon do eletrólito fraco reage com a água. Ácido fraco + base forte → solução **básica** (CH₃COONa, Na₂CO₃); ácido forte + base fraca → **ácida** (NH₄Cl); forte + forte não hidrolisa (NaCl, KNO₃, neutros). Constante: `Kh = Kw/Ka` (ou Kw/Kb). **Tampão**: ácido fraco + sua base conjugada (CH₃COOH/CH₃COO⁻), ou base fraca + seu ácido conjugado, ambos em quantidade apreciável; resiste à variação de pH. Henderson-Hasselbalch: `pH = pKa + log([A⁻]/[HA])`; com [A⁻] = [HA], pH = pKa; com razão 10, pH = pKa + 1. Faixa útil: pKa ± 1; mais concentrado, maior capacidade.

### Produto de solubilidade (Kps)
**Kps** = produto das concentrações dos íons na solução saturada, cada uma elevada ao coeficiente (o sólido não entra). Com s = solubilidade em mol/L: sal 1 : 1 (AgCl), `Kps = s²` (s = 10⁻⁵ → Kps = 10⁻¹⁰); sal 1 : 2 (PbI₂), `Kps = s·(2s)² = 4s³`. Compare Kps diretamente só entre sais da mesma proporção. Ao misturar soluções, dilua e calcule Q: Q > Kps, **precipita**; Q < Kps, insaturada. **Íon comum** (NaCl junto com AgCl) diminui a solubilidade sem mudar o Kps. Hidróxidos e carbonatos dissolvem mais em meio ácido (o H⁺ consome OH⁻ e CO₃²⁻).

### Não confunda
- **Concentrações constantes × iguais**: no equilíbrio elas param de variar, mas não são iguais entre si.
- **Q × K**: K é o valor no equilíbrio; Q é a mesma conta em qualquer momento e indica para onde a reação vai.
- **Deslocar × mudar K**: concentração e pressão deslocam sem mudar K; só a temperatura muda K.
- **Diluir ácido fraco**: α aumenta, mas Ka fica igual e o pH sobe.
- **Solubilidade × Kps**: o íon comum baixa a solubilidade (s); o Kps só muda com a temperatura.
