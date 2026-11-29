---
id: "fisica/lancamento-horizontal-vacuo"
titulo: "Lançamento horizontal no vácuo"
objetivo: "Interpretar a trajetória parabólica."
materias: ["fisica"]
base: [{"aula": "fisica/a03", "paginas": "14-20"}]
edital: ["geral:2.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-34"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a03/s02: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s². Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a03/s02", "partes": "todas"}]
blocos: [{"titulo": "Dois movimentos independentes", "trecho": "fisica/a03/s02"}, {"titulo": "Equações do lançamento horizontal", "trecho": "fisica/a03/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a03/s02"}]
---
Um jato de água que sai horizontalmente de uma mangueira, uma bola que rola e cai da borda de uma mesa e um objeto solto de um avião em voo horizontal descrevem o mesmo tipo de trajetória: uma curva que combina um movimento para a frente com uma queda. Esse é o lançamento horizontal. O capítulo mostra como separá-lo em dois movimentos mais simples, cada um com sua equação, e como juntar os resultados para achar o tempo de queda, o alcance e a velocidade final.

> [!objetivos]
> - Decompor o lançamento horizontal em um movimento uniforme e uma queda livre.
> - Calcular o tempo de queda, o alcance e a velocidade no impacto.
> - Reconhecer que o tempo de queda não depende da velocidade horizontal.
> - Interpretar a trajetória parabólica.

## Dois movimentos independentes

A ideia de separar o movimento em direções independentes é moderna. Aristóteles acreditava que a velocidade de queda de um corpo era proporcional ao seu "peso" (a quantidade de grave) e inversamente proporcional à densidade do meio, o que se resume em v = k · P/d. Pela lógica aristotélica, um corpo mais pesado cairia mais rápido e o meio mais denso retardaria a queda. Galileu mostrou que, no vácuo, a massa não altera o tempo de queda, e que o movimento horizontal não interfere no vertical.

No **lançamento horizontal**, um corpo sai de uma altura h com velocidade inicial v₀ **horizontal**. Galileu mostrou que os movimentos nas duas direções são **independentes**:

- **Na horizontal,** não há força (se a resistência do ar é desprezada). O corpo mantém a velocidade v₀, em **movimento uniforme (MU)**: x = v₀ · t.
- **Na vertical,** a gravidade age, e o corpo cai como em **queda livre**, a partir do repouso vertical: y = g·t²/2 e v_y = g·t. É um movimento uniformemente variado (MRUV), como o do corpo abandonado de certa altura: a velocidade vertical aumenta com o tempo, mas a aceleração é constante e igual a g.

As funções horárias (as equações que dão a posição em função do tempo) são x(t) = v₀·t e y(t) = g·t²/2, com y medido para baixo a partir do ponto de lançamento. Em lançamentos feitos para cima ou em ângulo, as equações verticais ganham a velocidade inicial vertical; aqui, o problema se resolve só com essas duas. A trajetória resultante é uma **parábola**. O tempo de queda é o mesmo que seria se o corpo fosse apenas solto, sem velocidade horizontal. A velocidade horizontal só determina **até onde** o corpo chega.

```svg Trajetória parabólica do lançamento horizontal
<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg">
  <line x1="40" y1="290" x2="580" y2="290" stroke="#0e1b2e" stroke-width="2" fill="none"/>
  <line x1="60" y1="40" x2="60" y2="290" stroke="#5b6778" stroke-width="2" fill="none"/>
  <path d="M60 40 Q300 40 540 280" stroke="#2563eb" stroke-width="3" fill="none"/>
  <line x1="60" y1="40" x2="150" y2="40" stroke="#d4301f" stroke-width="3" fill="none"/>
  <polygon points="150,34 162,40 150,46" fill="#d4301f"/>
  <circle cx="60" cy="40" r="6" fill="#0e1b2e"/>
  <circle cx="540" cy="280" r="6" fill="#0e1b2e"/>
  <line x1="60" y1="300" x2="540" y2="300" stroke="#059669" stroke-width="2" fill="none"/>
  <text x="170" y="34" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">v₀ (horizontal)</text>
  <text x="14" y="170" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778">h</text>
  <text x="270" y="318" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#059669">alcance A</text>
  <text x="400" y="150" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">trajetória (parábola)</text>
</svg>
```

## Equações do lançamento horizontal

As grandezas do problema se obtêm assim:

| Grandeza | Fórmula | Origem |
| --- | --- | --- |
| Tempo de queda | t = √(2·h / g) | Da queda livre vertical |
| Alcance | A = v₀ · t | Do movimento uniforme horizontal |
| Velocidade horizontal | vₓ = v₀ | Constante |
| Velocidade vertical no impacto | v_y = g · t | Da queda livre |
| Velocidade resultante | v = √(vₓ² + v_y²) | Teorema de Pitágoras |

O tempo de queda **não depende de v₀**: depende só da altura h e de g. Dois corpos, um solto e outro lançado horizontalmente da mesma altura, chegam ao solo ao mesmo tempo. O de maior velocidade horizontal apenas cai mais longe.

> [!resolvido] Lançamento horizontal de 80 metros de altura
> **Enunciado.** Uma bola é lançada horizontalmente com 30 m/s de uma altura de 80 m, no vácuo. Calcule o tempo de queda, o alcance e a velocidade ao tocar o solo. Use g = 10 m/s².
>
> **Raciocínio.** O tempo vem da queda vertical. O alcance usa o tempo e v₀. A velocidade final combina as componentes horizontal e vertical por Pitágoras.
>
> **Conta.** t = √(2 · 80/10) = √16 = 4 s. A = 30 · 4 = 120 m. v_y = 10 · 4 = 40 m/s. v = √(30² + 40²) = √(900 + 1 600) = √2 500 = 50 m/s.
>
> **Resposta.** 4 s, 120 m e 50 m/s.

> [!resolvido] Jato horizontal de uma mangueira
> **Enunciado.** Um servidor, em uma janela a 5 m do solo, dirige um jato horizontal de água com velocidade de 10 m/s. Desprezando o ar, a que distância da parede o jato atinge o chão? Use g = 10 m/s².
>
> **Raciocínio.** Cada gota se comporta como um projétil lançado horizontalmente.
>
> **Conta.** t = √(2 · 5/10) = √1 = 1 s. A = 10 · 1 = 10 m.
>
> **Resposta.** 10 m da parede. Se a velocidade do jato dobrar, o alcance dobra para 20 m, mas o tempo de queda continua 1 s.

> [!resolvido] Perícia em um acidente
> **Enunciado.** Policiais e peritos investigam um acidente em que um veículo saiu da pista e caiu de um barranco de 20 m de altura. As marcas no solo mostram que ele atingiu o chão a 20 m da base do barranco. Estime a velocidade com que o veículo deixou a pista, em km/h. Use g = 10 m/s².
>
> **Raciocínio.** O veículo saiu da borda em movimento horizontal. O tempo de queda vem da altura, e a velocidade horizontal é o alcance dividido pelo tempo.
>
> **Conta.** t = √(2 · 20/10) = √4 = 2 s. v₀ = A/t = 20/2 = 10 m/s, o que equivale a 10 · 3,6 = 36 km/h.
>
> **Resposta.** Cerca de 36 km/h. A equipe de perícia usa esse raciocínio para estimar a velocidade em acidentes desse tipo, ignorando a resistência do ar.

> [!pegadinha]
> Afirmar que o corpo lançado com maior velocidade horizontal demora mais, ou menos, para chegar ao solo. O tempo de queda depende **apenas da altura**. A velocidade horizontal altera o alcance, e não o tempo.

> [!atencao] Velocidade no impacto
> A velocidade no instante do impacto não é v₀ nem g·t: é a **composição** das duas, √(v₀² + (g·t)²). O ângulo da trajetória com o solo, no impacto, é dado por tg θ = v_y / vₓ.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Tempo de queda,** com a altura dada: independe da velocidade horizontal.
- **Alcance** com v₀ e h dados.
- **Velocidade no impacto,** com os dois componentes e Pitágoras.
- **Comparação:** dois corpos de massas ou velocidades diferentes, mesma altura, e a pergunta sobre quem chega primeiro (chegam juntos).
- **Aceleração:** a horizontal é zero, e a vertical é g durante todo o movimento.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Independência | MU na horizontal e queda livre na vertical | Dois movimentos separados |
| Tempo de queda | t = √(2h/g) | Não depende de v₀ |
| Alcance | A = v₀ · t | Proporcional a v₀ |
| Velocidade final | v = √(v₀² + (g·t)²) | Composição por Pitágoras |
| Trajetória | Parábola | Aceleração horizontal nula |

### Para fixar

- No lançamento horizontal, a horizontal é movimento uniforme e a vertical, queda livre.
- Os dois movimentos são independentes.
- O tempo de queda é t = √(2h/g) e não depende da velocidade horizontal.
- O alcance é A = v₀ · t.
- A velocidade no impacto é a composição vetorial das componentes horizontal e vertical.
- A trajetória é uma parábola.
- A aceleração horizontal é nula e a vertical vale g durante todo o movimento.
