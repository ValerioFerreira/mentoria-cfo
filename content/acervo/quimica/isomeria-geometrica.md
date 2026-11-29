---
id: "quimica/isomeria-geometrica"
titulo: "Isomeria geométrica (cis-trans e E-Z)"
objetivo: "Reconhecer compostos com isomeria geométrica e atribuir as configurações cis, trans, E e Z."
materias: ["quimica"]
base: [{"aula": "quimica/a19", "paginas": "30-36"}]
edital: ["geral:3.2b"]
prerequisitos: ["quimica/isomeria-plana", "quimica/hibridizacao-carbono"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["IUPAC, Recommendations 2013 (Blue Book), capítulo P-9, descritores E, Z, cis e trans e regras de sequência — https://iupac.qmul.ac.uk/BlueBook/P9.html — consultado em 2026-11-25"]
notas: "SMILES e descritores E/Z conferidos com RDKit. Propriedades físicas do 1,2-dicloroeteno e dos ácidos maleico e fumárico são valores de referência não reconferidos em fonte primária. Erros da fonte: limita os cíclicos à cadeia saturada (anel com dupla também pode ter cis-trans em carbonos saturados do anel) e afirma que E-Z exige três grupos diferentes (basta cada carbono ter dois grupos diferentes). Aviso de cobertura 0,59: termos ausentes são fontes de figuras e descrições de desenhos do material-base."
---

Dois compostos com os mesmos átomos ligados na mesma ordem ainda podem ser diferentes: basta que os grupos ocupem lados distintos de uma ligação que não gira. Essa é a **isomeria geométrica**, um tipo de isomeria espacial que aparece em alcenos e em anéis.

> [!objetivos]
> - Verificar se um composto atende às condições da isomeria geométrica.
> - Classificar isômeros como cis ou trans.
> - Atribuir E ou Z pelas regras de prioridade.
> - Relacionar a geometria com propriedades físicas.

## Quando ocorre

A **estereoquímica** estuda a disposição dos átomos no espaço. Estereoisômeros têm a mesma sequência de ligações e arranjos espaciais diferentes. A isomeria geométrica exige dois requisitos:

1. Uma ligação que **impede a rotação**: a dupla C=C (a ligação π precisaria romper-se para girar) ou um **anel**.
2. **Cada um** dos dois carbonos considerados com **dois ligantes diferentes** entre si.

No segundo requisito, os ligantes de um carbono podem ser iguais aos do outro. Em CH₃CH=CHCH₃, cada carbono tem H e CH₃: ocorre isomeria. Já em (CH₃)₂C=CHCH₃, um carbono tem dois metilas iguais: não ocorre. Também não ocorre no eteno, no propeno, no but-1-eno nem em alcinos, que são lineares.

Em anéis, os dois carbonos com substituintes podem não ser vizinhos. O 1,2-dimetilciclopropano tem isômeros cis e trans; o metilciclopropano e o 1,1-dimetilciclopropano, não.

> [!pegadinha] Um carbono repetido basta para anular
> Se **um** dos carbonos da dupla tiver dois ligantes iguais, não há isomeria geométrica, mesmo que o outro tenha dois diferentes.

> [!resolvido] Há isomeria?
> **Enunciado:** verifique pent-2-eno e 2-metilbut-2-eno.
>
> **Raciocínio:** no pent-2-eno (CH₃CH=CHC₂H₅), um carbono tem H e CH₃ e o outro H e C₂H₅: há. No 2-metilbut-2-eno, o C2 tem dois metilas: não há.
>
> **Resposta:** apenas o pent-2-eno.

## Cis e trans

Quando há grupos iguais nos dois carbonos, usa-se a notação **cis-trans**. No **cis**, os grupos iguais ficam do **mesmo lado** do plano de referência (a linha da dupla ou o plano do anel). No **trans**, em **lados opostos**.

```molecula Isômeros cis e trans
[{"smiles": "C/C=C\\C", "rotulo": "cis-but-2-eno"}, {"smiles": "C/C=C/C", "rotulo": "trans-but-2-eno"}, {"smiles": "Cl/C=C\\Cl", "rotulo": "cis-1,2-dicloroeteno"}, {"smiles": "Cl/C=C/Cl", "rotulo": "trans-1,2-dicloroeteno"}]
```

Em anéis desenhados em perspectiva, a **cunha cheia** vem para a frente e a **tracejada** vai para trás. Se dois substituintes iguais têm o mesmo tipo de cunha, são cis; se têm tipos opostos, trans.

Um atalho de memória: **cis** é o mesmo lado, e **trans** atravessa a ligação. Em cadeias abertas, o par de compostos tem o mesmo nome, com o prefixo na frente: cis-but-2-eno e trans-but-2-eno. O 1,2-dicloroeteno, de fórmula C₂H₂Cl₂, é outro exemplo clássico, e no 1,2-diclorociclopropano os dois cloros podem ficar do mesmo lado do anel ou em lados opostos. Em um composto como o 1-cloropropeno, o carbono do cloro tem H e Cl, e o outro, H e CH₃: há isomeria, mesmo sem grupos iguais além do H.

## Configurações E e Z

Quando os quatro grupos não permitem escolher "iguais", usa-se a notação **E-Z**, que é a recomendada pela IUPAC e vale sempre que a isomeria exista.

### Regras de prioridade

1. Em **cada carbono**, compare os dois átomos ligados diretamente: o de **maior número atômico** tem prioridade (Br > Cl > O > N > C > H).
2. Havendo **empate**, compare os átomos seguintes de cada grupo, em conjunto, até aparecer a primeira diferença.
3. Ligações múltiplas contam como se o átomo ligado fosse repetido.
4. Entre isótopos, o de maior massa tem prioridade (deutério acima de prótio).

Depois, observe os dois grupos prioritários. Se estão do **mesmo lado**, o isômero é **Z** (do alemão *zusammen*, juntos); em **lados opostos**, é **E** (*entgegen*, opostos). O descritor não depende de haver grupos iguais.

> [!resolvido] Empate entre carbonos
> **Enunciado:** dê o descritor do 3-metilpent-2-eno com o metil do C1 e o etil do mesmo lado.
>
> **Raciocínio:** no C2, CH₃ vence H. No C3, tanto CH₃ quanto CH₂CH₃ começam com carbono: empate. O CH₂ do etil tem (C, H, H), e o metil, (H, H, H); etil vence. Os grupos prioritários, o metil do C1 e o etil, estão do mesmo lado.
>
> **Resposta:** (Z)-3-metilpent-2-eno.

```molecula Isômeros E e Z do 3-metilpent-2-eno
[{"smiles": "C/C=C(C)/CC", "rotulo": "(E)-3-metilpent-2-eno"}, {"smiles": "C/C=C(/C)CC", "rotulo": "(Z)-3-metilpent-2-eno"}]
```

> [!pegadinha] Z não é sempre cis
> Na maioria dos casos simples, cis coincide com Z, mas não há regra geral. A classificação cis olha grupos iguais; a Z, os de maior prioridade. No 2-cloro-but-2-eno, um isômero com os metilas do mesmo lado é E.

## Propriedades

Isômeros geométricos são compostos distintos, com propriedades físicas diferentes. No cis-1,2-dicloroeteno, os dois dipolos C−Cl não se anulam e a molécula é **polar**; no trans, eles se cancelam e a molécula é **apolar**. Por isso o cis ferve mais alto (cerca de 60 °C contra 48 °C). Já a fusão, que depende do empacotamento no sólido, costuma ser mais alta no isômero trans, mais simétrico.

O comportamento químico também pode mudar. O **ácido maleico** (cis-butenodioico) tem as carboxilas próximas e forma um anidrido cíclico quando aquecido. O **ácido fumárico** (trans) tem os grupos afastados e não forma o anidrido nas mesmas condições; seu ponto de fusão é bem mais alto.

```molecula Dois ácidos butenodioicos isômeros
[{"smiles": "O=C(O)/C=C\\C(=O)O", "rotulo": "ácido maleico (cis)"}, {"smiles": "O=C(O)/C=C/C(=O)O", "rotulo": "ácido fumárico (trans)"}]
```

## Mapa da seção

A tabela concentra o roteiro.

| Passo | Pergunta |
| --- | --- |
| 1 | Há dupla C=C ou anel? |
| 2 | Cada carbono tem dois ligantes diferentes? |
| 3 | Há grupos iguais? cis ou trans |
| 4 | Prioridades por número atômico: E ou Z |

### Para fixar

- Isomeria geométrica exige rotação impedida e ligantes diferentes em cada carbono.
- Alcinos e alcenos com um carbono de ligantes iguais não a apresentam.
- Cis: mesmo lado; trans: lados opostos.
- Z indica os grupos prioritários do mesmo lado; E, em lados opostos.
- A prioridade é pelo número atômico e, no empate, pelos átomos seguintes.
- Cis costuma ser mais polar e ferver mais alto que trans.
