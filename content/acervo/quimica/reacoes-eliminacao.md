---
id: "quimica/reacoes-eliminacao"
titulo: "Reações de eliminação"
objetivo: "Prever os produtos das eliminações, aplicar a regra de Zaitsev e comparar os mecanismos E1 e E2."
materias: ["quimica"]
base: [{"aula": "quimica/a21", "paginas": "46-56"}]
edital: ["geral:3.5a"]
prerequisitos: ["quimica/classificacao-reacoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-20"
fontes: ["OpenStax Organic Chemistry, 6.1 Kinds of Organic Reactions — https://openstax.org/books/organic-chemistry/pages/6-1-kinds-of-organic-reactions — consultado em 2026-11-25", "OpenStax Organic Chemistry, 11.7 Elimination Reactions: Zaitsev's Rule — https://openstax.org/books/organic-chemistry/pages/11-7-elimination-reactions-zaitsevs-rule — consultado em 2026-11-25", "OpenStax Organic Chemistry, 17.6 Reactions of Alcohols — https://openstax.org/books/organic-chemistry/pages/17-6-reactions-of-alcohols — consultado em 2026-11-25"]
notas: ""
---

Numa reação de eliminação, o composto orgânico perde átomos e libera uma molécula pequena, como água, gás hidrogênio ou um haleto de hidrogênio. O caminho é o inverso da adição. O álcool vira alceno, o haleto vira alceno ou alcino e dois álcoois podem se unir num éter. As provas pedem o tipo de eliminação, o produto principal e, em nível mais alto, o mecanismo. A regra de Zaitsev resolve a maior parte desses itens.

> [!objetivos]
> - Reconhecer desidrogenação, desalogenação, desidro-halogenação e desidratação.
> - Prever o alceno principal com a regra de Zaitsev.
> - Separar a desidratação intramolecular da intermolecular.
> - Comparar os mecanismos E1 e E2.

## O que acontece numa eliminação

Os átomos que saem deixam dois carbonos com uma ligação a menos. Para voltar a ter quatro ligações, esses carbonos podem seguir dois caminhos:

- se forem **vizinhos**, formam uma ligação π, e a cadeia ganha uma dupla ou tripla;
- se forem **afastados**, ligam-se entre si e a cadeia aberta se fecha num anel.

    R–CH₂–CH₂–X → R–CH=CH₂ + HX

Quando o produto ganha uma dupla, chama-se o carbono ligado ao grupo que sai de **carbono alfa**. Os vizinhos são os **carbonos beta**, e os hidrogênios deles são os hidrogênios beta. Numa eliminação comum, saem o grupo do carbono alfa e um H de um carbono beta.

A tabela abaixo organiza as eliminações mais cobradas.

| Nome | O que sai | Condição típica | Produto |
| --- | --- | --- | --- |
| Desidrogenação | H₂ | calor e catalisador | alceno ou composto insaturado |
| Desalogenação | X₂ | zinco em álcool | alceno ou anel |
| Desidro-halogenação | HX | KOH em álcool, calor | alceno |
| Desidratação intramolecular | H₂O | H₂SO₄, calor forte | alceno |
| Desidratação intermolecular | H₂O entre duas moléculas | H₂SO₄, calor moderado | éter ou anidrido |

## Eliminação de hidrogênio e de halogênios

### Desidrogenação

A **desidrogenação** retira H₂. Exige calor alto e, em geral, um catalisador. Na indústria, o etilbenzeno perde hidrogênio e vira estireno, matéria-prima do poliestireno.

    C₆H₅–CH₂–CH₃ → C₆H₅–CH=CH₂ + H₂   (catalisador, calor)

O craqueamento de alcanos também produz alcenos e H₂. Numa molécula grande, há várias posições possíveis, e podem sair misturas de isômeros. O composto que aparece em maior quantidade é o produto majoritário; os demais são minoritários. Separar a mistura encarece o processo. A molécula pequena liberada, como H₂, H₂O ou HX, é o subproduto da reação.

Há um caso importante nos álcoois: ao passar vapor de álcool sobre cobre aquecido, o álcool perde H₂ e forma uma carbonila. O primário vira aldeído; o secundário vira cetona. É uma eliminação que também oxida o carbono.

    CH₃–CH₂–OH → CH₃–CHO + H₂   (Cu, calor)

### Desalogenação

A **desalogenação** retira dois átomos de halogênio. O reagente típico é o zinco metálico, que passa de NOX 0 para +2 e forma o sal ZnX₂. Como é consumido, o zinco é reagente e não catalisador.

    CH₃–CHBr–CH₂Br + Zn → CH₃–CH=CH₂ + ZnBr₂

Os halogênios em carbonos vizinhos dão uma dupla. Se estiverem em carbonos separados por um intermediário, o resultado é um anel.

    BrCH₂–CH₂–CH₂Br + Zn → ciclopropano + ZnBr₂

> [!pegadinha] Onde estavam os halogênios
> O di-haleto vicinal (halogênios em carbonos vizinhos) dá alceno. O di-haleto com halogênios em carbonos não vizinhos dá cicloalcano. Verifique a posição antes de responder.

## Desidro-halogenação

Com uma **base forte** em álcool, normalmente KOH ou um alcóxido como o etóxido de sódio, o haleto perde o halogênio e um H de um carbono beta. Formam-se o alceno, o sal e água.

    CH₃–CH₂Br + KOH → CH₂=CH₂ + KBr + H₂O   (álcool, calor)

O meio faz diferença. Em água, o OH⁻ tende a substituir o halogênio e formar álcool. Em álcool e sob aquecimento, a base tende a arrancar um H, e vence a eliminação.

> [!atencao] Água ou álcool
> KOH em solução **aquosa**: substituição, com formação de álcool. KOH em solução **alcoólica** a quente: eliminação, com formação de alceno.

### Regra de Zaitsev

Quando há dois carbonos beta diferentes, saem mais de um alceno. A **regra de Zaitsev** (ou Saytzeff) afirma que predomina o alceno **mais substituído**, isto é, com mais grupos ligados aos carbonos da dupla. Em termos práticos, o H sai do carbono beta que tem **menos hidrogênios**.

No 2-bromobutano com etóxido de sódio, a proporção é de cerca de 81% de but-2-eno e 19% de but-1-eno.

```molecula Substrato e produtos da eliminação do 2-bromobutano
[{"smiles": "CCC(Br)C", "rotulo": "2-bromobutano"}, {"smiles": "CC=CC", "rotulo": "but-2-eno (principal)"}, {"smiles": "CCC=C", "rotulo": "but-1-eno"}]
```

A explicação está na estabilidade: alcenos mais substituídos têm energia menor. O but-2-eno ainda aparece como mistura dos isômeros *cis* e *trans*, com predomínio do *trans*, mais estável.

Há uma exceção que cai em provas de nível alto. Com uma base **volumosa**, como o terc-butóxido de potássio, o H mais acessível, do carbono mais hidrogenado, é retirado primeiro. Predomina então o alceno menos substituído, chamado produto de Hofmann.

> [!bizu] Paralelo com Markovnikov
> Na adição, o H vai para o carbono mais hidrogenado. Na eliminação de Zaitsev, o H sai do carbono menos hidrogenado. Os ricos ficam mais ricos e os pobres, mais pobres.

> [!resolvido] Produto principal de uma desidro-halogenação
> Enunciado: qual é o alceno principal da eliminação do 2-bromo-2-metilbutano com KOH alcoólico?
> Passo 1: o carbono alfa é o 2. Os carbonos beta são as duas metilas (3 H cada) e o CH₂ do carbono 3.
> Passo 2: o CH₂ tem menos H que a metila.
> Passo 3: retira-se um H do carbono 3 e forma-se a dupla entre os carbonos 2 e 3.
> Resposta: 2-metilbut-2-eno (cerca de 70%); o 2-metilbut-1-eno aparece em menor quantidade.

## Desidratação de álcoois

A **desidratação** retira água, com ácido (H₂SO₄ ou H₃PO₄) e calor. É a reação inversa da hidratação de alcenos. A temperatura decide o tipo.

### Intramolecular

Uma única molécula perde o OH e um H do carbono vizinho. O produto é um **alceno**. Para o etanol com ácido sulfúrico, a condição de referência é cerca de 170 °C.

    CH₃–CH₂–OH → CH₂=CH₂ + H₂O   (H₂SO₄, 170 °C)

### Intermolecular

Duas moléculas se unem e liberam água. Uma entrega o OH e a outra, o H do grupo OH. O produto é um **éter**. Para o etanol, a condição de referência é cerca de 140 °C.

    2 CH₃CH₂OH → CH₃CH₂–O–CH₂CH₃ + H₂O   (H₂SO₄, 140 °C)

Ácidos carboxílicos fazem o mesmo, com agente desidratante como o P₄O₁₀, e formam **anidridos**.

    2 CH₃COOH → (CH₃CO)₂O + H₂O

> [!pegadinha] Mesma matéria, dois produtos
> Etanol com H₂SO₄ pode dar eteno ou éter dietílico. Quem decide é a temperatura: mais alta favorece o alceno, moderada favorece o éter.

### Facilidade e orientação

A facilidade de desidratar segue a ordem **terciário > secundário > primário**, porque depende da estabilidade do carbocátion. Em álcoois assimétricos, a regra de Zaitsev também vale. O butan-2-ol dá principalmente but-2-eno.

> [!resolvido] Dois passos: eliminação e adição
> Enunciado: o ciclo-hexanol é aquecido com H₂SO₄ concentrado e o produto X reage com Br₂. Qual é o produto final?
> Passo 1: o ácido a quente desidrata o álcool, e X é o ciclo-hexeno.
> Passo 2: o Br₂ se adiciona à dupla.
> Passo 3: os dois bromos ficam em carbonos vizinhos, em faces opostas.
> Resposta: 1,2-dibromocicloexano.

Também há eliminações múltiplas. Um di-haleto vicinal tratado com base forte pode perder dois HX e formar um alcino.

    CH₃–CHBr–CH₂Br + 2 KOH → CH₃–C≡CH + 2 KBr + 2 H₂O

## Mecanismos E1 e E2

O mecanismo descreve a ordem em que as ligações se rompem. Os dois mais cobrados são o E1 e o E2.

### Eliminação unimolecular

A **E1** ocorre em duas etapas. Primeiro, o grupo de saída deixa o carbono alfa e forma um carbocátion, passo lento. Depois, uma base fraca, como água ou álcool, retira um H beta e a dupla surge, passo rápido.

Como só o substrato participa da etapa lenta, a velocidade depende apenas da concentração dele. A estabilidade do carbocátion manda: substratos terciários, ou com carbocátion estabilizado por ressonância, favorecem E1. Carbocátions primários são instáveis demais.

### Eliminação bimolecular

A **E2** ocorre numa só etapa, **concertada**. A base arranca o H beta enquanto a dupla se forma e o grupo de saída parte com o par de elétrons. A velocidade depende do substrato **e** da base. Para isso, o H e o grupo de saída precisam estar em lados opostos, no mesmo plano: arranjo **antiperiplanar**. Bases fortes, como alcóxidos e OH⁻, favorecem E2.

| Característica | E1 | E2 |
| --- | --- | --- |
| Etapas | duas | uma |
| Intermediário | carbocátion | nenhum |
| Velocidade depende | do substrato | do substrato e da base |
| Base | fraca | forte |
| Substrato favorável | terciário | primário a terciário |
| Geometria | sem exigência | H e saída anti |

```mermaid Caminhos dos mecanismos de eliminação
flowchart TD
  A[Substrato com grupo de saída] --> B[E1: sai o grupo]
  B --> C[Carbocátion]
  C --> D[Base fraca retira H]
  A --> E[E2: base forte ataca o H]
  E --> F[Dupla surge e grupo sai]
  D --> G[Alceno]
  F --> G
```

### Eliminação ou substituição

As duas reações competem. Favorecem a eliminação: temperatura alta, base forte e volumosa e substrato muito ramificado. Um bom nucleófilo, pouco básico, em substrato pouco impedido, favorece a substituição.

## Mapa da seção

A tabela junta o que identificar numa questão.

| Pista na equação | Reação | Produto |
| --- | --- | --- |
| calor e catalisador, sai H₂ | desidrogenação | insaturado |
| Zn e di-haleto | desalogenação | alceno ou anel |
| KOH alcoólico e haleto | desidro-halogenação | alceno de Zaitsev |
| H₂SO₄ a 170 °C | desidratação intramolecular | alceno |
| H₂SO₄ a 140 °C | desidratação intermolecular | éter |
| carbocátion intermediário | E1 | alceno |
| base forte, uma etapa | E2 | alceno |

### Para fixar
- Eliminação retira átomos do substrato e cria uma ligação π ou fecha um anel.
- Zinco com di-haleto vicinal dá alceno; com halogênios afastados, dá cicloalcano.
- KOH alcoólico a quente favorece a eliminação; KOH aquoso favorece a substituição.
- Pela regra de Zaitsev, predomina o alceno mais substituído.
- Base volumosa favorece o alceno menos substituído.
- Etanol com ácido sulfúrico dá eteno a cerca de 170 °C e éter a cerca de 140 °C.
- Álcoois terciários desidratam mais facilmente que secundários e primários.
- E1 passa por carbocátion e depende só do substrato; E2 é concertada e depende da base.
