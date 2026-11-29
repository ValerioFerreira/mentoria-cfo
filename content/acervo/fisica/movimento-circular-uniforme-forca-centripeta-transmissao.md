---
id: "fisica/movimento-circular-uniforme-forca-centripeta-transmissao"
titulo: "Movimento circular uniforme, força centrípeta e transmissão de movimentos"
objetivo: "Resolver problemas de polias, engrenagens e rodas ligadas."
materias: ["fisica"]
base: [{"aula": "fisica/a04", "paginas": "19-33"}]
edital: ["geral:2.17", "geral:2.4", "geral:6.8"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-34"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a04/s02: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se π ≈ 3,14. Dados fictícios. A força de inércia centrífuga é tratada apenas de modo conceitual, no referencial não inercial."
costura: "nenhuma"
origem: [{"trecho": "fisica/a04/s02", "partes": "todas"}]
blocos: [{"titulo": "Grandezas do movimento circular", "trecho": "fisica/a04/s02"}, {"titulo": "Movimento circular uniforme (MCU)", "trecho": "fisica/a04/s02"}, {"titulo": "Aceleração centrípeta", "trecho": "fisica/a04/s02"}, {"titulo": "Força centrípeta", "trecho": "fisica/a04/s02"}, {"titulo": "Transmissão de movimentos circulares", "trecho": "fisica/a04/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a04/s02"}]
---
Rodas, pneus, hélices, ponteiros de relógio, a Lua em torno da Terra e a curva de uma estrada têm em comum o movimento circular. Em vez de metros e metros por segundo, esse movimento usa ângulos, voltas e rotações por minuto. O capítulo apresenta as grandezas angulares, mostra a ligação entre elas e as grandezas lineares, explica por que há aceleração mesmo com velocidade constante em módulo, e fecha com a força centrípeta e com a transmissão de movimento entre polias e engrenagens. São assuntos de alta incidência.

> [!objetivos]
> - Relacionar velocidade angular, período, frequência e velocidade linear.
> - Calcular a aceleração centrípeta e a força centrípeta.
> - Converter rotações por minuto em hertz.
> - Resolver problemas de polias, engrenagens e rodas ligadas.

## Grandezas do movimento circular

No **movimento circular**, a trajetória é uma circunferência de raio R. Em vez do deslocamento linear, usa-se o **ângulo** varrido. A unidade natural do ângulo é o **radiano** (rad): um ângulo em radianos é o arco dividido pelo raio, φ = s / R. Uma volta completa tem 360°, ou 2π rad.

A **velocidade angular** (ω) mede quanto ângulo se varre por unidade de tempo:

    ω = Δφ / Δt        (unidade: rad/s)

Já a **velocidade linear** (v) é a velocidade ao longo da trajetória, tangente ao círculo. As duas se ligam pelo raio:

    v = ω · R

Quanto mais longe do centro, maior a velocidade linear para a mesma velocidade angular. Os pontos de uma roda giram juntos, com a mesma ω, mas a borda tem v maior que um ponto perto do eixo.

## Movimento circular uniforme (MCU)

No **movimento circular uniforme**, o corpo percorre a circunferência com **velocidade angular constante**. O módulo da velocidade linear também é constante, mas a **direção muda** o tempo todo. O MCU é **periódico**: repete-se a cada volta.

- **Período (T):** o tempo de uma volta completa, em segundos.
- **Frequência (f):** o número de voltas por unidade de tempo, em **hertz** (Hz = voltas por segundo).

As duas são inversas: **f = 1/T**. Daí a velocidade angular, pois uma volta é 2π rad:

    ω = 2π / T = 2π · f

Uma unidade muito usada é a **rotação por minuto (rpm)**. Como 1 minuto tem 60 s, f(Hz) = rpm / 60. Assim, 120 rpm correspondem a 2 Hz, e 60 rpm, a 1 Hz.

| Grandeza | Símbolo | Unidade (SI) | Relação |
| --- | --- | --- | --- |
| Período | T | s | T = 1/f |
| Frequência | f | Hz | f = 1/T = rpm/60 |
| Velocidade angular | ω | rad/s | ω = 2π/T = 2πf |
| Velocidade linear | v | m/s | v = ω·R |
| Aceleração centrípeta | a_c | m/s² | a_c = v²/R = ω²·R |

> [!bizu]
> Memorize a cadeia: **T → f → ω → v**. Do período se obtém a frequência (inverso), dela, a velocidade angular (vezes 2π), e dela, a velocidade linear (vezes o raio). Cada passo tem uma só operação.

> [!resolvido] Roda de 120 rpm
> **Enunciado.** Uma roda de raio 0,5 m gira em MCU a 120 rpm. Calcule o período, a frequência, a velocidade angular e a velocidade linear de um ponto da borda. Use π = 3,14.
>
> **Raciocínio.** Converte-se rpm em hertz e segue-se a cadeia T, f, ω e v.
>
> **Conta.** f = 120/60 = 2 Hz. T = 1/2 = 0,5 s. ω = 2π · 2 = 4π ≈ 12,56 rad/s. v = ω · R = 12,56 · 0,5 ≈ 6,28 m/s.
>
> **Resposta.** T = 0,5 s, f = 2 Hz, ω ≈ 12,56 rad/s e v ≈ 6,28 m/s (cerca de 22,6 km/h).

### Os ponteiros de um relógio

O ponteiro dos segundos tem período T = 60 s, e portanto f = 1/60 Hz e ω = 2π/60 = π/30 ≈ 0,105 rad/s. O dos minutos tem T = 3 600 s, e o das horas, T = 43 200 s (12 horas). Todos têm a mesma direção de giro, mas períodos muito diferentes. A razão entre as velocidades angulares dos ponteiros dos segundos e dos minutos é 60.

> [!atencao] Unidades
> A frequência em hertz, a velocidade angular em rad/s e o período em segundos. Quando o enunciado fala em rpm, converta para hertz **antes** de aplicar as fórmulas. Ao final, converta m/s em km/h multiplicando por 3,6.

## Aceleração centrípeta

Mesmo com velocidade escalar constante, o MCU é **acelerado**, pois o vetor velocidade muda de direção. A aceleração é dirigida para o **centro** da circunferência e se chama **aceleração centrípeta**:

    a_c = v² / R = ω² · R

```svg Velocidade e aceleração no movimento circular uniforme
<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg">
  <circle cx="300" cy="170" r="110" stroke="#0e1b2e" stroke-width="2" fill="none"/>
  <circle cx="300" cy="170" r="4" fill="#0e1b2e"/>
  <circle cx="410" cy="170" r="6" fill="#2563eb"/>
  <line x1="410" y1="170" x2="410" y2="80" stroke="#d4301f" stroke-width="3" fill="none"/>
  <polygon points="404,80 410,68 416,80" fill="#d4301f"/>
  <line x1="410" y1="170" x2="330" y2="170" stroke="#059669" stroke-width="3" fill="none"/>
  <polygon points="330,164 318,170 330,176" fill="#059669"/>
  <line x1="300" y1="170" x2="410" y2="170" stroke="#5b6778" stroke-width="1" fill="none"/>
  <text x="422" y="110" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">v (tangente)</text>
  <text x="335" y="190" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#059669">a_c (para o centro)</text>
  <text x="300" y="215" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#5b6778">R</text>
</svg>
```

Os dois vetores são **perpendiculares**: a velocidade é tangente à trajetória, e a aceleração centrípeta aponta para o centro. Como a aceleração é perpendicular à velocidade, ela muda a direção, mas não o módulo.

Na roda do exemplo, a_c = ω² · R = (12,56)² · 0,5 ≈ 78,9 m/s², quase 8 vezes a aceleração da gravidade.

> [!pegadinha]
> A banca afirma que, no MCU, a aceleração é nula porque a velocidade escalar é constante. Está errado: a velocidade é um vetor, e sua direção muda. Há aceleração centrípeta, de módulo constante e direção sempre voltada para o centro.

## Força centrípeta

Pela segunda lei de Newton, se há aceleração, há uma **força resultante** na mesma direção. No MCU, essa resultante aponta para o centro e se chama **força centrípeta**:

    F_c = m · a_c = m · v² / R = m · ω² · R

Ela não é uma força nova: é a **resultante** das forças reais que atuam no corpo na direção do centro. Em uma curva, o atrito dos pneus com a estrada faz o papel da força centrípeta. Em uma pedra girada na ponta de uma corda, a tração da corda. Na Lua, a atração gravitacional da Terra.

> [!resolvido] Carro em uma curva
> **Enunciado.** Um carro de 1 000 kg faz uma curva de raio 50 m com velocidade de 10 m/s. Calcule a força centrípeta e compare com a que ocorreria a 20 m/s.
>
> **Raciocínio.** Aplica-se F_c = m · v² / R nas duas velocidades.
>
> **Conta.** A 10 m/s: F = 1 000 · 100 / 50 = 2 000 N. A 20 m/s: F = 1 000 · 400 / 50 = 8 000 N.
>
> **Resposta.** 2 000 N e 8 000 N. Dobrar a velocidade quadruplica a força necessária, e por isso é nas curvas, em alta velocidade, que o carro derrapa se o atrito não for suficiente.

> [!bizu]
> Na força centrípeta, a velocidade aparece ao **quadrado**: dobrar v multiplica a força por 4; dobrar o raio (com v constante) divide a força por 2. A massa entra de forma direta.

A sensação de ser "jogado para fora" numa curva vem do referencial não inercial. Para quem está no carro, parece haver uma força para fora, a "força centrífuga". Para um observador no solo, não há tal força: o corpo apenas tende a seguir em linha reta, por inércia, e o carro é que muda de direção.

## Transmissão de movimentos circulares

Rodas, polias e engrenagens ligadas transmitem o movimento. Há duas regras:

- **Mesmo eixo:** os corpos giram juntos, com a **mesma ω, f e T**. A velocidade linear é proporcional ao raio.
- **Ligadas por correia ou em contato direto:** os pontos da borda têm a **mesma velocidade linear v**. Logo ω₁ · R₁ = ω₂ · R₂, ou f₁ · R₁ = f₂ · R₂. A roda maior gira mais devagar.

| Ligação | Grandeza igual | Relação |
| --- | --- | --- |
| Mesmo eixo | ω, f e T | v₁/R₁ = v₂/R₂ |
| Correia ou contato | v | f₁ · R₁ = f₂ · R₂ |
| Engrenagens | v (dentes iguais) | f₁ · N₁ = f₂ · N₂, com N o número de dentes |

> [!resolvido] Duas polias com correia
> **Enunciado.** Duas polias são ligadas por uma correia. A polia A tem raio de 10 cm e gira a 6 Hz. A polia B tem raio de 30 cm. Qual é a frequência de B?
>
> **Raciocínio.** Como a correia liga as bordas, a velocidade linear é a mesma: f_A · R_A = f_B · R_B.
>
> **Conta.** 6 · 10 = f_B · 30, então f_B = 60/30 = 2 Hz.
>
> **Resposta.** 2 Hz. A polia maior gira três vezes mais devagar.

> [!resolvido] Bicicleta
> **Enunciado.** Em uma bicicleta, a coroa (presa aos pedais) tem 48 dentes, a catraca (presa à roda traseira) tem 16 dentes, e a roda tem raio de 0,35 m. Se o ciclista pedala a 1 Hz, qual é a velocidade da bicicleta? Use π = 3,14.
>
> **Raciocínio.** A corrente liga coroa e catraca, e a catraca está no mesmo eixo da roda.
>
> **Conta.** f_coroa · 48 = f_catraca · 16, logo f_catraca = 3 Hz, que é também a frequência da roda. v = 2π · f · R = 2 · 3,14 · 3 · 0,35 ≈ 6,59 m/s.
>
> **Resposta.** Cerca de 6,6 m/s, ou 23,7 km/h.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Relações T, f e ω,** com conversões de rpm para Hz.
- **Velocidade linear** de pontos a distâncias diferentes do centro, no mesmo corpo.
- **Aceleração e força centrípetas,** inclusive o efeito de dobrar a velocidade.
- **Conceitos:** a aceleração no MCU não é nula e aponta para o centro; a força centrípeta é uma resultante.
- **Polias e engrenagens:** mesmo eixo ou mesma correia, e quem gira mais rápido.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Frequência e período | f = 1/T; f = rpm/60 | Converta rpm em Hz |
| Velocidade angular | ω = 2π/T = 2πf | Em rad/s |
| Velocidade linear | v = ω·R | Depende do raio |
| Aceleração centrípeta | a_c = v²/R = ω²R | Aponta para o centro |
| Força centrípeta | F_c = m·v²/R | É resultante, e não uma força extra |
| Transmissão | Mesmo eixo: ω; correia: v | A roda maior gira mais devagar |

### Para fixar

- Uma volta completa tem 2π radianos, e a velocidade angular é ω = 2π/T = 2πf.
- A frequência é o inverso do período, e rpm divididas por 60 dão hertz.
- A velocidade linear é v = ω·R.
- No MCU, o módulo da velocidade é constante, mas a velocidade vetorial muda de direção.
- A aceleração centrípeta a_c = v²/R aponta para o centro.
- A força centrípeta F_c = m·v²/R é a resultante na direção do centro.
- Dobrar a velocidade quadruplica a aceleração e a força centrípetas.
- Mesmo eixo: mesma ω. Correia ou contato: mesma v.
