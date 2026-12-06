---
id: "estatistica/desvio-padrao"
titulo: "Desvio padrão"
objetivo: "Interpretar o desvio padrão junto com a média, inclusive pela regra empírica."
materias: ["estatistica"]
base: [{"aula": "estatistica/a04", "paginas": "50-61"}]
edital: ["geral:4.3", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-37"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a04/s05: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. Raízes quadradas aproximadas com duas casas decimais; a regra empírica de 68%, 95% e 99,7% vale para distribuições aproximadamente normais."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a04/s05", "partes": "todas"}]
blocos: [{"titulo": "Definição", "trecho": "estatistica/a04/s05"}, {"titulo": "Dados não agrupados", "trecho": "estatistica/a04/s05"}, {"titulo": "Dados agrupados sem classes", "trecho": "estatistica/a04/s05"}, {"titulo": "Dados agrupados em classes", "trecho": "estatistica/a04/s05"}, {"titulo": "Propriedades do desvio padrão", "trecho": "estatistica/a04/s05"}, {"titulo": "Interpretando o desvio padrão", "trecho": "estatistica/a04/s05"}, {"titulo": "Dois exemplos de aplicação", "trecho": "estatistica/a04/s05"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a04/s05"}]
---
A variância tem um incômodo: sua unidade é o quadrado da unidade dos dados. Se os dados estão em minutos, a variância está em minutos ao quadrado, o que é difícil de interpretar. A solução é extrair a raiz quadrada, e o resultado é o **desvio padrão**, medido na mesma unidade dos dados. É a medida de dispersão mais usada na prática e em provas. Esta seção mostra como calculá-lo para dados soltos, em tabelas e em classes, qual é a regra para somar e multiplicar constantes e como interpretá-lo.

> [!objetivos]
> - Calcular o desvio padrão populacional e o amostral a partir da variância.
> - Obter o desvio padrão em dados agrupados com e sem classes.
> - Aplicar as propriedades do desvio padrão diante de constantes.
> - Interpretar o desvio padrão junto com a média, inclusive pela regra empírica.

## Definição

O **desvio padrão** é a raiz quadrada positiva da variância:

    σ = √σ²   (populacional)        s = √S²   (amostral)

Ele indica o afastamento típico dos dados em relação à média, e é sempre maior ou igual a zero. Se os dados são todos iguais, o desvio padrão é zero.

| Conjunto | Variância | Desvio padrão |
| --- | --- | --- |
| Oito tempos de atendimento, como população | 99,25 | 9,96 minutos |
| Os mesmos oito tempos, como amostra | 113,43 | 10,65 minutos |
| Consumo de cinco viaturas (10, 12, 14, 16 e 18), população | 8 | 2,83 litros |
| Os mesmos cinco consumos, como amostra | 10 | 3,16 litros |

O desvio padrão amostral é um pouco maior do que o populacional, porque o divisor da variância é n − 1 em vez de n. Com n grande, a diferença some.

> [!pegadinha]
> Calcular a raiz quadrada de uma variância já escolhida errada. Se o enunciado pede o desvio padrão amostral, a variância precisa ter sido dividida por n − 1 antes da raiz. Outro erro é esquecer a raiz e informar a variância como se fosse o desvio padrão, que tem unidade diferente.

## Dados não agrupados

Para os oito tempos, a soma dos quadrados dos desvios em relação à média 22 é 794. Se for população, σ = √(794/8) = √99,25 ≈ **9,96 minutos**. Se for amostra, s = √(794/7) = √113,43 ≈ **10,65 minutos**.

> [!resolvido] Desvio padrão por dados soltos
> **Enunciado.** O consumo de combustível de cinco viaturas foi 10, 12, 14, 16 e 18 litros. Calcule o desvio padrão populacional.
>
> **Raciocínio.** Calcula-se a variância e depois se extrai a raiz quadrada.
>
> **Conta.** A média é 14 e a soma dos quadrados dos desvios é 16 + 4 + 0 + 4 + 16 = 40. A variância é 40/5 = 8, e o desvio padrão é √8 ≈ 2,83.
>
> **Resposta.** O desvio padrão populacional é de aproximadamente 2,83 litros.

## Dados agrupados sem classes

Com a tabela x = 1, 2, 3, 4, 5 e frequências 2, 4, 8, 4, 2 (N = 20, média 3), a soma de f · (x − 3)² é 24. A variância populacional é 24/20 = 1,2, e o desvio padrão é √1,2 ≈ **1,10**. Na versão amostral, a variância é 24/19 ≈ 1,263, e o desvio padrão é de cerca de **1,12**.

## Dados agrupados em classes

Para as classes 0 ⊢ 10 a 40 ⊢ 50, com frequências 5, 10, 20, 10 e 5 e pontos médios 5, 15, 25, 35 e 45, a média é 25 e a soma de f · (PM − 25)² é 6.000. A variância populacional é 6.000/50 = 120, e o desvio padrão é √120 ≈ **10,95**. A versão amostral usa 6.000/49 ≈ 122,45, e o desvio padrão é de cerca de **11,07**.

```grafico Distribuição com média 25 e desvio padrão 10,95
{"tipo": "histograma", "titulo": "Média 25 e desvio padrão 10,95", "eixoX": "valor", "eixoY": "frequência",
 "classes": [[0, 10], [10, 20], [20, 30], [30, 40], [40, 50]], "frequencias": [5, 10, 20, 10, 5]}
```

## Propriedades do desvio padrão

| Operação sobre todos os valores | Efeito no desvio padrão |
| --- | --- |
| Somar ou subtrair uma constante c | Não muda |
| Multiplicar ou dividir por c | É multiplicado ou dividido pelo módulo de c |
| Todos os valores iguais | O desvio padrão é zero |

Como o desvio padrão é a raiz da variância, e a variância é multiplicada por c², o desvio padrão é multiplicado pela raiz de c², isto é, pelo módulo de c. Com os oito tempos, o desvio padrão populacional é 9,96. Somar 5 a todos mantém 9,96. Triplicar todos leva a variância a 893,25 e o desvio padrão a √893,25 ≈ 29,89, que é 3 · 9,96. Multiplicar por −2 daria um desvio padrão de 2 · 9,96, porque o módulo de −2 é 2.

> [!resolvido] Efeito de transformar os dados
> **Enunciado.** Uma série tem média 40 e variância 36. Cada valor é multiplicado por 2 e depois somado a 10. Qual é a nova variância e qual é o novo desvio padrão?
>
> **Raciocínio.** A soma não altera a dispersão, e a multiplicação por 2 multiplica o desvio padrão por 2 e a variância por 4.
>
> **Conta.** O desvio padrão original é √36 = 6. O novo desvio padrão é 2 · 6 = 12. A nova variância é 4 · 36 = 144, que é 12². A nova média seria 2 · 40 + 10 = 90.
>
> **Resposta.** Nova variância de 144, novo desvio padrão de 12 e nova média de 90.

## Interpretando o desvio padrão

O desvio padrão só faz sentido quando comparado com a média ou com a escala dos dados. Um desvio padrão de 10 minutos é grande para tempos de 20 minutos e pequeno para tempos de 5 horas. Para distribuições aproximadamente normais, vale a **regra empírica**: cerca de 68% dos valores estão a no máximo um desvio padrão da média, cerca de 95% a no máximo dois, e cerca de 99,7% a no máximo três. Com média 25 e desvio padrão 10,95, o intervalo de um desvio padrão vai de cerca de 14 a 36.

```mermaid Como obter o desvio padrão
flowchart LR
  A["Dados"] --> B["Média"]
  B --> C["Desvios ao quadrado"]
  C --> D["Divisor N ou n-1"]
  D --> E["Variância"]
  E --> F["Raiz quadrada"]
  F --> G["Desvio padrão"]
```

> [!bizu]
> Sempre que o enunciado perguntar qual medida tem a mesma unidade dos dados, a resposta é o **desvio padrão** (ou o desvio médio ou a amplitude), e nunca a variância. E sempre que a questão perguntar qual medida é multiplicada por c², é a variância.

## Dois exemplos de aplicação

**Passageiros no aeroporto.** O movimento de cinco dias em um aeroporto, em milhares de passageiros, foi 367, 412, 395, 380 e 406. A soma é 1.960, e a média é 392. Os desvios são −25, +20, +3, −12 e +14 (a soma deles é nula, como esperado), e a soma dos quadrados é 625 + 400 + 9 + 144 + 196 = 1.374. A variância populacional é 1.374/5 = 274,8, e o desvio padrão populacional é √274,8 ≈ 16,58 mil passageiros. Na versão amostral, 1.374/4 = 343,5 e o desvio padrão é √343,5 ≈ 18,53 mil. Em outras palavras, o fluxo diário oscila em torno de 17 mil passageiros da média de 392 mil, em desvios típicos.

**Estaturas em classes.** Nas estaturas de 40 alunos (pontos médios 154, 158, 162, 166, 170 e 174 e frequências 1, 1, 15, 9, 8 e 6), a variância populacional é 24, e o desvio padrão é √24 ≈ 4,90 cm. A média é 166 cm, mas as frequências não formam um sino (concentram-se em 162 cm e caem de forma desigual), então a regra empírica não se aplica: entre 161 e 171 cm estão as classes de 162, 166 e 170 cm, com 32 dos 40 alunos (80%), e não cerca de 68%. A amostral tem variância de 960/39 ≈ 24,62 e desvio padrão de cerca de 4,96 cm.

Em todos esses exemplos, os desvios são nulos apenas quando o valor coincide com a média, e o desvio padrão só é zero quando todos os valores são iguais.

Um terceiro contexto é o da pesquisa de filhos: se uma instituição policial registrou o número de filhos de seus servidores (0 filho para 6, 1 para 8, 2 para 12, 3 para 8 e 4 para 6, com média 2), a variância populacional de 1,6 dá desvio padrão de √1,6 ≈ 1,26 filho. Os símbolos σ e s não mudam de significado, mas as fórmulas de cada um usam divisores diferentes, e é essa sequência de passos (média, desvios, quadrados, divisão e raiz) que o enunciado cobra quando as alternativas trazem valores próximos, como 1,26 e 1,28. Mesmo com estaturas de 172 ou 176 cm, em vez de outras, a ordem dos passos seria a mesma.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Raiz da variância:** dar a variância e pedir o desvio padrão, ou o inverso.
- **Transformação linear:** dar média e desvio padrão e pedir os novos valores depois de y = a·x + b.
- **Comparação:** dois conjuntos de mesma média e desvios padrão diferentes, com a pergunta sobre qual é mais homogêneo.
- **Amostra versus população:** diferença entre os divisores e seu efeito sobre o valor.
- **Conceito:** o desvio padrão é sempre não negativo e mede a dispersão na unidade dos dados.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Definição | Raiz quadrada da variância | Sempre não negativo |
| Populacional e amostral | Divisores N e n − 1 | O amostral é um pouco maior |
| Agrupados | Pesos pelas frequências; pontos médios em classes | Raiz só no final |
| Somar c | Não altera | A média desloca |
| Multiplicar por c | Multiplica pelo módulo de c | Variância: c² |
| Regra empírica | 68%, 95% e 99,7% | Só para distribuições aproximadamente normais |

### Para fixar

- O desvio padrão é a raiz quadrada positiva da variância.
- Ele é medido na mesma unidade dos dados.
- O desvio padrão amostral usa a variância com divisor n − 1.
- Em dados agrupados, calcula-se a variância com as frequências e extrai-se a raiz no final.
- Somar uma constante aos dados não altera o desvio padrão.
- Multiplicar os dados por c multiplica o desvio padrão pelo módulo de c.
- Na transformação y = a·x + b, o desvio padrão passa a valer o módulo de a vezes o original.
- Nos dados aproximadamente normais, 68%, 95% e 99,7% ficam a 1, 2 e 3 desvios padrão da média.
