---
id: "quimica/velocidade-ordem-reacao"
titulo: "Velocidade e ordem de reação"
objetivo: "Calcular velocidades médias, determinar a lei de velocidade por dados experimentais e usar o tempo de meia-vida."
materias: ["quimica"]
base: [{"aula": "quimica/a13", "paginas": "3-18"}]
edital: ["geral:2.3"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 12.3 Rate Laws — https://openstax.org/books/chemistry-2e/pages/12-3-rate-laws — consultado em 2026-11-25", "OpenStax Chemistry 2e, 12.4 Integrated Rate Laws — https://openstax.org/books/chemistry-2e/pages/12-4-integrated-rate-laws — consultado em 2026-11-25"]
notas: "Cerca de 50% da referência (o material-base é longo em comentários de questões). Aviso de cobertura por números de exercícios do texto-base."
---

Uma explosão consome reagentes em fração de segundo, enquanto a ferrugem leva meses para aparecer. A **cinética química** estuda a rapidez das reações e o que a controla. Ela orienta desde a conservação de alimentos até a prevenção de incêndios. A termodinâmica diz se uma reação libera energia e até onde ela vai; a cinética diz em quanto tempo.

> [!objetivos]
> - Calcular a velocidade média de consumo e de formação e relacioná-la aos coeficientes.
> - Reconhecer a velocidade instantânea num gráfico.
> - Determinar ordens de reação, a lei de velocidade e a constante k a partir de experimentos.
> - Distinguir os comportamentos de ordem zero, primeira e segunda ordem.
> - Usar o tempo de meia-vida em reações de primeira ordem.

## Velocidade de uma reação

### Como se acompanha uma reação

Para medir a rapidez é preciso observar algo que mude com o tempo. Há sinais **macroscópicos**, visíveis ou mensuráveis na amostra: cor que desaparece, massa que diminui quando um gás escapa, volume de gás recolhido, pH, condutividade ou absorbância num espectrofotômetro. No nível **microscópico**, interessa saber quais partículas se encontram e por quais etapas a reação passa, o **mecanismo**.

A escolha do sinal depende do sistema. Numa reação que consome um reagente colorido, acompanha-se o desbotamento. Numa que libera gás em frasco aberto, a balança registra a perda de massa.

A velocidade, medida pelos sinais macroscópicos, é o que permite levantar hipóteses sobre o mecanismo. Já a posição do equilíbrio, quando existe, não informa nada sobre o tempo necessário para alcançá-lo. Nele, as velocidades direta e inversa se igualam e as concentrações param de variar.

### Velocidade média

A **velocidade média** é a variação da concentração (ou da quantidade) de uma substância dividida pelo intervalo de tempo. Os colchetes indicam concentração em mol/L.

    v média = Δ[X] / Δt

Os **reagentes** são consumidos, e sua variação é negativa. Por isso se coloca um sinal de menos, para a velocidade ficar positiva:

    consumo de reagente: v = −Δ[R] / Δt
    formação de produto: v = +Δ[P] / Δt

A unidade usual é mol/(L·s), mas também podem aparecer mol/min, g/h ou L/s de gás. Basta que o enunciado seja coerente.

### O papel dos coeficientes

Na reação genérica a A + b B → c C + d D, as velocidades de cada substância seguem os coeficientes. A **velocidade da reação**, única, é obtida dividindo cada uma pelo seu coeficiente:

    v = −(1/a)·Δ[A]/Δt = −(1/b)·Δ[B]/Δt = (1/c)·Δ[C]/Δt = (1/d)·Δ[D]/Δt

> [!resolvido] Decomposição do N₂O₅
> **Enunciado:** na reação 2 N₂O₅ → 4 NO₂ + O₂, a concentração do N₂O₅ cai de 0,80 para 0,50 mol/L em 100 s. Calcule a velocidade de consumo, a velocidade da reação e a de formação de cada produto.
>
> **Raciocínio:** consumo do N₂O₅: 0,30 / 100 = 3,0 × 10⁻³ mol/(L·s). Velocidade da reação: dividir por 2. NO₂ forma-se no dobro do ritmo do consumo (4 para 2), e O₂, na metade.
>
> **Resposta:** consumo 3,0 × 10⁻³; reação 1,5 × 10⁻³; NO₂ 6,0 × 10⁻³; O₂ 1,5 × 10⁻³ mol/(L·s).

> [!pegadinha] Velocidade "da reação" ou "da substância"
> Em 2 N₂O₅ → 4 NO₂ + O₂, as três substâncias mudam em ritmos diferentes. Leia se o enunciado pede a velocidade de uma espécie ou a da reação, que divide pelo coeficiente.

Dados em quantidade de matéria funcionam do mesmo modo. Se a queima completa de octano forma 48 mol de CO₂ em 60 min, como cada mol de C₈H₁₈ gera 8 mol de CO₂, consomem-se 6 mol de octano: 0,10 mol/min.

### Velocidade instantânea

Em geral, a velocidade **diminui** com o tempo, porque os reagentes se esgotam. A velocidade média esconde essa variação. A **velocidade instantânea** é a de um momento: corresponde à **inclinação da reta tangente** à curva de concentração naquele tempo. A velocidade no instante zero é a **velocidade inicial**.

Para estimá-la, traça-se a tangente, escolhem-se dois pontos sobre ela e calcula-se a variação de concentração dividida pela de tempo, isto é, o cateto vertical dividido pelo horizontal do triângulo desenhado sob a reta. Se a tangente passa por (100 s; 0,60 mol/L) e (300 s; 0,20 mol/L), a velocidade de consumo ali é 0,40 / 200 = 2,0 × 10⁻³ mol/(L·s).

O gráfico mostra o reagente caindo e o produto surgindo numa reação 1:1.

```grafico Concentrações de reagente e produto ao longo do tempo
{"tipo": "linhas", "titulo": "Reação R → P (dados ilustrativos)", "eixoX": "tempo (min)", "eixoY": "concentração (mol/L)", "series": [{"rotulo": "R", "x": [0, 10, 20, 30, 40], "y": [1.0, 0.5, 0.25, 0.125, 0.0625]}, {"rotulo": "P", "x": [0, 10, 20, 30, 40], "y": [0, 0.5, 0.75, 0.875, 0.9375]}]}
```

## Lei de velocidade e ordem

### A equação da velocidade

Experimentos mostram que a velocidade depende das concentrações. Essa relação é a **lei de velocidade**:

    v = k · [A]ᵃ · [B]ᵇ

Os termos significam:

- **k**: constante de velocidade, que depende da reação, da temperatura e do catalisador, mas **não** das concentrações;
- **a** e **b**: **ordens parciais** em relação a A e a B;
- **a + b**: **ordem global**.

As ordens são **determinadas experimentalmente**. Elas não precisam coincidir com os coeficientes da equação global. Só numa reação **elementar**, que ocorre em uma única etapa, os expoentes são os próprios coeficientes. Não confunda essa k com a constante de equilíbrio K.

> [!atencao] Coeficiente não é expoente
> Sem a informação de que a reação é elementar, não use os coeficientes como expoentes. Procure os dados experimentais.

### O significado das ordens

A tabela mostra o que acontece com a velocidade quando se mexe na concentração de um reagente.

| Ordem em A | Dobrar [A] | Triplicar [A] |
| --- | --- | --- |
| 0 | não muda | não muda |
| 1 | dobra | triplica |
| 2 | quadruplica | multiplica por 9 |
| −1 | cai à metade | cai a um terço |
| 1/2 | multiplica por cerca de 1,41 | multiplica por cerca de 1,73 |

Ordem **zero** indica velocidade independente da concentração daquele reagente: v = k. Isso ocorre, por exemplo, quando uma enzima ou uma superfície está saturada. A eliminação do etanol pelo fígado é aproximadamente de ordem zero: a concentração no sangue cai quantidade quase igual a cada hora. Ordens fracionárias e negativas existem. Ordem negativa significa que aumentar aquela espécie, às vezes um produto, **freia** a reação.

Nos gráficos de velocidade contra concentração, a ordem zero é uma reta horizontal, a primeira ordem uma reta que passa pela origem e a segunda uma parábola.

```grafico Velocidade em função da concentração para três ordens
{"tipo": "funcao", "titulo": "v em função de [A] com k = 1", "eixoX": "[A]", "eixoY": "v", "dominio": [0, 2], "funcoes": [{"expr": "1", "rotulo": "ordem 0"}, {"expr": "x", "rotulo": "ordem 1"}, {"expr": "x**2", "rotulo": "ordem 2"}]}
```

### Método das velocidades iniciais

Para descobrir as ordens, fazem-se experimentos em que **só uma concentração muda** de cada vez, e compara-se a velocidade inicial. Se [A] é multiplicada por f e a velocidade por g, então fᵃ = g.

> [!resolvido] Três experimentos
> **Enunciado:** para A + B → produtos, a uma mesma temperatura, mediram-se, em mol/L e mol/(L·s):
>
> | Experimento | [A] | [B] | Velocidade inicial |
> | --- | --- | --- | --- |
> | 1 | 0,10 | 0,10 | 2,0 × 10⁻³ |
> | 2 | 0,20 | 0,10 | 8,0 × 10⁻³ |
> | 3 | 0,10 | 0,30 | 6,0 × 10⁻³ |
>
> **Raciocínio:** de 1 para 2, só [A] dobra e v quadruplica: 2ᵃ = 4, a = 2. De 1 para 3, só [B] triplica e v triplica: b = 1. Do experimento 1: k = 2,0 × 10⁻³ / (0,10² × 0,10).
>
> **Resposta:** v = k[A]²[B], ordem global 3, k = 2,0 L²/(mol²·s).

Quando nenhum par de experimentos isola uma espécie, usa-se a ordem já descoberta para corrigir o efeito da primeira. Se a razão não der um número redondo, aplica-se logaritmo: a = log g / log f. Pequenas diferenças experimentais são normais: uma velocidade 2,9 vezes maior ao triplicar a concentração indica ordem 1.

> [!bizu] Divida os experimentos
> Escreva a razão v₂/v₁ e cancele o que ficou igual. Sobra (razão das concentrações) elevada à ordem.

### Unidades da constante

A unidade de k depende da ordem global, porque a velocidade sempre tem unidade mol/(L·s). A tabela resume.

| Ordem global | Unidade de k |
| --- | --- |
| 0 | mol/(L·s) |
| 1 | 1/s |
| 2 | L/(mol·s) |
| 3 | L²/(mol²·s) |

Reconhecer a unidade permite descobrir a ordem global sem tabela de experimentos: uma constante em s⁻¹ indica primeira ordem.

> [!resolvido] Lei com três espécies
> **Enunciado:** para BrO₃⁻ + 5 Br⁻ + 6 H⁺ → 3 Br₂ + 3 H₂O, observou-se que dobrar [BrO₃⁻] dobra a velocidade, triplicar [Br⁻] triplica e dobrar [H⁺] quadruplica. Com todas as concentrações em 0,20 mol/L, v = 1,92 × 10⁻² mol/(L·s). Obtenha a lei e k.
>
> **Raciocínio:** ordens 1, 1 e 2 (2² = 4). v = k[BrO₃⁻][Br⁻][H⁺]². O produto das concentrações é 0,20 × 0,20 × 0,040 = 1,6 × 10⁻³. k = 1,92 × 10⁻² / 1,6 × 10⁻³.
>
> **Resposta:** k = 12 L³/(mol³·s). A ordem global é 4, apesar de os coeficientes somarem 12.

## Comportamento no tempo e meia-vida

### Ordem zero e primeira ordem

Na **ordem zero**, a concentração diminui em linha reta: [A] = [A]₀ − k·t. Se um composto some a 0,010 mol/(L·h), partindo de 0,050 mol/L, restam 0,020 mol/L após 3 h.

Na **primeira ordem**, a concentração cai de forma exponencial: perde a mesma **fração** em intervalos iguais.

    ln[A] = ln[A]₀ − k·t

Por isso, o gráfico de ln[A] contra o tempo é uma reta de inclinação −k. Na segunda ordem de um único reagente, é o gráfico de 1/[A] que forma uma reta.

### Tempo de meia-vida

O **tempo de meia-vida** (t½) é o tempo para a concentração cair à **metade**. Para a primeira ordem, é constante e não depende da concentração inicial:

    t½ = ln 2 / k ≈ 0,693 / k

Depois de n meias-vidas, resta:

    [A] = [A]₀ / 2ⁿ,   com n = t / t½

Para a ordem zero, t½ = [A]₀ / (2k): depende da concentração inicial, e cada meia-vida sucessiva fica mais curta.

> [!resolvido] Meia-vida de um radiofármaco
> **Enunciado:** uma amostra de 80 mg de um isótopo com meia-vida de 6 h decai por primeira ordem. Quanto resta após 24 h? Em quanto tempo resta um oitavo?
>
> **Raciocínio:** n = 24 / 6 = 4; massa = 80 / 2⁴ = 5 mg. Um oitavo é 1/2³, ou três meias-vidas.
>
> **Resposta:** restam 5 mg; um oitavo é atingido em 18 h.

O decaimento radioativo é o exemplo clássico de primeira ordem. Na datação por carbono-14, com meia-vida de cerca de 5.730 anos, uma atividade que caiu a um quarto da original indica duas meias-vidas, ou cerca de 11.460 anos. Compare sempre atividades na mesma massa e na mesma unidade de tempo.

### Ler a meia-vida num gráfico

Num gráfico de concentração contra tempo, procure o instante em que o valor caiu à metade do inicial. Esse intervalo é a meia-vida. Em seguida, confira se o intervalo seguinte, até um quarto, tem a mesma duração. Se tiver, a reação é de primeira ordem. Suponha um composto que começa em 0,40 mol/L, chega a 0,20 aos 15 min e a 0,10 aos 30 min: t½ = 15 min, e a concentração de 0,05 mol/L, um oitavo da inicial, será atingida aos 45 min.

> [!resolvido] Datação de um fragmento
> **Enunciado:** um organismo vivo emite cerca de 14 partículas beta por minuto por grama de carbono. Um fragmento com 5,0 g de carbono emite 1.050 partículas por hora. Qual a idade estimada? (t½ = 5.730 anos)
>
> **Raciocínio:** atividade por grama e por minuto: 1.050 / 60 / 5,0 = 3,5. A razão 14 / 3,5 = 4 = 2², logo passaram duas meias-vidas.
>
> **Resposta:** cerca de 11.460 anos.

A datação por carbono-14 serve para materiais que já foram vivos, como madeira e ossos, e deixa de ser confiável para idades muito grandes, quando resta pouquíssimo do isótopo.

> [!pegadinha] Metade da metade
> Depois de duas meias-vidas resta 1/4, e não zero. A cada período, corta-se à metade o que sobrou, e não a quantidade inicial.

Quando o número de meias-vidas não é inteiro, usa-se logaritmo: n = log₂([A]₀/[A]).

## Mapa da seção

A tabela compara os três comportamentos mais cobrados, para um único reagente.

| Propriedade | Ordem 0 | Ordem 1 | Ordem 2 |
| --- | --- | --- | --- |
| Lei | v = k | v = k[A] | v = k[A]² |
| Reta em | [A] × t | ln[A] × t | 1/[A] × t |
| Meia-vida | [A]₀/(2k) | ln 2/k | 1/(k[A]₀) |
| Unidade de k | mol/(L·s) | 1/s | L/(mol·s) |

### Para fixar

- Velocidade de reagente leva sinal negativo na variação, para ficar positiva.
- Divida a velocidade de cada substância pelo seu coeficiente para obter a velocidade da reação.
- A velocidade instantânea é a inclinação da tangente à curva.
- Ordens são experimentais; só em reação elementar seguem os coeficientes.
- A constante k não depende das concentrações, mas depende da temperatura.
- Na primeira ordem, a meia-vida é constante e vale 0,693/k.
- Após n meias-vidas, resta a fração 1/2ⁿ.
