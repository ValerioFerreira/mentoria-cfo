---
id: "quimica/nomenclatura-hidrocarbonetos"
titulo: "Nomenclatura dos hidrocarbonetos"
objetivo: "Nomear e desenhar alcanos, alcenos, alcinos, dienos, cíclicos e aromáticos pelas regras usuais da IUPAC."
materias: ["quimica"]
base: [{"aula": "quimica/a17", "paginas": "12-34"}]
edital: ["geral:3.2a"]
prerequisitos: ["quimica/hidrocarbonetos-classificacao"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["IUPAC, Recommendations 2013 (Blue Book), capítulo P-2, nomes retidos e grupos — https://iupac.qmul.ac.uk/BlueBook/P2.html — consultado em 2026-11-25", "IUPAC, Recommendations 2013 (Blue Book), capítulo P-4, escolha da cadeia principal e numeração — https://iupac.qmul.ac.uk/BlueBook/P4.html — consultado em 2026-11-25"]
notas: "A seção ensina a convenção escolar (cadeia principal com o maior número de insaturações), usada nas provas, e avisa que as recomendações IUPAC 2013 dão prioridade ao comprimento. A preferência do anel sobre a cadeia nas recomendações atuais não foi reconferida em texto. Erros da fonte: radicais o-, m- e p-toluil (toluoíla é grupo acila; o arila do tolueno é tolila); regra apresentada como nova para 1,1-dimetil é a dos menores localizadores. SMILES e fórmulas conferidos com RDKit. Aviso de cobertura 0,58: os termos ausentes são nomes de exemplos e questões do material-base (buzina, toluil) e palavras de ligação; os assuntos estão cobertos."
---

Saber o nome de um composto orgânico é saber montá-lo. As regras da **IUPAC** (União Internacional de Química Pura e Aplicada) fazem com que um nome corresponda a uma única estrutura e permitem desenhar a molécula a partir dele. Nas provas, aparecem as duas direções: dar o nome de uma estrutura e escolher a estrutura de um nome.

> [!objetivos]
> - Montar nomes com prefixo, infixo e sufixo.
> - Nomear os grupos substituintes mais comuns.
> - Escolher a cadeia principal e numerá-la corretamente.
> - Nomear compostos cíclicos e aromáticos.
> - Desenhar a estrutura a partir do nome.

## Como o nome é construído

O nome de um hidrocarboneto reúne os **substituintes** (ramos), um **prefixo** que conta os carbonos da cadeia principal, um **infixo** que indica o tipo de ligação e o **sufixo** da função. Nos hidrocarbonetos, o sufixo é **o**.

### Prefixos e infixos

A tabela traz os prefixos mais usados.

| Carbonos | Prefixo | Carbonos | Prefixo |
| --- | --- | --- | --- |
| 1 | met | 7 | hept |
| 2 | et | 8 | oct |
| 3 | prop | 9 | non |
| 4 | but | 10 | dec |
| 5 | pent | 11 | undec |
| 6 | hex | 12 | dodec |

Os quatro primeiros são nomes históricos; a partir de cinco, vêm de números gregos e latinos. Para vinte carbonos, usa-se **icos** (icosano).

O infixo informa as ligações entre carbonos.

| Ligações | Infixo | Exemplo |
| --- | --- | --- |
| Só simples | an | propano |
| Uma dupla | en | propeno |
| Duas duplas | adien | buta-1,3-dieno |
| Uma tripla | in | propino |
| Dupla e tripla | en e in | pent-1-en-4-ino |

Quando há duas ou mais duplas, o prefixo ganha a vogal **a** antes do multiplicativo, como em *buta-1,3-dieno* e *hexa-2,4-dieno*.

A ordem de montagem é ramos, cadeia, ligação e função: "2-metil" + "but" + "an" + "o" forma o 2-metilbutano.

### Posição e escrita

Os números indicam em que carbono está cada ramo ou ligação múltipla. Separam-se **números entre si por vírgulas** e **números de letras por hífens**. Na grafia em uso no Brasil, escreve-se *2-metil-hexano*, com hífen antes do h. Existem duas formas de posicionar o número: *pent-2-eno* (recomendação atual) e *2-penteno* (forma antiga, ainda em muitas provas). As duas indicam a mesma molécula.

## Nomenclatura usual e fórmulas gerais

Ao lado do nome oficial da IUPAC, muitos compostos mantêm um **nome usual**, anterior às regras e ainda usado em rótulos, na indústria e em enunciados. Alguns são aceitos pela própria IUPAC, outros não. A tabela reúne os que mais aparecem.

| Nome usual | Nome sistemático | Fórmula |
| --- | --- | --- |
| etileno | eteno | C₂H₄ |
| propileno | propeno | C₃H₆ |
| acetileno | etino | C₂H₂ |
| isobutano | 2-metilpropano | C₄H₁₀ |
| isopreno | 2-metilbuta-1,3-dieno | C₅H₈ |
| isoctano | 2,2,4-trimetilpentano | C₈H₁₈ |
| tolueno | metilbenzeno | C₇H₈ |

Antes do nome, o prefixo **n-** (normal) indica cadeia sem ramos, como em n-butano e n-pentano.

As **fórmulas gerais** ajudam a testar um nome. Alcanos seguem CₙH₂ₙ₊₂; alcenos e ciclanos, CₙH₂ₙ; alcinos, dienos e ciclenos, CₙH₂ₙ₋₂; benzeno e alquilbenzenos, CₙH₂ₙ₋₆. Se o nome *hex-2-ino* levar a uma fórmula diferente de C₆H₁₀, há erro no desenho.

> [!resolvido] Do nome à fórmula pela fórmula geral
> **Enunciado:** dê a fórmula molecular do 3-etil-2-metilpent-2-eno.
>
> **Raciocínio:** a cadeia principal tem 5 carbonos, mais 1 do metil e 2 do etil: n = 8. Há uma dupla e nenhum anel, logo CₙH₂ₙ.
>
> **Resposta:** C₈H₁₆.

## Grupos substituintes

Um **substituinte** é um grupo ligado à cadeia principal, também chamado **ramificação** ou, na linguagem escolar, **radical**. Em sentido estrito, radical é uma espécie com elétron desemparelhado. Ela aparece quando uma ligação C−C se rompe de forma igualitária (**homólise**) e cada carbono fica com um elétron. No propano, a quebra de uma ligação C−C pode gerar um radical etil e um radical metil, espécies muito reativas. Para dar nome a ramos, a ideia útil é a de que o carbono ficou com uma ligação livre, pronta para unir-se à cadeia. Os derivados de alcanos, chamados **alquila**, são nomeados trocando a terminação **ano** por **il**: metano dá **metil**, etano dá **etil**. Formam-se quando um átomo de carbono perde um hidrogênio e fica com uma ligação disponível.

A tabela apresenta os grupos mais cobrados.

| Grupo | Estrutura | Nome |
| --- | --- | --- |
| 1 C | −CH₃ | metil |
| 2 C | −CH₂CH₃ | etil |
| 3 C | −CH₂CH₂CH₃ | propil |
| 3 C | −CH(CH₃)₂ | isopropil (propan-2-il) |
| 4 C | −CH₂CH₂CH₂CH₃ | butil |
| 4 C | −CH(CH₃)CH₂CH₃ | sec-butil (butan-2-il) |
| 4 C | −CH₂CH(CH₃)₂ | isobutil |
| 4 C | −C(CH₃)₃ | terc-butil |

O prefixo **iso** indica uma extremidade com dois metilas ligados ao mesmo carbono. **Sec** indica que a ligação sai de um carbono secundário, e **terc**, de um carbono terciário. Nas recomendações de 2013, **terc-butil** continua aceito, enquanto isopropil, sec-butil e isobutil perderam preferência para nomes sistemáticos. Provas continuam usando os nomes tradicionais, e é preciso reconhecê-los.

Outros grupos aparecem em enunciados. O **pentil** tem cinco carbonos em linha (−CH₂CH₂CH₂CH₂CH₃). O **isopentil**, ou isoamil, é −CH₂CH₂CH(CH₃)₂. O **terc-pentil** é −C(CH₃)₂CH₂CH₃, ligado por carbono terciário. O **neopentil**, −CH₂C(CH₃)₃, tem um carbono quaternário ao lado do ponto de ligação. Seguindo a mesma lógica, o isoexil é −CH₂CH₂CH₂CH(CH₃)₂.

Quando um ramo não tem nome tradicional, ele é nomeado como uma pequena cadeia: numera-se a partir do carbono preso à cadeia principal, e o conjunto fica entre parênteses. O isopropil, por exemplo, também se chama (1-metiletil), e o sec-butil, (1-metilpropil).

Há ainda grupos insaturados e aromáticos: **etenil** ou vinil (CH₂=CH−), **prop-2-en-1-il** ou alil (CH₂=CH−CH₂−), **fenil** (C₆H₅−, direto no anel) e **benzil** (C₆H₅−CH₂−). Do tolueno, quando a ligação sai do anel, vem o grupo **tolil** (orto, meta ou para).

> [!pegadinha] Fenil não é benzil
> No **fenil** o ponto de ligação é um carbono do anel. No **benzil** é o carbono CH₂ fora do anel.

## Alcanos ramificados

O roteiro tem quatro passos:

1. Escolha a **cadeia principal**: a mais longa. Se houver cadeias de mesmo tamanho, a que tiver **mais ramos**.
2. Numere a partir da extremidade que dê os **menores números** aos ramos, comparando as sequências no primeiro ponto de diferença.
3. Havendo empate, dê o menor número ao ramo que vem **primeiro na ordem alfabética**.
4. Escreva os ramos em ordem alfabética, com seus números, e termine com o nome da cadeia principal.

Os multiplicativos **di, tri e tetra** não contam na ordem alfabética: *etil* vem antes de *dimetil*. Os prefixos **sec** e **terc** também são ignorados, mas **iso** conta. Cada ramo repetido tem seu número, mesmo que se repita o mesmo carbono: *2,2-dimetil*.

> [!resolvido] Qual cadeia é a principal
> **Enunciado:** nomeie CH₃−CH(CH₃)−CH(CH₂CH₃)−CH₂−CH₂−CH₃.
>
> **Raciocínio:** há duas cadeias de seis carbonos. Uma passa pelo lado do metil e tem dois ramos (metil e etil). A outra passa pelo etil e tem um só ramo (isopropil). Fica a de dois ramos. Numerando do lado esquerdo, os ramos ficam em 2 e 3; do outro lado, em 4 e 5.
>
> **Resposta:** 3-etil-2-metil-hexano (C₉H₂₀).

> [!resolvido] Menores números e ordem alfabética
> **Enunciado:** nomeie CH₃CH₂−CH(CH₃)−CH₂−CH(CH₂CH₃)−CH₂CH₂CH₃.
>
> **Raciocínio:** a cadeia mais longa tem oito carbonos (octano). Da esquerda, os ramos ficam em 3 (metil) e 5 (etil). Da direita, em 4 (etil) e 6 (metil). A sequência 3,5 é menor que 4,6. Na escrita, etil vem antes de metil.
>
> **Resposta:** 5-etil-3-metiloctano.

Quando os dois sentidos produzem o mesmo conjunto de números, decide o alfabeto. Em CH₃CH₂CH(CH₂CH₃)CH₂CH(CH₃)CH₂CH₃, tanto um lado quanto o outro dão 3 e 5; o etil leva o 3, e o nome é **3-etil-5-metil-heptano**.

As estruturas a seguir mostram dois alcanos com ramificações.

```molecula Dois alcanos ramificados
[{"smiles": "CC(C)C(CC)CCC", "rotulo": "3-etil-2-metil-hexano"}, {"smiles": "CCC(C)CC(CC)CCC", "rotulo": "5-etil-3-metiloctano"}]
```

Para escolher o sentido, compare número a número: 2,2,4 vence 2,4,4 no segundo algarismo. A soma dos números não é critério.

### Mais um exemplo comentado

O **isoctano**, nome comercial usado na escala de octanagem, é na verdade o **2,2,4-trimetilpentano**. A cadeia mais longa tem cinco carbonos, e há três metilas. Da extremidade com os dois metilas no mesmo carbono, os números são 2, 2 e 4; do outro lado, seriam 2, 4 e 4. Vale o primeiro conjunto.

> [!resolvido] Um alcano com ramos iguais e diferentes
> **Enunciado:** nomeie CH₃−CH(CH₃)−CH(CH₃)−CH₂−CH(CH₂CH₃)−CH₂CH₃.
>
> **Raciocínio:** a cadeia mais longa tem sete carbonos. Da esquerda, os ramos ficam em 2, 3 (metilas) e 5 (etil): conjunto 2,3,5. Da direita, ficam em 3, 5 e 6, maior. Na escrita, etil vem antes de dimetil.
>
> **Resposta:** 5-etil-2,3-dimetil-heptano (C₁₁H₂₄).

## Alcenos, alcinos e dienos

### Cadeia principal e numeração

Na convenção usada na maioria das provas e livros do ensino médio, a cadeia principal contém o **maior número de ligações duplas e triplas** e, entre as empatadas, é a mais longa. Numera-se de modo que as insaturações recebam os **menores números**, o que prevalece sobre os ramos. Havendo empate entre uma dupla e uma tripla, a **dupla** recebe o menor número. O localizador é o do primeiro carbono da ligação múltipla.

As recomendações IUPAC de 2013 inverteram a primeira etapa: entre as cadeias abertas, o **comprimento** vem antes da insaturação. Em CH₂=C(C₂H₅)−CH₂CH₂CH₃, a convenção escolar dá **2-etilpent-1-eno**; pela regra nova, a cadeia de seis carbonos leva a *3-metilideno-hexano*. Use a convenção escolar quando a prova não indicar outra.

### Exemplos

Os casos abaixo cobrem as situações mais comuns.

| Estrutura | Nome | Por quê |
| --- | --- | --- |
| CH₃−CH=CH−CH₂CH₃ | pent-2-eno | Dupla no menor número |
| CH₃−CH=CH−CH(CH₃)₂ | 4-metilpent-2-eno | Dupla vence o ramo |
| CH≡C−CH(CH₃)−CH₃ | 3-metilbut-1-ino | Tripla no carbono 1 |
| CH₂=C(CH₃)−CH=CH₂ | 2-metilbuta-1,3-dieno | Duas duplas na cadeia |
| CH≡C−CH₂−CH=CH−CH₃ | hex-4-en-1-ino | 1,4 é o menor conjunto |
| CH₂=CH−CH₂−C≡CH | pent-1-en-4-ino | Empate: dupla recebe 1 |

> [!resolvido] Nomeando um alqueno ramificado
> **Enunciado:** nomeie CH₃−CH₂−C(CH₃)=CH−CH(CH₃)−CH₃.
>
> **Raciocínio:** a cadeia com a dupla mais longa tem seis carbonos (hex). Numerando da esquerda, a dupla começa em C3. Numerando da direita, começa também em C3, empate; passa-se aos ramos. Da esquerda, os metilas ficam em 3 e 5; da direita, em 2 e 4. A sequência 2,4 é menor.
>
> **Resposta:** 2,4-dimetil-hex-3-eno.

Quando a molécula tem só um carbono possível para a ligação múltipla, o número pode ser omitido: *eteno*, *propeno* e *propino*. Em *but-1-eno* e *but-2-eno*, o número é obrigatório, porque são compostos diferentes.

### Prioridade em moléculas com várias ligações

Em polienos e compostos com dupla e tripla, o nome indica **todas** as posições. O infixo vem sempre na ordem **en** e depois **in**, qualquer que seja a posição: *hex-1-en-5-ino* tem a dupla em C1 e a tripla em C5. Para a numeração, compare primeiro o conjunto completo de números das insaturações; o tipo de ligação só desempata.

Em um dieno ramificado, os ramos entram na frente do nome. A molécula CH₂=C(CH₃)−CH₂−CH=C(CH₃)₂ tem a cadeia de seis carbonos com as duas duplas. Numerando da esquerda, as duplas começam em 1 e 4; da direita, em 2 e 5. Fica o conjunto 1,4, e os metilas em 2 e 5: **2,5-dimetil-hexa-1,4-dieno**.

> [!resolvido] Alquino com ramo
> **Enunciado:** nomeie CH₃−C≡C−CH(C₂H₅)−CH₃.
>
> **Raciocínio:** a cadeia principal precisa conter a tripla e ser a mais longa: passa pelo etil e tem seis carbonos (CH₃, C, C, CH, CH₂, CH₃). Numerando do lado da tripla, ela começa em C2, e o carbono ramificado é o C4, com um metil.
>
> **Resposta:** 4-metil-hex-2-ino (C₇H₁₂).

## Hidrocarbonetos cíclicos

Acrescenta-se o prefixo **ciclo** ao nome do hidrocarboneto de mesmo número de carbonos: ciclopropano, ciclopenteno, ciclo-hexano. Nas recomendações atuais, o anel costuma ser a estrutura principal e as cadeias ligadas a ele são ramos.

Regras de numeração:

- Com **um só ramo**, não se numera: metilciclopentano.
- Com **dois ou mais**, escolhem-se o ponto de partida e o sentido que dão o **menor conjunto** de números aos ramos; só havendo empate, o primeiro ramo na ordem alfabética recebe o número 1.
- Havendo **ligação dupla** no anel, seus carbonos são 1 e 2, e o sentido escolhido dá o menor número ao ramo.

A figura mostra três ciclos.

```molecula Compostos cíclicos e seus nomes
[{"smiles": "CC1CCCC1", "rotulo": "metilciclopentano"}, {"smiles": "CCC1CCCC(C)C1", "rotulo": "1-etil-3-metilciclo-hexano"}, {"smiles": "CC1C=CCCC1", "rotulo": "3-metilciclo-hexeno"}]
```

> [!resolvido] Anel com três ramos
> **Enunciado:** um ciclopentano tem dois metilas no mesmo carbono e um etil no carbono vizinho. Dê o nome.
>
> **Raciocínio:** os números devem formar o menor conjunto. Começando pelo carbono dos dois metilas, o etil fica em 2: conjunto 1,1,2. Começando pelo etil, o conjunto seria 1,2,2, maior. Na escrita, etil precede dimetil porque "di" não conta.
>
> **Resposta:** 2-etil-1,1-dimetilciclopentano.

Com insaturação no anel, o mesmo raciocínio das cadeias abertas se aplica. No **ciclobuteno**, a dupla ocupa 1 e 2; um metil no carbono vizinho recebe o número 3, de modo que o nome é 3-metilciclobuteno, e não 4-metilciclobuteno. Num anel com dupla e tripla, numera-se a partir da ligação de menor localizador: o cicloalqueno-ino começa pela dupla e segue em direção à tripla quando isso produz o menor conjunto. Anéis com ramos grandes ou várias cadeias podem receber o anel como substituinte: o **ciclobutil** é o grupo derivado do ciclobutano.

> [!resolvido] Anel com dois ramos diferentes
> **Enunciado:** nomeie um ciclobutano com um etil e um propil em carbonos vizinhos.
>
> **Raciocínio:** os conjuntos possíveis são 1,2 nos dois sentidos. O alfabeto decide: etil (e) antes de propil (p) recebe o número 1.
>
> **Resposta:** 1-etil-2-propilciclobutano.

> [!pegadinha] Ordem de escrita e de numeração
> A ordem alfabética decide a **escrita**. A numeração obedece primeiro ao **menor conjunto** de números; o alfabeto só desempata.

## Hidrocarbonetos aromáticos

O **benzeno** é a base. Um único substituinte dispensa número: metilbenzeno (tolueno), etilbenzeno, isopropilbenzeno (cumeno) e etenilbenzeno (estireno).

### Dois ou mais substituintes

Com dois substituintes, usam-se números ou os prefixos:

| Posições | Prefixo | Exemplo com dois metilas |
| --- | --- | --- |
| 1,2 | orto (o-) | o-xileno |
| 1,3 | meta (m-) | m-xileno |
| 1,4 | para (p-) | p-xileno |

Os xilenos são os dimetilbenzenos. Com três ou mais grupos, só valem números, no menor conjunto: 1,2,4-trimetilbenzeno. Com grupos diferentes, escreve-se em ordem alfabética: **1-etil-4-metilbenzeno** (ou p-etiltolueno).

```molecula Os três xilenos
[{"smiles": "Cc1ccccc1C", "rotulo": "o-xileno"}, {"smiles": "Cc1cccc(C)c1", "rotulo": "m-xileno"}, {"smiles": "Cc1ccc(C)cc1", "rotulo": "p-xileno"}]
```

Para memorizar: **orto** são vizinhos, **meta** têm um carbono entre eles e **para** ficam opostos no anel.

### Anéis condensados e anel como ramo

O **naftaleno** (C₁₀H₈), o **antraceno** e o **fenantreno** (C₁₄H₁₀) têm nomes próprios. No naftaleno, as posições 1, 4, 5 e 8 chamam-se alfa e as 2, 3, 6 e 7, beta. O 2-metilnaftaleno, por exemplo, é o beta-metilnaftaleno.

Quando a cadeia aberta é grande ou concentra insaturações, o anel vira ramo: **fenil**. Em CH₃−CH=C(C₆H₅)−CH₃, a cadeia de quatro carbonos com a dupla é a principal: **2-fenilbut-2-eno**. Dois anéis ligados por um carbono formam o **difenilmetano**.

> [!resolvido] Ramos de um anel benzênico
> **Enunciado:** um anel benzênico tem metilas nos carbonos vizinhos A e B e um etil no carbono vizinho de B (três posições consecutivas). Como numerar?
>
> **Raciocínio:** as posições são consecutivas, logo o conjunto é 1,2,3. Para o ponto de partida há dois sentidos: o etil em 1 ou em 3. O alfabeto decide: etil recebe o 1.
>
> **Resposta:** 1-etil-2,3-dimetilbenzeno.

### Anel benzênico com cadeia insaturada

O nome acompanha o que for mais simples. O estireno, C₆H₅−CH=CH₂, é o etenilbenzeno. Já em C₆H₅−CH₂−CH=CH₂, o nome costuma ser **3-fenilprop-1-eno** (alilbenzeno). Dois anéis ligados diretamente formam o **bifenilo**, C₁₂H₁₀, e dois anéis ligados a um CH₂ formam o difenilmetano, C₁₃H₁₂. Três anéis em um mesmo carbono formam o trifenilmetano.

## Do nome à estrutura

Para desenhar, leia o nome **de trás para a frente**:

1. Escreva a cadeia principal com o número de carbonos do prefixo.
2. Numere-a.
3. Coloque as ligações múltiplas indicadas pelo infixo.
4. Prenda os ramos nos carbonos informados.
5. Complete com hidrogênios para cada carbono ter quatro ligações.

> [!resolvido] Desenhando 4-etil-2,2-dimetil-heptano
> **Enunciado:** escreva a estrutura condensada e a fórmula molecular.
>
> **Raciocínio:** heptano dá sete carbonos. No C2 há dois metilas; no C4, um etil. Total de 7 + 2 + 2 = 11 carbonos. Como é um alcano, são 2·11 + 2 = 24 hidrogênios.
>
> **Resposta:** CH₃C(CH₃)₂CH₂CH(C₂H₅)CH₂CH₂CH₃, C₁₁H₂₄.

```molecula Estrutura do exemplo montada a partir do nome
{"smiles": "CC(C)(C)CC(CC)CCC", "rotulo": "4-etil-2,2-dimetil-heptano"}
```

### Treino de leitura

Cada nome abaixo corresponde a uma única molécula. Desenhe antes de olhar a fórmula condensada.

| Nome | Estrutura condensada |
| --- | --- |
| 3-etil-2,2-dimetil-hexano | CH₃C(CH₃)₂CH(C₂H₅)CH₂CH₂CH₃ |
| 2,3-dimetilpent-1-eno | CH₂=C(CH₃)CH(CH₃)CH₂CH₃ |
| 4,4-dimetilpent-1-ino | CH≡CCH₂C(CH₃)₃ |
| 3-isopropil-hex-1-ino | CH≡CCH(CH(CH₃)₂)CH₂CH₂CH₃ |
| 2,3,3-trimetilpenta-1,4-dieno | CH₂=C(CH₃)C(CH₃)₂CH=CH₂ |

### Erros que mais custam pontos

- Escolher a cadeia mais comprida do desenho e esquecer que há outra igualmente longa com mais ramos.
- Numerar da esquerda por hábito, sem comparar os dois sentidos.
- Contar o metil de um grupo etil como ramo separado.
- Escrever "2-metil-3-etil" na ordem numérica, quando a ordem é a alfabética.
- Em compostos insaturados, numerar pelos ramos e esquecer que a ligação múltipla tem preferência.

Um bom controle final é conferir a fórmula: some os carbonos do nome e aplique a fórmula geral da família. Se houver erro, algum ramo foi esquecido ou algum carbono ficou com cinco ligações.

### Como a prova costuma inverter o pedido

Muitos enunciados dão o desenho e pedem o nome; outros dão o nome e perguntam a fórmula, o número de carbonos de cada tipo ou a família. Em qualquer caso, desenhe a cadeia principal primeiro, numere-a e só então acrescente os ramos. Se a alternativa trouxer um nome que não obedeceu aos menores números, como "4-metilpentano" no lugar de 2-metilpentano, ela está errada mesmo que o desenho pareça coerente. Nomes como "2-etilpropano" também são falsos, porque a cadeia principal verdadeira tem quatro carbonos: o composto é o 2-metilbutano.

## Mapa da seção

A tabela resume a sequência de decisões.

| Etapa | Alcanos | Insaturados | Cíclicos e aromáticos |
| --- | --- | --- | --- |
| Cadeia principal | Mais longa, mais ramos | Mais insaturações (convenção escolar) | O anel |
| Numeração | Menor conjunto para ramos | Menor para insaturações; dupla desempata | Menor conjunto |
| Escrita | Ramos em ordem alfabética | Infixo com posição | orto, meta e para |

### Para fixar

- O prefixo conta carbonos, o infixo informa a ligação e o sufixo "o" indica hidrocarboneto.
- Multiplicativos e os prefixos sec e terc não contam na ordem alfabética; iso conta.
- Escolhe-se o conjunto de números menor no primeiro ponto de diferença.
- Na convenção escolar, a cadeia principal inclui as ligações duplas e triplas, mesmo que não seja a mais longa.
- Se dupla e tripla empatam na numeração, a dupla recebe o menor número.
- Em anel com dupla, os carbonos da dupla são 1 e 2.
- Orto é 1,2; meta é 1,3; para é 1,4.
