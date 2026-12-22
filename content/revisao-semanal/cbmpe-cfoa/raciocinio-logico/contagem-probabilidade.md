---
tema: "raciocinio-logico/contagem-probabilidade"
titulo: "Análise combinatória e probabilidade"
disciplina: "raciocinio-logico"
paginas: 1.4
secoes: ["raciocinio-logico/complementar-uniao-axiomas-probabilidade-condicional", "raciocinio-logico/permutacoes-especiais-desarranjo-arranjos", "raciocinio-logico/frequencia-relativa-uniao-eventos-evento-complementar", "raciocinio-logico/contagem-jogos-fatorial-permutacoes-simples", "raciocinio-logico/combinacoes-triangulo-pascal-solucoes-inteiras", "raciocinio-logico/espaco-amostral-eventos-definicao-classica-probabilidade", "raciocinio-logico/independencia-tres-eventos-probabilidade-total-bayes", "raciocinio-logico/particoes-conjuntos-lemas-kaplansky", "raciocinio-logico/principios-contagem-divisores-casa-pombos", "raciocinio-logico/teorema-multiplicacao-independencia-eventos"]
---
```mapa
Contagem e probabilidade
- Contagem → 1, 2
  - "e" multiplica, "ou" soma
  - ordem importa: arranjo; não importa: combinação !cai
- Probabilidade → 3, 4
  - favoráveis ÷ possíveis
  - pelo menos um = 1 − nenhum !cai
  - condicional divide por P(H) !pegadinha
```

### Princípios e permutações !wide
Etapas simultâneas ("e") **multiplicam**; alternativas excludentes ("ou") **somam**. `n! = n × (n − 1) × ... × 1`, com `0! = 1! = 1`.

| Situação | Fórmula | Exemplo |
|---|---|---|
| Ordenar n distintos | `Pn = n!` | 4 pessoas em fila: `4! = 24` |
| Com repetidos (a, b iguais) | `n! ÷ (a! × b!)` | BANANA: `6! ÷ (3! × 2!) = 60` |
| Em roda (sem início) | `(n − 1)!` | 5 amigos à mesa: `4! = 24` |
| j elementos juntos | `(n − j + 1)! × j!` | o bloco conta como um; `j!` se trocam entre si |
| p fixos em lugares dados | `(n − p)!` | vezes `p!` se os fixos trocam entre si |
| Alternados (k + 1 e k) | `(k + 1)! × k!` | 4 meninas e 3 meninos: `4! × 3! = 144`; tamanhos iguais: `2 × k! × k!` |
| Torneio mata-mata | `N − 1` jogos (N = nº de times) | cada jogo elimina um |
| Divisores de N | fatorar e multiplicar (expoente + 1) | `216 = 2³ × 3³`: `4 × 4 = 16` |
| Casa dos pombos | pior caso + 1 | 13 pessoas garantem 2 no mesmo mês |

### Arranjo × combinação !cai !wide
| Escolher k entre n | Fórmula | Quando usar | Exemplo |
|---|---|---|---|
| Arranjo | `A(n, k) = n! ÷ (n − k)!` | a **ordem importa** (cargos distintos, senhas, pódio) | presidente e vice entre 5: `5 × 4 = 20` |
| Arranjo com repetição | `nᵏ` | ordem importa e pode repetir | senha de 3 dígitos: `10³ = 1000` |
| Combinação | `C(n, k) = n! ÷ [k! × (n − k)!]` | a **ordem não importa** (comissão, equipe) | 2 de 5: `10` |
| Combinação completa | `C(n − 1 + p, p)` | escolher p itens entre n tipos com repetição; soluções inteiras ≥ 0 de `x₁ + ... + xₙ = p` | se cada `xᵢ ≥ 1`: dê 1 a cada variável e use `p − n` no lugar de p (`x₁ + x₂ + x₃ = 7`: `C(3 − 1 + 4, 4) = 15`) |

Propriedades: `C(n, k) = C(n, n − k)` (`C(9, 7) = C(9, 2) = 36`); `C(n, 0) + ... + C(n, n) = 2ⁿ`. Subgrupos simultâneos multiplicam (2 de 4 e 1 de 3: `6 × 3 = 18`). "Pelo menos um de certo grupo" = total − casos sem ninguém do grupo.

### Probabilidade: regras básicas !cai !wide
Espaço amostral U = todos os resultados possíveis; evento A = parte dele. Com resultados igualmente prováveis: `P(A) = n(A) ÷ n(U)` (favoráveis ÷ possíveis), entre 0 e 1. **Axiomas**: `P(A) ≥ 0`; `P(U) = 1`; para eventos excludentes, `P(A ∪ B) = P(A) + P(B)`. Evento impossível tem probabilidade 0, mas a recíproca não vale: sair cara em todos os lançamentos de uma sequência infinita é possível e tem probabilidade 0.

| Regra | Fórmula |
|---|---|
| Complementar | `P(A') = 1 − P(A)`; "pelo menos um" = 1 − P(nenhum) |
| União | `P(A ∪ B) = P(A) + P(B) − P(A ∩ B)`; três eventos: soma − interseções duplas + tripla |
| Nem A nem B | `P(A' ∩ B') = 1 − P(A ∪ B)` |
| Não ambos | `P(A' ∪ B') = 1 − P(A ∩ B)` |
| Só A | `P(A − B) = P(A) − P(A ∩ B)` |
| Condicional (E sabendo que H ocorreu) | `P(E \| H)`, lê-se "E dado H", `= P(E ∩ H) ÷ P(H)`: divide-se pela probabilidade da condição, não pelo total; `P(E \| H)` ≠ `P(H \| E)` |

Exemplo: em 100 pessoas, 40 fumam e 10 fumam e têm tosse; P(tosse dado fuma) = `10 ÷ 40 = 0,25`.

### Multiplicação, independência e Bayes !wide
`P(A ∩ B) = P(A) × P(B dado A)`. **Sem reposição**, o total muda a cada retirada: 2 bolas vermelhas seguidas de uma urna com 3 vermelhas e 2 azuis = `3/5 × 2/4 = 0,3`. Na árvore, multiplica-se ao longo do caminho e somam-se caminhos diferentes. **Independentes** (saber A não muda B): `P(A ∩ B) = P(A) × P(B)`. **Excludentes**: `P(A ∩ B) = 0`; não são a mesma coisa. Três eventos só são independentes se os três pares e o terno obedecem ao produto. **Probabilidade total**: `P(E) = Σ P(grupo) × P(E dado grupo)`; os grupos não se sobrepõem e cobrem todos os casos (pesos somam 100%). **Bayes**: `P(grupo dado E) = P(grupo) × P(E dado grupo) ÷ P(E)`. Exemplo: máquina A faz 60% das peças com 2% de defeito, B faz 40% com 5%; P(defeito) = `0,012 + 0,020 = 0,032`; P(A dado defeito) = `0,012 ÷ 0,032 = 0,375`.

### Não confunda
- **Arranjo × combinação**: no arranjo a ordem muda o resultado (cargos distintos); na combinação não (comissão).
- **Independentes × excludentes**: independentes podem ocorrer juntos sem se influenciar; excludentes não ocorrem juntos.
- **P(E | H) × P(H | E)**: a primeira divide por P(H); a segunda, por P(E).
- **"Pelo menos um" × "exatamente um"**: "pelo menos um" é 1 − P(nenhum); "exatamente um" soma só os casos com um único sucesso.
- **Com × sem reposição**: com reposição o total fica igual; sem reposição diminui a cada retirada.
