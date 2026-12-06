---
id: "quimica/balanceamento-redox"
titulo: "Balanceamento de equações de oxirredução"
objetivo: "Balancear reações de oxirredução pela variação do Nox, pelo método misto e por semirreações, conferindo átomos e cargas."
materias: ["quimica"]
base: [{"aula": "quimica/a03", "paginas": "19-39"}, {"aula": "quimica/a14", "paginas": "166-175"}]
edital: ["geral:2.6a"]
prerequisitos: ["quimica/numero-de-oxidacao", "quimica/balanceamento-tentativas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-16"
fontes: ["OpenStax, Chemistry 2e, 4.2 Classifying Chemical Reactions — https://openstax.org/books/chemistry-2e/pages/4-2-classifying-chemical-reactions — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 4.1 Writing and Balancing Chemical Equations — https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations — consultado em 2026-11-25"]
notas: "Cerca de metade da referência: o material-base repete o mesmo roteiro em muitos exemplos longos; aqui cada método tem explicação, exemplos próprios e exceções. Cobertura 0,52 (aviso): os termos que faltam são fórmulas dos exemplos dele. Célula galvânica e potencial do item de edital ficam só mencionados (assunto de eletroquímica)."
---
Nas reações de oxirredução, elétrons passam de uma espécie para outra. Muitas delas envolvem várias substâncias ao mesmo tempo, e o ajuste só por tentativas se torna demorado. Os métodos desta seção usam uma regra simples como guia: o total de elétrons perdidos é igual ao total de elétrons recebidos. As provas pedem coeficientes, somas e a identificação de quem oxida e de quem reduz.

> [!objetivos]
> - Identificar oxidação, redução, agente oxidante e agente redutor.
> - Balancear pela igualdade entre elétrons cedidos e recebidos.
> - Combinar tentativas, incógnitas e balanço de cargas.
> - Balancear semirreações em meio ácido e em meio básico.

## Oxidação, redução e os agentes

O **número de oxidação** (Nox) é a carga que um átomo tem, ou teria se os elétrons das ligações ficassem com o parceiro mais eletronegativo. Ele serve de contabilidade para os elétrons.

- **Oxidação**: perda de elétrons; o Nox **aumenta**.
- **Redução**: ganho de elétrons; o Nox **diminui**.

As duas acontecem juntas, na mesma reação, porque um elétron só é recebido se alguém o cedeu. Daí vêm os nomes dos agentes. O **agente redutor** é a substância que contém o elemento que se oxida: ao entregar elétrons, ela reduz a outra. O **agente oxidante** contém o elemento que se reduz. O agente é sempre um **reagente**, indicado pela substância inteira (ou pelo íon), e não apenas pelo átomo.

A tabela abaixo organiza o par de opostos.

| Característica | Quem se oxida | Quem se reduz |
| --- | --- | --- |
| Elétrons | perde | ganha |
| Nox | aumenta | diminui |
| Papel da substância | agente redutor | agente oxidante |
| Exemplo em Zn + Cu²⁺ | Zn | Cu²⁺ |

No exemplo Zn + Cu²⁺ → Zn²⁺ + Cu, o zinco passa de 0 para +2 e é o redutor. O cobre passa de +2 para 0, e o íon Cu²⁺ é o oxidante.

### Regras de Nox mais usadas

As regras a seguir bastam para a maior parte das equações.

| Situação | Nox |
| --- | --- |
| Substância simples (Fe, O₂, S₈) | 0 |
| Íon de um só átomo (Fe³⁺, Cl⁻) | igual à carga |
| Metais alcalinos / alcalinoterrosos em compostos | +1 / +2 |
| Alumínio em compostos | +3 |
| Hidrogênio com ametais / com metais (hidretos) | +1 / −1 |
| Oxigênio em geral / em peróxidos | −2 / −1 |
| Flúor em compostos | −1 |

A soma dos Nox é zero em uma substância e igual à carga em um íon. No K₂Cr₂O₇, por exemplo, 2 × (+1) + 2x + 7 × (−2) = 0, logo o cromo vale +6.

### Calcular o Nox passo a passo

Para achar o Nox desconhecido, some o que já se sabe e iguale ao total. No H₂SO₄, os dois hidrogênios somam +2 e os quatro oxigênios, −8. Como a soma é zero, o enxofre vale +6. No íon NH₄⁺, os hidrogênios somam +4 e o total é +1, logo o nitrogênio vale −3. No NO₃⁻, os oxigênios somam −6 e o total é −1: o nitrogênio vale +5.

Quando o elemento aparece em mais de um ambiente na mesma fórmula, o cálculo entrega uma **média**. No Fe₃O₄, quatro oxigênios somam −8, e cada ferro fica com +8/3 em média, porque a substância reúne Fe²⁺ e Fe³⁺. Médias fracionárias são aceitas no balanceamento, desde que multiplicadas pelo número de átomos da fórmula. Em compostos orgânicos, vale o mesmo recurso: no etanol, C₂H₆O, o carbono tem Nox médio −2.

A tabela mostra o mesmo elemento em estados diferentes, o que ajuda a reconhecer quem pode ceder ou receber elétrons.

| Elemento | Espécies e Nox | Consequência |
| --- | --- | --- |
| Enxofre | H₂S (−2), S (0), SO₂ (+4), H₂SO₄ (+6) | em +6, só pode se reduzir |
| Nitrogênio | NH₃ (−3), N₂ (0), NO (+2), HNO₃ (+5) | em −3, só pode se oxidar |
| Cloro | Cl⁻ (−1), Cl₂ (0), ClO⁻ (+1), ClO₃⁻ (+5) | em valores intermediários, faz os dois |
| Manganês | Mn²⁺ (+2), MnO₂ (+4), MnO₄⁻ (+7) | MnO₄⁻ é oxidante forte |

Um elemento no seu Nox mais alto só pode se reduzir; no mais baixo, só pode se oxidar. Em valor intermediário, pode atuar como oxidante ou redutor, conforme o parceiro.

> [!bizu] Quem faz o quê
> O agente leva o nome do que **provoca**, e não do que sofre. O redutor se oxida; o oxidante se reduz. Na hora da dúvida, calcule os Nox primeiro e só depois dê os nomes.

## Reconhecer se a reação é de oxirredução

Antes de escolher o método, verifique se algum Nox muda. Três sinais ajudam:

1. Há substância simples de um lado e o mesmo elemento combinado do outro.
2. Aparecem espécies com elemento em Nox alto, como MnO₄⁻ (Mn +7), Cr₂O₇²⁻ (Cr +6) ou HNO₃ (N +5).
3. O enunciado fala em agente oxidante, redutor, elétrons ou meio ácido e básico.

Reações de dupla troca, em que os íons apenas trocam de parceiro, como na neutralização, não mudam Nox. Não confunda com a simples troca (deslocamento), como Zn + CuSO₄ → ZnSO₄ + Cu, que é oxirredução: o zinco vai de 0 a +2 e o cobre de +2 a 0. Em Ca(OH)₂ + 2 HCl → CaCl₂ + 2 H₂O, o cálcio segue +2, o cloro segue −1, o oxigênio −2 e o hidrogênio +1. Não há oxidante nem redutor.

> [!pegadinha] Inventar agente onde não há transferência
> Alternativas atribuem a uma neutralização a “redução do cloro” ou a “oxidação do cálcio”. Se o Nox é o mesmo antes e depois, não houve redox, por mais que a fórmula em que o átomo está tenha mudado.

Duas situações merecem nome próprio. No **desproporcionamento**, o mesmo elemento de um único reagente se oxida e se reduz, como o cloro em Cl₂ + 2 NaOH → NaCl + NaClO + H₂O. Na situação inversa, a **comproporcionação**, um elemento parte de dois Nox diferentes e chega a um só, como o enxofre em 2 H₂S + SO₂ → 3 S + 2 H₂O.

### Como o enunciado entrega a pista

Os enunciados nem sempre usam a palavra oxirredução. “Descorar o permanganato”, “corroer o metal”, “queimar”, “enferrujar”, “revelar o teor de álcool” são formas de descrever uma transferência de elétrons. Também é comum a questão fornecer a equação já montada e pedir apenas o agente oxidante: nesse caso, não é preciso balancear nada. Basta calcular os Nox dos elementos que parecem mudar, em geral os metais de transição, os halogênios, o enxofre e o nitrogênio. Quando a pergunta junta soma de coeficientes e agente oxidante, resolva primeiro o agente, que sai dos próprios Nox e ainda elimina metade das alternativas.

## Método da variação do Nox

Também chamado de método redox clássico, ele fixa primeiro os coeficientes das substâncias que trocam elétrons.

O fluxograma abaixo mostra a sequência.

```mermaid Etapas do método da variação do Nox
flowchart TD
  A[Calcular os Nox] --> B[Marcar quem muda]
  B --> C[Variação por átomo vezes átomos na fórmula]
  C --> D[Cruzar os totais como coeficientes]
  D --> E[Simplificar]
  E --> F[Acertar o resto por tentativas]
  F --> G[Conferir átomos e cargas]
```

O número que interessa é o **total de elétrons por fórmula** (muitos livros o chamam de Δ):

    Δ = variação do Nox por átomo × número de átomos que mudam naquela fórmula

O Δ do redutor vira coeficiente da espécie escolhida no par do oxidante, e vice-versa. Assim os dois totais de elétrons ficam iguais. A espécie escolhida deve ser aquela em que o elemento aparece **em um único Nox**: se o mesmo elemento sai em dois estados, use o outro lado da equação.

> [!resolvido] Ácido nítrico sobre sulfeto de hidrogênio
> **Enunciado.** Balanceie HNO₃ + H₂S → NO + S + H₂O e indique os agentes.
> 1. O nitrogênio vai de +5 (HNO₃) a +2 (NO): ganha 3 elétrons. O enxofre vai de −2 (H₂S) a 0: perde 2.
> 2. Δ do HNO₃ = 3 × 1 = 3; Δ do H₂S = 2 × 1 = 2.
> 3. Cruzando: 2 HNO₃ e 3 H₂S. Elétrons: 6 recebidos e 6 cedidos.
> 4. Produtos: 2 NO e 3 S. Hidrogênio: 2 + 6 = 8, logo 4 H₂O. Oxigênio: 6 = 2 + 4.
> **Resposta:** 2 HNO₃ + 3 H₂S → 2 NO + 3 S + 4 H₂O. O HNO₃ é o oxidante e o H₂S, o redutor.

### Quando o oxidante tem mais de um átomo que muda

No dicromato há dois átomos de cromo por fórmula, e o Δ precisa contar os dois. Esquecer essa multiplicação é o erro mais frequente.

> [!resolvido] Dicromato com ácido clorídrico
> **Enunciado.** Balanceie K₂Cr₂O₇ + HCl → KCl + CrCl₃ + Cl₂ + H₂O.
> 1. Cr: +6 para +3, 3 elétrons por átomo, 2 átomos: Δ = 6.
> 2. Cl: −1 para 0 no Cl₂. O cloro aparece em dois Nox nos produtos (−1 e 0), então use o Cl₂, que tem 2 átomos: Δ = 2.
> 3. Cruzando 6 e 2 e simplificando por 2: 1 K₂Cr₂O₇ e 3 Cl₂.
> 4. Seguem 2 CrCl₃ e 2 KCl. O cloro dos produtos soma 2 + 6 + 6 = 14, logo 14 HCl.
> 5. Hidrogênio: 14, ou seja, 7 H₂O. Oxigênio: 7 = 7.
> **Resposta:** K₂Cr₂O₇ + 14 HCl → 2 KCl + 2 CrCl₃ + 3 Cl₂ + 7 H₂O.

Repare que só 6 dos 14 mols de HCl se oxidam. Os outros 8 apenas fornecem cloreto aos sais. Uma mesma substância pode, portanto, ser agente redutor e participar sem mudar de Nox.

### Quando o ácido faz dois papéis

O mesmo acontece com o ácido nítrico diante de metais: parte do nitrato se reduz e parte permanece como contraíon do sal formado. Nesse caso, ajuste o metal e o **produto da redução**, deixando o ácido para o fim.

> [!resolvido] Zinco em ácido nítrico diluído
> **Enunciado.** Balanceie Zn + HNO₃ → Zn(NO₃)₂ + NH₄NO₃ + H₂O.
> 1. Zn: 0 para +2, Δ = 2.
> 2. N reduzido: +5 para −3 no íon NH₄⁺, 8 elétrons, 1 átomo: Δ = 8.
> 3. Cruzando 2 e 8 e simplificando: 4 Zn e 1 NH₄NO₃.
> 4. Saem 4 Zn(NO₃)₂. Nitrogênio à direita: 8 + 2 = 10, logo 10 HNO₃.
> 5. Hidrogênio: 10 = 4 + 2y, então y = 3 H₂O. Oxigênio: 30 = 24 + 3 + 3.
> **Resposta:** 4 Zn + 10 HNO₃ → 4 Zn(NO₃)₂ + NH₄NO₃ + 3 H₂O.

### Desproporcionamento

Quando o mesmo reagente se oxida e se reduz, trabalhe pelo **lado dos produtos**, onde os dois estados aparecem separados.

> [!resolvido] Cloro em soda quente
> **Enunciado.** Balanceie Cl₂ + NaOH → NaCl + NaClO₃ + H₂O.
> 1. No NaCl o cloro vale −1 (ganhou 1 elétron); no NaClO₃ vale +5 (perdeu 5).
> 2. Δ do NaCl = 1; Δ do NaClO₃ = 5. Cruzando: 5 NaCl e 1 NaClO₃.
> 3. Cloro nos produtos: 6, ou seja, 3 Cl₂. Sódio: 6 NaOH.
> 4. Hidrogênio: 6, logo 3 H₂O.
> **Resposta:** 3 Cl₂ + 6 NaOH → 5 NaCl + NaClO₃ + 3 H₂O.

### Quando o mesmo reagente se oxida duas vezes

Há substâncias em que dois elementos mudam no mesmo sentido. Some as variações de todos eles para obter o Δ da fórmula. No sulfeto de cobre(I), Cu₂S, atacado por um oxidante que leve o cobre a +2 e o enxofre a +6, os dois cobres perdem 1 elétron cada e o enxofre perde 8. O Δ do Cu₂S é 2 + 8 = 10. Somar é obrigatório: usar só uma das variações deixa elétrons sem destino.

### Um caso com índice 2 no produto

Observe a oxidação do sulfato de ferro(II) pelo permanganato em ácido sulfúrico: FeSO₄ + KMnO₄ + H₂SO₄ → Fe₂(SO₄)₃ + K₂SO₄ + MnSO₄ + H₂O. O ferro vai de +2 a +3 e o manganês, de +7 a +2. Como o produto traz **dois** ferros por fórmula, é cômodo calcular o Δ sobre ele: 1 × 2 = 2. O Δ do permanganato é 5. Cruzando, ficam 5 Fe₂(SO₄)₃ e 2 KMnO₄, e daí 10 FeSO₄ e 2 MnSO₄. O potássio dá 1 K₂SO₄. Os sulfatos dos produtos somam 15 + 1 + 2 = 18; dez vêm do FeSO₄, e os outros 8 pedem 8 H₂SO₄. Por fim, 16 hidrogênios formam 8 H₂O:

    10 FeSO₄ + 2 KMnO₄ + 8 H₂SO₄ → 5 Fe₂(SO₄)₃ + K₂SO₄ + 2 MnSO₄ + 8 H₂O

A soma desses coeficientes é 36. O oxigênio, que não foi usado em nenhuma etapa, serve de prova: há 80 átomos em cada membro.

### Carbono que muda de Nox

O mesmo roteiro serve para compostos orgânicos. Na oxidação branda do etanol a etanal, C₂H₆O → C₂H₄O, o Nox médio do carbono vai de −2 a −1. São dois carbonos, e o Δ vale 2. O dicromato tem Δ 6. Simplificando, entram 3 moléculas de álcool para cada fórmula de dicromato:

    3 C₂H₆O + K₂Cr₂O₇ + 4 H₂SO₄ → 3 C₂H₄O + Cr₂(SO₄)₃ + K₂SO₄ + 7 H₂O

Se a oxidação segue até o ácido acético, C₂H₄O₂, o carbono chega à média zero e o Δ passa a 4, com outra proporção entre álcool e dicromato.

## Método misto: tentativas e incógnitas

Várias reações redox também se resolvem sem calcular Nox. O **método misto** une duas etapas: primeiro o método das tentativas, até onde ele for; depois o método algébrico para o que faltar.

**Etapa 1, tentativas.** Escolha um elemento que apareça em uma só substância de cada lado, de preferência o de maior índice. Transponha os índices como coeficientes e propague para os demais elementos.

**Etapa 2, álgebra.** Dê uma letra a cada coeficiente ainda desconhecido. Escreva uma igualdade para cada elemento ligado a essas letras, aproveitando os valores já fixados. Com duas incógnitas são necessárias pelo menos duas equações independentes; com três, três. Resolva o sistema e, se surgirem frações, multiplique tudo.

> [!resolvido] Fósforo e ácido nítrico
> **Enunciado.** Balanceie P + HNO₃ + H₂O → H₃PO₄ + NO.
> 1. Tentativas travam: o hidrogênio e o oxigênio aparecem em três fórmulas. Use letras: a P + b HNO₃ + c H₂O → a H₃PO₄ + b NO, pois P e N aparecem uma vez de cada lado.
> 2. Hidrogênio: b + 2c = 3a.
> 3. Oxigênio: 3b + c = 4a + b, ou seja, c = 4a − 2b.
> 4. Substituindo: b + 8a − 4b = 3a, logo 3b = 5a. Com a = 3, b = 5 e c = 2.
> **Resposta:** 3 P + 5 HNO₃ + 2 H₂O → 3 H₃PO₄ + 5 NO.

A conferência pelo Nox confirma: o fósforo perde 3 × 5 = 15 elétrons e o nitrogênio recebe 5 × 3 = 15.

### Quando as tentativas bastam e quando faltam

Nenhum atalho de inspeção é infalível, e o método misto resolve a maioria das equações que já trazem todas as substâncias, mas não todas. Quando o mesmo elemento participa de dois processos, como o oxigênio em KMnO₄ + H₂O₂ + H₂SO₄ (o O₂ vem do peróxido, e a decomposição 2 H₂O₂ → 2 H₂O + O₂ pode ser somada a qualquer resposta), a contagem de átomos não basta para fixar os coeficientes: use a variação do Nox ou as semirreações. A ordem recomendada é sempre a mesma: avançar pelas tentativas enquanto houver um elemento definido e só então estabelecer as incógnitas que sobraram. Isso reduz o tamanho do sistema.

Veja a dissolução do zinco em soda: Zn + NaOH + H₂O → Na₂[Zn(OH)₄] + H₂. O zinco aparece uma vez de cada lado e fica com coeficiente 1. O sódio, também em um único reagente e um único produto, tem índice 2 no complexo: são 2 NaOH. Restam a (água) e b (gás hidrogênio). Pelo oxigênio, 2 + a = 4, logo a = 2. Pelo hidrogênio, 2 + 4 = 4 + 2b, logo b = 1. A equação é Zn + 2 NaOH + 2 H₂O → Na₂[Zn(OH)₄] + H₂, e uma única incógnita por elemento bastou.

Se o enunciado omitir uma espécie, como a água ou o íon H⁺, o método misto não a inventa. Nessa hipótese, o caminho é o das semirreações.

> [!atencao] Quando a álgebra tem infinitas respostas
> Algumas equações com duas oxidações ou dois produtos de redução admitem várias proporções que fecham os átomos. Nesse caso, a questão informa a proporção, ou o mecanismo define os Nox. Não escolha um valor sem base no enunciado.

### Conferência pelos elétrons

Resolvida a equação por qualquer caminho, calcule outra vez quantos elétrons saem e quantos entram, agora com os coeficientes finais. Os dois números precisam ser iguais. Se forem diferentes, há um coeficiente errado mesmo que um elemento pareça fechado. A verificação é independente do método usado e por isso serve como segunda opinião nas reações longas.

## Balanço de cargas em equações iônicas

Em uma **equação iônica**, só aparecem os íons e as substâncias que de fato mudam. Os íons que ficam iguais nos dois lados, chamados **contraíons** ou íons espectadores, são omitidos. Surge então uma exigência nova: a soma das cargas dos reagentes tem de ser igual à dos produtos.

Contar só átomos engana. Em Mg + Fe³⁺ → Mg²⁺ + Fe, há um átomo de cada elemento em cada lado, mas a carga passa de +3 para +2. Com a regra das cargas, cada magnésio cede 2 elétrons e cada ferro recebe 3: 3 Mg + 2 Fe³⁺ → 3 Mg²⁺ + 2 Fe. Os dois lados somam +6.

A tabela compara as conferências que cada tipo de equação pede.

| Tipo de equação | Átomos | Cargas |
| --- | --- | --- |
| Molecular (substâncias neutras) | conferir | zero dos dois lados |
| Iônica | conferir | conferir a soma, com sinal |
| Semirreação | conferir | acertar com elétrons |

No método misto aplicado a íons, a **igualdade de cargas** entra no sistema como uma equação a mais.

> [!resolvido] Hipoclorito e cromito em meio básico
> **Enunciado.** Balanceie ClO⁻ + Cr(OH)₃ + OH⁻ → Cl⁻ + CrO₄²⁻ + H₂O.
> 1. Letras: a ClO⁻ + b Cr(OH)₃ + c OH⁻ → a Cl⁻ + b CrO₄²⁻ + d H₂O.
> 2. Cargas: −a − c = −a − 2b, logo c = 2b.
> 3. Hidrogênio: 3b + c = 2d, ou 5b = 2d. Faça b = 2: c = 4 e d = 5.
> 4. Oxigênio: a + 3b + c = 4b + d, ou seja, a + 10 = 13, e a = 3.
> **Resposta:** 3 ClO⁻ + 2 Cr(OH)₃ + 4 OH⁻ → 3 Cl⁻ + 2 CrO₄²⁻ + 5 H₂O. Cargas: −7 de cada lado.

> [!pegadinha] Átomos certos, carga errada
> Uma alternativa pode trazer todos os elementos iguais e a carga diferente. Ela está errada. Em questões com equações iônicas, some as cargas de cada alternativa antes de conferir os átomos: é o teste mais rápido para eliminar opções.

## Semirreações em meio ácido

O **método íon-elétron**, ou das semirreações, separa a oxidação da redução e permite incluir H₂O, H⁺ e OH⁻ que não vieram no enunciado. Uma **semirreação** mostra só uma das metades, com os elétrons escritos.

Os sete passos são:

1. Identifique quem se oxida e quem se reduz.
2. Escreva as duas semirreações.
3. Iguale os átomos que não sejam O nem H.
4. Complete o oxigênio com H₂O.
5. Complete o hidrogênio com H⁺.
6. Acerte as cargas com elétrons e multiplique as metades até igualar os elétrons.
7. Some, cancele o que se repete nos dois lados e confira.

Na redução, os elétrons entram nos **reagentes**. Na oxidação, saem nos **produtos**.

> [!resolvido] Dicromato e ferro(II)
> **Enunciado.** Balanceie em meio ácido Cr₂O₇²⁻ + Fe²⁺ → Cr³⁺ + Fe³⁺.
> 1. Redução: Cr₂O₇²⁻ → 2 Cr³⁺. Com água e H⁺: Cr₂O₇²⁻ + 14 H⁺ → 2 Cr³⁺ + 7 H₂O.
> 2. Carga à esquerda +12, à direita +6: somam-se 6 elétrons à esquerda.
>    Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ → 2 Cr³⁺ + 7 H₂O
> 3. Oxidação: Fe²⁺ → Fe³⁺ + e⁻. Multiplique por 6.
> 4. Some e cancele os elétrons.
> **Resposta:** Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 7 H₂O. Cargas: +24 e +24.

> [!resolvido] Permanganato e oxalato
> **Enunciado.** Balanceie em meio ácido MnO₄⁻ + C₂O₄²⁻ → Mn²⁺ + CO₂.
> 1. Redução: MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O.
> 2. Oxidação: C₂O₄²⁻ → 2 CO₂ + 2 e⁻.
> 3. Mínimo múltiplo comum de 5 e 2: 10. Multiplique a primeira por 2 e a segunda por 5.
> **Resposta:** 2 MnO₄⁻ + 5 C₂O₄²⁻ + 16 H⁺ → 2 Mn²⁺ + 10 CO₂ + 8 H₂O.

O gás sulfídrico, presente em redes de esgoto, também é oxidado pelo permanganato em meio ácido, com formação de enxofre sólido: MnO₄⁻ + H₂S → Mn²⁺ + S. A metade de redução é a mesma de sempre, com 5 elétrons. A de oxidação é H₂S → S + 2 H⁺ + 2 e⁻. Multiplicando por 2 e por 5, sobram 16 − 10 = 6 H⁺ do lado esquerdo: 2 MnO₄⁻ + 5 H₂S + 6 H⁺ → 2 Mn²⁺ + 5 S + 8 H₂O. A carga é +4 nos dois lados.

Para voltar à forma molecular, junte a cada íon o seu contraíon, em quantidades iguais nos dois lados. É assim que o íon permanganato vira KMnO₄ e que o H⁺ vira o ácido usado.

> [!resolvido] Permanganato e água oxigenada em ácido sulfúrico
> **Enunciado.** Balanceie KMnO₄ + H₂O₂ + H₂SO₄ → K₂SO₄ + MnSO₄ + H₂O + O₂.
> 1. Redução: MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O.
> 2. Oxidação: H₂O₂ → O₂ + 2 H⁺ + 2 e⁻.
> 3. Multiplicando por 2 e por 5 e somando: 2 MnO₄⁻ + 5 H₂O₂ + 6 H⁺ → 2 Mn²⁺ + 5 O₂ + 8 H₂O.
> 4. Os 6 H⁺ vêm de 3 H₂SO₄. Com 2 K⁺ formam-se 1 K₂SO₄, e os outros 2 sulfatos vão para 2 MnSO₄.
> **Resposta:** 2 KMnO₄ + 5 H₂O₂ + 3 H₂SO₄ → K₂SO₄ + 2 MnSO₄ + 8 H₂O + 5 O₂.

Neste caso a água oxigenada age como **redutor**, embora seja conhecida como oxidante. Diante de um oxidante mais forte, o oxigênio dela passa de −1 a 0.

## Semirreações em meio básico

Em meio básico não há H⁺ livre em quantidade relevante, e a equação final deve mostrar OH⁻ e H₂O. O caminho mais seguro é resolver como se o meio fosse ácido e, no fim, **neutralizar**:

1. Balanceie por completo com H⁺.
2. Some aos dois lados tantos OH⁻ quantos forem os H⁺.
3. Troque cada par H⁺ + OH⁻ por H₂O.
4. Cancele as moléculas de água repetidas e confira átomos e cargas.

> [!resolvido] Permanganato e iodeto em meio básico
> **Enunciado.** Balanceie MnO₄⁻ + I⁻ → MnO₂ + I₂ em meio básico.
> 1. Redução: MnO₄⁻ + 4 H⁺ + 3 e⁻ → MnO₂ + 2 H₂O.
> 2. Oxidação: 2 I⁻ → I₂ + 2 e⁻.
> 3. Multiplique por 2 e por 3: 2 MnO₄⁻ + 6 I⁻ + 8 H⁺ → 2 MnO₂ + 3 I₂ + 4 H₂O.
> 4. Some 8 OH⁻ dos dois lados. À esquerda formam-se 8 H₂O; cancelando 4, restam 4.
> **Resposta:** 2 MnO₄⁻ + 6 I⁻ + 4 H₂O → 2 MnO₂ + 3 I₂ + 8 OH⁻. Cargas: −8 de cada lado.

O alumínio em meio alcalino é um redutor tão forte que leva o nitrato até a amônia: Al + NO₃⁻ → [Al(OH)₄]⁻ + NH₃. Primeiro, em meio ácido provisório, a oxidação fica Al + 4 H₂O → [Al(OH)₄]⁻ + 4 H⁺ + 3 e⁻, e a redução, NO₃⁻ + 9 H⁺ + 8 e⁻ → NH₃ + 3 H₂O. O menor múltiplo de 3 e 8 é 24, o que pede 8 vezes a primeira e 3 vezes a segunda. A soma deixa 5 H⁺ nos produtos. Acrescentando 5 OH⁻ aos dois lados e cancelando a água, chega-se a:

    8 Al + 3 NO₃⁻ + 5 OH⁻ + 18 H₂O → 8 [Al(OH)₄]⁻ + 3 NH₃

A carga total é −8 em cada lado, e há 32 oxigênios em cada um.

Outro caso frequente é o do hidróxido de cromo(III) oxidado por água oxigenada, que produz o cromato amarelo: 2 Cr(OH)₃ + 3 H₂O₂ + 4 OH⁻ → 2 CrO₄²⁻ + 8 H₂O. O cromo passa de +3 a +6 e cede 6 elétrons no total; as três moléculas de peróxido recebem 2 cada uma.

A tabela resume a diferença entre os dois meios.

| Etapa | Meio ácido | Meio básico |
| --- | --- | --- |
| Falta oxigênio | acrescentar H₂O | acrescentar H₂O (e neutralizar no fim) |
| Falta hidrogênio | acrescentar H⁺ | H⁺ provisório, trocado por H₂O com OH⁻ |
| Equação final mostra | H⁺ e H₂O | OH⁻ e H₂O |

> [!atencao] O meio vem no enunciado
> Um ácido entre os reagentes indica meio ácido; uma base forte, meio básico. Se nada permitir deduzir, o enunciado precisa informar. O mesmo oxidante pode gerar produtos diferentes: o permanganato costuma formar Mn²⁺ em meio ácido e MnO₂ em meio neutro ou fracamente básico.

### Desproporcionamento pelas semirreações

O iodo em solução básica quente forma iodeto e iodato: I₂ → I⁻ + IO₃⁻. A mesma substância alimenta as duas metades. A redução é I₂ + 2 e⁻ → 2 I⁻. A oxidação, já com água e H⁺ provisórios, é I₂ + 6 H₂O → 2 IO₃⁻ + 12 H⁺ + 10 e⁻. Para igualar os elétrons, multiplique a redução por 5 e some: 6 I₂ + 6 H₂O → 10 I⁻ + 2 IO₃⁻ + 12 H⁺. Somando 12 OH⁻ aos dois lados e cancelando a água, obtém-se 6 I₂ + 12 OH⁻ → 10 I⁻ + 2 IO₃⁻ + 6 H₂O. Todos os coeficientes são divisíveis por 2, e a forma final é:

    3 I₂ + 6 OH⁻ → 5 I⁻ + IO₃⁻ + 3 H₂O

O esquecimento dessa última divisão é muito comum, porque o iodo aparece nas duas semirreações e o fator comum só fica visível no final.

## Qual método escolher e como somar coeficientes

Todos os caminhos chegam à mesma equação. A escolha depende do que o enunciado entrega.

| Situação | Caminho mais curto |
| --- | --- |
| Poucas substâncias, índices simples | tentativas |
| Reação molecular com várias substâncias | variação do Nox |
| Quase tudo fechou, faltam dois ou três coeficientes | método misto |
| Equação iônica | cargas como equação extra |
| Faltam H₂O, H⁺ ou OH⁻ | semirreações |

A tabela abaixo serve de treino. Cubra a terceira coluna, balanceie e depois compare.

| Reação | Elétrons trocados | Equação balanceada |
| --- | --- | --- |
| Hematita e monóxido de carbono | 6 | Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂ |
| Cobre em ácido nítrico concentrado | 2 | Cu + 4 HNO₃ → Cu(NO₃)₂ + 2 NO₂ + 2 H₂O |
| Dióxido de manganês e ácido bromídrico | 2 | MnO₂ + 4 HBr → MnBr₂ + Br₂ + 2 H₂O |
| Amônia queimada sobre catalisador | 20 | 4 NH₃ + 5 O₂ → 4 NO + 6 H₂O |
| Enxofre em soda concentrada | 4 | 3 S + 6 NaOH → 2 Na₂S + Na₂SO₃ + 3 H₂O |
| Sulfeto de zinco ao ar | 12 | 2 ZnS + 3 O₂ → 2 ZnO + 2 SO₂ |

Na quarta linha, por exemplo, cada nitrogênio cede 5 elétrons, e os quatro cedem 20. Cada molécula de O₂ recebe 4, e as cinco recebem os mesmos 20.

Em prova de múltipla escolha, vale testar as alternativas. Se o coeficiente de uma substância foi dado nas opções, substitua e veja se os átomos fecham. Quando a pergunta é o coeficiente de um só participante, como o do íon permanganato, balanceie até o fim antes de responder: o valor do início do ajuste pode ainda ser multiplicado ou reduzido. A atomicidade das substâncias simples, como o 2 do Cl₂ ou do O₂, é a fonte mais comum de um fator 2 esquecido. Se estiver faltando alguma espécie no enunciado, desconfie do meio da reação e complete com água e íons.

Para a **soma dos coeficientes**, use os menores inteiros, conte os iguais a 1 e inclua todas as substâncias, mesmo a água. Em 3 P + 5 HNO₃ + 2 H₂O → 3 H₃PO₄ + 5 NO, a soma é 18.

### Os elétrons nas pilhas

A mesma contabilidade explica pilhas e baterias. Numa célula galvânica, a oxidação ocorre no **ânodo** e a redução no **cátodo**, e os elétrons percorrem o fio do primeiro para o segundo. A equação global é a soma das duas semirreações, balanceada pelo método que você acabou de ver. Por isso a carga se conserva: nenhum elétron aparece sobrando na equação final.

### Erros que custam a questão

Quatro deslizes respondem pela maior parte das alternativas erradas escolhidas. O primeiro é calcular a variação por átomo e esquecer o número de átomos da fórmula. O segundo é inverter a conta, colocando o Δ de uma espécie como coeficiente dela mesma. O terceiro é contar só os átomos que oxidam quando o mesmo elemento também permanece em um sal. O quarto é entregar a soma sem reduzir os coeficientes ao menor conjunto inteiro. Uma releitura de meio minuto, conferindo um elemento que não participou do ajuste, geralmente denuncia qualquer um deles.

> [!exemplo] Bafômetro e química de ocorrência
> Num teste antigo de álcool no ar expirado, o dicromato alaranjado oxida o etanol e se reduz a cromo(III), verde. A mudança de cor denuncia a transferência de elétrons. O etanol, que perde elétrons, é o redutor; o dicromato é o oxidante.

> [!bizu] Três conferências antes de marcar
> Átomos iguais, cargas iguais e elétrons cedidos iguais aos recebidos. Se as três passam e não há divisor comum, a equação está pronta.

## Mapa da seção

O esquema reúne a lógica do balanceamento redox.

```mermaid Lógica do balanceamento de oxirredução
flowchart TD
  A[Há mudança de Nox?] -- Não --> B[Balancear por tentativas]
  A -- Sim --> C[Elétrons cedidos = recebidos]
  C --> D[Variação do Nox]
  C --> E[Método misto]
  C --> F[Semirreações]
  F --> G[Meio ácido: H₂O e H⁺]
  F --> H[Meio básico: H₂O e OH⁻]
```

### Para fixar

- Oxidação é perda de elétrons e aumento do Nox; redução é o contrário.
- O agente redutor se oxida e o agente oxidante se reduz.
- O Δ multiplica a variação do Nox pelo número de átomos na fórmula.
- Cruzar os Δ iguala os elétrons cedidos e recebidos.
- Quando um elemento sai em dois Nox, ajuste pelo lado em que os estados estão separados.
- Equações iônicas exigem igualdade de átomos e de cargas.
- Em meio ácido, completa-se com H₂O e H⁺; em meio básico, neutraliza-se o H⁺ com OH⁻.
- A soma dos coeficientes usa os menores números inteiros.
