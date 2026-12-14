---
tema: "matematica/trigonometria"
titulo: "Trigonometria"
disciplina: "matematica"
paginas: 1.15
secoes: ["matematica/inequacoes-trigonometricas", "matematica/funcoes-trigonometricas", "matematica/identidades-trigonometricas", "matematica/ciclo-trigonometrico", "matematica/equacoes-trigonometricas", "matematica/razoes-trigonometricas", "matematica/leis-senos-cossenos"]
---
```mapa
Trigonometria
- Triângulo → 1, 2
  - seno = oposto ÷ hipotenusa !decorar
  - lei dos cossenos: dois lados e o ângulo entre eles !cai
- Ciclo → 3
  - ponto (cos α, sen α)
  - sinais: seno I e II; cosseno I e IV !pegadinha
- Identidades → 4
  - sen² + cos² = 1 !cai
  - sen(a + b) ≠ sen a + sen b !pegadinha
- Funções → 5
  - período 2π/│b│
  - tangente: período π
- Equações e inequações → 6
  - senos iguais: côngruos ou suplementares
  - argumento 2x: amplie o intervalo
```

### Razões no triângulo retângulo
Hipotenusa: oposta ao ângulo reto, o maior lado. `sen α = oposto/hipotenusa`, `cos α = adjacente/hipotenusa`, `tg α = oposto/adjacente = sen α/cos α`; as razões dependem só do ângulo. Com hipotenusa a: oposto = a·sen α, adjacente = a·cos α. sen α = cos(90° − α). **Notáveis**: sen 30° = 1/2, sen 45° = √2/2, sen 60° = √3/2 (cossenos na ordem inversa); tg 30° = √3/3, tg 45° = 1, tg 60° = √3. **180° = π rad** (graus × π/180); arco `s = r·θ` (θ em rad). Inclinação em % é a **tangente** (100% = 45°, não 100°).

### Leis dos senos e dos cossenos
Lado a é oposto ao ângulo A. **Cossenos** (dois lados e o ângulo entre eles, ou três lados): `a² = b² + c² − 2bc·cos A`; com A = 90°, vira Pitágoras. Ex.: b = 3, c = 5, A = 60°: a² = 9 + 25 − 15 = 19. **Senos** (lado e ângulo oposto conhecidos): `a/sen A = b/sen B = c/sen C = 2R` (R raio da circunscrita). **Área** = `(1/2)·a·b·sen θ` (θ entre a e b). sen 120° = sen 60°, mas cos 120° = −cos 60°.

### Ciclo trigonométrico !wide
No ciclo de raio 1, o arco α leva ao ponto **(cos α, sen α)**: cosseno no eixo horizontal, seno no vertical. **Côngruos** diferem por voltas (360° ou 2π): 1.110° = 3·360° + 30°, côngruo de 30°; negativo: some voltas. **Sinais**: seno + em I e II; cosseno + em I e IV; tangente + em I e III. **Redução ao 1º quadrante** (arco de referência até o eixo horizontal): II, 180° − α; III, α − 180°; IV, 360° − α; o sinal vem do quadrante original (sen 150° = sen 30° = 1/2; cos 240° = −cos 60° = −1/2). Cosseno é **par** (cos(−x) = cos x); seno e tangente são **ímpares**. **Secante** = 1/cos; **cossecante** = 1/sen.

### Identidades !cai !wide
**Fundamental**: `sen² x + cos² x = 1`; `sec² x = 1 + tg² x`. Ao extrair raiz, o **quadrante** dá o sinal (sen x = 3/5 no II: cos x = −4/5). **Soma**: `sen(a ± b) = sen a·cos b ± cos a·sen b`; `cos(a ± b) = cos a·cos b ∓ sen a·sen b` (o sinal se inverte); sen(a + b) **não** é sen a + sen b. **Dobro**: `sen 2x = 2·sen x·cos x`; `cos 2x = cos² x − sen² x = 2cos² x − 1 = 1 − 2sen² x`. **Metade**: `sen²(x/2) = (1 − cos x)/2` e `cos²(x/2) = (1 + cos x)/2`, sinal pelo quadrante de x/2.

### Funções trigonométricas !wide
sen e cos: imagem [−1, 1], período 2π; tg: imagem ℝ, período π (180°), não existe em π/2 + kπ (90°, 270°…). Em `f(x) = d + a·sen(bx + c)`: **amplitude** │a│; **período** `2π/│b│` (tangente: π/│b│); **frequência** = 1/período (Hz se t em s); **deslocamento horizontal** −c/b (fatore b antes); **linha média** y = d; **imagem** [d − │a│, d + │a│]. Ex.: f(x) = 3 + 2·sen 4x: imagem [1, 5], período π/2. Máximo de `a·sen u + b·cos u` é √(a² + b²). **Arco-seno**: arcsen y é o ângulo entre −π/2 e π/2 cujo seno é y; nesse intervalo o cosseno é ≥ 0 (arcsen 1/2 = π/6).

### Equações e inequações !cai !wide
**Senos iguais**: arcos côngruos ou **suplementares**, x = β + 2kπ ou x = π − β + 2kπ (sen x = 1/2: π/6 ou 5π/6). **Cossenos iguais**: côngruos ou **opostos**, x = ±β + 2kπ. **Tangentes iguais**: x = β + kπ. sen e cos só valem de −1 a 1. Arco múltiplo: divida também o termo com k (sen 2x = 0 → x = kπ/2). Nunca divida por razão que pode ser zero. **Inequações**: a fronteira vem da equação; no ciclo, **sen x > a** = pontos acima da reta y = a; **cos x > a** = à direita de x = a; tangente nunca inclui π/2 + kπ. Com ≥ ou ≤ os extremos entram (menos nas assíntotas). Solução geral: + 2kπ (seno, cosseno) ou + kπ (tangente); argumento 2x: amplie o intervalo (0 ≤ 2x < 4π) antes de dividir. Ex.: sen x ≥ 1/2 em [0, 2π): π/6 ≤ x ≤ 5π/6.

### Não confunda
- **Seno × cosseno no ciclo**: seno é a ordenada (eixo vertical); cosseno, a abscissa (horizontal).
- **Senos iguais × cossenos iguais**: suplementares (π − β) × opostos (−β).
- **sen(a + b) × sen a + sen b**: o primeiro abre em sen a·cos b + cos a·sen b.
- **Lei dos senos × dos cossenos**: par lado e ângulo oposto × dois lados e o ângulo entre eles.
