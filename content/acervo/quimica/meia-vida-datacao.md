---
id: "quimica/meia-vida-datacao"
titulo: "Cinética radioativa, meia-vida e datação"
objetivo: "Calcular quantidades restantes, tempos e meias-vidas no decaimento radioativo e aplicá-los à datação e às famílias radioativas."
materias: ["quimica"]
base: [{"aula": "quimica/a15", "paginas": "17-27"}]
edital: ["geral:1.9a"]
prerequisitos: ["quimica/emissoes-radioativas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-18"
fontes: ["OpenStax, Chemistry 2e, 21.3 Radioactive Decay — https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 21.6 Biological Effects of Radiation — https://openstax.org/books/chemistry-2e/pages/21-6-biological-effects-of-radiation — consultado em 2026-11-25"]
notas: ""
---

Um núcleo radioativo decai ao acaso: não há como prever quando um átomo específico vai emitir. Em uma amostra com bilhões de átomos, porém, o comportamento médio é rigorosamente regular, e a cada intervalo fixo metade dos núcleos presentes se transforma. Esse intervalo é a meia-vida, base dos cálculos de atividade, da datação de objetos antigos e do controle de fontes.

Convém relembrar que a emissão alfa reduz o número de massa em 4 e o número atômico em 2, enquanto a beta negativa mantém a massa e aumenta o número atômico em 1.

> [!objetivos]
> - Relacionar atividade, quantidade de núcleos e constante de decaimento.
> - Calcular massa, fração ou atividade restante após várias meias-vidas.
> - Determinar a idade de uma amostra ou a meia-vida a partir de dados.
> - Explicar a datação pelo carbono-14 e as famílias radioativas naturais.

## Velocidade do decaimento

A **atividade** de uma amostra é o número de desintegrações por unidade de tempo. Ela é proporcional à quantidade de núcleos radioativos presentes:

    atividade = λ · N

Aqui N é o número de núcleos e λ é a **constante de decaimento**, característica de cada nuclídeo. Mais núcleos presentes, mais emissões por segundo. À medida que a amostra se desintegra, N cai e a atividade cai na mesma proporção.

A unidade do Sistema Internacional é o **becquerel** (Bq): uma desintegração por segundo. A unidade antiga, o **curie** (Ci), vale 3,7 × 10¹⁰ Bq.

A **velocidade média** de desintegração em um intervalo é a variação do número de núcleos dividida pelo tempo, Δn/Δt, em módulo. Se uma amostra perde 600 núcleos radioativos em 2 minutos, a velocidade média é de 300 núcleos por minuto.

A meia-vida é própria do nuclídeo. Em condições comuns, não depende da massa da amostra, da temperatura, da pressão nem do composto em que o átomo se encontra.

## Meia-vida

**Meia-vida** (t½, ou período de semidesintegração) corresponde ao intervalo em que **metade** dos átomos radioativos presentes se desintegra. Depois de uma meia-vida resta metade; depois de duas, um quarto; depois de três, um oitavo.

    quantidade restante = quantidade inicial / 2ˣ

Nessa fórmula, x é o número de meias-vidas, igual ao tempo decorrido dividido por t½. A mesma regra vale para massa do radioisótopo, número de núcleos, atividade ou contagens do detector.

A tabela mostra como a fração restante evolui.

| Meias-vidas | Fração restante | Percentual restante | Percentual decaído |
| --- | --- | --- | --- |
| 0 | 1 | 100% | 0% |
| 1 | 1/2 | 50% | 50% |
| 2 | 1/4 | 25% | 75% |
| 3 | 1/8 | 12,5% | 87,5% |
| 4 | 1/16 | 6,25% | 93,75% |
| 5 | 1/32 | 3,125% | 96,875% |

O gráfico tem forma de curva exponencial decrescente, que se aproxima de zero sem chegar a ele.

```grafico Decaimento exponencial ao longo das meias-vidas
{"tipo": "funcao", "titulo": "Fração restante (%)", "eixoX": "número de meias-vidas", "eixoY": "% restante", "dominio": [0, 6], "funcoes": [{"expr": "100*0.5**x", "rotulo": "100/2ˣ"}], "pontos": [{"x": 1, "y": 50, "rotulo": "50%"}, {"x": 2, "y": 25, "rotulo": "25%"}, {"x": 3, "y": 12.5, "rotulo": "12,5%"}]}
```

> [!pegadinha] Duas meias-vidas não zeram a amostra
> Após duas meias-vidas restam 25%, e não zero. Também não se perde a mesma massa a cada período: a quantidade que decai cai pela metade a cada passo.

As meias-vidas variam enormemente entre os nuclídeos, como mostram alguns exemplos.

| Radioisótopo | Meia-vida aproximada | Uso ou origem |
| --- | --- | --- |
| Tecnécio-99 metaestável | 6 horas | exames médicos |
| Radônio-222 | 3,8 dias | gás do solo |
| Iodo-131 | 8 dias | tireoide |
| Cobalto-60 | 5,3 anos | radioterapia e indústria |
| Césio-137 | 30 anos | fontes industriais e médicas |
| Carbono-14 | 5730 anos | datação |
| Urânio-238 | 4,5 bilhões de anos | datação de rochas |

> [!resolvido] Massa restante
> Uma fonte tem 64 mg de um radioisótopo de meia-vida de 8 dias. Quanto resta após 40 dias? Quanto decaiu?
>
> x = 40 / 8 = 5 meias-vidas.
>
>     restante = 64 / 2⁵ = 64 / 32 = 2 mg
>
> Decaíram 62 mg.

> [!resolvido] Meia-vida a partir de contagens
> Um detector registra 4800 contagens por minuto. Depois de 18 horas, registra 600. Qual é a meia-vida?
>
> A razão é 4800/600 = 8 = 2³, logo passaram 3 meias-vidas.
>
>     t½ = 18 / 3 = 6 horas
>
> Desconte antes a radiação de fundo, quando o enunciado a informar.

### Como ler uma curva de decaimento

Em um gráfico de massa por tempo, procure o instante em que a massa cai à metade do valor inicial: esse tempo é a meia-vida. Confira com o instante em que chega a um quarto, que deve valer o dobro. Se uma curva começa em 80 g, passa por 40 g aos 15 min e por 20 g aos 30 min, a meia-vida é de 15 minutos, e aos 60 min restarão 5 g.

Quando o enunciado perguntar quanto **decaiu**, subtraia o que resta do que havia no início. A parte decaída não some: transforma-se no núcleo filho, de modo que a massa total da amostra quase não muda.

### Meia-vida e escolha do radioisótopo

A meia-vida decide o emprego de cada fonte. Em exames, convém um valor curto, para que a atividade no corpo desapareça logo: o tecnécio-99 metaestável, com 6 horas, é muito usado. Em fontes industriais que precisam durar anos, usam-se meias-vidas longas, como a do cobalto-60. Resíduos de meia-vida muito longa exigem armazenamento por períodos enormes.

Uma regra prática: após dez meias-vidas, a atividade cai a menos de um milésimo da inicial (1/2¹⁰ = 1/1024).

### Quando a razão não é potência de 2

Se a fração restante não é uma potência exata de 1/2, usa-se logaritmo:

    x = log(inicial / restante) / log 2

Com log 2 ≈ 0,30. O tempo é t = x · t½.

> [!resolvido] Tempo com logaritmo
> Restam 10% de um material de meia-vida de 30 anos. Quanto tempo passou? (log 2 = 0,30)
>
> inicial/restante = 10, e log 10 = 1.
>
>     x = 1 / 0,30 ≈ 3,33
>     t = 3,33 · 30 ≈ 100 anos

A forma exponencial equivalente é N = N₀·e^(−λt), com a relação entre constante e meia-vida:

    t½ = ln 2 / λ ≈ 0,693 / λ

### Vida média

A **vida média** (τ) é o tempo **médio** que um núcleo demora para se desintegrar, considerando todos os núcleos da amostra. Vale τ = 1/λ = t½ / ln 2, ou cerca de 1,44 · t½. Ela é maior que a meia-vida, porque alguns núcleos sobrevivem por muito tempo e puxam a média para cima.

Uma fonte de cobalto-60 com atividade de 80 MBq é guardada em um depósito. Em 10,6 anos, duas meias-vidas, restarão 20 MBq. O material continua perigoso e deve permanecer controlado.

## Datação por radioisótopos

### Carbono-14

Na alta atmosfera, nêutrons produzidos pelos raios cósmicos atingem o nitrogênio e formam carbono-14:

    ¹⁴₇N + ¹₀n → ¹⁴₆C + ¹₁H

O ¹⁴C se combina com oxigênio, forma CO₂ e entra na fotossíntese e nas cadeias alimentares. Enquanto o organismo está vivo, repõe o isótopo, e a proporção entre ¹⁴C e ¹²C se mantém quase igual à do ambiente. **Ao morrer, cessa a reposição.** O ¹⁴C passa a diminuir por decaimento beta:

    ¹⁴₆C → ¹⁴₇N + ⁰₋₁β

A comparação entre o teor atual e o de um organismo vivo dá a idade. A meia-vida usada é de cerca de **5730 anos**; alguns enunciados arredondam para 5600 ou 5700, e vale o valor dado.

O método só serve para materiais que já foram vivos, como madeira, osso, tecido e conchas, o que inclui artefatos feitos deles e muitos fósseis recentes. Um fóssil que virou pedra já não conserva o carbono original. É confiável até cerca de 30 mil anos e alcança no máximo perto de 50 mil anos, porque depois o ¹⁴C restante é pequeno demais para medir. Hoje a medida costuma ser feita por espectrometria de massas.

> [!resolvido] Idade de um achado
> Um pedaço de madeira de um sítio do litoral pernambucano contém 25% do ¹⁴C de uma árvore viva. Qual é sua idade? (t½ = 5730 anos)
>
> 25% = (1/2)², portanto passaram 2 meias-vidas.
>
>     idade = 2 · 5730 = 11 460 anos

A datação por ¹⁴C parte de uma hipótese: a proporção do isótopo na atmosfera, na época em que o ser vivia, era conhecida. Os laboratórios corrigem as pequenas variações dessa proporção com curvas de calibração. Fósseis em que a matéria orgânica foi substituída por minerais não podem ser datados dessa forma.

> [!resolvido] Datação por emissões
> Um organismo vivo apresenta 14 emissões beta por minuto em cada grama de carbono. Uma amostra de 20 g de carbono de um achado emite 70 por minuto. Qual é a idade? (t½ = 5730 anos)
>
> Emissão inicial esperada: 20 · 14 = 280 por minuto.
>
> Razão: 280/70 = 4 = 2², logo 2 meias-vidas.
>
>     idade = 2 · 5730 = 11 460 anos

> [!pegadinha] Rocha não se data com carbono
> Para rochas de milhões ou bilhões de anos, o ¹⁴C não serve. Usam-se pares de meia-vida muito longa, como urânio-238 e chumbo-206, em que a razão entre pai e filho indica a idade.

## Famílias radioativas

O filho de um decaimento pode ser radioativo, e o processo se repete até surgir um nuclídeo **estável**. A sequência é uma **família** ou **série radioativa**. Na natureza há três grandes séries, todas terminando em um isótopo do chumbo (Z = 82).

| Série | Núcleo inicial | Núcleo final |
| --- | --- | --- |
| do urânio | ²³⁸U | ²⁰⁶Pb |
| do actínio | ²³⁵U | ²⁰⁷Pb |
| do tório | ²³²Th | ²⁰⁸Pb |

A do actínio começa no urânio-235 e leva o nome de um dos elementos intermediários. Há ainda a série do netúnio, formada artificialmente e praticamente inexistente hoje na natureza.

Os primeiros passos da série do urânio mostram a alternância de emissões:

    ²³⁸U → ²³⁴Th → ²³⁴Pa → ²³⁴U → ²³⁰Th → ²²⁶Ra → ²²²Rn

O primeiro passo é alfa, os dois seguintes são beta, e os três últimos são alfa. O radônio, gás que sai do solo, é um membro dessa sequência e prossegue decaindo até o chumbo-206.

Como o número de massa muda só nas emissões alfa, e sempre de 4 em 4, todos os nuclídeos de uma série deixam o mesmo resto quando A é dividido por 4.

> [!resolvido] Contar alfas e betas
> Na série do actínio, ²³⁵U (Z = 92) chega a ²⁰⁷Pb (Z = 82). Quantas partículas alfa e beta são emitidas?
>
> A variação de massa vem só das alfas: (235 − 207)/4 = 7 alfas.
>
> Depois de 7 alfas, Z seria 92 − 14 = 78. Para chegar a 82, faltam 4 unidades, ou seja, 4 betas.
>
> Resposta: 7 alfa e 4 beta.

Em série radioativa, calcule primeiro as alfas pela diferença de A dividida por 4. Só depois acerte Z com as betas.

## Mapa da seção

O fluxo organiza a resolução de questões de meia-vida.

```mermaid Roteiro para problemas de meia-vida
flowchart TD
  A[Dados: inicial, final, tempo] --> B[Razão inicial por final]
  B --> C{É potência de 2?}
  C -->|sim| D[Expoente é x]
  C -->|não| E[x pelo logaritmo]
  D --> F[Tempo = x vezes meia-vida]
  E --> F
```

### Para fixar

- A atividade é proporcional ao número de núcleos radioativos presentes.
- Meia-vida é o tempo em que metade dos núcleos decai, qualquer que seja a quantidade inicial.
- Após x meias-vidas resta a fração 1/2ˣ.
- Em condições comuns, temperatura, pressão e ligação química não alteram a meia-vida.
- A vida média é maior que a meia-vida, cerca de 1,44 vez.
- O ¹⁴C data materiais que foram vivos, até cerca de 50 mil anos.
- As séries naturais terminam em ²⁰⁶Pb, ²⁰⁷Pb e ²⁰⁸Pb.
- Em uma série, as alfas saem da variação de A e as betas do ajuste de Z.
