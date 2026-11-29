---
id: "matematica/geometria-ponto-reta-angulos"
titulo: "Noções primitivas, posições de retas e ângulos"
objetivo: "Reconhecer posições de retas e planos, converter medidas de ângulos e calcular ângulos em retas paralelas, relógios e figuras."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "3-14"}, {"complemento": "mat-complementos-edital.md", "parte": "2. Posições de retas (no plano e no espaço) — item 2.5"}]
edital: ["geral:2.4", "geral:2.5", "pcpe:15"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.1 Points, Lines, and Planes — https://openstax.org/books/contemporary-mathematics/pages/10-1-points-lines-and-planes — consultado em 2026-11-25", "OpenStax, Contemporary Mathematics, 10.2 Angles — https://openstax.org/books/contemporary-mathematics/pages/10-2-angles — consultado em 2026-11-25", "MentorIA, complemento autoral de Matemática: posições de retas — content/complements/mat-complementos-edital.md — consultado em 2026-11-25"]
notas: "11 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método."
---
Ponto, reta, plano e ângulo são o vocabulário de toda a geometria. Quem confunde reta com segmento, paralela com reversa ou complemento com suplemento erra a questão antes de calcular. As provas cobram esse assunto de duas formas. A primeira pede classificações e posições relativas no plano e no espaço. A segunda pede contas com ângulos: conversão de unidades, retas paralelas cortadas por transversal e ponteiros de relógio.

> [!objetivos]
> - Distinguir ponto, reta, semirreta, segmento e plano.
> - Classificar posições entre retas, entre reta e plano e entre planos.
> - Converter graus, radianos, minutos e segundos.
> - Calcular ângulos complementares, suplementares e formados por uma transversal.
> - Calcular o ângulo entre os ponteiros de um relógio.

## Ponto, reta e plano

Ponto, reta e plano são **noções primitivas**: são aceitos sem definição e descritos por suas propriedades. O **ponto** não tem dimensão e indica uma posição. A **reta** tem uma dimensão e prolonga-se sem fim nos dois sentidos. O **plano** tem duas dimensões e estende-se sem limite, sem espessura. Usam-se letras maiúsculas para pontos (A, B, C), minúsculas para retas (r, s, t) e letras gregas para planos (α, β).

### Partes da reta

A **semirreta** tem origem e segue sem fim em um só sentido. O **segmento de reta** tem duas extremidades e comprimento que pode ser medido. Se um corredor de um escritório vai da porta A à porta B, o trajeto entre elas é o segmento AB. O facho de uma lanterna sugere uma semirreta, com origem na lâmpada.

Pontos que pertencem a uma mesma reta são **colineares**. Pontos e retas de um mesmo plano são **coplanares**.

### Quantos pontos determinam o quê

- Por **um** ponto passam infinitas retas.
- Por **dois pontos distintos** passa uma única reta.
- Por **três pontos não colineares** passa um único plano.
- Também determinam um plano: uma reta e um ponto fora dela, duas retas concorrentes ou duas paralelas distintas.

Por isso um banco de três pés nunca balança: as três pontas definem um só plano. Já uma mesa de quatro pés pode balançar, porque a quarta ponta pode ficar fora do plano das outras três.

> [!pegadinha] Três pontos quaisquer
> "Três pontos sempre determinam um plano" é falso. Se os três forem colineares, passam por eles infinitos planos.

## Posições relativas de retas e planos

A posição de duas retas depende de quantos pontos elas têm em comum e de estarem ou não no mesmo plano.

### Duas retas

No plano, duas retas são **coincidentes** (todos os pontos comuns), **concorrentes** (um só ponto comum) ou **paralelas distintas** (nenhum ponto comum). Concorrentes que formam 90° são **perpendiculares**; as demais são oblíquas. No espaço surge um caso novo: as retas **reversas**, que não se cruzam e não cabem no mesmo plano.

O quadro abaixo compara os três casos de duas retas distintas no espaço.

| Posição | Pontos comuns | Mesmo plano |
| --- | --- | --- |
| Concorrentes | um | sim |
| Paralelas distintas | nenhum | sim |
| Reversas | nenhum | não |

Um exemplo do trânsito: o eixo de uma avenida do Recife e o eixo de um viaduto que passa por cima, em outra direção, representam retas reversas.

Quando o ângulo entre duas reversas é de 90°, elas são **ortogonais**. Esse ângulo é medido traçando, por um mesmo ponto, uma paralela a cada reta. No uso mais comum, **perpendiculares** são concorrentes em ângulo reto, e **ortogonais** é o nome geral, que inclui as reversas.

> [!pegadinha] Não se encontram, logo são paralelas
> A frase só vale no plano. No espaço, duas retas sem ponto comum podem ser paralelas ou reversas. Falta verificar se existe um plano que contenha as duas.

> [!resolvido] Arestas reversas de um cubo
> **Enunciado:** escolhida uma aresta de um cubo, quantas das outras são paralelas, concorrentes e reversas a ela? Quantos pares de arestas reversas o cubo tem?
>
> **Raciocínio:** são 12 arestas, em três direções, com 4 arestas cada. Paralelas à escolhida: as outras 3 da mesma direção. Concorrentes: 2 em cada extremidade, total 4. Reversas: 11 − 3 − 4 = 4.
>
> Cada uma das 12 arestas tem 4 reversas, mas cada par é contado duas vezes: 12 · 4 / 2 = 24.
>
> **Resposta:** 3 paralelas, 4 concorrentes, 4 reversas e 24 pares de reversas.

### Reta e plano, plano e plano

A lista abaixo resume as posições que envolvem planos.

- Uma reta pode estar **contida** no plano (infinitos pontos comuns), ser **secante** (um ponto comum) ou ser **paralela** (nenhum).
- A reta secante pode ser **perpendicular** ou **oblíqua** ao plano.
- Dois planos podem ser **coincidentes**, **paralelos** (nenhum ponto comum) ou **secantes**, e então se cortam segundo uma reta.

Uma reta é perpendicular a um plano quando é perpendicular a todas as retas do plano que passam pelo ponto de encontro. Para garantir isso, basta que seja perpendicular a **duas retas concorrentes** do plano. Um mastro fincado no pátio está a prumo se forma ângulo reto com duas linhas do piso que se cruzam em sua base.

Outras propriedades úteis: duas retas paralelas a uma terceira são paralelas entre si; dois planos perpendiculares à mesma reta são paralelos; e duas retas reversas não determinam plano.

Com 4 pontos em que quaisquer 3 não são colineares e os 4 não são coplanares, obtêm-se C(4, 3) = 4 planos. Se os quatro forem coplanares, há um só.

## Ângulos e suas unidades

**Ângulo** é a região, ou a abertura, determinada por duas semirretas de mesma origem. A origem é o **vértice** e as semirretas são os **lados**. A **bissetriz** é a semirreta que divide o ângulo em dois ângulos de mesma medida.

### Classificação

A tabela a seguir organiza os ângulos pela medida.

| Nome | Medida em graus | Em radianos |
| --- | --- | --- |
| Agudo | entre 0° e 90° | entre 0 e π/2 |
| Reto | 90° | π/2 |
| Obtuso | entre 90° e 180° | entre π/2 e π |
| Raso | 180° | π |
| Uma volta | 360° | 2π |

### Graus e radianos

Um **radiano** é o ângulo central que, numa circunferência, determina um arco de comprimento igual ao raio. A meia-volta mede π rad. A conversão sai de uma regra de três:

    180° = π rad

Para passar de graus a radianos, multiplique por π/180. Para o caminho inverso, multiplique por 180/π. Os valores frequentes são 30° = π/6, 45° = π/4, 60° = π/3, 90° = π/2 e 270° = 3π/2.

> [!resolvido] Conversão nos dois sentidos
> **Enunciado:** converta 135° em radianos e 7π/12 rad em graus. Quanto mede, aproximadamente, 1 rad?
>
> **Passo 1:** 135 · π/180 = 3π/4 rad.
>
> **Passo 2:** (7π/12) · (180/π) = 7 · 15 = 105°.
>
> **Passo 3:** 1 rad = 180°/π ≈ 180/3,1416 ≈ 57,3°.
>
> **Resposta:** 3π/4 rad, 105° e cerca de 57,3°.

### Graus, minutos e segundos

O grau divide-se em 60 **minutos** (60′), e o minuto, em 60 **segundos** (60″). São unidades de ângulo, não de tempo. Ao somar, transporte cada grupo de 60 para a unidade acima. Ao subtrair, "empreste" 1° como 60′ ou 1′ como 60″.

> [!resolvido] Complemento e soma com minutos e segundos
> **Enunciado:** calcule o complemento de 38°47′52″ e a soma 25°36′45″ + 14°29′30″.
>
> **Complemento:** escreva 90° como 89°59′60″. Subtraindo coluna a coluna: 60 − 52 = 8″; 59 − 47 = 12′; 89 − 38 = 51°. Resultado: 51°12′8″.
>
> **Soma:** 45″ + 30″ = 75″ = 1′15″. Depois, 36 + 29 + 1 = 66′ = 1°6′. Por fim, 25 + 14 + 1 = 40°. Resultado: 40°6′15″.

> [!pegadinha] Decimal não é minuto
> 12,5° é 12°30′, e não 12°50′. A parte decimal do grau deve ser multiplicada por 60.

## Relações entre ângulos

Dois ângulos recebem nomes conforme a soma das medidas.

- **Complementares:** somam 90°. O complemento de x é 90° − x.
- **Suplementares:** somam 180°. O suplemento de x é 180° − x.
- **Replementares:** somam 360°. O replemento de x é 360° − x.

Ângulos **adjacentes** têm vértice e um lado em comum, sem sobrepor as regiões. Dois ângulos **opostos pelo vértice** nascem do cruzamento de duas retas e têm sempre a **mesma medida**. Os vizinhos nesse cruzamento são suplementares.

> [!resolvido] Equação com complemento e suplemento
> **Enunciado:** o suplemento de um ângulo é igual ao triplo do seu complemento. Qual é o ângulo?
>
> **Equação:** 180 − x = 3 · (90 − x).
>
> **Contas:** 180 − x = 270 − 3x, logo 2x = 90 e x = 45.
>
> **Conferência:** suplemento 135°, complemento 45°, e 135 = 3 · 45. **Resposta:** 45°.

### Paralelas cortadas por uma transversal

Uma transversal que corta duas retas paralelas forma oito ângulos, quatro em cada cruzamento. Todos os agudos são iguais entre si, todos os obtusos também, e um agudo somado a um obtuso dá 180°. Se a transversal for perpendicular, os oito medem 90°.

O quadro mostra os nomes dos pares, um ângulo em cada cruzamento.

| Par | Posição | Relação |
| --- | --- | --- |
| Correspondentes | mesmo lado, mesma posição | iguais |
| Alternos internos | lados opostos, entre as paralelas | iguais |
| Alternos externos | lados opostos, fora das paralelas | iguais |
| Colaterais internos | mesmo lado, entre as paralelas | somam 180° |
| Colaterais externos | mesmo lado, fora das paralelas | somam 180° |

> [!resolvido] Alternos internos e colaterais
> **Enunciado:** em duas paralelas cortadas por transversal, dois ângulos colaterais internos medem (3x + 10)° e (2x + 20)°. Quanto medem?
>
> **Equação:** colaterais somam 180°: 5x + 30 = 180, logo x = 30.
>
> **Resposta:** 100° e 80°. Se fossem alternos internos, a equação seria 3x + 10 = 2x + 20, com resultado diferente (x = 10).

Quando há uma "linha quebrada" entre as paralelas, trace pelo vértice uma terceira paralela. O ângulo do bico fica dividido em duas partes, cada uma alterna interna de um ângulo conhecido. Se a quebrada faz 35° com a reta de cima e 50° com a de baixo, o ângulo do bico é 85°.

> [!pegadinha] Sem paralelismo não há igualdade
> Correspondentes e alternos só são iguais quando as duas retas são paralelas. Opostos pelo vértice são iguais em qualquer situação.

## Ângulo entre os ponteiros do relógio

O mostrador tem 360° e 12 horas, logo cada hora vale 30°. O ponteiro dos minutos anda 6° por minuto. O das horas anda 30° por hora, ou **0,5° por minuto**. Contados a partir do 12, às H horas e M minutos:

    posição das horas = 30·H + 0,5·M
    posição dos minutos = 6·M

O ângulo é o valor absoluto da diferença, |30H − 5,5M|, com H de 0 a 11. Se passar de 180°, o menor ângulo é 360° menos esse valor.

> [!resolvido] Ponteiros às 8h20
> **Horas:** 30 · 8 + 0,5 · 20 = 250°. **Minutos:** 6 · 20 = 120°.
>
> **Diferença:** 250 − 120 = 130°. Como é menor que 180°, o menor ângulo é 130° (o maior é 230°).

> [!bizu] Metade dos minutos
> O ponteiro das horas nunca fica parado. Some a ele metade dos minutos, em graus: às 3h40, está em 90 + 20 = 110°.

## Mapa da seção

O quadro reúne o que decidir em cada tipo de pergunta.

| Pergunta | Regra |
| --- | --- |
| Retas sem ponto comum | paralelas (mesmo plano) ou reversas |
| Determinar um plano | três pontos não colineares |
| Graus e radianos | 180° = π rad |
| Minutos e segundos | base 60 |
| Soma de pares | 90°, 180° ou 360° |
| Transversal em paralelas | iguais ou suplementares |
| Relógio | diferença entre 30H + 0,5M e 6M |

### Para fixar

- Por três pontos não colineares passa um único plano.
- Retas reversas não têm ponto comum nem estão contidas num mesmo plano.
- Para ser perpendicular a um plano, basta a reta ser perpendicular a duas concorrentes dele.
- Meia-volta mede 180° ou π rad, e 1 rad vale cerca de 57,3°.
- Um grau tem 60 minutos e um minuto tem 60 segundos.
- Opostos pelo vértice são sempre iguais.
- Com paralelas, alternos e correspondentes são iguais, e colaterais somam 180°.
- O ponteiro das horas anda 0,5° por minuto.
