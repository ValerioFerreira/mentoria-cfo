---
id: "estatistica/media-aritmetica-simples-propriedades"
titulo: "Média aritmética simples e suas propriedades"
objetivo: "Reconhecer o efeito de valores extremos sobre a média."
materias: ["estatistica"]
base: [{"aula": "estatistica/a01", "paginas": "16-32"}]
edital: ["geral:4.1", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-33"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a01/s02: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos e exemplos foram refeitos em Python. O texto usa x̄ (x com barra) para a média."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a01/s02", "partes": "todas"}]
blocos: [{"titulo": "Média aritmética simples", "trecho": "estatistica/a01/s02"}, {"titulo": "Propriedades da média aritmética", "trecho": "estatistica/a01/s02"}, {"titulo": "Efeito dos valores extremos", "trecho": "estatistica/a01/s02"}, {"titulo": "Problemas de grupos", "trecho": "estatistica/a01/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a01/s02"}]
---
A média aritmética é a medida de posição mais usada e a mais cobrada. Ela aparece em questões diretas, em problemas de raciocínio sobre grupos e em demonstrações de propriedades. Esta seção ensina a calcular a média simples, a interpretar seu papel como ponto de equilíbrio dos dados e a usar as propriedades que resolvem os problemas sem fazer toda a conta. Dominar essas propriedades poupa tempo na prova.

> [!objetivos]
> - Calcular a média aritmética simples e interpretá-la.
> - Aplicar as propriedades da média a mudanças de origem e de escala.
> - Resolver problemas de inclusão, retirada e junção de grupos.
> - Reconhecer o efeito de valores extremos sobre a média.

## Média aritmética simples

A **média aritmética simples** de n valores é a soma deles dividida por n. Com a notação de somatório (Σ, a soma dos valores xᵢ de i = 1 a n):

    x̄ = (Σ xᵢ) / n

Os símbolos têm significados simples: x̄ é a média, Σ xᵢ é a soma de todos os valores e n é a quantidade de valores. A média só faz sentido para dados **quantitativos**, como idades, tempos e massas.

Considere os tempos de resposta de cinco ocorrências: 6, 8, 5, 9 e 12 minutos. A soma é 40, e a média é 40/5 = **8 minutos**. A média é um valor que não precisa ser igual a nenhum dos dados e nem sequer ser um número inteiro.

A média pode ser vista como o **ponto de equilíbrio** do conjunto. Se cada dado fosse um peso colocado numa régua nas posições 6, 8, 5, 9 e 12, a régua se equilibraria apoiada na posição 8. Outra leitura é a da **distribuição igualitária**: a média é o valor que cada observação teria se a soma total fosse repartida em partes iguais.

> [!bizu]
> Média é "soma dividida por quantidade". Se a questão dá a média e a quantidade, a **soma** é média vezes quantidade. Esse caminho de volta resolve metade dos problemas de prova.

## Propriedades da média aritmética

A tabela lista as propriedades que mais caem. A média dos dados do exemplo é 8.

| Propriedade | Escrita | Exemplo |
| --- | --- | --- |
| Soma dos desvios | Σ (xᵢ − x̄) = 0 | −2 + 0 − 3 + 1 + 4 = 0 |
| Soma de constante | Se yᵢ = xᵢ + c, então ȳ = x̄ + c | Somando 5 a cada dado, a média vai a 13 |
| Produto por constante | Se yᵢ = k · xᵢ, então ȳ = k · x̄ | Dobrando cada dado, a média vai a 16 |
| Combinação linear | Se yᵢ = a · xᵢ + b, então ȳ = a · x̄ + b | 3 · 8 + 2 = 26 |
| Limites | O valor da média está entre o menor e o maior dado | 5 ≤ 8 ≤ 12 |
| Mínimo da soma de quadrados | Σ (xᵢ − k)² é mínima quando k = x̄ | Veja o exemplo abaixo |

Cada propriedade tem um motivo. Os desvios somam zero porque a média equilibra os dados: os positivos e os negativos se compensam. A mudança de origem e de escala afeta a média do mesmo modo que afeta cada dado.

### Soma dos desvios

Em símbolos: Σ (xᵢ − x̄) = Σ xᵢ − n · x̄ = n · x̄ − n · x̄ = 0, passo a passo. Se uma questão diz que a soma dos desvios em relação a um número k é zero, concluímos que k é a média.

### Mudança de origem e de escala

Os salários de uma equipe têm média 4 000 reais. Dão um abono de 500 reais a cada um: a nova média é 4 500. Depois, um reajuste de 10% sobre o valor já com abono: a média passa a 4 950. Cada operação do dado transfere-se à média.

> [!pegadinha]
> A banca pergunta o que ocorre com a média quando se soma uma constante e usa a resposta "multiplica-se pela constante". Soma de constante **soma** à média; multiplicação **multiplica** a média. Não troque as operações.

### Mínimo da soma de quadrados

Para os dados 2, 4 e 9, a média é 5. A soma dos quadrados dos desvios em relação à média é (2 − 5)² + (4 − 5)² + (9 − 5)² = 9 + 1 + 16 = **26**. Se o ponto de referência for 4, a soma é 4 + 0 + 25 = 29. Se for 6, é 16 + 4 + 9 = 29. Em qualquer outro ponto, ela é maior que 26. Por isso se diz que a média é o valor que **minimiza** a soma dos quadrados dos desvios.

```grafico Soma dos quadrados dos desvios conforme o ponto de referência
{"tipo": "funcao", "titulo": "Σ (xᵢ − k)² para os dados 2, 4 e 9", "eixoX": "k", "eixoY": "soma dos quadrados", "dominio": [0, 10],
 "funcoes": [{"expr": "(2-x)**2 + (4-x)**2 + (9-x)**2", "rotulo": "soma dos quadrados"}],
 "pontos": [{"x": 5, "y": 26, "rotulo": "mínimo na média (k = 5)"}]}
```

O gráfico é uma parábola cujo ponto mais baixo está em k = 5, a média dos dados.

### Média de variáveis combinadas

Quando duas variáveis são medidas nos mesmos indivíduos, a média da soma é a **soma das médias**. A tabela traz as notas de cinco alunos em Matemática e em Química.

| Aluno | Matemática (x) | Química (y) | Soma (x + y) |
| --- | --- | --- | --- |
| A | 6 | 7 | 13 |
| B | 7 | 5 | 12 |
| C | 8 | 6 | 14 |
| D | 5 | 8 | 13 |
| E | 9 | 4 | 13 |

A soma das notas de Matemática é 35, e a média é 7. A soma das notas de Química é 30, e a média é 6. A coluna da soma tem total 65 e média 13, que é exatamente 7 + 6. Do mesmo modo, a média da diferença é a diferença das médias, e a média de 2x + y é 2 · 7 + 6 = **20**. Essa propriedade vale sempre, porque o somatório da soma é a soma dos somatórios.

> [!resolvido] Série de trimestres e semestres
> **Enunciado.** Os delitos registrados em um bairro, nos quatro trimestres de um ano, foram 120, 135, 150 e 135. Calcule a média por trimestre e compare com a média de cada semestre.
>
> **Raciocínio.** A média anual por trimestre é a soma dividida por quatro. Cada semestre tem dois trimestres, e como os semestres têm o mesmo tamanho, a média anual é a média das médias dos semestres.
>
> **Conta.** Total: 120 + 135 + 150 + 135 = 540, e a média é 540/4 = 135. Primeiro semestre: (120 + 135)/2 = 127,5. Segundo semestre: (150 + 135)/2 = 142,5. Média das duas médias: (127,5 + 142,5)/2 = 135.
>
> **Resposta.** 135 delitos por trimestre. A média das médias coincide com a média geral porque os semestres têm quantidades iguais de trimestres.

### Média de uma sequência em progressão aritmética

Quando os dados formam uma sequência em **progressão aritmética**, isto é, aumentam sempre pelo mesmo valor, a média é a média entre o primeiro e o último termo. A tabela mostra o número de imigrantes de certa nacionalidade que entraram no Brasil em quatro anos seguidos, em valores fictícios.

| Ano | Imigrantes que entraram no Brasil |
| --- | --- |
| 2009 | 18 000 |
| 2010 | 22 000 |
| 2011 | 26 000 |
| 2012 | 30 000 |

Os valores crescem 4 000 por ano. A soma é 96 000, e a média anual é 96 000/4 = 24 000. O atalho da progressão dá o mesmo resultado: (18 000 + 30 000)/2 = **24 000**. O mesmo vale para os termos intermediários: 22 000 e 26 000 também têm média 24 000. Esse atalho é útil quando o enunciado descreve os fatos ocorridos como uma sequência regular e pede a média sem listar todos os termos.

## Efeito dos valores extremos

A média é sensível a valores muito maiores ou muito menores que os demais. Considere os tempos 10, 12, 11 e 15, com média 12. Se entra um quinto valor, 52, a média sobe para (48 + 52)/5 = **20**, número maior que quatro dos cinco dados. Dizemos que a média não é uma medida **resistente**.

Quando um dado novo é **igual** à média, a média não muda. Quando é maior, a média sobe, e quando é menor, a média cai. A variação é pequena se o grupo é grande e grande se o grupo é pequeno.

Esse comportamento tem consequência prática. Em um conjunto de poucos dados, uma única pane isolada, um valor atípico ou um erro de digitação desloca o resumo inteiro. Por isso, ao receber uma média, convém verificar a quantidade de dados e conferir se algum valor foge muito dos demais. Se houver um extremo, vale calcular a média sem ele e comparar, ou usar a mediana, que quase não se altera com um valor isolado (nos tempos acima, passa de 11,5 para 12, enquanto a média vai de 12 para 20).

## Problemas de grupos

Os problemas de concurso usam quase sempre as mesmas operações: incluir, retirar ou juntar valores. Em todos, o caminho é o mesmo: **transformar a média em soma, alterar a soma e dividir de novo**.

> [!resolvido] Inclusão de elementos
> **Enunciado.** A média das idades de 8 servidores é 30 anos. Chegam à equipe dois servidores, de 24 e 26 anos. Qual é a nova média?
>
> **Raciocínio.** Converte-se a média em soma, acrescentam-se os novos valores e divide-se pela nova quantidade.
>
> **Conta.** Soma inicial: 8 · 30 = 240. Soma final: 240 + 24 + 26 = 290. Nova quantidade: 10. Nova média: 290/10 = 29.
>
> **Resposta.** 29 anos.

> [!resolvido] Retirada de um elemento
> **Enunciado.** A média de 5 números é 12. Retirando um deles, a média dos 4 restantes é 10. Qual foi o número retirado?
>
> **Raciocínio.** A diferença entre as duas somas é o valor retirado.
>
> **Conta.** Soma inicial: 5 · 12 = 60. Soma dos restantes: 4 · 10 = 40. Valor retirado: 60 − 40 = 20.
>
> **Resposta.** 20.

> [!resolvido] Junção de dois grupos
> **Enunciado.** A turma A tem 20 alunos, com média 7. A turma B tem 30 alunos, com média 8. Qual é a média das duas turmas juntas?
>
> **Raciocínio.** A média geral não é a média das médias (7,5), porque as turmas têm tamanhos diferentes. Soma-se tudo e divide-se pelo total de alunos.
>
> **Conta.** Soma A: 20 · 7 = 140. Soma B: 30 · 8 = 240. Total: 380 em 50 alunos. Média: 380/50 = 7,6.
>
> **Resposta.** 7,6. O resultado fica mais perto de 8 porque a turma B é maior.

Dois casos particulares economizam tempo. Se o novo valor é igual à média, nada muda. E se o número de elementos é muito grande, um único valor altera pouco a média.

> [!atencao] Média das médias
> A média das médias só é garantidamente igual à média geral quando os grupos têm o **mesmo tamanho** (ou, por coincidência, quando todas as médias dos grupos são iguais). Com tamanhos e médias diferentes, é preciso ponderar. Nesse caso usa-se a média ponderada pelos tamanhos dos grupos.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Soma como ponte:** a questão dá a média e pede a soma ou o valor que falta.
- **Operação sobre os dados:** o enunciado soma, multiplica ou combina os dados e pergunta pela nova média.
- **Extremos:** a questão apresenta um valor discrepante e pergunta qual medida é mais adequada.
- **Armadilhas de média das médias:** o enunciado oferece a média das médias como alternativa errada.
- **Propriedades conceituais:** a afirmação diz que a soma dos desvios é zero, que a média está entre o menor e o maior dado ou que a média pode não coincidir com nenhum dado.
- **Variáveis combinadas:** a questão pede a média da soma ou da diferença de duas notas e a resposta é a soma ou a diferença das médias.
- **Séries no tempo:** o enunciado dá valores por trimestre, semestre ou ano e pede médias parciais ou totais, e a conversão em soma resolve.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Definição | x̄ = (Σ xᵢ) / n | Só para dados quantitativos |
| Soma dos desvios | Σ (xᵢ − x̄) = 0 | A média equilibra os dados |
| Soma de constante | A média soma a constante | Não multiplica |
| Produto por constante | A média multiplica pela constante | Não soma |
| Limites | Entre o menor e o maior dado | Pode não ser um dado |
| Extremos | Alteram muito a média | A mediana resiste mais |
| Grupos | Média geral = soma total / total de elementos | Média das médias só com grupos de mesmo tamanho (ou médias iguais) |

### Para fixar

- A média simples é a soma dos valores dividida pela quantidade.
- A soma dos desvios em relação à média é sempre zero.
- Somar uma constante a todos os dados soma a mesma constante à média.
- Multiplicar todos os dados por uma constante multiplica a média pela mesma constante.
- A média está sempre entre o menor e o maior dado.
- A média minimiza a soma dos quadrados dos desvios.
- Um valor extremo altera muito a média; um valor igual à média não a altera.
- Nos problemas de grupos, converta a média em soma, altere a soma e divida de novo.
- A média das médias só é garantida com grupos de mesmo tamanho (ou com médias de grupo todas iguais).
