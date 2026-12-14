---
tema: "fisica/cinematica"
titulo: "Cinemática"
disciplina: "fisica"
paginas: 2.85
secoes: ["fisica/movimento-retilineo-uniforme-mru", "fisica/conceitos-fundamentais-cinematica-escalar", "fisica/mruv-equacao-horaria-espaco-torricelli-graficos", "fisica/cinematica-vetorial-movimento-relativo-referenciais", "fisica/movimento-circular-uniforme-forca-centripeta-transmissao", "fisica/lancamento-obliquo", "fisica/mruv-conceito-aceleracao-equacao-velocidade", "fisica/queda-livre-lancamentos-verticais-vacuo", "fisica/lancamento-horizontal-vacuo"]
---
```mapa
Cinemática
- Conceitos → 1
  - repouso e trajetória dependem do referencial
  - deslocamento × distância !pegadinha
  - Vm inclui as paradas; fator 3,6 !cai
- MRU → 2
  - s = s₀ + v·t
  - encontro: s_A = s_B !cai
- MRUV → 3, 4
  - coeficiente de t² vale a/2 !pegadinha
  - Torricelli quando não há tempo !cai
- Gráficos → 5
  - inclinação e área
- Queda e lançamentos → 6–8
  - no topo v = 0, a = g !pegadinha
  - tempo de queda só depende da altura
  - alcance máximo em 45° !cai
- Vetorial e relativa → 9
  - mesma direção subtrai, oposta soma
  - travessia: t = L / v perpendicular
- Circular → 10
  - ω = 2πf; v = ω·R !decorar
  - eixo: mesma ω; correia: mesma v !cai
```

### Conceitos de base !wide
**Referencial** é o corpo em relação ao qual se diz se algo está em repouso ou em movimento; repouso, movimento e **trajetória são relativos**: o objeto solto de um avião cai em reta vertical para o piloto e em parábola para quem está no solo. **Ponto material** tem dimensões desprezíveis no problema; **corpo extenso** tem tamanho relevante (trem atravessando ponte). **Instante** (t) é a leitura do relógio; **intervalo de tempo** `Δt = t_final − t_inicial`, com relógios sincronizados (se um relógio está 2 min adiantado, desconte antes). **Posição** (s) é a coordenada na trajetória orientada, medida a partir do marco zero. **Deslocamento escalar** `Δs = s_final − s_inicial` pode ser positivo, negativo ou nulo; **distância percorrida** (d) soma todos os trechos e nunca é negativa. Exemplo: sai do km 30, vai ao km 80 e volta ao km 50: Δs = +20 km e d = 50 + 30 = 80 km.

| Fórmula | Variáveis (SI) | Quando usar e exemplo |
|---|---|---|
| `Vm = Δs_total / Δt_total` | Vm: velocidade escalar média (m/s); Δs (m); Δt (s) | viagem inteira, **incluindo as paradas**: 120 km em 2 h rodando + 0,5 h parado → 120/2,5 = 48 km/h |
| km/h ÷ 3,6 = m/s; m/s × 3,6 = km/h | | 72 km/h = 20 m/s; converta antes de usar as fórmulas |

### Movimento retilíneo uniforme (MRU) !cai
MRU é o movimento em linha reta com **velocidade vetorial constante** (não muda módulo, direção nem sentido): a aceleração é **nula** e o móvel percorre deslocamentos iguais em tempos iguais. **Progressivo**: no sentido da trajetória, v > 0, posições crescentes. **Retrógrado**: contra o sentido, v < 0, posições decrescentes. Equação horária `s = s₀ + v·t` (s: posição em m; s₀: posição inicial; v: velocidade em m/s; t em s). **Passagem pela origem**: imponha s = 0 (em s = −25 + 5t, t = 5 s). **Encontro**: s_A = s_B; com s_A = 10 + 5t e s_B = 100 − 10t, 15t = 90 → t = 6 s, em s = 40 m. **Corpos extensos**: para atravessar completamente, a distância soma os comprimentos (trem de 200 m a 20 m/s cruza ponte de 100 m em 300/20 = 15 s).

### MRUV: aceleração e velocidade
O **movimento retilíneo uniformemente variado** (MRUV) é retilíneo (sem aceleração centrípeta) e tem **aceleração escalar constante e não nula**: `a = Δv/Δt`, em m/s². A velocidade varia por igual a cada segundo, por isso os deslocamentos em tempos iguais **não** são iguais. Função da velocidade: `v = v₀ + a·t` (reta em t; partindo do repouso, v₀ = 0 e v = a·t). **Acelerado**: v e a com o **mesmo sinal**, o módulo da velocidade cresce. **Retardado**: sinais **opostos**, o módulo diminui. Logo, a < 0 não garante retardado: v = −20 m/s com a = −4 m/s² é acelerado (o módulo vai a 24, 28 m/s). **Parada e inversão** de sentido: imponha v = 0 (em v = 20 − 5t, para em t = 4 s e depois fica retrógrado). Velocidade em km/h e tempo em s: divida por 3,6 antes.

### MRUV: equações !wide
| Fórmula | Variáveis | Quando usar e exemplo |
|---|---|---|
| `s = s₀ + v₀·t + a·t²/2` | s₀: posição inicial; v₀: velocidade inicial | posição em cada instante. O coeficiente de t² é **a/2**: em s = 20 − 4t + 3t², s₀ = 20 m, v₀ = −4 m/s e a = 2·3 = 6 m/s² |
| `v² = v₀² + 2·a·Δs` (Torricelli) | Δs: deslocamento | **quando o tempo não é dado**: carro a 20 m/s freia com a = −5 m/s² e para (v = 0) em 0 = 400 − 10·Δs → Δs = 40 m |
| `Vm = (v₀ + v)/2` | média aritmética das velocidades | **só no MRUV**: de 10 a 30 m/s, Vm = 20 m/s. Em trechos com velocidades diferentes, use Δs/Δt |

### Gráficos do movimento !wide
| Gráfico | MRU | MRUV | O que se lê |
|---|---|---|---|
| s × t | reta inclinada | parábola: concavidade para cima se a > 0, para baixo se a < 0; no **vértice** a tangente é horizontal, v = 0 e o sentido se inverte | inclinação (tangente) = velocidade |
| v × t | reta horizontal | reta inclinada | inclinação = aceleração; **área = deslocamento** |
| a × t | sobre o eixo (a = 0) | reta horizontal | **área = variação de velocidade** (Δv) |

Áreas acima do eixo do tempo contam positivo; abaixo, negativo. Exemplo: v × t de 0 a 10 m/s em 4 s tem área 4·10/2 = 20 m.

### Queda livre e lançamento vertical
No vácuo, todo corpo cai com a mesma aceleração **g ≈ 9,8 m/s² (usa-se 10)**, qualquer que seja a massa. **Queda livre** (parte do repouso): `v = g·t`, `h = g·t²/2`, `v² = 2·g·h`. Com g = 10, as alturas caídas ao fim de 1, 2, 3 e 4 s são 5, 20, 45 e 80 m (distâncias em cada segundo na razão 1 : 3 : 5 : 7); de 45 m, cai em 3 s e chega a 30 m/s. **Lançamento para cima** com v₀: `t_subida = v₀/g`, `H = v₀²/(2g)`, tempo total no ar `2·v₀/g` (subida e descida iguais, volta com a mesma velocidade em módulo). Exemplo: v₀ = 30 m/s → sobe 3 s, H = 45 m, 6 s no ar. **No topo, v = 0, mas a aceleração continua g**. **Lançamento para baixo**: acelerado, `v = v₀ + g·t`, `h = v₀·t + g·t²/2` (o tempo sai de equação do 2º grau). Escolha o sentido positivo e mantenha-o: eixo para cima, a = −g; para baixo, a = +g.

### Lançamento horizontal
São dois movimentos **independentes**: MRU na horizontal (aceleração nula, vₓ = v₀) e queda livre na vertical (aceleração g); a trajetória é uma **parábola**. `t = √(2h/g)` (h: altura de queda, m) **não depende de v₀**: corpos lançados da mesma altura com velocidades ou massas diferentes chegam juntos. Alcance `A = v₀·t`. Velocidade no impacto `v = √(v₀² + (g·t)²)`, e o ângulo θ entre a velocidade e o solo (a horizontal) sai de tg θ = v_y/vₓ. Exemplo: de 80 m com v₀ = 30 m/s: t = √16 = 4 s, A = 120 m, v_y = 40 m/s, v = 50 m/s.

### Lançamento oblíquo !cai
Decomponha: `v₀ₓ = v₀·cos θ` (horizontal, MRU, nunca muda) e `v₀y = v₀·sen θ` (vertical, MRUV com −g, subida e descida simétricas). Tempo de voo (volta ao nível de saída) `T = 2·v₀y/g`; altura máxima `H = v₀y²/(2g)`; alcance `A = v₀ₓ·T`. **No topo**: v_y = 0, a velocidade vale v₀ₓ (não é zero) e a aceleração continua g para baixo. Alcance **máximo em 45°**; ângulos **complementares** (30° e 60°) dão o mesmo alcance, mas o maior ângulo sobe mais e fica mais tempo no ar. Exemplo: v₀ = 50 m/s a 37° (sen = 0,6; cos = 0,8): v₀ₓ = 40, v₀y = 30 m/s, T = 6 s, H = 45 m, A = 240 m. Se o alvo está em outro nível, o tempo sai de `y = v₀y·t − g·t²/2` (2º grau).

### Cinemática vetorial e movimento relativo
Grandeza vetorial exige módulo, direção e sentido. O módulo da **soma de dois vetores** fica entre a diferença dos módulos (sentidos opostos) e a soma deles (mesmo sentido); perpendiculares somam por Pitágoras (3 e 4 dão 5). **Deslocamento vetorial** é o segmento do início ao fim; seu módulo é **menor ou igual à distância** percorrida. **Velocidade vetorial média** = deslocamento ÷ Δt (pode ser menor que a escalar média). Com velocidade escalar constante numa **curva** há aceleração (a direção muda); só no movimento retilíneo v constante implica a = 0. **Velocidade relativa** `v_AB = v_A − v_B` (vetorial): mesma direção e sentido, **subtrai** (60 e 80 km/h → 20 km/h); sentidos opostos, **soma** (140 km/h); perpendiculares, **Pitágoras**. **Barco e rio**: o tempo de travessia é `t = largura / v_perpendicular`; a correnteza só arrasta o barco rio abaixo. Barco a 4 m/s apontado perpendicularmente, correnteza 3 m/s, rio de 100 m: t = 25 s, arrasto 75 m, velocidade resultante 5 m/s. O menor tempo é com o barco apontado perpendicularmente. **Referencial inercial**: sem aceleração (solo, veículo em MRU); **não inercial**: acelerado (freando, em curva), onde aparecem **forças de inércia**: forças aparentes, sem corpo que as exerça, que só o observador acelerado sente (o passageiro do ônibus que freia parece empurrado para a frente; para quem está na calçada, ele só continua em movimento).

### Movimento circular uniforme (MCU) e transmissão !cai !wide
No MCU o módulo da velocidade é constante, mas a **direção muda**: a aceleração **não é nula**, é **centrípeta**, aponta para o centro.

| Fórmula | Variáveis (SI) | Quando usar |
|---|---|---|
| `f = 1/T`; `f = rpm/60` | T: período (s); f: frequência (Hz) | converta rpm em Hz antes de tudo |
| `ω = 2π/T = 2π·f` | ω: velocidade angular (rad/s); 1 volta = 2π rad | rapidez de giro, igual para todos os pontos do corpo |
| `v = ω·R` | v: velocidade linear (m/s); R: raio (m) | ponto mais longe do centro anda mais rápido |
| `a_c = v²/R = ω²·R` | a_c: aceleração centrípeta (m/s²) | dobrar v quadruplica a_c |
| `F_c = m·v²/R` | m: massa (kg); F_c (N) | é a **resultante** das forças na direção do centro, não uma força extra |

Exemplo: 120 rpm → f = 2 Hz, T = 0,5 s, ω = 4π rad/s; a R = 0,5 m, v = 2π ≈ 6,3 m/s. Carro de 1000 kg a 20 m/s em curva de 50 m: F_c = 1000·400/50 = 8000 N. **Transmissão**: no **mesmo eixo**, mesma ω; por **correia ou contato**, mesma v (`ω₁·R₁ = ω₂·R₂`), e a roda maior gira mais devagar: polia de 10 cm a 300 rpm move outra de 30 cm a 100 rpm.

> [!foco] Antes da conta, o modelo
> Classifique primeiro: velocidade constante em reta (MRU), aceleração constante em reta (MRUV), queda ou lançamento (separe horizontal e vertical) ou giro (MCU). Depois escolha a equação pelo dado que falta: sem tempo, Torricelli; com rpm, converta para Hz.

### Não confunda
- **Retrógrado × retardado**: retrógrado é o sentido (v < 0); retardado é o módulo da velocidade diminuindo (v e a com sinais opostos). O MRU nunca é acelerado nem retardado.
- **Deslocamento × distância**: deslocamento é a variação líquida de posição (pode ser zero); distância soma todos os trechos.
- **Coeficiente de t² × aceleração**: o coeficiente vale a/2; multiplique por 2.
- **Velocidade média geral × do MRUV**: Δs/Δt vale sempre; (v₀ + v)/2 só no MRUV.
- **Topo do lançamento**: a velocidade vertical é zero; a aceleração continua g. No oblíquo, a velocidade total no topo é v₀ₓ.
- **Tempo × alcance no lançamento horizontal**: o tempo depende só da altura; o alcance depende de v₀ e da altura.
- **Mesmo eixo × correia**: eixo comum iguala ω; correia ou engrenagem em contato iguala v.
- **Referencial em movimento × não inercial**: referencial em MRU é inercial; só a aceleração o torna não inercial.
