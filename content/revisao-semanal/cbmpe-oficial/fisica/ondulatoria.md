---
tema: "fisica/ondulatoria"
titulo: "Oscilações e ondas"
disciplina: "fisica"
paginas: 1.75
secoes: ["fisica/frequencias-naturais-tubos-sonoros-optica-ondulatoria", "fisica/pulsos-ondas-propagacao-relacao-taylor-ondas", "fisica/ondas-sonoras-qualidades-fenomenos-efeito-doppler", "fisica/cinematica-movimento-harmonico-simples", "fisica/dinamica-energia-mhs-pendulo-simples-sistema"]
---
```mapa
Ondas e oscilações
- Ondas → 1, 3
  - transportam energia, não matéria !pegadinha
  - f é da fonte; v é do meio !cai
- Cordas e tubos → 2, 3
  - aberto: todos os harmônicos
  - fechado: só ímpares !cai
- Som → 4
  - altura = frequência !pegadinha
  - Doppler: aproximação aumenta f !cai
- Luz como onda → 5
  - transversal, c = 3·10⁸ m/s
  - Malus: I = I₁·cos²θ !decorar
- MHS → 6, 7
  - v máxima no centro, a máxima nos extremos
  - pêndulo não depende da massa !cai
```

### Ondas: o que são e como se classificam !cai
Onda transporta **energia e quantidade de movimento, sem matéria**. **Mecânica** (som, corda) precisa de meio; **eletromagnética** (luz) passa no vácuo a `c ≈ 3,0·10⁸ m/s`. **Transversal** vibra perpendicular ao avanço (corda, luz) e pode ser polarizada; **longitudinal**, na direção do avanço (som), e não pode. Uni (corda), bi (água) ou tridimensional (som). **Amplitude** (A, em m) é o afastamento máximo em relação ao repouso; **comprimento de onda** (λ, em m) é a distância entre duas cristas seguidas; **período** (T, em s) é o tempo de uma oscilação completa; **frequência** (f, em hertz) é o número de ciclos por segundo, f = 1/T. A energia transportada cresce com A² e f².

### Ondas estacionárias e ressonância
Onda somada à refletida: **nós** (amplitude zero) e **ventres** (amplitude 2A); nó a nó = λ/2, nó a ventre = λ/4. Corda presa: nós nas pontas. Tubo **aberto**: ventres nas duas pontas. Tubo **fechado**: nó no fundo e ventre na boca. **Ressonância**: a frequência excitadora coincide com uma frequência natural e a amplitude cresce.

### Fórmulas das ondas !wide
| Fórmula (SI) | Quando usar e exemplo |
|---|---|
| `f = 1/T`, `v = λ·f`: f em Hz, T período (s), v (m/s), λ comprimento de onda (m) | toda onda. Mudando de meio, **f fica** (é da fonte), v e λ mudam: 600 Hz na água (1500 m/s) → λ = 2,5 m |
| `v = √(F/μ)` (Taylor), `μ = m/L`: F tração (N), μ densidade linear (kg/m), m massa da corda (kg), L comprimento da corda (m) | corda: 400 N, μ = 0,25 kg/m → v = 40 m/s; para dobrar v, quadruplique F |
| `fₙ = n·v/(2L)`, n = 1, 2, 3…: L comprimento (m) | corda presa e **tubo aberto**: todos os harmônicos. Corda de 1,2 m, v = 60 m/s → f₁ = 25 Hz, f₂ = 50 Hz |
| `fₙ = n·v/(4L)`, n = 1, 3, 5… | **tubo fechado**: só ímpares. 0,85 m, v = 340 m/s: aberto f₁ = 200 Hz; fechado f₁ = 100 Hz, depois 300 Hz |
| `f_obs = f·(v ± v_obs)/(v ∓ v_fonte)`: f frequência emitida, v velocidade do som no meio (ar), v_obs e v_fonte velocidades do observador e da fonte **em relação ao ar** | Doppler. Numerador: **+** se o observador se **aproxima**, **−** se se afasta. Denominador: **−** se a fonte se **aproxima**, **+** se se afasta. Aproximação sobe f (agudo); afastamento baixa f (grave). Sirene de 900 Hz a 34 m/s, pedestre parado (v = 340): chegando, 900·340/306 = 1000 Hz; indo embora, 900·340/374 ≈ 818 Hz |
| `f_bat` = diferença entre f₁ e f₂ (em módulo) | batimento: 440 Hz e 444 Hz → 4 Hz |

### Som
Onda **mecânica longitudinal**, não passa no vácuo. Audível de **20 Hz a 20 000 Hz** (abaixo, infrassom; acima, ultrassom). v: sólido > líquido > gás (ar ≈ 340 m/s). **Altura** = frequência (som alto é agudo, baixo é grave); **intensidade** = amplitude e potência por área, `I = P/(4πR²)` (dobrar a distância R divide I por 4); **timbre** = forma da onda e harmônicos (distingue piano e violino na mesma nota). **Eco**: o intervalo entre ouvir o som **direto** (emitido) e o som **refletido** no obstáculo é ≥ 0,10 s, o que no ar pede obstáculo a 17 m ou mais (340·0,10/2, ida e volta); com intervalo menor há **reverberação** (som prolongado). **Difração**: o som contorna muros porque seu λ (1,7 cm a 17 m) é comparável aos obstáculos.

### Luz como onda !wide
Campos elétrico e magnético perpendiculares: onda **transversal**, `c = λ·f` no vácuo (f maior, λ menor). Espectro em frequência crescente: rádio, micro-ondas, infravermelho, visível (λ de ≈ 700 nm no vermelho a ≈ 400 nm no violeta), ultravioleta, raios X (produzidos pela frenagem brusca de elétrons rápidos num alvo metálico) e gama. **Radar Doppler**: `V ≈ (c/2)·(Δf/f₀)`, em que V é a velocidade do **alvo**, f₀ a frequência emitida e Δf o desvio da frequência refletida; o fator c/2 vem da **ida e volta** da onda: f₀ = 10 GHz, Δf = 2000 Hz → V = 1,5·10⁸·2·10⁻⁷ = 30 m/s. **Interferência** exige fontes **coerentes** (mesma frequência, diferença de fase constante). Fontes em fase: `Δd = m·λ` dá franja clara (construtiva) e `Δd = (m + ½)·λ` dá escura (destrutiva), com Δd diferença de caminho e m = 0, 1, 2…; em fase, equivale a `Δφ = 2π·Δd/λ` (Δφ diferença de fase em rad): construtiva quando Δφ é múltiplo de 2π, destrutiva em múltiplo ímpar de π. Fontes em oposição de fase invertem as condições. **Young** (dupla fenda): distância entre franjas claras vizinhas `Δy = λ·D/d` (D distância das fendas ao anteparo, d distância entre as fendas): λ = 600 nm, D = 1 m, d = 0,3 mm → Δy = 2 mm. **Polarização** (só onda transversal): o **polarizador** é um filtro que só deixa passar a vibração numa direção; a luz natural de intensidade I₀ sai dele com `I₁ = I₀/2`; um 2º polarizador (analisador) segue a lei de Malus, `I = I₁·cos²θ` (θ ângulo entre os eixos): 0° passa tudo, 90° nada, 60° passa I₁/4.

### MHS: cinemática !cai !wide
Vaivém sob força restauradora `F = −k·x` (k em N/m, x elongação em m); o movimento circular uniforme é periódico, mas não é MHS. `ω = 2π/T = 2π·f` (rad/s).

| Grandeza | Fórmula | Máxima ou nula |
|---|---|---|
| Posição | `x = A·cos(ωt + φ₀)`; A amplitude, φ₀ fase inicial (rad): 0 se parte de +A, π se parte de −A | entre −A e +A; de crista a crista = T |
| Velocidade | `v = −A·ω·sen(ωt + φ₀)`; sem o tempo, `v² = ω²·(A² − x²)` | `v_max = A·ω` no centro; nula nos extremos |
| Aceleração | `a = −ω²·x` | `a_max = A·ω²` nos extremos; nula no centro |

Ex.: A = 0,10 m, T = 4 s → ω ≈ 1,57 rad/s e v_max ≈ 0,157 m/s.

### MHS: período e energia
**Massa-mola**: `T = 2π·√(m/k)` e `ω = √(k/m)`; 4m dobra T; não depende de g nem de A (na vertical, o peso só desloca o equilíbrio). **Pêndulo** (ângulos ≤ 10°): `T = 2π·√(L/g)` (L fio em m), **não depende da massa**: L = 2,5 m, g = 10 → T = π ≈ 3,14 s. **Energia**: `E = ½·k·A²`, toda potencial nos extremos e toda cinética no centro (k = 200 N/m, A = 0,1 m → E = 1 J).

### Não confunda
- **Frequência × velocidade**: a frequência é da fonte e não muda ao trocar de meio; a velocidade é do meio, e λ muda com ela.
- **Tubo aberto × fechado**: aberto tem todos os harmônicos (f₁ = v/2L); fechado, só ímpares (f₁ = v/4L), e após o fundamental vem o 3º.
- **Massa-mola × pêndulo**: o período da massa-mola depende de m e k, não de g; o do pêndulo depende de L e g, não da massa.
- **Eco × reverberação**: eco é o refletido chegando 0,10 s ou mais depois do direto (dois sons); reverberação, antes (som prolongado).
- **Construtiva × destrutiva** (fontes em fase): diferença de caminho de número inteiro de λ reforça; de número ímpar de meios λ anula.
