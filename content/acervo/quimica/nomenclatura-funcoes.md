---
id: "quimica/nomenclatura-funcoes"
titulo: "Nomenclatura das funções orgânicas e funções mistas"
objetivo: "Nomear compostos oxigenados, nitrogenados e halogenados, inclusive com várias funções, pelas regras da IUPAC."
materias: ["quimica"]
base: [{"aula": "quimica/a18", "paginas": "14-32"}]
edital: ["geral:3.2a"]
prerequisitos: ["quimica/nomenclatura-hidrocarbonetos", "quimica/funcoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["IUPAC, Recommendations 2013 (Blue Book), capítulo P-4, ordem de preferência das classes e numeração — https://iupac.qmul.ac.uk/BlueBook/P4.html — consultado em 2026-11-25", "IUPAC, Recommendations 2013 (Blue Book), capítulo P-2, nomes retidos — https://iupac.qmul.ac.uk/BlueBook/P2.html — consultado em 2026-11-25"]
notas: "A ordem de prioridade segue o capítulo P-4 consultado; nomes usuais são conhecimento de referência não reconferido um a um. Erros da fonte: ordem de prioridade sem nitrila, anidrido e haleto de acila; íon acetato escrito H3COOH-; atalho baseado em número de oxigênios que não funciona para amidas e nitrilas. SMILES e fórmulas conferidos com RDKit."
---

Um mesmo esqueleto de carbonos recebe terminações diferentes conforme o grupo funcional. Dominar sufixos, localizadores e a ordem de prioridade permite nomear desde o álcool de limpeza até um fármaco com várias funções. Nas provas, pede-se o nome a partir do desenho, a estrutura a partir do nome e a função principal de compostos mistos.

> [!objetivos]
> - Aplicar o sufixo correto a cada função orgânica.
> - Numerar a cadeia dando preferência ao grupo funcional.
> - Nomear éteres, ésteres, sais, aminas e amidas substituídas.
> - Escolher a função principal e os prefixos em funções mistas.

## O método geral

O nome sistemático combina **ramos + prefixo + infixo + sufixo**, como nos hidrocarbonetos. A diferença está no **sufixo**, que agora indica a função, e na **escolha da cadeia e da numeração**:

1. Identifique o grupo funcional principal.
2. Escolha a cadeia que o contém, com o maior número possível de insaturações e a mais longa.
3. Numere do lado que dê o **menor número ao grupo funcional**; depois às insaturações; por último aos ramos.
4. Escreva ramos em ordem alfabética, a cadeia com o infixo e o sufixo.

A prioridade é, portanto, **grupo funcional > ligação múltipla > ramo**.

Para memorizar a ordem, use a sigla **FIR**: Função, Insaturação, Ramo.

Grupos que só podem ficar na ponta (carboxila e aldeído) dispensam número: o carbono deles é sempre o 1. Nos demais, indica-se a posição antes do sufixo, como em *pentan-2-ona*.

### Sufixos das funções

A tabela relaciona cada função ao nome. Os exemplos usam cadeias pequenas.

| Função | Modelo de nome | Exemplo |
| --- | --- | --- |
| Álcool, enol | prefixo + infixo + ol | butan-2-ol |
| Aldeído | prefixo + infixo + al | propanal |
| Cetona | prefixo + infixo + ona | butan-2-ona |
| Ácido | ácido + ... + oico | ácido butanoico |
| Nitrila | hidrocarboneto + nitrila | etanonitrila |
| Amina | ... + amina | etanamina |
| Amida | ... + amida | propanamida |

Num álcool com duas duplas, como CH₃−CH(OH)−CH₂−CH₂−CH=CH−CH₂−CH=CH₂, são nove carbonos (non). O OH tem prioridade e fica em 2, e as duplas passam a 5 e 8: **nona-5,8-dien-2-ol**.

### Ramos, anéis e insaturações com função

Os ramos continuam com os nomes de sempre (metil, etil, isopropil, fenil) e entram em ordem alfabética antes do nome da cadeia. Em compostos com insaturação e função, o **infixo** fica entre o prefixo e o sufixo, cada um com sua posição: em *but-3-en-2-ol*, o OH está em 2 e a dupla começa em 3. A numeração obedeceu ao álcool, ainda que a dupla ficasse com um número maior.

Quando o anel carrega a função, a numeração começa no carbono do grupo funcional: *ciclo-hexanol*, *ciclo-hexanona* e *2-metilciclo-hexanol*. Quando os carbonos da função pertencem a uma cadeia ligada ao anel, o anel vira ramo (fenil, por exemplo, em *2-feniletanol*). Em anéis com carboxila diretamente ligada, usam-se nomes próprios, como **ácido benzoico** e **ácido ciclo-hexanocarboxílico**, e o carbono da carboxila não entra na contagem do anel. O mesmo vale para o **benzaldeído**, em que o CHO está preso ao anel.

> [!resolvido] Cetona insaturada e ramificada
> **Enunciado:** nomeie CH₂=CH−CO−CH(CH₃)−CH₃.
>
> **Raciocínio:** a cadeia principal precisa conter a carbonila e a dupla: tem cinco carbonos (CH₂, CH, CO, CH, CH₃), com o outro metila como ramo. A carbonila é o carbono 3 nos dois sentidos; passa-se à dupla, que começa em 1 pela esquerda. O metila fica em 4.
>
> **Resposta:** 4-metilpent-1-en-3-ona.

> [!resolvido] Aldeído ramificado e insaturado
> **Enunciado:** nomeie CH₃−CH=C(CH₃)−CHO.
>
> **Raciocínio:** o carbono do CHO é o 1. A cadeia tem quatro carbonos, a dupla começa em 2 e o metila está em 2.
>
> **Resposta:** 2-metilbut-2-enal.

## Funções oxigenadas

### Álcoois, enóis e fenóis

O álcool recebe **ol** com a posição: *propan-1-ol*, *propan-2-ol*. Vários grupos usam **diol** e **triol**, mantendo o "o" do hidrocarboneto: *propano-1,2,3-triol*, conhecido como glicerol. O enol segue a mesma regra, com a dupla indicada: *prop-1-en-2-ol*. O nome usual de álcool usa "álcool" + radical + "ico", como **álcool etílico** e **álcool isopropílico**.

Fenóis têm o anel como base: *fenol*, *2-metilfenol* (o-cresol) e *benzeno-1,4-diol* (hidroquinona). Quando o OH não é a função principal, aparece como prefixo **hidroxi**.

### Aldeídos e cetonas

O aldeído termina em **al** e dispensa o número: *butanal*. A cetona termina em **ona** e, a partir de cinco carbonos, a posição é necessária: *pentan-2-ona* e *pentan-3-ona* são compostos diferentes. Diol de carbonila: *pentano-2,4-diona*. Nomes usuais: **formaldeído** (metanal), **acetaldeído** (etanal), **benzaldeído**, **acetona** (propanona). Cetonas também podem ser chamadas pelos dois grupos e a palavra cetona, como metiletilcetona.

> [!pegadinha] Carbonila no meio
> Aldeído nunca tem o grupo no meio; cetona nunca na ponta. Um nome como "propan-1-ona" é falso: a carbonila na ponta seria propanal.

### Ácidos carboxílicos

Usa-se **ácido** antes e **oico** depois: *ácido etanoico*. Dois grupos COOH formam um **diácido**: *ácido pentanodioico*. Os usuais aparecem muito: **fórmico** (metanoico), **acético** (etanoico), **propiônico**, **butírico**, **benzoico** e **oxálico** (etanodioico).

> [!resolvido] Ácido ramificado
> **Enunciado:** nomeie (CH₃)₂CH−CH₂−CH₂−COOH.
>
> **Raciocínio:** o carbono da carboxila é o 1. A cadeia principal tem cinco carbonos; o metil fica no carbono 4.
>
> **Resposta:** ácido 4-metilpentanoico.

### Éteres

Na forma oficial, o grupo **menor** vira prefixo com **óxi** e o maior dá o nome do hidrocarboneto: *metoxietano*, *etoxietano*, *etoxipropano*. Se o grupo maior for ramificado, os ramos vêm na cadeia: *1-etoxi-2-metilpropano*. Na forma usual, citam-se os dois grupos em ordem alfabética e "éter": éter etil-isobutílico, também escrito etil-isobutil-éter. O **éter dietílico** é o etoxietano.

### Nomes usuais que caem em enunciados

Os nomes usuais vêm, em muitos casos, da origem natural do composto. A tabela reúne os mais frequentes.

| Nome usual | Nome sistemático | Onde aparece |
| --- | --- | --- |
| álcool metílico | metanol | solvente, combustível |
| álcool etílico | etanol | bebidas, desinfetante |
| formol | solução de metanal | conservação de peças |
| acetona | propanona | solvente de esmalte |
| ácido fórmico | ácido metanoico | veneno de formiga |
| ácido acético | ácido etanoico | vinagre |
| ácido láctico | ácido 2-hidroxipropanoico | leite fermentado, músculo |
| éter etílico | etoxietano | solvente |
| glicerina | propano-1,2,3-triol | cosméticos |

Os ácidos de cadeia longa, de origem em gorduras, são chamados **graxos**, como o ácido palmítico (hexadecanoico) e o esteárico (octadecanoico). Os sais deles com sódio são sabões.

Nos nomes usuais de ácidos e derivados, as posições podem ser indicadas por letras gregas: o carbono vizinho à carboxila é o **alfa**, o seguinte, **beta**. O ácido 2-aminoetanoico é a glicina, o aminoácido mais simples, e todos os aminoácidos que formam proteínas são α-aminoácidos, com o grupo amino no carbono vizinho à carboxila (na prolina, esse nitrogênio é uma amina secundária, NH, presa num anel).

## Aromáticos com funções

Quando o anel benzênico carrega o grupo principal, ele dá o nome base: **fenol**, **benzaldeído**, **ácido benzoico**, **benzenamina** (anilina). Os demais grupos são numerados a partir do carbono do grupo principal, ou indicados por orto, meta e para. Alguns exemplos mostram a lógica.

| Estrutura | Nome |
| --- | --- |
| anel com COOH e OH em orto | ácido 2-hidroxibenzoico (salicílico) |
| anel com OH e CH₃ em para | 4-metilfenol (p-cresol) |
| anel com CHO, OH e OCH₃ | 4-hidroxi-3-metoxibenzaldeído (vanilina) |
| anel com NH₂ e Cl em meta | 3-cloroanilina |

O ácido acetilsalicílico, o analgésico conhecido, é o **ácido 2-(acetiloxi)benzoico**: o OH do ácido salicílico foi transformado em um éster do ácido acético. O paracetamol é a **N-(4-hidroxifenil)etanamida**: a amida é principal, e o anel com OH, ligado ao nitrogênio, entra como substituinte.

```molecula Três aromáticos com funções
[{"smiles": "O=C(O)c1ccccc1O", "rotulo": "ácido salicílico"}, {"smiles": "CC(=O)Oc1ccccc1C(=O)O", "rotulo": "ácido acetilsalicílico"}, {"smiles": "CC(=O)Nc1ccc(O)cc1", "rotulo": "paracetamol"}]
```

## Fórmulas gerais por função

Para cadeias abertas e saturadas, cada função tem uma fórmula geral que ajuda a conferir nomes e a achar isômeros. A tabela reúne as mais usadas.

| Fórmula geral | Funções | Exemplo |
| --- | --- | --- |
| CₙH₂ₙ₊₂O | álcool e éter | etanol e metoximetano (C₂H₆O) |
| CₙH₂ₙO | aldeído e cetona | propanal e propanona (C₃H₆O) |
| CₙH₂ₙO₂ | ácido e éster | ácido propanoico e etanoato de metila (C₃H₆O₂) |
| CₙH₂ₙ₊₃N | aminas | propan-1-amina e trimetilamina (C₃H₉N) |
| CₙH₂ₙ₊₁NO | amidas | propanamida (C₃H₇NO) |

Cada insaturação ou anel a mais retira dois hidrogênios dessas fórmulas. Um ciclo-hexanol, por exemplo, é C₆H₁₂O, e não C₆H₁₄O, porque o anel tira dois H.

Um composto aberto e saturado de fórmula C₄H₈O₂, por exemplo, obedece a CₙH₂ₙO₂ com n = 4: pode ser um ácido, como o ácido butanoico, ou um éster, como o etanoato de etila.

## Isonitrilas

A **isonitrila**, R−N≡C, recebe o nome pelo radical seguido de **isocianeto** ou **carbilamina**: o isocianeto de metila é CH₃−N≡C. O carbono, aqui, não pertence à cadeia principal, pois está depois do nitrogênio. Compare com a nitrila CH₃−C≡N, a etanonitrila, em que o carbono do grupo faz parte da cadeia. Isonitrilas costumam ter cheiro muito desagradável e são menos comuns em enunciados que as nitrilas, mas a troca de posição entre C e N aparece como alternativa falsa: confira sempre qual átomo está ligado ao grupo carbônico. Pela fórmula molecular, o par nitrila e isonitrila de mesmo número de carbonos é isômero.

## Derivados de ácidos

### Sais e ésteres

No sal, troca-se **oico** por **oato** e nomeia-se o cátion: *etanoato de sódio* (acetato de sódio) e *benzoato de amônio*.

No éster, o nome tem duas partes. A cadeia que contém o **C=O** recebe **oato**; a cadeia ligada ao **oxigênio** recebe **ila**. Assim, CH₃COOCH₂CH₂CH₃ é o **etanoato de propila**. A parte do ácido vem primeiro, qualquer que seja o tamanho. Outros exemplos: *metanoato de isopropila*, *etanoato de fenila* e *2,3-dimetilbutanoato de metila*.

Quem define a terminação "oato" é o lado com a carbonila: no propanoato de metila o ácido tem três carbonos; no metanoato de propila, um.

> [!resolvido] Do nome para a estrutura de um éster
> **Enunciado:** escreva o butanoato de etila.
>
> **Raciocínio:** "butanoato" é o lado do ácido, com quatro carbonos contando a carbonila. "Etila" é o grupo de dois carbonos ligado ao oxigênio.
>
> **Resposta:** CH₃CH₂CH₂COOCH₂CH₃ (C₆H₁₂O₂).

### Anidridos e haletos de acila

O **anidrido** usa a palavra "anidrido" + nome do ácido: *anidrido etanoico* (anidrido acético). O **haleto de acila** usa "cloreto" (ou brometo) + nome do grupo com **oíla**: *cloreto de etanoíla*.

## Funções nitrogenadas e halogenadas

### Aminas

Na amina primária, o nome é o do hidrocarboneto com a posição e **amina**: *propan-2-amina*. Na usual, os grupos e "amina": *isopropilamina*. Nas secundárias e terciárias, a **cadeia maior** dá o nome base; os demais grupos entram como ramos presos ao nitrogênio, indicados por **N-**:

| Estrutura | Nome sistemático | Nome usual |
| --- | --- | --- |
| CH₃NHCH₂CH₃ | N-metiletanamina | etilmetilamina |
| (CH₃)₃N | N,N-dimetilmetanamina | trimetilamina |
| C₆H₅NH₂ | benzenamina | anilina |

Em *N-etil-N-metilbut-2-en-1-amina*, a cadeia principal tem quatro carbonos com a dupla em 2 e o nitrogênio em 1; os grupos etil e metil estão no N. A **anilina** é nome retido para a fenilamina.

### Amidas

O sufixo é **amida**, e a cadeia principal é sempre a que contém o **C=O**, mesmo que menor que um grupo preso ao N. Substituintes no nitrogênio ganham **N-**: *N-etil-2-metilpropanamida* e *N-etil-N-metilbutanamida*. Em *3-metilbut-2-enamida*, a cadeia tem quatro carbonos, a dupla começa em 2 e o metil está em 3.

### Nitrilas, nitrocompostos e haletos

A nitrila recebe o sufixo **nitrila** no nome do hidrocarboneto, contando o carbono do grupo: CH₃CH₂CN é a **propanonitrila**; o nome usual cita o radical e a palavra cianeto, **cianeto de etila** (um carbono a menos no radical).

**Nitro** e **halogênios** são sempre prefixos: *1-nitrobutano*, *triclorometano* (clorofórmio), *1,3-difluorbenzeno* (m-difluorbenzeno) e *2-metil-1,3,5-trinitrobenzeno*, o TNT.

As estruturas a seguir mostram quatro nomes montados.

```molecula Exemplos de nomes sistemáticos
[{"smiles": "CCCOC(C)=O", "rotulo": "etanoato de propila"}, {"smiles": "CCOCC(C)C", "rotulo": "1-etoxi-2-metilpropano"}, {"smiles": "CCNC(=O)C(C)C", "rotulo": "N-etil-2-metilpropanamida"}, {"smiles": "CC(C)N", "rotulo": "propan-2-amina"}]
```

### Conferindo o nome de um composto nitrogenado

Aminas e amidas costumam confundir porque o nitrogênio permite várias ramificações. Para não errar, siga três perguntas. O N está ligado a uma carbonila? Se sim, é amida, e a cadeia com o C=O dá o nome base. Se não, é amina, e a cadeia mais longa ligada ao N dá o nome base. Há grupos no N além da cadeia principal? Todos recebem o prefixo **N-**, e os iguais viram N,N-di.

> [!resolvido] Amina terciária
> **Enunciado:** nomeie (CH₃CH₂)₂N−CH₂CH₂CH₃.
>
> **Raciocínio:** não há carbonila, logo amina. A cadeia mais longa no N é a de três carbonos (propan-1-amina). Os dois etilas são ramos no nitrogênio.
>
> **Resposta:** N,N-dietilpropan-1-amina.

> [!resolvido] Amida com anel no nitrogênio
> **Enunciado:** nomeie CH₃CO−NH−C₆H₅.
>
> **Raciocínio:** a cadeia com carbonila tem dois carbonos (etanamida). A fenila está no N.
>
> **Resposta:** N-feniletanamida (acetanilida).

## Funções mistas

Quando há duas ou mais funções, **só uma** é a principal e define o sufixo. As outras viram **prefixos**. Para escolher a principal, segue-se a ordem da IUPAC, da maior para a menor prioridade.

```mermaid Ordem de prioridade das funções
flowchart LR
  A[Ácido] --> B[Anidrido e éster] --> C[Haleto de acila e amida]
  C --> D[Nitrila] --> E[Aldeído e cetona]
  E --> F[Álcool e fenol] --> G[Amina]
```

Nessa ordem, o anidrido vem antes do éster, o haleto de acila antes da amida e o aldeído antes da cetona. Éteres, halogênios e nitro nunca são sufixo: aparecem só como prefixos.

Os prefixos mais usados estão na tabela.

| Grupo como ramo | Prefixo |
| --- | --- |
| COOH | carboxi |
| CN | ciano |
| CHO fora da cadeia | formil |
| C=O de cetona ou CHO na cadeia | oxo |
| OH | hidroxi |
| NH₂ | amino |
| O−R | alcoxi (metoxi, etoxi) |
| F, Cl, Br, I | flúor, cloro, bromo, iodo |
| NO₂ | nitro |

### Passo a passo

1. Liste as funções e escolha a principal.
2. Escolha a cadeia que contém a principal.
3. Numere de modo a dar o menor número à principal.
4. Nomeie as subordinadas como prefixos, em ordem alfabética com os ramos.
5. Feche com o sufixo.

> [!resolvido] Álcool e amina
> **Enunciado:** nomeie CH₃−CH(OH)−CH₂−CH₂−CH₂−NH₂.
>
> **Raciocínio:** álcool tem prioridade sobre amina, que vira "amino". Numerando para o OH receber o menor número, ele fica em 2 e o NH₂ em 5.
>
> **Resposta:** 5-aminopentan-2-ol.

> [!resolvido] Amida e cetona
> **Enunciado:** nomeie CH₃−CO−CH₂−CH₂−CO−NH−CH₃.
>
> **Raciocínio:** a amida é principal; o carbono dela é o 1. A cetona fica no carbono 4 e recebe "oxo". O metil está no nitrogênio.
>
> **Resposta:** N-metil-4-oxopentanamida.

> [!resolvido] Três funções
> **Enunciado:** nomeie CH₃−CO−CHCl−CH₂−NH₂.
>
> **Raciocínio:** a cetona é a principal. A cadeia tem quatro carbonos; numerando do lado da carbonila, ela fica em 2, o cloro em 3 e o NH₂ em 4. Ordem alfabética: amino, cloro.
>
> **Resposta:** 4-amino-3-clorobutan-2-ona.

```molecula Três compostos de função mista
[{"smiles": "CC(O)CCCN", "rotulo": "5-aminopentan-2-ol"}, {"smiles": "CNC(=O)CCC(C)=O", "rotulo": "N-metil-4-oxopentanamida"}, {"smiles": "CC(=O)C(Cl)CN", "rotulo": "4-amino-3-clorobutan-2-ona"}]
```

Outros exemplos úteis: **ácido 3-hidroxibutanoico**, em que o ácido manda e o OH é prefixo; **ácido 2-metil-3-nitropentanoico**, com o nitro como prefixo; e **ácido 3-metoxibutanoico**, com o éter como prefixo.

Cuidado com o aldeído subordinado: se o carbono dele pertence à cadeia principal, o prefixo é **oxo**; se o grupo CHO é um ramo, usa-se **formil**.

### Armadilhas de prioridade

Quando um álcool e uma cetona convivem, a cetona manda, e o OH vira hidroxi: CH₃−CO−CH₂−CH₂−OH é a **4-hidroxibutan-2-ona**. Entre ácido e álcool, manda o ácido: CH₃−CH(OH)−COOH é o **ácido 2-hidroxipropanoico**. Entre ácido e aldeído, o aldeído vira oxo: HOOC−CH₂−CH₂−CHO é o **ácido 4-oxobutanoico**. Note que a numeração começa sempre pela carboxila, mesmo que o outro grupo fique com número alto.

Um erro comum é usar dois sufixos no mesmo nome, como "propan-2-ol-1-oico": só a função principal vai no fim. Outro erro é contar os carbonos de um grupo CN como ramo e esquecê-lo na cadeia principal quando a nitrila é a principal.

> [!resolvido] Nitrila com álcool
> **Enunciado:** nomeie HO−CH₂−CH₂−CH₂−C≡N.
>
> **Raciocínio:** a nitrila tem prioridade, e o carbono do CN é o 1. A cadeia tem quatro carbonos; o OH fica no carbono 4.
>
> **Resposta:** 4-hidroxibutanonitrila.

## Do nome à estrutura

Para desenhar, comece pelo **sufixo**, que indica a função principal, depois a cadeia (prefixo), as insaturações (infixo) e, por fim, os ramos.

> [!resolvido] Diácido ramificado
> **Enunciado:** escreva o ácido 3-metil-hexanodioico.
>
> **Raciocínio:** cadeia de seis carbonos com COOH nas duas pontas e metil no carbono 3.
>
> **Resposta:** HOOC−CH₂−CH(CH₃)−CH₂−CH₂−COOH (C₇H₁₂O₄).

Confira a fórmula molecular: um erro de um carbono muda o prefixo e quase sempre aparece como alternativa falsa.

### Como testar uma alternativa

Diante de um nome proposto, faça quatro verificações, nesta ordem. Primeiro, o sufixo corresponde à função de maior prioridade do desenho? Segundo, a cadeia principal inclui o grupo dessa função e, quando houver, as ligações múltiplas? Terceiro, o grupo principal recebeu o menor número possível? Quarto, os ramos estão em ordem alfabética, com um localizador para cada um? Basta uma resposta negativa para descartar a alternativa. Só depois confira a fórmula molecular, comparando o total de carbonos e de hidrogênios do nome com o do desenho. Esse roteiro vale para todas as funções e evita decidir apenas pela semelhança entre os nomes apresentados.

Um exemplo: o nome "2-metilbutan-3-ol" falha na terceira verificação, porque, numerando do outro lado, o OH fica em 2 e o metil em 3. O correto é **3-metilbutan-2-ol**. Já "ácido 4-pentanoico" não faz sentido, pois a carboxila é sempre o carbono 1 e dispensa número.

### Treino rápido

A tabela a seguir reúne nomes e estruturas para revisão.

| Nome | Estrutura condensada |
| --- | --- |
| butanoato de potássio | CH₃CH₂CH₂COO⁻K⁺ |
| 2-metilbutanonitrila | CH₃CH₂CH(CH₃)CN |
| 3,4-dicloropent-1-eno | CH₂=CHCH(Cl)CH(Cl)CH₃ |
| 2-fenilpropanal | CH₃CH(C₆H₅)CHO |
| hepta-3,5-dien-2-ol | CH₃CH(OH)CH=CHCH=CHCH₃ |

## Mapa da seção

A tabela resume o essencial.

| Situação | Regra |
| --- | --- |
| Numeração | Função, depois insaturação, depois ramo |
| Éter | Menor grupo com óxi |
| Éster | Lado do C=O com oato, o outro com ila |
| Amina e amida substituídas | N- para grupos no nitrogênio |
| Funções mistas | Uma principal no sufixo, demais como prefixos |

### Para fixar

- O grupo funcional tem preferência na numeração sobre ligações múltiplas e ramos.
- Aldeídos e ácidos ficam na ponta e dispensam número.
- No éster, "oato" é o lado da carbonila e "ila" o grupo ligado ao oxigênio.
- Nas aminas e amidas, grupos no nitrogênio recebem o localizador N.
- Ácido tem prioridade sobre éster, amida, aldeído, cetona, álcool e amina, nessa ordem geral.
- Halogênios, nitro e éteres são sempre prefixos.
- Cetona como ramo é oxo; OH como ramo é hidroxi; NH₂ como ramo é amino.
