---
id: "quimica/propriedades-hidrocarbonetos"
titulo: "Hidrocarbonetos: propriedades, estabilidade e reatividade"
objetivo: "Prever propriedades físicas, estabilidade e reações típicas dos hidrocarbonetos a partir da estrutura."
materias: ["quimica"]
base: [{"aula": "quimica/a17", "paginas": "35-45"}]
edital: ["geral:3.1e"]
prerequisitos: ["quimica/hidrocarbonetos-classificacao"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["UFSC, Química para Ciências Biológicas (material de curso, PDF) — https://uab.ufsc.br/biologia/files/2020/08/Qu%C3%ADmica-para-Ci%C3%AAncias-Biol%C3%B3gicas.pdf — consultado em 2026-11-25", "NIST Chemistry WebBook, Pentane, dados de mudança de fase — https://webbook.nist.gov/cgi/cbook.cgi?ID=C109660&Mask=4 — consultado em 2026-11-25"]
notas: "Somente o pentano foi conferido no NIST; os demais pontos de ebulição são valores de referência escolar arredondados, não reconferidos um a um. Erros da fonte: afirma que as três ligações C-C do buta-1,3-dieno têm o mesmo comprimento (a central é mais longa que as duplas; o benzeno é que tem todas iguais); chama a interação do etano de dipolo-dipolo (é dipolo induzido); apresenta alcinos como mais reativos que alcenos sem ressalva. Aviso de cobertura 0,59: termos ausentes são descrições de figuras e endereços do material-base; assuntos cobertos."
---

Gás de botijão, gasolina, parafina de vela e solventes de limpeza são hidrocarbonetos, e seu comportamento decide riscos de incêndio, formas de armazenagem e escolha de extintores. As propriedades deles se explicam por poucas ideias: polaridade, forças entre moléculas, tamanho e forma da cadeia e presença de ligações π.

> [!objetivos]
> - Relacionar a apolaridade com solubilidade, densidade e volatilidade.
> - Ordenar pontos de ebulição pelo tamanho e pela ramificação da cadeia.
> - Comparar a reatividade de alcanos, alcenos, alcinos e aromáticos.
> - Explicar a estabilidade por ressonância.

## Polaridade e forças entre moléculas

A **polaridade de uma ligação** surge da diferença de eletronegatividade entre os átomos. A **polaridade da molécula** resulta da soma dos dipolos de todas as ligações, considerada a geometria. Carbono e hidrogênio têm eletronegatividades próximas, e a ligação C−H é pouco polar. Somada à simetria, isso torna os hidrocarbonetos **apolares** ou de polaridade muito baixa.

Cada ligação polar pode ser representada por um **momento de dipolo**, um vetor que aponta para o átomo mais eletronegativo. Esse átomo fica com **carga parcial** negativa (δ−), e o outro, com carga parcial positiva (δ+). A molécula é apolar quando os vetores se **anulam** na soma, e polar quando sobra um vetor resultante diferente de zero.

No metano, os quatro dipolos C−H apontam para os vértices do tetraedro e se cancelam. No etano, no eteno e no etino a simetria também anula a soma. Compare com o etanol, que tem um grupo O−H muito polar e forma ligações de hidrogênio: ele é solúvel em água, enquanto o etano praticamente não é.

Entre moléculas apolares atuam apenas as **forças de dispersão de London**, também chamadas de dipolo induzido. Elas surgem de oscilações momentâneas da nuvem eletrônica e são fracas, mas crescem com o número de elétrons e com a área de contato. O quadro a seguir compara os três tipos de interação.

| Interação | Quando ocorre | Intensidade relativa |
| --- | --- | --- |
| Dispersão (dipolo induzido) | Todas as moléculas; única nas apolares | Fraca |
| Dipolo-dipolo | Entre moléculas polares | Intermediária |
| Ligação de hidrogênio | H ligado a F, O ou N | Forte |

> [!pegadinha] Apolar não é sem força nenhuma
> Hidrocarbonetos têm forças intermoleculares, sim: as de dispersão. Se não houvesse atração, nunca formariam líquidos nem sólidos como a parafina.

## Propriedades físicas

### Solubilidade e densidade

"Semelhante dissolve semelhante": os hidrocarbonetos são **praticamente insolúveis em água** e dissolvem-se em solventes pouco polares, como éter etílico, benzeno e tolueno. São, em geral, **menos densos que a água**. Num derramamento, a gasolina forma uma camada sobre a água.

> [!atencao] Água e líquido inflamável
> Como o combustível flutua, um jato de água pode espalhar as chamas de um líquido derramado. No combate a esse tipo de incêndio, usam-se agentes adequados, como espuma e pó químico.

### Estado físico e ponto de ebulição

O **ponto de ebulição** é a temperatura em que o líquido passa ao gasoso em determinada pressão. Quanto mais fortes as atrações, mais alto ele é. Nos alcanos de cadeia normal, **cresce com o número de carbonos**. A tabela traz valores aproximados à pressão normal.

| Alcano | Fórmula | Ebulição (°C) | Estado a 25 °C |
| --- | --- | --- | --- |
| metano | CH₄ | −161 | gás |
| propano | C₃H₈ | −42 | gás |
| butano | C₄H₁₀ | −0,5 | gás |
| pentano | C₅H₁₂ | 36 | líquido |
| hexano | C₆H₁₄ | 69 | líquido |
| heptano | C₇H₁₆ | 98 | líquido |

De modo geral, os de um a quatro carbonos são gases, os de cinco até cerca de dezessete são líquidos e os maiores, sólidos cerosos. Um líquido que ferve a baixa temperatura é mais **volátil** e emite mais vapor, o que facilita a formação de atmosferas inflamáveis.

O gráfico mostra a tendência.

```grafico Ponto de ebulição cresce com a cadeia
{"tipo": "linhas", "titulo": "Alcanos normais: ebulição aproximada", "eixoX": "número de carbonos", "eixoY": "°C", "series": [{"rotulo": "ebulição", "x": [1, 2, 3, 4, 5, 6, 7], "y": [-161, -89, -42, -0.5, 36, 69, 98]}]}
```

Em compostos de **mesmo tipo de interação**, a molécula de maior massa molar (o chamado peso molecular) ferve mais alto. Quando as interações são diferentes, o tipo de força costuma pesar mais que a massa, salvo se a diferença de massa for muito grande. A água, de massa 18, ferve a 100 °C, enquanto o etano, de massa 30, ferve perto de −89 °C: as ligações de hidrogênio explicam a diferença. Já um hidrocarboneto de cadeia longa, como o octano, ferve bem acima do metanol.

### Efeito da ramificação

Entre isômeros, **mais ramificação** significa forma mais compacta, quase esférica. A área de contato com as vizinhas diminui, as forças ficam mais fracas e o ponto de ebulição **cai**. Entre os isômeros de C₅H₁₂, o pentano ferve a cerca de 36 °C, o 2-metilbutano a cerca de 28 °C e o 2,2-dimetilpropano a cerca de 10 °C. Os pontos de **fusão** não seguem essa regra de modo simples, porque também dependem de como as moléculas se empacotam no sólido; moléculas muito simétricas podem fundir mais alto.

O mesmo vale para o butano (cerca de −0,5 °C) e o 2-metilpropano (cerca de −12 °C): a molécula linear oferece mais área para o contato.

```molecula Três isômeros do pentano, do mais ao menos linear
[{"smiles": "CCCCC", "rotulo": "pentano, 36 °C"}, {"smiles": "CCC(C)C", "rotulo": "2-metilbutano, 28 °C"}, {"smiles": "CC(C)(C)C", "rotulo": "2,2-dimetilpropano, 10 °C"}]
```

> [!resolvido] Ordenando pontos de ebulição
> **Enunciado:** coloque em ordem crescente de ebulição: hexano, 2,2-dimetilbutano e pentano.
>
> **Raciocínio:** o pentano tem a menor cadeia, cinco carbonos. Hexano e 2,2-dimetilbutano têm seis; o segundo é muito ramificado e ferve abaixo do primeiro. Falta comparar o pentano (36 °C) com o ramificado de seis carbonos, que ferve em torno de 50 °C.
>
> **Resposta:** pentano < 2,2-dimetilbutano < hexano.

### Insaturações, anéis e polaridade

Alcenos e alcanos de mesmo número de carbonos têm pontos de ebulição próximos. A dupla ligação torna alguns alcenos levemente polares. Entre isômeros **cis** e **trans**, o cis costuma ter um pequeno momento de dipolo e ferver um pouco mais alto, enquanto o trans, mais simétrico, tende a fundir mais alto. Compostos cíclicos, mais rígidos e compactos, em geral fervem e fundem mais alto que os abertos de mesma quantidade de carbonos.

## Estabilidade e reatividade

### Alcanos

Os alcanos têm apenas ligações σ, fortes e pouco polares, e por isso são **pouco reativos**; o antigo nome parafinas significa "pouca afinidade". Reagem principalmente por:

- **combustão**, com O₂, liberando muita energia;
- **substituição** de um H por halogênio, na presença de luz ou calor, por mecanismo de radicais.

    CH₄ + Cl₂ → CH₃Cl + HCl (luz)

### Alcenos e alcinos

A ligação π tem elétrons expostos e mais fracos. Por isso, alcenos e alcinos sofrem sobretudo **adição**: a π se rompe e dois átomos se ligam, restando ligações σ.

    CH₂=CH₂ + Br₂ → CH₂Br−CH₂Br

A solução de bromo, avermelhada, **perde a cor** ao reagir com uma insaturação, o que serve de teste. Outras adições: hidrogênio (hidrogenação, com catalisador), HX (haletos de alquila) e água em meio ácido (álcoois). Nos alcenos assimétricos, a regra de **Markovnikov** prevê que o H se liga ao carbono da dupla que já tem mais hidrogênios.

A hibridização ajuda a lembrar que há mais densidade eletrônica entre carbonos na tripla. Muitos materiais apresentam a ordem de reatividade **alcinos > alcenos > alcanos**. Em adições eletrofílicas, porém, alcenos costumam reagir mais rápido que alcinos. Com certeza, ambos reagem mais facilmente que os alcanos.

### Aromáticos e ressonância

A **ressonância** é o deslocamento de elétrons π entre posições vizinhas, descrito por várias estruturas que, juntas, representam a molécula real. Em **duplas conjugadas** (alternadas com simples), como no buta-1,3-dieno, os elétrons se espalham um pouco, o composto ganha estabilidade e a ligação central encurta em relação a uma simples comum, embora continue mais longa que as duplas.

No **benzeno**, a deslocalização é completa: as seis ligações C−C são iguais, e a molécula é muito mais estável que o esperado. Por isso, o benzeno **não sofre adição com facilidade**; prefere a **substituição**, que preserva o anel aromático. Exemplos: halogenação (com catalisador, como FeBr₃), nitração (HNO₃/H₂SO₄) e alquilação de Friedel-Crafts.

    C₆H₆ + Br₂ → C₆H₅Br + HBr (catalisador)

A tabela resume o comportamento.

| Família | Reação típica | Por quê |
| --- | --- | --- |
| Alcanos | Substituição por radicais; combustão | Só σ, pouco reativos |
| Alcenos e alcinos | Adição | π exposta |
| Aromáticos | Substituição | Anel estabilizado |

> [!pegadinha] Benzeno não é alceno
> O desenho com três duplas sugere adição, mas o benzeno não descora a solução de bromo sem catalisador. Sua reação típica é a substituição.

> [!resolvido] Escolhendo o produto
> **Enunciado:** que produto principal se forma na adição de HCl ao propeno?
>
> **Raciocínio:** a dupla é CH₂=CH−CH₃. O carbono CH₂ tem mais H e recebe o H do ácido; o cloro vai para o carbono do meio.
>
> **Resposta:** 2-cloropropano, CH₃−CHCl−CH₃.

### Combustão completa e incompleta

Com oxigênio suficiente, forma-se CO₂ e H₂O. Com falta de oxigênio, surgem **monóxido de carbono** (CO), gás tóxico que se liga à hemoglobina, e **fuligem** (carbono sólido). Cadeias longas e insaturadas tendem a queimar com chama mais fuliginosa.

> [!resolvido] Balanceando a queima do propano
> **Enunciado:** balanceie a combustão completa do C₃H₈.
>
> **Raciocínio:** 3 C exigem 3 CO₂; 8 H exigem 4 H₂O. O lado direito tem 6 + 4 = 10 O, ou seja, 5 O₂.
>
> **Resposta:** C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O.

## Petróleo, craqueamento e tensão do anel

A **destilação fracionada** separa o petróleo em frações pela diferença de ponto de ebulição. Na torre, os componentes mais voláteis, como o gás liquefeito, saem no topo, e os mais pesados, como óleos e asfalto, ficam na base. O **craqueamento** quebra moléculas grandes em menores, com calor ou catalisador, para aumentar a produção de frações como a gasolina. Parte dos produtos são alcenos, matéria-prima de plásticos.

Anéis pequenos são exceção à baixa reatividade dos ciclanos. No **ciclopropano**, os ângulos internos de 60° estão muito abaixo de 109,5°, o que gera **tensão angular**. A molécula tende a abrir o anel, por exemplo em reações com hidrogênio e halogênios. O ciclo-hexano, sem essa tensão, comporta-se como um alcano.

> [!atencao] Instabilidade e reatividade
> Quanto mais instável um composto, em geral, mais reativo ele é. A tensão do anel pequeno é fonte de instabilidade; a ressonância do benzeno é fonte de estabilidade.

## Mapa da seção

A tabela liga cada característica ao efeito.

| Característica | Efeito |
| --- | --- |
| Apolaridade | Insolúveis em água, flutuam |
| Cadeia maior | Ebulição mais alta |
| Mais ramos | Ebulição mais baixa |
| Ligação π | Adição |
| Anel aromático | Estabilidade e substituição |

### Para fixar

- Hidrocarbonetos são apolares e interagem por forças de dispersão.
- São pouco solúveis em água e geralmente menos densos que ela.
- O ponto de ebulição aumenta com a massa molar e diminui com a ramificação.
- Alcanos reagem pouco: combustão e substituição por radicais.
- Alcenos e alcinos sofrem adição; o bromo descorado indica insaturação.
- Benzeno é estabilizado por ressonância e prefere substituição.
- Combustão incompleta produz CO e fuligem.
- Ciclopropano reage abrindo o anel por causa da tensão angular.
