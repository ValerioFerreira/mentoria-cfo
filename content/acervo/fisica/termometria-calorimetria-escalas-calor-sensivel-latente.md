---
id: "fisica/termometria-calorimetria-escalas-calor-sensivel-latente"
titulo: "Termometria e calorimetria: escalas, calor sensível e latente"
objetivo: "Relacionar a evaporação, a condensação e as chuvas ao ciclo da água."
materias: ["fisica"]
base: [{"aula": "fisica/a11", "paginas": "5-19"}]
edital: ["geral:7.1", "geral:7.13", "geral:7.2", "geral:7.4", "geral:7.7"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-42"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a11/s01: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotaram-se 0 °C = 273 K, 1 cal = 4,2 J, calor específico da água de 1 cal/g·°C (4200 J/kg·°C), calor latente de fusão do gelo de 80 cal/g e de vaporização da água de 540 cal/g. O ciclo da água é tratado de forma conceitual. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a11/s01", "partes": "todas"}]
blocos: [{"titulo": "Temperatura, calor e energia térmica", "trecho": "fisica/a11/s01"}, {"titulo": "Escalas termométricas", "trecho": "fisica/a11/s01"}, {"titulo": "Calorimetria", "trecho": "fisica/a11/s01"}, {"titulo": "O ciclo da água e os fenômenos climáticos", "trecho": "fisica/a11/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a11/s01"}]
---
Todo mundo diz que "faz calor" ou que "o ferro está quente", mas na Física **temperatura** e **calor** são grandezas diferentes. Esta seção separa as duas ideias, apresenta as escalas termométricas, mostra quanta energia é preciso fornecer para aquecer ou derreter uma substância e explica como a água muda de estado no ciclo da natureza.

> [!objetivos]
> - Distinguir temperatura, calor e energia térmica.
> - Converter temperaturas entre Celsius, Fahrenheit e Kelvin e relacionar suas variações.
> - Calcular o calor sensível com Q = m·c·ΔT e usar a capacidade térmica.
> - Calcular o calor latente nas mudanças de estado e interpretar a curva de aquecimento.
> - Relacionar a evaporação, a condensação e as chuvas ao ciclo da água.

## Temperatura, calor e energia térmica

As partículas de qualquer corpo estão em constante agitação. A **temperatura** é a grandeza que mede o **grau de agitação** dessas partículas: quanto mais agitadas, mais alta a temperatura. O **calor** é a **energia térmica em trânsito**, que passa espontaneamente do corpo de maior temperatura para o de menor temperatura. Quando as temperaturas se igualam, cessa o fluxo, e se diz que há **equilíbrio térmico**.

Alguns pontos fazem diferença na prova:

- Um corpo **não contém calor**; ele contém energia interna. O calor só existe enquanto a energia está sendo transferida.
- A sensação de quente ou frio não é um bom termômetro: o metal parece mais frio que a madeira na mesma temperatura porque conduz melhor o calor da mão.
- O calor se mede em **joule (J)** no SI e em **caloria (cal)** na prática. A relação adotada é 1 cal = 4,2 J.

> [!pegadinha]
> Dizer que "o corpo possui muito calor" ou que "o gelo transfere frio ao refrigerante". O que existe é energia térmica **em trânsito**: o calor vai do refrigerante, mais quente, para o gelo, mais frio. Não existe "frio" que se transfira.

## Escalas termométricas

Um termômetro associa números a estados térmicos usando pontos fixos. Os dois mais usados são o ponto de fusão do gelo e o ponto de ebulição da água, ambos sob pressão normal (1 atm).

| Escala | Fusão do gelo | Ebulição da água | Intervalo |
| --- | --- | --- | --- |
| Celsius (°C) | 0 | 100 | 100 divisões |
| Fahrenheit (°F) | 32 | 212 | 180 divisões |
| Kelvin (K) | 273 | 373 | 100 divisões |

A escala **Celsius** é a de uso comum no Brasil. A **Fahrenheit** é usada nos Estados Unidos. A **Kelvin** é a escala **absoluta**, adotada no SI: seu zero (0 K, cerca de −273 °C) é o menor estado térmico possível, em que cessa a agitação das partículas, e por isso não há temperaturas negativas em kelvin.

### Conversões

Comparando as posições de uma mesma temperatura nas três escalas, vale a proporção:

    C / 5 = (F − 32) / 9 = (K − 273) / 5

Para o intervalo entre os pontos fixos, 100 divisões em Celsius correspondem a 180 em Fahrenheit, ou seja, 5 para 9. E, quanto à Kelvin, basta somar 273 ao valor em Celsius.

> [!resolvido] Conversão de escalas
> **Enunciado.** A temperatura de um forno marca 50 °C. Expresse-a em Fahrenheit e em Kelvin.
>
> **Raciocínio.** Aplica-se a proporção C/5 = (F − 32)/9 e soma-se 273 para o kelvin.
>
> **Conta.** 50/5 = 10 = (F − 32)/9, logo F − 32 = 90 e F = 122 °F. K = 50 + 273 = 323 K.
>
> **Resposta.** 50 °C correspondem a 122 °F e a 323 K.

### Variações de temperatura

Para **variações**, o 32 e o 273 desaparecem, pois são constantes que se subtraem:

    ΔC / 5 = ΔF / 9 = ΔK / 5

A variação em Celsius é **igual** à variação em kelvin (ΔC = ΔK). Já a variação em Fahrenheit é 1,8 vez maior. Se a temperatura sobe 30 °C, sobe 30 K e 54 °F.

> [!atencao] Temperatura × variação de temperatura
> Para converter uma **leitura**, usa-se a fórmula completa, com 32 e 273. Para converter uma **variação**, usa-se só a razão 5:9. Misturar as duas é o erro mais comum da questão de escalas. Em geral, se o enunciado diz "aumentou de" ou "variou em", é uma variação.

## Calorimetria

A **calorimetria** mede as trocas de calor. Quando um corpo recebe calor, pode ter duas respostas: **muda de temperatura** (calor sensível) ou **muda de estado** (calor latente).

### Capacidade térmica e calor específico

A **capacidade térmica** (C) de um corpo é a quantidade de calor necessária para variar sua temperatura de 1 grau:

    C = Q / ΔT   (unidade: cal/°C ou J/K)

Ela depende da massa e do material. Já o **calor específico** (c) é uma propriedade **da substância**: o calor necessário para variar de 1 grau a temperatura de 1 unidade de massa. A relação entre as duas é C = m·c. A água tem calor específico alto, de 1 cal/g·°C (4200 J/kg·°C), o que explica por que ela esquenta e esfria devagar: o litoral tem clima mais ameno que o interior, e a água serve como líquido de refrigeração.

| Substância | Calor específico (cal/g·°C) |
| --- | --- |
| Água líquida | 1,0 |
| Gelo | 0,5 |
| Vapor de água | 0,5 |
| Alumínio | 0,22 |
| Ferro | 0,11 |

### Calor sensível

O **calor sensível** é o que provoca variação de temperatura sem mudar o estado de agregação:

    Q = m · c · ΔT

Se Q > 0, o corpo recebe calor e esquenta; se Q < 0, cede calor e esfria.

> [!resolvido] Aquecendo água
> **Enunciado.** Que quantidade de calor é necessária para aquecer 500 g de água de 20 °C a 80 °C? Dê o resultado em calorias e em joules (c = 1 cal/g·°C; 1 cal = 4,2 J).
>
> **Raciocínio.** É calor sensível, sem mudança de estado.
>
> **Conta.** Q = 500 · 1 · (80 − 20) = 30 000 cal = 30 kcal. Em joules, 30 000 · 4,2 = 126 000 J.
>
> **Resposta.** São necessários 30 000 cal, isto é, 126 000 J.

### Potência de uma fonte térmica

Quando o calor é fornecido por uma fonte (chuveiro, resistência, chama), a **potência** é a razão entre o calor e o tempo: P = Q/Δt. Com isso se calcula o tempo de aquecimento.

> [!resolvido] Tempo de aquecimento
> **Enunciado.** Uma resistência de 2000 W aquece 2 kg de água de 20 °C a 70 °C, sem perdas (c = 4200 J/kg·°C). Qual o tempo gasto?
>
> **Raciocínio.** A energia fornecida em Δt é P·Δt e deve ser igual ao calor sensível.
>
> **Conta.** Q = 2 · 4200 · 50 = 420 000 J. Δt = Q/P = 420 000/2000 = 210 s = 3,5 min.
>
> **Resposta.** O aquecimento leva 210 segundos, ou 3,5 minutos.

### Calor latente

O **calor latente** é o que provoca **mudança de estado** com a temperatura constante. Para a massa m de uma substância:

    Q = m · L

em que L é o **calor latente** da mudança, em cal/g. Para a água, a fusão do gelo (e a solidificação) tem L = 80 cal/g, e a vaporização (e a condensação) tem L = 540 cal/g. Quem recebe calor funde ou vaporiza; quem cede calor solidifica ou condensa. Durante a mudança de estado de uma substância pura, **a temperatura permanece constante**, apesar de o calor continuar sendo trocado.

Mudar de estado tem nomes próprios: fusão (sólido para líquido), vaporização (líquido para gás), condensação (gás para líquido), solidificação (líquido para sólido), e sublimação, que é a passagem direta entre sólido e gás.

### Curva de aquecimento

Imagine 100 g de gelo a −10 °C recebendo calor até virar vapor a 110 °C (c do gelo e do vapor = 0,5 cal/g·°C):

| Etapa | Cálculo | Calor (cal) |
| --- | --- | --- |
| Gelo de −10 a 0 °C | 100 · 0,5 · 10 | 500 |
| Fusão a 0 °C | 100 · 80 | 8000 |
| Água de 0 a 100 °C | 100 · 1 · 100 | 10 000 |
| Vaporização a 100 °C | 100 · 540 | 54 000 |
| Vapor de 100 a 110 °C | 100 · 0,5 · 10 | 500 |
| **Total** | soma | **73 000** |

```grafico Curva de aquecimento de 100 g de gelo a vapor
{"tipo": "linhas", "titulo": "Temperatura em função do calor recebido", "eixoX": "calor recebido (kcal)", "eixoY": "temperatura (°C)",
 "series": [{"rotulo": "100 g de H2O", "x": [0, 0.5, 8.5, 18.5, 72.5, 73], "y": [-10, 0, 0, 100, 100, 110]}]}
```

Os trechos **inclinados** são calor sensível; os **patamares** horizontais, calor latente. Repare que a vaporização exige muito mais energia (54 000 cal) que o aquecimento da água (10 000 cal): é por isso que o vapor de água queima mais que a água quente à mesma temperatura, pois ao se condensar sobre a pele libera os 540 cal/g.

> [!bizu]
> Para ver rápido se o patamar existe, pergunte: **a temperatura mudou?** Se mudou, é calor sensível, e vale Q = m·c·ΔT. Se não mudou e o estado trocou, é calor latente, Q = m·L. Em questões com várias etapas, some uma a uma, como na tabela acima.

## O ciclo da água e os fenômenos climáticos

A água da Terra muda de estado o tempo todo, impulsionada pela energia do Sol. A **evaporação** transforma a água de rios, lagos, mares e do solo em vapor, que sobe pela atmosfera. Ao encontrar o ar mais frio das altitudes, o vapor perde calor e **condensa**, formando as nuvens. Em seguida vem a **precipitação**, que pode ser chuva, granizo ou neve. A água volta ao solo, **infiltra** ou escorre para os rios e retorna ao mar, e o ciclo recomeça.

Em termos de calorimetria, a evaporação **absorve** calor do ambiente (por isso suar refresca e roupas molhadas esfriam), enquanto a condensação **libera** o mesmo calor, o que aquece a atmosfera e alimenta tempestades. O calor específico elevado da água também modera o clima: grandes massas de água armazenam muita energia e a liberam devagar.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Conceitos:** diferença entre calor e temperatura, e a afirmação de que o calor flui do corpo mais quente para o mais frio.
- **Conversão de escalas:** leitura em Celsius, Fahrenheit e Kelvin; escalas que têm a mesma leitura (−40 é o mesmo valor em Celsius e Fahrenheit).
- **Variações:** quanto varia a temperatura em Fahrenheit se varia 20 °C (36 °F).
- **Calor sensível e potência:** cálculo de Q e do tempo de aquecimento.
- **Calor latente:** quantidade de calor para fundir uma massa de gelo, ou curva com patamares.
- **Ciclo da água:** quais mudanças de estado absorvem ou liberam calor.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Temperatura | Mede a agitação das partículas | Calor é energia em trânsito |
| Escalas | C/5 = (F − 32)/9 = (K − 273)/5 | Variações: só a razão 5:9 |
| Calor sensível | Q = m·c·ΔT | Sem mudança de estado |
| Capacidade térmica | C = m·c | Do corpo, e não da substância |
| Calor latente | Q = m·L | Temperatura constante |
| Água | L fusão 80; L vaporização 540 cal/g | Patamares na curva de aquecimento |

### Para fixar

- Temperatura mede a agitação das partículas, e calor é energia térmica em trânsito.
- O calor flui espontaneamente do corpo de maior temperatura para o de menor.
- A conversão entre escalas segue C/5 = (F − 32)/9 e K = C + 273.
- A variação em Celsius é igual à variação em Kelvin, e a em Fahrenheit é 1,8 vez maior.
- O calor sensível é Q = m·c·ΔT, e a capacidade térmica é C = m·c.
- A água tem calor específico de 1 cal/g·°C, valor alto que modera o clima.
- No calor latente, Q = m·L, e a temperatura se mantém constante durante a mudança de estado.
- A evaporação absorve calor, e a condensação libera calor no ciclo da água.
