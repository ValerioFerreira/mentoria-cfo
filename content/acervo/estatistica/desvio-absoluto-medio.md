---
id: "estatistica/desvio-absoluto-medio"
titulo: "Desvio absoluto médio"
objetivo: "Interpretar o desvio médio como medida de dispersão absoluta."
materias: ["estatistica"]
base: [{"aula": "estatistica/a04", "paginas": "27-38"}]
edital: ["geral:4.3", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-37"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a04/s03: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. O desvio médio é apresentado em relação à média aritmética, que é o uso mais comum em provas; a versão em relação à mediana é citada de passagem."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a04/s03", "partes": "todas"}]
blocos: [{"titulo": "A ideia do desvio médio", "trecho": "estatistica/a04/s03"}, {"titulo": "Dados não agrupados", "trecho": "estatistica/a04/s03"}, {"titulo": "Dados agrupados sem classes", "trecho": "estatistica/a04/s03"}, {"titulo": "Dados agrupados em classes", "trecho": "estatistica/a04/s03"}, {"titulo": "Propriedades do desvio médio", "trecho": "estatistica/a04/s03"}, {"titulo": "Três exemplos com contextos de prova", "trecho": "estatistica/a04/s03"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a04/s03"}]
---
A soma dos desvios em relação à média é sempre zero (os positivos compensam os negativos), e por isso ela não serve como medida de dispersão. A solução mais direta é eliminar o sinal tomando o **módulo** de cada desvio e, depois, tirar a média. É o **desvio absoluto médio**, ou simplesmente **desvio médio**. Ele é fácil de interpretar, porque dá em unidades dos dados o afastamento típico em relação à média, e aparece em provas com cálculos curtos, geralmente em tabelas de frequências.

> [!objetivos]
> - Calcular o desvio médio para dados não agrupados.
> - Calcular o desvio médio para dados agrupados sem classes e em classes.
> - Aplicar as propriedades do desvio médio diante de somas e produtos por constantes.
> - Interpretar o desvio médio como medida de dispersão absoluta.

## A ideia do desvio médio

O desvio médio é a média dos módulos dos desvios em relação à média aritmética:

    DM = Σ |x_i − x̄| / n

Em palavras: some a distância de cada valor à média, sem considerar o sinal, e divida pelo número de observações. Se todos os valores fossem iguais, DM seria zero. Quanto maior o DM, mais afastados da média, em média, estão os dados. Ele é medido na **mesma unidade dos dados**: se os valores são minutos, o DM é em minutos.

## Dados não agrupados

Para os oito tempos de atendimento, 12, 14, 15, 17, 20, 24, 30 e 44 minutos, com média 22, os módulos dos desvios são 10, 8, 7, 5, 2, 2, 8 e 22. A soma é 64, e o desvio médio é 64/8 = **8 minutos**. Na linguagem do problema: em média, cada chamado se afasta 8 minutos do tempo médio de 22 minutos.

> [!resolvido] Desvio médio de um conjunto simples
> **Enunciado.** Em cinco viaturas, o consumo diário de combustível, em litros, foi 10, 12, 14, 16 e 18. Calcule o desvio médio.
>
> **Raciocínio.** Calcula-se primeiro a média e depois a média dos módulos dos desvios.
>
> **Conta.** A média é (10 + 12 + 14 + 16 + 18)/5 = 14. Os módulos dos desvios são 4, 2, 0, 2 e 4, que somam 12. O desvio médio é 12/5 = 2,4.
>
> **Resposta.** O desvio médio é de 2,4 litros.

## Dados agrupados sem classes

Quando cada valor aparece com uma frequência f_i, o módulo do desvio é multiplicado por f_i e divide-se pelo total de observações n = Σ f_i:

    DM = Σ f_i · |x_i − x̄| / Σ f_i

Considere a tabela com 20 observações:

| x_i | f_i | x_i · f_i | módulo do desvio | f_i · módulo do desvio |
| --- | --- | --- | --- | --- |
| 1 | 2 | 2 | 2 | 4 |
| 2 | 4 | 8 | 1 | 4 |
| 3 | 8 | 24 | 0 | 0 |
| 4 | 4 | 16 | 1 | 4 |
| 5 | 2 | 10 | 2 | 4 |
| **Soma** | **20** | **60** | | **16** |

A média é 60/20 = 3. A soma de f_i · |x_i − 3| é 16, e o desvio médio é 16/20 = **0,8**.

## Dados agrupados em classes

Quando os dados estão em intervalos de classe, usa-se o **ponto médio** de cada classe como representante: DM = Σ f_i · |PM_i − x̄| / Σ f_i. A média também é calculada com os pontos médios.

> [!resolvido] Desvio médio em classes
> **Enunciado.** Em uma distribuição de 50 observações, as classes 0 ⊢ 10, 10 ⊢ 20, 20 ⊢ 30, 30 ⊢ 40 e 40 ⊢ 50 têm frequências 5, 10, 20, 10 e 5. Calcule o desvio médio.
>
> **Raciocínio.** Usam-se os pontos médios 5, 15, 25, 35 e 45. Primeiro se acha a média e depois a média ponderada dos módulos dos desvios.
>
> **Conta.** A média é (5·5 + 10·15 + 20·25 + 10·35 + 5·45)/50 = 1.250/50 = 25. Os módulos dos desvios dos pontos médios são 20, 10, 0, 10 e 20. Multiplicando pelas frequências: 5·20 = 100, 10·10 = 100, 20·0 = 0, 10·10 = 100 e 5·20 = 100, que somam 400. O desvio médio é 400/50 = 8.
>
> **Resposta.** O desvio médio é 8.

```grafico Distribuição simétrica em torno de 25
{"tipo": "histograma", "titulo": "Distribuição em classes (50 observações)", "eixoX": "valor", "eixoY": "frequência",
 "classes": [[0, 10], [10, 20], [20, 30], [30, 40], [40, 50]], "frequencias": [5, 10, 20, 10, 5]}
```

## Propriedades do desvio médio

O desvio médio herda as propriedades das medidas de dispersão que já vimos.

| Operação sobre todos os valores | Efeito no desvio médio |
| --- | --- |
| Somar ou subtrair uma constante c | Não muda |
| Multiplicar ou dividir por c | É multiplicado ou dividido pelo módulo de c |

No conjunto dos oito tempos, o desvio médio é 8. Se cada tempo aumentar 5 minutos, a média sobe para 27, os desvios não mudam e o desvio médio continua 8. Se cada tempo triplicar, a média vai a 66, cada módulo do desvio triplica e o desvio médio chega a 24.

> [!bizu]
> Resumo das duas regras: **somar não muda, multiplicar escala**. Para o desvio médio, o fator é |c|: multiplicar os dados por −2 multiplica o DM por 2, porque o módulo apaga o sinal.

Outra propriedade: o desvio médio calculado em relação à **mediana** é menor ou igual ao calculado em relação à média, porque a mediana minimiza a soma dos módulos. Nos oito tempos, em relação à mediana 18,5, a soma dos módulos é 60, e o desvio médio é 60/8 = 7,5, contra 8 em relação à média.

> [!pegadinha]
> Calcular o desvio médio sem tirar o módulo e obter zero. Sem o módulo, a soma dos desvios em relação à média é sempre nula, e o resultado seria zero. Outra falha comum é, em classes, esquecer de multiplicar o módulo do desvio pela frequência.

## Três exemplos com contextos de prova

**Visualizações diárias.** Um canal de estudos fez uma semana de revisão para estudantes da área fiscal e registrou, de segunda a domingo, as visualizações diárias: 5.200, 6.300, 4.100, 3.500, 3.100, 3.700 e 3.500. A soma é 29.400, e a média é 4.200 por dia. Os módulos dos desvios são 1.000, 2.100, 100, 700, 1.100, 500 e 700, que somam 6.200. O desvio médio é 6.200/7 ≈ 885,7 visualizações. Isso significa que, em média, cada dia se afastou cerca de 886 visualizações da média da semana. A terça-feira, com 6.300, foi o dia mais atípico.

**Reclamações mensais registradas.** Em uma central de atendimento, os números mensais de reclamações em dez meses foram 100, 70, 70, 60, 50, 100, 50, 50, 30 e 20. A soma é 600, e a média é 60. Iniciaremos pelos módulos dos desvios: 40, 10, 10, 0, 10, 40, 10, 10, 30 e 40, que somam 200. O desvio médio é 200/10 = 20. O maior desvio absoluto é 40, e ele ocorre três vezes: nos dois meses de 100 reclamações e no de 20.

**Estaturas em classes.** Nas estaturas de 40 alunos, em classes de 4 cm com pontos médios 154, 158, 162, 166, 170 e 174 e frequências 1, 1, 15, 9, 8 e 6, a média é 6.640/40 = 166 cm. Os módulos dos desvios dos pontos médios são 12, 8, 4, 0, 4 e 8, e os produtos com as frequências somam 12 + 8 + 60 + 0 + 32 + 48 = 160. O desvio médio é 160/40 = 4 cm.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Cálculo direto:** dado um conjunto pequeno, calcular a média e depois o desvio médio.
- **Tabela de frequências:** usar f_i · |x_i − x̄|, com atenção para somar as frequências corretamente.
- **Classes:** usar os pontos médios como representantes.
- **Propriedades:** o novo desvio médio depois de somar uma constante, de multiplicar por uma constante ou de mudar o sinal.
- **Conceito:** o desvio médio é uma medida de dispersão absoluta, calculada na unidade dos dados.

## Mapa da seção

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Não agrupados | soma dos módulos dos desvios / n | Tirar o módulo |
| Agrupados sem classes | Σ f_i · módulo do desvio / Σ f_i | Multiplicar pela frequência |
| Em classes | Σ f_i · módulo do desvio do ponto médio / Σ f_i | Ponto médio como representante |
| Somar c | Não altera o DM | Média desloca |
| Multiplicar por c | DM multiplicado pelo módulo de c | Sinal desaparece |

### Para fixar

- O desvio médio é a média dos módulos dos desvios em relação à média aritmética.
- Tirar o módulo evita que os desvios se anulem, já que a soma dos desvios sem módulo é zero.
- Ele é medido na mesma unidade dos dados.
- Em dados agrupados, multiplica-se cada módulo pela frequência e divide-se pelo total.
- Em classes, os pontos médios representam as classes.
- Somar uma constante aos dados não altera o desvio médio.
- Multiplicar os dados por c multiplica o desvio médio por |c|.
- O desvio médio em relação à mediana nunca é maior que em relação à média.
