---
id: "estatistica/media-dados-classes-media-geometrica"
titulo: "Média para dados em classes e média geométrica"
objetivo: "Reconhecer em que situações a média geométrica é a indicada."
materias: ["estatistica"]
base: [{"aula": "estatistica/a01", "paginas": "47-58"}]
edital: ["geral:4.1", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-33"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a01/s04: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. A média por classes é uma aproximação, e o texto explica a razão."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a01/s04", "partes": "todas"}]
blocos: [{"titulo": "Média para dados agrupados em classes", "trecho": "estatistica/a01/s04"}, {"titulo": "Média geométrica", "trecho": "estatistica/a01/s04"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a01/s04"}]
---
Quando os dados são muitos, é comum agrupá-los em intervalos, chamados de classes. Ao agrupar, perde-se o valor exato de cada observação, e a média passa a ser uma estimativa. Esta seção ensina a calcular essa estimativa pelo ponto médio das classes e apresenta o método da mudança de variável, que simplifica as contas. Depois, estuda a média geométrica, indicada para taxas e crescimentos acumulados.

> [!objetivos]
> - Calcular a média de dados agrupados em classes pelo ponto médio.
> - Aplicar o método da mudança de variável.
> - Calcular a média geométrica simples e ponderada.
> - Reconhecer em que situações a média geométrica é a indicada.

## Média para dados agrupados em classes

Em uma distribuição por classes, cada observação foi colocada em um intervalo, como "de 10 a 20 minutos". Não se sabe o valor exato de cada uma. Para calcular a média, admite-se que todos os valores de uma classe estão concentrados no seu **ponto médio**, isto é, na média entre o limite inferior e o limite superior. Daí a fórmula:

    x̄ ≈ (Σ PMᵢ · fᵢ) / (Σ fᵢ)

PMᵢ é o ponto médio da classe i, e fᵢ é a frequência absoluta da classe. É uma média ponderada pelas frequências, com os pontos médios no lugar dos valores.

A tabela traz o tempo de deslocamento, em minutos, de 40 viaturas até o local da ocorrência. A notação 0 ⊢ 10 indica o intervalo que inclui o 0 e exclui o 10.

| Classe (minutos) | Frequência (fᵢ) | Ponto médio (PMᵢ) | PMᵢ · fᵢ |
| --- | --- | --- | --- |
| 0 ⊢ 10 | 4 | 5 | 20 |
| 10 ⊢ 20 | 10 | 15 | 150 |
| 20 ⊢ 30 | 16 | 25 | 400 |
| 30 ⊢ 40 | 8 | 35 | 280 |
| 40 ⊢ 50 | 2 | 45 | 90 |
| Total | 40 | | 940 |

A média é 940/40 = **23,5 minutos**. Essa média é uma **aproximação**: se todos os valores de uma classe fossem, na verdade, perto do limite inferior, a média real seria menor. Quando a distribuição dentro das classes é razoavelmente simétrica, o erro é pequeno.

```grafico Tempo de deslocamento das viaturas
{"tipo": "histograma", "titulo": "Tempo de deslocamento de 40 viaturas", "eixoX": "minutos", "eixoY": "viaturas",
 "classes": [[0, 10], [10, 20], [20, 30], [30, 40], [40, 50]], "frequencias": [4, 10, 16, 8, 2]}
```

> [!pegadinha]
> Usar o limite inferior ou o limite superior da classe no lugar do ponto médio. Isso desloca a média para baixo ou para cima. A regra da média por classes é sempre o ponto médio, salvo se o enunciado disser outra convenção.

> [!resolvido] Média por classes
> **Enunciado.** Quarenta viaturas tiveram os tempos de deslocamento da tabela acima. Calcule o tempo médio estimado.
>
> **Raciocínio.** Substitui-se cada classe pelo ponto médio e aplica-se a média ponderada pelas frequências.
>
> **Conta.** Pontos médios: 5, 15, 25, 35 e 45. Produtos: 20, 150, 400, 280 e 90. Soma: 940. Divisão: 940/40 = 23,5.
>
> **Resposta.** Cerca de 23,5 minutos.

### Método da mudança de variável

Com muitas classes ou números grandes, as contas ficam trabalhosas. O método da mudança de variável reduz os valores. Escolhe-se um ponto médio central **a** e a amplitude da classe **h**, e define-se uma nova variável:

    yᵢ = (PMᵢ − a) / h

Em seguida, calcula-se a média de y e volta-se à escala original por:

    x̄ = a + h · ȳ

Na tabela de viaturas, escolhemos a = 25 e h = 10. Os valores de y são −2, −1, 0, 1 e 2. A soma de yᵢ · fᵢ é (−2)·4 + (−1)·10 + 0·16 + 1·8 + 2·2 = −8 − 10 + 0 + 8 + 4 = −6. Então ȳ = −6/40 = −0,15, e x̄ = 25 + 10 · (−0,15) = **23,5**, o mesmo resultado.

O método se apoia nas propriedades da média: subtrair uma constante e dividir por outra altera a média do mesmo modo. As contas ficam com números pequenos.

> [!bizu]
> Na mudança de variável, a classe central vira zero, e as classes vizinhas viram −1 e 1. A média de y mostra quantas "amplitudes" a média está afastada do ponto central.

## Média geométrica

A **média geométrica** de n números positivos é a raiz n-ésima do produto deles:

    G = (x₁ · x₂ · … · xₙ)^(1/n)

O expoente 1/n significa "raiz n-ésima". Para dois números, G é a raiz quadrada do produto. Para 2 e 8, G = √16 = **4**. Para os três números 2, 4 e 8, G = (64)^(1/3) = **4**.

Quando todos os valores são iguais, a conta é **trivial**: a média geométrica é igual ao próprio valor, assim como a aritmética. Em uma **progressão geométrica**, em que cada termo é o anterior multiplicado por uma razão fixa, a média geométrica é o termo central. As contas telefônicas de um escritório, em três bimestres seguidos, de 1 000, 2 000 e 4 000 reais, formam uma progressão geométrica de razão 2, e a média geométrica é 2 000, o valor do meio. A média aritmética seria 2 333, maior que a geométrica.

A média geométrica só existe para números **positivos**. Se um dos valores é zero, a média é zero. Valores negativos tornam a raiz indefinida em muitos casos.

### Quando usar

A média geométrica é a indicada para **taxas de crescimento acumulado** e para razões. Imagine que uma população dobra no primeiro período, quadruplica no segundo e octuplica no terceiro. Os fatores de crescimento são 2, 4 e 8. A média geométrica dos fatores é (2 · 4 · 8)^(1/3) = 4. Se a população começa com 100, o crescimento real é 100 · 2 · 4 · 8 = 6 400. Aplicando o fator médio 4 três vezes, 100 · 4 · 4 · 4 = 6 400, o mesmo total. Já a média aritmética dos fatores, (2 + 4 + 8)/3 = 4,67, daria 100 · 4,67³ ≈ 10 160, que está errado.

| Situação | Média adequada |
| --- | --- |
| Notas de provas | Aritmética |
| Fatores de crescimento sucessivos | Geométrica |
| Velocidade média em trechos iguais | Harmônica |
| Preço médio com quantidades | Ponderada |

### Propriedades da média geométrica

A média geométrica do produto de duas variáveis é o produto das médias geométricas. Uma propriedade prática é a ligação com os **logaritmos**: o logaritmo da média geométrica é a média aritmética dos logaritmos dos valores. Isso permite calcular G sem raízes: log G = (log x₁ + … + log xₙ)/n. Além disso, se todos os valores são multiplicados por k, a média geométrica fica multiplicada por k, e G sempre está entre o menor e o maior valor.

### Como calcular a raiz: fatoração

Em prova, a calculadora não existe. A saída é **fatorar** o produto em números primos e agrupar os fatores iguais de acordo com a ordem da raiz. Para os três números 4, 6 e 9, o produto é 216. Fatorando, 216 = 2³ · 3³ = (2 · 3)³ = 6³. A raiz cúbica é, portanto, **6**. Antes de multiplicar, vale fatorar cada número: 4 = 2², 6 = 2 · 3 e 9 = 3². O produto 2² · 2 · 3 · 3² = 2³ · 3³ também aponta para 6.

A ideia tem uma interpretação geométrica. A média geométrica das três arestas de um prisma retangular de 2 por 4 por 8 é 4: o cubo de aresta 4 tem o mesmo volume (64) do prisma. A média geométrica de dois lados de um retângulo é o lado do quadrado de mesma área.

> [!resolvido] Média geométrica de notas
> **Enunciado.** As notas de um candidato em Mat1, Mat2 e Língua Portuguesa foram 4, 6 e 9. Calcule a média geométrica e compare com a média aritmética.
>
> **Raciocínio.** Multiplicam-se as três notas e extrai-se a raiz cúbica, por fatoração.
>
> **Conta.** Produto: 4 · 6 · 9 = 216 = 6³. Média geométrica: 6. Média aritmética: (4 + 6 + 9)/3 = 19/3 ≈ 6,33.
>
> **Resposta.** A média geométrica é 6, e é menor que a aritmética, 6,33.
>
> **Variante com incógnita.** Se a média geométrica de Mat1, Mat2 e Língua Portuguesa fosse 6, com Mat1 = 4 e Mat2 = 6, a nota desconhecida x satisfaria 4 · 6 · x = 6³ = 216, logo x = 9. Os fatores primos de 216 (2³ · 3³) mostram a resposta sem calculadora.

> [!resolvido] Crescimento médio
> **Enunciado.** A população de uma unidade prisional (número de presos) cresceu 25% em um período e 80% no seguinte. Qual foi a taxa média de crescimento por período?
>
> **Raciocínio.** Os fatores de crescimento são 1,25 e 1,80. A taxa média corresponde à média geométrica dos fatores.
>
> **Conta.** O produto é 1,25 · 1,80 = 2,25. A raiz quadrada de 2,25 é 1,5. Conferindo: 1,5 · 1,5 = 2,25, o crescimento total real.
>
> **Resposta.** Taxa média de 50% por período. A média aritmética das taxas, 52,5%, é maior que a taxa correta.

### Média geométrica ponderada

Quando os valores têm pesos (ou frequências), usa-se o produto com os pesos como expoentes, e a raiz é de ordem igual à soma dos pesos:

    G = (x₁^p₁ · x₂^p₂ · … · xₙ^pₙ)^(1 / Σ pᵢ)

> [!resolvido] Média geométrica ponderada
> **Enunciado.** Calcule a média geométrica ponderada dos valores 4 (peso 1) e 32 (peso 2).
>
> **Raciocínio.** Os pesos são expoentes, e a raiz tem ordem 1 + 2 = 3.
>
> **Conta.** O produto é 4¹ · 32² = 4 · 1 024 = 4 096. A raiz cúbica de 4 096 é 16, pois 16 · 16 · 16 = 4 096.
>
> **Resposta.** 16.

Uma verificação de coerência: o resultado fica entre 4 e 32 e mais perto de 32, porque o peso maior é o do 32. A média aritmética ponderada seria (4 + 64)/3 ≈ 22,7, maior que 16, o que confirma a relação entre as médias: a aritmética nunca é menor que a geométrica.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Classes:** a armadilha é usar o limite da classe em vez do ponto médio, ou esquecer que o resultado é aproximado.
- **Mudança de variável:** a questão fornece y e pede x̄, e o erro está em esquecer de multiplicar por h e somar a.
- **Taxas acumuladas:** usa-se média geométrica de fatores, e não a aritmética das taxas.
- **Existência:** afirmação de que a média geométrica existe para valores nulos ou negativos.
- **Comparação:** a banca pergunta qual média é maior e espera a resposta "aritmética ≥ geométrica".

> [!atencao] Fator, e não taxa
> Para usar a média geométrica de crescimentos, trabalhe com **fatores**: 10% de aumento é o fator 1,10, e uma queda de 20% é o fator 0,80. A média geométrica das taxas 10 e −20 não tem sentido.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Fórmula ou regra | Cuidado |
| --- | --- | --- |
| Média por classes | Σ PMᵢ·fᵢ / Σ fᵢ | É uma aproximação |
| Ponto médio | (limite inferior + limite superior)/2 | Não use os limites |
| Mudança de variável | x̄ = a + h·ȳ | Volte à escala original |
| Média geométrica | Raiz n-ésima do produto | Só para números positivos |
| Uso | Fatores de crescimento | Use fator, e não taxa |
| Ponderada | Pesos como expoentes | Raiz de ordem Σ pᵢ |

### Para fixar

- Em dados por classes, cada classe é representada pelo seu ponto médio.
- A média por classes é aproximada e se calcula como Σ PMᵢ·fᵢ / Σ fᵢ.
- Na mudança de variável, yᵢ = (PMᵢ − a)/h e x̄ = a + h·ȳ.
- A média geométrica é a raiz n-ésima do produto dos n valores.
- A média geométrica exige valores positivos.
- Taxas de crescimento acumulado pedem média geométrica dos fatores.
- Na média geométrica ponderada, os pesos são expoentes e a raiz tem ordem igual à soma dos pesos.
- O logaritmo da média geométrica é a média dos logaritmos.
