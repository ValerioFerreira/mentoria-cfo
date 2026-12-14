---
tema: "estatistica/contagem-probabilidade"
titulo: "Análise combinatória e probabilidade"
disciplina: "estatistica"
paginas: 2.4
secoes: ["estatistica/probabilidade-condicional", "estatistica/permutacoes-especiais-arranjos-combinacoes", "estatistica/combinacoes-simples-completas-equacoes-lineares", "estatistica/evento-complementar-axiomas", "estatistica/frequencia-relativa-probabilidade-uniao-eventos", "estatistica/probabilidade-total-bayes", "estatistica/principios-fundamentais-contagem-casa-pombos", "estatistica/fatorial-permutacoes-simples-restricoes", "estatistica/particoes-conjuntos-lemas-kaplansky", "estatistica/probabilidade-classica"]
---
```mapa
Contagem e probabilidade
- Princípios → 1
  - "e" multiplica; "ou" soma
  - pior cenário + 1 (casa dos pombos)
- Permutações → 2, 3
  - bloco: (n − j + 1)!·j! !cai
  - circular (n − 1)!; repetição divide
- Arranjo × combinação → 4, 5
  - troque dois: mudou, arranjo !cai
  - divisórias: C(n − 1 + p, p)
- Probabilidade básica → 6, 7
  - favoráveis ÷ possíveis
  - pelo menos um = 1 − nenhum !cai
- Condicional → 8
  - o denominador é a condição !pegadinha
  - excludente não é independente !pegadinha
- Total e Bayes → 9
  - média ponderada dos cenários
  - doença rara: positivo engana !cai
```

### Princípios de contagem
**Princípio multiplicativo** (etapas ligadas por "e"): multiplicam-se as opções de cada etapa; comece pelas posições com restrição. **Princípio aditivo** (alternativas excludentes ligadas por "ou"): somam-se as opções. **Número de divisores positivos**: fatore N em primos e multiplique os expoentes acrescidos de 1: 72 = 2³·3² tem (3 + 1)(2 + 1) = 12 divisores; para divisores pares, o expoente do 2 começa em 1: 3·3 = 9. **Casa dos pombos**: monte o pior cenário e some 1; para garantir k objetos num mesmo compartimento entre m, são necessários `m·(k − 1) + 1` objetos (3 cartas do mesmo naipe entre 4 naipes: 4·2 + 1 = 9). **Torneios** com N participantes: mata-mata tem N − 1 jogos; turno único (todos contra todos) tem `N·(N − 1)/2` (8 times: 7 e 28).

### Fatorial e permutação simples
`n! = n·(n − 1)·…·1`, com **0! = 1** e 1! = 1. O fatorial **não** se distribui: (2 + 3)! ≠ 2! + 3!. Para simplificar, abra o maior até igualar o menor: 7!/5! = 7·6 = 42. **Permutação simples** de n elementos distintos: `Pₙ = n!` (anagramas de AMOR: 24). Restrições: p elementos em **lugares fixos** saem da conta, `(n − p)!`; j elementos **juntos** viram um bloco, `(n − j + 1)!·j!` (o j! troca a ordem interna); **separados** = total − juntos. Exemplo com 5 pessoas e 2 que querem ficar juntas: 4!·2! = 48; separadas: 120 − 48 = 72.

### Permutações especiais !wide
| Caso | Fórmula | Exemplo |
|---|---|---|
| com repetição (elementos idênticos) | `n!/(m₁!·m₂!·…)`, m = quantas vezes cada um se repete | ARARA: 5!/(3!·2!) = 10 |
| circular (mesa redonda) | `PCₙ = (n − 1)!`: fixa-se um elemento para anular as rotações | 5 pessoas: 4! = 24 |
| k elementos em ordem prefixada, sem precisar estar juntos | `n!/k!` | 5 pessoas, A antes de B antes de C: 120/6 = 20 |
| desarranjo (permutação caótica: nenhum no lugar original) | decore D₂ = 1, D₃ = 2, D₄ = 9, D₅ = 44 | 4 cartas, nenhuma no envelope certo: 9 |

Círculo com grupos alternados (homens e mulheres): ponha o primeiro grupo em círculo, (n − 1)!, e permute o outro nos espaços, n!: 3 casais alternados: 2!·3! = 12.

### Arranjo e combinação !cai
**Arranjo** `A(n, k) = n!/(n − k)!`: a ordem importa (cargos, senhas, pódios). **Combinação** `C(n, k) = n!/[k!·(n − k)!]`: a ordem não importa (equipes, comissões); é o arranjo dividido por k!. **Teste**: troque dois escolhidos de lugar; se o resultado muda, é arranjo; se não, combinação. Entre 10 pessoas: presidente e vice, A(10, 2) = 90; dupla, C(10, 2) = 45. **Arranjo com reposição** (repete elementos): `nᵏ` (senhas de 4 dígitos: 10⁴). **Simetria**: C(n, k) = C(n, n − k) (C(20, 18) = C(20, 2) = 190). **"Pelo menos um"** numa comissão: total − comissões sem nenhum. **Triângulo de Pascal**: linha n tem os C(n, k); a soma da linha é `2ⁿ`; **Stifel**: `C(n, k) + C(n, k + 1) = C(n + 1, k + 1)` (dois vizinhos somam o de baixo do segundo).

### Repetições, partições e não vizinhos !wide
**Combinação completa** (escolher p itens entre n tipos, podendo repetir): `CR(n, p) = C(n − 1 + p, p)`, pelo método das divisórias (p bolas idênticas e n − 1 traços). 5 picolés de 3 sabores: C(7, 5) = 21. **Equação** `x₁ + … + xₙ = p`: soluções inteiras **não negativas** (xᵢ ≥ 0) = C(n − 1 + p, p); **positivas** (xᵢ ≥ 1) = `C(p − 1, n − 1)` (tira 1 de cada). x + y + z = 5: 21 não negativas; 6 positivas. **Partição** de um conjunto (todos os elementos distribuídos em grupos, sem sobra): grupos com funções distintas, `n!/(p₁!·p₂!·…)`; grupos iguais sem nome, divida também por m! (m = número de grupos de mesmo tamanho). 6 pessoas em 3 duplas: 6!/(2!·2!·2!) = 90 com tarefas distintas; 90/3! = 15 sem. **Lemas de Kaplansky** (escolher p de n sem dois vizinhos): em **fila**, `C(n − p + 1, p)` (os p escolhidos vão nos n − p + 1 espaços entre os não escolhidos); em **círculo** (primeiro e último vizinhos), `[n/(n − p)]·C(n − p, p)`, sempre menor. n = 5, p = 2: fila 6, círculo 5. Em fila, se p > (n + 1)/2, não há jeito.

### Probabilidade clássica e axiomas !cai
**Experimento aleatório**: resultado incerto, possibilidades conhecidas. **Espaço amostral** U: todos os resultados (cada um é um ponto amostral); **evento**: subconjunto de U (certo = U, probabilidade 1; impossível = ∅, probabilidade 0; elementar = um só ponto). **Definição clássica** (casos equiprováveis): `P(A) = n(A)/n(U)`, favoráveis ÷ possíveis. Dois dados: 36 resultados; soma 7 é a mais provável, 6/36. Em comissões use C(n, k); em filas e cargos, A(n, k). **Axiomas**: (1) P(A) ≥ 0; (2) P(U) = 1; (3) se A e B são excludentes, P(A ∪ B) = P(A) + P(B). Decorrem: P(∅) = 0, 0 ≤ P(A) ≤ 1 e, se A ⊂ B, P(A) ≤ P(B). Valores só formam probabilidade se forem não negativos e somarem 1 (dado em que P(k) é proporcional a k: c·21 = 1, c = 1/21). A clássica é caso particular da axiomática. **Frequência relativa** `f = n/N` (ocorrências ÷ repetições) aproxima a probabilidade com muitas repetições.

### Complementar e união
`P(A') = 1 − P(A)`. **Pelo menos um** = 1 − P(nenhum): 3 moedas, ao menos uma cara = 1 − 1/8 = 7/8. **De Morgan**: `(A ∪ B)' = A' ∩ B'` (negar "A ou B" dá "nem A nem B") e `(A ∩ B)' = A' ∪ B'`. **União** ("A ou B"): `P(A ∪ B) = P(A) + P(B) − P(A ∩ B)`; excludentes (interseção vazia): basta somar. Três eventos: some os três, subtraia as três interseções duas a duas e some de volta a tripla. Exemplo: 60% leem X, 50% Y, 30% os dois → 80% leem algum, 20% nenhum.

### Condicional e independência !cai !wide
| Regra | Fórmula | Ideia |
|---|---|---|
| condicional | `P(A∣B) = P(A ∩ B)/P(B)` | B vira o novo espaço amostral; em geral P(A∣B) ≠ P(B∣A) |
| multiplicação | `P(A ∩ B) = P(A)·P(B∣A)` | sem reposição a urna muda: 3 vermelhas e 2 azuis, duas vermelhas = 3/5·2/4 = 3/10 |
| independência | `P(A ∩ B) = P(A)·P(B)` ⇔ P(A∣B) = P(A) | se A e B são independentes, A' e B, A e B', A' e B' também são |
| pelo menos um (independentes) | `1 − P(A')·P(B')·…` | três tiros de 50%: 1 − 0,5³ = 0,875 |

Com reposição, as retiradas são independentes; sem reposição, dependentes. **Excludentes** (não ocorrem juntos) com probabilidade positiva **nunca** são independentes: a interseção vale 0, e o produto não. Em tabela, o denominador da condicional é o total da linha ou coluna dada.

### Probabilidade total e Bayes
**Partição**: cenários B₁, B₂, … excludentes cuja união é todo o espaço (suas probabilidades somam 1). **Probabilidade total**: `P(A) = Σ P(Bᵢ)·P(A|Bᵢ)`, média ponderada das condicionais. **Bayes** inverte a condicional: `P(Bᵢ|A) = P(Bᵢ)·P(A|Bᵢ)/P(A)`. P(Bᵢ) é a probabilidade **a priori** (antes da informação); P(Bᵢ|A), **a posteriori** (depois); as a posteriori somam 1. Exemplo: doença em 1% da população; o exame dá positivo em 90% dos doentes e em 5% dos sãos. Em 10.000 pessoas: 90 positivos doentes e 495 positivos sãos; P(doente|positivo) = 90/585 ≈ 15%: com doença rara, até um bom exame tem baixo valor preditivo positivo. Em dúvida, monte árvore ou tabela de casos. **Três eventos** são mutuamente independentes se os três pares **e** a interseção tripla seguem o produto; independência dois a dois não basta.

> [!foco] Arranjo ou combinação, antes da conta
> Pergunte sempre se trocar dois escolhidos muda o resultado; e, em probabilidade, se "pelo menos um" aparece: aí o complementar quase sempre é o caminho curto.

### Não confunda
- **Arranjo × combinação**: arranjo conta a ordem (cargos); combinação não (comissão), e é o arranjo ÷ k!.
- **Excludentes × independentes**: excludentes não ocorrem juntos (interseção 0); independentes têm interseção igual ao produto.
- **P(A|B) × P(B|A)**: o denominador é o evento dado; trocar a ordem muda o valor.
- **Com × sem reposição**: com reposição as retiradas são independentes; sem reposição, a urna muda.
- **Juntos × separados**: juntos = bloco × ordem interna; separados = total − juntos.
- **Permutação simples × circular**: em fila, n!; em mesa redonda, (n − 1)!.
- **Combinação simples × completa**: simples não repete, C(n, k); completa repete, C(n − 1 + p, p).
- **xᵢ ≥ 0 × xᵢ ≥ 1**: não negativas, C(n − 1 + p, p); positivas, C(p − 1, n − 1).
- **Kaplansky fila × círculo**: fila C(n − p + 1, p); círculo [n/(n − p)]·C(n − p, p).
- **Independência dois a dois × mútua**: a mútua exige também a interseção tripla.
