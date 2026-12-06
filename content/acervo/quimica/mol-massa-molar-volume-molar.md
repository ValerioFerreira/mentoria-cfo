---
id: "quimica/mol-massa-molar-volume-molar"
titulo: "Mol, massa molar e volume molar"
objetivo: "Converter massa, quantidade de matéria, número de partículas, volume e densidade usando mol, massa molar e volume molar."
materias: ["quimica"]
base: [{"aula": "quimica/a00", "paginas": "63-68"}, {"aula": "quimica/a07", "paginas": "6-10"}]
edital: ["geral:1.2b", "geral:1.7b"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-16"
fontes: ["NIST, Redefining the Mole — https://www.nist.gov/si-redefinition/redefining-mole — consultado em 2026-11-25", "NIST, CODATA Fundamental Physical Constants — https://physics.nist.gov/cuu/Constants/Table/allascii.txt — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 3.1 Formula Mass and the Mole Concept — https://openstax.org/books/chemistry-2e/pages/3-1-formula-mass-and-the-mole-concept — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 9.3 Stoichiometry of Gaseous Substances, Mixtures, and Reactions — https://openstax.org/books/chemistry-2e/pages/9-3-stoichiometry-of-gaseous-substances-mixtures-and-reactions — consultado em 2026-11-25"]
notas: "Correção e costura concluídas. Acrescentada a parte de grandezas, unidades e densidade (tópico da ficha). A dilatação anômala da água, citada na matéria-prima de costura, não pertence aos blocos nem aos tópicos desta seção e ficou fora. Cobertura 0,59: termos restantes vêm de exemplos do material-base."
costura: "feita"
origem: [{"trecho": "quimica/a00/s04", "partes": ["O Conceito de Mol e a Constante de Avogadro", "Massa Molar e Relação Fundamental da Quantidade de Matéria", "Volume Molar de Gases nas CNTP", "Exercício Resolvido Integrado"]}]
blocos: [{"titulo": "O Conceito de Mol e a Constante de Avogadro", "trecho": "quimica/a00/s04"}, {"titulo": "Massa Molar e Relação Fundamental da Quantidade de Matéria", "trecho": "quimica/a00/s04"}, {"titulo": "Volume Molar de Gases nas CNTP", "trecho": "quimica/a00/s04"}, {"titulo": "Exercício Resolvido Integrado", "trecho": "quimica/a00/s04"}]
---
Átomos e moléculas são contados em quantidades enormes, mas no laboratório e na indústria o que se mede é massa e volume. O mol liga essas duas pontas. Esta seção ensina a passar de gramas para partículas, de partículas para litros de gás e de volume para massa, o repertório de quase todo cálculo químico.

> [!objetivos]
> - Definir mol e usar a constante de Avogadro para contar partículas.
> - Relacionar massa, massa molar e quantidade de matéria.
> - Aplicar o volume molar dos gases em condições definidas.
> - Converter unidades de massa e volume e usar a densidade.

## O Conceito de Mol e a Constante de Avogadro

Uma gota de água tem uma quantidade de moléculas com mais de vinte algarismos. Contar uma a uma é impossível, e por isso se conta em pacotes. Quem compra ovos pede dúzias: cinco dúzias são 60 ovos. Quem conta carros num pátio pode falar em dezenas. Do mesmo modo, o **mol** reúne um número fixo de entidades, só que absurdamente grande. A ideia serve para qualquer coisa que possa ser contada, mas só é útil para partículas: um mol de qualquer coisa visível seria maior do que tudo o que se consegue imaginar.

Para escrever o número por extenso, são 602 seguidos de 21 zeros, ou cerca de 602 sextilhões. Não é possível pesar átomos um a um, mas é fácil pesar um conjunto com esse tamanho: ele cabe numa balança de bancada.

### Definição atual

O mol é a unidade da grandeza **quantidade de matéria** no Sistema Internacional. Desde a revisão de 2019, um mol contém **exatamente 6,02214076 × 10²³** entidades elementares especificadas. Esse número, com a unidade mol⁻¹, é a **constante de Avogadro** (Nₐ). Nos cálculos, usa-se 6,02 × 10²³ ou 6,0 × 10²³.

Antes dessa revisão, o mol era definido como a quantidade de átomos contida em 12 g de carbono-12. Hoje o número é fixado diretamente. A massa de um mol de carbono-12 continua praticamente 12 g, mas deixou de ser exata por definição. Para os cálculos escolares, nada muda.

### O que se conta

A entidade precisa ser informada: átomos, moléculas, íons, elétrons ou fórmulas de um composto iônico. “Um mol de oxigênio” é ambíguo: pode ser um mol de átomos O (16 g) ou um mol de moléculas O₂ (32 g).

Dentro de uma molécula há várias partículas menores. Multiplique pelo índice. Um mol de H₂SO₄ contém 2 mol de átomos de H, 1 mol de S e 4 mol de O, ao todo 7 mol de átomos. Um mol de Al₂(SO₄)₃, composto iônico, libera 2 mol de íons Al³⁺ e 3 mol de íons SO₄²⁻.

A tabela mostra o que cabe em um mol.

| Amostra de 1 mol | Entidades | Conta interna |
| --- | --- | --- |
| Ferro (Fe) | 6,02 × 10²³ átomos | 1 mol de átomos |
| Água (H₂O) | 6,02 × 10²³ moléculas | 2 mol de H e 1 mol de O |
| Cloreto de cálcio (CaCl₂) | 6,02 × 10²³ fórmulas | 1 mol de Ca²⁺ e 2 mol de Cl⁻ |
| Amônia (NH₃) | 6,02 × 10²³ moléculas | 4 mol de átomos |

> [!pegadinha] Moléculas não são átomos
> Um mol de O₃ tem 6,02 × 10²³ moléculas, porém três vezes esse número de átomos. A alternativa que usa o valor das moléculas para os átomos é a armadilha mais frequente do assunto.

### Tamanho do número

Um mol de grãos de arroz cobriria o planeta com uma camada de grande espessura, enquanto um mol de água cabe numa colher de sopa. O número é gigantesco porque as partículas são minúsculas. Para contar entidades, use N = n × Nₐ, em que n é a quantidade em mols e N, o número de entidades.

## Massa Molar e Relação Fundamental da Quantidade de Matéria

A **massa molar** (M) é a massa de um mol de determinada entidade, em g/mol. Seu valor numérico coincide, para fins práticos, com o da massa atômica, molecular ou fórmula, expressa em u. O carbono tem 12 u por átomo e 12 g/mol; a água, 18 u e 18 g/mol; a glicose, C₆H₁₂O₆, 180 g/mol.

### A relação central

    n = m / M        m = n × M        M = m / n

n é a quantidade de matéria (mol), m é a massa (g) e M, a massa molar (g/mol). A massa precisa estar em **gramas**; converta antes quando o enunciado trouxer miligramas ou quilogramas.

Em um cilindro de extintor há 6,6 kg de gás carbônico. A massa molar do CO₂ é 44 g/mol, e 6,6 kg são 6.600 g. Logo, n = 6.600 / 44 = 150 mol de moléculas.

> [!resolvido] Quantas moléculas há num copo
> **Enunciado.** Um copo contém 180 g de água. Quantas moléculas e quantos átomos de hidrogênio há nele? Use Nₐ = 6,0 × 10²³.
> 1. n = 180 / 18 = 10 mol de H₂O.
> 2. Moléculas: 10 × 6,0 × 10²³ = 6,0 × 10²⁴.
> 3. Cada molécula tem 2 H: 1,2 × 10²⁵ átomos de hidrogênio.
> **Resposta:** 6,0 × 10²⁴ moléculas e 1,2 × 10²⁵ átomos de H.

### O caminho entre as grandezas

Toda conversão passa pelo mol. O esquema abaixo mostra as rotas.

```mermaid Conversões que passam pelo mol
flowchart LR
  M[Massa em g] -- dividir por M --> N[Quantidade em mol]
  N -- vezes a constante de Avogadro --> P[Número de partículas]
  N -- vezes o volume molar --> V[Volume de gás em L]
```

O caminho inverso usa a operação inversa: volume dividido pelo volume molar dá mols, mols multiplicados por M dão massa.

Para ir de uma grandeza a outra, converta primeiro em mols. Em problemas de reação, os coeficientes também relacionam apenas mols entre si, e nunca massas diretamente.

> [!resolvido] Comparar quantidades em massa diferente
> **Enunciado.** Qual amostra tem mais moléculas: 34 g de NH₃ ou 64 g de O₂?
> 1. NH₃: 34 / 17 = 2 mol.
> 2. O₂: 64 / 32 = 2 mol.
> **Resposta:** o número de moléculas é igual, embora a massa de oxigênio seja quase o dobro. Em átomos, a amônia vence: 2 × 4 = 8 mol contra 2 × 2 = 4 mol.

A massa molar de uma mistura é a média ponderada pelas frações em mol. O ar seco, com cerca de 78% de N₂ (28 g/mol), 21% de O₂ (32 g/mol) e 1% de argônio (40 g/mol), tem massa molar próxima de 29 g/mol.

### Massa molar a partir de um experimento

A mesma relação permite descobrir uma substância. Se 0,25 mol de um gás desconhecido tem massa de 11 g, então M = 11 / 0,25 = 44 g/mol, valor compatível com o gás carbônico ou o propano. A massa molar, sozinha, não identifica a substância, mas elimina candidatos. Com o volume nas CNTP, o roteiro é idêntico: 5,6 L correspondem a 5,6 / 22,4 = 0,25 mol.

Também é possível partir de um número de partículas. Se um recipiente contém 3,0 × 10²² moléculas de H₂O, dividindo por 6,0 × 10²³ obtêm-se 0,05 mol, ou 0,05 × 18 = 0,9 g de água.

## Volume Molar de Gases nas CNTP

O **volume molar** (Vₘ) é o volume ocupado por um mol de uma substância em dadas condições: Vₘ = V / n. Para um gás ideal, ele depende só da temperatura e da pressão, e não da natureza do gás. É a consequência do **princípio de Avogadro**: volumes iguais de gases diferentes, à mesma temperatura e pressão, contêm o mesmo número de moléculas.

### Condições de referência

As condições normais de temperatura e pressão (**CNTP**) usadas tradicionalmente são 0 °C (273,15 K) e 1 atm (101,325 kPa). Nelas, 1 mol de gás ideal ocupa **22,4 L** (valor mais preciso: 22,414 L). A recomendação internacional atual de condições padrão usa 0 °C e 100 kPa, com 22,7 L/mol. Em 25 °C e 1 atm, o valor fica em torno de 24,5 L/mol.

A tabela organiza os valores.

| Condições | Temperatura e pressão | Volume molar |
| --- | --- | --- |
| CNTP tradicionais | 0 °C e 1 atm | 22,4 L/mol |
| Padrão com 100 kPa | 0 °C e 100 kPa | 22,7 L/mol |
| Ambiente | 25 °C e 1 atm | 24,5 L/mol |

> [!atencao] Use o valor do enunciado
> Se a questão informar 22,4 L/mol, 25 L/mol ou 20 L/mol, use o dado. O 22,4 vale somente para gás, a 0 °C e 1 atm. Líquidos e sólidos não obedecem a essa regra.

Para líquidos e sólidos, o volume molar existe, mas cada substância tem o seu, calculado pela densidade: Vₘ = M / d. A água líquida ocupa cerca de 18 mL por mol, mais de mil vezes menos que 1 mol de gás ideal nas CNTP (22,4 L). Nessas condições a água nem é gás: é sólida ou líquida.

### Densidade de um gás

Combinando as duas relações, a densidade de um gás ideal vale:

    d = M / Vₘ

Nas CNTP, o CO₂ tem d = 44 / 22,4 ≈ 1,96 g/L, e o metano, 16 / 22,4 ≈ 0,71 g/L. Quanto maior a massa molar, maior a densidade nas mesmas condições.

> [!resolvido] Volume e massa de um gás
> **Enunciado.** Que volume, nas CNTP, ocupam 85 g de amônia (M = 17 g/mol)?
> 1. n = 85 / 17 = 5 mol.
> 2. V = 5 × 22,4 = 112 L.
> **Resposta:** 112 L.

## Grandezas, unidades e densidade

**Grandeza** é o que se pode medir: massa, volume, temperatura, tempo. Cada medida precisa de número e **unidade**. No Sistema Internacional, a massa se mede em quilograma (kg) e o volume, em metro cúbico (m³). Na química são comuns o grama e o litro.

A tabela reúne as conversões que mais aparecem.

| Grandeza | Equivalências |
| --- | --- |
| Massa | 1 t = 1.000 kg; 1 kg = 1.000 g; 1 g = 1.000 mg; 1 mg = 1.000 μg; 1 μg = 1.000 ng |
| Volume | 1 m³ = 1.000 L; 1 L = 1 dm³ = 1.000 mL; 1 mL = 1 cm³ |
| Prefixos | quilo 10³; mili 10⁻³; micro 10⁻⁶; nano 10⁻⁹ |

### De onde vem a unidade de volume

Uma medida de comprimento tem uma dimensão e se expressa em metros. A área combina duas, comprimento e largura, e se expressa em metros quadrados (m²). O volume combina três, comprimento, largura e altura, e se expressa em metros cúbicos (m³). Por isso, ao converter unidades de volume, o fator linear é elevado ao cubo: 1 m são 10 dm, e 1 m³ são 10 × 10 × 10 = 1.000 dm³, ou 1.000 L. Da mesma forma, 1 dm³ são 1.000 cm³, ou 1.000 mL.

Um reservatório de 2 m de comprimento, 1,5 m de largura e 1 m de altura tem 3 m³, ou 3.000 L. Essa conta, simples, é comum no dimensionamento de reservas de água.

Convenções de medida são escolhidas por acordo internacional. Não importa se o tempo é contado em segundos, minutos ou horas, nem a temperatura em graus Celsius ou kelvin: a grandeza é a mesma, mudando apenas a unidade. O que não se pode fazer é somar ou comparar valores em unidades diferentes sem converter. No comércio, líquidos se pagam por volume e carnes e hortaliças, por massa. Na linguagem comum, “peso” costuma designar a massa, mas na física o peso é uma força.

A **densidade** é a razão entre massa e volume: d = m / V. Unidades usuais são g/cm³, g/mL, kg/L e kg/m³. As três primeiras têm o mesmo valor numérico: 1 g/cm³ = 1 g/mL = 1 kg/L = 1.000 kg/m³. A água líquida tem densidade próxima de 1,0 g/mL. Corpos menos densos que o líquido flutuam nele.

Como 1 m³ são 1.000 L, um tanque com 2 m³ de água guarda 2.000 L, ou cerca de 2.000 kg. Em uma solução com densidade 1,2 g/mL, o mesmo volume pesaria 2.400 kg.

Volume de sólido irregular mede-se por deslocamento: mergulha-se a peça numa proveta com água. A diferença entre o volume final e o inicial é o volume da peça. Se uma peça de 54 g faz a água subir de 30 mL para 50 mL, o volume é 20 mL e a densidade, 2,7 g/mL, compatível com o alumínio.

> [!exemplo] Vazamento líquido
> Um tonel com 200 L de um solvente de densidade 0,80 g/mL contém 200.000 mL × 0,80 g/mL = 160.000 g, isto é, 160 kg. Sem a densidade, o volume não informa a massa a ser recolhida.

> [!pegadinha] Volumes não se somam sempre
> Ao misturar líquidos, a massa total é a soma das massas, mas o volume final pode ser menor que a soma dos volumes, por causa da interação entre as moléculas. A densidade da mistura é a massa total dividida pelo volume final medido.

## Exercício Resolvido Integrado

Um problema completo pede várias passagens em sequência. O segredo é calcular n logo no começo e reaproveitá-lo.

> [!resolvido] Cilindro de gás carbônico
> **Enunciado.** Um cilindro guarda 176 g de CO₂. Considere Nₐ = 6,0 × 10²³ e volume molar 22,4 L/mol. Determine: a) a quantidade de matéria; b) o número de moléculas; c) o número de átomos de oxigênio; d) o volume do gás liberado nas CNTP; e) a densidade nessas condições.
> 1. M(CO₂) = 12 + 2 × 16 = 44 g/mol; n = 176 / 44 = 4 mol.
> 2. Moléculas: 4 × 6,0 × 10²³ = 2,4 × 10²⁴.
> 3. Átomos de O: dois por molécula, 4,8 × 10²⁴.
> 4. Volume: 4 × 22,4 = 89,6 L.
> 5. Densidade: 176 g / 89,6 L ≈ 1,96 g/L, o mesmo que 44 / 22,4.
> **Resposta:** 4 mol; 2,4 × 10²⁴ moléculas; 4,8 × 10²⁴ átomos de O; 89,6 L; 1,96 g/L.

Repare que o item c depende da fórmula e que o item e pode ser obtido por dois caminhos, o que serve de conferência.

## Mapa da seção

A tabela resume as fórmulas.

| Quero | Parto de | Operação |
| --- | --- | --- |
| mols | massa | n = m / M |
| massa | mols | m = n × M |
| partículas | mols | N = n × Nₐ |
| volume de gás | mols | V = n × Vₘ |
| densidade | massa e volume | d = m / V |
| densidade de gás | massa molar | d = M / Vₘ |

### Para fixar

- Um mol contém exatamente 6,02214076 × 10²³ entidades especificadas.
- A massa molar em g/mol tem o valor numérico da massa em u.
- Quantidade de matéria é massa em gramas dividida pela massa molar.
- Dentro de uma molécula, multiplique os mols pelo índice do átomo.
- A 0 °C e 1 atm, um mol de gás ideal ocupa 22,4 L.
- O volume molar de gás ideal não depende da natureza do gás.
- Densidade é massa sobre volume; 1 g/mL equivale a 1.000 kg/m³.
