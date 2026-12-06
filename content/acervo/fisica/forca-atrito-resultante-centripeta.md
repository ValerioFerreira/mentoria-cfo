---
id: "fisica/forca-atrito-resultante-centripeta"
titulo: "Força de atrito e resultante centrípeta"
objetivo: "Identificar qual força desempenha o papel de centrípeta em cada situação."
materias: ["fisica"]
base: [{"aula": "fisica/a05", "paginas": "22-38"}]
edital: ["geral:2.15", "geral:2.16", "geral:2.17"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-38"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a05/s03: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s², sen 37° = 0,6 e cos 37° = 0,8. Dados fictícios. As forças inerciais (como a força centrífuga) foram mencionadas apenas para corrigir um erro frequente."
costura: "nenhuma"
origem: [{"trecho": "fisica/a05/s03", "partes": "todas"}]
blocos: [{"titulo": "Força de atrito", "trecho": "fisica/a05/s03"}, {"titulo": "Frenagem de veículos e atrito", "trecho": "fisica/a05/s03"}, {"titulo": "Resultante centrípeta", "trecho": "fisica/a05/s03"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a05/s03"}]
---
O atrito explica por que um carro freia, por que se consegue andar sem escorregar e por que uma caixa pesada exige esforço para sair do lugar. Já a resultante centrípeta explica por que um carro faz uma curva e por que um satélite não cai. Esta seção reúne os dois assuntos porque, nas provas, o atrito costuma ser a força que **faz** a curva. Veremos os dois tipos de atrito, o plano inclinado e a resultante centrípeta em curvas, pêndulos e voltas verticais.

> [!objetivos]
> - Distinguir atrito estático e cinético e calcular seus valores.
> - Resolver problemas de plano horizontal e plano inclinado com atrito.
> - Calcular a resultante centrípeta em movimentos circulares.
> - Identificar qual força desempenha o papel de centrípeta em cada situação.

## Força de atrito

O **atrito** é uma força de contato **paralela** à superfície, que se opõe ao **deslizamento** (ou à tendência de deslizar) entre duas superfícies. Seu sentido é contrário ao do movimento relativo, ou da tendência de movimento. O módulo depende da **normal** e da natureza das superfícies, que é resumida pelo **coeficiente de atrito** μ, sem unidade. Ele **não depende da área** de contato.

### Atrito estático

Atua enquanto o corpo está **em repouso** em relação à superfície. Ele se ajusta ao esforço aplicado: se você empurra com 10 N e o corpo não se move, o atrito estático vale 10 N; se empurra com 30 N e o corpo ainda não se move, vale 30 N. Ele tem um limite, o **atrito estático máximo**:

    f_e,máx = μ_e · N

Quando a força aplicada ultrapassa esse valor, o corpo começa a deslizar.

### Atrito cinético (ou dinâmico)

Atua quando o corpo **está em movimento** em relação à superfície. Tem valor constante:

    f_c = μ_c · N

Em geral, μ_c é **menor** que μ_e. Por isso é mais difícil tirar uma caixa do repouso do que mantê-la em movimento depois que ela começou a deslizar.

| Característica | Atrito estático | Atrito cinético |
| --- | --- | --- |
| Quando atua | Corpo em repouso relativo | Corpo deslizando |
| Valor | Varia de zero até μ_e·N | Constante, igual a μ_c·N |
| Coeficiente | μ_e (maior) | μ_c (menor) |
| Depende da área | Não | Não |

> [!resolvido] Bloco na superfície horizontal
> **Enunciado.** Um bloco de 10 kg está sobre uma superfície horizontal com μ_e = 0,4 e μ_c = 0,3. Use g = 10 m/s². Calcule o atrito e a aceleração quando se aplica uma força horizontal de (a) 30 N e (b) 50 N.
>
> **Raciocínio.** A normal é N = P = 100 N. O atrito estático máximo é 0,4 · 100 = 40 N, e o cinético é 0,3 · 100 = 30 N.
>
> **Conta.** (a) Como 30 N é menor que 40 N, o bloco não se move, e o atrito estático vale 30 N, com aceleração nula. (b) Como 50 N supera 40 N, o bloco desliza, o atrito vale o cinético, 30 N, e a resultante é 50 − 30 = 20 N. A aceleração é 20/10 = 2 m/s².
>
> **Resposta.** (a) Atrito de 30 N e a = 0. (b) Atrito de 30 N e a = 2 m/s².

> [!pegadinha]
> Calcular o atrito sempre como μ·N. Isso só vale para o atrito **cinético** e para o valor **máximo** do estático. Se o corpo está parado, o atrito estático é igual à força aplicada, e não ao máximo. Outra confusão é achar que o atrito depende da área de contato: ele depende de μ e de N.

### Plano inclinado

Em um plano que forma um ângulo θ com a horizontal, o peso se decompõe em duas componentes:

- **P_t = P · sen θ**, paralela ao plano, que puxa o corpo para baixo;
- **P_n = P · cos θ**, perpendicular ao plano, equilibrada pela normal (N = P · cos θ).

O atrito, paralelo ao plano, se opõe ao movimento. O bloco desliza quando P · sen θ supera o atrito estático máximo, isto é, quando μ_e < tg θ.

```svg Decomposição do peso no plano inclinado
<svg viewBox="0 0 560 260" xmlns="http://www.w3.org/2000/svg">
  <polygon points="40,230 520,230 520,60" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <rect x="270" y="105" width="50" height="40" fill="none" stroke="#0e1b2e" stroke-width="2" transform="rotate(-20 295 125)"/>
  <line x1="295" y1="125" x2="295" y2="205" stroke="#d4301f" stroke-width="3"/>
  <polygon points="289,197 295,213 301,197" fill="#d4301f"/>
  <line x1="295" y1="125" x2="250" y2="141" stroke="#2563eb" stroke-width="3"/>
  <text x="300" y="215" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">P</text>
  <text x="165" y="158" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">P·sen θ</text>
  <text x="80" y="220" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">θ</text>
</svg>
```

> [!resolvido] Bloco descendo o plano inclinado
> **Enunciado.** Um bloco de 4 kg desce um plano inclinado de 37° com atrito cinético, μ_c = 0,5. Use g = 10 m/s², sen 37° = 0,6 e cos 37° = 0,8. Calcule a aceleração.
>
> **Raciocínio.** Paralelamente ao plano, atuam P_t para baixo e o atrito para cima. A normal vale P · cos θ.
>
> **Conta.** P = 40 N, então P_t = 40 · 0,6 = 24 N e N = 40 · 0,8 = 32 N. O atrito é 0,5 · 32 = 16 N. A resultante é 24 − 16 = 8 N, e a = 8/4 = 2 m/s².
>
> **Resposta.** A aceleração é de 2 m/s², plano abaixo.

## Frenagem de veículos e atrito

O atrito é também o que permite a um veículo acelerar e frear. Nas rodas motrizes, o atrito **estático** entre o pneu e o asfalto empurra o carro para a frente; o pneu rola sem deslizar e, por isso, o atrito é estático, e não cinético. Ao frear, o atrito com o solo é a força que desacelera o carro. Se as rodas travam e deslizam, o atrito passa a ser **cinético**, que é menor: é o motivo de o freio com travamento das rodas aumentar a distância de frenagem, e é para evitar o bloqueio que existem os freios com sistema antitravamento.

> [!resolvido] Distância de frenagem
> **Enunciado.** Um carro de 1.000 kg a 20 m/s freia com as rodas travadas até parar. Compare a distância de parada em asfalto seco (μ_c = 0,5) e em asfalto molhado (μ_c = 0,25). Use g = 10 m/s².
>
> **Raciocínio.** A única força horizontal é o atrito cinético, f = μ·m·g, e a desaceleração é a = μ·g. A distância sai de Torricelli: v² = 2·a·d.
>
> **Conta.** Seco: a = 0,5 · 10 = 5 m/s², e d = 20²/(2 · 5) = 400/10 = 40 m. Molhado: a = 0,25 · 10 = 2,5 m/s², e d = 400/5 = 80 m.
>
> **Resposta.** A distância é de 40 m no seco e de 80 m no molhado. Reduzir pela metade o atrito (e, com ele, a desaceleração) dobra a distância necessária, porque d = v²/(2a). Se o carro colidisse com uma árvore a 40 m, o mesmo carro, no molhado, a atingiria ainda com velocidade de cerca de 14 m/s (v² = 400 − 2 · 2,5 · 40 = 200).

Note que a massa não aparece na distância de frenagem: o atrito é proporcional à massa, e a inércia também. Veículos leves e pesados, com o mesmo pneu e a mesma pista, param na mesma distância. O que muda a distância é a velocidade (ao quadrado), o coeficiente de atrito e, se houver, a inclinação da pista.

## Resultante centrípeta

Em um movimento circular, o corpo muda a direção da velocidade o tempo todo, e por isso há aceleração, a **aceleração centrípeta**, dirigida ao centro da trajetória. Pela segunda lei, deve haver uma **força resultante** apontando para o centro, a **resultante centrípeta**:

    F_cp = m · v²/R = m · ω² · R

em que v é a velocidade escalar, ω é a velocidade angular e R é o raio da trajetória. A resultante centrípeta **não é uma força nova**: é a resultante das forças radiais (peso, normal, tração, atrito etc.), que apontam para o centro menos as que apontam para fora.

| Situação | Quem faz o papel de centrípeta |
| --- | --- |
| Carro em curva plana | O atrito entre os pneus e a pista |
| Pedra girando amarrada num fio | A tração do fio |
| Satélite em órbita | A atração gravitacional |
| Fundo de um loop vertical | A resultante entre a normal (para cima) e o peso (para baixo) |
| Topo de uma ponte convexa | A diferença entre o peso e a normal |

> [!resolvido] Carro em curva plana
> **Enunciado.** Um carro faz uma curva plana de raio 50 m, em pista com μ = 0,4. Use g = 10 m/s². Qual é a velocidade máxima sem derrapar?
>
> **Raciocínio.** O atrito é a única força radial. No limite, f_máx = μ · m · g = m · v²/R.
>
> **Conta.** v² = μ · g · R = 0,4 · 10 · 50 = 200, logo v = √200 ≈ 14,1 m/s, ou cerca de 51 km/h.
>
> **Resposta.** A velocidade máxima é de cerca de 14,1 m/s. A massa do carro não aparece no resultado.

### Ponte convexa e volta vertical

No topo de uma ponte convexa, o peso aponta para o centro e a normal aponta para fora, então P − N = m·v²/R. Para um carro de 1.000 kg a 10 m/s em uma ponte de raio 50 m, a centrípeta é 1.000 · 100/50 = 2.000 N, e a normal é N = 10.000 − 2.000 = 8.000 N, menor que o peso. Em uma volta vertical (looping), no ponto mais alto, a normal e o peso apontam para o centro, e a velocidade mínima para não perder o contato é v = √(g·R), quando N = 0.

> [!atencao] Força centrífuga
> Em provas conceituais, a "força centrífuga" aparece como erro. Vista de fora do movimento, não existe uma força radial para fora: o corpo tende a seguir em linha reta por **inércia**, e a resultante centrípeta o desvia da reta. Ao falar do passageiro "jogado para fora" da curva, trata-se de inércia, e não de uma força para fora.

> [!bizu]
> Comece sempre pelo diagrama de forças e pela pergunta: **para onde aponta o centro?** Some as forças que apontam para o centro, subtraia as que apontam para fora e iguale a m·v²/R. É o mesmo método para curvas, pontes e loopings.

## Como a banca cobra este assunto

Os enunciados de atrito misturam conceito e cálculo, e as de centrípeta pedem o diagrama de forças. Os padrões mais frequentes são:

- **Atrito estático:** calcular o valor quando o corpo está parado, e não o máximo.
- **Estático versus cinético:** comparar os coeficientes e o esforço para iniciar e manter o movimento.
- **Plano inclinado:** achar a aceleração ou o coeficiente mínimo para o corpo não deslizar.
- **Curva:** velocidade máxima sem derrapar e quem faz o papel de centrípeta.
- **Ponte e looping:** relação entre a normal e o peso nos pontos alto e baixo.

## Mapa da seção

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Atrito estático máximo | μ_e·N | Parado: atrito = força aplicada |
| Atrito cinético | μ_c·N | Constante; menor que o máximo estático |
| Plano inclinado | P·sen θ e P·cos θ | N = P·cos θ |
| Resultante centrípeta | m·v²/R | Aponta ao centro; não é uma força nova |
| Curva plana | v = √(μ·g·R) | A massa não influi |
| Looping, topo | v mínima = √(g·R) | N = 0 |

### Para fixar

- O atrito é paralelo à superfície e se opõe ao deslizamento ou à tendência de deslizar.
- O atrito estático vai de zero a μ_e·N; o cinético vale μ_c·N.
- O coeficiente estático costuma ser maior que o cinético, e o atrito não depende da área.
- No plano inclinado, a normal é P·cos θ e a componente que desce é P·sen θ.
- A resultante centrípeta é m·v²/R e aponta para o centro da trajetória.
- A centrípeta é o resultado das forças radiais, e não uma força nova.
- Na curva plana, o atrito faz o papel de centrípeta; a velocidade máxima é √(μ·g·R).
- Não existe força centrífuga real: o que há é a inércia do corpo.
