---
id: "fisica/lancamento-obliquo"
titulo: "Lançamento oblíquo"
objetivo: "Relacionar o ângulo de lançamento ao alcance."
materias: ["fisica"]
base: [{"aula": "fisica/a03", "paginas": "21-32"}]
edital: ["geral:2.2", "geral:2.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-34"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a03/s03: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s², sen 37° = 0,6, cos 37° = 0,8 (e sen 53° = 0,8, cos 53° = 0,6). Dados fictícios. A relação histórica entre força e movimento (Aristóteles, Galileu, Newton) é tratada de modo introdutório."
costura: "nenhuma"
origem: [{"trecho": "fisica/a03/s03", "partes": "todas"}]
blocos: [{"titulo": "Uma ideia antiga e a ideia moderna", "trecho": "fisica/a03/s03"}, {"titulo": "Decomposição da velocidade", "trecho": "fisica/a03/s03"}, {"titulo": "Grandezas do lançamento", "trecho": "fisica/a03/s03"}, {"titulo": "O que acontece no ponto mais alto", "trecho": "fisica/a03/s03"}, {"titulo": "Ângulo e alcance", "trecho": "fisica/a03/s03"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a03/s03"}]
---
O lançamento oblíquo é o mais completo dos lançamentos: o corpo sai com velocidade inclinada em relação ao solo e descreve uma parábola, subindo e descendo enquanto avança. É o movimento de uma bola chutada, de uma pedra arremessada e de um jato de água inclinado. Para estudá-lo, não há fórmulas novas: basta decompor a velocidade inicial em duas componentes e aplicar o que já se sabe do movimento uniforme e do lançamento vertical. O capítulo ensina a decompor, a calcular o tempo, a altura máxima e o alcance e a reconhecer as propriedades da trajetória.

> [!objetivos]
> - Decompor a velocidade inicial em componentes horizontal e vertical.
> - Calcular tempo de voo, altura máxima e alcance.
> - Identificar o que ocorre com as componentes no ponto mais alto.
> - Relacionar o ângulo de lançamento ao alcance.

## Uma ideia antiga e a ideia moderna

Durante séculos, aceitou-se a ideia de Aristóteles de que um corpo só se move enquanto uma força o empurra. Galileu e depois Newton mostraram o contrário: sem força resultante, o corpo **mantém** sua velocidade (inércia), e é a força que **muda** a velocidade. Isso explica o lançamento: depois de largada, a bola não precisa de força para continuar avançando na horizontal. Só a gravidade age, puxando-a para baixo.

## Decomposição da velocidade

Seja v₀ a velocidade inicial, que forma um ângulo θ com o solo. As componentes são:

    v₀ₓ = v₀ · cos θ        v₀y = v₀ · sen θ

Cada componente tem um comportamento diferente:

- **Horizontal:** sem aceleração. O movimento é **uniforme**: x = v₀ₓ · t. A componente vₓ não muda.
- **Vertical:** aceleração −g, com o eixo para cima. É um **lançamento vertical** com velocidade inicial v₀y: v_y = v₀y − g·t e y = v₀y·t − g·t²/2.

```svg Decomposição da velocidade no lançamento oblíquo
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg">
  <line x1="40" y1="260" x2="580" y2="260" stroke="#0e1b2e" stroke-width="2" fill="none"/>
  <path d="M60 260 Q300 -40 540 260" stroke="#2563eb" stroke-width="3" fill="none"/>
  <line x1="60" y1="260" x2="150" y2="170" stroke="#d4301f" stroke-width="3" fill="none"/>
  <polygon points="150,170 138,172 148,182" fill="#d4301f"/>
  <line x1="60" y1="260" x2="150" y2="260" stroke="#059669" stroke-width="3" fill="none"/>
  <line x1="60" y1="260" x2="60" y2="170" stroke="#7c3aed" stroke-width="3" fill="none"/>
  <text x="152" y="168" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">v₀</text>
  <text x="92" y="280" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#059669">v₀ₓ</text>
  <text x="14" y="218" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#7c3aed">v₀y</text>
  <text x="85" y="248" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">θ</text>
  <text x="290" y="50" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">ponto mais alto: v_y = 0</text>
  <text x="440" y="250" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">alcance A</text>
</svg>
```

Usam-se com frequência os ângulos de 37° e 53°, cujos valores são: sen 37° = 0,6 e cos 37° = 0,8; sen 53° = 0,8 e cos 53° = 0,6. O ângulo de 45° tem sen = cos ≈ 0,71.

## Grandezas do lançamento

Como a vertical é um lançamento para cima, valem as fórmulas do lançamento vertical (v = v₀ − g·t, h = v₀·t − g·t²/2 e v² = v₀² − 2·g·h), trocando v₀ por v₀y.

| Grandeza | Fórmula | Ideia |
| --- | --- | --- |
| Tempo de subida | t_sub = v₀y / g | No topo, v_y = 0 |
| Tempo de voo (ao nível do lançamento) | T = 2·v₀y / g | Subida e descida iguais |
| Altura máxima | H = v₀y² / (2·g) | Torricelli na subida |
| Alcance | A = v₀ₓ · T | Movimento uniforme horizontal |
| Alcance (forma geral) | A = v₀² · sen 2θ / g | Usa a identidade sen 2θ = 2 sen θ cos θ |

> [!resolvido] Lançamento oblíquo a 37 graus
> **Enunciado.** Uma bola é lançada do solo com velocidade de 50 m/s, formando 37° com a horizontal. Calcule as componentes da velocidade, o tempo de voo, a altura máxima e o alcance. Use g = 10 m/s², sen 37° = 0,6 e cos 37° = 0,8.
>
> **Raciocínio.** Decompõe-se v₀, e depois aplicam-se as fórmulas.
>
> **Conta.** v₀ₓ = 50 · 0,8 = 40 m/s e v₀y = 50 · 0,6 = 30 m/s. Tempo de voo: T = 2 · 30/10 = 6 s. Altura máxima: H = 30² / (2 · 10) = 900/20 = 45 m. Alcance: A = 40 · 6 = 240 m. Conferência: A = 50² · sen 74° / 10 = 2 500 · 0,96 / 10 = 240 m, pois sen 74° = 2 · 0,6 · 0,8 = 0,96.
>
> **Resposta.** Componentes de 40 m/s e 30 m/s, tempo de voo de 6 s, altura máxima de 45 m e alcance de 240 m.

## O que acontece no ponto mais alto

No topo da trajetória, ocorre o seguinte:

- A componente **vertical** da velocidade é **zero**.
- A componente **horizontal** continua igual a v₀ₓ, de modo que a velocidade **não é zero**: ela vale v₀ₓ e é horizontal.
- A aceleração continua sendo **g, para baixo**, e não é nula.

Na bola do exemplo, no ponto mais alto, a velocidade é 40 m/s, horizontal. A velocidade mínima durante o voo ocorre no topo.

> [!pegadinha]
> Dizer que, no ponto mais alto, a velocidade e a aceleração são nulas. Somente a componente vertical da velocidade é nula. A velocidade total vale v₀ₓ, e a aceleração continua g.

> [!bizu]
> Para lembrar o que se conserva: a componente **horizontal** da velocidade nunca muda (não há aceleração horizontal). A componente **vertical** muda 10 m/s a cada segundo, para baixo.

## Ângulo e alcance

O alcance depende do ângulo. Para a mesma velocidade inicial, ele é máximo em **45°**, pois sen 2θ vale 1 nesse ângulo. Ângulos **complementares**, aqueles cuja soma é 90°, dão o **mesmo alcance**: 37° e 53°, por exemplo, ou 30° e 60°. Já a altura e o tempo de voo são diferentes: o ângulo maior sobe mais e fica mais tempo no ar.

A tabela compara 37° e 53° com v₀ = 50 m/s.

| Ângulo | v₀ₓ (m/s) | v₀y (m/s) | Tempo de voo | Altura máxima | Alcance |
| --- | --- | --- | --- | --- | --- |
| 37° | 40 | 30 | 6 s | 45 m | 240 m |
| 53° | 30 | 40 | 8 s | 80 m | 240 m |

Os alcances são iguais. O ângulo de 53° dá maior altura e maior tempo, e o de 37° dá menor altura e tempo, com o mesmo alcance. Em lançamentos de projéteis ou de jatos, 45° maximiza o alcance no vácuo, mas a resistência do ar e a diferença de altura entre origem e alvo alteram esse ideal.

> [!atencao] Quando o alvo não está no nível do lançamento
> As fórmulas de T e de A valem quando o corpo volta à altura de onde saiu. Se ele cai em um nível diferente, como o topo de um prédio, a altura final entra na equação y = v₀y·t − g·t²/2, e o tempo deve ser calculado resolvendo essa equação do segundo grau.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Decomposição** com 37° ou 53°, dadas as relações trigonométricas.
- **Tempo de voo, altura e alcance** em lançamentos do solo.
- **Ponto mais alto:** velocidade e aceleração nesse ponto.
- **Ângulos complementares** com alcances iguais, e o ângulo de alcance máximo.
- **Comparação** entre dois lançamentos com ângulos diferentes: qual fica mais tempo no ar, qual vai mais alto.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Decomposição | v₀ₓ = v₀ cos θ; v₀y = v₀ sen θ | Escolha o seno ou o cosseno pelo lado do ângulo |
| Horizontal | MU: x = v₀ₓ · t | Não há aceleração |
| Vertical | MRUV com −g | Subida e descida simétricas |
| Altura máxima | H = v₀y² / (2g) | Usa só a componente vertical |
| Alcance | A = v₀ₓ · T; máximo em 45° | Complementares dão o mesmo alcance |
| Topo | v_y = 0 e v = v₀ₓ | A aceleração continua g |

### Para fixar

- O lançamento oblíquo se decompõe em um movimento uniforme na horizontal e um lançamento vertical.
- As componentes iniciais são v₀ₓ = v₀ cos θ e v₀y = v₀ sen θ.
- O tempo de voo ao nível do lançamento é T = 2·v₀y/g.
- A altura máxima é H = v₀y²/(2g), e o alcance, A = v₀ₓ · T.
- No topo, a velocidade vertical é zero, mas a velocidade total vale v₀ₓ.
- A aceleração é g, para baixo, durante todo o voo.
- O alcance é máximo em 45°, e ângulos complementares dão o mesmo alcance.
- Se o alvo está em outro nível, o tempo sai de uma equação do segundo grau.
