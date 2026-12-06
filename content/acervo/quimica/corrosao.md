---
id: "quimica/corrosao"
titulo: "Corrosão e proteção dos metais"
objetivo: "Explicar a corrosão como processo eletroquímico e escolher o método de proteção adequado a cada metal."
materias: ["quimica"]
base: [{"aula": "quimica/a14", "paginas": "145-147"}]
edital: ["geral:2.6c"]
prerequisitos: ["quimica/pilhas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-18"
fontes: ["OpenStax, Chemistry 2e, 17.6 Corrosion — https://openstax.org/books/chemistry-2e/pages/17-6-corrosion — consultado em 2026-11-25", "OpenStax, Chemistry 2e, Appendix L, Standard Electrode Potentials — https://openstax.org/books/chemistry-2e/pages/l-standard-electrode-half-cell-potentials — consultado em 2026-11-25"]
notas: ""
---

Corrosão é a deterioração de um material pela ação do meio. Nos metais, ela é em geral um processo eletroquímico espontâneo: o metal perde elétrons e volta a formar compostos parecidos com os minérios de onde saiu. A ferrugem do ferro, o escurecimento da prata e o esverdeamento do cobre são os exemplos clássicos. As questões pedem as condições que aceleram o ataque e a lógica de cada forma de proteção.

> [!objetivos]
> - Descrever a formação da ferrugem com as semirreações de ânodo e cátodo.
> - Reconhecer os fatores que aceleram a corrosão.
> - Diferenciar passivação, revestimentos, ânodo de sacrifício e proteção catódica por corrente.
> - Usar potenciais de redução para dizer qual metal se oxida primeiro.

## A corrosão como pilha

Na superfície de um metal úmido formam-se, espontaneamente, minúsculas **pilhas**. Uma região se comporta como **ânodo** e se oxida; outra, como **cátodo**, onde um oxidante do meio é reduzido. Os elétrons passam pelo próprio metal e a água com íons dissolvidos faz o papel do eletrólito.

Os principais oxidantes são o oxigênio do ar e a água. A tabela mostra os potenciais envolvidos na corrosão do ferro.

| Semirreação de redução | E° (V) | Situação |
| --- | --- | --- |
| Fe²⁺ + 2 e⁻ → Fe | −0,45 | referência do ferro |
| 2 H₂O + 2 e⁻ → H₂ + 2 OH⁻ | −0,41 em pH 7 | água como oxidante |
| O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻ | +0,40 com OH⁻ 1 mol/L; cerca de +0,82 em pH 7 | oxigênio em meio neutro ou básico |
| O₂ + 4 H⁺ + 4 e⁻ → 2 H₂O | +1,23 | oxigênio em meio ácido |

O ferro quase não se oxida só com água sem oxigênio, porque os dois potenciais são muito próximos. Com **oxigênio e água** juntos, a diferença é grande e a corrosão avança.

### Formação da ferrugem

No ponto anódico o ferro passa à solução:

    Ânodo:  Fe → Fe²⁺ + 2 e⁻

No cátodo, geralmente perto da borda de uma gota, onde há mais oxigênio, ocorre:

    Cátodo (redução): O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻

Os íons Fe²⁺ formam hidróxido de ferro(II), que o oxigênio oxida a ferro(III). O produto marrom é o **óxido de ferro(III) hidratado**, Fe₂O₃·nH₂O, a ferrugem. A camada é porosa e se solta, expondo metal novo: por isso a corrosão do ferro **continua**.

O esquema mostra a sequência.

```mermaid Etapas da formação da ferrugem
flowchart LR
  A[Fe oxida a Fe²⁺] --> B[Elétrons passam pelo metal]
  B --> C[O₂ reduz a OH⁻]
  C --> D[Hidróxido de ferro II]
  D --> E[Oxida a Fe³⁺]
  E --> F[Ferrugem hidratada]
```

> [!pegadinha] Quem se oxida e quem se reduz
> Na ferrugem o **ferro é o agente redutor** (sofre oxidação) e o **oxigênio é o agente oxidante**. A água é reagente e meio de condução. Falar em ferro "reduzido" na formação da ferrugem inverte o processo.

### Fatores que aceleram

- **Umidade**: sem água não há eletrólito, e o ataque fica muito lento.
- **Oxigênio**: é o principal oxidante.
- **Sais dissolvidos**: aumentam a condutividade iônica do eletrólito. Por isso a maresia castiga estruturas no litoral.
- **Acidez**: o H⁺ torna a redução do oxigênio mais favorável.
- **Contato entre metais diferentes**: o mais reativo vira ânodo e se corrói mais depressa (corrosão galvânica).
- **Temperatura**: costuma aumentar a velocidade das reações.

> [!exemplo] Cais do Porto do Recife
> Uma grade de aço sem pintura instalada junto ao mar enferruja muito antes de outra idêntica em uma cidade seca do interior. A névoa salina molha o metal e leva íons que fecham o circuito das micropilhas.

### Outros metais

O **cobre** exposto ao ar úmido escurece e, com o tempo, ganha a pátina esverdeada, formada por carbonatos e sulfatos básicos de cobre. A pátina adere e protege o metal abaixo. A **prata** escurece ao formar sulfeto de prata, Ag₂S, em contato com compostos de enxofre.

## Formas de proteção

Para evitar a oxidação indesejada, impede-se o contato do metal com o meio ou faz-se com que ele atue como cátodo, de modo que outra espécie se oxide preferencialmente.

### Passivação

Alguns metais, como alumínio, cromo, zinco e titânio, formam uma película fina de óxido **aderente e impermeável** que interrompe a oxidação. O metal fica **passivado**. Isso explica por que o alumínio, mais reativo que o ferro, resiste bem ao tempo. O **aço inoxidável** é uma liga de ferro com cromo (em geral, acima de cerca de 10,5%), cujo óxido de cromo protege a superfície.

> [!atencao] Reativo não é sinônimo de corroído
> Um metal de potencial muito baixo pode resistir à corrosão se formar óxido protetor. O ferro corrói porque o seu óxido hidratado não protege.

### Revestimentos e ânodo de sacrifício

A **barreira** mais simples é a pintura (há tintas epóxi muito resistentes), o esmalte, o plástico ou o óleo, que isolam o metal de água e oxigênio. Um risco na tinta expõe o metal, e a corrosão recomeça ali.

Na **galvanização**, o aço recebe uma camada de **zinco**. Enquanto inteira, ela é barreira. Quando é riscada, o zinco, de potencial menor (−0,76 V) que o do ferro, oxida no lugar dele. O ferro vira cátodo.

O mesmo princípio é usado nos **ânodos de sacrifício**: blocos de magnésio ou zinco ligados por um fio a tubulações enterradas, tanques ou cascos de navios. O bloco se consome e deve ser substituído de tempos em tempos. Essa é uma forma de **proteção catódica**.

Também existe a proteção catódica **por corrente impressa**: uma fonte externa liga a estrutura ao polo negativo e injeta elétrons nela, impedindo a oxidação.

> [!pegadinha] Zinco ou estanho
> A **folha de flandres** é aço coberto de estanho (E° = −0,14 V), metal menos reativo que o ferro. Intacta, a camada protege; riscada, o ferro vira **ânodo** e corrói **mais depressa**. Com zinco acontece o contrário: o ferro continua protegido.

Para escolher o metal de sacrifício, o critério é ter potencial de redução **menor** que o do ferro. Magnésio (−2,37 V) e zinco servem; cobre (+0,34 V) e chumbo (−0,13 V) aceleram a corrosão do ferro quando em contato.

> [!resolvido] Escolha do protetor
> Um reservatório de aço precisa de um bloco metálico protetor. Estão disponíveis Cu (+0,34 V), Sn (−0,14 V) e Mg (−2,37 V). Qual usar?
>
> O protetor deve ser mais facilmente oxidado que o ferro (−0,45 V). Só o magnésio tem potencial menor. A ddp entre os pares é −0,45 − (−2,37) = +1,92 V, a favor da oxidação do magnésio.
>
> Resposta: magnésio.

## Mapa da seção

A tabela resume como cada método atua.

| Método | Como protege | Se a camada é riscada |
| --- | --- | --- |
| Pintura ou plástico | barreira | metal exposto corrói |
| Passivação | óxido aderente | em geral se refaz |
| Zinco (galvanização) | barreira e sacrifício | ferro segue protegido |
| Estanho | barreira | ferro corrói mais depressa |
| Bloco de Mg ou Zn | sacrifício | não se aplica |
| Corrente impressa | força o ferro a ser cátodo | proteção enquanto há energia |

### Para fixar

- A corrosão metálica é uma pilha espontânea com ânodo e cátodo na própria superfície.
- A ferrugem precisa de oxigênio e água e é óxido de ferro(III) hidratado.
- Sais dissolvidos e acidez aceleram o ataque.
- O ânodo de sacrifício tem potencial de redução menor que o do metal protegido.
- Zinco protege o ferro mesmo riscado; estanho riscado acelera a corrosão.
- Alumínio e cromo resistem porque formam óxido que passiva a superfície.
