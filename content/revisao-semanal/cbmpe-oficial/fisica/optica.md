---
tema: "fisica/optica"
titulo: "Óptica geométrica"
disciplina: "fisica"
paginas: 1.55
secoes: ["fisica/optica-geometrica-espelhos-refracao-lentes-instrumentos"]
---
```mapa
Óptica geométrica
- Princípios → 1
  - propagação retilínea, independência, reversibilidade
  - real: raios se cruzam; virtual: prolongamentos
- Espelhos → 2, 3
  - plano: virtual, direita, igual, enantiomorfa !cai
  - convexo: sempre virtual, direita, menor !cai
  - Gauss: 1/f = 1/p + 1/p' !decorar
- Refração → 4
  - Snell: n₁·sen θ₁ = n₂·sen θ₂ !cai
  - reflexão total: do mais para o menos refringente !pegadinha
- Lentes → 5
  - bordas finas convergem só se n_lente > n_meio !pegadinha
  - V = 1/f em dioptrias; justapostas somam
- Instrumentos e olho → 6
  - miopia: divergente; hipermetropia: convergente !cai
```

### Princípios e imagens
Em meio homogêneo e transparente a luz anda em **linha reta**; raios que se cruzam seguem **independentes**; o caminho é **reversível**. Fonte puntiforme dá só **sombra**; extensa, sombra e **penumbra**. Com o Sol, altura/sombra é igual para todos: vara de 1,5 m com sombra de 2 m → prédio com sombra de 40 m tem 30 m. **Câmara escura**: imagem real e invertida, `o/i = p/p'` (alturas; distâncias ao orifício).

### Reflexão e espelho plano !cai
Ângulos medidos a partir da **normal**; `r = i`. Imagem no espelho plano: **virtual, direita, do mesmo tamanho, simétrica** (`p' = −p`) e **enantiomorfa** (não sobreponível, como mão direita e esquerda). Andando a 1,5 m/s rumo ao espelho, a pessoa se aproxima da imagem a 3,0 m/s. Espelho que gira α faz o refletido girar **2α**. Corpo inteiro: espelho com **metade da altura** da pessoa. Dois espelhos em ângulo θ: `N = 360°/θ − 1` imagens (90° → 3).

### Espelhos esféricos
`f = R/2` (R raio de curvatura; o foco F fica no meio entre o centro de curvatura C e o vértice, e C está a 2f do vértice: é o **ponto antiprincipal** do espelho, onde objeto e imagem coincidem em tamanho). **Côncavo** (f > 0): objeto além de C dá imagem real, invertida e menor; sobre C, real, invertida e igual; entre C e F, real, invertida e **maior**; sobre F, imagem imprópria (raios saem paralelos); entre F e o vértice, **virtual, direita e maior**. **Convexo** (f < 0): sempre **virtual, direita e menor** (retrovisor externo: campo visual amplo).

### Quadro: Gauss, aumento e vergência (espelhos e lentes)
| Fórmula | Variáveis e sinais | Exemplo |
|---|---|---|
| `1/f = 1/p + 1/p'` | f distância focal, p do objeto, p' da imagem. f > 0 côncavo e convergente; f < 0 convexo e divergente. p' > 0 imagem real; p' < 0 virtual | côncavo R = 40 cm (f = 20), objeto a 30 cm: 1/p' = 1/20 − 1/30 → p' = +60 cm, real |
| `A = i/o = −p'/p` | i e o alturas da imagem e do objeto; A > 0 direita, A < 0 invertida | A = −60/30 = −2: invertida, 2 vezes maior |
| `V = 1/f` | vergência em dioptrias (di), f **em metros**; justapostas: `V = V₁ + V₂` | f = 25 cm → +4 di; com outra de −2 di → +2 di |

### Refração !wide
Índice `n = c/v` (c = 3,0·10⁸ m/s no vácuo, v no meio; n ≥ 1): água 1,33; vidro 1,5. A **frequência não muda**; v e λ mudam. **Snell-Descartes**: `n₁·sen θ₁ = n₂·sen θ₂` (ângulos com a normal). Indo para meio **mais** refringente, o raio **se aproxima** da normal; para meio menos refringente, se afasta. Ex.: do ar ao vidro a 60° → sen θ₂ = 0,866/1,5 = 0,577 → θ₂ ≈ 35°. **Ângulo limite** `sen L = n_menor/n_maior` (vidro → ar: L ≈ 42°). **Reflexão total** exige as duas condições: luz indo do meio **mais** para o **menos** refringente **e** incidência maior que L (fibra óptica, miragem). **Dioptro plano** (dois meios separados por superfície plana, olhando quase na vertical): `p'/p = n_obs/n_obj`, com p a profundidade real, p' a aparente, n_obs o índice do meio do observador e n_obj o do meio do objeto; peixe a 40 cm visto do ar parece a 40·1/(4/3) = 30 cm. No **prisma**, o violeta (maior n) desvia mais e o vermelho, menos.

### Lentes esféricas !wide
**Bordas finas** (biconvexa, plano-convexa) são convergentes e **bordas grossas** (bicôncava, plano-côncava) são divergentes **quando n_lente > n_meio** (vidro no ar); numa bolha de ar dentro da água, inverte. **Convergente**: mesmas regras do côncavo, mas a imagem real fica do **lado oposto** ao objeto (o **ponto antiprincipal** fica a 2f da lente; p > 2f: real, invertida, menor, como na câmera; p = 2f: real, invertida, igual; entre f e 2f: real, invertida, maior, como no projetor; p < f: virtual, direita, maior). **Divergente**: sempre virtual, direita e menor.

### Instrumentos e olho humano !cai !wide
| Instrumento | Como funciona |
|---|---|
| Lupa | **lente convergente** com o objeto entre o foco e a lente: imagem virtual, direita, maior. Aumento `A = 1 + 25/f` (f em cm), em que 25 cm é o **ponto próximo** do olho normal (menor distância de visão nítida), onde se forma a imagem: f = 5 cm → 6× |
| Microscópio | objetiva e ocular convergentes; `A = A_objetiva × A_ocular` (10 × 5 = 50×) |
| Luneta | aumento angular `G = f_ob/f_oc`, com f_ob a distância focal da **objetiva** (lente voltada para o objeto distante, f grande) e f_oc a da **ocular** (lente junto ao olho, f pequena): 100 cm e 5 cm → 20×; comprimento ≈ f_ob + f_oc |

**Olho**: cristalino é lente de foco variável (**acomodação**); retina recebe imagem real, invertida e menor. Olho normal: ponto remoto no infinito, próximo ≈ 25 cm. **Miopia**: imagem **antes** da retina, não vê de longe, lente **divergente** com `f = −(ponto remoto)`: enxerga até 50 cm → f = −0,50 m, V = −2 di. **Hipermetropia**: imagem **depois** da retina, não vê de perto, lente **convergente**: ponto próximo 50 cm, ler a 25 cm → 1/f = 1/25 − 1/50 → f = +50 cm, V = +2 di. **Presbiopia** (idade): convergente. **Astigmatismo**: lente cilíndrica.

### Não confunda
- **Imagem real × virtual**: real é formada por raios que se cruzam e pode ser projetada; virtual, por prolongamentos, e não pode.
- **Côncavo × convexo**: o côncavo (f > 0) dá imagem real e invertida com objeto além do foco e virtual, direita e maior entre o foco e o espelho; o convexo (f < 0) dá sempre virtual, direita e menor.
- **Reflexão total × refração rasante**: com incidência igual a L o refratado sai rasante; só acima de L há reflexão total, e só indo do meio mais para o menos refringente.
- **Miopia × hipermetropia**: o míope não vê de longe e usa divergente (grau negativo); o hipermétrope não vê de perto e usa convergente (grau positivo).
