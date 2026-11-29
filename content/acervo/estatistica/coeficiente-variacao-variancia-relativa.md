---
id: "estatistica/coeficiente-variacao-variancia-relativa"
titulo: "Coeficiente de variação e variância relativa"
objetivo: "Prever o efeito de somar ou multiplicar uma constante sobre o coeficiente."
materias: ["estatistica"]
base: [{"aula": "estatistica/a04", "paginas": "62-72"}]
edital: ["geral:4.3", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-37"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a04/s06: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. As faixas de interpretação do coeficiente de variação (menos de 15%, de 15% a 30%, mais de 30%) são uma convenção didática usual e variam entre autores; o enunciado de prova costuma fornecer o critério."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a04/s06", "partes": "todas"}]
blocos: [{"titulo": "Coeficiente de variação", "trecho": "estatistica/a04/s06"}, {"titulo": "Coeficiente de variação em dados agrupados", "trecho": "estatistica/a04/s06"}, {"titulo": "Variância relativa", "trecho": "estatistica/a04/s06"}, {"titulo": "Propriedades", "trecho": "estatistica/a04/s06"}, {"titulo": "Homens e mulheres: um exemplo comparado", "trecho": "estatistica/a04/s06"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a04/s06"}]
---
Todas as medidas vistas até agora são **absolutas**: dependem da unidade dos dados. Isso impede comparar conjuntos de natureza diferente. Qual varia mais, a altura das pessoas em centímetros ou o peso em quilogramas? E dois grupos de mesma unidade, mas de médias muito diferentes, como salários de 1.000 e de 10.000 reais? Para esses casos servem as medidas de **dispersão relativa**: o **coeficiente de variação**, que é o desvio padrão em proporção da média, e a **variância relativa**, que é esse mesmo coeficiente elevado ao quadrado.

> [!objetivos]
> - Calcular o coeficiente de variação a partir do desvio padrão e da média.
> - Usar o coeficiente para comparar a homogeneidade de conjuntos distintos.
> - Calcular a variância relativa e relacioná-la ao coeficiente de variação.
> - Prever o efeito de somar ou multiplicar uma constante sobre o coeficiente.

## Coeficiente de variação

O **coeficiente de variação (CV)**, também chamado de dispersão relativa ou coeficiente de Pearson, é a razão entre o desvio padrão e a média:

    CV = σ / μ   (população)        CV = s / x̄   (amostra)

Costuma ser expresso em porcentagem. Como a divisão cancela a unidade, o CV é um número **puro**, sem unidade, e permite comparar dados de grandezas diferentes. Quanto **menor** o CV, mais homogêneo é o conjunto em relação à sua média; quanto maior, mais heterogêneo. Ele só faz sentido para médias positivas e diferentes de zero.

Para os oito tempos de atendimento, com média 22, o desvio padrão populacional é 9,96, e o CV é 9,96/22 ≈ **45,3%**. Com o desvio padrão amostral, 10,65, o CV é de cerca de 48,4%.

> [!resolvido] Comparando a homogeneidade de duas séries
> **Enunciado.** A série A tem média 50 e desvio padrão 5. A série B tem média 20 e desvio padrão 3. Qual é mais homogênea?
>
> **Raciocínio.** Compara-se o desvio padrão em proporção da média. A série de menor CV é a mais homogênea, mesmo que seu desvio padrão absoluto seja maior.
>
> **Conta.** CV de A = 5/50 = 0,10 = 10%. CV de B = 3/20 = 0,15 = 15%.
>
> **Resposta.** A série A, apesar de ter desvio padrão maior (5 contra 3), é a mais homogênea, porque seu CV é de 10%, contra 15% da B.

### Interpretação por faixas

Há uma convenção didática para classificar a dispersão relativa, que costuma ser fornecida no enunciado:

| Coeficiente de variação | Dispersão |
| --- | --- |
| Até 15% | Baixa; dados homogêneos |
| De 15% a 30% | Média |
| Acima de 30% | Alta; dados heterogêneos |

Pela convenção, os oito tempos (CV de 45,3%) formam um conjunto de alta dispersão relativa, enquanto um conjunto com média 50 e desvio padrão 5 (10%) é de baixa dispersão.

### Grandezas diferentes

O principal uso do CV é comparar variabilidade entre variáveis em unidades distintas. Se a altura de um grupo tem média 170 cm e desvio padrão 8,5 cm, o CV é 8,5/170 = 5%. Se o peso do mesmo grupo tem média 70 kg e desvio padrão 10,5 kg, o CV é 10,5/70 = 15%. Embora um número esteja em centímetros e outro em quilogramas, o CV mostra que o peso varia, proporcionalmente, três vezes mais do que a altura.

> [!pegadinha]
> Concluir que o conjunto de maior desvio padrão é o mais heterogêneo. Quando as médias são diferentes, a comparação correta é pelo **coeficiente de variação**, e não pelo desvio padrão. No exemplo, o desvio padrão da série A é maior, mas a série A é a mais homogênea.

## Coeficiente de variação em dados agrupados

O cálculo é o mesmo: obtém-se o desvio padrão da tabela, calcula-se a média e divide-se. Para as classes 0 ⊢ 10 a 40 ⊢ 50, com frequências 5, 10, 20, 10 e 5, a média é 25 e o desvio padrão populacional é √120 ≈ 10,95. O CV é 10,95/25 ≈ **43,8%**. Para os dados sem classes (x = 1 a 5, frequências 2, 4, 8, 4, 2), a média é 3 e o desvio padrão é √1,2 ≈ 1,095, e o CV é 1,095/3 ≈ **36,5%**.

```grafico Dois conjuntos de mesma média e dispersões diferentes
{"tipo": "histograma", "titulo": "Distribuição com CV de 43,8%", "eixoX": "valor", "eixoY": "frequência",
 "classes": [[0, 10], [10, 20], [20, 30], [30, 40], [40, 50]], "frequencias": [5, 10, 20, 10, 5]}
```

## Variância relativa

A **variância relativa** é a razão entre a variância e o quadrado da média:

    VR = σ² / μ² = CV²

É o quadrado do coeficiente de variação, e também um número puro. Para a série A, VR = 25/2.500 = 0,01, que é 0,10². Para a série B, VR = 9/400 = 0,0225, que é 0,15². A relação permite ir de um a outro: se a variância relativa vale 0,04, o CV é √0,04 = 0,20 = 20%.

| Medida | Fórmula | Unidade |
| --- | --- | --- |
| Desvio padrão | √(variância) | A mesma dos dados |
| Coeficiente de variação | Desvio padrão / média | Sem unidade |
| Variância relativa | Variância / média ao quadrado | Sem unidade |

## Propriedades

| Operação sobre todos os valores | Efeito no coeficiente de variação |
| --- | --- |
| Multiplicar ou dividir por uma constante c positiva | Não muda |
| Somar ou subtrair uma constante c | Muda, porque a média muda e o desvio padrão não |

Se todos os valores são multiplicados por c, o desvio padrão e a média são multiplicados pelo mesmo fator, e a razão fica igual. Já a soma altera a média e deixa o desvio padrão, e portanto o coeficiente muda. Os oito tempos têm CV de 45,3%. Triplicar todos mantém o CV em 45,3%. Somar 5 a todos leva a média a 27, com o mesmo desvio padrão de 9,96, e o CV cai para 9,96/27 ≈ 36,9%.

> [!resolvido] Efeito da soma e do produto no coeficiente
> **Enunciado.** Um conjunto tem média 40 e coeficiente de variação de 20%. Cada valor é multiplicado por 3. Em seguida, soma-se 10 a cada valor. Qual é o CV final?
>
> **Raciocínio.** O desvio padrão original é 20% de 40. Multiplicar por 3 multiplica média e desvio padrão por 3. Somar 10 desloca só a média.
>
> **Conta.** O desvio padrão original é 0,20 · 40 = 8. Após multiplicar por 3, a média é 120 e o desvio padrão é 24, com CV de 20%, que não mudou. Após somar 10, a média é 130 e o desvio padrão continua 24. O CV é 24/130 ≈ 18,5%.
>
> **Resposta.** O CV final é de cerca de 18,5%.

> [!bizu]
> Resuma as propriedades com uma pergunta: a operação preserva a **razão** entre desvio padrão e média? Multiplicar preserva, e então o CV não muda. Somar não preserva, e então o CV muda. Já a variância relativa segue o mesmo caminho, porque é o quadrado do CV.

## Homens e mulheres: um exemplo comparado

Uma pesquisa de remuneração mensal encontrou, entre homens, média de 1.800 reais e desvio padrão de 441 reais. Entre mulheres, média de 1.500 reais e desvio padrão de 471 reais. O desvio padrão das mulheres é maior, mas a pergunta correta é qual grupo é mais disperso em relação à própria média.

| Grupo | Média | Desvio padrão | Coeficiente de variação |
| --- | --- | --- | --- |
| Homens | 1.800 | 441 | 441/1.800 = 24,5% |
| Mulheres | 1.500 | 471 | 471/1.500 = 31,4% |
| Subtotal da comparação | | | Diferença de 6,9 pontos percentuais |

Em símbolos, com x̄homens = 1800 e x̄mulheres = 1500, temos CVhomens = 441/1800 ≈ 24,5% e CVmulheres = 471/1500 ≈ 31,4%. O CV das mulheres é maior: pela convenção das faixas, a remuneração delas tem dispersão alta (acima de 30%), enquanto a dos homens tem dispersão média. A variância relativa confirma: 0,245² ≈ 0,06 para os homens e 0,314² ≈ 0,099 para as mulheres.

**Três setores de uma empresa.** Uma empresa informou os dados de seus empregados, em centenas de reais. No setor A, a média é 320 e o desvio padrão é 48, com CV de 48/320 = 15%. No setor B, a média é 270 e o desvio padrão é 54, com CV de 54/270 = 20%. No setor C, a média é 378 e o desvio padrão é 56,7, e o CV é 56,7/378 = 15%. Os setores A e C têm a mesma dispersão relativa, embora o desvio padrão do C seja maior (56,7 contra 48). O setor B é o menos homogêneo, ainda que seu desvio padrão fique entre os dois.

**Estaturas.** Nas estaturas dos 40 alunos, a média é 166 cm e o desvio padrão é √24 ≈ 4,90 cm, e o CV é 4,90/166 ≈ 2,95%. Esse é um coeficiente baixíssimo: as estaturas são muito homogêneas em relação à média, como costuma ocorrer com medidas físicas de grupos parecidos.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Comparação:** dois conjuntos com médias e desvios padrão diferentes, e a pergunta sobre qual é mais homogêneo.
- **Cálculo direto:** média e desvio padrão dados, com o pedido do CV em porcentagem.
- **Variância relativa:** converter entre CV e variância relativa (elevar ao quadrado ou extrair a raiz).
- **Propriedades:** o efeito de multiplicar ou somar uma constante sobre o CV.
- **Conceito:** o CV é adimensional e permite comparar variáveis de unidades diferentes.

## Mapa da seção

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Coeficiente de variação | Desvio padrão / média | Número puro; só para média positiva |
| Homogeneidade | Menor CV é mais homogêneo | Não comparar pelos desvios padrão |
| Variância relativa | Variância / média ao quadrado | É o CV ao quadrado |
| Multiplicar por c | CV inalterado | Média e desvio padrão escalam juntos |
| Somar c | CV muda | Só a média muda |
| Faixas | Até 15%, 15% a 30%, acima de 30% | Convenção; o enunciado costuma fornecer |

### Para fixar

- O coeficiente de variação é o desvio padrão dividido pela média.
- Ele não tem unidade e permite comparar conjuntos de grandezas diferentes.
- O conjunto de menor CV é o mais homogêneo.
- A comparação de homogeneidade entre médias diferentes deve usar o CV, e não o desvio padrão.
- A variância relativa é a variância dividida pelo quadrado da média, igual ao CV ao quadrado.
- Multiplicar todos os valores por c positivo não altera o CV.
- Somar uma constante aos valores altera o CV, porque muda a média.
- Em porcentagem, o CV é multiplicado por 100.
