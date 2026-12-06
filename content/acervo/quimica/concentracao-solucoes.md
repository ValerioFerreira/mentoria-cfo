---
id: "quimica/concentracao-solucoes"
titulo: "Concentração das soluções"
objetivo: "Calcular e converter concentração comum, molar, molal, fração molar, títulos, ppm e ppb a partir dos dados de uma solução."
materias: ["quimica"]
base: [{"aula": "quimica/a09", "paginas": "15-24"}]
edital: ["geral:1.8b"]
prerequisitos: ["quimica/mol-massa-molar-volume-molar"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 3.4 Other Units for Solution Concentrations — https://openstax.org/books/chemistry-2e/pages/3-4-other-units-for-solution-concentrations — consultado em 2026-11-25", "OpenStax Chemistry 2e, 11.4 Colligative Properties (fração molar e molalidade) — https://openstax.org/books/chemistry-2e/pages/11-4-colligative-properties — consultado em 2026-11-25", "OpenStax Chemistry 2e, 11.2 Electrolytes — https://openstax.org/books/chemistry-2e/pages/11-2-electrolytes — consultado em 2026-11-25"]
notas: "Aviso de cobertura (0,56): os termos que faltam vêm de exemplos e exercícios do texto-base (H2SiF6, suco, nitritos, pedra, valores numéricos); os conceitos foram cobertos com exemplos próprios."
---

Dizer que há sal na água não basta: é preciso informar quanto. A **concentração** é essa informação, e aparece no rótulo do soro, no laudo de potabilidade e em quase todo cálculo químico feito em solução. Esta seção apresenta as formas de expressá-la, o que cada uma coloca no numerador e no denominador e como passar de uma para outra.

> [!objetivos]
> - Diferenciar densidade de concentração.
> - Calcular concentração comum, concentração molar, títulos e porcentagens.
> - Distinguir molalidade de molaridade e calcular fração molar.
> - Usar ppm e ppb e converter entre unidades.
> - Obter a concentração dos íons de um eletrólito forte.

## Soluto, solução e densidade

O **soluto** é o que está dissolvido, o **solvente** é o meio e a **solução** é o conjunto. Em todas as fórmulas abaixo, vale marcar com cuidado a qual dos três se refere cada grandeza. A convenção mais usada indica o soluto com o índice 1, o solvente com 2 e a solução sem índice.

    massa da solução = massa do soluto + massa do solvente
    m = m₁ + m₂

As massas se somam sempre. Os volumes nem sempre: ao misturar etanol e água, o volume final é um pouco menor que a soma.

**Densidade** é a razão entre a massa e o volume de um corpo, aqui a própria solução:

    d = m / V

Ela usa a massa **total**. A **concentração** compara só a parte de soluto com o volume ou a massa de referência. Uma solução de sal pode ter densidade de 1.150 g/L e concentração de 200 g/L: cada litro pesa 1.150 g, dos quais 200 g são sal.

Equivalências que economizam tempo: 1 cm³ = 1 mL; 1 dm³ = 1 L; 1 m³ = 1.000 L; 1 g/mL = 1 kg/L = 1.000 g/L.

As duas grandezas podem aparecer em g/L, e por isso se confundem. Na densidade, o numerador é a massa de toda a solução. Na concentração comum, é apenas a massa do soluto. No SI, a unidade de densidade é kg/m³.

A densidade de um sólido irregular também se mede com uma proveta. Se a água marca 30 mL e passa a 42 mL quando se mergulha uma peça metálica de 96 g, o volume da peça é 12 mL, e d = 96 / 12 = 8,0 g/mL.

## Concentração comum e concentração molar

### Concentração comum

A **concentração comum** (C), ou concentração em massa, é a massa de soluto por volume de **solução**:

    C = m₁ / V      (g/L, mg/L, g/mL)

Um frasco com 9 g de NaCl por litro de solução tem C = 9 g/L.

### Concentração molar

A **concentração em quantidade de matéria** (M), também chamada concentração molar ou molaridade, é o número de mols de soluto por litro de solução:

    M = n₁ / V      (mol/L)
    n₁ = m₁ / MM₁
    M = m₁ / (MM₁ · V)

Daí sai a ponte entre as duas: **C = M · MM**. A antiga escrita "solução 2 M" ou "2 molar" significa 2 mol/L.

> [!resolvido] Da massa às duas concentrações
> **Enunciado:** 11,7 g de NaCl (MM = 58,5 g/mol) são dissolvidos em água até 500 mL de solução. Calcule C e M.
>
> **Raciocínio:** V = 0,500 L. C = 11,7 / 0,500 = 23,4 g/L. n = 11,7 / 58,5 = 0,200 mol. M = 0,200 / 0,500 = 0,400 mol/L.
>
> **Resposta:** C = 23,4 g/L e M = 0,400 mol/L. Confira: 0,400 × 58,5 = 23,4.

> [!resolvido] Massa necessária
> **Enunciado:** que massa de NaOH (40 g/mol) existe em 250 mL de solução 0,20 mol/L?
>
> **Raciocínio:** n = M · V = 0,20 × 0,250 = 0,050 mol. m = n · MM = 0,050 × 40 = 2,0 g.
>
> **Resposta:** 2,0 g.

### Concentração dos íons

A concentração calculada com a fórmula do soluto é a concentração **da substância adicionada**. Se ele é um eletrólito forte, separa-se em íons, e cada íon tem a sua concentração, dada pelos índices da fórmula. A tabela mostra o efeito para soluções 0,10 mol/L.

| Soluto (0,10 mol/L) | Dissociação | Cátion | Ânion |
| --- | --- | --- | --- |
| KNO₃ | K⁺ + NO₃⁻ | 0,10 | 0,10 |
| CaCl₂ | Ca²⁺ + 2 Cl⁻ | 0,10 | 0,20 |
| Na₃PO₄ | 3 Na⁺ + PO₄³⁻ | 0,30 | 0,10 |
| Al₂(SO₄)₃ | 2 Al³⁺ + 3 SO₄²⁻ | 0,20 | 0,30 |

Colchetes indicam concentração molar: [Cl⁻] = 0,20 mol/L. Eletrólitos fracos, como o ácido acético, não obedecem a essa conta direta, porque só uma pequena parte se ioniza.

> [!pegadinha] Pergunta sobre o íon
> Em 22,2 g de CaCl₂ (111 g/mol) por 2,0 L, a solução é 0,10 mol/L em CaCl₂, mas [Cl⁻] = 0,20 mol/L. A alternativa com 0,10 mol/L está ali para quem esqueceu o índice 2.

## Títulos e porcentagens

O **título** (τ) é uma razão entre quantidades da mesma natureza, sem unidade. Multiplicado por 100, vira porcentagem. A tabela compara as três porcentagens usadas.

| Expressão | Conta | Exemplo de leitura |
| --- | --- | --- |
| % m/m | massa de soluto / massa de solução × 100 | HCl 37% m/m: 37 g em 100 g de solução |
| % v/v | volume de soluto / volume de solução × 100 | álcool 70% v/v: 70 mL de etanol em 100 mL |
| % m/v | massa de soluto (g) / volume de solução (mL) × 100 | soro 0,9% m/v: 0,9 g em 100 mL |

O título em massa fica sempre entre 0 e 1, e vale:

    τ = m₁ / (m₁ + m₂)

A porcentagem m/v mistura massa e volume. Ela é usada em medicamentos e reagentes, mas não é um título puro.

### Relação com densidade e molaridade

Combinando as definições, obtém-se a conversão mais cobrada:

    C = d · τ          (d em g/L)
    M = (1.000 · d · τ) / MM          (d em g/mL)

Ela é indispensável para reagentes comerciais, cujo rótulo traz densidade e porcentagem em massa.

> [!resolvido] Do rótulo para a molaridade
> **Enunciado:** um ácido clorídrico concentrado tem 36,5% m/m e densidade 1,20 g/mL. Qual a concentração molar? (HCl = 36,5 g/mol)
>
> **Raciocínio:** 1 L pesa 1.200 g. Desses, 36,5% são HCl: 0,365 × 1.200 = 438 g. n = 438 / 36,5 = 12,0 mol, em 1 L.
>
> **Resposta:** 12,0 mol/L.

Quem não quiser decorar a fórmula pode imaginar exatamente 1 L de solução: calcula a massa total pela densidade, depois a do soluto pela porcentagem e, por fim, os mols.

> [!pegadinha] Volume da solução, não do solvente
> Dissolver 10 g de um sal em 50 mL de água não produz, a rigor, uma solução 20% m/v, porque o volume final não é 50 mL. A definição exige o volume da solução; o enunciado precisa informá-lo ou autorizar a aproximação.

## Molalidade e fração molar

Duas medidas não usam volume, e por isso **não variam com a temperatura**: massas e mols não mudam quando o líquido se dilata.

### Molalidade

A **molalidade** (W ou m) é a quantidade de matéria do soluto por quilograma de **solvente**:

    W = n₁ / m₂(kg)      (mol/kg)

Em água, a 25 °C, a densidade é próxima de 1 g/mL, e 1 L de água tem cerca de 1 kg. Soluções aquosas bem diluídas têm, por isso, molalidade quase igual à molaridade.

### Fração molar

A **fração molar** (x) de um componente é a razão entre seus mols e o total de mols da mistura:

    x₁ = n₁ / (n₁ + n₂)
    x₂ = n₂ / (n₁ + n₂)
    x₁ + x₂ = 1

Não tem unidade e varia de 0 a 1. Com três ou mais componentes, o denominador soma todos. Em gases, a fração molar vezes a pressão total dá a pressão parcial do componente.

> [!resolvido] Molalidade, fração molar e título
> **Enunciado:** 18 g de glicose (180 g/mol) são dissolvidos em 360 g de água (18 g/mol).
>
> **Raciocínio:** n₁ = 18 / 180 = 0,10 mol. n₂ = 360 / 18 = 20 mol. W = 0,10 / 0,360 = 0,28 mol/kg. x₁ = 0,10 / 20,10 ≈ 0,0050. τ = 18 / 378 ≈ 0,048.
>
> **Resposta:** W ≈ 0,28 mol/kg; x₁ ≈ 0,0050; título ≈ 4,8% m/m.

> [!pegadinha] Quilograma de solvente
> A troca clássica é "mol por litro de solvente" ou "mol por quilograma de solução". Molaridade usa **litro de solução**; molalidade usa **quilograma de solvente**.

## Partes por milhão e por bilhão

Para quantidades muito pequenas, como contaminantes na água, usam-se:

- **ppm**: partes de soluto por milhão (10⁶) de partes da solução;
- **ppb**: partes por bilhão (10⁹).

    ppm = (parte / total) × 10⁶
    ppb = (parte / total) × 10⁹

A comparação precisa usar a mesma grandeza: massa com massa ou volume com volume. Como 1 kg tem um milhão de miligramas, 1 ppm em massa equivale a 1 mg/kg. Numa solução **aquosa diluída**, 1 L pesa praticamente 1 kg, e então:

    1 mg/L ≈ 1 ppm
    1 µg/L ≈ 1 ppb

Em gases, ppm costuma ser em volume: 400 ppm de CO₂ no ar são 400 mL em 1.000.000 mL. A aproximação com mg/L **não** vale para o ar.

> [!resolvido] Porcentagem e ppm
> **Enunciado:** uma amostra de água de reservatório tem 0,30 mg de um íon em 250 mL. Expresse em ppm. Quanto vale 0,002% m/m em ppm?
>
> **Raciocínio:** 0,30 mg / 0,250 L = 1,2 mg/L ≈ 1,2 ppm. Em porcentagem, multiplica-se por 10⁴ para obter ppm: 0,002 × 10.000 = 20.
>
> **Resposta:** 1,2 ppm; 20 ppm.

Vale guardar a escada de conversão: 1% equivale a 10.000 ppm. Para passar de porcentagem a ppm, multiplique por 10⁴; de ppm a ppb, multiplique por 10³. O título e as porcentagens são grandezas adimensionais, e ppm e ppb também.

### Normalidade

A **normalidade** (N) conta equivalentes por litro: N = k · M. O fator k é o número de H⁺ ionizáveis de um ácido, de OH⁻ de uma base ou a carga total dos cátions de um sal. H₂SO₄ 0,5 mol/L é 1 N em reação de neutralização completa. A unidade está em desuso, porque depende da reação considerada. Prefira sempre mol/L.

## Como resolver um problema

Siga a mesma rotina em qualquer enunciado. O fluxograma a resume.

```mermaid Roteiro para problemas de concentração
flowchart TD
  A[Identificar o que se pede] --> B[Separar soluto, solvente e solução]
  B --> C[Converter unidades]
  C --> D{Há reação?}
  D -->|sim| E[Balancear e usar mols]
  D -->|não| F[Aplicar a definição]
  E --> G[Conferir unidade e ordem de grandeza]
  F --> G
```

Quando houver reação, converta tudo para mol, use a proporção da equação balanceada e só no fim volte para a unidade pedida. Se não lembrar da fórmula, aplique uma regra de três com as unidades escritas: 1 mol corresponde à massa molar, em gramas, e a 6,022 × 10²³ entidades (e, para um gás ideal a 0 °C e 1 atm, a cerca de 22,4 L). Quantas moléculas há em 9,0 g de água? São 9,0 / 18 = 0,50 mol, ou seja, 3,0 × 10²³ moléculas.

### Do íon desejado ao reagente

Muitos problemas dão a concentração de um íon e pedem a quantidade do composto que o fornece. O caminho é converter a massa do íon em mols, dividir pelo número de íons em cada fórmula e multiplicar pela massa molar do composto.

> [!resolvido] Composto que fornece o íon
> **Enunciado:** uma água deve conter 0,95 mg/L de fluoreto (19 g/mol), fornecido por fluorossilicato de sódio, Na₂SiF₆ (188 g/mol). Que concentração do sal é necessária?
>
> **Raciocínio:** n(F⁻) = 0,00095 g / 19 = 5,0 × 10⁻⁵ mol por litro. Cada fórmula tem 6 átomos de flúor: n(sal) = 5,0 × 10⁻⁵ / 6 = 8,33 × 10⁻⁶ mol. Massa = 8,33 × 10⁻⁶ × 188 = 1,57 × 10⁻³ g.
>
> **Resposta:** cerca de 1,6 mg/L do sal, admitindo que todo o flúor fique disponível como fluoreto.

### Do cálculo ao frasco

Calculada a concentração, o preparo segue sempre a mesma ordem. Pesa-se o soluto em balança, transfere-se tudo, sem perdas, para um balão volumétrico e dissolve-se com parte da água. Completa-se até a linha do menisco, tampa-se o balão e homogeneíza-se, invertendo-o várias vezes. Quando o reagente é líquido, mede-se volume em vez de massa. Para obter 49 g de ácido sulfúrico puro (d = 1,84 g/mL), medem-se 49 / 1,84 ≈ 26,6 mL; em reagente com pureza menor que 100%, divide-se ainda pela fração em massa.

Quanto à solubilidade, lembre-se de que o cálculo só faz sentido se o soluto se dissolver por inteiro: nitratos e sais de sódio, potássio e amônio são solúveis em água, enquanto o cloreto, o brometo e o iodeto de prata são praticamente insolúveis (o fluoreto de prata, ao contrário, é solúvel).

## Mapa da seção

A tabela reúne as formas de expressar concentração.

| Grandeza | Numerador | Denominador | Unidade |
| --- | --- | --- | --- |
| Comum (C) | massa de soluto | volume de solução | g/L |
| Molar (M) | mols de soluto | litro de solução | mol/L |
| Molalidade (W) | mols de soluto | kg de solvente | mol/kg |
| Fração molar (x) | mols do componente | mols totais | sem unidade |
| Título (τ) | massa de soluto | massa de solução | sem unidade |
| ppm | parte | 10⁶ partes | mg/kg |

### Para fixar

- Densidade usa a massa de toda a solução; concentração usa a do soluto.
- C = M · MM, e M = 1.000 · d · τ / MM com d em g/mL.
- Molaridade é por litro de solução; molalidade, por quilograma de solvente.
- Frações molares de todos os componentes somam 1.
- A concentração de cada íon segue os índices da fórmula do eletrólito forte.
- Em água diluída, 1 mg/L equivale a 1 ppm e 1 µg/L a 1 ppb.
- 1% corresponde a 10.000 ppm.
- Molalidade e fração molar não mudam com a temperatura.
