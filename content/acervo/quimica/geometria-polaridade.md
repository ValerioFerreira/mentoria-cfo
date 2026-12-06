---
id: "quimica/geometria-polaridade"
titulo: "Geometria molecular e polaridade"
objetivo: "Prever a geometria molecular pela teoria RPECV e decidir se a molécula é polar ou apolar."
materias: ["quimica"]
base: [{"aula": "quimica/a04", "paginas": "25-40"}]
edital: ["geral:1.4a"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-83"
fontes: ["Atkins, Peter; Jones, Loretta. Princípios de Química: questionando a vida moderna e o meio ambiente. Porto Alegre: Bookman.", "Brown, Theodore L. et al. Química: a ciência central. São Paulo: Pearson."]
notas: ""
costura: "feita"
origem: [{"trecho": "quimica/a04/s03", "partes": ["Limites da teoria do octeto e a mecânica quântica", "O modelo de repulsão de pares eletrônicos da camada de valência (RPECV)", "Classificação sistemática das geometrias moleculares", "Polaridade molecular e momento dipolar resultante", "Forças de London (dipolo induzido)"]}]
blocos: [{"titulo": "Limites da teoria do octeto e a mecânica quântica", "trecho": "quimica/a04/s03"}, {"titulo": "O modelo de repulsão de pares eletrônicos da camada de valência (RPECV)", "trecho": "quimica/a04/s03"}, {"titulo": "Classificação sistemática das geometrias moleculares", "trecho": "quimica/a04/s03"}, {"titulo": "Polaridade molecular e momento dipolar resultante", "trecho": "quimica/a04/s03"}, {"titulo": "Forças de London (dipolo induzido)", "trecho": "quimica/a04/s03"}]
---
A forma de uma molécula decide se ela é polar, e a polaridade decide como ela interage com as outras. A teoria da repulsão dos pares eletrônicos permite prever essa forma contando as nuvens de elétrons em torno do átomo central. As questões pedem a geometria de uma espécie, o ângulo de ligação e a polaridade resultante.

> [!objetivos]
> - Contar ligantes e pares livres do átomo central.
> - Prever a geometria molecular e o ângulo com a notação AXₘEₙ.
> - Determinar a polaridade pela soma dos vetores de momento dipolar.
> - Explicar as forças de London em moléculas apolares.
## Limites da teoria do octeto e a mecânica quântica

A teoria do octeto baseou-se na estabilidade dos gases nobres. Porém, pela mecânica quântica, a estabilização não depende só do número 8 na camada externa. A organização dos orbitais atômicos e a energia dos elétrons determinam a estabilidade real das espécies.

O primeiro nível de energia (n = 1) tem apenas o orbital 1s. Ele comporta no máximo 2 elétrons. Por isso, elementos leves como hidrogênio e hélio se estabilizam com dueto eletrônico. Não há espaço físico para 8 elétrons nessa camada primitiva.

```mermaid Comparação de Capacidade dos Níveis de Energia
flowchart TD
    A["Nível 1 (n = 1)"] --> B["Apenas Orbital 1s: Máximo de 2 Elétrons (Dueto)"]
    C["Nível 2 (n = 2)"] --> D["Orbitais 2s e 2p: Máximo de 8 Elétrons (Octeto Estrito)"]
    E["Nível 3 em Diante (n ≥ 3)"] --> F["Orbitais s, p e d: Capacidade Expandida (Hipervalência)"]
```

Nos elementos do segundo período (como carbono, nitrogênio, oxigênio e flúor), a camada externa é o nível n = 2. Esse nível abriga um orbital 2s e três orbitais 2p, totalizando 8 elétrons. Para eles, o octeto funciona com grande rigor, sendo impossível acomodar mais elétrons por falta de subníveis adicionais.

Do terceiro período em diante (n ≥ 3), os átomos contam com subníveis d energeticamente acessíveis. Esses orbitais podem participar ativamente de ligações covalentes. Isso permite acomodar 10 ou 12 elétrons na camada de valência, gerando o fenômeno da hipervalência ou octeto expandido (como em PCl₅ e SF₆).

Além disso, átomos com poucos elétrons e raio pequeno formam espécies estáveis com octeto incompleto (BeCl₂ com 4 elétrons e BF₃ com 6). Já moléculas com número ímpar de elétrons (como NO e NO₂) retêm elétrons desemparelhados estáveis no estado fundamental.

## O modelo de repulsão de pares eletrônicos da camada de valência (RPECV)

Para deduzir a forma tridimensional das moléculas, a química adota o modelo RPECV (conhecido pela sigla em inglês VSEPR). Esse modelo correlaciona a repulsão eletrostática à minimização energética da molécula.

O princípio básico afirma que os pares de elétrons ao redor do centro funcionam como regiões de densidade negativa. Pela repulsão entre cargas de mesmo sinal, essas nuvens se afastam ao máximo no espaço. Essa orientação reduz a energia do sistema e define a simetria molecular.

```mermaid Princípio de Afastamento da Teoria RPECV
flowchart LR
    A["Nuvens Eletrônicas ao Redor do Centro"] --> B["Repulsão Eletrostática Mútua"]
    B --> C["Afastamento Angular Máximo"]
    C --> D["Mínima Energia Potencial"]
    D --> E["Geometria Molecular Definida"]
```

Aplicam-se três regras práticas diretas para a interpretação das estruturas:

1. **Definição de nuvem:** cada ligação (seja simples, dupla ou tripla) conta como uma única nuvem eletrônica de densidade negativa.
2. **Pares livres como nuvens:** cada par isolado no átomo central conta como uma nuvem independente de elétrons.
3. **Repulsão assimétrica:** pares livres ocupam maior volume espacial que pares ligantes. Por isso, exercem repulsão mais forte sobre os elétrons vizinhos:
   Par livre – Par livre > Par livre – Par ligante > Par ligante – Par ligante.

Pares isolados no átomo central empurram as ligações adjacentes e comprimem os ângulos entre elas.

> [!atencao]
> **Geometria Eletrônica versus Molecular**
> A geometria eletrônica considera todas as nuvens de elétrons (ligações e pares isolados).
> A geometria molecular descreve apenas a posição dos núcleos dos átomos no espaço.
> Os pares isolados comprimem os ângulos, mas não contam como vértices na forma geométrica da molécula.

## Classificação sistemática das geometrias moleculares

Na teoria RPECV, usa-se a notação geral AXₘEₙ para descrever as espécies químicas:
- **A:** átomo central da molécula.
- **X:** átomos terminais ligados ao centro (quantidade m de ligantes).
- **E:** pares de elétrons livres no centro (quantidade n de pares não ligantes).

A soma m + n dá o total de nuvens ao redor do núcleo central, determinando o arranjo eletrônico básico.

```mermaid Relação entre Nuvens e Formas Básicas
flowchart TD
    A["Nuvens ao Redor do Centro"] --> B["2 Nuvens: Arranjo Linear (180°)"]
    A --> C["3 Nuvens: Arranjo Trigonal Plano (120°)"]
    A --> D["4 Nuvens: Arranjo Tetraédrico (109,5°)"]
    A --> E["5 Nuvens: Arranjo Bipiramidal Trigonal (90° e 120°)"]
    A --> F["6 Nuvens: Arranjo Octaédrico (90°)"]
```

Examinemos as geometrias resultantes de cada arranjo estrutural:

### Espécies com duas nuvens eletrônicas (m + n = 2)

O afastamento máximo entre duas nuvens ocorre no ângulo de 180°:

- **Notação AX₂E₀ (Geometria Linear):** sem pares livres no centro. Os átomos formam uma reta com ângulo de 180°. Exemplos clássicos: BeCl₂, CO₂ e HCN. Moléculas diatômicas (como H₂, O₂, N₂ e CO) são sempre lineares, pois dois pontos definem uma única reta no espaço.

### Espécies com três nuvens eletrônicas (m + n = 3)

Três nuvens apontam para os vértices de um triângulo plano com ângulos de 120°:

- **Notação AX₃E₀ (Geometria Trigonal Plana):** todos os pares são ligantes. Os átomos ficam no mesmo plano com ângulos de 120°. Exemplos: BF₃, SO₃ e formaldeído.
- **Notação AX₂E₁ (Geometria Angular):** o centro tem 2 ligantes e 1 par livre. A repulsão do par isolado fecha o ângulo para menos de 120°. Exemplos: SO₂ (cerca de 119°) e O₃ (cerca de 117°).

### Espécies com quatro nuvens eletrônicas (m + n = 4)

Quatro nuvens apontam para os vértices de um tetraedro regular com ângulo ideal de 109,5°:

- **Notação AX₄E₀ (Geometria Tetraédrica):** 4 ligantes e nenhum par livre. Os ligantes ocupam os quatro vértices com ângulos de 109,5°. Exemplos: CH₄, CCl₄, SiH₄ e NH₄⁺.
- **Notação AX₃E₁ (Geometria Piramidal Trigonal):** 3 ligantes e 1 par livre no topo. A repulsão do par comprime os ângulos para menos de 109,5°: cerca de 107° no NH₃ e cerca de 100° no PCl₃. O centro fica acima da base triangular.
- **Notação AX₂E₂ (Geometria Angular):** 2 ligantes e 2 pares livres. Dois pares exercem forte repulsão sobre as ligações, fechando o ângulo para 104,5° na água (H₂O), o exemplo clássico. O sulfeto de hidrogênio (H₂S) tem a mesma geometria angular, mas com ângulo de cerca de 92°, porque o enxofre é maior e menos eletronegativo que o oxigênio.

```mermaid Efeito da Compressão Angular por Pares Livres
flowchart LR
    A["Tetraedro (CH₄): 0 Pares Livres (109,5°)"] --> B["Piramidal (NH₃): 1 Par Livre (107°)"]
    B --> C["Angular (H₂O): 2 Pares Livres (104,5°)"]
```

### Espécies com cinco nuvens eletrônicas (m + n = 5 - Octeto expandido)

Cinco nuvens formam uma bipirâmide trigonal com posições equatoriais (120°) e axiais (90°):

- **Notação AX₅E₀ (Bipiramidal Trigonal):** 5 ligantes e 0 par livre. Exemplo: PCl₅.
- **Notação AX₄E₁ (Gangorra ou Seesaw):** 4 ligantes e 1 par livre equatorial. Exemplo: SF₄.
- **Notação AX₃E₂ (Forma de T):** 3 ligantes e 2 pares livres equatoriais. Exemplo: ClF₃.
- **Notação AX₂E₃ (Linear):** 2 ligantes axiais e 3 pares livres equatoriais a 180°. Exemplo: XeF₂ e o ânion I₃⁻.

### Espécies com seis nuvens eletrônicas (m + n = 6 - Octeto expandido)

Seis nuvens formam um octaedro com ângulos mútuos de 90° e 180°:

- **Notação AX₆E₀ (Octaédrica):** 6 ligantes e 0 par livre. Exemplo: SF₆.
- **Notação AX₅E₁ (Piramidal de Base Quadrada):** 5 ligantes e 1 par livre. Exemplo: BrF₅.
- **Notação AX₄E₂ (Quadrado Planar):** 4 ligantes e 2 pares livres axiais opostos. Exemplo: XeF₄.

| Nuvens | Ligantes (m) | Livres (n) | Notação | Geometria Eletrônica | Geometria Molecular | Ângulo | Exemplos |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2 | 2 | 0 | AX₂E₀ | Linear | Linear | 180° | BeCl₂, CO₂ |
| 3 | 3 | 0 | AX₃E₀ | Trigonal plana | Trigonal plana | 120° | BF₃, SO₃ |
| 3 | 2 | 1 | AX₂E₁ | Trigonal plana | Angular | < 120° (SO₂ ≈ 119°, O₃ ≈ 117°) | SO₂, O₃ |
| 4 | 4 | 0 | AX₄E₀ | Tetraédrica | Tetraédrica | 109,5° | CH₄, CCl₄ |
| 4 | 3 | 1 | AX₃E₁ | Tetraédrica | Piramidal trigonal | ~107° no NH₃; ~100° no PCl₃ | NH₃, PCl₃ |
| 4 | 2 | 2 | AX₂E₂ | Tetraédrica | Angular | 104,5° na H₂O; ~92° no H₂S | H₂O, H₂S |
| 5 | 5 | 0 | AX₅E₀ | Bipiramidal trigonal | Bipiramidal trigonal | 90° e 120° | PCl₅ |
| 5 | 4 | 1 | AX₄E₁ | Bipiramidal trigonal | Gangorra (Seesaw) | < 90°, < 120° | SF₄ |
| 5 | 3 | 2 | AX₃E₂ | Bipiramidal trigonal | Forma de T | ~90°, 180° | ClF₃ |
| 5 | 2 | 3 | AX₂E₃ | Bipiramidal trigonal | Linear | 180° | XeF₂ |
| 6 | 6 | 0 | AX₆E₀ | Octaédrica | Octaédrica | 90° | SF₆ |
| 6 | 5 | 1 | AX₅E₁ | Octaédrica | Piramidal quadrada | ~90° | BrF₅ |
| 6 | 4 | 2 | AX₄E₂ | Octaédrica | Quadrado planar | 90° e 180° | XeF₄ |

> [!resolvido]
> **Exercício Resolvido: Geometria de CO₂ e H₂O**
> Explique por que CO₂ e H₂O têm geometrias diferentes, embora ambas tenham fórmula do tipo AB₂.
>
> **Resolução passo a passo:**
> 1. *CO₂:* O carbono forma duas duplas ligações (O=C=O) e não tem pares livres no centro. São 2 nuvens (AX₂E₀). A geometria molecular é linear (180°).
> 2. *H₂O:* O oxigênio forma duas simples (H–O–H) e tem 2 pares livres. São 4 nuvens (AX₂E₂). Os pares livres comprimem as ligações para 104,5°, gerando geometria angular.
>
> **Conclusão:** O CO₂ é linear por não ter pares livres no centro. A água é angular porque os 2 pares isolados dobram a molécula.

## Polaridade molecular e momento dipolar resultante

A polaridade de uma molécula depende da polaridade de cada ligação e de sua geometria espacial. A análise exige combinar eletronegatividade e disposição tridimensional.

Cada ligação polar funciona como um vetor chamado momento dipolar (μ). O módulo depende da diferença de eletronegatividade. Seu sentido aponta para o átomo mais eletronegativo da ligação.

O momento dipolar resultante (vetor μ_res) é a soma vetorial de todos os momentos individuais da molécula:

- **Molécula apolar:** soma vetorial nula (μ_res = 0). Ocorre quando a molécula é altamente simétrica com ligantes iguais, anulando os dipolos no espaço.
- **Molécula polar:** soma vetorial não nula (μ_res ≠ 0). Ocorre quando a geometria é assimétrica ou os ligantes são diferentes, criando um polo elétrico permanente.

```mermaid Comparação Vetorial de Polaridade
flowchart TD
    A["Dióxido de Carbono (CO₂)"] --> B["Geometria Linear: Vetores C=O Iguais e Opostos (180°)"]
    B --> C["Soma Nula: μ_res = 0 -> Apolar"]
    D["Água (H₂O)"] --> E["Geometria Angular: Vetores O–H Inclinados a 104,5°"]
    E --> F["Soma Não Nula: μ_res ≠ 0 -> Polar"]
```

Casos comparativos frequentes em provas:

1. **CO₂ versus H₂O:** no CO₂ linear, dois vetores C=O iguais e opostos se anulam (μ_res = 0; apolar). Na H₂O angular, os dois vetores O–H somam-se na direção do oxigênio (μ_res ≠ 0; polar).
2. **BF₃ versus NH₃:** no BF₃ trigonal plano (120°), três vetores iguais a 120° se anulam (apolar). Na NH₃ piramidal, os três vetores N–H somam-se na direção do topo (polar).
3. **CH₄ versus CHCl₃:** no CH₄ tetraédrico simétrico, os dipolos se anulam (apolar). No CHCl₃, a troca de um ligante quebra a simetria, tornando a molécula polar.

> [!esquema]
> **Guia Rápido de Julgamento de Polaridade**
> - Átomo central sem pares livres com ligantes iguais: apolar (ex.: CO₂, BF₃, CH₄, CCl₄, SF₆).
> - Átomo central com pares livres: em geral polar (ex.: H₂O, NH₃, SO₂).
> - Exceções de pares livres simétricos apolares: XeF₂ (linear) e XeF₄ (quadrado planar).

> [!pegadinha]
> **Ligação Polar Não Garante Molécula Polar**
> CO₂, BF₃, CCl₄ e SF₆ possuem ligações polares fortes. Porém, são todas moléculas apolares por causa da simetria geométrica que anula a resultante vetorial.

## Forças de London (dipolo induzido)

A interação intermolecular mais universal é a força de dispersão de London (dipolo induzido ou instantâneo).

Fritz London explicou sua base quântica:

1. Os elétrons movem-se de forma contínua ao redor dos núcleos.
2. Em um dado instante, flutuações estatísticas criam uma concentração desigual de carga na nuvem.
3. Essa assimetria temporária cria um dipolo instantâneo transitório.
4. O dipolo instantâneo polariza a molécula vizinha, criando um dipolo induzido.
5. Estabelece-se uma atração fraca temporária entre os dipolos: a força de London.

```mermaid Mecanismo das Forças de Dispersão de London
flowchart LR
    A["Nuvem Neutra Simétrica"] --> B["Flutuação Momentânea: Dipolo Instantâneo"]
    B --> C["Indução na Partícula Vizinha"]
    C --> D["Formação de Dipolo Induzido"]
    D --> E["Atração de London"]
```

As forças de London existem em todas as substâncias da natureza. Porém, são a única força atrativa entre moléculas apolares (O₂, N₂, CH₄, CO₂) e gases nobres isolados.

Sua intensidade cresce com a polarizabilidade da nuvem eletrônica. Nuvens maiores e mais difusas distorcem-se com facilidade diante de campos elétricos vizinhos.

Isso explica a variação física nos halogênios:

| Halogênio | Fórmula | Massa Molar (g/mol) | Total de Elétrons | Estado a 25 °C | Ponto de Ebulição (°C) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Flúor | F₂ | 38 | 18 | Gasoso | -188,1 |
| Cloro | Cl₂ | 71 | 34 | Gasoso | -34,0 |
| Bromo | Br₂ | 160 | 70 | Líquido | +58,8 |
| Iodo | I₂ | 254 | 106 | Sólido | +184,3 |

No flúor e cloro, a nuvem é pequena e as forças de London são fracas (gases). No bromo e iodo, o alto número de elétrons amplia a atração, tornando o bromo líquido e o iodo sólido.

> [!bizu]
> **Sublimação de Sólidos Apolares**
> Cristais de iodo (I₂) e gelo seco (CO₂) são mantidos por forças de London.
> Como essas atrações são fracas, eles sublimam com facilidade à pressão ambiente, passando direto de sólido a gás.

## Mapa da seção

| Nuvens | Pares livres | Geometria | Exemplo |
| --- | --- | --- | --- |
| 2 | 0 | Linear | CO₂ |
| 3 | 0 | Trigonal plana | BF₃ |
| 3 | 1 | Angular | SO₂ |
| 4 | 0 | Tetraédrica | CH₄ |
| 4 | 1 | Piramidal | NH₃ |
| 4 | 2 | Angular | H₂O |
| 5 | 0 | Bipiramidal trigonal | PCl₅ |
| 6 | 0 | Octaédrica | SF₆ |

### Para fixar

- Ligações duplas e triplas contam como uma nuvem só.
- Pares livres no centro fecham os ângulos: 109,5° no CH₄, 107° no NH₃, 104,5° na H₂O.
- CO₂ é linear e apolar; H₂O é angular e polar.
- Molécula com ligações polares pode ser apolar se os vetores se anulam.
- Geometria simétrica com ligantes iguais e sem pares livres no centro indica molécula apolar.
- Moléculas apolares interagem por forças de London.