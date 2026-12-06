---
id: "estatistica/desvios-relacao-media-mediana"
titulo: "Desvios em relação à média e à mediana"
objetivo: "Prever o efeito de somar ou multiplicar os dados por uma constante sobre os desvios."
materias: ["estatistica"]
base: [{"aula": "estatistica/a04", "paginas": "17-26"}]
edital: ["geral:4.3", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-37"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a04/s02: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. A propriedade de mínimo da soma dos módulos em relação à mediana foi ilustrada com um exemplo numérico, sem demonstração."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a04/s02", "partes": "todas"}]
blocos: [{"titulo": "O que é um desvio", "trecho": "estatistica/a04/s02"}, {"titulo": "Propriedades dos desvios", "trecho": "estatistica/a04/s02"}, {"titulo": "Desvios e as medidas de dispersão", "trecho": "estatistica/a04/s02"}, {"titulo": "Salários e sentenças para julgar", "trecho": "estatistica/a04/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a04/s02"}]
---
Antes de definir o desvio médio, a variância e o desvio padrão, é preciso entender o que é um **desvio**: a distância, com sinal, entre cada valor do conjunto e uma medida de referência, quase sempre a média ou a mediana. O desvio médio, a variância e o desvio padrão são construídos a partir dos desvios, e as propriedades desta seção, como "a soma dos desvios em relação à média é zero", aparecem em provas tanto como conceito quanto como atalho de cálculo.

> [!objetivos]
> - Calcular os desvios de um conjunto em relação à média aritmética e à mediana.
> - Reconhecer que a soma dos desvios em relação à média é sempre nula.
> - Aplicar as propriedades de mínimo da soma dos quadrados e dos módulos.
> - Prever o efeito de somar ou multiplicar os dados por uma constante sobre os desvios.

## O que é um desvio

O **desvio** de um valor x_i em relação a uma referência é a diferença entre eles. Em relação à média aritmética, d_i = x_i − x̄. Em relação à mediana, d_i = x_i − Md. O desvio é **positivo** quando o valor está acima da referência, **negativo** quando está abaixo e **nulo** quando coincide com ela. Seu módulo, |x_i − referência|, mede a distância, sem sinal.

Vamos usar o mesmo conjunto de oito tempos de atendimento, em minutos: 12, 14, 15, 17, 20, 24, 30 e 44. A soma é 176, a média é 22 e a mediana é (17 + 20)/2 = 18,5.

| Valor | Desvio em relação à média (22) | Desvio em relação à mediana (18,5) |
| --- | --- | --- |
| 12 | −10 | −6,5 |
| 14 | −8 | −4,5 |
| 15 | −7 | −3,5 |
| 17 | −5 | −1,5 |
| 20 | −2 | +1,5 |
| 24 | +2 | +5,5 |
| 30 | +8 | +11,5 |
| 44 | +22 | +25,5 |
| **Soma** | **0** | **+28** |

## Propriedades dos desvios

### Soma dos desvios em relação à média

A soma dos desvios em relação à média aritmética é **sempre zero**: Σ (x_i − x̄) = 0. Os desvios negativos compensam exatamente os positivos. No exemplo, os negativos somam −32 e os positivos, +32. Essa propriedade é a razão pela qual a média é o "ponto de equilíbrio" dos dados. Ela também significa que a soma dos desvios, sozinha, **não serve** como medida de dispersão, porque sempre dá zero. Por isso as medidas de dispersão usam o módulo ou o quadrado dos desvios.

Em dados agrupados com frequência f_i, a propriedade vale com os pesos: Σ f_i · (x_i − x̄) = 0. Para x = 1, 2, 3, 4 e 5 com frequências 2, 4, 8, 4 e 2, a média é 3, e os produtos f · desvio são −4, −4, 0, +4 e +4, que somam zero.

> [!resolvido] Valor desconhecido com a soma dos desvios
> **Enunciado.** Cinco valores têm média 14. Quatro deles são 8, 11, 14 e 20. Qual é o quinto valor?
>
> **Raciocínio.** A soma dos desvios em relação à média é zero, então o desvio do valor que falta compensa a soma dos outros quatro.
>
> **Conta.** Os desvios dos quatro valores são 8 − 14 = −6, 11 − 14 = −3, 14 − 14 = 0 e 20 − 14 = +6, e somam −3. Logo, o desvio do quinto valor é +3, e x = 14 + 3 = 17. Conferência: 8 + 11 + 14 + 20 + 17 = 70, e 70/5 = 14.
>
> **Resposta.** O quinto valor é 17.

### Mínimos da soma dos quadrados e da soma dos módulos

A média e a mediana são as referências que minimizam coisas diferentes:

| Referência | Minimiza | No exemplo |
| --- | --- | --- |
| Média aritmética | A soma dos **quadrados** dos desvios | 794, contra 892 em relação à mediana |
| Mediana | A soma dos **módulos** dos desvios | 60, contra 64 em relação à média |

Calculando com os oito tempos: em relação à média 22, os quadrados dos desvios somam 100 + 64 + 49 + 25 + 4 + 4 + 64 + 484 = 794 e os módulos somam 64. Em relação à mediana 18,5, os quadrados somam 892 e os módulos somam 60. Ou seja, nenhuma outra referência dá soma de quadrados menor que 794 nem soma de módulos menor que 60. É por essa propriedade que a variância usa a média como centro, e que o desvio médio absoluto pode ser calculado em relação à mediana.

> [!bizu]
> Gravar o par: **média e quadrados**, **mediana e módulos**. A média minimiza a soma dos desvios ao quadrado, e é por isso que a variância é construída em torno dela. A mediana minimiza a soma dos desvios em módulo. E a soma dos desvios com sinal, em relação à média, vale sempre zero.

### Efeito de uma constante nos desvios

Somar uma constante c a todos os valores desloca a média em c, e cada desvio fica igual, porque o valor e a média se movem juntos. Somando 5 aos oito tempos, a média passa a 27, e o desvio do primeiro valor continua −10 (17 − 27). Multiplicar todos os valores por c multiplica a média por c e **cada desvio por c**. Multiplicando os tempos por 3, a média vai para 66 e o desvio do primeiro valor para 36 − 66 = −30.

| Operação sobre os dados | Média | Desvios |
| --- | --- | --- |
| Somar c | Soma c | Não mudam |
| Multiplicar por c | Multiplica por c | Multiplicam por c |

> [!pegadinha]
> Dizer que a soma dos desvios em relação à mediana é zero. Quem tem soma nula é a **média**. Em relação à mediana, a soma dos desvios só é nula quando média e mediana coincidem, como em uma distribuição simétrica. No exemplo, a soma foi +28.

```grafico Tempos de atendimento e posição da média e da mediana
{"tipo": "histograma", "titulo": "Tempos de atendimento (8 chamados)", "eixoX": "minutos", "eixoY": "chamados",
 "classes": [[10, 20], [20, 30], [30, 40], [40, 50]], "frequencias": [4, 2, 1, 1]}
```

No gráfico, a média (22) fica acima da mediana (18,5) porque o valor 44 puxa a média para a direita.

## Desvios e as medidas de dispersão

Os desvios são a matéria-prima das medidas que vêm a seguir. Se tomarmos o **módulo** de cada desvio e calcularmos a média, teremos o **desvio médio**. Se tomarmos o **quadrado** de cada desvio e calcularmos a média, teremos a **variância**. A raiz quadrada da variância é o **desvio padrão**. Veremos um capítulo para cada uma dessas medidas.

## Salários e sentenças para julgar

Uma pequena empresa emprega cinco funcionários e paga os seguintes salários mensais, em reais: 1.000, 1.200, 1.400, 1.600 e 1.800. A soma é 7.000, e a média é 1.400. Os desvios em relação à média são −400, −200, 0, +200 e +400. Quem ganha 1.400 tem desvio nulo, porque seu salário coincide com a média; é a propriedade da soma nula que garante que os desvios positivos (+600 no total) compensem os negativos (−600). Os valores centrais da sequência ordenada também ajudam: como o número de salários é ímpar, a mediana é o salário do meio, 1.400, igual à média, e a soma dos desvios em relação à mediana também é nula.

Considere agora três sentenças, no estilo de prova, sobre os desvios:

- **I.** A soma dos quadrados dos desvios é mínima quando eles são calculados em relação à média. **Verdadeira**: no exemplo, 160.000 + 40.000 + 0 + 40.000 + 160.000 = 400.000, que é o menor valor possível.
- **II.** A soma dos módulos dos desvios é mínima quando são calculados em relação à mediana. **Verdadeira**, e como a mediana coincide com a média nesse exemplo, o valor, 1.200, é o mesmo nos dois casos.
- **III.** A soma dos módulos dos desvios em relação à mediana é nula. **Falsa**: os módulos são positivos ou nulos, e a soma deles só é zero se todos os valores forem iguais. O que se anula, em relação à média, é a soma dos desvios com sinal.

Ao encontrarmos uma sentença como a III, vale checar se ela fala de desvios com sinal ou de módulos, porque o resultado depende disso.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Soma nula:** perguntar qual é a soma dos desvios em relação à média e esperar a resposta zero.
- **Valor faltante:** usar a soma nula para achar um dado desconhecido quando a média é conhecida.
- **Média versus mediana:** perguntar qual referência torna mínima a soma dos quadrados (média) ou dos módulos (mediana).
- **Operações:** o efeito de somar ou multiplicar uma constante sobre a média e os desvios.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Desvio | d_i = x_i − referência | Tem sinal; o módulo não |
| Soma dos desvios | Σ (x_i − x̄) = 0 | Só vale para a média |
| Dados agrupados | Σ f_i (x_i − x̄) = 0 | Os pesos são as frequências |
| Soma dos quadrados | Mínima em torno da média | Base da variância |
| Soma dos módulos | Mínima em torno da mediana | Base do desvio médio absoluto |
| Somar c | Desvios inalterados | A média desloca |
| Multiplicar por c | Desvios multiplicados por c | A média também |

### Para fixar

- O desvio é a diferença entre um valor e a referência, normalmente a média.
- A soma dos desvios em relação à média aritmética é sempre zero.
- Em dados agrupados, a soma ponderada dos desvios pelas frequências também é zero.
- A soma dos quadrados dos desvios é mínima em relação à média.
- A soma dos módulos dos desvios é mínima em relação à mediana.
- Somar uma constante aos dados não altera os desvios.
- Multiplicar os dados por c multiplica os desvios por c.
- Desvios com módulo ou quadrado dão origem ao desvio médio e à variância.
