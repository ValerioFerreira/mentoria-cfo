---
id: "quimica/introducao-quimica-organica"
titulo: "O carbono e a representação dos compostos orgânicos"
objetivo: "Reconhecer compostos orgânicos, explicar as ligações do carbono e converter desenhos de moléculas em fórmulas moleculares."
materias: ["quimica"]
base: [{"aula": "quimica/a16", "paginas": "3-12"}]
edital: ["geral:3.1a"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["OpenStax, Chemistry 2e, 20.1 Hydrocarbons — https://openstax.org/books/chemistry-2e/pages/20-1-hydrocarbons — consultado em 2026-11-25", "OpenStax, Organic Chemistry, 1.10 Hybridization of Nitrogen, Oxygen, Phosphorus, and Sulfur — https://openstax.org/books/organic-chemistry/pages/1-10-hybridization-of-nitrogen-oxygen-phosphorus-and-sulfur — consultado em 2026-11-25"]
notas: "Datas e autores da parte histórica são conhecimento escolar consolidado, sem fonte aberta nesta rodada. Fórmulas e SMILES conferidos com RDKit."
---

A Química Orgânica estuda os compostos de carbono, que formam combustíveis, plásticos, remédios, tecidos e as moléculas dos seres vivos. Antes de dar nome a qualquer substância, é preciso saber por que o carbono se liga de tantas maneiras e como ler o desenho de uma molécula. Nas provas, aparecem a definição atual, as características do carbono e a passagem da estrutura para a fórmula molecular.

> [!objetivos]
> - Distinguir compostos orgânicos de compostos de carbono tratados como inorgânicos.
> - Explicar a tetravalência e o encadeamento do carbono.
> - Prever o número de ligações dos principais elementos das moléculas orgânicas.
> - Converter fórmulas estruturais, condensadas e de bastão em fórmula molecular.

## O que é Química Orgânica

### Da força vital à definição atual

No fim do século XVIII, o sueco Torbern Bergman separava as substâncias em dois grupos. As **orgânicas** vinham de seres vivos, e as **inorgânicas** vinham do reino mineral. No início do século XIX, Jöns Jacob Berzelius defendeu a **teoria da força vital**, ou vitalismo: só um organismo vivo conseguiria produzir uma substância orgânica.

Em 1828, Friedrich Wöhler aqueceu cianato de amônio, um sal considerado mineral, e obteve **ureia**, substância presente na urina.

    NH₄OCN → (NH₂)₂CO

Os dois lados da equação têm os mesmos átomos (CH₄N₂O), apenas ligados de outra forma. O resultado enfraqueceu o vitalismo, que não caiu de uma só vez: outras sínteses, nas décadas seguintes, confirmaram que a matéria orgânica pode ser feita em laboratório. Na metade do século, August Kekulé ajudou a firmar a ideia de que a Química Orgânica é a química dos **compostos de carbono**.

A linha do tempo abaixo resume essa mudança de pensamento.

```mermaid Da origem vital à química do carbono
timeline
  1777 : Bergman separa orgânicos e inorgânicos
  1807 : Berzelius defende a força vital
  1828 : Wöhler obtém ureia de um sal
  1858 : Kekulé explica as ligações do carbono
```

### Carbono presente nem sempre significa composto orgânico

Alguns compostos têm carbono, mas são estudados na Química Inorgânica por terem comportamento típico de óxidos, ácidos ou sais. A tabela mostra as exceções mais lembradas.

| Grupo | Exemplos | Por que ficam na inorgânica |
| --- | --- | --- |
| Óxidos de carbono | CO e CO₂ | Compostos binários com oxigênio |
| Ácido carbônico e sais | H₂CO₃, Na₂CO₃, NaHCO₃ | Comportamento de ácido e de sal |
| Cianetos | HCN, KCN | Ácido inorgânico e seus sais |
| Formas simples do carbono | grafite, diamante | Substâncias simples |

A definição "química dos compostos de carbono" é, portanto, uma regra com exceções. O contrário é firme: **todo composto orgânico contém carbono**. Nem todo composto orgânico vem de ser vivo, e vários são totalmente sintéticos, como o nylon.

> [!pegadinha] Definição antiga disfarçada
> Um item que chame de orgânico apenas o composto "obtido de organismos vivos" repete o vitalismo. A definição atual se baseia no carbono, não na origem. Também é falso dizer que todo composto com carbono é orgânico.

### Características gerais

Os compostos orgânicos costumam ter propriedades diferentes das dos compostos iônicos inorgânicos. São tendências, não regras absolutas.

| Propriedade | Maioria dos orgânicos | Compostos iônicos inorgânicos |
| --- | --- | --- |
| Ligação predominante | Covalente | Iônica |
| Fusão e ebulição | Mais baixas | Em geral altas |
| Solubilidade em água | Muitos pouco solúveis | Muitos solúveis |
| Combustão | Muitos queimam | Em geral não queimam |

Os orgânicos pouco polares dissolvem-se melhor em solventes apolares: a regra prática é "semelhante dissolve semelhante". Há exceções importantes. Etanol, ácido acético e sacarose são orgânicos e se misturam bem com água, porque têm grupos capazes de formar ligações de hidrogênio.

Na **combustão completa** de um composto com carbono, hidrogênio e oxigênio, formam-se CO₂ e H₂O, com liberação de energia. O etanol de um tanque de viatura reage assim:

    C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O

## O átomo de carbono

### Estrutura eletrônica

O carbono tem **número atômico 6**. O átomo neutro tem seis prótons e seis elétrons, distribuídos como 1s² 2s² 2p². A **camada de valência**, a mais externa, tem **quatro elétrons**. Pela regra do octeto, o carbono precisa chegar a oito elétrons nessa camada e consegue isso **compartilhando** quatro pares, em ligações covalentes.

Na natureza há três isótopos principais, átomos de mesmo número atômico e massas diferentes. O carbono-12 é o mais abundante (cerca de 99%), o carbono-13 responde por cerca de 1% e o carbono-14, radioativo, existe em quantidade ínfima e serve à datação de restos orgânicos.

### Por que o carbono forma tantos compostos

Quatro características explicam a variedade:

- **Tetravalência:** faz quatro ligações covalentes.
- **Eletronegatividade intermediária:** liga-se bem a elementos mais ou menos eletronegativos, sem perder nem ganhar elétrons com facilidade.
- **Raio pequeno:** forma ligações curtas e fortes, inclusive duplas e triplas.
- **Encadeamento:** átomos de carbono ligam-se entre si e formam **cadeias** longas, ramificadas ou em anel, que se mantêm estáveis.

> [!bizu] Quatro motivos em quatro letras
> Pense em **TERE**: Tetravalência, Eletronegatividade intermediária, Raio pequeno e Encadeamento.

### As quatro maneiras de somar quatro ligações

Uma ligação dupla conta duas ligações e uma tripla conta três. Há só quatro combinações para um carbono neutro.

| Combinação no carbono | Exemplo | Substância |
| --- | --- | --- |
| Quatro simples | CH₄ | metano |
| Uma dupla e duas simples | CH₂=CH₂ | eteno |
| Duas duplas | CH₂=C=CH₂ (carbono central) | propadieno |
| Uma tripla e uma simples | HC≡CH | etino |

Toda ligação simples é do tipo **σ** (letra grega). Em uma ligação dupla há uma σ e uma **π** (pi); na tripla, uma σ e duas π. Por isso, um carbono com quatro ligações simples forma quatro ligações σ, o máximo possível.

> [!resolvido] Contagem de ligações σ e π
> **Enunciado:** quantas ligações σ e π há no but-1-ino, HC≡C−CH₂−CH₃?
>
> **Raciocínio:** conte as ligações C−H: uma no primeiro carbono, duas no terceiro e três no quarto, seis ao todo. Entre carbonos há três ligações (C≡C, C−C e C−C), cada uma com uma σ. A tripla acrescenta duas π.
>
> **Resposta:** 9 ligações σ e 2 ligações π.

Kekulé resumiu essas ideias em três postulados. O carbono é tetravalente. Suas quatro valências são equivalentes: trocar de posição um átomo ligado ao carbono do CH₃Cl não cria outra substância. E os carbonos se unem entre si, formando cadeias.

> [!atencao] Pentavalência não existe aqui
> Em uma molécula neutra, desenhar um carbono com cinco ligações é erro. Com três ligações apenas, falta um hidrogênio ou há carga elétrica na espécie.

## Valências dos outros elementos

Além do carbono e do hidrogênio, as moléculas orgânicas têm com frequência oxigênio, nitrogênio, enxofre e halogênios, chamados **heteroátomos** quando se ligam à estrutura de carbono. A tabela indica o número de ligações usual em moléculas neutras.

| Elemento | Ligações usuais | Pares de elétrons não ligantes |
| --- | --- | --- |
| C | 4 | 0 |
| N | 3 | 1 |
| O e S | 2 | 2 |
| H | 1 | 0 |
| F, Cl, Br e I | 1 | 3 |

Esses números saem da regra do octeto: o nitrogênio tem cinco elétrons de valência e recebe três por compartilhamento; o oxigênio tem seis e recebe dois. Íons fogem da tabela. No amônio, NH₄⁺, o nitrogênio faz quatro ligações e tem carga positiva. Enxofre e fósforo também podem passar do octeto.

Na **fórmula de Lewis**, aparecem os elétrons de valência: cada traço é um par compartilhado, e os pontos são pares não ligantes. No clorometano, CH₃Cl, o carbono faz três ligações com H e uma com Cl, e o cloro guarda três pares livres. Nos desenhos orgânicos, esses pares costumam ser omitidos, mas continuam existindo e influenciam a acidez, a basicidade e a forma da molécula.

## Como representar uma molécula

### Tipos de fórmula

A mesma substância pode ser escrita de várias maneiras. A tabela usa o butan-2-ol como exemplo.

| Fórmula | Como aparece | O que informa |
| --- | --- | --- |
| Molecular | C₄H₁₀O | Quantos átomos de cada elemento |
| Mínima | C₄H₁₀O | A menor proporção inteira entre os átomos |
| Estrutural completa | Todos os átomos e ligações desenhados | A conectividade |
| Condensada | CH₃CH(OH)CH₂CH₃ | A sequência de grupos |
| De bastão | Traços em zigue-zague e o grupo OH | O esqueleto, sem os H do carbono |

A fórmula mínima pode coincidir com a molecular, como no exemplo. No eteno, C₂H₄, a mínima é CH₂. Fórmulas moleculares iguais podem pertencer a substâncias diferentes, chamadas **isômeras**: o éter etoxietano também é C₄H₁₀O.

### Como ler a fórmula de bastão

Na **fórmula de bastão**, também chamada fórmula de linha, valem estas convenções:

1. Cada vértice e cada ponta de linha representam um carbono, salvo se outro símbolo estiver ali.
2. Um traço é uma ligação simples; dois traços, uma dupla; três, uma tripla.
3. Os hidrogênios ligados a carbono não são desenhados. Complete até quatro ligações.
4. Heteroátomos e os hidrogênios ligados a eles são sempre escritos (OH, NH₂, SH).

As estruturas abaixo mostram o butan-2-ol, o but-1-eno e o benzeno em linha.

```molecula Três compostos desenhados em linha
[{"smiles": "CCC(O)C", "rotulo": "butan-2-ol"}, {"smiles": "C=CCC", "rotulo": "but-1-eno"}, {"smiles": "c1ccccc1", "rotulo": "benzeno"}]
```

O benzeno aparece como um hexágono com três duplas alternadas, ou com um círculo no centro. Cada vértice tem um carbono com um hidrogênio, o que dá C₆H₆.

> [!resolvido] Fórmula molecular a partir de uma cadeia ramificada
> **Enunciado:** uma estrutura de linha mostra uma cadeia de cinco carbonos, com uma dupla entre o primeiro e o segundo e um ramo metil no terceiro. Qual é a fórmula molecular?
>
> **Raciocínio:** são 5 carbonos na cadeia e 1 no ramo, total 6. Hidrogênios: C1 tem 2 (uma dupla ocupa duas ligações); C2 tem 1; C3 tem 1 (ligado a C2, C4 e ao ramo); C4 tem 2; C5 tem 3; o ramo tem 3.
>
> **Resposta:** 2 + 1 + 1 + 2 + 3 + 3 = 12, logo C₆H₁₂.

> [!resolvido] Fórmula molecular com anel e heteroátomos
> **Enunciado:** o paracetamol tem um anel benzênico com um grupo OH e, no carbono oposto, o grupo NH−CO−CH₃. Qual é a fórmula molecular?
>
> **Raciocínio:** carbonos: 6 no anel, 1 na carbonila e 1 no CH₃, total 8. Hidrogênios: 4 no anel (dois vértices estão ocupados), 1 no OH, 1 no NH e 3 no CH₃, total 9. Há 1 nitrogênio e 2 oxigênios.
>
> **Resposta:** C₈H₉NO₂.

A figura confirma a posição dos grupos do paracetamol.

```molecula Estrutura do paracetamol em linha
{"smiles": "CC(=O)Nc1ccc(O)cc1", "rotulo": "paracetamol"}
```

### Um atalho de conferência

Em um hidrocarboneto aberto só com ligações simples, a fórmula é CₙH₂ₙ₊₂. Cada anel ou ligação dupla retira dois hidrogênios, e cada tripla retira quatro. O oxigênio não altera a conta, enquanto cada nitrogênio acrescenta um hidrogênio. No paracetamol, C₈H₉NO₂, o anel, as três duplas do anel e a dupla C=O explicam a diferença em relação a C₈H₁₉N.

> [!pegadinha] Hidrogênio escondido
> Ao contar a fórmula de um desenho de linha, o erro mais comum é esquecer hidrogênios implícitos ou contar um H em carbono que já faz quatro ligações. Um carbono de anel que recebeu um substituinte não tem hidrogênio se já faz uma dupla e duas simples.

## Mapa da seção

A tabela reúne as ideias que decidem a maioria dos itens.

| Ideia | Resumo |
| --- | --- |
| Química Orgânica | Estudo dos compostos de carbono, com exceções |
| Wöhler, 1828 | Ureia a partir de cianato de amônio |
| Carbono | Z = 6, quatro elétrons de valência, tetravalente |
| Variedade | Encadeamento, raio pequeno, ligações múltiplas |
| Valências | C 4, N 3, O 2, H e halogênios 1 |
| Linha | Vértice é carbono; H de carbono fica implícito |

### Para fixar

- A definição atual de Química Orgânica se baseia no carbono, e não na origem vital da substância.
- CO, CO₂, carbonatos, bicarbonatos, ácido carbônico e cianetos são tratados como inorgânicos.
- A síntese da ureia por Wöhler enfraqueceu a teoria da força vital.
- O carbono neutro faz quatro ligações covalentes e forma cadeias.
- Ligação simples é σ; a dupla tem uma σ e uma π; a tripla tem uma σ e duas π.
- Na fórmula de linha, os hidrogênios ligados a carbono são deduzidos pela tetravalência.
- Substâncias diferentes podem ter a mesma fórmula molecular.
