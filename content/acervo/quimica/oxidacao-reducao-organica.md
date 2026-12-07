---
id: "quimica/oxidacao-reducao-organica"
titulo: "Oxidação e redução de compostos orgânicos"
objetivo: "Prever os produtos da oxidação e da redução de alcenos, alcinos, álcoois, compostos carbonílicos e derivados."
materias: ["quimica"]
base: [{"aula": "quimica/a22", "paginas": "56-71"}]
edital: ["geral:3.5a", "geral:5a"]
prerequisitos: ["quimica/classificacao-reacoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-20"
fontes: ["W. Reusch, Virtual Textbook of Organic Chemistry (Michigan State University), Other Electrophilic Reagents and Dienes (alkenes) — https://organicchemistrydata.org/reusch/virtualtext/alkene-reactivity-2/ — consultado em 2026-11-25", "W. Reusch, Virtual Textbook of Organic Chemistry, Reversible and Irreversible Addition Reactions (carbonyls) — https://organicchemistrydata.org/reusch/virtualtext/carbonyl-reactivity-1/ — consultado em 2026-11-25", "W. Reusch, Virtual Textbook of Organic Chemistry, Selective Oxidation Reactions (resumo da busca) — https://organicchemistrydata.org/reusch/virtualtext/selective-oxidation-reactions/ — consultado em 2026-11-25"]
notas: "Tamanho próximo do piso da faixa: o material-base repete a mesma escada de oxidação e traz imagens e questões comentadas. A combustão aqui é breve, pois o aspecto de fogo e combustão (edital 5a) tem seção própria."
---

Oxidar um composto orgânico é, quase sempre, colocar oxigênio ou tirar hidrogênio de um carbono. Reduzir é o contrário. Essas reações explicam o vinagre que surge do vinho, o teste do bafômetro, a identificação de aldeídos no laboratório e a própria queima dos combustíveis. As provas pedem o produto conforme o oxidante e o meio. Quem entende a escada de oxidação do carbono consegue deduzir a resposta.

> [!objetivos]
> - Reconhecer oxidação e redução pelo NOX e pelo ganho ou perda de O e H.
> - Prever os produtos da oxidação branda, da ozonólise e da oxidação enérgica.
> - Diferenciar a oxidação de álcoois primários, secundários e terciários.
> - Distinguir aldeídos de cetonas com reativos leves.
> - Escolher o redutor adequado para cada função.

## Como reconhecer

O NOX de um carbono se calcula somando uma contribuição por ligação: −1 para cada ligação com H, +1 para cada ligação com um átomo mais eletronegativo (O, N, halogênio) e zero para ligações com carbono. Ligações duplas e triplas contam duas e três vezes.

Na prática, dois atalhos resolvem:

- **oxidação**: entra oxigênio ou sai hidrogênio; o NOX do carbono aumenta;
- **redução**: entra hidrogênio ou sai oxigênio; o NOX do carbono diminui.

A espécie que se oxida é o **agente redutor**. A que se reduz é o **agente oxidante**. Nas equações, [O] é o oxigênio nascente fornecido pelo oxidante, e [H] o hidrogênio fornecido pelo redutor.

O que decide o nome da reação é o **substrato**: se o composto orgânico principal se oxida, fala-se em reação de oxidação, ainda que o oxidante se reduza ao mesmo tempo. Uma não existe sem a outra. Para comparar, basta olhar o mesmo carbono antes e depois e verificar se houve entrada ou saída de oxigênio ou hidrogênio.

A escada de oxidação do carbono vai de −4, no metano, a +4, no gás carbônico. Quanto mais forte o oxidante e mais severo o meio, mais alto o degrau alcançado.

> [!resolvido] Calcular o NOX antes e depois
> Enunciado: qual é a variação do NOX do carbono quando o etanol vira ácido etanoico?
> Passo 1: no etanol, o carbono do CH₂OH tem 2 H (−2) e 1 O (+1). NOX = −1.
> Passo 2: no ácido, o carbono da carboxila tem C=O (+2) e C–OH (+1). NOX = +3.
> Passo 3: variação = +3 − (−1) = +4. Cada molécula perde 4 elétrons.
> Resposta: oxidação, com aumento de 4 unidades.

A sequência a seguir resume o caminho de um carbono primário.

```mermaid Escada de oxidação de um carbono primário
flowchart LR
  A[Alcano] -->|oxida| B[Álcool primário]
  B -->|oxida| C[Aldeído]
  C -->|oxida| D[Ácido carboxílico]
  D -->|oxida| E[Gás carbônico]
  E -.->|redução| A
```

Há também a escada com nitrogênio: uma nitrila reduzida vira imina, e esta, amina primária.

### Os oxidantes

Três reagentes aparecem em quase todas as questões. A tabela mostra o que muda com o meio.

| Oxidante | Meio | Força | Efeito sobre a dupla |
| --- | --- | --- | --- |
| KMnO₄ diluído, frio | neutro ou básico | branda | rompe só a ligação π |
| O₃ e depois água com Zn | neutro | intermediária | rompe a dupla inteira |
| KMnO₄ ou K₂Cr₂O₇, quente | ácido (H₂SO₄) | enérgica | rompe tudo e forma ácidos |

O permanganato, em meio neutro, libera oxigênio nascente e vira MnO₂, um sólido castanho:

    2 KMnO₄ + H₂O → 2 MnO₂ + 2 KOH + 3 [O]

Em meio ácido, o manganês cai até Mn²⁺, quase incolor:

    2 KMnO₄ + 3 H₂SO₄ → K₂SO₄ + 2 MnSO₄ + 3 H₂O + 5 [O]

O dicromato, também em meio ácido, vai a Cr³⁺, verde:

    K₂Cr₂O₇ + 4 H₂SO₄ → K₂SO₄ + Cr₂(SO₄)₃ + 4 H₂O + 3 [O]

Observe a diferença de força. O meio neutro limita o permanganato a um estado intermediário, o MnO₂. O meio ácido permite que ele receba mais elétrons, e por isso o poder oxidante cresce. A temperatura alta fornece energia para romper ligações σ entre carbonos, o que o reagente frio não faz.

## Oxidação de alcenos e alcinos

### Oxidação branda

O permanganato frio, em meio neutro ou levemente básico, é o **reagente de Baeyer**. Ele rompe apenas a ligação π do alceno e coloca um OH em cada carbono. O produto é um **diol vicinal** (glicol). As duas hidroxilas entram do mesmo lado.

    3 CH₂=CH₂ + 2 KMnO₄ + 4 H₂O → 3 HOCH₂CH₂OH + 2 MnO₂ + 2 KOH

A cor violeta do permanganato desaparece e surge o precipitado castanho. Esse é o **teste de Baeyer** para alcenos. Alcanos não reagem, porque só têm ligações simples.

Em alcinos, duas ligações π são atacadas e surgem carbonilas. O intermediário com quatro grupos OH perde água e dá o composto final. Um carbono sem H vira cetona; um carbono com H vira aldeído.

O etano-1,2-diol, obtido do eteno, é o etilenoglicol. Ele aparece em anticongelantes e na fabricação de poliésteres.

### Ozonólise

O **ozônio** (O₃) quebra a dupla ligação por completo, e cada carbono passa a ter uma ligação dupla com um oxigênio. O tratamento seguinte com água e **zinco** evita que o H₂O₂ formado oxide os aldeídos.

    CH₃–CH=C(CH₃)₂ + O₃ → CH₃CHO + CH₃COCH₃   (Zn, H₂O)

A regra é simples:

- carbono da dupla com um H vira **aldeído**;
- carbono com dois H (=CH₂) vira **metanal**;
- carbono sem H vira **cetona**.

Sem o zinco, o tratamento é oxidante: os aldeídos viram ácidos carboxílicos. A ozonólise de alcinos é mais difícil e dá ácidos carboxílicos.

Na montagem da resposta, imagine a dupla cortada ao meio e um oxigênio colocado em cada ponta cortada. Os dois pedaços ficam com os mesmos grupos que tinham antes. Se a dupla estiver dentro de um anel, o corte não separa a molécula: ela se abre e forma um composto com duas carbonilas. O ciclo-hexeno, por exemplo, dá o hexanodial. Com muito ozônio, até o anel benzênico é rompido, o que outros oxidantes não conseguem facilmente. Cada benzeno dá três moléculas de etanodial (glioxal).

> [!resolvido] Descobrir o alceno a partir da ozonólise
> Enunciado: um alceno X, após ozonólise com Zn e água, produz etanal e propanona. Qual é X?
> Passo 1: retire os oxigênios dos dois produtos.
> Passo 2: una os dois carbonos que tinham C=O com uma dupla.
> Passo 3: de CH₃CHO sai CH₃CH=, e de CH₃COCH₃ sai =C(CH₃)₂.
> Resposta: 2-metilbut-2-eno.

### Oxidação enérgica

O KMnO₄ ou o K₂Cr₂O₇ em meio ácido concentrado e a quente quebram a dupla ou tripla por completo e levam o carbono ao nível mais alto possível.

| Carbono da ligação múltipla | Produto da oxidação enérgica |
| --- | --- |
| com nenhum H (alceno) | cetona |
| com um H (alceno) | ácido carboxílico |
| com dois H (=CH₂) | CO₂ e H₂O |
| de alcino interno | ácido carboxílico |
| de alcino terminal (≡CH) | CO₂ e H₂O |

    CH₃–CH=CH₂ + 5 [O] → CH₃COOH + CO₂ + H₂O

> [!bizu] Contar os hidrogênios
> Zero H dá cetona. Um H dá ácido (aldeído, se for ozonólise com zinco). Dois H dão gás carbônico (metanal, na ozonólise).

### Anéis e cadeias laterais

Cicloalcanos também podem ser abertos. Anéis de três e quatro carbonos, tensionados, abrem com mais facilidade em reações de adição (com H₂, Br₂ ou HBr), mas resistem a oxidantes brandos como o KMnO₄ diluído; a abertura por oxidação exige condições enérgicas. O cicloexano, com ácido nítrico concentrado a quente, abre e forma o **ácido hexanodioico** (ácido adípico), matéria-prima do náilon. O resultado é um diácido, com um grupo COOH em cada ponta.

A cadeia lateral de um anel aromático também é oxidada pelo permanganato a quente, se o carbono ligado ao anel tiver pelo menos um H. O produto é o ácido benzoico, qualquer que seja o tamanho da cadeia. O terc-butilbenzeno, sem esse H, resiste.

    C₆H₅–CH₃ + 3 [O] → C₆H₅–COOH + H₂O

## Oxidação de álcoois, aldeídos, cetonas e ácidos

### Álcoois

A oxidação do álcool retira o H do grupo OH e um H do carbono que carrega o OH. Por isso, a possibilidade depende de quantos H esse carbono tem.

| Álcool | Oxidação leve | Oxidação enérgica |
| --- | --- | --- |
| Metanol | metanal | ácido metanoico e CO₂ |
| Primário | aldeído | ácido carboxílico |
| Secundário | cetona | cetona |
| Terciário | não reage | não reage |

Para parar no aldeído, usa-se um oxidante brando, sem água, como o clorocromato de piridínio (PCC), ou retira-se o aldeído por destilação à medida que se forma. Com KMnO₄ ou dicromato em meio ácido, o aldeído segue até o ácido. Reagentes de crómio como o de Jones fazem essa passagem.

    CH₃CH₂OH + 2 [O] → CH₃COOH + H₂O

> [!pegadinha] Álcool terciário
> O carbono com OH de um álcool terciário não tem H. Ele não se oxida nas condições comuns, sem quebrar a cadeia. Questões gostam de afirmar que ele dá aldeído ou ácido.

No tipo químico, o etanol do ar expirado reduz o dicromato, alaranjado, a Cr³⁺, verde. Quanto mais verde, mais álcool. Um aluno em plantão que visse a cor mudar saberia que houve oxidação do etanol.

> [!resolvido] Oxidação do pentan-2-ol
> Enunciado: qual produto se forma na oxidação do pentan-2-ol com K₂Cr₂O₇ em H₂SO₄?
> Passo 1: o carbono 2 tem OH, um H e duas cadeias. O álcool é secundário.
> Passo 2: álcool secundário oxida a cetona.
> Passo 3: o carbono 2 ganha a carbonila.
> Resposta: pentan-2-ona.

A reação do etanol com dicromato em ácido sulfúrico, escrita por inteiro, é:

    3 C₂H₅OH + 2 K₂Cr₂O₇ + 8 H₂SO₄ → 3 CH₃COOH + 2 Cr₂(SO₄)₃ + 2 K₂SO₄ + 11 H₂O

Cada etanol perde quatro elétrons, e cada dicromato recebe seis. Os coeficientes 3 e 2 igualam a troca em 12 elétrons. No vinho aberto, a oxidação do etanol a ácido etanoico é feita por bactérias com o oxigênio do ar: é o caminho do vinagre.

### Aldeídos e cetonas

O aldeído tem um H no carbono da carbonila e se oxida facilmente a ácido, até com oxigênio do ar. A cetona não tem esse H e resiste aos oxidantes fracos. Essa diferença permite distinguir as duas funções.

| Teste | Reagente ativo | Sinal positivo com aldeído |
| --- | --- | --- |
| Tollens | Ag(NH₃)₂⁺ em meio básico | espelho de prata |
| Fehling | Cu²⁺ complexado com tartarato, básico | precipitado vermelho de Cu₂O |
| Benedict | Cu²⁺ complexado com citrato, básico | precipitado vermelho de Cu₂O |

    R–CHO + 2 Cu²⁺ + 5 OH⁻ → R–COO⁻ + Cu₂O + 3 H₂O

Os metais são mantidos em complexos para não precipitarem como hidróxidos. O aldeído é o agente redutor; o metal se reduz. Como exceção, certas cetonas com OH no carbono vizinho, como a frutose em meio básico, também dão positivo.

Nos testes de Tollens e Fehling, o metal (Ag⁺ ou Cu²⁺) é o oxidante e se reduz. O aldeído é oxidado a carboxilato.

Em condições enérgicas, a cetona também se oxida, mas só com a **ruptura de uma ligação C–C** ao lado da carbonila. O resultado são ácidos carboxílicos de cadeia menor. Como a quebra pode ocorrer de um lado ou do outro, a cetona assimétrica dá mistura de ácidos.

> [!resolvido] Produtos da oxidação enérgica de uma cetona
> Enunciado: que ácidos podem vir da pentan-2-ona, CH₃–CO–CH₂CH₂CH₃, em oxidação enérgica?
> Passo 1: a ligação C–C pode romper à esquerda ou à direita da carbonila.
> Passo 2: rompendo à direita, saem ácido etanoico (2 C) e ácido propanoico (3 C).
> Passo 3: rompendo à esquerda, saem CO₂ (do carbono sozinho, via ácido metanoico) e ácido butanoico (4 C).
> Resposta: mistura de ácidos, com os dois caminhos.

### Ácidos carboxílicos

O carbono da carboxila já está num nível alto (NOX +3). Os ácidos resistem à oxidação. Em condições muito fortes, como com H₂O₂ concentrado e ácido, formam **perácidos** (RCOOOH). O ácido metanoico é exceção, porque ainda tem H ligado ao carbono e se oxida a CO₂. A combustão, a seguir, oxida qualquer um deles.

### Combustão, a oxidação extrema

A combustão é uma oxidação rápida, com liberação de calor e luz. Precisa de **combustível**, **comburente** (em geral o O₂ do ar) e energia de ativação. O que se forma depende da oferta de oxigênio.

| Tipo | Oxigênio | Produtos com carbono |
| --- | --- | --- |
| Completa | suficiente | CO₂ |
| Incompleta | insuficiente | CO ou C (fuligem) |

Em ambas, o hidrogênio do composto forma água.

    CH₄ + 2 O₂ → CO₂ + 2 H₂O

    2 CH₄ + 3 O₂ → 2 CO + 4 H₂O

    CH₄ + O₂ → C + 2 H₂O

Outros elementos também se oxidam: o enxofre forma SO₂, e o nitrogênio pode sair como N₂ ou óxidos como NO e NO₂. Um halogênio costuma terminar como haleto de hidrogênio. O monóxido de carbono é muito tóxico, porque se liga à hemoglobina no lugar do oxigênio.

> [!resolvido] Equilibrar a combustão do etanol
> Enunciado: escreva a combustão completa do etanol, C₂H₆O.
> Passo 1: 2 carbonos geram 2 CO₂.
> Passo 2: 6 hidrogênios geram 3 H₂O.
> Passo 3: oxigênios nos produtos: 4 + 3 = 7. O etanol traz 1; faltam 6, ou seja, 3 O₂.
> Resposta: C₂H₆O + 3 O₂ → 2 CO₂ + 3 H₂O.

## Reações de redução

Na redução, um agente redutor fornece hidrogênio ou hidreto. O carbono ganha H ou perde O. O caminho refaz, no sentido inverso, a escada de oxidação.

| Reagente | O que reduz | Produto principal |
| --- | --- | --- |
| H₂ com Ni, Pt ou Pd | dupla C=C, aldeído, cetona, nitrila | alcano, álcool, amina |
| NaBH₄ | aldeído e cetona | álcool primário ou secundário |
| LiAlH₄ | aldeído, cetona, ácido, éster | álcool |
| LiAlH₄ | amida e nitrila | amina |
| DIBAL-H a frio | éster | aldeído |
| Fe ou Sn com HCl | nitrocomposto aromático | amina aromática |
| HI concentrado a quente | álcool | alcano |

O **NaBH₄** é brando: pode ser usado em etanol e não ataca ácidos nem ésteres. O **LiAlH₄** é muito mais reativo. Reage violentamente com água e álcoois, liberando H₂, e por isso se usa em éter seco; a água é adicionada só no fim. O **DIBAL-H**, em baixa temperatura, consegue parar no aldeído ao reduzir um éster.

A redução de um composto nitrado ou de uma nitrila é a principal via de obtenção de aminas. A anilina, por exemplo, vem do nitrobenzeno reduzido por ferro ou estanho em ácido clorídrico, seguida de neutralização. Já as ligações duplas entre carbonos não são atacadas pelos hidretos comuns e precisam de H₂ com metal.

Aldeídos viram álcoois primários e cetonas, secundários:

    CH₃CHO + 2 [H] → CH₃CH₂OH

    CH₃COCH₃ + 2 [H] → CH₃CH(OH)CH₃

Ácidos passam por um aldeído intermediário e chegam ao álcool primário:

    CH₃COOH + 4 [H] → CH₃CH₂OH + H₂O

> [!pegadinha] NaBH₄ com ácido
> Na prova, o NaBH₄ reduz aldeído e cetona, e não ácido carboxílico nem éster. Se o enunciado pede a redução de um ácido, o redutor é o LiAlH₄.

> [!resolvido] Seletividade de redução
> Enunciado: um composto tem um grupo cetona e um grupo éster. O que o NaBH₄ faz?
> Passo 1: o NaBH₄ reduz cetona.
> Passo 2: o éster não reage.
> Passo 3: a cetona vira álcool secundário.
> Resposta: um hidroxiéster, com o éster preservado.

## Mapa da seção

A tabela reúne o ponto de partida, o reagente e o destino.

| Partida | Reagente | Destino |
| --- | --- | --- |
| Alceno | KMnO₄ frio | diol |
| Alceno | O₃, Zn | aldeído ou cetona |
| Alceno | KMnO₄ ácido a quente | cetona, ácido ou CO₂ |
| Álcool primário | PCC | aldeído |
| Álcool primário | KMnO₄ ou dicromato | ácido |
| Álcool secundário | oxidante | cetona |
| Aldeído | Tollens ou Fehling | carboxilato |
| Aldeído ou cetona | NaBH₄ | álcool |
| Ácido ou éster | LiAlH₄ | álcool |

### Para fixar
- Oxidar é ganhar O ou perder H no carbono; reduzir é o contrário.
- O reagente de Baeyer, KMnO₄ frio e diluído, transforma alceno em diol e fica castanho.
- A ozonólise com Zn quebra a dupla e dá aldeídos ou cetonas.
- Na oxidação enérgica, carbono com um H vira ácido, sem H vira cetona e CH₂ vira CO₂.
- Álcool primário dá aldeído e depois ácido; secundário dá cetona; terciário não oxida.
- Aldeídos dão positivo em Tollens e Fehling; cetonas, em regra, não.
- Combustão completa forma CO₂ e água; incompleta forma CO ou fuligem.
- NaBH₄ reduz aldeídos e cetonas; LiAlH₄ também reduz ácidos, ésteres, amidas e nitrilas.
