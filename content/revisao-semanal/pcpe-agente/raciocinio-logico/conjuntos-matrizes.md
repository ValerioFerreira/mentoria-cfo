---
tema: "raciocinio-logico/conjuntos-matrizes"
titulo: "Operações com conjuntos, matrizes e determinantes"
disciplina: "raciocinio-logico"
paginas: 1.6
secoes: ["resumo:raciocinio-logico/c01/s01", "resumo:raciocinio-logico/c02/s01"]
---
```mapa
Conjuntos e matrizes
- Conjuntos → 1, 2
  - ∈ elemento, ⊂ conjunto !pegadinha
  - 2ⁿ subconjuntos !decorar
  - De Morgan troca ∪ por ∩
- Contagem → 3
  - n(A ∪ B) = n(A) + n(B) − n(A ∩ B) !cai
  - Venn do centro para fora
- Matrizes → 4
  - produto: colunas de A = linhas de B !cai
  - AB ≠ BA
- Determinante e inversa → 5
  - det(kA) = kⁿ·det A !pegadinha
  - det = 0: sem inversa !cai
- Associação e verdade ou mentira → 6
  - um S (sim) por linha e por coluna !cai
  - hipótese que gera contradição cai !pegadinha
```

### Conjuntos e relações
**Pertinência** (∈, ∉) liga **elemento a conjunto**; **inclusão** (⊂, ⊄) liga **conjunto a conjunto**: com A = {a, b}, vale a ∈ A e {a} ⊂ A, mas "{a} ∈ A" está errado. Ordem e repetição não mudam o conjunto: {5, 7, 9} = {9, 5, 7, 7}. O **vazio** (∅) está contido em todo conjunto. A ⊂ B quando todo elemento de A está em B; A ⊂ B e B ⊂ A dão A = B; se A ⊂ B, então A ∪ B = B e A ∩ B = A. O **conjunto das partes** P(A) reúne todos os subconjuntos (inclusive ∅ e A): com n elementos, `n(P(A)) = 2ⁿ` (4 elementos → 16).

### Operações
**União** A ∪ B ("ou"): está em A, em B ou nos dois. **Interseção** A ∩ B ("e"): está nos dois; vazia, os conjuntos são disjuntos. **Diferença** A − B ("e não"): está em A e não em B; A − B ≠ B − A. **Complementar** Ā ("não"): está no universo U e fora de A. **Diferença simétrica** A Δ B ("ou exclusivo"): está em exatamente um. **Produto cartesiano** A × B: pares ordenados (a, b), com a ordem importando; `n(A × B) = n(A)·n(B)` (3 e 4 elementos → 12 pares). **De Morgan**: o complementar da união é a interseção dos complementares, e o complementar da interseção é a união dos complementares.

### Contagem com diagrama de Venn !cai !wide
`n(A ∪ B) = n(A) + n(B) − n(A ∩ B)` (n = número de elementos). Exatamente um: `n(A) + n(B) − 2·n(A ∩ B)`. Exemplo: 12, 9 e interseção 4 → união 17. **Interseção desconhecida**: fica entre `n(A) + n(B) − n(U)` (mínimo forçado; se der negativo, o mínimo é 0) e o menor dos conjuntos (máximo): universo de 50, 30 leem jornal e 25 revista → ao menos 5 leem os dois, no máximo 25. **Três conjuntos**: preencha do **centro para fora**: tripla; cada dupla menos a tripla; o "só" de cada conjunto (total menos o já preenchido); fora = U menos a união. Exemplo com 100 pessoas: A = 50, B = 45, C = 40, A∩B = 20, A∩C = 15, B∩C = 12, tripla 6 → só A e B = 14, só A e C = 9, só B e C = 6, só A = 50 − 14 − 9 − 6 = 21; união = 50 + 45 + 40 − 20 − 15 − 12 + 6 = 94; nenhum = 6. "Pelo menos um" = união; "nem… nem" = fora de todos. O **total** de um conjunto já inclui a interseção; não o confunda com "apenas".

### Matrizes e operações
Matriz **m × n** tem m linhas e n colunas; aᵢⱼ é o elemento da linha i, coluna j. **Identidade** I: 1 na diagonal principal, 0 no resto; **transposta** Aᵗ troca linhas por colunas. Soma só entre matrizes de mesma ordem, posição a posição. **Produto** A·B só existe se **colunas de A = linhas de B**, e o resultado tem as linhas de A e as colunas de B (2 × 3 vezes 3 × 4 = 2 × 4; 3 × 2 vezes 3 × 2 não existe). Em geral **AB ≠ BA**; AB = 0 não obriga A = 0 nem B = 0; `(AB)ᵗ = Bᵗ·Aᵗ`.

### Determinante, inversa e sistemas !cai !wide
Só matriz **quadrada** tem determinante. Ordem 2, linhas (a b) e (c d): `det = a·d − b·c` (diagonal principal menos secundária); ordem 3, **regra de Sarrus**: repita as duas primeiras colunas à direita, some os produtos das três diagonais que descem para a direita e subtraia os produtos das três que sobem. Exemplo: linhas (1 2 0), (0 1 3), (2 0 1) → (1 + 12 + 0) − (0 + 0 + 0) = 13. **det = 0** se há fila (linha ou coluna) nula ou duas filas iguais ou proporcionais; trocar duas filas troca o sinal; somar a uma fila múltiplo de outra não muda; `det(AB) = det A·det B`; **`det(kA) = kⁿ·det A`** (n = ordem; ordem 3, det A = 5 → det(2A) = 40); `det(A + B) ≠ det A + det B` em geral. **Inversa** A⁻¹ (A·A⁻¹ = I) existe **só se det A ≠ 0**; na ordem 2, troque os elementos da diagonal principal, mude o sinal da secundária e divida pelo det; `det(A⁻¹) = 1/det A`; `(AB)⁻¹ = B⁻¹·A⁻¹`. **Sistema** A·X = B (A coeficientes, X incógnitas, B termos independentes): com det A ≠ 0, solução única `X = A⁻¹·B`.

### Problemas de associação (tabela) e verdade ou mentira !cai !wide
**Problema de associação** (quem é quem, qual profissão, qual cor): monte uma tabela com um grupo nas linhas e outro nas colunas; com três grupos, use a tabela em L, que cruza cada par de grupos. Marque **S** (sim) na casa que a pista afirma e **X** (não) na que ela nega. Cada linha e cada coluna têm **um único S**: um S elimina o resto da sua linha e da sua coluna, e a linha com todas as casas em X menos uma obriga o S na casa que sobra. Use primeiro as pistas afirmativas e diretas, depois as negativas e, por último, as comparações e condicionais. Exemplo: Ana, Bia e Caio são médico, professor e advogado, uma profissão cada; Ana não é advogada; o professor é mais novo que Bia; Ana é a mais velha dos três. Como o professor é mais novo que Bia, ele não é Bia nem a mais velha (Ana) → **Caio é o professor**; Ana não é advogada → **Ana é a médica**; sobra **advogado para Bia** (solução única).
**Verdade ou mentira**: suponha que uma pessoa diz a verdade (ou é a culpada), deduza o valor das outras falas e confira com o enunciado; se aparecer contradição (por exemplo, dois verdadeiros quando só um diz a verdade), a hipótese cai e passa-se à seguinte. Atalhos: duas falas **contraditórias** (uma nega a outra) têm exatamente uma verdadeira; duas falas **equivalentes** (dizem a mesma coisa) são as duas verdadeiras ou as duas falsas. Exemplo: só um de três diz a verdade; A: "Fui eu"; B: "Não fui eu"; C: "Foi A". A e C dizem o mesmo, então não podem ser os dois verdadeiros → os dois mentem → A não foi; B é quem diz a verdade → B não foi → **o culpado é C**.

### Não confunda
- **∈ × ⊂**: ∈ entre elemento e conjunto; ⊂ entre dois conjuntos.
- **Total × apenas**: o total de A inclui quem também está em B; "apenas A" exclui a interseção.
- **det(kA) × uma fila vezes k**: a matriz inteira multiplica o det por kⁿ; uma só fila, por k.
- **(AB)ᵗ e (AB)⁻¹ × ordem direta**: nas duas a ordem se inverte (BᵗAᵗ e B⁻¹A⁻¹).
- **Falas contraditórias × falas equivalentes**: das contraditórias, exatamente uma é verdadeira; as equivalentes são as duas verdadeiras ou as duas falsas.
