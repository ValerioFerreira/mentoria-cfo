---
id: "estatistica/moda-king-propriedades"
titulo: "Moda de King, classes de amplitudes diferentes e propriedades"
objetivo: "Distinguir as três estimativas em questões de prova."
materias: ["estatistica"]
base: [{"aula": "estatistica/a03", "paginas": "28-39"}]
edital: ["geral:4.1", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-33"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a03/s03: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. As propriedades de mudança de origem e de escala valem para a moda dos dados; para a moda estimada em classes, valem desde que as classes sejam transformadas junto com os dados."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a03/s03", "partes": "todas"}]
blocos: [{"titulo": "Moda de King", "trecho": "estatistica/a03/s03"}, {"titulo": "Classes de amplitudes diferentes", "trecho": "estatistica/a03/s03"}, {"titulo": "Propriedades da moda", "trecho": "estatistica/a03/s03"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a03/s03"}]
---
A moda de King é o terceiro método de estimativa para dados em classes, ao lado do de Czuber e do de Pearson. Ela usa somente as frequências das classes vizinhas à modal. O capítulo mostra a fórmula, compara os métodos e trata de um caso que confunde muitos candidatos: a distribuição com classes de amplitudes diferentes, em que a classe de maior frequência pode não ser a modal. Termina com as propriedades da moda, que fecham o assunto das medidas de tendência central estudadas neste volume.

> [!objetivos]
> - Calcular a moda de King e compará-la com a de Czuber.
> - Identificar a classe modal em distribuições com amplitudes diferentes pela densidade de frequência.
> - Aplicar as propriedades da moda a transformações dos dados.
> - Distinguir as três estimativas em questões de prova.

## Moda de King

A moda de King é uma interpolação que usa apenas a frequência das duas classes **vizinhas** da classe modal:

    Mo = l + h · f_post / (f_ant + f_post)

Nessa fórmula, l é o limite inferior da classe modal, h é a sua amplitude, f_ant é a frequência da classe anterior e f_post é a frequência da classe posterior. Observe o numerador: é a frequência da classe **posterior**. A frequência da classe modal não aparece.

A lógica é intuitiva. Quanto maior a classe posterior em relação à anterior, mais a moda é puxada para o limite superior da classe modal. Se as duas vizinhas têm a mesma frequência, a moda fica no meio da classe.

Numa distribuição de 30 viaturas por classes, a classe modal é 20 ⊢ 30, com l = 20 e h = 10. As vizinhas são 10 ⊢ 20, com f_ant = 6, e 30 ⊢ 40, com f_post = 8. Então:

    Mo = 20 + 10 · 8 / (6 + 8) = 20 + 80/14 ≈ 25,71 minutos

> [!resolvido] Moda de King
> **Enunciado.** Em uma distribuição, a classe modal é 40 ⊢ 60. A classe anterior tem frequência 12, e a posterior, 28. Calcule a moda de King.
>
> **Raciocínio.** Aplica-se a fórmula com l = 40, h = 20, f_ant = 12 e f_post = 28.
>
> **Conta.** Mo = 40 + 20 · 28/(12 + 28) = 40 + 20 · 0,7 = 40 + 14 = 54.
>
> **Resposta.** 54. O valor fica na metade superior da classe, pois a vizinha posterior é bem mais frequente.

### Comparação dos quatro valores

A tabela mostra as quatro estimativas com os mesmos dados.

| Método | Fórmula | Valor |
| --- | --- | --- |
| Moda bruta | Ponto médio da classe modal | 25,00 |
| King | l + h·f_post/(f_ant + f_post) | 25,71 |
| Czuber | l + h·Δ1/(Δ1 + Δ2) | 27,50 |
| Pearson | 3·Md − 2·x̄ | 28,00 |

Os valores são parecidos, mas diferentes. Nenhum método é exato, e a questão sempre diz qual usar. A principal diferença entre King e Czuber é que King ignora a frequência da classe modal e Czuber a usa.

> [!pegadinha]
> Usar a frequência da classe **anterior** no numerador de King. No King, o numerador é a frequência da **posterior**. Na de Czuber, o numerador é Δ1, que vem da anterior. Trocar as duas fórmulas dá resultados trocados.

> [!bizu]
> Para lembrar: no King, "posterior em cima" e a modal não entra; no Czuber, "anterior em cima" (por Δ1), mas com diferenças. Um truque: a moda de King é a média ponderada dos limites da classe, em que o peso do limite superior é f_post.

## Classes de amplitudes diferentes

Quando todas as classes têm a mesma amplitude, a classe de maior frequência é a modal. Se as amplitudes **variam**, esse critério falha: uma classe larga pode ter muitas observações só por ocupar um intervalo grande. Para comparar, usa-se a **densidade de frequência** (ou frequência corrigida), que é a frequência dividida pela amplitude:

    densidade = fᵢ / hᵢ

A classe modal é a de maior **densidade**. A tabela traz as idades de um grupo, com classes de larguras diferentes.

| Classe (idade) | Frequência (fᵢ) | Amplitude (hᵢ) | Densidade (fᵢ/hᵢ) |
| --- | --- | --- | --- |
| 0 ⊢ 10 | 10 | 10 | 1 |
| 10 ⊢ 20 | 30 | 10 | 3 |
| 20 ⊢ 40 | 40 | 20 | 2 |
| 40 ⊢ 50 | 20 | 10 | 2 |

A classe de maior frequência é 20 ⊢ 40, com 40 observações. Mas a de maior densidade é 10 ⊢ 20, com densidade 3. A classe **modal** é a **10 ⊢ 20**, e não a 20 ⊢ 40.

Para aplicar as fórmulas de Czuber ou King nesse caso, usam-se as **densidades** no lugar das frequências, e h é a amplitude da classe modal. Com as densidades, f_ant = 1 e f_post = 2. Por King: Mo = 10 + 10 · 2/(1 + 2) = 10 + 6,67 = **16,67**. Por Czuber: Δ1 = 3 − 1 = 2, Δ2 = 3 − 2 = 1, Mo = 10 + 10 · 2/3 = **16,67**. Os dois coincidem neste exemplo.

> [!resolvido] Classe modal com amplitudes diferentes
> **Enunciado.** Na tabela acima, qual é a classe modal e qual é a moda de Czuber?
>
> **Raciocínio.** Como as amplitudes diferem, calculam-se as densidades. A classe modal é a de maior densidade. Em seguida, aplica-se Czuber com as densidades.
>
> **Conta.** Densidades: 1, 3, 2 e 2. A maior é 3, da classe 10 ⊢ 20. Δ1 = 3 − 1 = 2 e Δ2 = 3 − 2 = 1. Mo = 10 + 10 · 2/(2 + 1) ≈ 16,67.
>
> **Resposta.** Classe modal 10 ⊢ 20 e moda de Czuber de cerca de 16,67 anos.

> [!atencao] Primeiro a densidade
> Em qualquer tabela de classes, confira primeiro se as amplitudes são iguais. Se forem diferentes, calcule as densidades antes de decidir a classe modal. A banca coloca a classe de maior frequência como alternativa errada.

### Dedução geométrica e notação

A moda de King, como a de Czuber, vem de um desenho. No histograma, o método de King traça a **projeção** de um ponto sobre o eixo horizontal: a moda fica mais perto da classe vizinha de maior frequência. Por semelhança de **triângulos**, obtém-se que a distância do limite inferior à moda é proporcional à frequência da classe posterior, o que dá o numerador f_post. Em alguns textos, a fórmula aparece com as abreviaturas fant, fpost (ou fpos), e, para amplitudes diferentes, com as densidades dfant, dfmo e dfpos, em vez das frequências brutas. A substituição é direta: onde havia frequência, entra a densidade.

> [!resolvido] Idades de presidiários classificadas com amplitudes diferentes
> **Enunciado.** As idades de presidiários de uma unidade foram classificadas em 18 ⊢ 25 (70 pessoas), 25 ⊢ 35 (150) e 35 ⊢ 55 (200). Determine a classe modal e a moda de King.
>
> **Raciocínio.** As amplitudes são 7, 10 e 20, diferentes. É preciso calcular as densidades antes de apontar a classe modal.
>
> **Conta.** Densidades: 70/7 = 10, 150/10 = 15 e 200/20 = 10. A maior é 15, da classe 25 ⊢ 35. Com dfant = 10 e dfpos = 10, a moda de King é 25 + 10 · 10/(10 + 10) = 25 + 5 = 30.
>
> **Resposta.** Classe modal 25 ⊢ 35 e moda de King de 30 anos. Se a classe modal fosse escolhida pela maior frequência, a escolha recairia sobre 35 ⊢ 55, o que seria um erro.

```grafico Densidade de frequência das idades
{"tipo": "barras", "titulo": "Densidade de frequência por classe de idade", "eixoX": "classe de idade", "eixoY": "pessoas por ano de idade",
 "categorias": ["18 a 25", "25 a 35", "35 a 55"], "series": [{"rotulo": "densidade", "valores": [10, 15, 10]}]}
```

O gráfico de densidades mostra o pico na classe do meio, enquanto o gráfico de frequências brutas, com as larguras diferentes, mostraria a barra mais alta na última classe.

## Propriedades da moda

Reunimos agora as propriedades da moda, comparando-a com a média.

| Propriedade | Moda | Média |
| --- | --- | --- |
| Valores extremos | Não é afetada | É afetada |
| Dados qualitativos | Aplica-se | Não se aplica |
| Unicidade | Pode ter várias ou nenhuma | Sempre única |
| Pertence aos dados | Sim, nos dados não agrupados | Pode não ser um dado |
| Soma de constante c | Mo + c | x̄ + c |
| Multiplicação por k | k · Mo | k · x̄ |

Alguns pontos merecem destaque:

- **Mudança de origem e de escala.** Se todos os dados somam c, a moda soma c; se todos são multiplicados por k, a moda é multiplicada por k. A moda dos dados 4, 5, 5, 8 é 5. Somando 3, a moda é 8; dobrando, é 10.
- **Estimativas em classes.** A moda estimada também acompanha a transformação, desde que as classes sejam deslocadas ou ampliadas junto com os dados.
- **Posição relativa.** Em distribuições unimodais com assimetria positiva, Mo < Md < x̄; com assimetria negativa, x̄ < Md < Mo.
- **Uso.** A moda é a medida natural para variáveis categóricas e para escolher "o tamanho mais vendido" ou "a ocorrência mais comum".

## Como a banca cobra este assunto

Os padrões mais frequentes aparecem em quatro grupos, e vale reconhecer cada um antes de começar a conta:

- **King × Czuber:** a banca dá a tabela e pergunta pelo valor de um dos métodos; o erro é trocar as vizinhas.
- **Amplitudes diferentes:** a classe modal é a de maior densidade, e não a de maior frequência.
- **Propriedades:** afirmações do tipo "a moda é afetada por valores extremos" ou "toda distribuição tem moda única", que são falsas.
- **Transformações:** pergunta-se a moda depois de somar ou multiplicar.
- **Comparação de medidas:** pede-se a ordem entre média, mediana e moda conforme a assimetria.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Regra | Cuidado |
| --- | --- | --- |
| King | Mo = l + h·f_post/(f_ant + f_post) | Posterior no numerador; sem a frequência modal |
| Czuber | Mo = l + h·Δ1/(Δ1 + Δ2) | Δ1 com a anterior |
| Amplitudes diferentes | Classe modal pela maior densidade fᵢ/hᵢ | Use densidades nas fórmulas |
| Moda bruta, King, Czuber, Pearson | Estimativas distintas | Nenhuma é exata |
| Propriedades | Insensível a extremos; pode não ser única | Mo + c e k · Mo |
| Assimetria | Positiva: x̄ > Md > Mo | Negativa: x̄ < Md < Mo |

### Para fixar

- A moda de King é Mo = l + h·f_post/(f_ant + f_post).
- No King, usa-se só as frequências das duas classes vizinhas da modal.
- Com amplitudes diferentes, a classe modal é a de maior densidade de frequência.
- A densidade de frequência é a frequência dividida pela amplitude da classe.
- Nas fórmulas de classe modal, usam-se as densidades quando as amplitudes diferem.
- A moda não é afetada por valores extremos e pode não ser única.
- Somar c a todos os dados soma c à moda; multiplicar por k multiplica a moda por k.
- Na assimetria positiva, x̄ > Md > Mo; na negativa, x̄ < Md < Mo.
