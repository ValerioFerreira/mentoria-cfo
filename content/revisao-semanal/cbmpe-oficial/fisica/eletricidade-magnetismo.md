---
tema: "fisica/eletricidade-magnetismo"
titulo: "Eletricidade e magnetismo"
disciplina: "fisica"
paginas: 2.4
secoes: ["fisica/imas-magnetismo-terrestre-campo-magnetico-corrente", "fisica/circuitos-eletricos-geradores-receptores-reais", "fisica/associacoes-geradores-capacitores-planos", "fisica/carga-eletrica-lei-coulomb-campo-eletrico", "fisica/trabalho-energia-potencial-eletrostatico", "fisica/corrente-eletrica-leis-ohm-associacao-resistores"]
---
```mapa
Eletricidade e magnetismo
- Eletrostática → 1, 2
  - Q = n·e; carga se conserva
  - Coulomb: força cai com d² !cai
  - carga negativa: força contra o campo !pegadinha
- Potencial e condutores → 3, 4
  - W = q·(VA − VB); nulo na equipotencial !cai
  - condutor em equilíbrio: E interno = 0
  - 1 kWh = 3,6·10⁶ J !decorar
- Corrente e resistores → 5, 6
  - U = R·i; R = ρ·L/A !cai
  - série soma; paralelo: menor que o menor
- Circuitos reais → 7, 8
  - gerador: U = ε − r·i !cai
  - receptor: U = ε' + r'·i
  - Pouillet: i = (Σε − Σε')/ΣR
- Associações → 9
  - capacitor: regra inversa à do resistor !pegadinha
- Magnetismo → 10
  - polos inseparáveis !pegadinha
  - norte geográfico = sul magnético !cai
  - fio: B = μ·i/(2π·d)
```

### Carga elétrica
Próton tem carga +e, elétron −e, nêutron é neutro; **carga elementar** `e = 1,6·10⁻¹⁹ C`. A carga é **quantizada**: `Q = ± n·e` (n elétrons em falta, Q > 0, ou em excesso, Q < 0); 3,2·10⁻¹⁹ C de carga negativa = n = 3,2/1,6 = 2 elétrons a mais. Corpo **neutro** tem prótons e elétrons em igual número (não é "sem carga"). Sinais iguais se repelem e opostos se atraem. Em sistema isolado a soma das cargas é **constante** (conservação). Condutores idênticos em contato ficam com a média: +6 μC e −2 μC → +2 μC cada (1 μC = 10⁻⁶ C).

### Lei de Coulomb e campo elétrico !cai
`F = k₀·|Q₁|·|Q₂|/d²` (F em N, Q em C, d em m; k₀ constante eletrostática do vácuo, `k₀ = 9·10⁹ N·m²/C²`; em outro meio usa-se o k daquele meio). As duas forças formam par de **ação e reação** (mesmo módulo, sentidos opostos). Dobrar d divide F por 4; metade de d quadruplica F. Ex.: 2 μC e 3 μC a 0,3 m → F = 9·10⁹·6·10⁻¹²/0,09 = 0,6 N. **Campo**: `E = F/q` (N/C = V/m) e, para carga puntiforme, `E = k₀·|Q|/d²`; não depende da carga de prova. Q > 0 gera campo de **afastamento**; Q < 0, de **aproximação**. Carga de prova q > 0 sofre força no **sentido** do campo; q < 0, em sentido **oposto** (o elétron anda contra o campo). Linhas de campo saem das positivas, chegam às negativas, nunca se cruzam e, mais juntas, indicam campo mais forte. Entre placas paralelas o campo é **uniforme**.

### Potencial e trabalho !wide
| Grandeza | Fórmula (SI) | Observação e exemplo |
|---|---|---|
| Energia potencial | `Ep = k₀·Q·q/d` (J) | escalar, com sinal: positiva para cargas de mesmo sinal (repulsão), negativa para opostos |
| Potencial | `V = k₀·Q/d` (volt, V = J/C) | escalar; Q > 0 dá V > 0 |
| Trabalho da força elétrica | `W_AB = q·(V_A − V_B) = q·U_AB`, com U_AB a **tensão** ou diferença de potencial (ddp) entre A e B, em volts | independe da trajetória. q = 2·10⁻⁵ C de 10 000 V a 4 000 V: W = 2·10⁻⁵·6 000 = 0,12 J |
| Campo uniforme | `U = E·d` (U ddp em V, E campo em V/m) | d medido ao longo das linhas de campo |

Abandonadas, cargas **positivas** vão do maior para o menor potencial (a favor do campo) e **negativas**, do menor para o maior; nos dois casos Ep diminui. **Equipotencial** é a superfície de mesmo V; as linhas de campo são **perpendiculares** a ela e o trabalho sobre ela é **zero** (esferas em torno da carga puntiforme; planos no campo uniforme).

### Condutores, capacitância e consumo
**Condutor em equilíbrio eletrostático**: campo interno **nulo**, carga em excesso só na **superfície externa**, potencial **igual** em todos os pontos. Daí a **blindagem** (gaiola de Faraday: o interior oco fica protegido de campos externos, como num veículo atingido por raio) e o **poder das pontas** (mais carga nas pontas: para-raios). **Capacitância**: `C = Q/U` (aqui C é a capacitância, em farad; Q a carga em coulombs, cujo símbolo de unidade também é C; U a ddp em volts; 1 F = 1 C/V). Energia armazenada (E aqui é energia, em J, e não campo): `E = C·U²/2 = Q·U/2`. **Consumo** de energia: `E = P·Δt` (P potência em W, Δt tempo); `1 kWh = 1000 W × 3600 s = 3,6·10⁶ J`. Aparelho de 2000 W por 3 h: 2 kW × 3 h = 6 kWh.

### Corrente e leis de Ohm
`i = ΔQ/Δt = n·e/Δt` (ampère, A = C/s); no gráfico i × t, a área é a carga. Sentido **convencional** (do maior para o menor potencial) é o oposto do movimento real dos elétrons. Corrente contínua mantém o sentido (pilha); alternada inverte (rede: 60 Hz). **1ª lei de Ohm**: `U = R·i` (R em ohms, Ω); no resistor ôhmico o gráfico U × i é reta pela origem, inclinação R. **2ª lei**: `R = ρ·L/A` (ρ resistividade em Ω·m, L comprimento em m, A área da seção em m²): dobrar o raio do fio quadruplica A e divide R por 4. **Efeito Joule** (energia elétrica vira calor): `P = U·i = R·i² = U²/R` (watts).

### Associação de resistores !wide
| | Série | Paralelo |
|---|---|---|
| Corrente | a **mesma** em todos | se divide: `i = i₁ + i₂`, mais corrente no menor R (2 Ω e 4 Ω com 12 A: 8 A e 4 A) |
| Tensão | se divide: `U = U₁ + U₂` | a **mesma** em todos |
| Equivalente | `Req = R₁ + R₂ + …`, maior que o maior | `1/Req = 1/R₁ + 1/R₂ + …`; dois: `R₁·R₂/(R₁ + R₂)`; n iguais: R/n; menor que o menor |
| Um queima | todo o circuito para | os outros ramos seguem |

Ex.: 4 Ω em série com (6 Ω ∥ 3 Ω = 18/9 = 2 Ω) → Req = 6 Ω; com 24 V, i = 4 A e P = 24·4 = 96 W.

### Leis de Kirchhoff
**Nó** é onde se ligam três ou mais fios; **malha**, qualquer caminho fechado. **Lei dos nós** (conservação da carga): `Σi entrando = Σi saindo`. **Lei das malhas** (conservação da energia): `ΣΔV = 0` na volta completa. Sinais ao percorrer: fonte do polo − para o + soma +ε (do + para o −, −ε), qualquer que seja o sentido da corrente; resistor no sentido da corrente, queda −R·i (contra a corrente, +R·i).

### Gerador, receptor e Pouillet !cai !wide
| | Gerador real | Receptor real (motor, bateria carregando) |
|---|---|---|
| Equação | `U = ε − r·i`: U < ε (ε força eletromotriz, energia fornecida a cada coulomb; r resistência interna) | `U = ε' + r'·i`: U > ε' (ε' força contraeletromotriz, energia útil, como a mecânica do motor, por coulomb) |
| Potências | total `ε·i` = útil `U·i` + dissipada `r·i²` | total `U·i` = útil `ε'·i` + dissipada `r'·i²` |
| Rendimento | `η = U/ε` | `η = ε'/U` |
| Corrente | sai pelo polo + | entra pelo polo + |

Gerador em **circuito aberto** (i = 0): U = ε. Em **curto-circuito** (U = 0): `i_cc = ε/r`. **Potência útil máxima** quando a carga externa R = r: i = ε/2r, U = ε/2, η = 50%. **Pouillet** (malha única): `i = (Σε − Σε')/(ΣR + Σr + Σr')`. Ex.: gerador 120 V, r = 2 Ω; motor ε' = 80 V, r' = 3 Ω; fios 5 Ω → i = 40/10 = 4 A; U_gerador = 120 − 8 = 112 V (η ≈ 93%); U_motor = 80 + 12 = 92 V (η ≈ 87%). Com duas fontes opostas, a de maior fem é o gerador.

### Associação de geradores e capacitores !wide
| | Série | Paralelo |
|---|---|---|
| Geradores | `ε_eq = n·ε`, `r_eq = n·r`: eleva a tensão. 4 baterias de 12 V e 0,4 Ω → 48 V e 1,6 Ω | (só idênticos) `ε_eq = ε`, `r_eq = r/n`: divide a corrente entre as fontes. → 12 V e 0,1 Ω |
| Capacitores | mesma carga Q, tensão se divide; `1/C_eq = 1/C₁ + 1/C₂`. 3 μF e 6 μF → 2 μF; com 12 V, Q = 24 μC | mesma tensão, cargas somam; `C_eq = C₁ + C₂` |

**Capacitor plano** (C capacitância): `C = ε₀·A/d` (A área das placas em m², d distância em m, ε₀ ≈ 8,85·10⁻¹² F/m); dielétrico de constante κ > 1 multiplica C por κ. Campo elétrico interno uniforme `E = U/d` (V/m); energia armazenada `C·U²/2` (J).

### Magnetismo !cai
Todo ímã tem polos **norte e sul**; iguais se repelem, diferentes se atraem. Polos são **inseparáveis**: cortar o ímã dá dois ímãs completos. Linhas de indução são **fechadas**: fora do ímã vão do norte ao sul; B (tesla, T) é tangente a elas. Materiais: **ferromagnéticos** (ferro, níquel, cobalto) são fortemente atraídos e viram ímãs; **paramagnéticos** (alumínio), fracamente atraídos; **diamagnéticos** (cobre, ouro, prata), fracamente repelidos. Aquecer acima da temperatura de Curie desmagnetiza. **Terra**: a agulha aponta o norte geográfico porque lá está o **sul magnético**. **Declinação** é o ângulo horizontal entre o norte geográfico e o da bússola; **inclinação**, o ângulo vertical das linhas com o solo (0 no equador magnético, 90° nos polos). **Oersted** (1820): corrente desvia a bússola, ou seja, gera campo magnético. Fio longo: linhas circulares, sentido pela **regra da mão direita** (polegar na corrente, dedos dão o giro), `B = μ₀·i/(2π·d)` (μ₀ permeabilidade magnética do vácuo = 4π·10⁻⁷ T·m/A; i em A; d distância ao fio em m). Como μ₀/2π = 2·10⁻⁷, no vácuo `B = 2·10⁻⁷·i/d`: 15 A a 5 cm → B = 2·10⁻⁷·15/0,05 = 6·10⁻⁵ T. Dobrar i e d juntos não muda B. **Força magnética sobre carga em movimento**: `F = |q|·v·B·sen θ` (q carga em C, v velocidade em m/s, B em T, θ ângulo entre v e B). v paralela a B (θ = 0): F = 0 e a carga segue em movimento retilíneo uniforme. v perpendicular a B: F é centrípeta e a carga faz movimento circular uniforme de raio `R = m·v/(|q|·B)` (m massa em kg). v oblíqua: trajetória em hélice. Carga parada não sofre força magnética.

### Não confunda
- **Campo × potencial**: o campo é vetor e cai com d²; o potencial é escalar, com sinal, e cai com d.
- **Sentido convencional × real da corrente**: o convencional vai do + para o − (cargas positivas fictícias); os elétrons andam ao contrário.
- **Resistores × capacitores**: resistores em série somam e em paralelo somam os inversos (para dois: produto pela soma); capacitores em paralelo somam e em série somam os inversos (dois: produto pela soma).
- **Gerador × receptor**: no gerador U = ε − r·i e a corrente sai pelo polo +; no receptor U = ε' + r'·i e a corrente entra pelo polo +.
- **Série × paralelo de geradores**: série soma fem e resistências (mais tensão); paralelo mantém a fem e divide r (mais corrente disponível).
- **Polo da agulha × polo da Terra**: o norte da bússola aponta o norte geográfico, onde fica o polo sul magnético.
- **Declinação × inclinação**: declinação é horizontal (norte geográfico × magnético); inclinação é vertical (linha de campo × solo).
