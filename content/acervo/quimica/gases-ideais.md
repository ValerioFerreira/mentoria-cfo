---
id: "quimica/gases-ideais"
titulo: "Gás ideal e princípio de Avogadro"
objetivo: "Aplicar o princípio de Avogadro, as leis das transformações, a equação de Clapeyron e a lei de Dalton a gases ideais."
materias: ["quimica"]
base: [{"complemento": "quim-aplicada-complementos.md", "parte": "Parte 7 — Gás ideal e princípio de Avogadro (complemento do item 1.7 do edital)"}]
edital: ["geral:1.7c"]
prerequisitos: ["quimica/mol-massa-molar-volume-molar"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-16"
fontes: ["OpenStax, Chemistry 2e, 9.2 Relating Pressure, Volume, Amount, and Temperature: The Ideal Gas Law — https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 9.3 Stoichiometry of Gaseous Substances, Mixtures, and Reactions — https://openstax.org/books/chemistry-2e/pages/9-3-stoichiometry-of-gaseous-substances-mixtures-and-reactions — consultado em 2026-11-25", "NIST, CODATA Fundamental Physical Constants — https://physics.nist.gov/cuu/Constants/Table/allascii.txt — consultado em 2026-11-25"]
notas: "Acima da faixa (referência de 430 palavras vem de um complemento muito sintético): assunto de importância ALTA exige as leis, Clapeyron, Dalton e um exercício por método (por isso também a densidade de quadros)."
---
Gases ocupam todo o recipiente, se comprimem com facilidade e mudam de volume com a temperatura. O modelo do gás ideal descreve esse comportamento com poucas equações. Elas explicam desde o cilindro de ar de um mergulhador ou servidor até o risco de um recipiente aquecido num incêndio.

> [!objetivos]
> - Usar as variáveis de estado com a temperatura em kelvin.
> - Aplicar o princípio de Avogadro e o volume molar.
> - Resolver transformações de gases e a equação de Clapeyron.
> - Calcular pressões parciais em misturas.

## Variáveis de estado e princípio de Avogadro

Um **gás ideal** é um modelo: partículas de volume desprezível, em movimento desordenado, sem atração entre si, que colidem sem perder energia. Os gases reais se aproximam dele em **baixa pressão e alta temperatura**.

O estado de um gás é descrito por quatro grandezas, resumidas abaixo.

| Grandeza | Símbolo | Unidades e conversões |
| --- | --- | --- |
| Pressão | P | 1 atm = 760 mmHg ≈ 101,3 kPa |
| Volume | V | 1 L = 1.000 mL; 1 m³ = 1.000 L |
| Temperatura | T | kelvin: T = t(°C) + 273 |
| Quantidade | n | mol |

O **princípio de Avogadro** afirma que volumes iguais de gases quaisquer, à mesma temperatura e pressão, contêm o mesmo número de moléculas. Em consequência, o volume é proporcional a n, e todos os gases ideais têm o mesmo **volume molar**: 22,4 L/mol nas CNTP (0 °C e 1 atm). Um balão com 1 L de H₂ e outro com 1 L de CO₂, nas mesmas condições, têm igual número de moléculas, mas massas diferentes.

> [!pegadinha] Mesmo número de moléculas, não de átomos nem de gramas
> Volumes iguais de He e de O₂ têm o mesmo número de moléculas. O oxigênio, porém, tem o dobro de átomos e massa oito vezes maior.

## Transformações de uma massa fixa

Com n constante, três leis fixam uma variável de cada vez. A temperatura deve estar em kelvin.

| Lei | Constante | Relação |
| --- | --- | --- |
| Boyle (isotérmica) | T | P₁V₁ = P₂V₂ |
| Charles (isobárica) | P | V₁/T₁ = V₂/T₂ |
| Gay-Lussac (isocórica) | V | P₁/T₁ = P₂/T₂ |

Na isotérmica, pressão e volume são inversamente proporcionais. Nas outras duas, as grandezas são diretamente proporcionais à temperatura absoluta. Reunidas, dão a **equação geral**: P₁V₁/T₁ = P₂V₂/T₂. Atenção aos nomes: muitos livros brasileiros chamam a isobárica de lei de Gay-Lussac e a isocórica de lei de Charles. Na dúvida, guie-se pela grandeza que fica constante.

Na isotérmica, um balão com 6 L de ar a 1 atm, comprimido lentamente até 3 atm, passa a ocupar 2 L, pois 1 × 6 = 3 × 2.

> [!resolvido] Cilindro exposto ao fogo
> **Enunciado.** Um cilindro rígido marca 10 atm a 27 °C. Exposto ao fogo, chega a 327 °C. Qual a nova pressão?
> 1. Volume constante: lei de Gay-Lussac. T₁ = 300 K e T₂ = 600 K.
> 2. 10 / 300 = P₂ / 600.
> **Resposta:** 20 atm. A temperatura absoluta dobrou, e a pressão também.

## Equação de Clapeyron

Juntando as relações, chega-se à **equação de estado do gás ideal**:

    P · V = n · R · T

R é a **constante universal dos gases**: 0,082 atm·L/(mol·K) ou 8,31 J/(mol·K). Escolha a que combina com as unidades de P e V. Como n = m / M, também vale P·V = (m/M)·R·T, e a densidade fica d = P·M / (R·T). Assim, gás de maior massa molar é mais denso nas mesmas condições.

> [!resolvido] Massa de oxigênio num cilindro
> **Enunciado.** Um cilindro de 8,2 L contém O₂ a 30 atm e 27 °C. Qual a massa do gás?
> 1. T = 300 K. n = P·V / (R·T) = 30 × 8,2 / (0,082 × 300) = 246 / 24,6 = 10 mol.
> 2. m = 10 × 32 = 320 g.
> **Resposta:** 320 g de O₂.

## Misturas gasosas e lei de Dalton

Numa mistura, cada gás exerce a **pressão parcial** que teria se ocupasse sozinho o mesmo volume. A **lei de Dalton** diz que a pressão total é a soma das parciais. Para o gás i:

    Pᵢ = xᵢ · P total,  com xᵢ = nᵢ / n total

xᵢ é a **fração em mol**, igual à fração em volume nos gases ideais.

> [!resolvido] Ar de um reservatório
> **Enunciado.** Um cilindro de ar a 200 atm tem 21% de O₂ em mol. Qual a pressão parcial do oxigênio?
> 1. x = 0,21.
> 2. P = 0,21 × 200 = 42 atm.
> **Resposta:** 42 atm; os demais gases somam 158 atm.

Um cuidado vale para todas essas leis: nunca use graus Celsius. Dobrar a temperatura de 27 °C para 54 °C não dobra o volume, pois em kelvin a passagem é de 300 K a 327 K, um aumento de apenas 9%.

## Mapa da seção

O esquema indica a equação conforme o dado.

```mermaid Escolha da equação dos gases
flowchart TD
  A[O que fica constante?] --> B[Temperatura: Boyle]
  A --> C[Pressão: Charles]
  A --> D[Volume: Gay-Lussac]
  A --> E[Nenhuma: equação geral]
  F[Pede mol ou massa] --> G[P·V = n·R·T]
  H[Mistura] --> I[Dalton: Pᵢ = xᵢ·P total]
```

### Para fixar

- Temperatura nas leis dos gases é sempre em kelvin.
- Volumes iguais, na mesma P e T, têm o mesmo número de moléculas.
- Boyle: a T constante, o produto P·V não muda.
- Charles e Gay-Lussac: volume ou pressão proporcionais à temperatura absoluta.
- Clapeyron relaciona P, V, n e T por R.
- A pressão total é a soma das pressões parciais, cada uma igual à fração molar vezes o total.
