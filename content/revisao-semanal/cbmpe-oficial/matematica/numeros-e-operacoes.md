---
tema: "matematica/numeros-e-operacoes"
titulo: "Números e operações"
disciplina: "matematica"
paginas: 1.4
secoes: ["matematica/divisibilidade-mmc-mdc", "matematica/fracoes", "matematica/operacoes-fundamentais", "matematica/conjuntos-numericos", "matematica/potenciacao-radiciacao", "matematica/expressoes-numericas-problemas", "matematica/potencias-de-dez-notacao-cientifica", "matematica/dizimas-periodicas"]
---
```mapa
Números e operações
- Divisibilidade → 1, 2
  - 3 e 9: soma dos algarismos
  - MDC reparte; MMC reencontra !cai
- Expressões → 3, 4
  - × e ÷ na ordem em que aparecem
  - −3² = −9 !pegadinha
- Frações e conjuntos → 5, 6
  - fração do resto !pegadinha
  - irracional não é fechado
- Potências → 7
  - expoente não se distribui na soma
  - 1 ≤ coeficiente < 10
- Dízimas → 8
  - um 9 por algarismo do período
  - 0,999… = 1
```

### Divisibilidade e primos
Divisível = resto zero. Por **2**: termina em par; por **3** ou **9**: soma dos algarismos divisível por 3 ou 9; por **4**: os dois últimos algarismos; por **8**: os três últimos; por **5**: termina em 0 ou 5. Divisor composto: combine fatores **primos entre si** (6 = 2·3, 12 = 3·4); ser divisível por 4 e por 6 não garante 24 (36). **Primo** tem só dois divisores, 1 e ele; 1 não é primo; 2 é o único primo par. Teste dividindo pelos primos até √n (97 é primo). **Quadrado perfeito** só termina em 0, 1, 4, 5, 6 ou 9 (2.023 não é).

### Divisores, MDC e MMC !cai
**Nº de divisores**: fatore e multiplique os expoentes + 1 (360 = 2³·3²·5: 4·3·2 = 24). **MDC** (máximo divisor comum): primos **comuns**, **menor** expoente; reparte no maior pedaço sem sobra. **MMC** (mínimo múltiplo comum): **todos** os primos, **maior** expoente; marca o reencontro. 24 = 2³·3 e 36 = 2²·3²: MDC 12 (fitas de 24 m e 36 m em pedaços de 12 m); MMC 72 (alarmes de 24 e 36 min coincidem após 72 min). Só para **dois** números: MDC·MMC = produto (12·72 = 24·36).

### Operações e expressões !cai !wide
Adição e multiplicação são **comutativas** e **associativas**; subtração e divisão não. Neutros: 0 na soma, 1 no produto; 0 anula o produto. Sinais em × e ÷: iguais dão +, diferentes dão −. **Divisão inteira** `D = d·q + r` (D dividendo, d divisor, q quociente, r resto), com 0 ≤ r < d: maior resto = d − 1; dividir por zero é indefinido; bloco menor que o divisor põe zero no quociente. No sistema decimal, o valor do algarismo depende da posição. **Ordem**: parênteses → colchetes → chaves (de dentro para fora); potências e raízes; × e ÷ **na ordem em que aparecem** (48 ÷ 8·2 = 12); + e −. A barra de fração agrupa numerador e denominador; −(6 − 11) = 5. **(−3)² = 9, mas −3² = −9**. Ex.: 100 − {4 + [3·(7 − 2) + 6²] ÷ 3} = 100 − 21 = 79.

### Situações-problema !cai !wide
Ponha os dados na mesma unidade e confira se a resposta faz sentido. **Maioria absoluta** = primeiro inteiro maior que a metade do total de membros (21 → 11; 40 → 21). **Postes**: trecho aberto = intervalos + 1 (40 m a cada 5 m: 9); contorno fechado = intervalos. **De trás para a frente**: operações inversas na ordem contrária (somei 7, × 4, −10, deu 62: 72 ÷ 4 − 7 = 11). **União**: `n(A ∪ B) = n(A) + n(B) − n(A ∩ B)` (n = nº de elementos); comece pela interseção (30 + 25 − 10 = 45).

### Frações
Equivalentes: 1/2 = 4/8; simplificar divide os dois termos (18/24 = 3/4). Somar: iguale denominadores pelo MMC (1/4 + 1/6 = 5/12). Multiplicar: em linha (2/3·9/10 = 3/5). Dividir: pela inversa (3/4 ÷ 1/2 = 3/2). "**De**" multiplica (2/5 de 60 = 24); todo = parte ÷ fração (3/7 valem 21 → 49). Complementar de 3/8: 5/8. Mesmo numerador: menor denominador, maior fração. **Fração do resto**: gastou 1/3 e 1/4 do resto → sobra 2/3·3/4 = 1/2.

### Conjuntos numéricos
ℕ = {0, 1, 2, …} (ℕ* sem zero) ⊂ ℤ (com negativos) ⊂ ℚ (p/q, q ≠ 0: decimais exatos e dízimas periódicas) ⊂ ℝ ⊂ ℂ (a + bi, i² = −1). **Irracionais** (I): decimais infinitos não periódicos (√2, π); √9 = 3 é racional. ℝ = ℚ ∪ I e ℚ ∩ I = ∅. **Fechado** = operar e continuar no conjunto: ℕ falha na subtração; I falha nas quatro ((5 + √2) + (5 − √2) = 10); ℝ é fechado nas quatro (divisor ≠ 0). Um contraexemplo basta.

### Potências, raízes e notação científica !wide
Para a ≠ 0: `a⁰ = 1`, `a⁻ⁿ = 1/aⁿ`. Mesma base: produto soma expoentes, quociente subtrai, potência de potência multiplica ((2²)³ = 2⁶). (a + b)² ≠ a² + b². `ⁿ√(aᵐ) = a^(m/n)` (8^(2/3) = 4); mesmo índice multiplica radicandos (√2·√8 = 4); só radicais **semelhantes** (mesmo índice e radicando) se somam (3√2 + 5√2 = 8√2); fator sai da raiz: √50 = 5√2. **Racionalizar** (tirar a raiz do denominador): 6/√3 = 2√3; com soma, use o conjugado: 1/(√5 − 1) = (√5 + 1)/4. **Notação científica** `a·10ⁿ`, **1 ≤ a < 10**: 45.000 = 4,5·10⁴; 0,00072 = 7,2·10⁻⁴; 10⁰ = 1. Vírgula para a esquerda: expoente +1; para a direita: −1. Produto: multiplica coeficientes e soma expoentes ((3·10⁴)·(4·10⁻⁶) = 1,2·10⁻¹).

### Dízimas periódicas !wide
São racionais e têm **fração geratriz**. **Simples** (período logo após a vírgula): período sobre um 9 por algarismo: 0,4545… = 45/99 = 5/11. **Composta** (há anteperíodo, parte que não se repete): numerador = número formado pelo anteperíodo seguido do período, menos o anteperíodo; denominador = um 9 por algarismo do período e um 0 por algarismo do anteperíodo: 0,1666… = (16 − 1)/90 = 1/6; 0,2353535… = (235 − 2)/990. 2,333… = 7/3; 0,999… = 1. Para somar dízimas, converta em frações.

### Não confunda
- **MDC × MMC**: MDC, primos comuns com menor expoente (repartir); MMC, todos com maior expoente (reencontro).
- **−3² × (−3)²**: sem parêntese, −9; com parêntese, 9.
- **× × ÷ na expressão**: mesma prioridade, na ordem em que aparecem.
- **Fração do total × do resto**: a segunda incide sobre o que sobrou.
- **Trecho aberto × fechado**: aberto tem um poste a mais que intervalos; fechado, igual.
- **Dízima periódica × não periódica**: periódica é racional; infinita não periódica é irracional.
