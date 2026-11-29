---
id: "quimica/hidrolise-tampao-ostwald"
titulo: "Lei de Ostwald, hidrólise e solução tampão"
objetivo: "Relacionar grau de ionização e diluição, prever o pH de soluções salinas e calcular o pH de soluções tampão."
materias: ["quimica"]
base: [{"aula": "quimica/a11", "paginas": "21-27"}]
edital: ["geral:2.5b"]
prerequisitos: ["quimica/ph-poh"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 14.4 Hydrolysis of Salts — https://openstax.org/books/chemistry-2e/pages/14-4-hydrolysis-of-salts — consultado em 2026-11-25", "OpenStax Chemistry 2e, 14.6 Buffers — https://openstax.org/books/chemistry-2e/pages/14-6-buffers — consultado em 2026-11-25", "OpenStax Chemistry 2e, 14.7 Acid-Base Titrations — https://openstax.org/books/chemistry-2e/pages/14-7-acid-base-titrations — consultado em 2026-11-25"]
notas: "A hidrólise de sais é cobrada pelo item de edital, mas quase não aparece nas páginas-base; foi escrita a partir da fonte oficial (OpenStax 14.4)."
---

Diluir um ácido fraco muda a fração que se ioniza. Dissolver um sal pode deixar a água ácida ou básica. E certas misturas, como as do sangue, quase não mudam de pH quando recebem ácido ou base. Esta seção trata desses três comportamentos do equilíbrio em solução: a **lei de Ostwald**, a **hidrólise** de sais e a **solução tampão**.

A 25 °C, pH = −log [H⁺], pH + pOH = 14 e Ka · Kb = Kw = 10⁻¹⁴ para um par conjugado. Quanto maior Ka, mais forte o ácido, e pKa = −log Ka. Equações marcadas com **(eq.)** estão em equilíbrio.

> [!objetivos]
> - Deduzir e aplicar a lei de diluição de Ostwald.
> - Prever se a solução de um sal será ácida, básica ou neutra.
> - Calcular o pH de uma solução salina por meio da constante de hidrólise.
> - Explicar a ação de um tampão e usar a equação de Henderson-Hasselbalch.

## Lei de diluição de Ostwald

Considere um ácido fraco HA, de concentração inicial F (também chamada concentração formal, a quantidade colocada na solução), com **grau de ionização** α, a fração das moléculas que se ioniza. A tabela mostra as concentrações.

| Etapa | HA | H⁺ | A⁻ |
| --- | --- | --- | --- |
| Início | F | 0 | 0 |
| Reage ou forma | −αF | +αF | +αF |
| Equilíbrio | F(1 − α) | αF | αF |

Substituindo na constante de ionização, um F se cancela:

    Ka = α² · F / (1 − α)

Essa é a **lei de Ostwald**. Para eletrólitos bem fracos, com α pequeno (até cerca de 5%), 1 − α é quase 1, e:

    Ka ≈ α² · F          α ≈ √(Ka / F)

Vale igualmente para bases fracas, com Kb. Ela mostra que **diluir aumenta o grau de ionização**: quando F diminui, α cresce, e tende a 100% em diluição extrema. A concentração de H⁺, porém, **diminui**, porque o efeito da diluição é maior que o ganho de ionização: [H⁺] = αF ≈ √(Ka·F).

> [!resolvido] Grau de ionização antes e depois de diluir
> **Enunciado:** um ácido HA tem Ka = 8,0 × 10⁻⁶. Calcule α em 0,020 mol/L e após diluir quatro vezes.
>
> **Raciocínio:** α = √(8,0 × 10⁻⁶ / 0,020) = √(4,0 × 10⁻⁴) = 0,020. Com F = 0,0050: α = √(1,6 × 10⁻³) = 0,040.
>
> **Resposta:** α passa de 2% a 4%. [H⁺] cai de 4,0 × 10⁻⁴ para 2,0 × 10⁻⁴ mol/L.

> [!pegadinha] Constante não muda com a diluição
> Diluir altera α e as concentrações, mas **não** altera Ka, que depende só da temperatura.

## Hidrólise de sais

**Hidrólise** é a reação de um íon do sal com a água, que gera H⁺ ou OH⁻. Só reagem de modo apreciável os íons que vêm de um **ácido fraco** ou de uma **base fraca**. Íons de ácidos fortes, como Cl⁻ e NO₃⁻, e de bases fortes, como Na⁺ e K⁺, praticamente não reagem.

O ânion de um ácido fraco captura H⁺ da água e libera OH⁻:

    CH₃COO⁻ + H₂O → CH₃COOH + OH⁻    (eq.)

O cátion de uma base fraca doa H⁺:

    NH₄⁺ + H₂O → NH₃ + H₃O⁺    (eq.)

Cátions metálicos pequenos e de carga alta, como Al³⁺ e Fe³⁺, cercados de água, também deixam a solução ácida.

A tabela resume os quatro casos.

| Sal formado de | Exemplo | Quem hidrolisa | Solução |
| --- | --- | --- | --- |
| Ácido forte e base forte | NaCl | nenhum íon | neutra |
| Ácido fraco e base forte | CH₃COONa | ânion | básica |
| Ácido forte e base fraca | NH₄Cl | cátion | ácida |
| Ácido fraco e base fraca | CH₃COONH₄ | ambos | depende de Ka e Kb |

No último caso, se Ka for maior que Kb, a solução é ácida; se menor, básica; se iguais, praticamente neutra.

Um atalho: numa solução salina, o caráter segue o "pai" mais forte. Ácido forte com base fraca dá meio ácido, base forte com ácido fraco dá meio básico, e dois fortes dão meio neutro.

### Constante de hidrólise

Para o ânion, Kh é a própria constante básica da base conjugada; para o cátion, a ácida do ácido conjugado:

    Kh = Kw / Ka      (ânion de ácido fraco)
    Kh = Kw / Kb      (cátion de base fraca)

> [!resolvido] pH do acetato de sódio
> **Enunciado:** qual o pH de CH₃COONa 0,10 mol/L, com Ka do ácido acético 1,8 × 10⁻⁵?
>
> **Raciocínio:** Kh = 10⁻¹⁴ / 1,8 × 10⁻⁵ ≈ 5,6 × 10⁻¹⁰. [OH⁻] ≈ √(5,6 × 10⁻¹⁰ × 0,10) = √(5,6 × 10⁻¹¹) ≈ 7,5 × 10⁻⁶. pOH ≈ 5,13.
>
> **Resposta:** pH ≈ 8,87, solução básica.

## Solução tampão

**Tampão** é a solução que **resiste a mudanças de pH** ao receber pequenas quantidades de ácido ou base, ou ao ser diluída moderadamente. Contém quantidades apreciáveis de um **par conjugado fraco**:

- ácido fraco e sal do mesmo ânion, como CH₃COOH e CH₃COONa;
- base fraca e sal do mesmo cátion, como NH₃ e NH₄Cl.

Um ácido forte com seu sal, como HCl e NaCl, **não** forma tampão.

### Como age

No tampão acético, cada componente cuida de um tipo de invasor:

    ácido adicionado:  H⁺ + CH₃COO⁻ → CH₃COOH
    base adicionada:   OH⁻ + CH₃COOH → CH₃COO⁻ + H₂O

O invasor forte é convertido numa espécie fraca, e o pH varia pouco. O sangue tem como principal tampão o par H₂CO₃ e HCO₃⁻, que mantém o pH pouco acima de 7,3.

O esquema mostra o destino de cada adição.

```mermaid Ação de um tampão formado por ácido fraco e sua base conjugada
flowchart LR
  A[Chega H+] --> B[Base conjugada consome]
  C[Chega OH-] --> D[Ácido fraco consome]
  B --> E[pH quase constante]
  D --> E
```

### Equação de Henderson-Hasselbalch

Isolando [H⁺] na expressão de Ka e aplicando −log:

    pH = pKa + log ([A⁻] / [HA])

Para base fraca B e seu ácido conjugado:

    pOH = pKb + log ([BH⁺] / [B])

Como os dois componentes estão no mesmo volume, a razão pode usar **mols**. Com quantidades iguais, log 1 = 0 e **pH = pKa**. Dez vezes mais base que ácido eleva o pH em 1 unidade acima do pKa; o inverso o abaixa em 1.

> [!resolvido] Tampão antes e depois de ácido forte
> **Enunciado:** 1,0 L contém 0,10 mol de ácido acético e 0,10 mol de acetato (pKa = 4,74). Qual o pH antes e depois de receber 0,010 mol de HCl?
>
> **Raciocínio:** antes, pH = 4,74. O H⁺ consome acetato: ficam 0,090 mol de acetato e 0,110 de ácido. pH = 4,74 + log(0,090 / 0,110) = 4,74 − 0,09.
>
> **Resposta:** de 4,74 para 4,65. Na água pura, a mesma adição levaria o pH a 2.

### Capacidade e faixa útil

A **capacidade tamponante** é quanto de ácido ou base a solução absorve antes de o pH mudar muito, algo como uma unidade. Ela **cresce com as concentrações** dos componentes e é maior quando [ácido] ≈ [base]. A faixa útil costuma ser pKa ± 1. Escolhe-se, então, o par cujo pKa esteja perto do pH desejado. Esgotado um dos componentes, o tampão deixa de funcionar.

Numa titulação de ácido fraco com base forte, forma-se um tampão antes da equivalência, e na metade do volume de equivalência vale pH = pKa. No preparo em laboratório, é comum dissolver o ácido, ajustar o pH com base forte, formando a base conjugada no próprio frasco, e só depois completar o volume.

> [!pegadinha] Tampão não é neutralidade
> Tampão mantém o pH quase constante em torno de um valor que pode ser ácido ou básico. Ele não torna a solução neutra, nem resiste a qualquer quantidade de ácido.

## Mapa da seção

A tabela retoma as relações.

| Fenômeno | Relação principal |
| --- | --- |
| Ostwald | Ka = α²F/(1 − α) |
| Hidrólise | Kh = Kw/Ka ou Kw/Kb |
| Tampão | pH = pKa + log([A⁻]/[HA]) |

### Para fixar

- Diluir um eletrólito fraco aumenta α, mas não altera Ka.
- Sal de ácido fraco e base forte dá solução básica; de ácido forte e base fraca, ácida.
- NaCl e KNO₃ não sofrem hidrólise apreciável.
- Tampão exige par conjugado fraco em quantidades apreciáveis.
- Com [A⁻] = [HA], o pH é igual ao pKa.
- A capacidade tamponante cresce com a concentração e a faixa útil é de cerca de pKa ± 1.
