---
id: "quimica/formula-molecular"
titulo: "Fórmulas percentual, mínima e molecular"
objetivo: "Representar substâncias por fórmulas e deduzir fórmulas mínima e molecular a partir de dados de massa, volume e combustão."
materias: ["quimica"]
base: [{"aula": "quimica/a07", "paginas": "29-35"}]
edital: ["geral:1.5a", "geral:2.1b"]
prerequisitos: ["quimica/mol-massa-molar-volume-molar", "quimica/ligacao-covalente-lewis"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-16"
fontes: ["OpenStax, Chemistry 2e, 3.2 Determining Empirical and Molecular Formulas — https://openstax.org/books/chemistry-2e/pages/3-2-determining-empirical-and-molecular-formulas — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 3.1 Formula Mass and the Mole Concept — https://openstax.org/books/chemistry-2e/pages/3-1-formula-mass-and-the-mole-concept — consultado em 2026-11-25"]
notas: "Fixação com uma questão da banca AOCP e três inéditas já existentes no banco (as demais candidatas são de outros assuntos ou dependem de figura). Estruturas de Lewis tratadas em resumo, conforme o item de edital. Cobertura 0,53 (aviso): faltam termos dos exemplos do material-base. 8 quadros (aviso): um resolvido por método."
---
Uma fórmula química resume quais elementos formam uma substância e em que quantidade. Um laboratório, ao analisar um pó desconhecido, recebe porcentagens em massa, e não fórmulas. Esta seção mostra como representar substâncias e como chegar à fórmula a partir desses dados, um cálculo clássico das provas.

> [!objetivos]
> - Distinguir fórmulas molecular, mínima, centesimal, eletrônica e estrutural.
> - Calcular a composição percentual a partir de uma fórmula.
> - Deduzir a fórmula mínima e a molecular.
> - Usar dados de combustão e de gás para identificar um composto.

## Tipos de fórmula

A **fórmula molecular** informa quais elementos existem na molécula e quantos átomos de cada um: C₆H₁₂O₆ para a glicose. A **fórmula mínima**, ou **empírica**, mostra apenas a menor proporção em números inteiros: CH₂O. Substâncias diferentes podem ter a mesma fórmula mínima. O ácido acético (C₂H₄O₂) e a glicose compartilham CH₂O, assim como o acetileno (C₂H₂) e o benzeno (C₆H₆) compartilham CH. Em compostos iônicos, que não têm moléculas, a fórmula indica a proporção mínima entre íons, como NaCl ou CaCl₂.

A **composição centesimal** (ou percentual) informa a porcentagem em massa de cada elemento. As fórmulas **eletrônica** e **estrutural** mostram como os átomos se ligam.

A tabela compara os tipos de representação.

| Fórmula | O que mostra | Exemplo: água |
| --- | --- | --- |
| Centesimal | % em massa | H 11,1% e O 88,9% |
| Mínima | menor proporção | H₂O |
| Molecular | átomos por molécula | H₂O |
| Eletrônica (Lewis) | elétrons de valência | H:Ö:H com dois pares livres |
| Estrutural plana | ligações como traços | H–O–H |

### Estruturas de Lewis

Na **fórmula eletrônica**, ou de Lewis, os elétrons da camada de valência aparecem como pontos ao redor do símbolo. Cada **par compartilhado** é uma ligação covalente, e os pares não usados são **pares livres**. Em geral, os átomos buscam oito elétrons na última camada (regra do octeto); o hidrogênio se completa com dois.

Para montá-la, some os elétrons de valência, ligue os átomos ao central com pares, complete os octetos dos externos e coloque o que sobrar no central. Se faltar octeto, converta pares livres em ligações duplas ou triplas. No CO₂ há 4 + 2 × 6 = 16 elétrons, o que leva a duas ligações duplas e quatro pares livres nos oxigênios.

O desenho a seguir mostra os pares da água e do dióxido de carbono.

```svg Estruturas de Lewis da água e do gás carbônico
<svg viewBox="0 0 600 170" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="600" height="170" fill="#ffffff"/>
  <text x="130" y="90" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e" text-anchor="middle">O</text>
  <text x="70" y="90" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e" text-anchor="middle">H</text>
  <text x="190" y="90" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e" text-anchor="middle">H</text>
  <circle cx="97" cy="80" r="3" fill="#d4301f"/><circle cx="97" cy="90" r="3" fill="#d4301f"/>
  <circle cx="163" cy="80" r="3" fill="#d4301f"/><circle cx="163" cy="90" r="3" fill="#d4301f"/>
  <circle cx="125" cy="65" r="3" fill="#2563eb"/><circle cx="137" cy="65" r="3" fill="#2563eb"/>
  <circle cx="125" cy="103" r="3" fill="#2563eb"/><circle cx="137" cy="103" r="3" fill="#2563eb"/>
  <text x="130" y="145" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778" text-anchor="middle">água: 2 pares ligantes, 2 livres</text>
  <text x="440" y="90" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e" text-anchor="middle">C</text>
  <text x="360" y="90" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e" text-anchor="middle">O</text>
  <text x="520" y="90" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e" text-anchor="middle">O</text>
  <circle cx="390" cy="76" r="3" fill="#d4301f"/><circle cx="390" cy="84" r="3" fill="#d4301f"/><circle cx="410" cy="76" r="3" fill="#d4301f"/><circle cx="410" cy="84" r="3" fill="#d4301f"/>
  <circle cx="470" cy="76" r="3" fill="#d4301f"/><circle cx="470" cy="84" r="3" fill="#d4301f"/><circle cx="490" cy="76" r="3" fill="#d4301f"/><circle cx="490" cy="84" r="3" fill="#d4301f"/>
  <circle cx="354" cy="65" r="3" fill="#2563eb"/><circle cx="366" cy="65" r="3" fill="#2563eb"/><circle cx="354" cy="103" r="3" fill="#2563eb"/><circle cx="366" cy="103" r="3" fill="#2563eb"/>
  <circle cx="514" cy="65" r="3" fill="#2563eb"/><circle cx="526" cy="65" r="3" fill="#2563eb"/><circle cx="514" cy="103" r="3" fill="#2563eb"/><circle cx="526" cy="103" r="3" fill="#2563eb"/>
  <text x="440" y="145" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778" text-anchor="middle">CO₂: 2 ligações duplas</text>
</svg>
```

### Mesma fórmula, estruturas diferentes

A fórmula molecular não descreve as ligações. Etanol e éter dimetílico têm C₂H₆O, mas os átomos se unem em ordens distintas, e as propriedades mudam. Esses compostos são **isômeros**.

```molecula Dois compostos com fórmula C2H6O
[{"smiles": "CCO", "rotulo": "etanol, C₂H₆O"}, {"smiles": "COC", "rotulo": "éter dimetílico, C₂H₆O"}]
```

> [!pegadinha] Fórmula mínima não identifica a substância
> Dizer que um composto com CH₂O é necessariamente glicose está errado. Várias substâncias têm essa proporção. A massa molar é que define o múltiplo.

## Da análise elementar à fórmula

Um químico que sintetiza uma substância precisa confirmar se o produto obtido é o desejado. Um equipamento chamado **analisador elementar** queima uma pequena massa da amostra e mede os gases formados. Com isso, determina com boa exatidão as porcentagens de carbono, hidrogênio, nitrogênio, enxofre e, em muitos aparelhos, oxigênio. O resultado é a composição percentual, não a fórmula molecular.

Para identificar a substância, faltam duas informações que o roteiro combina: a **proporção entre os átomos**, obtida das porcentagens, e a **massa molar**, medida por outro método, como a espectrometria de massas. A fórmula molecular compatível reforça a identificação, mas não a prova sozinha, pois há isômeros. Perícias e laboratórios de controle usam essa sequência para conferir medicamentos e analisar materiais apreendidos.

O roteiro completo tem cinco etapas, na ordem:

1. Transformar porcentagens em gramas, considerando 100 g de amostra.
2. Dividir cada massa pela massa atômica do elemento.
3. Dividir pelo menor número de mols e obter inteiros: são os subscritos da fórmula mínima.
4. Dividir a massa molar da substância pela massa da fórmula mínima.
5. Multiplicar os subscritos pelo número encontrado.

## Composição percentual

A porcentagem em massa de um elemento é a massa dele em um mol dividida pela massa molar do composto:

    % = (índice × massa atômica / M) × 100

> [!resolvido] Composição da ureia
> **Enunciado.** Calcule a composição centesimal da ureia, CH₄N₂O. (C = 12, H = 1, N = 14, O = 16)
> 1. M = 12 + 4 + 28 + 16 = 60 g/mol.
> 2. C: 12 / 60 = 20%. H: 4 / 60 = 6,7%.
> 3. N: 28 / 60 = 46,7%. O: 16 / 60 = 26,7%.
> **Resposta:** 20% C, 6,7% H, 46,7% N e 26,7% O; a soma é 100%, a menos de arredondamento.

A porcentagem se aplica a qualquer amostra pura. Em 300 g de ureia há 140 g de nitrogênio.

## Fórmula mínima

Para ir das porcentagens à fórmula mínima, quatro passos bastam.

1. Suponha 100 g de amostra, de modo que cada porcentagem vira gramas.
2. Divida cada massa pela massa atômica, obtendo mols.
3. Divida todos os valores pelo menor deles.
4. Se aparecer fração, multiplique todos para chegar a inteiros.

A tabela indica o multiplicador conforme a parte decimal.

| Terminação | Exemplo | Multiplicar por |
| --- | --- | --- |
| ,5 | 1,5 | 2 |
| ,33 ou ,67 | 1,33 | 3 |
| ,25 ou ,75 | 1,25 | 4 |
| próximo de inteiro | 1,99 | arredondar |

> [!resolvido] Sal com três elementos
> **Enunciado.** Um sólido tem 43,4% de Na, 11,3% de C e 45,3% de O. Qual a fórmula mínima? (Na = 23)
> 1. Mols: Na 43,4 / 23 = 1,89; C 11,3 / 12 = 0,94; O 45,3 / 16 = 2,83.
> 2. Divida por 0,94: Na 2,0; C 1,0; O 3,0.
> **Resposta:** Na₂CO₃, o carbonato de sódio.

> [!resolvido] Proporção fracionária
> **Enunciado.** Um óxido tem 72,4% de ferro e 27,6% de oxigênio. (Fe = 56)
> 1. Fe: 72,4 / 56 = 1,29; O: 27,6 / 16 = 1,73.
> 2. Divida por 1,29: Fe 1; O 1,34.
> 3. Multiplique por 3: Fe 3 e O 4.
> **Resposta:** Fe₃O₄.

Arredonde só no fim: arredondar os mols cedo demais troca a fórmula. Mantenha duas ou três casas até a divisão final. Valores como 1,33 não viram 1, e sim pedem a multiplicação por 3.

## Fórmula molecular

A fórmula molecular é um **múltiplo inteiro** da mínima:

    n = M da substância / M da fórmula mínima

Multiplique cada índice por n. Se n = 1, as duas fórmulas coincidem.

> [!resolvido] Hidrocarboneto de massa molar 56
> **Enunciado.** Um composto tem 85,7% de C e 14,3% de H, com M = 56 g/mol.
> 1. Mols: C 85,7 / 12 = 7,14; H 14,3 / 1 = 14,3. Proporção 1 : 2, fórmula mínima CH₂, com 14 g/mol.
> 2. n = 56 / 14 = 4.
> **Resposta:** C₄H₈.

> [!resolvido] Óxido de nitrogênio
> **Enunciado.** Um gás de interesse ambiental tem 30,4% de N e 69,6% de O, com M = 92 g/mol. Qual a fórmula molecular?
> 1. Em 100 g: N 30,4 / 14 = 2,17 mol; O 69,6 / 16 = 4,35 mol.
> 2. Dividindo por 2,17: 1 N para 2,0 O. Fórmula mínima NO₂, de massa 46.
> 3. n = 92 / 46 = 2.
> **Resposta:** N₂O₄, o tetróxido de dinitrogênio.

Se a porcentagem de um elemento não for informada, calcule-a por diferença, subtraindo de 100% a soma das demais. Isso só vale quando se sabe quais elementos compõem a substância.

### Quando a massa molar vem de um gás

O enunciado pode esconder a massa molar. Nas CNTP, M = (massa × 22,4) / volume em litros. Também vale M = d × 22,4, com a densidade em g/L. Um vapor com densidade relativa ao hidrogênio igual a 22 tem M = 22 × 2 = 44 g/mol.

> [!resolvido] Vapor de um combustível
> **Enunciado.** 5,6 L de um gás nas CNTP pesam 11 g, e ele tem 81,8% de C e 18,2% de H. Qual a fórmula?
> 1. n = 5,6 / 22,4 = 0,25 mol, M = 11 / 0,25 = 44 g/mol.
> 2. Mols em 100 g: C 6,82; H 18,2. Proporção 1 : 2,67, vezes 3: C₃H₈.
> 3. M(C₃H₈) = 44, logo n = 1.
> **Resposta:** C₃H₈, o propano.

## Análise por combustão

Compostos de C, H e O queimados completamente produzem CO₂ e H₂O. Todo o carbono vai para o CO₂ e todo o hidrogênio para a água. O oxigênio da amostra se obtém **por diferença**, pois parte do oxigênio dos produtos veio do ar.

> [!resolvido] Composto de três elementos
> **Enunciado.** A queima de 3,0 g de um composto de C, H e O gera 4,4 g de CO₂ e 1,8 g de H₂O. A massa molar é 60 g/mol.
> 1. Carbono: 4,4 / 44 = 0,10 mol, 1,2 g.
> 2. Hidrogênio: 1,8 / 18 = 0,10 mol de água, ou 0,20 mol de H, 0,2 g.
> 3. Oxigênio: 3,0 − 1,2 − 0,2 = 1,6 g, ou 0,10 mol.
> 4. Proporção 1 : 2 : 1: CH₂O (30 g/mol). n = 60 / 30 = 2.
> **Resposta:** C₂H₄O₂.

Quando a questão informa os mols de composto, a contagem é direta: o número de mols de CO₂ por mol de composto dá o índice do carbono, o dobro dos mols de água dá o do hidrogênio, e o oxigênio se fecha pelo balanço da equação.

## Mapa da seção

O esquema mostra o caminho dos dados à fórmula.

```mermaid Do laboratório à fórmula molecular
flowchart TD
  A[Porcentagem ou massas] --> B[Mols de cada elemento]
  B --> C[Dividir pelo menor]
  C --> D[Fórmula mínima]
  D --> E[Obter M da substância]
  E --> F[n = M / M mínima]
  F --> G[Fórmula molecular]
```

### Para fixar

- A fórmula mínima é a menor proporção inteira entre os elementos.
- A fórmula molecular é a mínima multiplicada por um número inteiro.
- Composição centesimal é a massa de cada elemento sobre a massa molar.
- Frações como 1,5 e 1,33 pedem multiplicação por 2 e por 3.
- Na combustão, o oxigênio da amostra sai por diferença de massas.
- Compostos diferentes podem ter a mesma fórmula molecular e estruturas distintas.
- Em Lewis, pares compartilhados são ligações e pares não usados são pares livres.
