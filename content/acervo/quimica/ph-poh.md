---
id: "quimica/ph-poh"
titulo: "Produto iônico da água, pH e pOH"
objetivo: "Calcular pH e pOH de soluções de ácidos e bases fortes e fracos e de misturas, a partir do produto iônico da água."
materias: ["quimica"]
base: [{"aula": "quimica/a11", "paginas": "13-20"}]
edital: ["geral:2.5b"]
prerequisitos: ["quimica/constante-equilibrio"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 14.2 pH and pOH — https://openstax.org/books/chemistry-2e/pages/14-2-ph-and-poh — consultado em 2026-11-25", "OpenStax Chemistry 2e, 14.4 Hydrolysis of Salts (relação entre Ka, Kb e Kw) — https://openstax.org/books/chemistry-2e/pages/14-4-hydrolysis-of-salts — consultado em 2026-11-25"]
notas: ""
---

Acidez e basicidade decidem se uma água corrói tubulações, se o sangue funciona e se um produto derramado queima a pele. O **pH** é o número que resume essa característica. Esta seção parte da ionização da própria água e chega ao cálculo de pH de ácidos e bases, fortes e fracos.

Ácido, no sentido usado aqui, aumenta a concentração de H⁺ em água, e base aumenta a de OH⁻. Equações marcadas com **(eq.)** são reversíveis e estão em equilíbrio.

> [!objetivos]
> - Explicar a autoionização da água e usar o valor de Kw.
> - Calcular pH e pOH com logaritmos.
> - Obter o pH de ácidos e bases fortes, inclusive após diluição e mistura.
> - Calcular o pH de ácidos e bases fracos com Ka e Kb.
> - Relacionar pKa e pKb à força de ácidos e bases.

## Produto iônico da água

Solventes que têm hidrogênio capaz de sair como H⁺ são chamados **próticos** e transferem esse próton entre suas próprias moléculas. É a **autoionização** ou **autoprotólise**. O ácido acético faz isso, e a água também:

    H₂O + H₂O → H₃O⁺ + OH⁻    (eq.)

A forma simplificada é H₂O → H⁺ + OH⁻. Como a água é o solvente, fica fora da constante, e resta o **produto iônico**:

    Kw = [H⁺] · [OH⁻] = 1,0 × 10⁻¹⁴    (a 25 °C)

Em água pura, [H⁺] = [OH⁻] = 1,0 × 10⁻⁷ mol/L. A relação vale em **qualquer** solução aquosa: se uma concentração sobe, a outra desce. A tabela classifica o meio a 25 °C.

| Meio | Concentrações | pH |
| --- | --- | --- |
| Ácido | [H⁺] maior que [OH⁻] | menor que 7 |
| Neutro | [H⁺] igual a [OH⁻] | igual a 7 |
| Básico | [H⁺] menor que [OH⁻] | maior que 7 |

Kw **aumenta com a temperatura**. A 80 °C, a água pura tem pH próximo de 6,3 e continua **neutra**, porque [H⁺] e [OH⁻] seguem iguais.

> [!pegadinha] Neutro nem sempre é sete
> O pH 7 marca a neutralidade apenas a 25 °C. O critério geral é a igualdade entre [H⁺] e [OH⁻].

## pH e pOH

O **pH** é o logaritmo decimal negativo da concentração de H⁺, e o **pOH**, o da concentração de OH⁻:

    pH = −log [H⁺]          [H⁺] = 10^(−pH)
    pOH = −log [OH⁻]        [OH⁻] = 10^(−pOH)

Aplicando −log aos dois lados de Kw, obtém-se, a 25 °C:

    pH + pOH = 14

Como a escala é logarítmica, **uma unidade de pH** significa concentração de H⁺ **dez vezes** maior ou menor. Uma solução de pH 3 é cem vezes mais concentrada em H⁺ que uma de pH 5. A escala não termina em 0 nem em 14: soluções muito concentradas podem sair desse intervalo.

O quadro de logaritmos abaixo resolve a maioria das contas sem calculadora.

| Número | log aproximado |
| --- | --- |
| 2 | 0,30 |
| 3 | 0,48 |
| 5 | 0,70 |
| 7 | 0,85 |

Para [H⁺] = a × 10⁻ⁿ, o pH é n − log a. Com [H⁺] = 3,0 × 10⁻⁵, pH = 5 − 0,48 = 4,52.

Valores aproximados ajudam a conferir resultados: suco de limão perto de 2, café um pouco acima de 5, sangue pouco acima de 7 e amônia de limpeza perto de 12. Água de chuva limpa é levemente ácida, entre 5 e 6, pelo gás carbônico dissolvido.

## Ácidos e bases fortes

**Ácidos fortes** (HCl, HBr, HI, HNO₃, HClO₄, e o primeiro hidrogênio do H₂SO₄) e **bases fortes** (hidróxidos de metais alcalinos e os mais solúveis dos alcalino-terrosos) se separam em íons praticamente por completo. Não é preciso constante: a concentração dos íons vem direto da fórmula.

- HCl 0,0010 mol/L: [H⁺] = 10⁻³, pH = 3.
- Ca(OH)₂ 0,0050 mol/L: [OH⁻] = 2 × 0,0050 = 0,010, pOH = 2, pH = 12.

Num ácido com mais de um H⁺ forte, multiplique pela quantidade liberada. Para o H₂SO₄, provas simplificadas costumam admitir 2 H⁺ por molécula, embora a segunda ionização não seja completa.

> [!resolvido] Mistura de ácido e base fortes
> **Enunciado:** misturam-se 50 mL de HCl 0,10 mol/L e 50 mL de NaOH 0,080 mol/L. Qual o pH?
>
> **Raciocínio:** H⁺: 5,0 mmol. OH⁻: 4,0 mmol. Sobra 1,0 mmol de H⁺ em 100 mL: [H⁺] = 0,010 mol/L.
>
> **Resposta:** pH = 2.

### Diluição

Cada diluição de dez vezes eleva em 1 o pH de um ácido forte, e abaixa em 1 o de uma base forte. HCl de pH 3, diluído cem vezes, passa a pH 5.

Esse padrão tem um limite. Perto de 10⁻⁷ mol/L, o H⁺ da própria água deixa de ser desprezível. Uma solução de HCl 10⁻⁸ mol/L não tem pH 8: continua levemente ácida, com pH pouco abaixo de 7.

> [!pegadinha] Ácido não vira base
> Diluir um ácido o aproxima da neutralidade, mas nunca o torna básico.

## Ácidos e bases fracos

Ácidos e bases **fracos** se ionizam só em parte, e é preciso a constante de equilíbrio:

    HA + H₂O → H₃O⁺ + A⁻     Ka = [H⁺][A⁻] / [HA]    (eq.)
    B + H₂O → BH⁺ + OH⁻      Kb = [BH⁺][OH⁻] / [B]   (eq.)

Quanto **maior** Ka, mais forte o ácido. Define-se pKa = −log Ka e pKb = −log Kb: quanto **menor** o pKa, mais forte o ácido.

Para um par conjugado, as duas ionizações somadas dão a autoionização da água. Logo:

    Ka · Kb = Kw        pKa + pKb = 14

Um ácido forte tem base conjugada muito fraca, e vice-versa.

### Cálculo do pH

Chame de F a concentração colocada na solução e de x o que se ioniza. Desprezando o H⁺ da água, [H⁺] = [A⁻] = x e [HA] = F − x:

    Ka = x² / (F − x)

Se o ácido é bem fraco e não muito diluído, x é muito menor que F, e vale x ≈ √(Ka · F). Confira depois: a aproximação é boa se x for no máximo cerca de 5% de F. Caso contrário, resolva a equação do segundo grau.

> [!resolvido] Ácido acético
> **Enunciado:** qual o pH de CH₃COOH 0,10 mol/L, com Ka = 1,8 × 10⁻⁵?
>
> **Raciocínio:** x ≈ √(1,8 × 10⁻⁵ × 0,10) = √(1,8 × 10⁻⁶) ≈ 1,34 × 10⁻³. A razão x/F é 1,3%, aproximação válida.
>
> **Resposta:** pH = −log(1,34 × 10⁻³) ≈ 2,87.

> [!resolvido] Amônia
> **Enunciado:** qual o pH de NH₃ 0,10 mol/L, com Kb = 1,8 × 10⁻⁵?
>
> **Raciocínio:** [OH⁻] ≈ 1,34 × 10⁻³, pOH ≈ 2,87.
>
> **Resposta:** pH = 14 − 2,87 = 11,13.

### Quando a aproximação falha

O tratamento completo de um ácido fraco, com a água incluída nos balanços de massa e de carga, leva a uma equação cúbica. Ela quase nunca é necessária. Desprezando só o H⁺ da água, resta uma equação do segundo grau, x² + Ka·x − Ka·F = 0, resolvida pela fórmula de Bhaskara.

> [!resolvido] Ácido de constante maior
> **Enunciado:** qual o pH de um ácido fraco 0,010 mol/L com Ka = 1,0 × 10⁻³?
>
> **Raciocínio:** a aproximação daria x ≈ 3,2 × 10⁻³, ou 32% de F, o que é inaceitável. Resolvendo x² + 10⁻³x − 10⁻⁵ = 0, a raiz positiva é x ≈ 2,7 × 10⁻³.
>
> **Resposta:** pH ≈ 2,57, com grau de dissociação de 27%.

A fração ionizada, α = x / F, chama-se **grau de dissociação** ou de ionização. Nas bases fracas, o raciocínio é igual, trocando [H⁺] por [OH⁻] e Ka por Kb.

O gás carbônico dissolvido em água ilustra o mesmo método. Se há 1,0 × 10⁻⁵ mol/L de CO₂ e a constante para CO₂ + H₂O → H⁺ + HCO₃⁻ (eq.) vale 4,0 × 10⁻⁷, então x² ≈ 4,0 × 10⁻¹² e x ≈ 2,0 × 10⁻⁶. Aqui x é 20% de F, e a conta completa dá cerca de 1,8 × 10⁻⁶: pH próximo de 5,7.

### Reação com base forte

Uma base forte neutraliza um ácido fraco **por completo** na proporção da equação. Calcule primeiro os mols que reagem e depois o equilíbrio do que restou. Se sobrar ácido junto com o ânion formado, há um tampão, e na proporção 1:1 o pH é igual ao pKa. Misturando volumes iguais de ácido acético 0,20 mol/L e NaOH 0,10 mol/L, metade do ácido vira acetato, e o pH fica em torno de 4,7.

### pH e precipitação de hidróxidos

Se um hidróxido pouco solúvel está numa solução de pH conhecido, o pH fornece [OH⁻], e o produto de solubilidade (Kps) fornece a concentração do metal que resta dissolvido. Para um hidróxido M(OH)₂ com Kps = 1,0 × 10⁻¹⁴, em pH 11, o pOH vale 3 e [OH⁻] = 10⁻³. Como Kps = [M²⁺][OH⁻]², resulta [M²⁺] = 10⁻¹⁴ / 10⁻⁶ = 10⁻⁸ mol/L. Elevar o pH é, por isso, uma forma de precipitar metais de efluentes.

## Mapa da seção

O esquema indica o caminho do cálculo.

```mermaid Roteiro para o cálculo de pH
flowchart TD
  A[Há reação entre ácido e base?] -->|sim| B[Calcular o excesso]
  A -->|não| C{Forte ou fraco?}
  B --> C
  C -->|forte| D[Concentração direta dos íons]
  C -->|fraco| E[Usar Ka ou Kb]
  D --> F[Aplicar o logaritmo]
  E --> F
```

### Para fixar

- A 25 °C, Kw = [H⁺][OH⁻] = 10⁻¹⁴ e pH + pOH = 14.
- Uma unidade de pH corresponde a um fator de dez em [H⁺].
- Neutralidade é [H⁺] = [OH⁻]; o valor 7 vale a 25 °C.
- Em base como Ca(OH)₂, [OH⁻] é o dobro da concentração.
- Em ácido fraco, [H⁺] ≈ √(Ka·F) quando a ionização é pequena.
- Quanto maior Ka, menor pKa e mais forte o ácido.
- Para par conjugado, Ka·Kb = Kw.
