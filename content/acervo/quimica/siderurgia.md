---
id: "quimica/siderurgia"
titulo: "Siderurgia: ferro-gusa e aço"
objetivo: "Explicar as reações do alto-forno, diferenciar ferro-gusa de aço e relacionar o aço ao comportamento em incêndios."
materias: ["quimica"]
base: [{"complemento": "quim-aplicada-complementos.md", "parte": "Parte 1 — Siderurgia"}]
edital: ["geral:4.6"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-20"
fontes: ["CONAMA, documento com definições de alto-forno e dessulfuração de gusa (resumo da busca) — https://conama.mma.gov.br/index.php?id=18541&option=com_sisconama&task=documento.download — consultado em 2026-11-25", "UFMG, repositório (aciaria LD: remoção de C, Si e Mn com oxigênio), resumo da busca — https://repositorio.ufmg.br/server/api/core/bitstreams/197fb394-e165-4bfa-ae4e-8ef0d608f305/content — consultado em 2026-11-25"]
notas: "947 palavras, acima da faixa (referência 730): inclui exercício resolvido, comportamento no fogo e corrosão, pedidos no complemento de base. Temperaturas e teores conferidos só em parte (ver relatório)."
---

**Siderurgia** é o conjunto de processos que transforma o minério de ferro em ferro-gusa e, depois, em aço. O aço está em vigas, tubulações, veículos e ferramentas. As provas pedem as reações do alto-forno, o papel de cada matéria-prima e a diferença de composição entre gusa e aço. Para quem atua em incêndios, o comportamento do aço aquecido também importa.

> [!objetivos]
> - Indicar o papel de cada matéria-prima do alto-forno.
> - Escrever as reações de redução do minério e de formação da escória.
> - Diferenciar ferro-gusa e aço pelo teor de carbono e pelas propriedades.
> - Explicar o conversor de oxigênio e o efeito do calor no aço.

## O alto-forno

O **alto-forno** é uma torre revestida de material refratário. A carga sólida entra pelo topo e desce, enquanto os gases quentes sobem. O ar aquecido é soprado perto da base, onde a temperatura passa de 1500 °C.

| Matéria-prima | Fórmula principal | Função |
| --- | --- | --- |
| Hematita ou magnetita | Fe₂O₃ ou Fe₃O₄ | fonte do ferro |
| Coque ou carvão vegetal | C | combustível e redutor |
| Calcário | CaCO₃ | fundente das impurezas |
| Ar quente | O₂ | queima do carbono |

O **coque** é o carvão mineral aquecido sem ar, rico em carbono. O **fundente** reage com as impurezas e as transforma numa mistura que se separa do metal.

```mermaid Caminho dos materiais no alto-forno
flowchart TD
  A[Minério, coque e calcário] --> B[Gases redutores sobem]
  C[Ar quente na base] --> B
  B --> D[Óxido de ferro é reduzido]
  D --> E[Ferro-gusa no fundo]
  D --> F[Escória flutua sobre o gusa]
```

### Reações principais

Primeiro o carbono queima. Depois o CO₂ encontra mais carbono e forma monóxido de carbono, o principal **agente redutor**.

    C + O₂ → CO₂

    CO₂ + C → 2 CO

O CO retira o oxigênio do óxido de ferro. O ferro se reduz e o carbono do CO se oxida.

    Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂

    Fe₃O₄ + 4 CO → 3 Fe + 4 CO₂

O calcário se decompõe, e o óxido de cálcio, básico, reage com a sílica, ácida, formando silicato de cálcio, a **escória**.

    CaCO₃ → CaO + CO₂

    CaO + SiO₂ → CaSiO₃

A escória é menos densa que o ferro líquido e flutua sobre ele, o que permite separar os dois. Ela protege o metal e é aproveitada, por exemplo, na indústria do cimento. A queima do carbono e a redução do minério tornam a siderurgia uma grande emissora de CO₂.

> [!resolvido] Massa de ferro a partir da hematita
> Enunciado: quanto ferro se obtém de 320 g de Fe₂O₃ puro, com reação completa? Use Fe = 56 e O = 16.
> Passo 1: a massa molar do Fe₂O₃ é 2 × 56 + 3 × 16 = 160 g/mol.
> Passo 2: 320 g são 2 mols de Fe₂O₃.
> Passo 3: pela equação, cada mol dá 2 mols de Fe, no total 4 mols.
> Resposta: 4 × 56 = 224 g de ferro.

> [!pegadinha] Quem reduz o minério
> O principal redutor do óxido de ferro no alto-forno é o **CO**, formado a partir do coque. O calcário **não** reduz o ferro: serve para remover impurezas na escória.

## Ferro-gusa e aço

O produto do alto-forno é o **ferro-gusa**, liga de ferro com muito carbono e impurezas como silício, manganês, fósforo e enxofre. Ele é duro e quebradiço. Pode passar antes por uma **dessulfuração**, com cal ou carbeto de cálcio.

| Característica | Ferro-gusa | Aço |
| --- | --- | --- |
| Carbono | cerca de 3,5% a 4,5% | abaixo de cerca de 2% |
| Impurezas | em quantidade alta | controladas |
| Propriedades | duro e frágil | resistente, dúctil e maleável |
| Uso | matéria-prima | vigas, tubos e peças |

Nos aços comuns, o carbono costuma ficar entre cerca de 0,05% e 1%. Quanto mais carbono, maior a dureza e menor a ductilidade, isto é, a capacidade de se deformar sem romper.

### Conversor de oxigênio

Para virar aço, o gusa líquido, muitas vezes com sucata, vai a um **conversor** onde se sopra oxigênio puro (processo LD). O oxigênio **oxida** o excesso de carbono e as impurezas.

    C + O₂ → CO₂

    2 C + O₂ → 2 CO

Os gases de carbono saem. Os óxidos de silício, manganês e fósforo se unem à cal adicionada e formam escória. Depois ajusta-se a composição com elementos de liga. O **aço inoxidável** contém cromo, a partir de cerca de 10,5%, e muitas vezes níquel. Manganês, molibdênio e vanádio melhoram outras propriedades.

> [!atencao] Sentido contrário
> No alto-forno o ferro é **reduzido** (ganha elétrons). No conversor o carbono é **oxidado**, e o teor dele cai.

## O aço no fogo e na corrosão

O aço não queima como a madeira, mas **perde resistência** ao ser aquecido. Em torno de 550 °C, já perdeu boa parte da capacidade de carga. Em um incêndio, vigas metálicas podem ceder sem aviso, mesmo sem derreter. Por isso são protegidas com revestimentos isolantes.

> [!exemplo] Galpão em chamas
> Num galpão de estrutura metálica no Recife, a equipe observa vigas deformadas e muito calor junto ao teto. O risco de colapso existe, mesmo sem o aço derreter, e o resfriamento e o isolamento da área são prioridade.

Com água e oxigênio, o ferro enferruja:

    4 Fe + 3 O₂ + 2n H₂O → 2 Fe₂O₃·nH₂O

Pintura, **galvanização** (revestimento de zinco) e **ânodo de sacrifício**, um metal mais reativo como zinco ou magnésio, protegem a peça.

## Mapa da seção

A tabela resume o percurso do minério ao aço.

| Etapa | Entra | Sai |
| --- | --- | --- |
| Alto-forno | minério, coque, calcário, ar | ferro-gusa, escória e gases |
| Conversor | gusa, sucata, O₂, cal | aço, escória e gases |
| Ajuste de liga | aço e elementos | aço-liga |

### Para fixar
- No alto-forno, o coque fornece calor e forma CO, o principal redutor.
- A redução da hematita segue Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂.
- O calcário é o fundente que leva a sílica para a escória.
- Ferro-gusa tem muito carbono e é frágil.
- O aço tem menos de cerca de 2% de carbono e é dúctil e maleável.
- No conversor, o oxigênio oxida o carbono e as impurezas.
- O aço perde resistência com o calor e pode colapsar em incêndios.
