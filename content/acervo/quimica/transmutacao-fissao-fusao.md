---
id: "quimica/transmutacao-fissao-fusao"
titulo: "Transmutação, fissão e fusão nuclear"
objetivo: "Completar equações de transmutação, fissão e fusão e explicar a reação em cadeia, o reator nuclear e a energia liberada."
materias: ["quimica"]
base: [{"aula": "quimica/a15", "paginas": "28-40"}]
edital: ["geral:1.9a", "geral:1.9c"]
prerequisitos: ["quimica/emissoes-radioativas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-18"
fontes: ["OpenStax, Chemistry 2e, 21.2 Nuclear Equations — https://openstax.org/books/chemistry-2e/pages/21-2-nuclear-equations — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 21.4 Transmutation and Nuclear Energy — https://openstax.org/books/chemistry-2e/pages/21-4-transmutation-and-nuclear-energy — consultado em 2026-11-25"]
notas: ""
---

Além de decair sozinho, um núcleo pode ser transformado de propósito. Bombardeado por partículas, ele vira outro elemento; um núcleo pesado pode se partir em dois; núcleos leves podem se unir. Essas transformações explicam as usinas nucleares, as bombas, a energia das estrelas e a produção de elementos que não existem na natureza. Em todas, vale a conservação do número de massa e do número atômico.

> [!objetivos]
> - Completar equações de transmutação artificial com partículas e nuclídeos.
> - Distinguir fissão de fusão pelas reações e pelas condições exigidas.
> - Descrever a reação em cadeia e a função de cada parte de um reator.
> - Explicar de onde vem a energia nuclear.

## Transmutação artificial

**Transmutação** é a mudança de um nuclídeo em outro. A **natural** ocorre por decaimento espontâneo. A **artificial** acontece quando um núcleo-alvo é atingido por um projétil e forma um produto, em geral liberando outra partícula.

As partículas mais usadas aparecem na tabela, com sua notação (massa em cima, carga embaixo).

| Partícula | Notação | Massa | Carga |
| --- | --- | --- | --- |
| Alfa | ⁴₂He | 4 | +2 |
| Beta | ⁰₋₁e | 0 | −1 |
| Pósitron | ⁰₊₁e | 0 | +1 |
| Próton | ¹₁p | 1 | +1 |
| Nêutron | ¹₀n | 1 | 0 |
| Dêuteron | ²₁H | 2 | +1 |

Como o nêutron não tem carga, não é repelido pelo núcleo e é um projétil muito eficiente. Prótons e alfas precisam ser acelerados para vencer a repulsão elétrica.

### Marcos históricos

- 1919: Rutherford bombardeou nitrogênio com alfas e obteve oxigênio-17 e um próton, a primeira transmutação artificial.
- 1932: Chadwick identificou o nêutron ao bombardear berílio com alfas.
- 1934: Irène e Frédéric Joliot-Curie produziram o primeiro radioisótopo artificial, o fósforo-30, a partir de alumínio.

As equações correspondentes são:

    ¹⁴₇N + ⁴₂He → ¹⁷₈O + ¹₁H
    ⁹₄Be + ⁴₂He → ¹²₆C + ¹₀n
    ²⁷₁₃Al + ⁴₂He → ³⁰₁₅P + ¹₀n

O fósforo-30 é instável e decai emitindo um pósitron: ³⁰₁₅P → ³⁰₁₄Si + ⁰₊₁e.

> [!resolvido] Completar uma transmutação
> Em ²³Na + ²H → X + ¹H, qual é X? (Na: Z = 11)
>
> Massas: 23 + 2 = A + 1, logo A = 24. Cargas: 11 + 1 = Z + 1, logo Z = 11.
>
> X é o ²⁴₁₁Na, isótopo do próprio sódio.

> [!bizu] Duas somas
> Em qualquer equação nuclear, some separadamente os números de cima e os de baixo. A incógnita é o que falta para os dois lados fecharem.

> [!resolvido] Descobrir o projétil
> Na reação ²⁷Al (Z = 13) + X → ²⁷Mg (Z = 12) + ¹H, que projétil é X?
>
> Massas: 27 + A = 27 + 1, logo A = 1. Cargas: 13 + Z = 12 + 1, logo Z = 0.
>
> A partícula com massa 1 e carga zero é o **nêutron**.

### Para que servem os radioisótopos artificiais

A transmutação em reatores e aceleradores fornece isótopos que quase não existem na natureza. O cobalto-60, produzido pela captura de nêutrons pelo cobalto-59, é usado em radioterapia e na esterilização. O iodo-131 serve ao diagnóstico e ao tratamento da tireoide. O molibdênio-99, obtido em reatores, decai e fornece o tecnécio-99 metaestável, empregado em exames de imagem.

A equação da produção do cobalto-60 é:

    ⁵⁹₂₇Co + ¹₀n → ⁶⁰₂₇Co

### Beta, pósitron e aniquilação

A beta negativa e o pósitron têm a mesma massa e cargas opostas. O pósitron é a **antipartícula** do elétron. Quando os dois se encontram, desaparecem e viram radiação gama:

    ⁰₋₁e + ⁰₊₁e → γ + γ

### Elementos transurânicos e cisurânicos

Os elementos com Z **maior que 92** são **transurânicos**; os com Z menor são **cisurânicos**. Quase todos os transurânicos são produzidos artificialmente. O netúnio (Z = 93), obtido em 1940, foi o primeiro. O plutônio (Z = 94) é formado quando o urânio-238 captura um nêutron:

    ²³⁸U + ¹₀n → ²³⁹U
    ²³⁹U → ²³⁹Np + ⁰₋₁e
    ²³⁹Np → ²³⁹Pu + ⁰₋₁e

Há também elementos cisurânicos artificiais, como o tecnécio (Z = 43).

> [!pegadinha] Transurânico não é sinônimo de artificial
> A classificação depende do **número atômico em relação a 92**. O tecnécio é artificial, mas cisurânico. E transurânicos não duram sempre frações de segundo: o plutônio-239 tem meia-vida de cerca de 24 mil anos.

## Fissão nuclear

**Fissão** é a divisão de um núcleo **pesado** em dois núcleos médios, com liberação de nêutrons e de muita energia. Ela é provocada, em geral, pela captura de um nêutron por urânio-235 ou plutônio-239:

    ²³⁵₉₂U + ¹₀n → ¹⁴¹₅₆Ba + ⁹²₃₆Kr + 3 ¹₀n

Os fragmentos variam. Outras divisões possíveis são ⁹⁰Sr + ¹⁴⁴Xe + 2 n e ⁸⁷Br + ¹⁴⁶La + 3 n. Os produtos costumam ser radioativos e formam o **lixo nuclear**, que exige guarda por longos períodos.

A descoberta foi feita no fim da década de 1930: Hahn e Strassmann encontraram bário após bombardear urânio, e Lise Meitner e Otto Frisch explicaram o resultado como a quebra do núcleo.

> [!resolvido] Fragmento que falta
> Na fissão ²³⁵U + ¹n → ¹⁴⁰Xe (Z = 54) + X + 2 ¹n, qual é X?
>
> Massas: 236 = 140 + A + 2, logo A = 94. Cargas: 92 = 54 + Z, logo Z = 38 (estrôncio).
>
> X = ⁹⁴₃₈Sr.

O urânio-238, maioria no minério, dificilmente se divide com nêutrons lentos. Em vez disso, captura o nêutron e acaba originando plutônio-239, que é físsil. Por esse motivo, um reator também produz combustível enquanto consome urânio-235, e reatores projetados para produzir mais material físsil do que gastam são chamados **regeneradores**.

As bombas de fissão usadas em 1945 ilustram os dois combustíveis: a de Hiroshima empregava urânio e a de Nagasaki, plutônio.

### Reação em cadeia e massa crítica

Cada fissão libera dois ou três nêutrons, que podem provocar novas fissões: é a **reação em cadeia**. O esquema mostra as duas primeiras gerações.

```mermaid Propagação da reação em cadeia
flowchart LR
  A[Nêutron] --> B[Fissão de U-235]
  B --> C[Fragmentos e energia]
  B --> D[Nêutron 1]
  B --> E[Nêutron 2]
  D --> F[Nova fissão]
  E --> G[Nova fissão]
```

Para a cadeia se sustentar, é preciso que, em média, pelo menos um nêutron de cada fissão cause outra. A quantidade mínima de material físsil que garante isso é a **massa crítica**. Com menos que ela (massa subcrítica), muitos nêutrons escapam e a reação para. Em massa supercrítica, as fissões se multiplicam: é o que ocorre em uma bomba.

O urânio natural tem cerca de **0,7%** de urânio-235; o restante é quase todo urânio-238. O **enriquecimento** aumenta a fração do isótopo 235. Reatores comuns usam cerca de 3% a 5%; armas exigem teor muito superior.

Pode-se resumir o regime de um sistema pelo número médio de nêutrons de uma geração que causam fissão na seguinte:

| Fissões geradas por fissão | Regime | Efeito |
| --- | --- | --- |
| menos de uma | subcrítico | a reação se extingue |
| uma | crítico | potência constante |
| mais de uma | supercrítico | potência crescente |

Um reator em operação estável trabalha no regime crítico, e as barras de controle ajustam o número de nêutrons para mantê-lo ali.

### O reator nuclear

Em um **reator**, a cadeia é mantida **controlada**. A tabela traz cada componente e sua função.

| Componente | Função |
| --- | --- |
| Combustível | urânio enriquecido ou plutônio, fonte das fissões |
| Moderador | água, água pesada ou grafita: desacelera os nêutrons |
| Barras de controle | boro, cádmio ou háfnio: absorvem nêutrons |
| Refrigerante | retira o calor e o leva ao gerador de vapor |
| Contenção | aço e concreto contra radiação e vazamentos |

Nêutrons lentos são capturados com mais facilidade pelo urânio-235; por isso o moderador ajuda a cadeia. As barras de controle, ao contrário, retiram nêutrons: quanto mais inseridas, menos fissões. O calor produz vapor, que move turbinas ligadas a geradores. As usinas de Angra dos Reis funcionam assim.

> [!pegadinha] Moderador não é barra de controle
> O **moderador** reduz a **velocidade** dos nêutrons e favorece a fissão. A **barra de controle** **absorve** nêutrons e freia a cadeia. Trocar os dois é o erro clássico. Um reator também não explode como uma bomba nuclear, porque o combustível tem baixo teor de ²³⁵U.

### Vantagens e riscos da energia nuclear

Uma usina de fissão não queima combustível fóssil e, em operação normal, quase não emite gás carbônico. O gasto de combustível é muito pequeno diante da energia obtida. Em contrapartida, os resíduos são radioativos por longos períodos, e acidentes podem liberar material no ambiente. Após desligado, o reator continua produzindo calor pelo decaimento dos fragmentos, de modo que a refrigeração precisa continuar.

## Fusão nuclear

**Fusão** é a união de núcleos **leves**, formando um núcleo maior e liberando muita energia. O exemplo mais estudado usa dois isótopos do hidrogênio, o deutério (²H) e o trítio (³H):

    ²₁H + ³₁H → ⁴₂He + ¹₀n

Outras reações possíveis são ²H + ²H → ³He + n e ²H + ²H → ³H + ¹H.

Para fundir, os núcleos precisam vencer a repulsão entre prótons. Isso exige temperaturas de **milhões de graus** (da ordem de 15 milhões de kelvin ou mais), em que a matéria está na forma de **plasma**. O Sol é formado principalmente por hidrogênio e hélio. Em seu núcleo, a pressão e a temperatura permitem converter hidrogênio em hélio, de modo global:

    4 ¹₁H → ⁴₂He + 2 ⁰₊₁e + energia

Na Terra, a bomba de hidrogênio usa a explosão de uma bomba de fissão para atingir essas condições. A fusão controlada está em pesquisa, em equipamentos como o **tokamak**, que confina o plasma com campos magnéticos.

Os produtos da fusão são, em geral, menos problemáticos que os da fissão, e o deutério existe na água. O obstáculo é manter a reação com ganho líquido de energia.

## De onde vem a energia

Em uma reação nuclear, a massa dos produtos é um pouco **menor** que a dos reagentes. A diferença, o **defeito de massa**, converte-se em energia pela relação de Einstein:

    E = Δm · c²

Com c ≈ 3,0 × 10⁸ m/s. Como c² é enorme, uma pequena massa produz energia gigantesca, muito maior que a de qualquer reação química. A mesma ideia explica a **energia de ligação**, a energia necessária para separar o núcleo em seus núcleons. Os núcleos de massa intermediária, perto do ferro, são os mais fortemente ligados por núcleon: por isso há ganho ao partir núcleos muito pesados e ao unir núcleos muito leves.

> [!resolvido] Energia de 1 mg
> Que energia corresponde a um defeito de massa de 1,0 mg?
>
> Δm = 1,0 mg = 1,0 × 10⁻⁶ kg.
>
>     E = 1,0 × 10⁻⁶ · (3,0 × 10⁸)² = 9,0 × 10¹⁰ J
>
> Para comparar, queimar 1 kg de um combustível comum libera algo da ordem de 10⁷ J.

> [!resolvido] Urânio contra combustível fóssil
> A fissão de 1,0 g de ²³⁵U libera cerca de 8,0 × 10¹⁰ J; um combustível comum libera 4,0 × 10⁴ J por grama. Que massa do combustível equivale ao grama de urânio?
>
>     m = 8,0 × 10¹⁰ / 4,0 × 10⁴ = 2,0 × 10⁶ g = 2 toneladas

## Mapa da seção

A tabela compara os dois grandes processos.

| Aspecto | Fissão | Fusão |
| --- | --- | --- |
| O que ocorre | núcleo pesado se divide | núcleos leves se unem |
| Exemplos | U-235, Pu-239 | isótopos do hidrogênio |
| Início | nêutron | temperatura altíssima |
| Aplicação | usinas e bombas atômicas | Sol, bomba de hidrogênio |
| Resíduos | muitos radioativos | em geral menores |

### Para fixar

- Em equações nucleares conservam-se a soma dos números de massa e a dos números atômicos.
- A primeira transmutação artificial foi a do nitrogênio em oxigênio-17, por Rutherford, em 1919.
- Transurânicos têm Z maior que 92; cisurânicos, menor.
- Fissão divide núcleos pesados e libera nêutrons que sustentam a cadeia.
- Massa crítica é a menor quantidade que mantém a reação em cadeia.
- O moderador desacelera nêutrons; as barras de controle os absorvem.
- Fusão une núcleos leves e exige temperaturas de milhões de graus.
- A energia nuclear vem do defeito de massa, E = Δm·c².
