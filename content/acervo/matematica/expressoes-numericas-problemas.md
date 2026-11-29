---
id: "matematica/expressoes-numericas-problemas"
titulo: "Expressões numéricas e situações-problema"
objetivo: "Resolver expressões numéricas na ordem correta e transformar situações-problema aritméticas e geométricas em cálculos."
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "34-43"}]
edital: ["geral:1.1", "pcpe:15"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 1.1 Real Numbers: Algebra Essentials (ordem das operações) — https://openstax.org/books/college-algebra-2e/pages/1-1-real-numbers-algebra-essentials — consultado em 2026-11-25"]
notas: "Reescrita: o texto migrado era um resumo e reproduzia um exemplo do material-base (votação com 236 pessoas). A regra de maioria simples foi apresentada com ressalva de que depende do regimento. Expressões algébricas ficam em outra seção. Aviso de cobertura: os termos que faltam vêm dos exemplos do material-base e da parte algébrica das mesmas páginas, tratada na seção de expressões algébricas."
costura: "feita"
origem: [{"trecho": "matematica/a01/s04", "partes": ["Modelagem Aritmética de Situações-Problema", "Expressões Numéricas e Hierarquia Operatória"]}]
blocos: [{"titulo": "Modelagem Aritmética de Situações-Problema", "trecho": "matematica/a01/s04"}, {"titulo": "Expressões Numéricas e Hierarquia Operatória", "trecho": "matematica/a01/s04"}]
---
Uma expressão numérica reúne várias operações em uma só linha, e o resultado depende da ordem em que elas são feitas. Uma situação-problema é o caminho inverso: um texto que precisa ser transformado em contas. As duas habilidades se completam e aparecem em questões de cálculo e de raciocínio.

Nesta seção você aprende a ordem das operações, o papel dos parênteses, colchetes e chaves e um roteiro para traduzir enunciados em expressões. Também treina problemas aritméticos e geométricos.

> [!objetivos]
> - Resolver expressões numéricas respeitando agrupamentos e a ordem das operações.
> - Tratar corretamente sinais, potências de bases negativas e frações.
> - Traduzir enunciados em expressões ou equações simples.
> - Resolver problemas com custo fixo e variável, quóruns, restos e medidas.

## Modelagem Aritmética de Situações-Problema

Modelar é trocar palavras por operações. Um roteiro de cinco passos evita os erros mais comuns.

1. Leia o enunciado inteiro e sublinhe o que se pergunta.
2. Anote os dados e confira se estão na mesma unidade.
3. Escolha o nome de cada quantidade desconhecida.
4. Monte a expressão, na ordem em que os fatos acontecem.
5. Calcule e confira se a resposta faz sentido.

A tabela a seguir mostra traduções frequentes.

| Expressão no texto | Operação |
| --- | --- |
| o total, juntos, ao todo | adição |
| restam, a mais que, a diferença | subtração |
| o dobro, cada um, de cada | multiplicação |
| repartir em partes iguais, quantos cabem | divisão |
| a metade, a terça parte | divisão por 2 ou por 3 |
| o quadrado, a área de um quadrado | potência de expoente 2 |

```mermaid Roteiro para resolver uma situação-problema
flowchart LR
  A["Ler e achar a pergunta"] --> B["Organizar os dados"]
  B --> C["Montar a expressão"]
  C --> D["Calcular na ordem certa"]
  D --> E["Conferir a resposta"]
```

### Custos com parte fixa e parte variável

Muitos problemas têm um valor fixo somado a um valor por unidade. Se um curso cobra R$ 480 de inscrição da turma mais R$ 35 por participante, o custo de p participantes é C = 480 + 35p. Para 28 alunos, C = 480 + 980 = 1.460 reais.

O caminho inverso também aparece. Com R$ 2.000 disponíveis, 480 + 35p ≤ 2.000, ou seja, 35p ≤ 1.520 e p ≤ 43,4. Como pessoas são inteiras, cabem no máximo 43.

### Maioria simples e maioria absoluta

Em votações, a **maioria absoluta** exige **mais da metade** do total de membros. Já a maioria simples costuma ser mais da metade dos votos válidos dos presentes (as regras variam conforme o departamento). Se um colegiado tem 21 membros, a metade é 10,5 e a maioria absoluta é 11 votos. Se tem 40 membros, a metade é 20 e são necessários 21.

Cuidado: a maioria absoluta **não** é "metade mais um" em todos os casos. Com número ímpar de membros, essa conta dá um valor quebrado. A regra segura é o primeiro inteiro **maior** que a metade. Numa eleição de associação em que 175 votantes compareceram, o candidato precisa de no mínimo 88 votos para a maioria absoluta dos presentes.

### Problemas geométricos

Perímetro é a soma dos lados; área mede a superfície. Um pátio retangular de 25 m por 18 m tem perímetro 2 · (25 + 18) = 86 m e área 25 · 18 = 450 m². Para cercá-lo com mourões a cada 2 metros, são 86 ÷ 2 = 43 mourões, porque o contorno é fechado.

Em um trecho **aberto**, como um corredor reto, o número de postes é o de intervalos **mais um**. Um trecho de 40 m com postes a cada 5 m tem 8 intervalos e 9 postes. Num contorno fechado, os dois números coincidem.

### Problemas com quantidades que se compensam

Quando há duas categorias e se conhece o total de itens e o total de um atributo, suponha que todos são de um tipo e ajuste. Num pátio há 14 veículos entre motos (2 rodas) e viaturas (4 rodas), com 42 rodas. Se todos fossem motos, haveria 28 rodas. Sobram 14, e cada viatura acrescenta 2: são 7 viaturas e 7 motos.

### Da expressão numérica à algébrica

Quando um valor ainda não é conhecido, usamos uma letra. Uma **expressão algébrica** combina números e letras, e a letra é a parte **literal**. Na festa de formatura de uma turma, com R$ 900 de aluguel do salão e R$ 42 por convidado, o gasto com n convidados é 900 + 42n. Para n = 60, o **valor numérico** é 900 + 2.520 = 3.420 reais.

Só se somam termos **semelhantes**, isto é, com a mesma parte literal: 4n + 9n = 13n, mas 4n + 9 não se reduz. Esse mesmo raciocínio resolve custos do tipo 5a + 2a − a = 6a.

Outro exemplo: um servidor recebe R$ 3.200, paga aluguel de R$ 950 e três contas de R$ 210, e guarda metade do que sobra. A expressão é (3.200 − 950 − 3 · 210) ÷ 2 = (3.200 − 950 − 630) ÷ 2 = 810 reais.

## Expressões Numéricas e Hierarquia Operatória

### Sinais de agrupamento

Resolva de dentro para fora: primeiro os **parênteses** ( ), depois os **colchetes** [ ] e por último as **chaves** { }. Em expressões com um só tipo de sinal repetido, comece pelo mais interno.

### Ordem das operações

Dentro de cada nível, siga esta ordem.

1. **Potências e raízes**.
2. **Multiplicações e divisões**, da esquerda para a direita.
3. **Adições e subtrações**, da esquerda para a direita.

Multiplicação não vem antes de divisão: as duas têm a mesma prioridade e valem na ordem em que aparecem. Em 48 ÷ 8 · 2, calcule 48 ÷ 8 = 6 e depois 6 · 2 = 12. Fazer 8 · 2 primeiro daria 3, que está errado.

A barra de fração funciona como parênteses: em (18 + 6)/(11 − 5), calcule numerador e denominador separadamente, obtendo 24/6 = 4.

> [!resolvido]
> **Enunciado**: calcule 100 − {4 + [3 · (7 − 2) + 6²] ÷ 3}.
>
> 1. Parênteses: 7 − 2 = 5.
> 2. Colchetes: 3 · 5 + 36 = 15 + 36 = 51.
> 3. Divisão: 51 ÷ 3 = 17. Chaves: 4 + 17 = 21.
> 4. Final: 100 − 21 = 79.
>
> **Resposta**: 79.

### Sinais antes de parênteses

Um sinal negativo diante do parêntese troca o sinal de todos os termos: −(6 − 11) = −6 + 11 = 5. Um número que multiplica o parêntese multiplica todos os termos: 3 · (4 + 7) = 12 + 21 = 33.

> [!pegadinha]
> (−3)² = 9, mas −3² = −9. Sem parênteses, o expoente atinge só o 3. Do mesmo modo, (−2)³ = −8 e −2⁴ = −16.

### Expressões com frações e decimais

Converta tudo para a mesma forma antes de operar. Para 0,5 + 3/4 · 2/3, calcule o produto primeiro: 3/4 · 2/3 = 1/2. Somando 0,5 + 0,5, o resultado é 1. Dividir por uma fração equivale a multiplicar pelo inverso: 6 ÷ 3/5 = 6 · 5/3 = 10.

> [!resolvido]
> **Enunciado**: calcule (2/3 + 1/6) ÷ (1 − 3/8).
>
> 1. Numerador: 4/6 + 1/6 = 5/6.
> 2. Denominador: 8/8 − 3/8 = 5/8.
> 3. Divisão: 5/6 · 8/5 = 8/6 = 4/3.
>
> **Resposta**: 4/3.

## Problemas de várias etapas

Em problemas longos, calcule etapa por etapa e dê nome a cada resultado. Em problemas "de trás para a frente", comece pelo fim e desfaça as operações com a operação inversa.

> [!resolvido]
> **Enunciado**: pensei em um número, somei 7, multipliquei por 4 e subtraí 10. Obtive 62. Qual era o número?
>
> 1. Desfaça a subtração: 62 + 10 = 72.
> 2. Desfaça a multiplicação: 72 ÷ 4 = 18.
> 3. Desfaça a soma: 18 − 7 = 11.
>
> **Resposta**: 11.

Antes de marcar, estime a ordem de grandeza. Se 29 caixas de 48 itens são contadas, o total é próximo de 30 · 50 = 1.500; o valor exato é 1.392. Uma alternativa como 13.920 é claramente absurda.

## Mapa da seção

A tabela resume a ordem de resolução e os cuidados.

| Ordem | Etapa | Cuidado |
| --- | --- | --- |
| 1 | parênteses, colchetes, chaves | de dentro para fora |
| 2 | potências e raízes | −3² é diferente de (−3)² |
| 3 | multiplicação e divisão | da esquerda para a direita |
| 4 | adição e subtração | sinal antes de parênteses |
| 5 | problema escrito | unidade igual e resposta conferida |

### Para fixar

- Resolva parênteses, colchetes e chaves nessa ordem, do mais interno para fora.
- Potências e raízes vêm antes de multiplicação e divisão, e estas antes de soma e subtração.
- Multiplicação e divisão têm a mesma prioridade, na ordem em que aparecem.
- A barra de fração agrupa numerador e denominador.
- Maioria absoluta é o primeiro inteiro maior que a metade do total de membros.
- Em trecho aberto, postes são intervalos mais um; em contorno fechado, são iguais.
- Em problemas de trás para a frente, aplique as operações inversas na ordem contrária.
