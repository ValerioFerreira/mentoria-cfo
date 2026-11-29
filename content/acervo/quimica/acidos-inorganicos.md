---
id: "quimica/acidos-inorganicos"
titulo: "Ácidos inorgânicos"
objetivo: "Classificar e nomear os ácidos inorgânicos e prever o comportamento deles em água."
materias: ["quimica"]
base: [{"aula": "quimica/a06", "paginas": "53-60"}]
edital: ["geral:1.6a"]
prerequisitos: ["quimica/teorias-acido-base"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-15"
fontes: ["OpenStax, Chemistry 2e, 14.3 Relative Strengths of Acids and Bases — https://openstax.org/books/chemistry-2e/pages/14-3-relative-strengths-of-acids-and-bases — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 14.2 pH and pOH — https://openstax.org/books/chemistry-2e/pages/14-2-ph-and-poh — consultado em 2026-11-25", "UFJF, Princípios de Química Inorgânica (nomenclatura de ácidos) — https://www2.ufjf.br/quimicaead/wp-content/uploads/sites/224/2013/09/QI_Aula1.pdf — consultado em 2026-11-25", "CEFET-MG, Química, publicação da unidade Varginha (classificação dos ácidos) — publicado em varginha.cefetmg.br (uploads 2016/11, 54 páginas) — consultado em 2026-11-25"]
notas: ""
---
Os ácidos estão no suco do limão, na bateria de um veículo, no estômago e em muitos processos industriais. Em água, produzem íons que dão caráter ácido à solução. As provas pedem a classificação por oxigênio, hidrogênios ionizáveis, força e volatilidade, a nomenclatura e a relação entre o nome do ácido e o do ânion.

> [!objetivos]
> - Reconhecer as propriedades dos ácidos e a escala de pH.
> - Classificar ácidos quanto à composição, aos hidrogênios ionizáveis, à força e à volatilidade.
> - Nomear hidrácidos e oxiácidos e relacioná-los aos ânions.
> - Associar os principais ácidos às suas aplicações e riscos.

## O que são e como se comportam

Pela teoria de Arrhenius, **ácido** é a substância que, em água, produz o cátion `H⁺` (na forma de hidrônio, `H₃O⁺`) como único cátion. O processo é uma **ionização**:

    HNO₃ + H₂O → H₃O⁺ + NO₃⁻

Em geral, soluções ácidas:

- têm sabor azedo, que **nunca** deve ser testado em reagentes;
- conduzem corrente elétrica, por causa dos íons;
- mudam a cor de **indicadores**, como o tornassol, que fica vermelho;
- reagem com bases, formando sal e água (neutralização);
- reagem com muitos metais, como zinco e ferro, liberando gás hidrogênio;
- reagem com carbonatos, liberando gás carbônico.

As duas últimas reações servem para reconhecer um ácido:

    Zn + 2 HCl → ZnCl₂ + H₂
    CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂

Nem todo metal reage assim: cobre e prata, por exemplo, não liberam hidrogênio com ácidos como o clorídrico. Ácidos oxidantes, como o nítrico, seguem outro caminho e atacam o cobre sem produzir hidrogênio.

> [!atencao] Diluição segura
> Para diluir um ácido concentrado, adicione o **ácido à água**, aos poucos e com agitação. O processo libera muito calor, e água jogada sobre o ácido pode ferver e espirrar.

### Acidez e pH

O **pH** mede a acidez em escala logarítmica:

    pH = −log [H⁺]

A concentração `[H⁺]` está em mol/L. A 25 °C, `pH < 7` indica meio ácido, `pH = 7`, neutro, e `pH > 7`, básico. Quanto **menor** o pH, mais ácida é a solução. Cada unidade a menos corresponde a uma concentração dez vezes maior de `H⁺`.

> [!resolvido] Calcular o pH
> **Enunciado.** Uma solução tem `[H⁺] = 10⁻³ mol/L`. Qual é o pH? E depois de diluída cem vezes?
>
> **Passo 1:** pH = −log 10⁻³ = **3**.
>
> **Passo 2:** diluir cem vezes leva a 10⁻⁵ mol/L, e o pH passa a **5**.
>
> **Observação:** a solução continua ácida; a diluição nunca a torna básica.

## Classificação

### Quanto à presença de oxigênio

**Hidrácidos** não têm oxigênio: `HF`, `HCl`, `HBr`, `HI`, `H₂S` e `HCN`. **Oxiácidos** têm oxigênio: `H₂SO₄`, `HNO₃`, `H₃PO₄` e `HClO`.

### Quanto aos hidrogênios ionizáveis

Um ácido pode liberar um (**monoácido**), dois (**diácido**), três (**triácido**) ou mais prótons. Nos hidrácidos, todos os hidrogênios são ionizáveis. Nos oxiácidos, só são ionizáveis os hidrogênios **ligados a oxigênio**. Os ligados direto ao átomo central não saem como `H⁺` em água.

O ácido fosforoso, `H₃PO₃`, tem um hidrogênio ligado ao fósforo e é **diácido**. O hipofosforoso, `H₃PO₂`, tem dois hidrogênios no fósforo e é **monoácido**. O fosfórico, `H₃PO₄`, é triácido. As estruturas abaixo mostram a diferença.

```molecula Hidrogênios ligados ao fósforo e ao oxigênio
[{"smiles": "OP(=O)(O)O", "rotulo": "H3PO4: 3 ionizáveis"}, {"smiles": "O=[PH](O)O", "rotulo": "H3PO3: 2 ionizáveis"}, {"smiles": "O=[PH2]O", "rotulo": "H3PO2: 1 ionizável"}]
```

> [!pegadinha] Contar H da fórmula engana
> O número de hidrogênios escritos nem sempre é o de ionizáveis. `H₃PO₃` não é triácido. O vinagre tem ácido acético, `CH₃COOH`, com quatro hidrogênios e apenas um ionizável.

### Quanto à força

A **força** mede o quanto o ácido se ioniza. O **grau de ionização** é:

    α = número de moléculas ionizadas / número de moléculas dissolvidas

| Classe | Grau de ionização | Exemplos |
|---|---|---|
| Fortes | acima de 50% | `HCl`, `HBr`, `HI`, `HNO₃`, `H₂SO₄`, `HClO₄` |
| Moderados | entre 5% e 50% | `H₃PO₄`, `HF` (em tabelas escolares) |
| Fracos | abaixo de 5% | `H₂S`, `HCN`, `H₂CO₃`, `HClO` |

O `HF` ioniza-se só em parte, com constante de ionização pequena, e é tratado como ácido fraco em livros universitários. Muitas tabelas escolares o chamam de moderado.

Para os oxiácidos, há uma regra prática: subtraia do número de oxigênios o número de hidrogênios **ionizáveis**.

| Diferença | Força esperada | Exemplo |
|---|---|---|
| 3 | muito forte | `HClO₄` |
| 2 | forte | `HNO₃`, `H₂SO₄` |
| 1 | moderado | `H₃PO₄`, `H₂SO₃`, `H₃PO₃` |
| 0 | fraco | `HClO`, `H₃BO₃` |

O `H₂CO₃` é exceção: a regra indicaria força moderada, mas ele é fraco e instável. Entre hidrácidos do mesmo grupo, a força cresce de cima para baixo na tabela: `HF < HCl < HBr < HI`.

> [!resolvido] Grau de ionização
> **Enunciado.** De cada 200 moléculas de um ácido HA dissolvidas, 6 se ionizam. Qual é α e como se classifica?
>
> **Passo 1:** α = 6 / 200 = 0,03, ou 3%.
>
> **Resposta:** abaixo de 5%, o ácido é **fraco**.

> [!pegadinha] Força não é concentração
> Um ácido **forte** pode estar muito diluído, e um ácido **fraco**, concentrado. Força indica o grau de ionização; concentração, a quantidade de ácido por volume. Também não se mede força pela quantidade de hidrogênios.

### Quanto à volatilidade

Um ácido é **volátil** quando passa facilmente a vapor, com baixa temperatura de ebulição, e **fixo** quando ferve em temperatura alta. `HCl`, `HF`, `H₂S`, `HCN` e `HNO₃` são considerados voláteis; `H₂SO₄` e `H₃PO₄` são fixos.

## Nomenclatura

### Hidrácidos

Use **ácido** + nome do elemento (radical) + **ídrico**: `HCl` é o ácido clorídrico; `HBr`, bromídrico; `HF`, fluorídrico; `H₂S`, sulfídrico; `HCN`, cianídrico.

### Oxiácidos

Os ácidos de referência terminam em **ico**: `H₂SO₄` sulfúrico, `HNO₃` nítrico, `H₃PO₄` fosfórico, `H₂CO₃` carbônico, `HClO₃` clórico. A partir deles, conte os oxigênios.

| Oxigênios em relação à referência | Nome | Família do cloro |
|---|---|---|
| um a mais | per ... ico | `HClO₄` perclórico |
| referência | ... ico | `HClO₃` clórico |
| um a menos | ... oso | `HClO₂` cloroso |
| dois a menos | hipo ... oso | `HClO` hipocloroso |

Há ainda prefixos ligados à quantidade de água. Em relação ao ácido **orto**fosfórico (`H₃PO₄`), a retirada de uma molécula de água dá o ácido **meta**fosfórico (`HPO₃`). De duas moléculas orto menos uma de água resulta o ácido **piro**fosfórico (`H₄P₂O₇`). O prefixo **tio** indica troca de um oxigênio por enxofre, como no ácido tiossulfúrico, `H₂S₂O₃`.

### Do ácido ao ânion

Ao perder os hidrogênios ionizáveis, o ácido gera um ânion cujo nome segue a terminação:

| Ácido | Ânion | Exemplo |
|---|---|---|
| -ídrico | -eto | clorídrico → cloreto, `Cl⁻` |
| -ico | -ato | sulfúrico → sulfato, `SO₄²⁻` |
| -oso | -ito | nitroso → nitrito, `NO₂⁻` |

Os prefixos hipo e per são mantidos: hipocloroso dá hipoclorito, e perclórico, perclorato.

> [!bizu] Frase de memória
> "Bico de pato, osso de cabrito": **ico** vira **ato** e **oso** vira **ito**. O **ídrico** fica com o **eto**.

## Principais ácidos e aplicações

A tabela a seguir liga cada ácido a um uso e a um cuidado.

| Ácido | Característica | Uso ou ocorrência |
|---|---|---|
| Sulfúrico (`H₂SO₄`) | forte, fixo, desidratante | baterias, fertilizantes, indústria |
| Clorídrico (`HCl`) | forte, volátil | suco gástrico; limpeza (muriático) |
| Nítrico (`HNO₃`) | forte, oxidante | fertilizantes e explosivos |
| Fosfórico (`H₃PO₄`) | moderado, fixo | fertilizantes e refrigerantes |
| Carbônico (`H₂CO₃`) | fraco, instável | bebidas gaseificadas |
| Fluorídrico (`HF`) | corrói o vidro, muito tóxico | gravação em vidro |
| Cianídrico (`HCN`) | fraco, volátil, muito tóxico | indústria química |

Algumas propriedades mais cobradas:

- O **sulfúrico concentrado** é um forte **desidratante**: carboniza o açúcar ao retirar água dele. É também um indicador da atividade industrial de um país, pelo volume consumido.
- O **fluorídrico** ataca o vidro e por isso é guardado em frascos de plástico.
- O **cianídrico** é um gás ou líquido muito volátil; o íon cianeto bloqueia a respiração das células. Em incêndios, materiais que contêm nitrogênio podem liberá-lo.
- O **carbônico** se decompõe em água e gás carbônico: `H₂CO₃ → H₂O + CO₂`.

## Mapa da seção

```mermaid Classificação dos ácidos inorgânicos
flowchart TD
    A["Ácido: H+ em água"]
    A --> O["Oxigênio: hidrácido ou oxiácido"]
    A --> H["Hidrogênios ionizáveis: mono, di, tri"]
    A --> F["Força: forte, moderado, fraco"]
    A --> V["Volatilidade: volátil ou fixo"]
    A --> N["Nome: ídrico, ico, oso"]
```

### Para fixar
- Ácidos ionizam em água e baixam o pH para menos de 7 a 25 °C.
- Cada unidade de pH a menos significa dez vezes mais H⁺.
- Em oxiácidos, só são ionizáveis os hidrogênios ligados a oxigênio.
- H₃PO₃ é diácido e H₃PO₂ é monoácido.
- HCl, HBr, HI, HNO₃, H₂SO₄ e HClO₄ são fortes.
- Hidrácido termina em ídrico; oxiácido, em ico ou oso, com hipo e per.
- Ídrico dá eto, ico dá ato e oso dá ito.
- Força não é o mesmo que concentração.
- Dilui-se o ácido na água, nunca o contrário.
