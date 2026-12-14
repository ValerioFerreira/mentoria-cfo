---
tema: "fisica/dinamica"
titulo: "Dinâmica, energia e quantidade de movimento"
disciplina: "fisica"
paginas: 2.15
secoes: ["fisica/forca-atrito-resultante-centripeta", "fisica/trabalho-forca-teorema-energia-cinetica", "fisica/potencia-rendimento-conservacao-energia-mecanica", "fisica/colisoes-mecanicas-centro-massa", "fisica/impulso-momento-linear-sistemas-isolados", "fisica/forca-tres-leis-newton", "fisica/peso-normal-tracao-forca-elastica"]
---
```mapa
Dinâmica
- Leis de Newton → 1
  - inércia não é força !pegadinha
  - F_R = m·a !decorar
  - ação e reação em corpos diferentes !cai
- Forças comuns → 2
  - peso muda com g; massa não
  - normal nem sempre é o peso !pegadinha
- Atrito e centrípeta → 3
  - parado: atrito = força aplicada !cai
  - centrípeta é resultante
- Trabalho e energia → 4, 5
  - W = F·d·cos θ
  - W_total = ΔE_c !cai
  - com atrito a energia mecânica diminui
- Impulso e colisões → 6, 7
  - I = ΔQ
  - Q sempre se conserva no sistema isolado !cai
```

### Força e as três leis de Newton !cai
**Grandeza vetorial** tem módulo, direção e sentido (força, velocidade, aceleração, impulso, quantidade de movimento); **escalar** basta com número e unidade (massa, tempo, energia, trabalho). Velocidade vetorial média `v⃗m = Δr⃗/Δt` (Δr⃗: vetor deslocamento). **Força** muda o movimento (produz aceleração); unidade newton, `1 N = 1 kg·m/s²`; o quilograma-força (kgf), peso de 1 kg, vale cerca de 9,8 N (10 N com g = 10). Força **não** é necessária para manter velocidade. **1ª lei (inércia)**: sem resultante, o corpo mantém repouso ou movimento retilíneo uniforme (MRU, velocidade constante em linha reta); inércia é **propriedade** medida pela massa, não força (o passageiro vai para a frente na freada porque nada o freia). **2ª lei**: `F_R = m·a` (F_R: resultante em N; m em kg; a em m/s²), com F_R e a no mesmo sentido; 20 N em 4 kg dão 5 m/s². **Equilíbrio**: F_R = 0, estático (repouso) ou dinâmico (MRU). Se a velocidade muda em módulo, direção ou sentido, há resultante. **3ª lei**: ação e reação têm mesmo módulo e direção, sentidos opostos e atuam em **corpos diferentes**, por isso **não se anulam**. Peso e normal **não** são par: atuam no mesmo corpo; a reação do peso é a atração do corpo sobre a Terra.

### Peso, normal, tração e força elástica
**Peso** `P = m·g` (g ≈ 10 m/s² na Terra), vertical para baixo; a **massa** (kg) é a mesma em qualquer lugar, o peso (N) muda com g (3 kg pesam 30 N na Terra e 4,8 N na Lua, g ≈ 1,6). **Normal** é perpendicular à superfície e só iguala o peso em apoio horizontal sem outras forças verticais. No elevador com aceleração a: subindo acelerado ou descendo freando, `N = m·(g + a)`; descendo acelerado ou subindo freando, `N = m·(g − a)` (60 kg com a = 2: 720 N ou 480 N). **Tração**: igual em todo fio ideal; fio só puxa. **Força elástica** (lei de Hooke) `F = k·x` (k: constante em N/m; x: deformação em m), restauradora: k = 200 N/m e x = 0,1 m dão 20 N. **Sistemas**: desenhe o diagrama de cada corpo isolado (só as forças que agem nele) e aplique a 2ª lei a cada um. Blocos de 3 kg e 2 kg ligados por fio, puxados por 10 N sem atrito: a = 10/5 = 2 m/s² e tração no de 2 kg = 4 N. **Pressão** é força perpendicular por área, `p = F/A`, em pascal (1 Pa = 1 N/m²); 1 MPa (mega) = 10⁶ Pa: 1000 N sobre 0,001 m² dão 10⁶ Pa = 1 MPa.

### Atrito e resultante centrípeta !wide
O atrito é paralelo à superfície e se opõe ao deslizamento ou à tendência de deslizar; depende de μ (coeficiente) e da normal N, **não da área**.

| Situação | Fórmula | Detalhe |
|---|---|---|
| Parado (estático) | de 0 até `μ_e·N` | parado, o atrito **iguala a força aplicada**, não o máximo |
| Deslizando (cinético) | `μ_c·N`, constante | μ_c costuma ser menor que μ_e: iniciar exige mais força que manter |
| Plano inclinado θ | `P·sen θ` desce a rampa; `N = P·cos θ` | sem atrito, a = g·sen θ (5 m/s² em 30°); não desliza se μ_e ≥ tg θ |
| Curva plana | `v_máx = √(μ·g·R)` | o atrito faz o papel de centrípeta; a massa não influi |
| Topo do looping | `v_mín = √(g·R)` | ali N = 0 e só o peso é centrípeta |
| Ponte convexa (topo) | `P − N = m·v²/R` | N menor que o peso; na baixada côncava, `N − P = m·v²/R` |

Exemplo: 10 kg (N = 100 N), μ_e = 0,5 e μ_c = 0,4: empurrado com 30 N fica parado e o atrito vale 30 N; com 60 N desliza, atrito 40 N, a = 20/10 = 2 m/s². Curva de raio 80 m com μ = 0,5: v_máx = √400 = 20 m/s. **Resultante centrípeta** `F_c = m·v²/R` aponta para o centro e é a soma das forças radiais, não uma força nova. A "força centrífuga" não existe para quem vê de fora: o passageiro é "jogado" por **inércia**.

### Trabalho e energia cinética
**Trabalho** é energia transferida por uma força: `W = F·d·cos θ` (F em N; d: deslocamento em m; θ: ângulo entre força e deslocamento), escalar, em **joule** (1 J = 1 N·m). Positivo com θ < 90°, **nulo em 90°** (a normal e a centrípeta não trabalham), negativo com θ > 90°. 50 N a 60° por 10 m: W = 50·10·0,5 = 250 J. No gráfico F × d, o trabalho é a **área**. **Peso**: `W = ± m·g·h`, positivo na descida, não depende do caminho (sobe e volta: zero). **Mola**: `W = k·x²/2` (k = 200 N/m, x = 0,2 m: 4 J). **Atrito cinético** sobre piso parado: `W = −μ·N·d`, depende do caminho; só é positivo se o apoio se move e arrasta o corpo. **Energia cinética** `E_c = m·v²/2`: dobrar v quadruplica E_c e a distância de frenagem. **Teorema da energia cinética**: `W_total = ΔE_c` (soma dos trabalhos de todas as forças). Carro de 1000 kg a 20 m/s para em 40 m: W = −200 000 J, força média de frenagem 5000 N.

### Potência, rendimento e energia mecânica !cai !wide
| Fórmula | Variáveis | Quando usar e exemplo |
|---|---|---|
| `P = W/Δt` | P em watt (1 W = 1 J/s); 1 kW = 1000 W; 1 cv (cavalo-vapor) ≈ 735 W; 1 hp (horse-power) ≈ 746 W | há tempo: 500 kg erguidos 20 m em 10 s → P = 500·10·20/10 = 10 kW |
| `P = F·v` | força e velocidade na mesma direção | 2000 N a 30 m/s → 60 kW; área do gráfico P × t = trabalho |
| `η = P_útil/P_total` | rendimento, sempre menor que 1 | motor de 80% para 10 kW úteis consome 12,5 kW |
| `E_m = E_c + E_p`, com `E_p = m·g·h` e `E_el = k·x²/2` | h a partir de um nível de referência arbitrário | soma das energias de movimento e de posição |
| `E_m inicial = E_m final` | só sem forças dissipativas | queda de 5 m a partir do repouso: v = √(2gh) = 10 m/s |
| `E_dissipada = E_m inicial − E_m final` | igual ao módulo do trabalho do atrito | 2 kg caem de 20 m e chegam a 15 m/s: 400 − 225 = 175 J |

**Quilowatt-hora é energia**, não potência: 1 kWh = 3,6·10⁶ J. Forças **conservativas** (peso, elástica, elétrica) têm trabalho que não depende do caminho e conservam a energia mecânica; **dissipativas** (atrito, resistência do ar) a diminuem. A energia dissipada vira calor: a **energia total sempre se conserva**.

### Impulso e quantidade de movimento
**Impulso** `I = F·Δt` (N·s), vetorial, no sentido da força; com força variável, é a **área** sob F × t. **Quantidade de movimento** (momento linear) `Q = m·v` (kg·m/s), vetorial; relaciona-se com a energia por `E_c = Q²/(2m)`. **Teorema do impulso**: `I_res = ΔQ`. Bola de 0,5 kg a 10 m/s que volta a 10 m/s: ΔQ = 0,5·(10 − (−10)) = 10 N·s (a inversão aumenta o impulso). **Sistema isolado** (resultante das forças externas nula): `Q_inicial = Q_final`. **Recuo**: a partir do repouso, as partes saem com velocidades inversas às massas, `v_A/v_B = m_B/m_A`; arma de 4 kg que dispara 0,02 kg a 400 m/s recua a 2 m/s. Dois corpos iguais com velocidades opostas têm energias iguais, mas quantidades de movimento que se anulam.

### Colisões e centro de massa
Em toda colisão de sistema isolado a **quantidade de movimento se conserva**: `m₁·v₁ + m₂·v₂ = m₁·v₁' + m₂·v₂'`; o que pode se perder é a energia cinética (calor, som, deformação). Há fase de deformação e de restituição. **Coeficiente de restituição** `e = v_afastamento/v_aproximação` (adimensional): são velocidades **relativas**, o módulo da diferença entre as velocidades dos dois corpos depois do choque (afastamento) e antes dele (aproximação).

| Tipo | e | Energia cinética |
|---|---|---|
| Perfeitamente elástica | 1 | conserva-se; massas iguais, uma parada, trocam velocidades |
| Parcialmente elástica | entre 0 e 1 | perda parcial; os corpos se separam |
| Inelástica | 0 | perda máxima; seguem **juntos** com a mesma velocidade |

Exemplo inelástico: 2 kg a 6 m/s atinge 1 kg parado: v = 12/3 = 4 m/s; E_c cai de 36 J para 24 J. **Centro de massa** `x_cm = Σ(mᵢ·xᵢ)/Σmᵢ` (2 kg em x = 0 e 3 kg em x = 5 m: x_cm = 3 m) e `Q_total = M_total·v_cm`. Forças internas (explosão) não mudam o movimento do centro de massa.

### Não confunda
- **Atrito estático × cinético**: parado, o atrito iguala a força aplicada até μ_e·N; deslizando, vale μ_c·N, constante.
- **Peso e normal × ação e reação**: peso e normal agem no mesmo corpo e não formam par; o par do peso está na Terra.
- **Centrípeta × centrífuga**: centrípeta é a resultante para o centro; centrífuga não existe para o observador de fora, é inércia.
- **Energia mecânica × energia total**: com atrito a mecânica diminui; a total se conserva, porque a perda vira calor.
- **Potência × energia**: kW é potência; kWh é energia (3,6·10⁶ J).
- **Quantidade de movimento × energia cinética na colisão**: Q sempre se conserva no sistema isolado; E_c só na elástica.
- **Impulso × trabalho**: impulso é força × tempo (vetor, muda Q); trabalho é força × deslocamento (escalar, muda E_c).
