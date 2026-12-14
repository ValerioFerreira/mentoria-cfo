---
tema: "matematica/matematica-financeira"
titulo: "Matemática financeira"
disciplina: "matematica"
paginas: 1.4
secoes: ["matematica/juros-simples", "matematica/taxas-nominal-efetiva-equivalente", "matematica/juros-conceitos-regimes", "matematica/convencoes-exponencial-linear", "matematica/juros-compostos"]
---
```mapa
Matemática financeira
- Elementos → 1
  - M = C + J
  - taxa e tempo na mesma unidade !pegadinha
- Juros simples → 2
  - J = C·i·t !cai
  - dobra em t = 1/i
- Juros compostos → 3
  - M = C·(1 + i)ᵗ !cai
  - juros sobre juros
- Taxas → 4
  - proporcional ≠ equivalente no composto !pegadinha
  - real = fator aparente ÷ fator inflação
- Prazo fracionário → 5
  - linear rende mais que exponencial !cai
  - prazo inteiro: coincidem
```

### Elementos da operação
**Capital** C (também VP, valor presente, ou P, principal): quantia aplicada ou tomada no instante zero. **Juros** J: remuneração pelo uso do dinheiro alheio. **Taxa** i: rendimento por período, usada na forma **decimal** (6% ao mês = 0,06 a.m.). **Tempo** t (dias, meses, trimestres, anos), **na mesma unidade da taxa**. **Montante** M (valor futuro): `M = C + J`, logo `J = M − C`. Em juros simples, taxa anual → mensal divide por 12.

### Juros simples !cai
Juros só sobre o capital inicial, proporcionais a C, i e t: `J = C·i·t` e `M = C·(1 + i·t)` (fator linear 1 + i·t). Isolando: `C = M/(1 + i·t)`, `i = J/(C·t)`, `t = J/(C·i)`; a taxa achada sai na unidade do tempo usado. Ex.: R$ 1.000 a 2% a.m. por 6 meses: J = 120, M = 1.120. **Duplica** em `t = 1/i` (a 5% a.m., 20 meses), **triplica** em `t = 2/i`, qualquer que seja o capital. **Parcelado com entrada**: juros só sobre o saldo, à vista − entrada. **Juros comerciais** contam o ano com 360 dias (mês de 30); **exatos**, com 365 dias (366 no bissexto).

### Juros compostos !cai !wide
Juros rendem juros: o saldo é multiplicado por (1 + i) a cada período. `M = C·(1 + i)ᵗ` (C capital, i taxa decimal por período, t número de períodos, na mesma unidade); `J = M − C` (não existe J = C·i·t no composto). **Valor presente**: `C = M/(1 + i)ᵗ`. **Taxa**: extraia a raiz do fator, `i = (M/C)^(1/t) − 1`. **Taxa acumulada**: `(1 + i)ᵗ − 1`. **Prazo**: `t = log(M/C)/log(1 + i)` (dobrar a 10%: log 2/log 1,1 ≈ 0,301/0,0414 ≈ 7,3 períodos). Ex.: R$ 1.000 a 10% a.m. por 2 meses: M = 1.000·1,1² = 1.210, J = 210 (no simples, 200). Em **um período** os regimes coincidem; abaixo dele o simples rende mais, acima o composto.

### Taxas !wide
| Taxa | O que é | Como usar |
|---|---|---|
| efetiva | unidade igual à do período de capitalização | usa direto |
| nominal | unidade diferente da capitalização (12% a.a. capitalizados mensalmente) | divide pelos períodos: 1% a.m. efetiva |
| proporcional | mesma razão que os prazos (2% a.m. e 24% a.a.) | multiplica ou divide; vale no simples |
| equivalente | dá o mesmo montante no mesmo prazo | `1 + i_maior = (1 + i_menor)ⁿ`, n = nº de períodos menores |
| acumulada | taxas sucessivas | multiplica os fatores: (1,1)·(1,2) = 1,32, +32% |
| real | ganho descontada a inflação | `1 + i_real = (1 + i_aparente)/(1 + i_inflação)` |

No composto, **proporcional não é equivalente**: 1% a.m. equivale a 1,01¹² − 1 ≈ 12,68% a.a., não 12%; por isso, quanto mais capitalizações, maior a efetiva anual para a mesma nominal. 10% a.m. equivalem a 21% ao bimestre (1,1² = 1,21). Real: aparente 10% e inflação 5% → 1,10/1,05 ≈ 1,0476, ganho real de 4,76% (não 5%).

### Convenções exponencial e linear !wide
Prazo não inteiro: escreva-o na unidade da taxa e separe a parte inteira n da fração f (15 dias com taxa mensal: f = 0,5, mês de 30 dias). **Exponencial**: a fração também capitaliza, `M = C·(1 + i)ⁿ⁺ᶠ` (exige raiz ou tabela). **Linear**: a parte inteira é composta e a fração rende juros simples sobre esse montante, `M = C·(1 + i)ⁿ·(1 + i·f)`. Para 0 < f < 1, a **linear dá montante maior**; sem fração, coincidem. Ex.: R$ 1.000 a 10% a.m. por 2,5 meses: exponencial 1.210·1,1^0,5 ≈ 1.269,06; linear 1.210·1,05 = 1.270,50. Com tabela de fatores, converta antes a taxa para o período de capitalização.

> [!foco] Unidade antes da fórmula
> Ponha taxa e tempo na mesma unidade e a taxa em decimal antes de qualquer conta; no composto, converta por potência ou raiz, nunca dividindo.

### Não confunda
- **Simples × composto**: simples soma juros fixos, montante em PA (progressão aritmética: soma C·i a cada período); composto multiplica, montante em PG (progressão geométrica: × (1 + i) a cada período).
- **Proporcional × equivalente**: proporcional divide a taxa (simples); equivalente usa potência ou raiz (composto).
- **Nominal × efetiva**: nominal tem unidade diferente da capitalização; efetiva, a mesma.
- **Taxa real × aparente − inflação**: divide os fatores; não subtrai as taxas.
- **Linear × exponencial**: com fração de período, a linear rende mais; sem fração, iguais.
- **Juros comerciais × exatos**: ano de 360 dias × ano civil de 365 ou 366.
- **Abaixo × acima de um período**: abaixo, simples rende mais; acima, composto.
