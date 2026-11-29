---
id: "quimica/hidrocarbonetos-classificacao"
titulo: "Hidrocarbonetos: classificação e fórmulas gerais"
objetivo: "Identificar as famílias de hidrocarbonetos e usar as fórmulas gerais para relacionar estrutura e fórmula molecular."
materias: ["quimica"]
base: [{"aula": "quimica/a17", "paginas": "3-12"}]
edital: ["geral:3.1b"]
prerequisitos: ["quimica/classificacao-cadeias"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["OpenStax, Chemistry 2e, 20.1 Hydrocarbons — https://openstax.org/books/chemistry-2e/pages/20-1-hydrocarbons — consultado em 2026-11-25", "OpenStax, Organic Chemistry, 3.1 Functional Groups — https://openstax.org/books/organic-chemistry/pages/3-1-functional-groups — consultado em 2026-11-25"]
notas: "Faixas de átomos de carbono nas frações do petróleo e a regra de Hückel são conhecimento de referência, sem fonte aberta específica nesta rodada. SMILES e fórmulas conferidos com RDKit. A fonte chama dienos de olefinas (comentário de questão) e exige anel de seis carbonos para aromaticidade sem citar heterocíclicos. Aviso de cobertura 0,59: os termos ausentes são verbos e expressões do material-base; os assuntos estão cobertos."
---

**Hidrocarbonetos** são compostos formados somente por carbono e hidrogênio. Formam o petróleo e o gás natural, abastecem viaturas, fogões e geradores e dão origem a plásticos e borrachas. A maior parte das questões pede que se reconheça a família de um composto ou que se calcule a fórmula molecular a partir das fórmulas gerais.

> [!objetivos]
> - Definir hidrocarboneto e separar as famílias por tipo de cadeia e de ligação.
> - Aplicar as fórmulas gerais para calcular átomos de carbono e de hidrogênio.
> - Reconhecer famílias que compartilham a mesma fórmula geral.
> - Identificar hidrocarbonetos aromáticos e suas características.

## O que define um hidrocarboneto

A fórmula genérica é CₓHᵧ. Se a molécula tiver oxigênio, nitrogênio, cloro ou outro elemento, **deixa de ser hidrocarboneto**. Metano (CH₄), propano (C₃H₈) e benzeno (C₆H₆) são hidrocarbonetos. Etanol (C₂H₆O) e clorometano (CH₃Cl) não são.

A grande variedade vem do encadeamento e das ligações simples, duplas ou triplas entre carbonos. Eles são a base das demais famílias orgânicas: um álcool, por exemplo, é um esqueleto de hidrocarboneto com um grupo OH. Muitos autores não os tratam como uma única função, porque o grupo reúne famílias de comportamento diferente e **não apresenta um grupo funcional** com heteroátomo. As ligações C=C e C≡C, porém, funcionam como pontos reativos típicos.

### Origem e usos

As principais fontes são o **petróleo**, o **gás natural** e o carvão mineral. O gás natural é principalmente metano. O gás liquefeito de petróleo (GLP), de botijão, é mistura de propano e butano. A gasolina e o diesel são misturas de muitos hidrocarbonetos, com cadeias médias e mais longas, respectivamente. O eteno é usado no amadurecimento de frutas e como matéria-prima do polietileno, e o etino (acetileno) alimenta maçaricos.

Gasolina, diesel e GLP são **misturas**, e não substâncias puras. Por isso não existe uma fórmula molecular para a gasolina, apenas uma composição média.

No refino, o petróleo é separado por **destilação fracionada**: cada fração reúne substâncias com faixas de ebulição próximas. A tabela mostra faixas aproximadas, que variam conforme a refinaria e a fonte consultada.

| Fração | Carbonos (aproximado) | Uso |
| --- | --- | --- |
| Gás liquefeito | 3 a 4 | Botijão de cozinha |
| Gasolina | 5 a 12 | Motores a centelha |
| Querosene | 10 a 16 | Aviação |
| Diesel | 12 a 20 | Motores a compressão |
| Resíduo pesado | acima de 20 | Óleos, parafinas e asfalto |

A regra geral é que, quanto mais longa a cadeia, maior a temperatura de ebulição.

## Lugar entre as funções orgânicas

As **funções orgânicas** são grupos de compostos com comportamento semelhante. Além dos hidrocarbonetos, há as famílias oxigenadas (álcoois, fenóis, aldeídos, cetonas, éteres, ácidos carboxílicos, ésteres e outros derivados), as **nitrogenadas** (aminas, amidas, nitrilas) e as **halogenadas**. Todas partem de um esqueleto carbônico de hidrocarboneto em que um ou mais hidrogênios foram substituídos.

Quando se retira um H de um hidrocarboneto, obtém-se um **grupo** de ligação, usado para formar outras moléculas. Dos alcanos vêm os grupos **alquila**, como metila (CH₃−) e etila (CH₃CH₂−). De um anel aromático vem o grupo **arila**: o mais comum é a **fenila**, C₆H₅−. Em um desenho, a letra **R** representa um grupo carbônico qualquer, e **Ar** um grupo aromático. Esses grupos não são substâncias isoladas.

## Como classificar

Para os hidrocarbonetos **acíclicos** (abertos) e cíclicos, duas perguntas separam as famílias: a cadeia é **aberta ou fechada**? Há **somente ligações simples** ou há ligações múltiplas entre carbonos? Para as fechadas, pergunta-se ainda se há anel aromático. A figura organiza as respostas.

```mermaid Famílias de hidrocarbonetos
flowchart TD
  H[Hidrocarbonetos] --> A[Abertos]
  H --> C[Cíclicos]
  A --> A1[Alcanos]
  A --> A2[Alcenos e alcadienos]
  A --> A3[Alcinos]
  C --> C1[Ciclanos]
  C --> C2[Ciclenos]
  C --> C3[Aromáticos]
```

O nome já revela a ligação: a parte central indica **an** (só simples), **en** (dupla), **dien** (duas duplas) ou **in** (tripla). O prefixo **ciclo** indica anel, e a terminação **o** marca hidrocarboneto. Assim, *but-2-eno* é um alceno e *ciclo-hexano* é um ciclano.

### As famílias não aromáticas

- **Alcanos** (parafinas): abertos e saturados. Ex.: etano e 2-metilpropano. São pouco reativos.
- **Alcenos** (olefinas): abertos, com **uma** dupla. Ex.: eteno e propeno.
- **Alcadienos** (dienos): abertos, com **duas** duplas. Ex.: buta-1,3-dieno e o isopreno, unidade da borracha natural.
- **Alcinos**: abertos, com **uma** tripla. Ex.: etino e propino.
- **Ciclanos** (cicloalcanos): anel só com simples. Ex.: ciclopropano e ciclo-hexano.
- **Ciclenos** (cicloalcenos): anel com uma dupla. Ex.: ciclo-hexeno.

As estruturas de linha abaixo mostram um representante de quatro dessas famílias.

```molecula Quatro famílias de hidrocarbonetos
[{"smiles": "CCCC", "rotulo": "butano (alcano)"}, {"smiles": "C=CC=C", "rotulo": "buta-1,3-dieno"}, {"smiles": "C#CC", "rotulo": "propino (alcino)"}, {"smiles": "C1=CCCCC1", "rotulo": "ciclo-hexeno"}]
```

Quando as duas duplas de um dieno estão separadas por uma única ligação simples, como no buta-1,3-dieno, são chamadas **conjugadas**. No mesmo carbono, como no propadieno, são **acumuladas**. Separadas por duas ou mais ligações simples, são **isoladas**.

## Fórmulas gerais

A fórmula geral relaciona o número de hidrogênios ao número **n** de carbonos de uma família. Ela se constrói a partir dos alcanos. Cada carbono de uma cadeia saturada aberta recebe dois H, mais um H extra em cada ponta: CₙH₂ₙ₊₂. Cada ligação dupla ou cada anel retira **dois** hidrogênios. Cada tripla retira **quatro**.

| Família | Cadeia e ligação | Fórmula geral | Exemplo com 4 C |
| --- | --- | --- | --- |
| Alcano | Aberta, saturada | CₙH₂ₙ₊₂ | butano, C₄H₁₀ |
| Alceno | Aberta, 1 dupla | CₙH₂ₙ | but-1-eno, C₄H₈ |
| Ciclano | Fechada, saturada | CₙH₂ₙ | ciclobutano, C₄H₈ |
| Alcino | Aberta, 1 tripla | CₙH₂ₙ₋₂ | but-1-ino, C₄H₆ |
| Alcadieno | Aberta, 2 duplas | CₙH₂ₙ₋₂ | buta-1,3-dieno, C₄H₆ |
| Cicleno | Fechada, 1 dupla | CₙH₂ₙ₋₂ | ciclobuteno, C₄H₆ |

Os compostos com poucos carbonos obedecem a limites: não há alceno com um só carbono, e o menor anel tem três carbonos.

As fórmulas valem também para cadeias ramificadas. O 2-metilpropano, ramificado, tem C₄H₁₀, como o butano. A cadeia ramificada muda a estrutura, não o número de H.

Um atalho de memória: comece no alcano (2n + 2), tire 2 H para cada anel ou dupla e considere a tripla como duas duplas.

> [!pegadinha] Mesma fórmula, famílias diferentes
> CₙH₂ₙ serve a **alcenos e ciclanos**. CₙH₂ₙ₋₂ serve a **alcinos, alcadienos e ciclenos**. A fórmula molecular sozinha não decide a família.

> [!resolvido] Do número de hidrogênios aos carbonos
> **Enunciado:** um alcino tem 12 átomos de hidrogênio. Qual é a sua fórmula molecular?
>
> **Raciocínio:** para alcinos, 2n − 2 = 12. Então 2n = 14 e n = 7.
>
> **Resposta:** C₇H₁₂.

> [!resolvido] Contando insaturações pela fórmula
> **Enunciado:** um hidrocarboneto de fórmula C₆H₈ tem, ao todo, quantas ligações π e anéis?
>
> **Raciocínio:** o alcano de seis carbonos seria C₆H₁₄. A diferença é 14 − 8 = 6 H, ou seja, três pares de H. Cada par corresponde a uma insaturação ou um anel.
>
> **Resposta:** a soma de anéis e ligações π é 3, por exemplo um anel com duas duplas.

Essa contagem, chamada **índice de deficiência de hidrogênio**, é (2C + 2 − H) / 2 para hidrocarbonetos. Ela ajuda a testar rapidamente se uma estrutura proposta é possível.

> [!resolvido] Famílias possíveis para uma fórmula
> **Enunciado:** que hidrocarbonetos podem ter fórmula C₅H₁₀?
>
> **Raciocínio:** 10 = 2 · 5, ou seja, CₙH₂ₙ. Cabe um alceno (uma dupla) ou um ciclano (um anel). Pode-se desenhar o pent-1-eno, o 2-metilbut-2-eno, o ciclopentano e o metilciclobutano.
>
> **Resposta:** alcenos ou ciclanos com cinco carbonos. As estruturas são isômeros: mesma fórmula, arranjos diferentes.

### A fórmula revelada pela combustão

A combustão completa de um hidrocarboneto produz apenas CO₂ e H₂O, o que permite descobrir sua fórmula. Cada mol de CO₂ vem de um mol de átomos de carbono, e cada mol de H₂O, de dois mols de átomos de hidrogênio.

Imagine que a queima de 1 mol de um combustível desconhecido, no laboratório de uma instituição, libere 5 mol de CO₂ e 6 mol de H₂O. Há 5 carbonos e 12 hidrogênios: C₅H₁₂. Como 12 = 2 · 5 + 2, trata-se de um alcano, por exemplo o pentano. Se fossem 5 mol de água, a fórmula seria C₅H₁₀, e restariam alceno ou ciclano como possibilidades.

Para conferir, basta contar os átomos dos dois lados. A equação balanceada do pentano é:

    C₅H₁₂ + 8 O₂ → 5 CO₂ + 6 H₂O

## Hidrocarbonetos aromáticos

São hidrocarbonetos que contêm ao menos um **anel aromático**, quase sempre o **anel benzênico**. O benzeno, C₆H₆, é um anel de seis carbonos sp², plano, com três ligações duplas desenhadas alternadamente. Na realidade, os elétrons π se espalham por todo o anel (**ressonância**): as seis ligações C−C têm o mesmo comprimento, e o composto é mais estável do que um ciclo com três duplas comuns. Por isso se desenha um hexágono com um círculo no centro.

A regra de **Hückel** resume a aromaticidade: anel plano, conjugado e com **4n + 2 elétrons π** (n = 0, 1, 2...). No benzeno há seis elétrons π, n = 1. O ciclobutadieno, com quatro, não é aromático.

O nome "aromático" veio do cheiro de alguns compostos conhecidos no passado, mas hoje se refere à estrutura eletrônica. Muitos aromáticos são perigosos: o benzeno é cancerígeno, e o tolueno é um solvente tóxico.

Os mais lembrados são o benzeno, o tolueno (metilbenzeno, C₇H₈), o naftaleno (C₁₀H₈), o antraceno e o fenantreno, estes dois de fórmula C₁₄H₁₀.

```molecula Aromáticos com um, dois e três anéis
[{"smiles": "Cc1ccccc1", "rotulo": "tolueno, C7H8"}, {"smiles": "c1ccc2ccccc2c1", "rotulo": "naftaleno, C10H8"}, {"smiles": "c1ccc2cc3ccccc3cc2c1", "rotulo": "antraceno, C14H10"}, {"smiles": "c1ccc2c(c1)ccc1ccccc12", "rotulo": "fenantreno, C14H10"}]
```

Os aromáticos não têm uma fórmula geral única. Há uma útil apenas para o benzeno e seus derivados com cadeias saturadas (alquilbenzenos): CₙH₂ₙ₋₆. O tolueno é o caso n = 7.

> [!pegadinha] Anel não é sinônimo de aromático
> Ciclo-hexano e ciclo-hexeno têm seis carbonos em anel, mas não são aromáticos. Para ser aromático, o anel precisa de elétrons π deslocalizados por todos os átomos.

Para reconhecer a família de uma estrutura, verifique primeiro se há só C e H, depois anel, e por fim ligações múltiplas. Em CH₃−C(CH₃)=CH−CH₃ há cadeia aberta e uma dupla, com cinco carbonos e dez hidrogênios: é o alceno 2-metilbut-2-eno, de fórmula C₅H₁₀.

## Mapa da seção

A tabela resume as famílias e as fórmulas.

| Fórmula geral | Famílias |
| --- | --- |
| CₙH₂ₙ₊₂ | Alcanos |
| CₙH₂ₙ | Alcenos e ciclanos |
| CₙH₂ₙ₋₂ | Alcinos, alcadienos e ciclenos |
| CₙH₂ₙ₋₆ | Benzeno e alquilbenzenos |

### Para fixar

- Hidrocarboneto contém apenas carbono e hidrogênio.
- Alcano é aberto e saturado; alceno tem uma dupla; alcino tem uma tripla; alcadieno tem duas duplas.
- O prefixo ciclo indica anel.
- Cada anel ou dupla retira dois hidrogênios da fórmula do alcano; a tripla retira quatro.
- Alceno e ciclano têm a mesma fórmula geral, e o mesmo vale para alcino, alcadieno e cicleno.
- Aromáticos têm elétrons π deslocalizados em anel, como o benzeno.
