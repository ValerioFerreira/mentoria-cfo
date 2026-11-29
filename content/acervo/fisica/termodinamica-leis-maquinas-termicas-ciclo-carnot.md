---
id: "fisica/termodinamica-leis-maquinas-termicas-ciclo-carnot"
titulo: "Termodinâmica: leis, máquinas térmicas e ciclo de Carnot"
objetivo: "Calcular o rendimento de máquinas térmicas e a eficiência de refrigeradores, e usar o ciclo de Carnot."
materias: ["fisica"]
base: [{"aula": "fisica/a11", "paginas": "43-53"}]
edital: ["geral:7.10", "geral:7.11", "geral:7.8", "geral:7.9"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-42"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a11/s04: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Convenção: W > 0 quando o gás realiza trabalho sobre o ambiente; Q > 0 quando o gás recebe calor; ΔU = Q − W. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a11/s04", "partes": "todas"}]
blocos: [{"titulo": "Trabalho e calor num gás", "trecho": "fisica/a11/s04"}, {"titulo": "Primeira lei da termodinâmica", "trecho": "fisica/a11/s04"}, {"titulo": "Segunda lei e processos reversíveis", "trecho": "fisica/a11/s04"}, {"titulo": "Máquinas térmicas e frigoríficas", "trecho": "fisica/a11/s04"}, {"titulo": "O ciclo de Carnot", "trecho": "fisica/a11/s04"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a11/s04"}]
---
A **termodinâmica** estuda as transformações entre calor e trabalho. Ela explica por que o motor do carro precisa de um combustível, por que a geladeira consome energia elétrica e por que nenhuma máquina converte todo o calor em trabalho útil. Os dois pilares são a primeira lei, que trata da conservação da energia, e a segunda lei, que impõe um limite.

> [!objetivos]
> - Calcular o trabalho de um gás e aplicar a primeira lei da termodinâmica.
> - Reconhecer o que cada transformação particular significa para Q, W e ΔU.
> - Enunciar a segunda lei e distinguir transformações reversíveis e irreversíveis.
> - Calcular o rendimento de máquinas térmicas e a eficiência de refrigeradores, e usar o ciclo de Carnot.

## Trabalho e calor num gás

Quando um gás se expande, empurra o êmbolo e **realiza trabalho** sobre o ambiente (W > 0). Quando é comprimido, o ambiente realiza trabalho sobre o gás (W < 0). Numa transformação à pressão constante (isobárica):

    W = p · ΔV

Assim, em um gráfico de pressão por volume, o trabalho é a **área sob a curva**. Se o volume não muda, o trabalho é nulo. O **calor** Q é a energia trocada por diferença de temperatura: Q > 0 quando o gás recebe e Q < 0 quando cede.

## Primeira lei da termodinâmica

A **energia interna** (U) de um gás ideal depende só da temperatura. A primeira lei é a conservação da energia aplicada ao gás:

    ΔU = Q − W

O calor recebido serve para aumentar a energia interna do gás ou para ele realizar trabalho. Cada transformação particular simplifica a fórmula:

| Transformação | O que é constante | Consequência |
| --- | --- | --- |
| Isotérmica | Temperatura | ΔU = 0, logo Q = W |
| Isovolumétrica | Volume | W = 0, logo ΔU = Q |
| Isobárica | Pressão | W = p·ΔV e ΔU = Q − p·ΔV |
| Adiabática | Sem troca de calor | Q = 0, logo ΔU = −W |

> [!resolvido] Expansão isobárica
> **Enunciado.** Um gás sofre expansão a pressão constante de 2,0 · 10⁵ Pa, com variação de volume de 3,0 · 10⁻³ m³, e recebe 1000 J de calor. Calcule o trabalho e a variação da energia interna.
>
> **Raciocínio.** O trabalho vem de p·ΔV e a primeira lei dá ΔU.
>
> **Conta.** W = 2,0 · 10⁵ · 3,0 · 10⁻³ = 600 J. ΔU = Q − W = 1000 − 600 = 400 J.
>
> **Resposta.** O gás realiza 600 J de trabalho e sua energia interna cresce 400 J.

## Segunda lei e processos reversíveis

A primeira lei não proíbe que o calor passe do corpo frio para o quente, mas isso nunca ocorre sozinho. A **segunda lei** estabelece o sentido dos processos e tem dois enunciados equivalentes:

- **Clausius:** o calor não passa espontaneamente de um corpo frio para um corpo quente.
- **Kelvin-Planck:** nenhuma máquina operando em ciclo converte **todo** o calor recebido em trabalho; parte é sempre rejeitada para uma fonte fria.

Uma transformação **reversível** pode ser desfeita sem deixar rastros no ambiente: é uma idealização, sem atrito. As reais são **irreversíveis**: a mistura de águas de temperaturas diferentes, a expansão livre de um gás e qualquer processo com atrito.

> [!pegadinha]
> Achar que a geladeira "viola" a segunda lei por levar calor do frio para o quente. Ela não viola: o calor só vai do interior frio para o ambiente quente porque um **compressor consome trabalho**. O que a lei proíbe é isso acontecer **espontaneamente**, sem gasto de energia.

## Máquinas térmicas e frigoríficas

Uma **máquina térmica** opera em ciclo: recebe calor Q₁ de uma fonte quente, converte parte em trabalho W e rejeita Q₂ para a fonte fria. Pela conservação da energia, W = Q₁ − Q₂, e o **rendimento** é:

    η = W / Q₁ = 1 − Q₂ / Q₁

O rendimento nunca chega a 100%. Se uma máquina recebe 1000 J e rejeita 700 J, realiza 300 J, e η = 30%.

```svg Máquina térmica: fonte quente, trabalho e fonte fria
<svg viewBox="0 0 560 220" xmlns="http://www.w3.org/2000/svg">
  <rect x="190" y="20" width="180" height="36" fill="none" stroke="#d4301f" stroke-width="2"/>
  <text x="230" y="44" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">fonte quente T1</text>
  <rect x="220" y="90" width="120" height="44" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <text x="240" y="117" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">máquina</text>
  <rect x="190" y="170" width="180" height="36" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="230" y="194" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">fonte fria T2</text>
  <line x1="280" y1="56" x2="280" y2="88" stroke="#d4301f" stroke-width="3"/>
  <line x1="280" y1="136" x2="280" y2="168" stroke="#2563eb" stroke-width="3"/>
  <line x1="342" y1="112" x2="440" y2="112" stroke="#0e1b2e" stroke-width="3"/>
  <text x="296" y="76" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#d4301f">Q1</text>
  <text x="296" y="156" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#2563eb">Q2</text>
  <text x="400" y="104" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">W = Q1 − Q2</text>
</svg>
```

A **máquina frigorífica** (geladeira, ar-condicionado) faz o caminho inverso: com o trabalho W de um compressor, retira calor Q₂ da fonte fria e rejeita Q₁ = Q₂ + W na quente. A **eficiência** é:

    e = Q₂ / W

Se uma geladeira retira 600 J do interior com 200 J de trabalho, e = 3 e o calor cedido à cozinha é de 800 J.

## O ciclo de Carnot

Em 1824, Sadi Carnot propôs a máquina **ideal**, de maior rendimento possível entre duas temperaturas. O **ciclo de Carnot** tem quatro etapas reversíveis: duas isotérmicas (absorção de Q₁ na temperatura T₁ e rejeição de Q₂ em T₂) e duas adiabáticas. Seu rendimento depende **só das temperaturas absolutas** das fontes:

    η = 1 − T₂ / T₁

Nenhuma máquina operando entre as mesmas temperaturas pode ter rendimento maior. Para T₁ = 500 K e T₂ = 300 K, η = 1 − 300/500 = 0,40, ou 40%. Com Q₁ = 2000 J, o trabalho é 800 J. O rendimento de Carnot só chegaria a 100% se T₂ fosse zero absoluto, o que é inatingível.

> [!atencao] Temperatura em kelvin
> No ciclo de Carnot, as temperaturas devem estar **em kelvin**. Com 227 °C e 27 °C, T₁ = 500 K e T₂ = 300 K, e η = 40%. Usar os valores em Celsius daria 1 − 27/227, ou cerca de 88%, resultado absurdo.

> [!bizu]
> Para testar se uma máquina é possível, calcule o rendimento máximo de Carnot pelas temperaturas das fontes. Se a máquina da questão alega rendimento maior que esse limite, ela é **impossível** (por exemplo, 30% entre 400 K e 300 K, em que o máximo é 25%).

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Primeira lei:** com Q e W dados, calcular ΔU; ou reconhecer que na isotérmica Q = W.
- **Enunciados da segunda lei:** quais afirmações são verdadeiras sobre o sentido do calor e a conversão em trabalho.
- **Rendimento:** η = W/Q₁ de uma máquina e o calor rejeitado.
- **Carnot:** rendimento máximo entre duas temperaturas e a análise de máquinas impossíveis.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Trabalho | W = p·ΔV (isobárica) | Área sob a curva p × V |
| Primeira lei | ΔU = Q − W | Convenção de sinais |
| Segunda lei | Clausius e Kelvin-Planck | Nenhuma máquina converte 100% |
| Rendimento | η = 1 − Q₂/Q₁ | Sempre menor que 1 |
| Carnot | η = 1 − T₂/T₁ | Temperaturas em kelvin |

### Para fixar

- O trabalho de um gás à pressão constante é W = p·ΔV, igual à área sob a curva.
- A primeira lei é ΔU = Q − W, a conservação da energia.
- Na isotérmica, ΔU = 0; na isovolumétrica, W = 0; na adiabática, Q = 0.
- A segunda lei proíbe que o calor passe sozinho do corpo frio para o quente.
- Nenhuma máquina térmica converte todo o calor em trabalho.
- O rendimento de uma máquina térmica é η = W/Q₁ = 1 − Q₂/Q₁.
- A máquina frigorífica retira calor da fonte fria usando trabalho, com eficiência e = Q₂/W.
- O rendimento do ciclo de Carnot é 1 − T₂/T₁, com T em kelvin, e é o máximo possível.
