---
id: "fisica/queda-livre-lancamentos-verticais-vacuo"
titulo: "Queda livre e lançamentos verticais no vácuo"
objetivo: "Interpretar os gráficos de posição e velocidade desses movimentos."
materias: ["fisica"]
base: [{"aula": "fisica/a03", "paginas": "3-13"}]
edital: ["geral:2.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-34"
fontes: ["Quadro Geral de Unidades de Medida (INMETRO) — https://www.gov.br/inmetro — unidades do SI, consultado de memória, não reaberto nesta sessão"]
notas: "fisica/a03/s01: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s², como é praxe nas provas, com a ressalva de que o valor padrão é 9,8 m/s². Os exemplos usam dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a03/s01", "partes": "todas"}]
blocos: [{"titulo": "Movimento no vácuo", "trecho": "fisica/a03/s01"}, {"titulo": "Queda livre", "trecho": "fisica/a03/s01"}, {"titulo": "Lançamento vertical para cima", "trecho": "fisica/a03/s01"}, {"titulo": "Lançamento vertical para baixo", "trecho": "fisica/a03/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a03/s01"}]
---
Quando um objeto é solto de certa altura, ele cai cada vez mais rápido. Quando é lançado para cima, sobe cada vez mais devagar até parar e voltar. Esses movimentos parecem diferentes, mas seguem a mesma regra: o objeto está sujeito apenas à gravidade, em um movimento uniformemente variado. Esta seção explica essa regra, ensina as fórmulas da queda livre e dos lançamentos verticais e mostra como não errar os sinais. É assunto de alta incidência em provas de Física.

> [!objetivos]
> - Explicar o que é movimento no vácuo e a aceleração da gravidade.
> - Aplicar as equações da queda livre.
> - Resolver lançamentos verticais para cima e para baixo.
> - Interpretar os gráficos de posição e velocidade desses movimentos.

## Movimento no vácuo

Chama-se **movimento no vácuo** aquele em que a resistência do ar é desprezível, de modo que a única força relevante é o **peso**. Nessa condição, todos os corpos caem com a **mesma aceleração**, a **aceleração da gravidade** (g), independentemente da massa. Galileu defendia essa ideia contra a de que corpos mais pesados caem mais depressa. Um martelo e uma pena soltos no vácuo chegam juntos ao chão. No ar, a pena demora mais por causa da resistência, e não da massa.

Perto da superfície da Terra, g vale cerca de **9,8 m/s²**. Nas provas, usa-se muito **g = 10 m/s²**, para simplificar as contas. Use o valor que o enunciado indicar. Em todo o capítulo, adotamos g = 10 m/s².

O movimento no vácuo é **retilíneo uniformemente variado (MRUV)**, com aceleração constante g e direção vertical. As equações do MRUV valem, e o único cuidado é com os **sinais**.

| Grandeza | Equação do MRUV | Significado dos símbolos |
| --- | --- | --- |
| Velocidade | v = v₀ + a·t | v₀ é a velocidade inicial; a, a aceleração; t, o tempo |
| Posição | s = s₀ + v₀·t + a·t²/2 | s₀ é a posição inicial |
| Torricelli | v² = v₀² + 2·a·Δs | Δs é o deslocamento, sem o tempo |

## Queda livre

A **queda livre** é o movimento de um corpo **abandonado** (solto sem velocidade inicial) a partir do repouso, sob ação apenas da gravidade. Com o eixo vertical orientado **para baixo**, a velocidade inicial é zero, a aceleração é +g e as equações ficam simples:

    v = g·t        h = g·t²/2        v² = 2·g·h

Aqui, h é a altura percorrida na queda. Com g = 10 m/s², a velocidade aumenta 10 m/s a cada segundo: depois de 1 s, 10 m/s; de 2 s, 20 m/s, e assim por diante. Já a distância percorrida cresce com o **quadrado** do tempo: em 1 s, 5 m; em 2 s, 20 m; em 3 s, 45 m.

| Tempo de queda | Velocidade | Altura percorrida |
| --- | --- | --- |
| 1 s | 10 m/s | 5 m |
| 2 s | 20 m/s | 20 m |
| 3 s | 30 m/s | 45 m |
| 4 s | 40 m/s | 80 m |

> [!resolvido] Queda de uma altura de 80 metros
> **Enunciado.** Um objeto é abandonado do alto de um prédio de 80 m, no vácuo. Qual é o tempo de queda e a velocidade ao atingir o solo? Use g = 10 m/s².
>
> **Raciocínio.** Como o objeto parte do repouso, usa-se h = g·t²/2 para o tempo e v = g·t para a velocidade.
>
> **Conta.** 80 = 10·t²/2 = 5·t², logo t² = 16 e t = 4 s. A velocidade é v = 10 · 4 = 40 m/s. Conferência por Torricelli: v² = 2 · 10 · 80 = 1 600, e v = 40.
>
> **Resposta.** 4 s e 40 m/s (144 km/h).

> [!bizu]
> Memorize a sequência das alturas em segundos consecutivos de queda livre com g = 10: 5, 20, 45, 80 m. Ela é o quadrado do tempo vezes 5, e as distâncias percorridas em cada segundo sucessivo estão na razão 1 : 3 : 5 : 7.

## Lançamento vertical para cima

No **lançamento vertical para cima**, o corpo é arremessado com velocidade inicial v₀ dirigida para cima. A gravidade o freia: a velocidade diminui 10 m/s a cada segundo, chega a **zero no ponto mais alto** e muda de sinal, e o corpo desce. Adotando o eixo **para cima**, a aceleração é −g, e as equações são:

    v = v₀ − g·t        h = v₀·t − g·t²/2        v² = v₀² − 2·g·h

Os resultados mais cobrados são:

- **Tempo de subida:** t_sub = v₀ / g, pois v = 0 no topo.
- **Altura máxima:** H = v₀² / (2·g).
- **Tempo total no ar,** quando volta ao ponto de lançamento: 2 · v₀ / g.
- **Velocidade ao voltar** ao ponto de partida: mesmo módulo de v₀, com sentido contrário.

Para v₀ = 20 m/s: o tempo de subida é 20/10 = **2 s**, a altura máxima é 400/20 = **20 m**, o tempo total é **4 s**, e a velocidade na volta é 20 m/s para baixo. A subida e a descida são simétricas: o tempo de subida é igual ao de descida, e o corpo passa em cada altura com a mesma velocidade, em módulo, na subida e na descida.

```grafico Velocidade em função do tempo no lançamento vertical para cima
{"tipo": "funcao", "titulo": "v = 20 − 10·t (eixo para cima)", "eixoX": "t (s)", "eixoY": "v (m/s)", "dominio": [0, 4],
 "funcoes": [{"expr": "20 - 10*x", "rotulo": "v(t)"}], "pontos": [{"x": 2, "y": 0, "rotulo": "topo: v = 0"}]}
```

O gráfico v × t é uma reta decrescente, cuja inclinação é −g. Ela cruza o eixo do tempo no ponto mais alto, em t = 2 s. A área entre a reta e o eixo, de 0 a 2 s, é a altura de subida.

> [!resolvido] Lançamento vertical para cima
> **Enunciado.** Uma bola é lançada verticalmente para cima com 20 m/s. Calcule o tempo de subida, a altura máxima e a velocidade depois de 3 s. Use g = 10 m/s².
>
> **Raciocínio.** No topo, v = 0. A altura sai de Torricelli. Para 3 s, usa-se v = v₀ − g·t.
>
> **Conta.** Tempo de subida: 20/10 = 2 s. Altura máxima: 20² / (2 · 10) = 400/20 = 20 m. Em t = 3 s: v = 20 − 10 · 3 = −10 m/s.
>
> **Resposta.** 2 s, 20 m e −10 m/s. O sinal negativo indica que, aos 3 s, a bola já está descendo, com 10 m/s de velocidade.

> [!pegadinha]
> Dizer que, no ponto mais alto, a aceleração é zero. O que é zero no topo é a **velocidade**. A aceleração continua sendo g, para baixo, em todo o movimento. Se fosse zero, o corpo ficaria parado no ar.

## Lançamento vertical para baixo

No **lançamento vertical para baixo**, o corpo é arremessado para baixo com velocidade inicial v₀ ≠ 0. Com o eixo orientado para baixo, a aceleração é +g, e o movimento é acelerado desde o início:

    v = v₀ + g·t        h = v₀·t + g·t²/2        v² = v₀² + 2·g·h

A queda livre é o caso particular em que v₀ = 0.

> [!resolvido] Lançamento para baixo
> **Enunciado.** De uma ponte de 75 m, uma pedra é lançada para baixo com 10 m/s. Em quanto tempo ela atinge a água, e com que velocidade? Use g = 10 m/s².
>
> **Raciocínio.** Aplica-se h = v₀·t + g·t²/2 e resolve-se a equação do segundo grau em t.
>
> **Conta.** 75 = 10·t + 5·t², isto é, t² + 2t − 15 = 0. As raízes são t = 3 s e t = −5 s; o tempo negativo não tem significado físico. A velocidade é v = 10 + 10 · 3 = 40 m/s. Conferência: v² = 100 + 2 · 10 · 75 = 1 600, e v = 40.
>
> **Resposta.** 3 s e 40 m/s.

### Comparação dos três movimentos

A tabela resume as equações e o sentido do eixo adotado.

| Movimento | Eixo | Velocidade inicial | Equação da velocidade |
| --- | --- | --- | --- |
| Queda livre | Para baixo | Zero | v = g·t |
| Lançamento para cima | Para cima | v₀ para cima | v = v₀ − g·t |
| Lançamento para baixo | Para baixo | v₀ para baixo | v = v₀ + g·t |

> [!atencao] Escolha o eixo e mantenha-o
> O erro mais comum é misturar sinais: tomar o eixo para cima e usar +g. Escolha o sentido positivo no início e mantenha-o em todas as equações. Se o eixo é para cima, a aceleração é −g; se é para baixo, é +g.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Cálculo direto** do tempo, da altura ou da velocidade, com g dado.
- **Altura máxima e tempo de subida** do lançamento vertical, pedidos sem rodeios.
- **Equação de segundo grau,** quando o corpo é lançado para baixo ou de uma altura inicial.
- **Conceitos:** a massa não influencia a queda no vácuo; a aceleração no topo vale g; subida e descida têm o mesmo tempo.
- **Gráficos:** v × t é reta, e h × t é parábola.

## Mapa da seção

A tabela reúne as ideias centrais.

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Queda livre | v = g·t; h = g·t²/2; v² = 2·g·h | Parte do repouso |
| Lançamento para cima | t_sub = v₀/g; H = v₀²/(2g) | v = 0 no topo, a = g |
| Tempo total no ar | 2·v₀/g | Subida = descida |
| Lançamento para baixo | v = v₀ + g·t | Resolva a equação em t |
| Gravidade | g ≈ 9,8 m/s² (usa-se 10) | Independe da massa no vácuo |

### Para fixar

- No vácuo, todos os corpos caem com a mesma aceleração, g, independentemente da massa.
- Na queda livre, v = g·t, h = g·t²/2 e v² = 2·g·h.
- Com g = 10, as alturas em segundos consecutivos são 5, 20, 45 e 80 m.
- No lançamento para cima, o tempo de subida é v₀/g e a altura máxima, v₀²/(2g).
- No ponto mais alto, a velocidade é zero e a aceleração continua g.
- Subida e descida duram o mesmo tempo, e o corpo volta com a mesma velocidade, em módulo.
- No lançamento para baixo, o movimento é acelerado, com v = v₀ + g·t.
- Escolha o sentido positivo do eixo e mantenha-o nas equações.
