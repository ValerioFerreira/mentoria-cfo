---
id: "quimica/classificacao-reacoes-organicas"
titulo: "Introdução e classificação das reações orgânicas"
objetivo: "Reconhecer os tipos de reação orgânica, os modos de quebra de ligação e as espécies que atacam um substrato."
materias: ["quimica"]
base: [{"aula": "quimica/a22", "paginas": "3-13"}]
edital: ["geral:3.5a"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-20"
fontes: ["OpenStax Organic Chemistry, 6.1 Kinds of Organic Reactions — https://openstax.org/books/organic-chemistry/pages/6-1-kinds-of-organic-reactions — consultado em 2026-11-25", "OpenStax Organic Chemistry, 6.2 How Organic Reactions Occur: Mechanisms — https://openstax.org/books/organic-chemistry/pages/6-2-how-organic-reactions-occur-mechanisms — consultado em 2026-11-25", "OpenStax Organic Chemistry, 6.3 Polar Reactions — https://openstax.org/books/organic-chemistry/pages/6-3-polar-reactions — consultado em 2026-11-25", "OpenStax Organic Chemistry, 10.8 Oxidation and Reduction in Organic Chemistry — https://openstax.org/books/organic-chemistry/pages/10-8-oxidation-and-reduction-in-organic-chemistry — consultado em 2026-11-25"]
notas: "Tamanho 61% da referência: o material-base repete exemplos de adição, eliminação e substituição que têm seções próprias. Aviso de cobertura residual decorre de nomes de questões comentadas da fonte."
---

Reação orgânica é a transformação em que pelo menos um dos reagentes é um composto orgânico. É assim que o petróleo vira plástico, o óleo vegetal vira biodiesel e o açúcar fermentado vira etanol. Em prova, o pedido mais comum é identificar o tipo de reação a partir de uma equação com moléculas grandes. Quem olha só para a parte que mudou resolve rápido. Nesta seção você aprende a classificar a reação, a reconhecer como as ligações se rompem e a prever quem ataca quem.

> [!objetivos]
> - Separar substrato, reagente, catalisador e produto numa equação.
> - Diferenciar adição, eliminação, substituição, rearranjo e oxirredução.
> - Distinguir cisão homolítica de cisão heterolítica.
> - Identificar nucleófilos, eletrófilos e radicais livres.
> - Calcular o número de oxidação do carbono em moléculas orgânicas.

## Quem participa da reação

Uma equação orgânica costuma ser escrita com um composto principal à esquerda, os demais reagentes ao lado e as condições sobre a seta. O quadro abaixo mostra o papel de cada participante.

| Participante | Papel na reação | Exemplo na hidrogenação do propeno |
| --- | --- | --- |
| Substrato | composto orgânico que se transforma | propeno |
| Reagente | substância que age sobre o substrato | gás hidrogênio (H₂) |
| Catalisador | acelera e não é consumido | níquel em pó |
| Condição | energia ou meio exigido | aquecimento e pressão |
| Produto | substância formada | propano |

A equação fica assim:

    CH₃–CH=CH₂ + H₂ → CH₃–CH₂–CH₃   (Ni, calor)

O **substrato** é sempre orgânico. O reagente pode ser orgânico ou inorgânico. É no substrato que se olha para classificar a reação: o que ele ganhou, o que perdeu e o que foi trocado. O catalisador aparece sobre a seta porque não é gasto na equação global. Ele oferece um caminho de menor energia de ativação, isto é, a barreira de energia que os reagentes precisam vencer.

As condições sobre a seta dão pistas. O símbolo Δ indica aquecimento. A notação *hν* indica luz. Um ácido (H⁺) ou uma base (OH⁻) indica o meio. Um mesmo par de reagentes pode dar produtos diferentes quando as condições mudam.

> [!bizu] Onde olhar primeiro
> Compare o esqueleto do substrato antes e depois. A parte grande e igual dos dois lados pode ser ignorada: chame-a de R e analise só os átomos que mudaram.

## Como as ligações se rompem

Toda reação desfaz ligações e forma outras. A ligação covalente é um par de elétrons compartilhado. A sua ruptura, também chamada cisão ou clivagem, pode ocorrer de dois modos, conforme o destino desse par.

### Cisão homolítica

Na **cisão homolítica** a quebra é simétrica: cada átomo fica com um elétron do par. Surgem **radicais livres**, espécies com um elétron desemparelhado, representado por um ponto.

    Cl–Cl → Cl· + Cl·   (luz)

    H₃C–CH₃ → H₃C· + ·CH₃   (calor)

Esse tipo de quebra é favorecido quando os dois átomos têm eletronegatividades iguais ou próximas e quando há luz, calor intenso ou peróxidos no meio. Os radicais são muito reativos, vivem pouco e aparecem como **intermediários**, ou seja, espécies formadas numa etapa e consumidas em outra.

### Cisão heterolítica

Na **cisão heterolítica** a quebra é desigual: um dos átomos leva o par inteiro. Formam-se íons.

    (CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻

O átomo mais eletronegativo costuma levar os elétrons. Ligações polares e solventes polares, como a água, favorecem essa quebra. Quando o carbono perde o par, ele vira um **carbocátion** (carga positiva). Quando fica com o par, vira um **carbânion** (carga negativa).

Nos desenhos de mecanismo, a seta curva com ponta inteira mostra o movimento de **um par** de elétrons. A seta com meia ponta, em forma de anzol, mostra o movimento de **um** elétron. O esquema abaixo organiza os dois caminhos.

```mermaid Modos de quebra de uma ligação covalente
flowchart TD
  A[Ligação covalente] --> B[Cisão homolítica]
  A --> C[Cisão heterolítica]
  B --> D[Cada átomo leva um elétron]
  D --> E[Radicais livres]
  C --> F[Um átomo leva o par]
  F --> G[Cátion e ânion]
```

| Aspecto | Homolítica | Heterolítica |
| --- | --- | --- |
| Destino dos elétrons | um para cada átomo | par com um só átomo |
| Espécies formadas | radicais | íons |
| Favorecida por | luz, calor, peróxido | ligação polar e solvente polar |
| Seta no mecanismo | meia ponta | ponta inteira |

> [!pegadinha] Radical não é íon
> O radical Cl· tem sete elétrons na camada de valência e carga zero. O íon Cl⁻ tem oito elétrons e carga negativa. A cisão homolítica nunca produz íons.

## Quem ataca quem

Nas reações iônicas (também chamadas **polares**), uma região rica em elétrons reage com uma região pobre em elétrons.

- **Nucleófilo**: tem par de elétrons para doar. É uma base de Lewis. Procura um centro positivo. Exemplos: OH⁻, CN⁻, Cl⁻, RO⁻, NH₃, H₂O e a ligação π de um alceno.
- **Eletrófilo**: tem deficiência de elétrons e aceita um par. É um ácido de Lewis. Procura um centro negativo. Exemplos: H⁺, Br⁺, carbocátions, BF₃, AlCl₃ e o carbono de uma carbonila (C=O).

Um nucleófilo pode ser neutro ou negativo. Um eletrófilo pode ser neutro ou positivo. A água ilustra bem a dupla face: doa um par pelo oxigênio (nucleófilo) e também pode ceder H⁺ (comportamento eletrofílico).

A polaridade das ligações mostra os alvos. No clorometano, o cloro puxa os elétrons e deixa o carbono com carga parcial positiva (δ+). Por isso um nucleófilo como o OH⁻ ataca o carbono. Num composto organometálico, como o brometo de metilmagnésio, o carbono ligado ao metal fica com carga parcial negativa (δ−) e age como nucleófilo.

### Estabilidade dos intermediários

A estabilidade do intermediário decide o produto principal de muitas reações. Grupos alquila doam um pouco de densidade eletrônica ao carbono vizinho. Isso ajuda quem tem falta de elétrons e atrapalha quem já tem excesso. A tabela compara as três espécies.

| Intermediário | Carga | Ordem de estabilidade |
| --- | --- | --- |
| Carbocátion | positiva | terciário > secundário > primário > metila |
| Radical livre | zero | terciário > secundário > primário > metila |
| Carbânion | negativa | metila > primário > secundário > terciário |

> [!exemplo] Qual carbocátion se forma com mais facilidade
> O cátion (CH₃)₃C⁺ tem três grupos metila ao redor do carbono positivo. O cátion CH₃CH₂⁺ tem só um grupo alquila. O primeiro é bem mais estável e, por isso, surge com mais facilidade.

## Os tipos de reação

A classificação mais cobrada olha o saldo de átomos e de ligações no substrato. O diagrama abaixo funciona como um roteiro de decisão.

```mermaid Roteiro para classificar uma reação orgânica
flowchart TD
  A[Compare o substrato] --> B{Ganhou átomos?}
  B -->|Sim e nada saiu| C[Adição]
  B -->|Não| D{Perdeu átomos?}
  D -->|Sim e nada entrou| E[Eliminação]
  D -->|Trocou grupos| F[Substituição]
  D -->|Só reorganizou| G[Rearranjo]
```

### Adição

Na **adição**, dois reagentes se unem num só produto, sem sobra de átomos. O substrato ganha átomos. Os sinais típicos são a quebra de uma ligação π (de uma dupla ou tripla) ou a abertura de um anel tensionado.

    CH₂=CH₂ + HBr → CH₃–CH₂Br

    ciclopropano + H₂ → propano   (Ni, calor)

Não é preciso quebrar todas as ligações π. Um dieno pode receber um só mol de reagente e conservar uma dupla.

### Eliminação

A **eliminação** faz o caminho contrário: o substrato perde átomos e libera uma molécula pequena, como H₂O, HCl ou H₂. Os sinais são o aumento do número de ligações π ou a ciclização, isto é, o fechamento de uma cadeia acíclica.

    CH₃–CH₂–OH → CH₂=CH₂ + H₂O   (H₂SO₄, calor)

    Br–CH₂–CH₂–CH₂–Br + Zn → ciclopropano + ZnBr₂

A segunda equação elimina dois átomos de bromo e fecha um anel de três carbonos.

### Substituição

Na **substituição**, um átomo ou grupo sai do substrato e outro entra no mesmo lugar. A quantidade de ligações π e o tipo de cadeia costumam se manter. Em geral, há dois produtos.

    CH₄ + Cl₂ → CH₃Cl + HCl   (luz)

    C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O   (H₂SO₄)

No segundo caso, o anel benzênico continua com as mesmas três duplas representadas. Apenas um H deu lugar ao grupo nitro (NO₂).

### Rearranjo ou isomerização

No **rearranjo**, uma única substância reorganiza seus átomos e ligações. O produto é um isômero do reagente. Um exemplo industrial é a conversão de butano em metilpropano, com catalisador e calor.

    CH₃CH₂CH₂CH₃ → (CH₃)₃CH

```molecula Butano e seu isômero ramificado
[{"smiles": "CCCC", "rotulo": "butano"}, {"smiles": "CC(C)C", "rotulo": "metilpropano"}]
```

> [!pegadinha] Hidratação e desidratação
> Hidratar é somar água ao substrato: é adição. Desidratar é retirar água: é eliminação. A troca de um halogênio por OH, usando água, é substituição, mesmo que a água participe.

## Oxidação e redução em orgânica

Oxidar é perder elétrons e aumentar o **número de oxidação** (NOX). Reduzir é ganhar elétrons e diminuir o NOX. A oxirredução não exclui as outras classes: uma adição ou uma eliminação também pode mudar o NOX. Muitas provas, porém, tratam as reações redox como um grupo próprio.

Na prática, há um atalho:

- **oxidação** do carbono: ele ganha ligações com oxigênio (ou outro átomo mais eletronegativo) ou perde ligações com hidrogênio;
- **redução** do carbono: ele ganha ligações com hidrogênio ou perde ligações com oxigênio.

Quem se oxida é o **agente redutor**. Quem se reduz é o **agente oxidante**. Nas equações orgânicas, [O] representa o oxigênio nascente, fornecido no próprio meio por um oxidante como o permanganato de potássio. Já [H] representa um redutor.

### Cálculo do NOX do carbono

Calcule um carbono de cada vez, somando uma contribuição por ligação:

1. cada ligação com hidrogênio vale −1;
2. cada ligação com átomo mais eletronegativo (O, N, F, Cl, Br) vale +1;
3. ligação com outro carbono vale zero;
4. ligação dupla conta duas vezes e tripla conta três.

A tabela a seguir mostra a escada de oxidação de compostos com um carbono.

| Composto | Ligações com O | NOX do carbono |
| --- | --- | --- |
| Metano, CH₄ | nenhuma | −4 |
| Metanol, CH₃OH | uma | −2 |
| Metanal, HCHO | duas | 0 |
| Ácido metanoico, HCOOH | três | +2 |
| Dióxido de carbono, CO₂ | quatro | +4 |

A mesma escada vale para cadeias maiores. Um álcool primário oxida a aldeído e este a ácido carboxílico. Um álcool secundário oxida a cetona.

> [!resolvido] NOX dos três carbonos do ácido lático
> Enunciado: calcule o NOX de cada carbono em CH₃–CH(OH)–COOH.
> Passo 1: o carbono do CH₃ faz três ligações com H e uma com C. NOX = 3 × (−1) + 0 = −3.
> Passo 2: o carbono central faz uma ligação com H, uma com O e duas com C. NOX = −1 + 1 = 0.
> Passo 3: o carbono do COOH faz uma dupla com O (+2), uma simples com O (+1) e uma com C (0). NOX = +3.
> Conferência: na fórmula C₃H₆O₃, os H somam +6 e os O somam −6. A soma dos carbonos deve ser zero: −3 + 0 + 3 = 0.
> Resposta: −3, 0 e +3.

> [!resolvido] Oxidação ou redução
> Enunciado: a propanona (acetona) é convertida em propan-2-ol (isopropanol). O que ocorre com o substrato?
> Passo 1: na propanona, o carbono central tem uma dupla com O. NOX = +2.
> Passo 2: no propan-2-ol, ele tem uma ligação com O e uma com H. NOX = +1 − 1 = 0.
> Passo 3: o NOX caiu de +2 para 0, e o carbono ganhou hidrogênio.
> Resposta: o substrato sofreu redução. Como a molécula recebeu H₂, a reação também é uma adição.

> [!atencao] Ligação C–C não conta
> No cálculo por carbono, a ligação entre dois carbonos não altera o NOX, pois os dois átomos têm a mesma eletronegatividade. Esquecer isso é o erro mais frequente.

## Como identificar numa molécula grande

Provas gostam de fármacos e produtos naturais com muitos anéis. O método é sempre o mesmo:

1. localize o trecho diferente entre o reagente e o produto;
2. troque o resto da molécula por R (cadeia) ou Ar (anel aromático);
3. conte o que entrou, o que saiu e as ligações π;
4. se houver mudança de H ou de O, calcule o NOX do carbono envolvido.

> [!resolvido] Classificação a partir da equação
> Enunciado: classifique as etapas abaixo, em que R é uma cadeia longa que não se altera.
> I. R–CH=CH₂ + Br₂ → R–CHBr–CH₂Br
> II. R–CH₂–CH₂–OH → R–CH=CH₂ + H₂O
> III. R–CH₂–Br + NaOH → R–CH₂–OH + NaBr
> Raciocínio: em I, a dupla some e os dois bromos entram, sem sair nada. Em II, saem H e OH e surge uma dupla. Em III, o Br dá lugar ao OH.
> Resposta: I é adição, II é eliminação e III é substituição.

Um teste de laboratório usa a primeira reação: a solução alaranjada de bromo perde a cor na presença de um alceno, porque o bromo é consumido na adição.

## Mapa da seção

O quadro reúne os sinais que identificam cada tipo.

| Tipo | Saldo no substrato | Sinal típico | Exemplo |
| --- | --- | --- | --- |
| Adição | ganha átomos | quebra de π ou abertura de anel | eteno + HBr |
| Eliminação | perde átomos | surge π ou fecha anel | etanol → eteno |
| Substituição | troca átomos | π e cadeia mantidas | metano + Cl₂ |
| Rearranjo | mesmos átomos | produto isômero | butano → metilpropano |
| Oxirredução | muda o NOX | ganha ou perde O e H | álcool → aldeído |

### Para fixar
- Substrato é o composto orgânico transformado, e é nele que se olha para classificar a reação.
- Cisão homolítica gera radicais, e cisão heterolítica gera íons.
- Nucleófilo doa par de elétrons, e eletrófilo recebe par de elétrons.
- Carbocátions e radicais são mais estáveis quando terciários; carbânions seguem a ordem inversa.
- Adição quebra ligação π ou abre anel; eliminação cria ligação π ou fecha anel.
- Substituição troca um grupo por outro e, em geral, mantém as insaturações.
- No NOX do carbono, ligação com H vale −1, com O ou halogênio vale +1 e com C vale zero.
- Oxidar o carbono é ganhar oxigênio ou perder hidrogênio.
