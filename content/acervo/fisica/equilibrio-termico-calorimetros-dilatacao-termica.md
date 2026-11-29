---
id: "fisica/equilibrio-termico-calorimetros-dilatacao-termica"
titulo: "Equilíbrio térmico, calorímetros e dilatação térmica"
objetivo: "Explicar a dilatação dos líquidos e o comportamento anômalo da água."
materias: ["fisica"]
base: [{"aula": "fisica/a11", "paginas": "20-33"}]
edital: ["geral:7.12", "geral:7.13", "geral:7.3", "geral:7.6", "geral:7.7"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-42"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a11/s02: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Coeficientes de dilatação são valores aproximados e variam entre livros. O gráfico da água é esquemático, para mostrar o mínimo de volume em 4 °C. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a11/s02", "partes": "todas"}]
blocos: [{"titulo": "Equilíbrio térmico e trocas de calor", "trecho": "fisica/a11/s02"}, {"titulo": "Dilatação térmica", "trecho": "fisica/a11/s02"}, {"titulo": "Dilatação dos líquidos", "trecho": "fisica/a11/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a11/s02"}]
---
Quando dois corpos em temperaturas diferentes são colocados em contato, o mais quente esfria e o mais frio esquenta, até que ambos atinjam a mesma temperatura. Esta seção mostra como calcular essa temperatura final e, em seguida, trata de um efeito do calor que se vê nas ruas e nas obras: a **dilatação**, a variação de tamanho dos corpos quando a temperatura muda.

> [!objetivos]
> - Aplicar o princípio das trocas de calor e calcular a temperatura de equilíbrio.
> - Explicar o funcionamento de um calorímetro.
> - Calcular a dilatação linear, superficial e volumétrica.
> - Explicar a dilatação dos líquidos e o comportamento anômalo da água.

## Equilíbrio térmico e trocas de calor

Se um sistema está **isolado** (não troca calor com o ambiente), todo o calor que um corpo cede é recebido por outro. O **princípio das trocas de calor** afirma que a soma algébrica dos calores trocados é nula:

    Q₁ + Q₂ + ... = 0

O corpo que esfria tem Q negativo, o que esquenta tem Q positivo, e a soma dá zero. Cada parcela vale m·c·(T_final − T_inicial) enquanto não houver mudança de estado.

> [!resolvido] Mistura de águas
> **Enunciado.** Misturam-se 200 g de água a 80 °C com 300 g de água a 20 °C em um recipiente isolado. Qual a temperatura de equilíbrio?
>
> **Raciocínio.** As duas massas são de água (mesmo c); a soma dos calores é nula.
>
> **Conta.** 200 · (T − 80) + 300 · (T − 20) = 0, logo 500·T = 16 000 + 6000 = 22 000 e T = 44 °C.
>
> **Resposta.** A temperatura de equilíbrio é de 44 °C, entre as duas iniciais e mais perto da que tem maior massa.

A temperatura final fica **sempre entre** as temperaturas iniciais. Se o resultado cair fora desse intervalo, há erro de sinal ou de conta.

### Calorímetros

O **calorímetro** é o recipiente de paredes isolantes usado para medir trocas de calor, por exemplo para determinar o calor específico de um material. Imerge-se na água uma amostra aquecida e mede-se a temperatura final do conjunto. O calorímetro real também esquenta, e por isso se fala na sua **capacidade térmica** (em cal/°C), que entra na soma das trocas como mais um termo. O calorímetro **ideal** tem capacidade térmica desprezível.

> [!resolvido] Calor específico em um calorímetro
> **Enunciado.** Uma peça metálica de 1000 g a 80 °C é colocada em 400 g de água a 20 °C, num calorímetro ideal. O equilíbrio ocorre a 40 °C. Qual o calor específico do metal (c da água = 1 cal/g·°C)?
>
> **Raciocínio.** O metal cede o calor que a água recebe.
>
> **Conta.** 1000 · c · (40 − 80) + 400 · 1 · (40 − 20) = 0, logo 40 000·c = 8000 e c = 0,2 cal/g·°C.
>
> **Resposta.** O calor específico do metal é de 0,2 cal/g·°C.

> [!pegadinha]
> Calcular a temperatura de equilíbrio como a **média simples** das temperaturas. Isso só vale se as capacidades térmicas forem iguais. No exemplo da mistura, a média daria 50 °C, mas a resposta correta é 44 °C, pois há mais água fria.

## Dilatação térmica

Ao serem aquecidos, quase todos os materiais aumentam de tamanho, porque o aumento da agitação afasta as partículas umas das outras. Ao esfriarem, contraem-se. Esse fenômeno é a **dilatação térmica**, e é a razão das juntas nas pontes, dos vãos entre os trilhos e dos cabos de energia mais frouxos no verão.

### Dilatação linear

Vale para corpos em que predomina uma dimensão (fios, barras, trilhos). A variação do comprimento é:

    ΔL = L₀ · α · ΔT

em que α é o **coeficiente de dilatação linear** do material, em °C⁻¹, e L₀ é o comprimento inicial. A variação é proporcional ao comprimento inicial e à variação de temperatura.

> [!resolvido] Trilho de ferro
> **Enunciado.** Um trilho de 20 m, com α = 1,2 · 10⁻⁵ °C⁻¹, sofre aumento de 40 °C na temperatura. Qual a dilatação?
>
> **Raciocínio.** Aplica-se a fórmula linear.
>
> **Conta.** ΔL = 20 · 1,2 · 10⁻⁵ · 40 = 9,6 · 10⁻³ m = 9,6 mm.
>
> **Resposta.** O trilho se alonga 9,6 mm, e por isso as emendas têm folga.

### Dilatação superficial e volumétrica

Para a área de uma chapa e para o volume de um sólido, as fórmulas são análogas, com coeficientes próprios:

    ΔA = A₀ · β · ΔT      ΔV = V₀ · γ · ΔT

Os coeficientes se relacionam com o linear (para sólidos isotrópicos):

| Dilatação | Coeficiente | Relação com α |
| --- | --- | --- |
| Linear | α | α |
| Superficial | β | β = 2α |
| Volumétrica | γ | γ = 3α |

Para uma placa de alumínio (α = 2,2 · 10⁻⁵ °C⁻¹) de 1 m² aquecida em 50 °C, β = 4,4 · 10⁻⁵ e ΔA = 1 · 4,4 · 10⁻⁵ · 50 = 2,2 · 10⁻³ m², ou 22 cm². Um fato importante: se a chapa tem um **furo**, o furo se dilata **como se fosse do mesmo material**. O aquecimento aumenta o furo, e não o diminui.

```svg Lâmina bimetálica: dilatações diferentes encurvam a peça
<svg viewBox="0 0 560 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="40" y="70" width="180" height="16" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <rect x="40" y="86" width="180" height="16" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="40" y="60" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">metal A (dilata menos)</text>
  <text x="40" y="125" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#2563eb">metal B (dilata mais)</text>
  <path d="M320 140 Q 420 140 480 70" fill="none" stroke="#0e1b2e" stroke-width="12"/>
  <path d="M320 152 Q 428 152 492 76" fill="none" stroke="#2563eb" stroke-width="12"/>
  <text x="300" y="190" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">aquecida: curva para o lado do metal A</text>
</svg>
```

A lâmina bimetálica é usada em termostatos e disjuntores: o metal que mais dilata fica por fora da curva e abre ou fecha o circuito conforme a temperatura.

### Aplicações no cotidiano

- **Juntas de dilatação:** as pontes, os viadutos e os pisos de concreto têm folgas, para que as peças se alonguem sem trincar.
- **Tampa metálica presa:** mergulhar a tampa de um vidro em água quente ajuda a abri-la, porque o metal da tampa dilata mais que o vidro do gargalo.
- **Termômetro de mercúrio:** o líquido do tubo dilata muito mais que o vidro, e o comprimento da coluna acompanha a temperatura.
- **Encaixe a frio e a quente:** uma peça de metal aquecida entra folgada num eixo e, ao esfriar, fica firmemente presa.
- **Fios elétricos:** os cabos entre postes ficam mais frouxos no verão e mais esticados no inverno, pois se contraem no frio.
- **Chapas e tiras de latão e de aço:** as peças de metais diferentes servidoras lado a lado se curvam quando aquecidas, como na lâmina bimetálica.

### Variação da densidade

Como o volume cresce e a massa não muda, a **densidade diminui** com o aquecimento: d = d₀ / (1 + γ·ΔT). É por isso que o ar quente sobe e que o líquido mais quente de uma panela sobe pelo centro, formando as correntes de convecção.

## Dilatação dos líquidos

Os líquidos não têm forma própria, e por isso só importa a **dilatação volumétrica**, com γ em geral maior que a dos sólidos. Um frasco totalmente cheio de líquido derrama quando aquecido, porque o líquido dilata mais que o frasco. Essa diferença é a **dilatação aparente**: o frasco também se dilata, e a dilatação real do líquido é a soma da aparente com a do frasco.

> [!resolvido] Tanque de combustível
> **Enunciado.** Um tanque rígido contém 50 L de gasolina a 20 °C. Despreze a dilatação do tanque e aqueça a gasolina até 40 °C (γ = 1,1 · 10⁻³ °C⁻¹). Quanto transborda se o tanque estiver cheio?
>
> **Raciocínio.** Sem dilatação do tanque, o excesso é a dilatação do líquido.
>
> **Conta.** ΔV = 50 · 1,1 · 10⁻³ · 20 = 1,1 L.
>
> **Resposta.** Transbordam 1,1 L, e por isso os tanques não são completados até a boca.

### Dilatação anômala da água

A água foge à regra. De 0 °C a 4 °C, ela **contrai** ao ser aquecida, e só dilata acima de 4 °C. A 4 °C o volume é o **menor** e a densidade é a **maior**, de 1 g/cm³.

```grafico Volume da água perto de 4 °C (esquemático)
{"tipo": "funcao", "titulo": "Volume relativo da água", "eixoX": "temperatura (°C)", "eixoY": "volume relativo (unidades arbitrárias)", "dominio": [0, 10],
 "funcoes": [{"expr": "1 + 0.0003*(x-4)**2", "rotulo": "V(T)"}], "pontos": [{"x": 4, "y": 1, "rotulo": "mínimo em 4 °C"}]}
```

Isso tem um efeito prático. Num lago em clima frio, a água da superfície esfria e, ao chegar a 4 °C, é a mais densa e afunda. A camada de cima então se resfria até 0 °C e congela. O gelo, menos denso, fica na superfície e age como isolante, de modo que o fundo permanece líquido, perto de 4 °C, e a vida aquática sobrevive.

> [!atencao] Congelamento e volume
> Na solidificação, a água também aumenta de volume (cerca de 10%), e por isso garrafas fechadas e cheias de água estouram no congelador. O gelo ocupa mais espaço e é menos denso que a água líquida, razão pela qual flutua.

> [!bizu]
> Resuma a dilatação em uma frase: **a variação é o tamanho inicial, vezes o coeficiente, vezes a variação de temperatura**. O que muda entre linear, superficial e volumétrica é só o coeficiente: α, 2α e 3α.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Trocas de calor:** temperatura de equilíbrio de uma mistura, com ou sem calorímetro.
- **Interpretação:** concluir que a temperatura final fica entre as iniciais.
- **Dilatação linear:** variação do comprimento de uma barra, trilho ou fio.
- **Relação entre coeficientes:** β = 2α e γ = 3α, ou o que acontece com um furo numa placa quente.
- **Água:** o comportamento anômalo entre 0 °C e 4 °C e suas consequências para a vida em lagos.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Trocas de calor | ΣQ = 0 em sistema isolado | A média simples só vale com capacidades iguais |
| Calorímetro | Mede trocas e c | O real tem capacidade térmica |
| Linear | ΔL = L₀·α·ΔT | Variação proporcional ao comprimento inicial |
| Superficial e volumétrica | β = 2α, γ = 3α | O furo dilata com a chapa |
| Líquidos | Só volumétrica | Dilatação aparente < real |
| Água | Menor volume a 4 °C | Gelo menos denso |

### Para fixar

- O princípio das trocas de calor diz que, em sistema isolado, a soma dos calores é zero.
- A temperatura de equilíbrio fica sempre entre as temperaturas iniciais.
- O calorímetro ideal tem capacidade térmica desprezível.
- A dilatação linear é ΔL = L₀·α·ΔT.
- Os coeficientes se relacionam por β = 2α e γ = 3α.
- Um furo em uma placa dilata como se fosse feito do material da placa.
- Com o aquecimento, o volume cresce e a densidade diminui.
- A água tem o menor volume e a maior densidade a 4 °C.
