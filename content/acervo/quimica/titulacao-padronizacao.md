---
id: "quimica/titulacao-padronizacao"
titulo: "Titulação e padronização de soluções"
objetivo: "Interpretar titulações e curvas de pH, calcular concentrações e teores e padronizar soluções com padrões primários."
materias: ["quimica"]
base: [{"aula": "quimica/a10", "paginas": "26-41"}]
edital: ["geral:1.8c"]
prerequisitos: ["quimica/concentracao-solucoes"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 4.5 Quantitative Chemical Analysis — https://openstax.org/books/chemistry-2e/pages/4-5-quantitative-chemical-analysis — consultado em 2026-11-25", "OpenStax Chemistry 2e, 14.7 Acid-Base Titrations — https://openstax.org/books/chemistry-2e/pages/14-7-acid-base-titrations — consultado em 2026-11-25", "UFJF, NUPIS, roteiro de práticas de análise volumétrica QUI 094 (PDF no portal www2.ufjf.br/nupis) — consultado em 2026-11-25"]
notas: "Cerca de 50% da referência: o material-base gasta várias páginas em comentários de questões e em uma tabela longa de indicadores; os conceitos foram todos cobertos, com precipitação, complexação e retrotitulação acrescentadas. Avisos de cobertura referem-se a notação e indicadores raros (bromocresol, tornassol, alizarina)."
---

Quanto ácido há no vinagre? Qual a concentração real de uma solução de soda preparada na véspera? A **titulação** responde a perguntas assim medindo o volume de um reagente de concentração conhecida necessário para reagir com a amostra. Esta seção explica o vocabulário da técnica, os cálculos, o comportamento do pH, a escolha do indicador e a padronização.

Concentração molar é o número de mols por litro de solução, e n = M · V.

> [!objetivos]
> - Definir titulante, titulado, ponto de equivalência e ponto final.
> - Calcular concentrações e teores a partir do volume gasto e da equação balanceada.
> - Calcular o pH em etapas de uma titulação entre ácido e base fortes e comparar curvas.
> - Escolher o indicador adequado.
> - Explicar padronização, padrão primário, padrão secundário e fator de correção.

## O que é uma titulação

A **análise volumétrica**, ou titulométrica, determina quanto há de uma substância a partir de volumes medidos. Os papéis são:

- **analito**: a espécie que se quer quantificar;
- **titulado**: a solução que contém o analito, em geral no erlenmeyer;
- **titulante**: a solução adicionada aos poucos, em geral na bureta;
- **solução padrão**: a de concentração conhecida com exatidão, que costuma ser o titulante.

O volume da amostra é medido com pipeta volumétrica e transferido ao erlenmeyer. Juntam-se água e gotas de indicador. O titulante goteja, com agitação, até a mudança de cor. Lê-se o volume na bureta, e o procedimento é repetido, em geral três vezes, para tirar a média dos valores concordantes.

A água acrescentada ao erlenmeyer não precisa ser medida com exatidão, porque não muda o número de mols do analito.

```mermaid Sequência de uma titulação
flowchart LR
  A[Pipetar a amostra] --> B[Juntar indicador]
  B --> C[Gotejar titulante]
  C --> D[Parar na viragem]
  D --> E[Ler volume e calcular]
```

### Requisitos da reação

Para servir de base a uma titulação, a reação precisa:

- ser **rápida**;
- ter **estequiometria conhecida**, sem reações paralelas relevantes;
- ser praticamente **completa**;
- permitir **detectar o fim**, por cor, precipitado ou instrumento.

A tabela mostra os grandes tipos, conforme a reação usada.

| Tipo | Reação | Exemplo de aplicação |
| --- | --- | --- |
| Neutralização | ácido + base | acidez do vinagre |
| Oxirredução | transferência de elétrons | água oxigenada com permanganato |
| Complexação | formação de complexo, com EDTA | cálcio e magnésio na água (dureza) |
| Precipitação | formação de sólido pouco solúvel | cloreto com nitrato de prata |

Na determinação de cloreto com prata, o método de **Mohr** usa cromato como indicador, o de **Volhard** é uma retrotitulação com tiocianato e o de **Fajans** usa indicador de adsorção. No permanganato, o próprio titulante, roxo, serve de indicador: o excesso deixa um rosa persistente.

### Ponto de equivalência e ponto final

O **ponto de equivalência** é o instante em que as quantidades de titulante e de analito estão exatamente na proporção da equação. É um valor teórico, ligado à estequiometria. O **ponto final**, ou ponto de viragem, é o que se observa: a cor do indicador ou o sinal do instrumento. A diferença entre os dois volumes é o **erro da titulação**.

Um bom método torna esse erro desprezível. Um pHmetro ou um condutivímetro também localizam o fim, pela forma da curva.

> [!pegadinha] Equivalência não é neutralidade
> No ponto de equivalência, as quantidades são estequiométricas. O pH só vale 7 (a 25 °C) quando ácido **e** base são fortes. Com um deles fraco, o sal formado altera o pH.

## Cálculos de titulação

Para a reação genérica a A + b T → produtos, no ponto de equivalência:

    n(A) / a = n(T) / b
    n(T) = M(T) · V(T)

Quando a proporção é 1:1, reduz-se a M_A · V_A = M_T · V_T. Fora desse caso, os coeficientes são obrigatórios.

> [!resolvido] Proporção um para um
> **Enunciado:** 20,0 mL de amônia aquosa são titulados com 32,0 mL de HCl 0,100 mol/L. Qual a concentração da amônia?
>
> **Raciocínio:** NH₃ + HCl → NH₄Cl. n(HCl) = 0,100 · 32,0 = 3,20 mmol, igual ao de NH₃. M = 3,20 / 20,0.
>
> **Resposta:** 0,160 mol/L.

> [!resolvido] Proporção um para dois com diluição
> **Enunciado:** 10,0 mL de uma solução de H₂SO₄ são levados a 100 mL. Uma alíquota de 20,0 mL dessa diluição consome 24,0 mL de NaOH 0,100 mol/L. Qual a concentração original?
>
> **Raciocínio:** H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O. n(NaOH) = 2,40 mmol; n(ácido) = 1,20 mmol em 20,0 mL, isto é, 0,0600 mol/L. A diluição foi de 10 vezes.
>
> **Resposta:** 0,600 mol/L.

Um atalho que poupa tempo: concentração em mol/L vezes volume em mL dá o resultado em **mmol**, sem converter para litros.

### Teor em uma amostra

Para obter porcentagens, converta mols do analito em massa e compare com a massa ou o volume da amostra.

> [!resolvido] Acidez de um vinagre
> **Enunciado:** 10,0 mL de vinagre são diluídos a 100 mL. Uma alíquota de 25,0 mL gasta 17,0 mL de NaOH 0,100 mol/L. Qual o teor de ácido acético (60 g/mol), em % m/v?
>
> **Raciocínio:** n = 1,70 mmol em 25 mL, logo 6,80 mmol nos 100 mL, que vieram de 10,0 mL de vinagre. Massa = 0,00680 · 60 = 0,408 g em 10,0 mL.
>
> **Resposta:** 4,08% m/v.

### Titulação de retorno

Quando o analito reage devagar ou é um sólido pouco solúvel, junta-se um **excesso conhecido** de reagente e titula-se a sobra. É a **retrotitulação**.

> [!resolvido] Carbonato em um calcário
> **Enunciado:** 0,500 g de calcário recebem 50,0 mL de HCl 0,200 mol/L. O excesso consome 12,0 mL de NaOH 0,200 mol/L. Qual o teor de CaCO₃ (100,1 g/mol), supondo-o o único componente que reage?
>
> **Raciocínio:** HCl adicionado: 10,0 mmol. Sobra: 2,40 mmol. Consumido: 7,60 mmol. Como CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂, há 3,80 mmol de carbonato, ou 0,380 g.
>
> **Resposta:** cerca de 76% em massa.

## Outras volumetrias

### Precipitação

Na **argentometria**, o titulante é o nitrato de prata, e o cloreto sai da solução como AgCl, na proporção 1:1. No método de **Mohr**, o cromato de potássio funciona como indicador: depois que o cloreto se esgota, o excesso de Ag⁺ forma cromato de prata, de cor avermelhada. O meio precisa ser aproximadamente neutro. Em meio ácido, o cromato é convertido em dicromato; em meio muito básico, a prata precipita como óxido.

No método de **Volhard**, adiciona-se excesso de prata em meio **ácido**, e a sobra é titulada com tiocianato, tendo ferro(III) como indicador. No de **Fajans**, um corante, como a fluoresceína, adsorve-se na superfície do precipitado e muda de cor no fim.

> [!resolvido] Cloreto pelo nitrato de prata
> **Enunciado:** 25,0 mL de uma água gastam 8,40 mL de AgNO₃ 0,0500 mol/L. Quantos mg/L de Cl⁻ (35,45 g/mol) ela contém?
>
> **Raciocínio:** n(Ag⁺) = 0,0500 · 8,40 = 0,420 mmol = n(Cl⁻). Massa = 0,420 · 35,45 = 14,9 mg em 25,0 mL, ou 14,9 · 40 por litro.
>
> **Resposta:** cerca de 596 mg/L.

### Complexação e dureza

O **EDTA** é um agente que envolve o íon metálico e forma um complexo, em geral na proporção **1:1**, qualquer que seja a carga do cátion. Com ele se determina a **dureza** da água, a soma de cálcio e magnésio, em meio tamponado em pH próximo de 10 e com o indicador negro de eriocromo T (NET). A cor passa de vinho para azul quando o EDTA retira o metal do indicador. O resultado costuma ser expresso como se todo o metal fosse carbonato de cálcio.

> [!resolvido] Dureza total
> **Enunciado:** 50,0 mL de água consomem 12,0 mL de EDTA 0,0100 mol/L. Qual a dureza em mg/L de CaCO₃ (100,1 g/mol)?
>
> **Raciocínio:** n(EDTA) = 0,120 mmol = n(Ca²⁺ + Mg²⁺). Como CaCO₃: 0,120 · 100,1 = 12,0 mg em 50,0 mL, isto é, 20 vezes mais por litro.
>
> **Resposta:** cerca de 240 mg/L de CaCO₃.

### Oxirredução

Aqui a proporção vem da troca de elétrons. Na determinação da água oxigenada com permanganato, em meio ácido:

    2 MnO₄⁻ + 5 H₂O₂ + 6 H⁺ → 2 Mn²⁺ + 5 O₂ + 8 H₂O

Cada 2 mol de permanganato correspondem a 5 mol de peróxido. Assim, 10,0 mmol de MnO₄⁻ gastos indicam 25,0 mmol de H₂O₂. Na iodometria, o iodo liberado é titulado com tiossulfato, e o amido marca o fim pela perda da cor azul.

## Erros de titulação

O erro absoluto é a diferença entre o volume observado e o de equivalência, e o erro relativo o expressa em porcentagem:

    erro (%) = (V_final − V_equivalência) / V_equivalência × 100

Com equivalência em 20,00 mL e viragem em 20,10 mL, o erro é +0,10 mL, ou +0,5%. O sinal positivo indica titulante em excesso. Há erros próprios do método, como a faixa do indicador; erros instrumentais, como bureta mal calibrada; e erros do operador, como a leitura em paralaxe ou a bolha na ponta da bureta. Repetir a titulação e comparar os volumes revela resultados discordantes, mas não corrige um desvio que se repete em todas as medidas, como o de um titulante com concentração anotada de forma errada.

## Curvas de titulação ácido-base

A **curva de titulação** mostra o pH em função do volume adicionado. Lembre que pH = −log[H⁺] e que, a 25 °C, pH + pOH = 14.

### Ácido forte com base forte

Considere 25,0 mL de HCl 0,100 mol/L (2,50 mmol) titulados com NaOH 0,100 mol/L. Há quatro situações:

1. **Antes de começar:** [H⁺] = 0,100 mol/L, pH = 1,00.
2. **Antes da equivalência (10,0 mL):** restam 2,50 − 1,00 = 1,50 mmol de H⁺ em 35,0 mL; [H⁺] = 0,0429 e pH = 1,37.
3. **Na equivalência (25,0 mL):** só há água e NaCl; pH = 7,00.
4. **Depois (30,0 mL):** sobram 0,50 mmol de OH⁻ em 55,0 mL; pOH = 2,04 e pH = 11,96.

Em todos os casos usa-se o **volume total**. Perto da equivalência, uma gota provoca um salto brusco de pH, a chamada região de inflexão. Se a base for o titulado e o ácido o titulante, a curva é invertida: começa alta e termina baixa.

Calcular o pH intermediário dividindo a sobra apenas pelo volume inicial da amostra é um erro frequente, porque a concentração depende da soma dos volumes.

### Ácido fraco com base forte

Com o ácido acético no lugar do HCl, a curva muda em quatro aspectos:

- começa em pH mais alto (cerca de 2,9), porque o ácido se ioniza pouco;
- há um trecho quase plano, a **região tampão**, em que coexistem o ácido e o acetato;
- na **metade** do volume de equivalência, [ácido] = [base conjugada] e **pH = pKa** (4,74);
- na equivalência, o pH é maior que 7 (cerca de 8,7), porque o acetato hidrolisa gerando OH⁻.

O gráfico compara as duas titulações, feitas com as mesmas concentrações e volumes.

```grafico pH em função do volume de NaOH para um ácido forte e um fraco
{"tipo": "linhas", "titulo": "25,0 mL de ácido 0,100 mol/L com NaOH 0,100 mol/L", "eixoX": "volume de NaOH (mL)", "eixoY": "pH", "series": [{"rotulo": "HCl", "x": [0, 10, 20, 24, 25, 26, 30, 40], "y": [1.0, 1.37, 1.95, 2.69, 7.0, 11.29, 11.96, 12.36]}, {"rotulo": "ácido acético", "x": [0, 10, 20, 24, 25, 26, 30, 40], "y": [2.87, 4.56, 5.34, 6.12, 8.72, 11.29, 11.96, 12.36]}]}
```

Depois da equivalência, as curvas quase coincidem, pois o pH é comandado pelo excesso de base forte.

Para **base fraca com ácido forte**, como amônia com HCl, o raciocínio é o espelho: o pH na equivalência é **menor que 7**, pelo íon amônio. A tabela resume.

| Titulação | pH na equivalência | Indicador usual |
| --- | --- | --- |
| Forte com forte | 7 | azul de bromotimol, fenolftaleína ou vermelho de metila |
| Ácido fraco, base forte | maior que 7 | fenolftaleína |
| Base fraca, ácido forte | menor que 7 | vermelho de metila ou alaranjado de metila |

## Indicadores

Um **indicador ácido-base** é um ácido ou base fraca cuja forma protonada tem cor diferente da desprotonada. A mudança acontece numa **faixa de viragem**, e não num pH exato.

A tabela lista as faixas aproximadas dos indicadores mais citados.

| Indicador | Faixa de pH | Cor abaixo → acima |
| --- | --- | --- |
| Alaranjado de metila | 3,1 a 4,4 | vermelho → amarelo |
| Vermelho de metila | 4,4 a 6,2 | vermelho → amarelo |
| Azul de bromotimol | 6,0 a 7,6 | amarelo → azul |
| Fenolftaleína | 8,2 a 10,0 | incolor → rosa |

A escolha segue um critério: a faixa de viragem deve estar **dentro do salto** de pH, o mais perto possível do ponto de equivalência. Na titulação forte com forte, o salto é amplo e vários indicadores servem. Para o ácido acético com NaOH, o alaranjado de metila viraria muito antes da equivalência e causaria erro grande.

Bastam poucas gotas. Como o indicador também é ácido ou base, o excesso dele consome titulante e aumenta o erro. A cor deve ser comparada sobre um fundo branco, e o ponto final é a primeira mudança que persiste após agitação, em geral por cerca de 30 segundos.

## Padronização

Muitas soluções não podem ter a concentração garantida apenas pela pesagem. O NaOH é **higroscópico** e absorve CO₂. O HCl concentrado é volátil. Soluções de ferro(II) se oxidam no ar. **Padronizar** é determinar a concentração real por comparação com uma referência, em geral por titulação.

### Padrão primário e padrão secundário

**Padrão primário** é uma substância que pode ser pesada diretamente como referência. Espera-se dela:

- pureza alta e composição conhecida;
- estabilidade ao ar e à secagem, sem ser higroscópica;
- massa molar elevada, o que reduz o erro relativo da pesagem;
- solubilidade no solvente usado;
- reação rápida e de estequiometria definida.

**Padrão secundário** é uma solução ou substância cuja concentração foi fixada por comparação com um primário. A solução de NaOH já padronizada é um exemplo.

A tabela relaciona padrões primários comuns e o que eles padronizam.

| Padrão primário | Usado para padronizar |
| --- | --- |
| Biftalato (hidrogenoftalato) de potássio | bases, como NaOH |
| Carbonato de sódio | ácidos, como HCl |
| Tetraborato de sódio (bórax) | ácidos |
| Oxalato de sódio | permanganato de potássio |
| Carbonato de cálcio | EDTA |

> [!pegadinha] NaOH como padrão primário
> Um item típico propõe usar NaOH sólido como padrão primário. Está errado: ele absorve água e gás carbônico, e a massa pesada não corresponde ao teor de NaOH.

> [!resolvido] Padronizar a soda
> **Enunciado:** 0,5106 g de biftalato de potássio (204,2 g/mol) consomem 24,80 mL de uma solução de NaOH de concentração nominal 0,100 mol/L. Qual a concentração real?
>
> **Raciocínio:** a reação é 1:1. n = 0,5106 / 204,2 = 0,002500 mol. M = 0,002500 / 0,02480 = 0,1008 mol/L.
>
> **Resposta:** 0,1008 mol/L.

> [!resolvido] Padronizar o ácido
> **Enunciado:** 132,5 mg de Na₂CO₃ (106,0 g/mol) gastam 24,50 mL de HCl até a viragem. Qual a concentração do ácido?
>
> **Raciocínio:** Na₂CO₃ + 2 HCl → 2 NaCl + H₂O + CO₂. n(carbonato) = 1,25 mmol; n(HCl) = 2,50 mmol. M = 2,50 / 24,50.
>
> **Resposta:** 0,102 mol/L.

Com o bórax, a proporção também é 1:2: Na₂B₄O₇ + 2 HCl + 5 H₂O → 4 H₃BO₃ + 2 NaCl. Como o sal usado é decaidratado, a massa molar inclui a água.

### Fator de correção

O **fator de correção** (fc) relaciona a concentração real com a desejada:

    fc = concentração real / concentração nominal
    concentração real = fc · concentração nominal

No exemplo da soda, fc = 0,1008 / 0,100 = 1,008. Rótulos costumam trazer "NaOH 0,1 mol/L, fc = 1,008". Um fator menor que 1 indica solução mais diluída que a nominal. Como a solução pode mudar com o tempo, a padronização é repetida conforme a rotina do laboratório.

## Mapa da seção

A tabela reúne os conceitos centrais.

| Conceito | Em uma frase |
| --- | --- |
| Titulante | solução adicionada pela bureta |
| Equivalência | proporção estequiométrica exata |
| Ponto final | viragem observada |
| Cálculo | n(A)/a = n(T)/b |
| Meia equivalência (ácido fraco) | pH = pKa |
| Padrão primário | referência pesada diretamente |
| Fator de correção | real dividido por nominal |

### Para fixar

- A titulação determina a concentração do analito pelo volume de titulante que reage com ele.
- Ponto de equivalência é estequiométrico; ponto final é o observado; a diferença é o erro.
- Use sempre os coeficientes da equação: em H₂SO₄ com NaOH, a proporção é 1:2.
- Forte com forte dá pH 7 na equivalência; ácido fraco com base forte, acima de 7; base fraca com ácido forte, abaixo de 7.
- O indicador deve virar dentro do salto de pH.
- NaOH não é padrão primário; biftalato de potássio e carbonato de sódio são.
- Na retrotitulação, o consumido é o adicionado menos o excesso.
- fc = concentração real ÷ concentração nominal.
