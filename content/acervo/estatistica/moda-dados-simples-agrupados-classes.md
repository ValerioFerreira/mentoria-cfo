---
id: "estatistica/moda-dados-simples-agrupados-classes"
titulo: "Moda para dados simples, agrupados e em classes"
objetivo: "Reconhecer as propriedades básicas da moda."
materias: ["estatistica"]
base: [{"aula": "estatistica/a03", "paginas": "3-12"}]
edital: ["geral:4.1", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-33"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a03/s01: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. A mediana é citada apenas para comparação, pois é estudada em outro volume."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a03/s01", "partes": "todas"}]
blocos: [{"titulo": "O que é a moda", "trecho": "estatistica/a03/s01"}, {"titulo": "Moda para dados não agrupados", "trecho": "estatistica/a03/s01"}, {"titulo": "Moda para dados agrupados sem intervalos de classe", "trecho": "estatistica/a03/s01"}, {"titulo": "Moda para dados agrupados em classes", "trecho": "estatistica/a03/s01"}, {"titulo": "Propriedades da moda", "trecho": "estatistica/a03/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a03/s01"}]
---
A moda é a medida de posição mais simples de entender: é o valor que mais aparece. Apesar da simplicidade, ela tem regras próprias, que a banca explora: pode haver mais de uma moda, pode não haver nenhuma, e o cálculo muda conforme os dados estejam listados, em uma tabela de valores ou em classes. Esta seção trata dos três cenários mais básicos. Os métodos refinados para dados em classes, como Pearson, Czuber e King, vêm nos capítulos seguintes.

> [!objetivos]
> - Definir moda e identificar conjuntos unimodais, bimodais, multimodais e amodais.
> - Determinar a moda em uma lista de dados e em uma tabela de frequências.
> - Identificar a classe modal e calcular a moda bruta.
> - Reconhecer as propriedades básicas da moda.

## O que é a moda

A **moda** de um conjunto de dados é o valor de **maior frequência**, isto é, o que aparece mais vezes. Ela é a única medida de posição que se aplica a dados **qualitativos nominais** (categorias sem ordem); nos qualitativos **ordinais** (como "baixo, médio, alto"), a mediana também pode ser usada. É possível falar da "ocorrência mais frequente" de um escritório, que pode ser "incêndio em vegetação", mas não se calcula a média de tipos de ocorrência.

Quanto ao número de modas, a classificação é:

| Tipo de conjunto | Número de modas | Exemplo |
| --- | --- | --- |
| Amodal | Nenhuma: todos os valores têm a mesma frequência | 1, 2, 3, 4 |
| Unimodal | Uma | 3, 5, 5, 5, 7, 8, 9 |
| Bimodal | Duas | 2, 2, 4, 4, 7 |
| Multimodal (plurimodal) | Mais de duas | 1, 1, 2, 2, 3, 3, 4 |

A moda é uma medida **resistente** a valores extremos. No conjunto 3, 5, 5, 5, 7, 8, 9, a moda é 5. Se o 9 fosse trocado por 900, a moda continuaria 5, enquanto a média mudaria muito.

> [!bizu]
> Moda vem de "estar na moda": o que mais aparece. Para achar a moda de uma lista, **conte** quantas vezes cada valor aparece e escolha o campeão. Se há empate no primeiro lugar, o conjunto tem mais de uma moda.

## Moda para dados não agrupados

Em uma lista, basta contar. Considere os números de ocorrências atendidas em oito dias de um posto: 3, 5, 5, 7, 8, 5, 9, 7. O valor 5 aparece três vezes, o 7 aparece duas, e os demais, uma. A moda é **5**.

Se a lista fosse 2, 2, 4, 4, 7, os valores 2 e 4 apareceriam duas vezes cada, e o conjunto seria bimodal, com modas 2 e 4. Se a lista fosse 1, 2, 3, 4, todos teriam frequência 1, e o conjunto seria amodal.

> [!resolvido] Moda de uma lista
> **Enunciado.** Os tempos de espera de dez atendimentos foram, em minutos: 12, 15, 12, 18, 15, 12, 20, 15, 12 e 25. Determine a moda.
>
> **Raciocínio.** Conta-se a frequência de cada valor.
>
> **Conta.** O 12 aparece 4 vezes, o 15 aparece 3 vezes, e 18, 20 e 25 aparecem uma vez cada. A maior frequência é 4.
>
> **Resposta.** A moda é 12 minutos. O conjunto é unimodal.

Outro exemplo usa pesos. As massas, em quilogramas, de oito candidatos a uma prova de resistência foram 55, 60, 69, 75, 60, 69, 69 e 75. O valor 69 kg aparece três vezes, o 60 kg e o 75 kg aparecem duas, e o 55 kg, uma. A moda é **69 kg**. Já o conjunto 55, 60, 69 e 75 teria quatro valores com a mesma frequência e seria amodal.

> [!resolvido] Moda dos acertos
> **Enunciado.** Quinze candidatos fizeram um simulado e obtiveram os acertos: 8, 9, 7, 9, 10, 9, 8, 7, 9, 6, 8, 9, 7, 8 e 9. Qual é a moda?
>
> **Raciocínio.** Contam-se os candidatos por número de acertos.
>
> **Conta.** 6 acertos: 1 candidato; 7 acertos: 3; 8 acertos: 4; 9 acertos: 6; 10 acertos: 1. Total: 15. A maior frequência é 6.
>
> **Resposta.** Moda igual a 9 acertos, pois seis candidatos acertaram 9 questões. Atenção: 6 é a frequência, e a moda é o valor 9.

### Moda de dados qualitativos

Para dados qualitativos, a moda é a **categoria** mais frequente. Em uma amostra de 40 ocorrências, 18 foram incêndios, 14 foram resgates e 8 foram atendimentos pré-hospitalares. A moda é "incêndio", categoria de maior frequência. Nesse caso não se calcula média nem mediana. Em um registro de reclamações em um aeroporto, a categoria mais frequente, como "atraso de voo", é a moda. Em apreensões, o tipo de droga que mais aparece também é uma moda, e cada elemento da lista é uma categoria, e não um número.

## Moda para dados agrupados sem intervalos de classe

Quando os dados vêm em uma tabela de valores com suas frequências, a moda é o **valor** de maior frequência, e não a maior frequência. Esse é um erro comum: dar como resposta o número de vezes que o valor aparece.

| Ocorrências por dia | Dias |
| --- | --- |
| 0 | 6 |
| 1 | 11 |
| 2 | 9 |
| 3 | 4 |

A maior frequência é 11, que corresponde ao valor 1 ocorrência por dia. A moda é **1**, e não 11. A distribuição tem 30 dias, e a moda diz o valor típico, não a quantidade de dias.

> [!pegadinha]
> Responder com a **frequência** (11) em vez do **valor** (1). A moda é o valor que mais se repete. A frequência é só o indicador de que ele é o campeão.

## Moda para dados agrupados em classes

Em dados agrupados em classes, não se conhece o valor exato de cada observação, e a moda não pode ser lida diretamente. O primeiro passo é identificar a **classe modal**, que é a classe de maior frequência. Quando as classes têm a mesma amplitude, a classe modal é a que tem a maior frequência absoluta.

A tabela traz as idades de 32 alunos de uma turma em formação.

| Classe (idade) | Alunos |
| --- | --- |
| 20 ⊢ 25 | 6 |
| 25 ⊢ 30 | 14 |
| 30 ⊢ 35 | 9 |
| 35 ⊢ 40 | 3 |

A classe modal é 25 ⊢ 30, com 14 alunos. Há três modos de dar um valor para a moda:

- **Moda bruta:** o ponto médio da classe modal. Aqui, (25 + 30)/2 = **27,5**. É o método mais simples.
- **Moda de Czuber:** estimativa que usa as frequências das classes vizinhas.
- **Moda de King:** outra estimativa com as vizinhas (capítulo posterior).

```grafico Idades dos alunos da turma
{"tipo": "histograma", "titulo": "Idades de 32 alunos", "eixoX": "idade (anos)", "eixoY": "alunos",
 "classes": [[20, 25], [25, 30], [30, 35], [35, 40]], "frequencias": [6, 14, 9, 3]}
```

A barra mais alta do histograma é a classe modal. A moda bruta marca o centro dessa barra.

> [!resolvido] Moda bruta
> **Enunciado.** Na distribuição de idades acima, determine a classe modal e a moda bruta.
>
> **Raciocínio.** A classe modal é a de maior frequência. A moda bruta é o ponto médio dessa classe.
>
> **Conta.** A maior frequência é 14, da classe 25 ⊢ 30. Ponto médio: (25 + 30)/2 = 27,5.
>
> **Resposta.** Classe modal 25 ⊢ 30 e moda bruta de 27,5 anos.

### Classes de amplitudes diferentes

Se as classes têm amplitudes **diferentes**, a classe de maior frequência não é necessariamente a modal, pois uma classe larga acumula mais observações só por ser larga. O ajuste é comparar as **densidades de frequência** (frequência dividida pela amplitude). Esse caso é tratado no último capítulo do volume.

## Propriedades da moda

As propriedades que a prova mais cobra são:

1. **Pode não existir** (conjunto amodal) e pode **não ser única** (bimodal ou multimodal).
2. **É um valor da amostra,** nos dados não agrupados. A média pode não coincidir com nenhum dado, mas a moda é sempre um dos valores observados.
3. **Não é afetada por valores extremos.**
4. **Aplica-se a qualquer escala,** inclusive qualitativa.
5. **Mudança de origem e de escala:** se somamos uma constante c a todos os dados, a moda soma c. Se multiplicamos por k, a moda é multiplicada por k. Nos dados 3, 5, 5, 5, 7, 8, 9, somando 10, a moda vai de 5 a 15, e dobrando os dados, vai a 10.

> [!atencao] Moda não é o maior valor
> A moda é o valor mais **frequente**, e não o maior nem o mais importante. Em 3, 5, 5, 5, 7, 8, 9, o maior valor é 9, mas a moda é 5. A banca coloca esse erro como alternativa.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Valor ou frequência:** a questão pede a moda e a alternativa errada traz a maior frequência.
- **Quantidade de modas:** pede-se a classificação do conjunto (amodal, unimodal, bimodal).
- **Classe modal:** em dados agrupados, a armadilha é escolher a classe de maior limite superior.
- **Transformações:** pergunta-se o efeito de somar ou multiplicar os dados.
- **Extremos:** pergunta-se qual medida não é afetada por valores muito altos, e a resposta é a moda (e a mediana).

> [!exemplo]
> Um escritório registra a quantidade de viaturas enviadas a cada chamada ao longo de 12 chamadas: 1, 2, 2, 3, 2, 1, 2, 4, 2, 3, 1 e 2. O valor 2 aparece 6 vezes, e a moda é 2 viaturas. A média é 25/12 ≈ 2,08, valor próximo, mas que não é inteiro e não é a mesma coisa que a moda.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Definição | Valor de maior frequência | Valor, e não a frequência |
| Número de modas | Amodal, unimodal, bimodal, multimodal | Pode não existir |
| Dados qualitativos | Categoria mais frequente | Nominais: só a moda se aplica; ordinais: também a mediana |
| Dados agrupados sem classes | Valor com maior frequência na tabela | Não confundir com a frequência |
| Dados em classes | Classe modal e moda bruta (ponto médio) | Classes de amplitudes iguais |
| Extremos | A moda os ignora | Ao contrário da média |

### Para fixar

- A moda é o valor que mais se repete em um conjunto de dados.
- Um conjunto pode ser amodal, unimodal, bimodal ou multimodal.
- A moda é a única medida de posição que se aplica a dados qualitativos nominais; nos ordinais, a mediana também se aplica.
- Em tabelas de valores, a moda é o valor de maior frequência, e não a frequência.
- Em classes, identifica-se a classe modal; a moda bruta é o seu ponto médio.
- A moda não é afetada por valores extremos.
- Somar uma constante a todos os dados soma a constante à moda; multiplicar por k multiplica a moda por k.
- A moda não é o maior valor do conjunto.
