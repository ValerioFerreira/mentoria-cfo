---
id: "estatistica/variancia"
titulo: "Variância"
objetivo: "Aplicar as propriedades da variância diante de constantes."
materias: ["estatistica"]
base: [{"aula": "estatistica/a04", "paginas": "39-49"}]
edital: ["geral:4.3", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-37"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a04/s04: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. A variância amostral com divisor n − 1 é apresentada como estimador não viesciado da variância populacional, sem demonstração; o enunciado de prova costuma indicar se os dados são população ou amostra."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a04/s04", "partes": "todas"}]
blocos: [{"titulo": "A definição da variância", "trecho": "estatistica/a04/s04"}, {"titulo": "Fórmula de cálculo", "trecho": "estatistica/a04/s04"}, {"titulo": "Dados agrupados sem classes", "trecho": "estatistica/a04/s04"}, {"titulo": "Dados agrupados em classes", "trecho": "estatistica/a04/s04"}, {"titulo": "Propriedades da variância", "trecho": "estatistica/a04/s04"}, {"titulo": "Variância em uma tabela de filhos", "trecho": "estatistica/a04/s04"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a04/s04"}]
---
A variância é a medida de dispersão mais importante da Estatística. Em vez de usar o módulo dos desvios, como faz o desvio médio, ela eleva os desvios ao quadrado, o que elimina o sinal e dá mais peso aos afastamentos grandes. A variância está por trás do desvio padrão, do coeficiente de variação e de quase tudo o que se faz depois em inferência. Em prova, os pontos de maior risco são a escolha entre dividir por n ou por n − 1, o cálculo em tabelas de frequências e as propriedades diante de somas e produtos por constantes, nas quais o fator é o quadrado da constante.

> [!objetivos]
> - Calcular a variância populacional e a amostral para dados não agrupados.
> - Usar a fórmula de cálculo, a média dos quadrados menos o quadrado da média.
> - Calcular a variância para dados agrupados sem classes e em classes.
> - Aplicar as propriedades da variância diante de constantes.

## A definição da variância

A variância é a **média dos quadrados dos desvios** em relação à média. Há duas versões, conforme os dados representem toda a população ou apenas uma amostra:

| Versão | Símbolo | Fórmula | Quando usar |
| --- | --- | --- | --- |
| Populacional | σ² | Σ (x_i − μ)² / N | Os dados são todos os elementos da população |
| Amostral | S² (ou s²) | Σ (x_i − x̄)² / (n − 1) | Os dados são uma amostra, usada para estimar a variância da população |

O divisor **n − 1** da variância amostral se chama correção de Bessel. Como a média amostral é calculada com os próprios dados, ela já "gasta" um grau de liberdade, e dividir por n subestimaria a variância da população. Com n − 1, o estimador deixa de ser viesado. A diferença diminui quando n cresce.

Para os oito tempos de atendimento (12, 14, 15, 17, 20, 24, 30 e 44, com média 22), a soma dos quadrados dos desvios é 100 + 64 + 49 + 25 + 4 + 4 + 64 + 484 = 794. A variância populacional é 794/8 = **99,25** e a variância amostral é 794/7 ≈ **113,43**, ambas em minutos ao quadrado.

> [!pegadinha]
> Dividir por n quando a questão trata os dados como amostra, ou por n − 1 quando trata como população. A palavra-chave está no enunciado: "população", "todos os elementos" ou "dados completos" pedem N; "amostra" pede n − 1. Outro erro frequente é esquecer que a variância fica em unidades **ao quadrado**.

## Fórmula de cálculo

Desenvolvendo o quadrado do desvio, chega-se a uma fórmula que evita calcular cada desvio:

    σ² = (Σ x_i²) / N − μ²

Ou seja, a variância populacional é a **média dos quadrados menos o quadrado da média**. Para os oito tempos, Σ x² = 144 + 196 + 225 + 289 + 400 + 576 + 900 + 1.936 = 4.666. Então 4.666/8 = 583,25, e 583,25 − 22² = 583,25 − 484 = 99,25. O resultado confere.

> [!resolvido] Variância de um conjunto simples
> **Enunciado.** O consumo diário de combustível de cinco viaturas, em litros, foi 10, 12, 14, 16 e 18. Calcule a variância populacional e a amostral.
>
> **Raciocínio.** Acha-se a média e depois a soma dos quadrados dos desvios.
>
> **Conta.** A média é 14. Os desvios são −4, −2, 0, +2 e +4, e seus quadrados são 16, 4, 0, 4 e 16, que somam 40. A variância populacional é 40/5 = 8, e a amostral é 40/4 = 10. Conferência pela fórmula de cálculo: Σ x² = 100 + 144 + 196 + 256 + 324 = 1.020; 1.020/5 − 14² = 204 − 196 = 8.
>
> **Resposta.** Variância populacional de 8 e amostral de 10 (litros ao quadrado).

## Dados agrupados sem classes

Com a tabela de frequências, cada desvio ao quadrado é multiplicado pela sua frequência:

    σ² = Σ f_i · (x_i − μ)² / Σ f_i       ou       σ² = Σ f_i x_i² / Σ f_i − μ²

Para a tabela com x = 1, 2, 3, 4, 5 e frequências 2, 4, 8, 4, 2 (N = 20, média 3):

| x_i | f_i | desvio | desvio ao quadrado | f_i · desvio ao quadrado |
| --- | --- | --- | --- | --- |
| 1 | 2 | −2 | 4 | 8 |
| 2 | 4 | −1 | 1 | 4 |
| 3 | 8 | 0 | 0 | 0 |
| 4 | 4 | +1 | 1 | 4 |
| 5 | 2 | +2 | 4 | 8 |
| **Soma** | **20** | | | **24** |

A variância populacional é 24/20 = **1,2**, e a amostral é 24/19 ≈ **1,263**. Pela fórmula de cálculo: Σ f x² = 2 + 16 + 72 + 64 + 50 = 204; 204/20 − 3² = 10,2 − 9 = 1,2, o que confere.

## Dados agrupados em classes

Em classes, o ponto médio PM_i substitui o valor x_i, e as fórmulas são as mesmas. Para as classes 0 ⊢ 10 a 40 ⊢ 50, com frequências 5, 10, 20, 10 e 5 (N = 50), pontos médios 5, 15, 25, 35 e 45 e média 25, os desvios dos pontos médios são −20, −10, 0, +10 e +20.

> [!resolvido] Variância em classes
> **Enunciado.** Calcule a variância populacional da distribuição de 50 observações nas classes 0 ⊢ 10, 10 ⊢ 20, 20 ⊢ 30, 30 ⊢ 40 e 40 ⊢ 50, com frequências 5, 10, 20, 10 e 5.
>
> **Raciocínio.** Os pontos médios são 5, 15, 25, 35 e 45, e a média, 25. Soma-se f_i vezes o quadrado do desvio do ponto médio.
>
> **Conta.** 5 · 400 + 10 · 100 + 20 · 0 + 10 · 100 + 5 · 400 = 2.000 + 1.000 + 0 + 1.000 + 2.000 = 6.000. A variância populacional é 6.000/50 = 120, e a amostral, 6.000/49 ≈ 122,45. Pela fórmula de cálculo, Σ f PM² = 125 + 2.250 + 12.500 + 12.250 + 10.125 = 37.250, e 37.250/50 − 25² = 745 − 625 = 120.
>
> **Resposta.** Variância populacional de 120 e amostral de aproximadamente 122,45.

```grafico Distribuição com variância 120
{"tipo": "histograma", "titulo": "Distribuição em classes (variância populacional 120)", "eixoX": "valor", "eixoY": "frequência",
 "classes": [[0, 10], [10, 20], [20, 30], [30, 40], [40, 50]], "frequencias": [5, 10, 20, 10, 5]}
```

## Propriedades da variância

| Operação sobre todos os valores | Efeito na variância |
| --- | --- |
| Somar ou subtrair uma constante c | Não muda |
| Multiplicar ou dividir por c | É multiplicada ou dividida por c ao quadrado |
| Todos os valores iguais | A variância é zero |
| Qualquer conjunto | A variância é sempre maior ou igual a zero |

Com os oito tempos, somar 5 a todos mantém a variância em 99,25, porque os desvios não mudam. Triplicar todos eleva a variância a 9 · 99,25 = 893,25, já que cada desvio triplica e o quadrado do desvio é multiplicado por 9.

> [!bizu]
> Compare as três medidas: ao multiplicar por c, a amplitude, o desvio médio e o desvio padrão são multiplicados por **|c|**, mas a variância é multiplicada por **c²**. Pense na unidade: a variância está em unidade ao quadrado, e por isso o fator também é o quadrado.

> [!atencao] Variância não é amplitude
> A variância é sempre positiva ou nula, e quanto maior ela for, maior a dispersão. Ela só é zero quando todos os valores são iguais. Se o enunciado fala em "variância negativa", a afirmação está errada.

## Variância em uma tabela de filhos

Em uma pesquisa sobre o número de filhos de 40 servidores, a distribuição foi: 0 filho (6 servidores), 1 filho (8), 2 filhos (12), 3 filhos (8) e 4 filhos (6). A média é (0 + 8 + 24 + 24 + 24)/40 = 80/40 = 2 filhos. Os desvios são −2, −1, 0, +1 e +2, e a soma ponderada dos quadrados é 6 · 4 + 8 · 1 + 12 · 0 + 8 · 1 + 6 · 4 = 24 + 8 + 0 + 8 + 24 = 64. A variância populacional é 64/40 = 1,6 filho ao quadrado, e a amostral é 64/39 ≈ 1,64.

> [!exemplo] Estaturas e o uso da fórmula de cálculo
> Nas estaturas de 40 alunos, em classes com pontos médios 154, 158, 162, 166, 170 e 174 e frequências 1, 1, 15, 9, 8 e 6, a média é 166 cm. Os desvios ao quadrado dos pontos médios são 144, 64, 16, 0, 16 e 64, e a soma ponderada é 144 + 64 + 240 + 0 + 128 + 384 = 960. A variância populacional é 960/40 = 24 cm ao quadrado, e a amostral, 960/39 ≈ 24,62. Ao usar a fórmula de cálculo, que emprega potências, é preciso lembrar que ela dá a variância populacional; para a amostral, multiplique o resultado por n/(n − 1).

A pesquisa dos filhos mostra um caso útil: se os valores fossem assumidos como todos iguais a 2, a variância seria zero. Na outra ponta, uma variância desconhecida pode ser obtida de um enunciado que dê a soma dos quadrados e a média. Com quilogramas, por exemplo, a unidade da variância seria quilograma ao quadrado, o que reforça a utilização do desvio padrão para a interpretação.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Divisor:** cobrar a diferença entre n e n − 1 em dados populacionais e amostrais.
- **Cálculo em tabelas:** variância com frequências, às vezes dando a soma dos quadrados dos valores.
- **Fórmula de cálculo:** média dos quadrados menos quadrado da média.
- **Propriedades:** o efeito de somar uma constante (nenhum) e de multiplicar por c (fator c²).
- **Unidade:** a variância é medida em unidade ao quadrado, ao contrário do desvio padrão.

## Mapa da seção

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Populacional | Σ (x − μ)² / N | Divisor N |
| Amostral | Σ (x − x̄)² / (n − 1) | Divisor n − 1 |
| Fórmula de cálculo | Média dos quadrados − quadrado da média | Vale para a populacional |
| Agrupados | Pesos pelas frequências | Pontos médios em classes |
| Somar c | Não altera | Desvios iguais |
| Multiplicar por c | Multiplica por c² | Ao contrário da amplitude |

### Para fixar

- A variância é a média dos quadrados dos desvios em relação à média.
- Na população o divisor é N; na amostra, n − 1.
- A variância é medida em unidade ao quadrado.
- Outra forma de calcular: média dos quadrados menos quadrado da média.
- Em dados agrupados, os quadrados dos desvios são ponderados pelas frequências.
- Em classes, usam-se os pontos médios.
- Somar uma constante aos dados não muda a variância.
- Multiplicar os dados por c multiplica a variância por c ao quadrado.
- A variância nunca é negativa e só vale zero se todos os valores forem iguais.
