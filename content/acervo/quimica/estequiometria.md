---
id: "quimica/estequiometria"
titulo: "Estequiometria: relações entre massa, mol e volume"
objetivo: "Calcular massas, quantidades de matéria, partículas e volumes envolvidos em reações a partir da equação balanceada."
materias: ["quimica"]
base: [{"aula": "quimica/a07", "paginas": "11-17"}]
edital: ["geral:2.1b"]
prerequisitos: ["quimica/balanceamento-tentativas", "quimica/mol-massa-molar-volume-molar"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-16"
fontes: ["OpenStax, Chemistry 2e, 4.3 Reaction Stoichiometry — https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 9.3 Stoichiometry of Gaseous Substances, Mixtures, and Reactions — https://openstax.org/books/chemistry-2e/pages/9-3-stoichiometry-of-gaseous-substances-mixtures-and-reactions — consultado em 2026-11-25", "NIST, CODATA Fundamental Physical Constants — https://physics.nist.gov/cuu/Constants/Table/allascii.txt — consultado em 2026-11-25"]
notas: "Os casos com pureza, rendimento e excesso têm seção própria; aqui só são mencionados. Cobertura 0,54 (aviso): faltam termos e números dos exemplos do material-base, não reaproveitados."
---
**Estequiometria** é o cálculo das quantidades que participam de uma reação. Ela responde quanto reagente é preciso, quanto produto se forma e que volume de gás sai. Serve para dimensionar um neutralizante, estimar o gás liberado num incêndio ou o rendimento de um processo industrial. A base é sempre a mesma: a equação balanceada.

> [!objetivos]
> - Ler os coeficientes como proporção em mols.
> - Montar o roteiro de cálculo com massa, mol, partículas e volume.
> - Resolver regras de três com unidades coerentes.
> - Encadear reações sucessivas.

## O que os coeficientes dizem

Uma equação balanceada indica a proporção em que as substâncias reagem e se formam. Em C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O, cada mol de propano consome 5 mol de oxigênio e produz 3 mol de gás carbônico e 4 mol de água. Pelo princípio de conservação dos átomos, essa proporção se mantém em qualquer escala: dobrando o propano, dobra tudo.

A proporção vale em **mols**, não em massa. A razão em massa precisa ser calculada com as massas molares. No exemplo, 44 g de propano consomem 160 g de oxigênio e formam 132 g de CO₂ e 72 g de água. A conservação confirma: 204 g de cada lado.

A tabela abaixo traduz os coeficientes em outras grandezas.

| Relação | Cada mol corresponde a |
| --- | --- |
| Quantidade de matéria | 1 mol |
| Massa | M gramas |
| Partículas | 6,02 × 10²³ entidades |
| Volume de gás, CNTP | 22,4 L |

Para gases à mesma temperatura e pressão, a proporção dos coeficientes também vale diretamente em **volume**. Em N₂ + 3 H₂ → 2 NH₃, 30 L de hidrogênio produzem 20 L de amônia.

> [!pegadinha] Coeficiente não é massa
> A alternativa que diz que “1 g de N₂ reage com 3 g de H₂” confunde mols com gramas. A relação correta é 28 g com 6 g.

## Roteiro de resolução

A maioria dos problemas se resolve em cinco passos. O esquema mostra o caminho central.

```mermaid Roteiro de um cálculo estequiométrico
flowchart LR
  A[Dado em g, L ou partículas] --> B[Converter em mol]
  B --> C[Usar a proporção dos coeficientes]
  C --> D[Converter o mol pedido]
  D --> E[Conferir unidade e bom senso]
```

1. Escreva e **balanceie** a equação.
2. Sublinhe o dado e o que se pede, com suas unidades.
3. Converta o dado em mols ou escreva a proporção diretamente nas unidades pedidas.
4. Monte a regra de três com a proporção dos coeficientes.
5. Calcule e confira se o resultado faz sentido.

### A regra de três em duas linhas

Na primeira linha fica a relação que vem da equação; na segunda, os valores do problema. Cada coluna deve ter a mesma substância e a mesma unidade: grama sob grama, litro sob litro. A multiplicação em cruz isola a incógnita.

Há um atalho: escreva já, na primeira linha, a grandeza de que precisa. Para pedir o volume de um gás, troque o “n mol” do coeficiente por “n × 22,4 L”. Uma única regra de três substitui duas.

Converta só o necessário: se o dado e o pedido estão em volume de gás, nas mesmas condições, use direto os coeficientes; se são massas, as unidades podem ficar em kg ou t, desde que iguais nas duas linhas. Na estruturação da proporção, escreva sempre o nome da substância ao lado de cada número.

### Um mol em quatro roupagens

Cada coeficiente da equação pode ser lido de quatro maneiras equivalentes. Para o oxigênio, 1 mol quer dizer 6,02 × 10²³ moléculas, 32 g e, se estiver gasoso nas CNTP, 22,4 L. Escolha, na primeira linha da regra de três, a forma que combina com o dado e a forma que combina com o pedido. As duas colunas podem usar grandezas diferentes, desde que cada coluna seja coerente consigo mesma.

A tabela mostra as escolhas possíveis para a equação 2 CO + O₂ → 2 CO₂.

| Leitura | 2 CO | 1 O₂ | 2 CO₂ |
| --- | --- | --- | --- |
| Mols | 2 mol | 1 mol | 2 mol |
| Massa | 56 g | 32 g | 88 g |
| Moléculas | 1,2 × 10²⁴ | 6,0 × 10²³ | 1,2 × 10²⁴ |
| Volume, CNTP | 44,8 L | 22,4 L | 44,8 L |

Quem precisa saber quantos litros de oxigênio consomem 14 g de monóxido escolhe a linha da massa para o CO e a do volume para o O₂: 56 g correspondem a 22,4 L, logo 14 g correspondem a 5,6 L. Uma única proporção resolve, sem calcular os mols em separado. Se preferir o caminho mais longo, o resultado é o mesmo: 0,5 mol de CO pede 0,25 mol de O₂, isto é, 5,6 L. Cada candidato pode optar pelo trajeto que lhe pareça mais seguro, mas o curto economiza tempo.

## Relações mais cobradas

Os exemplos seguintes percorrem cada tipo de conversão com a mesma abordagem.

### Mol com mol

> [!resolvido] Queima do etanol
> **Enunciado.** Em C₂H₆O + 3 O₂ → 2 CO₂ + 3 H₂O, quantos mols de oxigênio e de água acompanham a queima de 7 mol de etanol?
> 1. Proporção: 1 : 3 : 2 : 3.
> 2. Oxigênio: 7 × 3 = 21 mol. Água: 7 × 3 = 21 mol.
> **Resposta:** 21 mol de O₂ consumidos e 21 mol de H₂O formados.

### Massa com massa

> [!resolvido] Cal a partir de calcário
> **Enunciado.** Que massa de cal (CaO) se obtém de 500 g de CaCO₃ puro? (Ca = 40, C = 12, O = 16)
> 1. Equação: CaCO₃ → CaO + CO₂.
> 2. Massas molares: 100 g/mol e 56 g/mol.
> 3. 100 g de calcário — 56 g de cal; 500 g — x.
> 4. x = 500 × 56 / 100 = 280 g.
> **Resposta:** 280 g de CaO. Os outros 220 g saem como CO₂.

### Massa com volume de gás

> [!resolvido] Hidrogênio liberado por magnésio
> **Enunciado.** Quantos litros de H₂, nas CNTP, saem quando 12 g de magnésio reagem totalmente com ácido clorídrico? (Mg = 24)
> 1. Equação: Mg + 2 HCl → MgCl₂ + H₂.
> 2. Proporção direta: 24 g de Mg — 22,4 L de H₂.
> 3. 12 g — x, então x = 11,2 L.
> **Resposta:** 11,2 L de hidrogênio, um gás inflamável.

### Partículas com massa

> [!resolvido] Água formada por moléculas de oxigênio
> **Enunciado.** Em 2 H₂ + O₂ → 2 H₂O, que massa de água se forma ao reagirem 3,0 × 10²⁴ moléculas de O₂? (Nₐ = 6,0 × 10²³)
> 1. Mols de O₂: 3,0 × 10²⁴ / 6,0 × 10²³ = 5 mol.
> 2. Água: 2 × 5 = 10 mol.
> 3. Massa: 10 × 18 = 180 g.
> **Resposta:** 180 g de água.

## Líquidos, densidade e pureza de dados

Quando um reagente é medido em volume e é líquido ou sólido, o volume vira massa pela densidade, m = d × V, antes de virar mols. O volume molar de 22,4 L não vale para líquidos.

> [!resolvido] Volume de etanol queimado
> **Enunciado.** Que volume de etanol (d = 0,80 g/mL) produz 4 mol de CO₂ por combustão completa? (M = 46 g/mol)
> 1. Pela equação, 1 mol de etanol gera 2 mol de CO₂: são necessários 2 mol de etanol.
> 2. Massa: 2 × 46 = 92 g.
> 3. Volume: 92 / 0,80 = 115 mL.
> **Resposta:** 115 mL de etanol.

A mesma passagem aparece com massas dadas em miligramas ou em toneladas. Mantenha unidades coerentes: 45 mg são 0,045 g, e 2 t são 2.000.000 g. Em uma proporção entre massas, é permitido trabalhar com toneladas nos dois lados, sem converter.

A densidade de um sólido irregular, como uma pedra, obtém-se pesando-a e medindo o volume que ela desloca numa proveta. Com a densidade conhecida, o caminho se inverte: o volume medido fornece a massa, que então pode ser convertida em mols. Aplique essa passagem sempre antes da regra de três.

Nos enunciados de comprimidos, multiplique a massa por unidade pelo número de unidades antes de calcular os mols. Uma caixa com 30 comprimidos de 500 mg contém 15 g do princípio ativo.

Quando o enunciado não fala em rendimento nem em pureza, admita reagentes puros e reação completa. Impurezas, rendimento menor que 100% e reagente em excesso pedem uma etapa adicional, feita sempre sobre a relação teórica em mols.

O dado pode também vir de uma solução. Em soluções, o número de mols do soluto é a concentração em mol/L multiplicada pelo volume em litros. A partir daí, o roteiro é o mesmo.

## Reações em etapas

Em processos com várias reações, a substância formada numa etapa é consumida na seguinte. Ela se chama **intermediária**. Para obter a equação global, multiplique cada etapa por números que igualem os coeficientes do intermediário e some tudo, cancelando o que aparece dos dois lados.

A produção de ácido sulfúrico mostra o processo.

| Etapa | Equação | Multiplicador |
| --- | --- | --- |
| 1 | S + O₂ → SO₂ | 2 |
| 2 | 2 SO₂ + O₂ → 2 SO₃ | 1 |
| 3 | SO₃ + H₂O → H₂SO₄ | 2 |
| Global | 2 S + 3 O₂ + 2 H₂O → 2 H₂SO₄ | — |

A equação global mostra que 1 mol de enxofre leva a 1 mol de ácido. Assim, 64 g de enxofre (2 mol) permitem formar 2 × 98 = 196 g de H₂SO₄, se as etapas forem completas.

Usar apenas a primeira etapa para calcular o produto final ignora os coeficientes seguintes. Faça a equação global ou encadeie as regras de três uma a uma, passando sempre pelos mols do intermediário.

### Recuperação de um metal

A mesma lógica vale para processos de recuperação de metais. Um resíduo de prata é dissolvido em ácido nítrico concentrado, Ag + 2 HNO₃ → AgNO₃ + NO₂ + H₂O, e a prata é precipitada com sal de cozinha, AgNO₃ + NaCl → AgCl + NaNO₃. O intermediário é o nitrato de prata, que aparece com coeficiente 1 nas duas etapas. Somando, obtém-se Ag + 2 HNO₃ + NaCl → AgCl + NO₂ + H₂O + NaNO₃.

> [!resolvido] Cloreto de prata obtido
> **Enunciado.** Que massa de AgCl se obtém de 21,6 g de prata pelo processo acima? (Ag = 108, Cl = 35,5)
> 1. Prata: 21,6 / 108 = 0,2 mol.
> 2. Pela soma das etapas, 1 mol de Ag leva a 1 mol de AgCl: 0,2 mol.
> 3. M(AgCl) = 143,5 g/mol, logo m = 0,2 × 143,5 = 28,7 g.
> **Resposta:** 28,7 g de cloreto de prata, usando ainda 0,4 mol de ácido nítrico.

### Conferência do resultado

Três testes rápidos detectam erros. A massa total dos produtos não pode passar a soma das massas dos reagentes. O volume de gás deve ser compatível com o número de mols. E a unidade da resposta precisa ser a que o enunciado pediu. Alternativas erradas costumam resultar de trocar o coeficiente, esquecer de converter miligramas ou usar a massa molar de outra substância.

Em exercícios longos, vale anotar ao lado da equação o que cada linha representa e riscar as informações que não serão usadas. Dados de massas atômicas, densidade e volume molar costumam aparecer no final do enunciado.

## Mapa da seção

A tabela resume o caminho conforme o par dado e pedido.

| Dado → pedido | Passagem |
| --- | --- |
| mol → mol | coeficientes |
| massa → massa | massas molares e coeficientes |
| massa → volume de gás | M e 22,4 L (ou o V molar informado) |
| volume líquido → massa | densidade |
| partículas → massa | Nₐ, coeficientes e M |
| volume gás → volume gás | coeficientes diretos |

### Para fixar

- Todo cálculo parte da equação balanceada.
- Os coeficientes indicam proporção em mols, não em massa.
- Entre gases nas mesmas condições, os coeficientes valem também para volumes.
- Na regra de três, cada coluna tem a mesma substância e unidade.
- Líquido entra no cálculo pela densidade, e não pelo volume molar.
- Em reações sucessivas, cancele o intermediário na equação global.
- Sem informação contrária, considere reagentes puros e rendimento total.
