---
id: "fisica/transmissao-calor-conducao-conveccao-irradiacao"
titulo: "Transmissão de calor: condução, convecção e irradiação"
objetivo: "Explicar brisas, geladeiras, garrafas térmicas e o efeito estufa."
materias: ["fisica"]
base: [{"aula": "fisica/a12", "paginas": "3-10"}]
edital: ["geral:7.12", "geral:7.13", "geral:7.3", "geral:7.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-42"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a12/s01: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. A condutividade térmica do tijolo (0,8 W/m·K) é valor aproximado. Os fenômenos climáticos (brisas e correntes) são tratados de modo qualitativo. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a12/s01", "partes": "todas"}]
blocos: [{"titulo": "Condução", "trecho": "fisica/a12/s01"}, {"titulo": "Convecção", "trecho": "fisica/a12/s01"}, {"titulo": "Irradiação", "trecho": "fisica/a12/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a12/s01"}]
---
O calor se desloca de três maneiras: por **condução**, por **convecção** e por **irradiação**. Muitas vezes as três atuam ao mesmo tempo, como numa panela no fogo: a chama aquece o fundo por irradiação e condução, o metal conduz o calor até a água e a água sobe e desce em correntes de convecção. Esta seção mostra como distinguir cada processo e onde ele aparece no dia a dia e no clima.

> [!objetivos]
> - Distinguir condução, convecção e irradiação.
> - Aplicar a lei de Fourier ao fluxo de calor por condução.
> - Explicar brisas, geladeiras, garrafas térmicas e o efeito estufa.

## Condução

Na **condução**, a energia passa de partícula a partícula **dentro do material**, sem que a matéria se desloque: as partículas mais agitadas, no lado quente, transmitem a agitação às vizinhas. Ela ocorre principalmente nos **sólidos**, e é por isso que o cabo de uma panela metálica esquenta. Os **metais** são bons condutores (cobre, alumínio, ferro), enquanto a madeira, o isopor, a lã e o ar são **isolantes**.

O fluxo de calor (energia por segundo) por uma parede de área A e espessura L, cujas faces têm uma diferença de temperatura ΔT, é dado pela **lei de Fourier**:

    Φ = k · A · ΔT / L

em que k é a **condutividade térmica** do material (W/m·K). Quanto maior a área e a diferença de temperatura, maior o fluxo; quanto mais espessa a parede, menor.

> [!resolvido] Fluxo por uma parede
> **Enunciado.** Uma parede de tijolo (k = 0,8 W/m·K) tem 10 m² de área e 0,20 m de espessura. Dentro da casa faz 25 °C e fora, 10 °C. Calcule o fluxo de calor e a energia transferida em 1 hora.
>
> **Raciocínio.** Aplica-se Fourier, com ΔT = 15 K, e multiplica-se a potência pelo tempo.
>
> **Conta.** Φ = 0,8 · 10 · 15 / 0,20 = 600 W. Em 3600 s, Q = 600 · 3600 = 2 160 000 J.
>
> **Resposta.** O fluxo é de 600 W, e passam 2,16 · 10⁶ J por hora.

> [!pegadinha]
> Dizer que o metal "é frio" ou que a lã "esquenta". A lã e o isopor são isolantes: impedem a **troca** de calor, e por isso agasalham, ao reter o ar entre as fibras. O metal só parece mais frio ao toque porque retira calor da mão com rapidez, mesmo estando na mesma temperatura da madeira.

## Convecção

Na **convecção**, o calor é levado pelo **movimento do próprio fluido** (líquidos e gases). O fluido aquecido se dilata, fica menos denso e **sobe**; o fluido frio, mais denso, **desce**, formando correntes. A convecção não ocorre no vácuo nem nos sólidos.

Aplicações:

- **Geladeira:** o congelador fica na parte de cima, para que o ar frio, mais denso, desça e o quente suba, estabelecendo a circulação interna.
- **Ar-condicionado e aquecedor:** o ar-condicionado se instala no alto, e o aquecedor, embaixo.
- **Brisas:** durante o dia a terra esquenta mais depressa que o mar (calor específico menor); o ar quente sobre a terra sobe e o ar do mar entra para ocupar o lugar, formando a **brisa marítima**. À noite o fenômeno se inverte, com a **brisa terrestre**.
- **Correntes oceânicas e ventos:** são grandes correntes de convecção que redistribuem o calor do planeta e participam do ciclo da água.

## Irradiação

A **irradiação** é a transmissão de energia por **ondas eletromagnéticas** (como o infravermelho), que se propagam **também no vácuo**. É a maneira pela qual o calor do Sol chega à Terra. Todo corpo emite radiação térmica, tanto mais quanto maior sua temperatura.

Os corpos **escuros e foscos** absorvem e emitem mais radiação; os **claros e polidos** refletem mais. Por isso se usam roupas claras no calor e carros escuros esquentam mais ao sol.

A **garrafa térmica** combina três cuidados: vácuo entre as duas paredes de vidro (impede condução e convecção), superfícies internas espelhadas (refletem a radiação) e tampa isolante.

> [!atencao] Efeito estufa
> A radiação do Sol atravessa a atmosfera e aquece o solo. O solo reemite infravermelho, que é em parte retido por gases como o dióxido de carbono e o vapor de água. Esse **efeito estufa** natural mantém a Terra habitável, mas o aumento dessa retenção por poluição eleva a temperatura média do planeta.

```svg Brisa marítima: convecção durante o dia
<svg viewBox="0 0 560 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="20" y="130" width="250" height="50" fill="none" stroke="#2563eb" stroke-width="2"/>
  <rect x="270" y="130" width="270" height="50" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <text x="90" y="160" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">mar (mais frio)</text>
  <text x="340" y="160" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">terra (mais quente)</text>
  <path d="M370 120 L370 40" stroke="#d4301f" stroke-width="3" fill="none"/>
  <polygon points="364,50 370,32 376,50" fill="#d4301f"/>
  <path d="M370 40 L150 40" stroke="#d4301f" stroke-width="3" fill="none"/>
  <path d="M150 40 L150 110" stroke="#2563eb" stroke-width="3" fill="none"/>
  <path d="M150 118 L340 118" stroke="#2563eb" stroke-width="3" fill="none"/>
  <polygon points="330,112 348,118 330,124" fill="#2563eb"/>
  <text x="20" y="20" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">O ar quente sobe sobre a terra e o ar do mar o substitui</text>
</svg>
```

> [!bizu]
> Para identificar o processo, pergunte: **o que se desloca?** Se são as partículas de um fluido, é convecção. Se a energia passa de partícula a partícula, sem deslocamento de matéria, é condução. Se chega por onda, inclusive no vácuo, é irradiação.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Identificação:** dizer qual processo explica uma situação cotidiana (panela, geladeira, Sol, brisa).
- **Vácuo:** qual dos processos não ocorre no vácuo (condução e convecção) e qual ocorre (irradiação).
- **Fourier:** efeito de dobrar a área ou a espessura sobre o fluxo.
- **Garrafa térmica e cores:** por que se usam paredes espelhadas, vácuo e roupas claras.

## Mapa da seção

| Processo | Meio | Característica |
| --- | --- | --- |
| Condução | Sólidos (principalmente) | Sem deslocamento de matéria |
| Convecção | Líquidos e gases | O fluido quente sobe e o frio desce |
| Irradiação | Qualquer meio e vácuo | Ondas eletromagnéticas |

### Para fixar

- A condução transfere energia de partícula a partícula, sem deslocar matéria.
- Os metais são bons condutores, e a lã, o isopor e o ar são isolantes.
- A lei de Fourier é Φ = k·A·ΔT/L: o fluxo cresce com a área e diminui com a espessura.
- A convecção ocorre em fluidos, com o quente subindo e o frio descendo.
- As brisas e as correntes oceânicas são exemplos de convecção.
- A irradiação ocorre por ondas eletromagnéticas e se propaga também no vácuo.
- Os corpos escuros absorvem mais radiação, e os claros e polidos refletem mais.
- A garrafa térmica usa vácuo e paredes espelhadas para reduzir as três formas de transmissão.
