---
id: "quimica/energia-ativacao-fatores"
titulo: "Energia de ativação, teoria das colisões e fatores da velocidade"
objetivo: "Explicar como colisões e energia de ativação controlam a velocidade, ler diagramas de energia e prever o efeito de cada fator."
materias: ["quimica"]
base: [{"aula": "quimica/a13", "paginas": "19-32"}]
edital: ["geral:2.3"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 12.5 Collision Theory — https://openstax.org/books/chemistry-2e/pages/12-5-collision-theory — consultado em 2026-11-25", "OpenStax Chemistry 2e, 12.6 Reaction Mechanisms — https://openstax.org/books/chemistry-2e/pages/12-6-reaction-mechanisms — consultado em 2026-11-25", "OpenStax Chemistry 2e, 12.7 Catalysis — https://openstax.org/books/chemistry-2e/pages/12-7-catalysis — consultado em 2026-11-25"]
notas: "Cerca de 50% da referência: o material-base repete os fatores em texto, quadro-resumo e questões comentadas."
---

Uma pilha de lenha pode esperar anos sem queimar e, depois de acesa, arder sozinha. A diferença está na barreira de energia que os reagentes precisam vencer. Esta seção explica o que faz uma colisão entre partículas gerar produtos, o que é a **energia de ativação** e como temperatura, concentração, contato e catalisadores mudam a velocidade.

> [!objetivos]
> - Enunciar as condições de uma colisão eficaz.
> - Interpretar diagramas de energia, com energia de ativação, complexo ativado e ΔH.
> - Prever o efeito de concentração, pressão, temperatura, superfície de contato e estado físico.
> - Explicar a ação de catalisadores, enzimas e inibidores.
> - Relacionar etapa lenta, mecanismo e lei de velocidade.

## Teoria das colisões

A **teoria das colisões** supõe que as partículas precisam se chocar para reagir. Mas a maioria dos choques não gera nada. Uma colisão é **eficaz** (efetiva) quando reúne:

1. **colisão** entre as partículas dos reagentes;
2. **orientação** adequada, que aproxime os átomos que vão se ligar;
3. **energia** igual ou superior à mínima exigida, a energia de ativação.

Faltando qualquer condição, as moléculas se afastam como estavam. Na reação NO + O₃ → NO₂ + O₂, por exemplo, o nitrogênio do NO precisa encontrar um oxigênio da ponta do ozônio. Se o choque for pelo oxigênio do NO, a nova ligação não se forma.

A velocidade depende, portanto, de **quantas** colisões ocorrem por segundo e da **fração** delas que é eficaz. Quase todos os fatores desta seção agem sobre uma dessas duas coisas.

## Energia de ativação e complexo ativado

A **energia de ativação** (Ea) é a energia mínima que os reagentes precisam ter, além da que já possuem em média, para formar o produto. É uma **barreira** de energia.

No topo da barreira está o **complexo ativado**, ou estado de transição. É um arranjo instável e de vida curtíssima, em que ligações antigas estão se rompendo e novas começam a se formar. Para a reação A + BC → AB + C, ele se representa como [A···B···C]‡, com os pontilhados marcando as ligações parciais.

O complexo ativado não é um intermediário. O **intermediário** é uma espécie real, formada em uma etapa e consumida em outra, que fica num vale do diagrama.

```svg Diagrama de energia de reação exotérmica com e sem catalisador
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg">
<line x1="60" y1="260" x2="570" y2="260" stroke="#0e1b2e" stroke-width="2"/>
<line x1="60" y1="260" x2="60" y2="20" stroke="#0e1b2e" stroke-width="2"/>
<path d="M70 150 L150 150 C220 150 240 40 300 40 C360 40 390 220 460 220 L550 220" fill="none" stroke="#d4301f" stroke-width="3"/>
<path d="M150 150 C220 150 245 100 300 100 C360 100 390 220 460 220" fill="none" stroke="#059669" stroke-width="3" stroke-dasharray="8 5"/>
<line x1="170" y1="150" x2="170" y2="40" stroke="#2563eb" stroke-width="2" stroke-dasharray="4 4"/>
<line x1="170" y1="40" x2="300" y2="40" stroke="#5b6778" stroke-width="1" stroke-dasharray="3 4"/>
<line x1="510" y1="150" x2="510" y2="220" stroke="#7c3aed" stroke-width="2"/>
<line x1="150" y1="150" x2="520" y2="150" stroke="#5b6778" stroke-width="1" stroke-dasharray="3 4"/>
<text x="75" y="170" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">reagentes</text>
<text x="475" y="242" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">produtos</text>
<text x="255" y="30" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">complexo ativado</text>
<text x="110" y="90" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">Ea</text>
<text x="520" y="190" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#7c3aed">ΔH</text>
<text x="270" y="125" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#059669">com catalisador</text>
<text x="300" y="285" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">caminho da reação</text>
<text x="20" y="30" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">energia</text>
</svg>
```

No diagrama:

- **Ea (direta)** = energia do complexo ativado − energia dos reagentes;
- **ΔH** = energia dos produtos − energia dos reagentes;
- **Ea (inversa)** = energia do complexo ativado − energia dos produtos.

Logo, **ΔH = Ea(direta) − Ea(inversa)**. Nas reações exotérmicas, a barreira inversa é maior que a direta; nas endotérmicas, a direta é maior.

> [!resolvido] Ler energias no diagrama
> **Enunciado:** reagentes estão em 40 kJ, o complexo ativado em 130 kJ e os produtos em 15 kJ. Calcule Ea direta, ΔH e Ea inversa. Um catalisador baixa o pico para 90 kJ: o que muda?
>
> **Raciocínio:** Ea direta = 130 − 40 = 90 kJ. ΔH = 15 − 40 = −25 kJ. Ea inversa = 130 − 15 = 115 kJ. Com o catalisador, Ea direta = 50 e inversa = 75 kJ.
>
> **Resposta:** ΔH continua −25 kJ, e as duas energias de ativação caem 40 kJ.

Quanto **menor** a energia de ativação, **mais rápida** a reação, nas mesmas condições. O tamanho de Ea não tem relação com o sinal de ΔH.

> [!pegadinha] Exotérmica não é sinônimo de rápida
> A oxidação do ferro libera calor e é lenta. A rapidez depende de Ea e das condições; o ΔH informa a energia liberada, não o tempo.

## Fatores que alteram a velocidade

### Natureza e estado físico dos reagentes

Reagentes com muitas ligações fortes a romper tendem a reagir devagar. Já íons em solução reagem quase instantaneamente. O estado físico influi na mobilidade: em geral, reações entre gases ou entre substâncias dissolvidas, em **meio homogêneo**, são mais rápidas que as que envolvem sólidos em meio heterogêneo.

### Superfície de contato

Num sistema heterogêneo, só as partículas da superfície colidem. **Dividir o sólido** aumenta a área e a velocidade. Um comprimido efervescente triturado dissolve mais depressa. Pó de farinha ou de serragem suspenso no ar pode explodir em um silo, o que não ocorre com o grão inteiro ou a tora.

### Concentração e pressão

**Aumentar a concentração** aproxima mais partículas e eleva a frequência das colisões. O quanto a velocidade cresce é dado pela lei de velocidade, v = k[A]ᵃ[B]ᵇ. Um reagente de ordem zero não altera a velocidade.

Para **gases**, aumentar a pressão pela **redução do volume** aumenta a concentração e acelera a reação. Pressão tem efeito desprezível em reagentes sólidos ou líquidos. Juntar um gás inerte a volume constante eleva a pressão total sem alterar as concentrações dos reagentes, e a velocidade praticamente não muda.

> [!atencao] Pressão não aquece partículas
> O efeito da pressão sobre a velocidade vem da maior concentração dos gases. À mesma temperatura, a energia cinética média das moléculas é a mesma.

### Temperatura

Aquecer aumenta a energia cinética média. Há mais colisões e, principalmente, **uma fração bem maior de moléculas com energia acima de Ea**. A energia de ativação **não muda** com a temperatura. Uma regra aproximada, de van 't Hoff, diz que cada 10 °C a mais pode dobrar a velocidade de muitas reações, mas o fator varia de reação para reação.

Isso vale para reações exotérmicas e endotérmicas. A refrigeração retarda a deterioração dos alimentos. O congelamento vai além, porque reduz ainda mais a atividade das enzimas e dos microrganismos. No sentido oposto, a panela de pressão eleva a temperatura de ebulição da água e encurta o cozimento.

> [!resolvido] Regra dos dez graus
> **Enunciado:** uma reação leva 80 min a 20 °C. Admitindo que a velocidade dobra a cada 10 °C, em quanto tempo ocorre a 50 °C?
>
> **Raciocínio:** são 30 °C a mais, três intervalos de 10 °C. A velocidade fica 2³ = 8 vezes maior, e o tempo, 8 vezes menor.
>
> **Resposta:** 10 min.

A relação quantitativa é a **equação de Arrhenius**:

    k = A·e^(−Ea / RT)
    ln k = ln A − Ea / (R·T)

A é o **fator pré-exponencial**, ligado à frequência e à orientação das colisões; R = 8,314 J/(mol·K); T está em kelvin. A constante k cresce quando T sobe e quando Ea diminui.

No gráfico de **ln k** contra **1/T**, obtém-se uma reta de inclinação **−Ea/R**, que corta o eixo vertical em ln A. A reta mais íngreme tem a maior energia de ativação e é a mais sensível à temperatura. A reta que corta o eixo mais acima tem o maior fator A.

Em termos de equação da reta, y = ln k e x = 1/T. O **coeficiente angular** é −Ea/R, sempre negativo, e o **coeficiente linear**, ou intercepto, é ln A. Os dois parâmetros, A e Ea, são obtidos experimentalmente e são próprios de cada reação.

> [!bizu] Reta de Arrhenius
> Mais inclinada, mais Ea. Mais alta no eixo, mais A.

Com apenas duas temperaturas, a equação fica ln(k₂/k₁) = (Ea/R)·(1/T₁ − 1/T₂).

> [!resolvido] Energia de ativação por duas temperaturas
> **Enunciado:** a constante de uma reação dobra quando a temperatura passa de 298 K para 308 K. Qual a energia de ativação?
>
> **Raciocínio:** ln 2 = 0,693. 1/298 − 1/308 = 0,003356 − 0,003247 = 0,000109. Ea = 8,314 × 0,693 / 0,000109.
>
> **Resposta:** cerca de 5,3 × 10⁴ J/mol, isto é, 53 kJ/mol.

Esse resultado mostra a que tipo de barreira corresponde a regra de dobrar a cada 10 °C perto da temperatura ambiente. Com barreiras maiores, o aquecimento acelera ainda mais; com barreiras menores, acelera menos.

## Catalisadores e inibidores

O **catalisador** aumenta a velocidade **sem ser consumido** no balanço final. Ele oferece outro **mecanismo**, com energia de ativação **menor**. Participa de uma etapa e é regenerado em outra. A tabela resume o que ele muda e o que não muda.

| Muda | Não muda |
| --- | --- |
| Energia de ativação (diminui) | ΔH, entalpias de reagentes e produtos |
| Caminho da reação | rendimento no equilíbrio |
| Velocidade direta e inversa, na mesma proporção | constante de equilíbrio |
| Tempo para atingir o equilíbrio | quantidade de produto no equilíbrio |

Na **catálise homogênea**, catalisador e reagentes estão na mesma fase, como um ácido dissolvido numa esterificação. Na **heterogênea**, estão em fases diferentes, em geral um sólido com reagentes gasosos ou líquidos. Nela, os reagentes se prendem à superfície (**adsorção**), reagem e os produtos se soltam. É o caso dos metais dos conversores catalíticos de veículos e do ferro na síntese da amônia.

A catálise heterogênea pode até mudar a lei de velocidade. A decomposição do óxido nitroso, 2 N₂O → 2 N₂ + O₂, sobre platina aquecida, é aproximadamente de ordem zero: quando a superfície do metal está toda ocupada, colocar mais gás não acelera o processo. Sem o catalisador, o caminho é outro, e a dependência da concentração também. Por isso, acrescentar um catalisador modifica o mecanismo e pode alterar os expoentes da lei.

As **enzimas** são catalisadores biológicos, em geral proteínas, muito específicas. O reagente, chamado **substrato**, se encaixa no **sítio ativo**, imagem conhecida como chave-fechadura. Temperatura ou pH muito fora da faixa deformam a enzima, que perde a atividade.

Um **inibidor** diminui a velocidade. Pode ocupar os sítios do catalisador (**veneno** de catalisador) ou consumir uma espécie necessária à reação. Conservantes de alimentos atuam retardando reações. Na **autocatálise**, um produto formado acelera a própria reação, como o Mn²⁺ na oxidação do ácido oxálico pelo permanganato.

## Mecanismo e etapa lenta

Muitas reações ocorrem em uma sequência de **etapas elementares**, o **mecanismo**. Cada etapa elementar acontece exatamente como escrita. A **molecularidade** é o número de partículas que participam dela: **unimolecular**, **bimolecular** ou, muito raramente, **termolecular**.

A **etapa lenta** limita o ritmo do conjunto, como o trecho mais estreito de um corredor. Por isso a lei de velocidade reflete as espécies da etapa lenta. Abaixo de cerca de 225 °C, a reação NO₂ + CO → NO + CO₂ é explicada em duas etapas:

    1ª (lenta):  NO₂ + NO₂ → NO₃ + NO
    2ª (rápida): NO₃ + CO → NO₂ + CO₂
    global:      NO₂ + CO → NO + CO₂

A lei observada é v = k[NO₂]², sem [CO]. O NO₃ é **intermediário**. Para a decomposição do ozônio catalisada por átomos de cloro (Cl + O₃ → ClO + O₂; ClO + O → Cl + O₂), o Cl é **catalisador**, consumido primeiro e devolvido depois, e o ClO é intermediário, formado primeiro e gasto depois.

> [!resolvido] Lei a partir do mecanismo
> **Enunciado:** uma reação 2 X + Y → Z ocorre em duas etapas elementares: X + Y → W (lenta) e W + X → Z (rápida). Qual a lei de velocidade, a molecularidade de cada etapa e o intermediário?
>
> **Raciocínio:** a etapa lenta é elementar, e seus coeficientes viram expoentes: v = k[X][Y]. Cada etapa reúne duas partículas. W se forma na primeira e é consumido na segunda.
>
> **Resposta:** v = k[X][Y]; as duas etapas são bimoleculares; W é o intermediário.

Quando a etapa lenta não é a primeira, o intermediário pode aparecer na expressão e precisa ser substituído a partir do equilíbrio das etapas anteriores.

> [!pegadinha] Catalisador ou intermediário
> O catalisador entra como reagente na primeira etapa e reaparece no fim. O intermediário nasce numa etapa e desaparece em outra. Nenhum dos dois aparece na equação global.

## Mapa da seção

O esquema reúne os fatores e o modo como agem.

```mermaid Como cada fator altera a velocidade de uma reação
flowchart TD
  A[Velocidade] --> B[Mais colisões]
  A --> C[Maior fração eficaz]
  B --> D[Concentração e pressão de gases]
  B --> E[Superfície de contato]
  C --> F[Temperatura]
  C --> G[Catalisador reduz Ea]
```

### Para fixar

- Colisão eficaz exige choque, orientação adequada e energia suficiente.
- Complexo ativado fica no topo da barreira; intermediário é espécie real entre etapas.
- ΔH = Ea direta − Ea inversa.
- Temperatura aumenta a fração de moléculas com energia acima de Ea, sem alterar Ea.
- Dividir um sólido aumenta a área e a velocidade.
- Catalisador reduz Ea e não altera ΔH nem o equilíbrio.
- A etapa lenta determina a lei de velocidade.
