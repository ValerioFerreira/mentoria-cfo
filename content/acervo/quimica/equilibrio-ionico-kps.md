---
id: "quimica/equilibrio-ionico-kps"
titulo: "Produto de solubilidade e efeito do íon comum"
objetivo: "Escrever o Kps, relacioná-lo à solubilidade molar, prever precipitação e calcular o efeito do íon comum."
materias: ["quimica"]
base: [{"aula": "quimica/a11", "paginas": "12-13"}]
edital: ["geral:2.5a"]
prerequisitos: ["quimica/constante-equilibrio"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 15.1 Precipitation and Dissolution — https://openstax.org/books/chemistry-2e/pages/15-1-precipitation-and-dissolution — consultado em 2026-11-25"]
notas: "Acima da faixa usual (referência de 640 palavras): o material-base trata o assunto em duas páginas, insuficientes para o item de edital (precipitação, íon comum, solubilidade). Aviso de quadros: um resolvido por método. Aviso de cobertura: termos sobre autoprotólise e pH, que pertencem à seção de pH."
---

Sais chamados insolúveis, como o sulfato de bário usado em exames de imagem, na verdade se dissolvem um pouco. Entre o sólido e os íons que ele libera estabelece-se um equilíbrio, descrito pelo **produto de solubilidade**. Com ele se prevê quando um precipitado se forma, como removê-lo da água e por que um íon já presente reduz a dissolução.

No equilíbrio químico, a constante é o produto das concentrações dos produtos dividido pelo dos reagentes, sem incluir sólidos puros.

> [!objetivos]
> - Escrever a equação de dissolução e a expressão do Kps.
> - Converter Kps em solubilidade molar e vice-versa.
> - Prever precipitação pela comparação entre Q e Kps.
> - Calcular a solubilidade na presença de íon comum.
> - Relacionar pH e solubilidade de hidróxidos.

## Equilíbrio de dissolução

Quando se junta um sal pouco solúvel à água, além do que ela dissolve, sobra sólido no fundo, o **corpo de fundo**. Parte do sólido continua se dissolvendo, e íons da solução voltam a se depositar, no mesmo ritmo. A solução acima do sólido é **saturada**.

    BaSO₄(s) → Ba²⁺(aq) + SO₄²⁻(aq)    (eq.)

A marca (eq.) indica equilíbrio, com reação nos dois sentidos.

### A constante Kps

O sólido não entra na constante, que fica como um **produto** de concentrações:

    Kps = [Ba²⁺] · [SO₄²⁻]

Cada concentração é elevada ao **coeficiente** da equação. A tabela mostra o padrão para três tipos de composto.

| Sólido | Íons liberados | Kps |
| --- | --- | --- |
| AgCl | Ag⁺ e Cl⁻ | [Ag⁺][Cl⁻] |
| CaF₂ | Ca²⁺ e 2 F⁻ | [Ca²⁺][F⁻]² |
| Ca₃(PO₄)₂ | 3 Ca²⁺ e 2 PO₄³⁻ | [Ca²⁺]³[PO₄³⁻]² |

Kps depende da temperatura. **Quanto menor** o Kps, menos o sólido se dissolve, desde que se comparem compostos com a **mesma proporção** de íons.

A reação inversa, a **precipitação**, tem constante igual a 1/Kps. Um Kps minúsculo corresponde, portanto, a uma tendência enorme de os íons formarem o sólido.

## Solubilidade molar

A **solubilidade molar** (s) é a quantidade, em mol, que se dissolve por litro de solução saturada. A concentração de cada íon é s multiplicado pelo seu índice. A tabela dá a relação para os casos mais comuns, em água pura.

| Proporção cátion:ânion | Concentrações | Kps |
| --- | --- | --- |
| 1:1 (AgCl) | s e s | s² |
| 1:2 ou 2:1 (CaF₂, Ag₂SO₄) | s e 2s | 4s³ |
| 1:3 (Fe(OH)₃) | s e 3s | 27s⁴ |
| 3:2 (Ca₃(PO₄)₂) | 3s e 2s | 108s⁵ |

> [!resolvido] Do Kps à solubilidade
> **Enunciado:** calcule a solubilidade molar do CaF₂ em água, com Kps = 4,0 × 10⁻¹¹.
>
> **Raciocínio:** [Ca²⁺] = s e [F⁻] = 2s. Kps = s·(2s)² = 4s³. s³ = 1,0 × 10⁻¹¹ = 10 × 10⁻¹². A raiz cúbica dá cerca de 2,15 × 10⁻⁴.
>
> **Resposta:** s ≈ 2,2 × 10⁻⁴ mol/L, com [F⁻] ≈ 4,3 × 10⁻⁴ mol/L.

> [!resolvido] Da solubilidade ao Kps
> **Enunciado:** um sal MX, de proporção 1:1, dissolve 2,4 mg em 1,0 L de água. Sua massa molar é 200 g/mol. Qual o Kps?
>
> **Raciocínio:** n = 0,0024 / 200 = 1,2 × 10⁻⁵ mol; s = 1,2 × 10⁻⁵ mol/L. Kps = s².
>
> **Resposta:** Kps ≈ 1,4 × 10⁻¹⁰.

> [!pegadinha] Menor Kps nem sempre é menos solúvel
> Comparar Kps diretamente só vale para sais com a mesma proporção. O AgCl (Kps ≈ 1,6 × 10⁻¹⁰) dissolve cerca de 1,3 × 10⁻⁵ mol/L, menos que o CaF₂, apesar de o Kps do fluoreto ser menor.

## Prever a precipitação

O **quociente** Q tem a forma do Kps, com as concentrações **do momento**. O esquema resume as três situações.

```mermaid Previsão de precipitação comparando Q com Kps
flowchart TD
  A[Calcular Q depois da mistura] --> B{Comparar com Kps}
  B -->|Q menor| C[Insaturada: não precipita]
  B -->|Q igual| D[Saturada no limite]
  B -->|Q maior| E[Precipita até Q igualar Kps]
```

Ao misturar soluções, calcule primeiro a **diluição** de cada íon no volume total.

> [!resolvido] Há precipitado de iodeto de chumbo
> **Enunciado:** misturam-se volumes iguais de Pb(NO₃)₂ 0,0020 mol/L e NaI 0,0040 mol/L. Forma-se PbI₂ (Kps = 1,4 × 10⁻⁸)?
>
> **Raciocínio:** volumes iguais reduzem à metade: [Pb²⁺] = 0,0010 e [I⁻] = 0,0020. Q = [Pb²⁺][I⁻]² = 1,0 × 10⁻³ × 4,0 × 10⁻⁶ = 4,0 × 10⁻⁹.
>
> **Resposta:** Q é menor que Kps, logo não há precipitado.

Na **precipitação seletiva**, junta-se aos poucos um reagente a uma solução com vários íons. Precipita primeiro o composto que atinge seu Kps com a menor quantidade do reagente. Assim se separam metais no tratamento de efluentes.

## Efeito do íon comum

Se a solução já contém um dos íons do sólido, o equilíbrio se desloca para o lado do sólido, pelo princípio de Le Châtelier. A **solubilidade diminui**, e o Kps **não muda**.

Ao juntar Na₂SO₄ a uma solução saturada de BaSO₄, a concentração de sulfato sobe, a de bário cai, e mais sólido se deposita. O produto das duas volta a valer Kps.

> [!resolvido] AgCl em solução de cloreto
> **Enunciado:** qual a solubilidade do AgCl (Kps = 1,6 × 10⁻¹⁰) em NaCl 0,010 mol/L?
>
> **Raciocínio:** [Ag⁺] = s e [Cl⁻] = 0,010 + s, aproximadamente 0,010. 1,6 × 10⁻¹⁰ = s × 0,010.
>
> **Resposta:** s = 1,6 × 10⁻⁸ mol/L, cerca de 800 vezes menor que em água pura.

A aproximação de desprezar s diante da concentração do íon comum vale quando o Kps é muito pequeno. Se o resultado não ficar muito menor que essa concentração, a conta precisa ser feita por inteiro.

Um **íon inerte**, que não participa do equilíbrio, como o do nitrato de potássio numa solução saturada de BaSO₄, não produz esse efeito. Ao contrário, ele aumenta um pouco a solubilidade, porque a presença de muitas cargas ao redor dificulta o reencontro dos íons do sal. É o chamado efeito salino. Já acrescentar mais sólido não muda a solubilidade.

## pH e solubilidade

Em hidróxidos, o íon comum é o OH⁻. Aumentar o pH reduz a solubilidade; acidificar a aumenta, porque o H⁺ consome o OH⁻. Para o Mg(OH)₂ (Kps ≈ 8,9 × 10⁻¹²) em água, 4s³ = 8,9 × 10⁻¹², s ≈ 1,3 × 10⁻⁴, e a solução saturada tem [OH⁻] ≈ 2,6 × 10⁻⁴, pH perto de 10,4.

Se o pH for fixado por um tampão, usa-se o [OH⁻] imposto: [M²⁺] = Kps / [OH⁻]². Do mesmo modo, sais de ânions de ácidos fracos, como o carbonato de cálcio, dissolvem-se melhor em meio ácido, o que explica a corrosão do mármore por chuva ácida.

## Mapa da seção

A tabela reúne as ideias.

| Situação | O que fazer |
| --- | --- |
| Escrever Kps | produto dos íons, com expoentes |
| Achar s | substituir s, 2s, 3s |
| Misturar soluções | diluir e comparar Q com Kps |
| Íon comum | somar o íon presente e aproximar |
| Meio ácido | dissolve mais bases e carbonatos |

### Para fixar

- Kps é o produto das concentrações dos íons, cada uma elevada ao seu coeficiente; o sólido não entra.
- Em 1:1, Kps = s²; em 1:2, Kps = 4s³.
- Q maior que Kps indica precipitação; menor, solução insaturada.
- Compare Kps diretamente apenas entre sais de mesma proporção.
- O íon comum diminui a solubilidade sem alterar o Kps.
- Hidróxidos e carbonatos dissolvem-se mais em meio ácido.
