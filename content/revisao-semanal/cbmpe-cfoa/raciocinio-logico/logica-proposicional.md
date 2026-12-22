---
tema: "raciocinio-logico/logica-proposicional"
titulo: "Lógica proposicional: conectivos, tabela-verdade e equivalências"
disciplina: "raciocinio-logico"
paginas: 1.15
secoes: ["raciocinio-logico/proposicoes-que-sao-como-reconhece-las", "raciocinio-logico/proposicoes-simples-compostas-negacao-conectivos", "raciocinio-logico/conjuncao-disjuncoes-ou-ou-ou", "raciocinio-logico/condicional-bicondicional-formas-condicoes-tabelas", "raciocinio-logico/negacao-condicional-equivalencias-combinadas-conjuncao-condicionais", "raciocinio-logico/disjuncao-exclusiva-bicondicional-negacoes-equivalencias-propriedade", "raciocinio-logico/algebra-proposicoes-associativa-distributiva-identidade-absorcao", "raciocinio-logico/equivalencias-logicas-contrapositiva-condicional-disjuncao", "raciocinio-logico/tabela-verdade-definicao-numero-linhas-construcao", "raciocinio-logico/linguagem-natural-simbolica-precedencia-virgulas-negacoes", "raciocinio-logico/tautologia-contradicao-contingencia-pelo-metodo-tabela", "raciocinio-logico/disjuncao-condicional-dupla-negacao-leis-morgan", "raciocinio-logico/prova-absurdo-implicacao-logica"]
---
```mapa
Lógica proposicional
- Proposição → 1
  - declarativa com um só valor, V ou F
  - pergunta, ordem e sentença aberta não são !pegadinha
- Conectivos → 2
  - condicional só é F em V → F !cai
  - suficiente antes da seta, necessária depois
- Equivalências e negações → 3
  - contrapositiva e ~p ∨ q !decorar
  - negar p → q: p ∧ ~q !cai
- Tabela e classificação → 4
  - 2ⁿ linhas
  - tautologia, contradição, contingência
```

### Proposição
**Proposição** é oração **declarativa** (afirma ou nega, com verbo) que recebe um e só um valor lógico, V ou F (princípio da bivalência). Não são proposições: perguntas, ordens, exclamações, expressões sem verbo ("2 + 3"), **sentenças abertas** (com variável: "x > 5") e paradoxos ("esta frase é falsa"). Proposição **simples** não contém outra; **composta** une simples por conectivos. A negação `~p` inverte o valor; `~~p ≡ p`.

### Tabela dos conectivos !cai !wide
| Conectivo | Leitura | Regra de valor |
|---|---|---|
| `p ∧ q` conjunção | p e q (também "mas", "porém", "embora") | V só se ambas V |
| `p ∨ q` disjunção inclusiva | p ou q | F só se ambas F |
| `p ⊻ q` disjunção exclusiva | ou p ou q | V se os valores forem diferentes |
| `p → q` condicional | se p, então q | F só em V → F |
| `p ⟷ q` bicondicional | p se e somente se q | V se os valores forem iguais |

**Informação forte**: conjunção V, disjunção F e condicional F fixam todos os valores. Precedência: `~`, depois `∧` e `∨` (a ordem mais usada põe `∧` antes de `∨`: `p ∨ q ∧ r` = `p ∨ (q ∧ r)`; há autores que os leem na ordem em que aparecem, e as questões costumam pôr parênteses), depois `→`, por último `⟷`; a vírgula marca o conectivo principal. "Nem p nem q" = `~p ∧ ~q`; "não é verdade que p e q" = `~(p ∧ q)`; "p, a menos que q" = `~q → p`. Em `p → q`, p é condição **suficiente** e q, **necessária**: "p somente se q" = `p → q` ("somente se" marca o consequente); "se p, q" = `p → q` ("se" sozinho marca o antecedente). A condicional **não comuta**; os outros conectivos comutam.

### Equivalências e negações !cai !wide
| Proposição | Equivalentes | Negação |
|---|---|---|
| `p → q` | `~q → ~p` (contrapositiva); `~p ∨ q` | `p ∧ ~q` |
| `p ∧ q` | `~(p → ~q)` | `~p ∨ ~q` (De Morgan) |
| `p ∨ q` | `~p → q` | `~p ∧ ~q` (De Morgan) |
| `p ⟷ q` | `(p → q) ∧ (q → p)`; `~p ⟷ ~q` | `p ⊻ q`; `~p ⟷ q` |
| `p ⊻ q` | `~p ⊻ ~q`; `~p ⟷ q` | `p ⟷ q`; `~p ⊻ q` |

Exemplo: negar "Se estudo, passo" = "Estudo e não passo". Combinações: `(p → r) ∧ (q → r) ≡ (p ∨ q) → r` e `(p → q) ∧ (p → r) ≡ p → (q ∧ r)`. Álgebra: associativa (sem misturar ∧ com ∨), distributiva `p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r)` e `p ∨ (q ∧ r) ≡ (p ∨ q) ∧ (p ∨ r)`, absorção `p ∨ (p ∧ q) ≡ p` e idempotência `p ∧ p ≡ p`.

### Tabela-verdade e classificação
Com n proposições simples distintas, a tabela tem `2ⁿ` linhas (3 simples: 8 linhas). Calcule de dentro para fora. **Tautologia**: última coluna só V (`p ∨ ~p`); **contradição**: só F (`p ∧ ~p`); **contingência**: V e F. Duas fórmulas são **equivalentes** se têm a mesma coluna (`p ⟷ q` é tautologia); p **implica** q se `p → q` é tautologia. **Método do absurdo**: para provar tautologia, suponha F e chegue a contradição; um único contraexemplo (linha) derruba equivalência ou implicação.

### Não confunda
- **Contrapositiva × recíproca**: `~q → ~p` equivale a `p → q`; a recíproca `q → p` e a inversa `~p → ~q` não equivalem.
- **Equivalência × negação**: a equivalente tem a mesma tabela; a negação tem a tabela oposta em todas as linhas.
- **Suficiente × necessária**: a suficiente fica antes da seta; a necessária, depois.
- **Bicondicional × "ou... ou"**: o bicondicional é V com valores iguais; o "ou... ou", com valores diferentes; um é a negação do outro.
