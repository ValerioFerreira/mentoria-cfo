---
id: "fisica/pressao-densidade-teorema-stevin"
titulo: "Pressão, densidade e o teorema de Stevin"
objetivo: "Explicar o princípio dos vasos comunicantes."
materias: ["fisica"]
base: [{"aula": "fisica/a10", "paginas": "3-11"}]
edital: ["geral:2.18", "geral:2.19"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-42"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a10/s01: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s², densidade da água 1000 kg/m³ e pressão atmosférica de 10^5 Pa. Dados fictícios. Os aspectos históricos (Stevin, Pascal, Arquimedes) são tratados de modo introdutório e sem datas precisas."
costura: "nenhuma"
origem: [{"trecho": "fisica/a10/s01", "partes": "todas"}]
blocos: [{"titulo": "As variáveis da hidrostática", "trecho": "fisica/a10/s01"}, {"titulo": "O teorema de Stevin", "trecho": "fisica/a10/s01"}, {"titulo": "Pressão atmosférica", "trecho": "fisica/a10/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a10/s01"}]
---
A **hidrostática** estuda os fluidos em repouso. **Fluido** é a substância que escoa e toma a forma do recipiente: os líquidos e os gases. Para entender uma piscina, uma represa, um submarino ou o pneu de um carro, basta dominar poucas variáveis: a força, a área, a densidade e a profundidade. Esta seção apresenta essas variáveis e chega ao **teorema de Stevin**, que dá a pressão em qualquer ponto de um líquido em equilíbrio. Historicamente, Arquimedes explicou a flutuação, Stevin relacionou pressão e profundidade, Torricelli mediu a pressão do ar e Pascal mostrou como a pressão se transmite nos fluidos.

> [!objetivos]
> - Definir pressão e densidade e usar suas unidades.
> - Aplicar o teorema de Stevin para calcular a pressão em um ponto de um líquido.
> - Reconhecer a pressão atmosférica e distinguir pressão absoluta de pressão manométrica.
> - Explicar o princípio dos vasos comunicantes.

## As variáveis da hidrostática

### Densidade

A **densidade** (ou massa específica) mede quanta massa cabe em cada unidade de volume:

    d = m / V

No Sistema Internacional, a unidade é o kg/m³. A água tem densidade de cerca de 1000 kg/m³, o que equivale a 1 g/cm³ ou 1 kg/L. Essas conversões caem em prova: 1 g/cm³ = 1000 kg/m³. Um cubo maciço de ferro de 10 cm de aresta e 7,8 kg tem d = 7,8/0,001 = 7800 kg/m³. O óleo de cozinha, com cerca de 800 kg/m³, é menos denso que a água e por isso flutua nela. A **densidade** é propriedade da substância, enquanto a **massa** e o **volume** dependem da quantidade.

### Pressão

A **pressão** é a razão entre a força que atua **perpendicularmente** a uma superfície e a área dessa superfície:

    p = F / A

A unidade no SI é o **pascal (Pa)**, igual a 1 N/m². Quanto menor a área para a mesma força, maior a pressão, e é por isso que uma faca afiada corta e uma faca cega não. Outras unidades aparecem nas provas e têm correspondência fixa:

| Unidade | Valor aproximado em pascal |
| --- | --- |
| 1 atm (atmosfera) | 1,0 · 10⁵ Pa |
| 1 bar | 1,0 · 10⁵ Pa |
| 760 mmHg (ou 76 cmHg) | 1,0 · 10⁵ Pa |
| 10 m de coluna de água | 1,0 · 10⁵ Pa |

> [!resolvido] Pressão sobre o chão
> **Enunciado.** Um servidor de 80 kg, com equipamento de 20 kg, apoia-se sobre as duas botas, cada uma com 250 cm² de área de sola. Calcule a pressão exercida sobre o chão (g = 10 m/s²).
>
> **Raciocínio.** A força é o peso total, e a área é a soma das duas solas, em metros quadrados.
>
> **Conta.** P = 100 · 10 = 1000 N. A = 2 · 250 = 500 cm² = 0,05 m². p = 1000 / 0,05 = 20 000 Pa.
>
> **Resposta.** A pressão é de 2,0 · 10⁴ Pa, isto é, 20 kPa.

## O teorema de Stevin

Em um líquido em equilíbrio, a pressão aumenta com a profundidade, porque cada ponto sustenta o peso da coluna de líquido que está acima dele. Considere uma coluna de altura h e área A. O peso do líquido é P = m·g = d·V·g = d·A·h·g. Dividindo pela área, obtém-se d·g·h. O **teorema de Stevin** afirma que, entre dois pontos de um mesmo líquido em equilíbrio, a pressão varia conforme:

    Δp = d · g · Δh

Se o ponto de referência é a superfície livre, onde atua a pressão atmosférica p0, a **pressão absoluta** a uma profundidade h é:

    p = p0 + d · g · h

A parcela d·g·h é a **pressão hidrostática** (ou efetiva, ou manométrica). Três consequências devem ficar claras:

- A pressão depende apenas da **profundidade**, da **densidade** do líquido e da **gravidade**. Não depende do formato do recipiente, nem da quantidade total de líquido.
- Todos os pontos de um mesmo líquido na **mesma profundidade** (no mesmo nível horizontal) têm a **mesma pressão**.
- A pressão cresce linearmente com a profundidade: a cada 10 m de água, soma-se cerca de 1 atm.

> [!resolvido] Pressão a 20 metros
> **Enunciado.** Um mergulhador está a 20 m de profundidade em um lago de água doce. Calcule a pressão hidrostática e a pressão absoluta sobre ele (d = 1000 kg/m³, g = 10 m/s², p0 = 1,0 · 10⁵ Pa).
>
> **Raciocínio.** A hidrostática vem de d·g·h, e a absoluta soma a pressão atmosférica da superfície.
>
> **Conta.** d·g·h = 1000 · 10 · 20 = 200 000 Pa = 2,0 · 10⁵ Pa. p = 1,0 · 10⁵ + 2,0 · 10⁵ = 3,0 · 10⁵ Pa.
>
> **Resposta.** A pressão hidrostática é de 2,0 · 10⁵ Pa (2 atm) e a absoluta é de 3,0 · 10⁵ Pa (3 atm).

> [!pegadinha]
> Achar que a pressão no fundo de um recipiente depende do formato dele ou da quantidade total de líquido. Em um recipiente largo e em um tubo estreito, com a mesma altura do mesmo líquido, a pressão no fundo é **a mesma**. O que muda é a força total sobre o fundo (F = p·A), que é maior onde a área é maior.

### Vasos comunicantes

Quando vários ramos se ligam pela base e contêm o **mesmo líquido** em repouso, a superfície livre fica no mesmo nível horizontal em todos eles, qualquer que seja o formato de cada ramo. A razão é o teorema de Stevin: pontos de um mesmo nível têm a mesma pressão, e sobre cada superfície atua a atmosférica.

Se a base liga **dois líquidos que não se misturam**, como água e óleo, as alturas das colunas se ajustam de modo que as pressões no nível da separação sejam iguais:

    d₁ · h₁ = d₂ · h₂

O líquido menos denso forma a coluna mais alta. Se a água (1000 kg/m³) está 10 cm acima da separação, o óleo (800 kg/m³) precisa de 12,5 cm, pois 1000 · 10 = 800 · h₂ e h₂ = 12,5 cm.

```grafico Pressão absoluta na água: 1 atm na superfície e mais 1 atm a cada 10 m
{"tipo": "funcao", "titulo": "p = 1 + h/10", "eixoX": "profundidade (m)", "eixoY": "pressão absoluta (atm)", "dominio": [0, 30],
 "funcoes": [{"expr": "1 + x/10", "rotulo": "p(h)"}], "pontos": [{"x": 20, "y": 3, "rotulo": "20 m: 3 atm"}]}
```

## Pressão atmosférica

O ar também tem peso, e por isso a camada de gases acima de nós exerce a **pressão atmosférica**, de cerca de 1 atm ao nível do mar. Torricelli a mediu com uma coluna de mercúrio fechada em uma das pontas: a coluna se estabiliza em torno de **76 cm** (760 mmHg), altura em que o peso do mercúrio equilibra a pressão do ar. Pela fórmula de Stevin, p0 = d·g·h = 13 600 · 10 · 0,76 ≈ 1,03 · 10⁵ Pa, ou seja, cerca de 1 atm. Quanto maior a altitude, menor a pressão atmosférica, pois há menos ar acima.

> [!bizu]
> Memorize a **regra dos 10 metros**: cada 10 m de coluna de água equivale a cerca de 1 atm. A 30 m de profundidade, a pressão absoluta é de 1 atm (do ar) mais 3 atm (da água), ou seja, 4 atm. Para a pressão **manométrica**, desconsidere a atmosférica.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Cálculo de d·g·h:** pressão a uma dada profundidade, com os dados na mesma unidade.
- **Absoluta × manométrica:** perceber se o enunciado pede ou não a soma da pressão atmosférica.
- **Vasos comunicantes:** altura de duas colunas de líquidos diferentes em um tubo em U.
- **Formato do recipiente:** perguntar em qual recipiente a pressão no fundo é maior; a resposta depende só da altura.
- **Pressão relativa:** o enunciado pode falar em pressão "manométrica", "efetiva" ou "relativa" para indicar a que se mede sem a pressão atmosférica; nesse caso, só se usa d·g·h.
- **Conversão de unidades:** transformar cm² em m² e g/cm³ em kg/m³ antes de aplicar as fórmulas.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Densidade | d = m/V; água 1000 kg/m³ | 1 g/cm³ = 1000 kg/m³ |
| Pressão | p = F/A; unidade pascal | Força perpendicular à área |
| Stevin | Δp = d·g·Δh | Não depende do formato |
| Pressão absoluta | p = p0 + d·g·h | Manométrica é só d·g·h |
| Vasos comunicantes | Mesmo líquido, mesmo nível | Líquidos diferentes: d₁h₁ = d₂h₂ |

### Para fixar

- Pressão é a razão entre a força perpendicular e a área, e sua unidade no SI é o pascal.
- A densidade da água é de cerca de 1000 kg/m³, o mesmo que 1 g/cm³.
- Pelo teorema de Stevin, entre dois pontos de um mesmo líquido a pressão varia d·g·Δh.
- A pressão absoluta é a atmosférica mais a hidrostática (p = p0 + d·g·h).
- Pontos de um mesmo líquido no mesmo nível têm a mesma pressão.
- A pressão no fundo depende da altura do líquido, e não do formato do recipiente.
- A cada 10 m de água, a pressão aumenta cerca de 1 atm.
- Em vasos comunicantes com líquidos que não se misturam, vale d₁·h₁ = d₂·h₂ medido a partir da separação.
