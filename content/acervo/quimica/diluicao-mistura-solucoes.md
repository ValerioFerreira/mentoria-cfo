---
id: "quimica/diluicao-mistura-solucoes"
titulo: "Diluição e mistura de soluções"
objetivo: "Calcular concentrações e volumes em diluições, evaporações e misturas de soluções, com ou sem reação química."
materias: ["quimica"]
base: [{"aula": "quimica/a09", "paginas": "25-29"}, {"aula": "quimica/a10", "paginas": "18-21"}]
edital: ["geral:1.8d"]
prerequisitos: ["quimica/concentracao-solucoes"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 3.3 Molarity (diluição) — https://openstax.org/books/chemistry-2e/pages/3-3-molarity — consultado em 2026-11-25", "OpenStax Chemistry 2e, 4.5 Quantitative Chemical Analysis — https://openstax.org/books/chemistry-2e/pages/4-5-quantitative-chemical-analysis — consultado em 2026-11-25"]
notas: "Cerca de 54% da referência: o material-base repete a mesma explicação de diluição em duas aulas. Avisos: quadros acima de 1 por 250 palavras porque há um exercício resolvido por método; cobertura (0,53) cai por termos de exercícios do texto-base (tucupi etc.), todos substituídos por exemplos próprios."
---

Um desinfetante concentrado precisa de água antes do uso, e um reagente comprado puro raramente serve como está. Acrescentar solvente ou juntar frascos muda a concentração, mas obedece a uma regra simples: o soluto não desaparece. Esta seção aplica essa ideia a diluições, evaporações e misturas, inclusive quando os solutos reagem entre si.

Concentração molar é o número de mols de soluto por litro de solução, de modo que n = M · V.

> [!objetivos]
> - Aplicar a conservação do soluto em diluições e evaporações.
> - Calcular fator de diluição, inclusive em diluições sucessivas.
> - Distinguir volume final de volume de solvente acrescentado.
> - Obter a concentração de misturas do mesmo soluto e de solutos diferentes.
> - Resolver misturas em que há reação e sobra de um reagente.

## Diluição

**Diluir** é acrescentar solvente a uma solução. O volume aumenta, a concentração diminui e a quantidade de soluto continua a mesma. Antes e depois, portanto:

    n inicial = n final
    M₁ · V₁ = M₂ · V₂

O índice 1 indica a solução concentrada; o índice 2, a diluída. A mesma igualdade vale para concentração comum (C₁V₁ = C₂V₂) e para ppm em soluções diluídas. Para título em massa, usam-se massas: τ₁m₁ = τ₂m₂.

As unidades precisam apenas coincidir dos dois lados. Se C₁ e C₂ estão em mg/L, V₁ e V₂ podem ficar em mL, porque a unidade de volume se cancela.

### Como se faz no laboratório

1. Calcula-se o volume V₁ da solução concentrada.
2. Retira-se essa porção, chamada **alíquota**, com pipeta.
3. Transfere-se a alíquota para um balão volumétrico de capacidade V₂.
4. Completa-se com o solvente até o menisco, tampa-se e homogeneíza-se.

A água acrescentada não é igual a V₂ medido à parte: completa-se **até** V₂.

> [!atencao] Ácido concentrado
> Na diluição de ácido forte concentrado, principalmente o sulfúrico, coloca-se o **ácido sobre a água**, aos poucos e com agitação. A dissolução libera muito calor, e despejar água sobre o ácido pode projetar líquido quente.

> [!resolvido] Do estoque à solução diluída
> **Enunciado:** (a) que volume de HCl 12 mol/L é preciso para obter 500 mL de solução 0,60 mol/L? (b) quanta água se junta a 200 mL de NaCl 1,5 mol/L para chegar a 0,50 mol/L, com volumes aditivos?
>
> **Raciocínio:** (a) 12 · V₁ = 0,60 · 500, logo V₁ = 25 mL, levados a 500 mL com água. (b) 1,5 · 200 = 0,50 · V₂, logo V₂ = 600 mL; a água é 600 − 200.
>
> **Resposta:** (a) 25 mL de ácido; (b) 400 mL de água.

> [!pegadinha] Pergunta sobre a água
> A fórmula entrega o volume **final**. Se o enunciado pergunta quanto solvente foi adicionado, falta subtrair o volume inicial. A alternativa com o volume final quase sempre está entre as opções.

### Quando o ponto de partida é a massa ou o rótulo

Muitos problemas pedem a concentração antes de diluir. Um comprimido com 0,36 g de uma substância de massa molar 180 g/mol, desfeito em água até 100 mL, contém 0,0020 mol: M = 0,020 mol/L. Se esses 100 mL forem levados a 400 mL, a concentração cai para 0,0050 mol/L.

Com reagente comercial, obtém-se primeiro a massa de substância pura. Para 250 mL de HNO₃ 0,40 mol/L (63 g/mol) a partir de ácido a 63% m/m e densidade 1,40 g/mL, são 0,10 mol, ou 6,3 g de ácido puro. A massa do produto comercial é 6,3 / 0,63 = 10 g, e o volume a medir é 10 / 1,40 ≈ 7,1 mL.

Em formulações dadas em porcentagem, a mesma regra vale sem converter para mols. Para obter 300 mL de um desinfetante a 2% a partir de outro a 10%, na mesma base, medem-se 2 · 300 / 10 = 60 mL e completa-se com 240 mL de água.

## Evaporação do solvente

Retirar solvente é o caminho inverso: o volume diminui e a concentração aumenta. A igualdade M₁V₁ = M₂V₂ continua valendo, **desde que o soluto não evapore nem precipite**.

Exemplo: 300 mL de uma solução 0,20 mol/L de sacarose são aquecidos até restarem 120 mL. A nova concentração é 0,20 · 300 / 120 = 0,50 mol/L. Evaporaram 180 mL.

Se a evaporação ultrapassa a solubilidade, parte do soluto cristaliza. A solução restante fica saturada, e a conta anterior deixa de valer para o líquido.

Há ainda o caso do soluto volátil: etanol e cloreto de hidrogênio escapam junto com o solvente no aquecimento. Nesses casos o número de mols não se conserva, e a fórmula não se aplica.

## Fator de diluição

O **fator de diluição** (f) diz quantas vezes a solução foi diluída:

    f = V₂ / V₁ = C₁ / C₂

Diluir 10 mL até 50 mL dá f = 5: a concentração cai a um quinto.

Em laboratório, a indicação **1:5** costuma significar uma parte da solução em **cinco partes no total**, ou seja, uma de solução mais quatro de solvente. Há textos que escrevem 1 + 4 para evitar dúvida. Leia como o enunciado define a razão.

Em **diluições sucessivas**, cada etapa parte da solução anterior, e os fatores se **multiplicam**:

    f total = f₁ · f₂ · f₃

O esquema mostra duas etapas em sequência.

```mermaid Duas diluições sucessivas e o fator total
flowchart LR
  A[Estoque 2000 ppm] -->|5 mL até 100 mL| B[100 ppm]
  B -->|2 mL até 50 mL| C[4 ppm]
```

> [!resolvido] Diluições em série
> **Enunciado:** de um padrão de 2.000 ppm retiram-se 5 mL, levados a 100 mL. Dessa solução, 2 mL são levados a 50 mL. Qual a concentração final?
>
> **Raciocínio:** f₁ = 100 / 5 = 20. f₂ = 50 / 2 = 25. f total = 500. C = 2.000 / 500 = 4 ppm.
>
> **Resposta:** 4 ppm.

Assim, três diluições 1:10 em sequência diluem mil vezes, e não trinta. Diluições em série servem quando a razão direta exigiria um volume pequeno demais para medir com exatidão.

## Mistura de soluções do mesmo soluto

Ao juntar duas soluções do mesmo soluto, no mesmo solvente e sem reação, somam-se as quantidades de soluto:

    n final = n₁ + n₂
    M_f · V_f = M₁V₁ + M₂V₂

Salvo indicação em contrário, admite-se V_f = V₁ + V₂. O resultado é uma **média ponderada pelos volumes**: fica sempre entre as duas concentrações iniciais, mais perto da que entrou em maior volume.

> [!resolvido] Duas soluções de soda
> **Enunciado:** misturam-se 150 mL de NaOH 0,40 mol/L e 350 mL de NaOH 1,0 mol/L. Qual a concentração final?
>
> **Raciocínio:** n = 0,40 · 0,150 + 1,0 · 0,350 = 0,060 + 0,350 = 0,41 mol. V = 0,500 L. M = 0,41 / 0,500 = 0,82 mol/L.
>
> **Resposta:** 0,82 mol/L, valor entre 0,40 e 1,0 e mais próximo de 1,0.

Com títulos em massa, ponderam-se as massas. Misturando 200 g de solução a 10% com 300 g a 25%, há 20 + 75 = 95 g de soluto em 500 g: 19% m/m.

A tabela compara o que se conserva em cada operação.

| Operação | O que se conserva | Efeito na concentração |
| --- | --- | --- |
| Diluição | mols do soluto | diminui |
| Evaporação (soluto fixo) | mols do soluto | aumenta |
| Mistura, mesmo soluto | soma dos mols | valor intermediário |
| Mistura, solutos diferentes | mols de cada um | cada soluto se dilui |
| Mistura com reação | átomos, segundo a equação | recalcular pelo excesso |

Somar as concentrações é sempre errado. A média simples só coincide com o resultado quando os dois volumes são iguais.

## Solutos diferentes sem reação

Se os solutos não reagem, cada um apenas se dilui no volume total. Trate um de cada vez. Quando dois solutos têm um íon em comum, as contribuições desse íon se somam.

> [!resolvido] Íon comum na mistura
> **Enunciado:** juntam-se 100 mL de KCl 0,30 mol/L e 200 mL de CaCl₂ 0,15 mol/L. Quais as concentrações dos íons?
>
> **Raciocínio:** KCl: 0,030 mol, fornece 0,030 mol de K⁺ e 0,030 de Cl⁻. CaCl₂: 0,030 mol, fornece 0,030 de Ca²⁺ e 0,060 de Cl⁻. V = 0,300 L.
>
> **Resposta:** [K⁺] = 0,10; [Ca²⁺] = 0,10; [Cl⁻] = 0,090 / 0,300 = 0,30 mol/L.

Confira pela neutralidade: as cargas positivas (0,10 + 2 · 0,10 = 0,30) igualam as negativas (0,30).

## Misturas com reação

Quando os solutos reagem, como um ácido e uma base, siga a ordem abaixo.

1. Escreva e balanceie a equação.
2. Calcule os mols de cada reagente (n = M · V).
3. Compare com a proporção da equação e ache o **reagente limitante**, o que acaba primeiro.
4. Calcule o que sobra e o que se forma.
5. Divida cada quantidade pelo **volume total**.

> [!resolvido] Ácido em excesso
> **Enunciado:** misturam-se 100 mL de HCl 0,50 mol/L e 150 mL de NaOH 0,20 mol/L. Qual o caráter final e a concentração do que sobra?
>
> **Raciocínio:** HCl + NaOH → NaCl + H₂O, proporção 1:1. HCl: 0,050 mol. NaOH: 0,030 mol. Sobram 0,020 mol de HCl. V = 0,250 L.
>
> **Resposta:** meio ácido, [H⁺] = 0,080 mol/L. Há ainda [Na⁺] = 0,12 e [Cl⁻] = 0,20 mol/L.

Se o ácido fosse H₂SO₄, a proporção seria 1 mol de ácido para 2 mol de NaOH:

    H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O

Quando a mistura forma um sólido pouco solúvel, como AgCl, os íons que precipitam saem da solução e não entram na concentração final.

## Mapa da seção

A tabela resume as expressões.

| Situação | Expressão |
| --- | --- |
| Diluição ou evaporação | M₁V₁ = M₂V₂ |
| Solvente adicionado | V₂ − V₁ |
| Fator de diluição | f = V₂/V₁ = C₁/C₂ |
| Série de diluições | f total = f₁ · f₂ · f₃ |
| Mistura do mesmo soluto | M_f V_f = M₁V₁ + M₂V₂ |
| Reação | limitante, excesso e volume total |

### Para fixar

- Diluir não muda a quantidade de soluto; muda o volume e a concentração.
- O volume de solvente adicionado é o final menos o inicial.
- Evaporação concentra a solução enquanto o soluto não evapora nem precipita.
- Fatores de diluições sucessivas se multiplicam.
- A concentração de uma mistura do mesmo soluto fica entre as iniciais, ponderada pelos volumes.
- Solutos que não reagem se diluem no volume total, e íons comuns se somam.
- Com reação, use a equação balanceada, ache o limitante e divida pelo volume total.
