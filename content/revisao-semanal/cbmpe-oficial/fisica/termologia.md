---
tema: "fisica/termologia"
titulo: "Termologia e termodinâmica"
disciplina: "fisica"
paginas: 1.65
secoes: ["fisica/termometria-calorimetria-escalas-calor-sensivel-latente", "fisica/equilibrio-termico-calorimetros-dilatacao-termica", "fisica/termodinamica-leis-maquinas-termicas-ciclo-carnot", "fisica/transmissao-calor-conducao-conveccao-irradiacao", "fisica/gases-ideais-transformacoes-avogadro-clapeyron"]
---
```mapa
Termologia
- Temperatura e escalas → 1
  - calor é energia em trânsito !pegadinha
  - variação: só a razão 5:9 !cai
- Calorimetria → 2, 3
  - sensível muda T; latente muda estado !cai
  - ΣQ = 0; T final entre as iniciais
- Dilatação → 4
  - β = 2α, γ = 3α !decorar
  - água: menor volume a 4 °C !pegadinha
- Transmissão de calor → 5
  - só a irradiação passa no vácuo !cai
  - Fourier: fluxo ∝ A/L
- Gases → 6
  - T sempre em kelvin !pegadinha
  - pV = nRT
- Termodinâmica → 7
  - ΔU = Q − W !cai
  - Carnot: η = 1 − T₂/T₁ !decorar
```

### Temperatura, calor e escalas !cai
**Temperatura** mede a agitação **média** das partículas; **calor** é energia térmica em trânsito, que flui sozinha do mais quente para o mais frio até o **equilíbrio térmico**, quando as temperaturas se igualam. A energia térmica total depende também da massa (a panela a 60 °C tem mais que a xícara a 60 °C). Agasalho de lã não produz calor: é isolante e só reduz a perda do corpo. Leitura: `C/5 = (F − 32)/9 = (K − 273)/5`; o kelvin (SI) é absoluto, sem negativos. Ex.: 50 °C → (F − 32)/9 = 10 → 122 °F e 323 K. **Variação**: `ΔC = ΔK` e `ΔF = 1,8·ΔC` (subir 20 °C = subir 36 °F). Celsius e Fahrenheit coincidem em −40.

### Trocas de calor e calorímetro
Em sistema isolado, `ΣQ = 0` (quem esfria tem Q < 0); a temperatura final fica **entre** as iniciais e só é a média simples com capacidades térmicas iguais. Ex.: 200 g de água a 80 °C + 300 g a 20 °C → 200(T − 80) + 300(T − 20) = 0 → T = 44 °C. O **calorímetro** (isolante) mede trocas e calor específico; o ideal tem capacidade térmica desprezível.

### Calorimetria: sensível, latente e potência !wide
| Fórmula (unidades) | Quando usar e exemplo |
|---|---|
| `Q = m·c·ΔT`: Q calor (J ou cal), m massa (kg ou g), c calor específico da substância (J/kg·K ou cal/g·°C), ΔT (K ou °C) | **sensível**: muda a temperatura, não o estado. 500 g de água de 20 a 80 °C: Q = 500·1·60 = 30 000 cal (1 cal = 4,2 J) |
| `C = m·c`: capacidade térmica **do corpo** (J/K ou cal/°C) | c é da substância. Água: 1 cal/g·°C (alto: modera o clima); gelo e vapor: 0,5 |
| `Q = m·L`: L calor latente (J/kg ou cal/g) | **latente**: muda o estado com T **constante** (patamar da curva). Água: fusão 80, vaporização 540 cal/g. Fundir 100 g de gelo a 0 °C: 8000 cal |
| `P = Q/Δt`: P potência (W), Δt (s) | tempo de aquecimento: 2000 W, 2 kg de água, +50 °C → Q = 2·4200·50 = 420 000 J, Δt = 210 s |

Fusão e vaporização **absorvem** calor; solidificação e condensação **liberam**. No ciclo da água, a evaporação absorve (o suor refresca) e a condensação nas nuvens libera.

### Dilatação térmica
`ΔL = L₀·α·ΔT` (L₀ em m, α em °C⁻¹); área e volume usam `β = 2α` e `γ = 3α`. Trilho de 20 m, α = 1,2·10⁻⁵ °C⁻¹, +40 °C: ΔL = 9,6 mm. O **furo** de uma chapa aumenta como o material. Aquecido, o volume cresce e a densidade cai. Líquido: só volumétrica; o que transborda é a **aparente** (real = aparente + frasco). **Água**: contrai de 0 a 4 °C; a 4 °C tem menor volume e maior densidade, e o gelo flutua.

### Transmissão de calor
**Condução**: partícula a partícula, sem deslocar matéria, sobretudo em sólidos (metais conduzem; lã, isopor e ar isolam). Fourier: `Φ = k·A·ΔT/L` (Φ fluxo em W, k condutividade em W/m·K, A área da parede em m², ΔT diferença de temperatura entre as faces em K ou °C, L espessura em m): parede k = 0,8, A = 10 m², ΔT = 15 K, L = 0,20 m → Φ = 600 W; dobrar A dobra Φ; dobrar L o reduz à metade. **Convecção**: o fluido quente, menos denso, sobe e o frio desce (congelador no alto, brisa marítima de dia e terrestre à noite). **Irradiação**: ondas eletromagnéticas, **única no vácuo**; escuros absorvem mais, claros refletem. Garrafa térmica: vácuo e paredes espelhadas.

### Gases ideais !cai
T **sempre em kelvin**. `p₁V₁/T₁ = p₂V₂/T₂` (massa fixa): isotérmica, `pV` constante (2 L a 1 atm comprimido a 0,5 L → 4 atm); isobárica, `V/T` constante; isovolumétrica (ou isocórica: volume constante), `p/T` constante. Clapeyron: `p·V = n·R·T`, R = 0,082 atm·L/mol·K (atm e L) ou 8,31 J/mol·K (Pa e m³); 2 mol, 300 K, 10 L → 4,92 atm. **Avogadro**: volumes iguais, mesma p e T, mesmo número de moléculas; 1 mol ocupa 22,4 L nas CNTP (condições normais de temperatura e pressão: 0 °C e 1 atm).

### Termodinâmica !wide
**Trabalho** do gás (W, em joules; aqui W não é watt): `W = p·ΔV` (isobárica; p em Pa, ΔV em m³, Pa·m³ = J), área sob a curva p × V; expansão W > 0. **Primeira lei**: `ΔU = Q − W` (U energia interna, só depende de T; Q calor recebido; W trabalho **realizado pelo** gás; na Química, com w recebido pelo sistema, a mesma lei se escreve ΔU = q + w). Ex.: 2·10⁵ Pa × 3·10⁻³ m³ = 600 J; com Q = 1000 J, ΔU = 400 J. Isotérmica: ΔU = 0 e Q = W; isovolumétrica (isocórica): W = 0 e ΔU = Q; adiabática: Q = 0 e ΔU = −W. **Segunda lei**: o calor não passa **sozinho** do frio para o quente (Clausius; a geladeira gasta trabalho) e nenhuma máquina em ciclo converte todo o calor em trabalho (Kelvin-Planck). **Máquina térmica**: `η = W/Q₁ = 1 − Q₂/Q₁` (η rendimento; Q₁ recebido da fonte quente, Q₂ rejeitado à fonte fria; recebe 1000 J e rejeita 700 J: η = 30%). **Frigorífica** (geladeira): retira Q₂ da fonte fria (o interior) gastando o trabalho W do compressor e despeja Q₂ + W na quente; **eficiência** `e = Q₂/W` (600 J retirados com 200 J: e = 3). **Carnot** (ciclo ideal reversível de **2 isotérmicas e 2 adiabáticas**), o máximo possível: `η = 1 − T₂/T₁` (T₁ fonte **quente**, T₂ fonte **fria**, em kelvin); 227 °C e 27 °C → 1 − 300/500 = 40%; alegar 30% entre 400 K e 300 K (máximo 25%) é impossível.

### Não confunda
- **Calor × temperatura**: temperatura é estado (agitação das partículas); calor é energia que passa de um corpo a outro por diferença de temperatura.
- **Calor específico × capacidade térmica**: c é da substância (por unidade de massa); C = m·c é do corpo inteiro.
- **Calor sensível × latente**: o sensível muda a temperatura sem mudar o estado; o latente muda o estado com a temperatura constante.
- **Leitura × variação de temperatura**: leitura usa 32 e 273; variação usa só 5:9 (ΔC = ΔK, ΔF = 1,8·ΔC).
- **Isotérmica × adiabática**: na isotérmica T não muda e Q = W; na adiabática não há troca de calor e ΔU = −W.
- **Condução × convecção**: na condução a matéria não se desloca; na convecção o fluido se desloca. Nenhuma das duas ocorre no vácuo, só a irradiação.
