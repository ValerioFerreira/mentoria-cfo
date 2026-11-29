---
id: "matematica/sequencias-numericas"
titulo: "Sequências numéricas"
objetivo: "Interpretar sequências dadas por termo geral ou por recorrência, calcular termos e identificar padrões."
materias: ["matematica"]
base: [{"aula": "matematica/a14", "paginas": "3-9"}]
edital: ["geral:1.9", "pcpe:8"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 13 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos."
---
Uma sequência é uma lista ordenada de números em que a posição importa. A escala de plantão de uma equipe, o saldo de um fundo a cada mês e o número de peças em figuras que crescem são exemplos.

As provas pedem um termo distante a partir de uma regra, o valor de um termo pela recorrência ou o reconhecimento do padrão de uma lista.

> [!objetivos]
> - Usar a notação aₙ e distinguir o índice do valor do termo.
> - Calcular termos por uma fórmula do termo geral ou por recorrência.
> - Reconhecer padrões, inclusive alternados e intercalados, e a sequência de Fibonacci.

## Notação e termo geral

Numa **sequência numérica**, cada posição recebe um número, o **termo**. Escreve-se (a₁, a₂, a₃, …), com reticências quando a lista é infinita. O símbolo **aₙ** é o termo da posição n, em que n é um natural a partir de 1. O número pequeno é o **índice** e indica a ordem, não o valor. Em (4, 9, 14, 19), temos a₁ = 4 e a₃ = 14.

A sequência pode ser **finita**, como os dias de um mês, ou **infinita**, como os números pares. Duas sequências com os mesmos números em ordens diferentes são diferentes.

A **lei de formação**, ou **termo geral**, calcula aₙ a partir de n. Com aₙ = 4n − 1, os primeiros termos são 3, 7, 11 e 15. O termo de ordem 50 é 4 · 50 − 1 = 199.

A tabela abaixo compara algumas leis conhecidas.

| Lei | Primeiros termos | Nome comum |
| --- | --- | --- |
| aₙ = 2n | 2, 4, 6, 8 | Pares positivos |
| aₙ = 2n − 1 | 1, 3, 5, 7 | Ímpares |
| aₙ = n² | 1, 4, 9, 16 | Quadrados perfeitos |
| aₙ = (−1)ⁿ | −1, 1, −1, 1 | Alternada |
| aₙ = n(n + 1)/2 | 1, 3, 6, 10 | Números triangulares |

> [!resolvido] Usando o termo geral
> A sequência tem aₙ = 3n² − 2. Qual é o quinto termo, e 145 é um termo dela?
> Para n = 5: a₅ = 3 · 25 − 2 = 73.
> Para 145: 3n² − 2 = 145, logo n² = 49 e n = 7.
> Como 7 é natural, 145 é o sétimo termo.
> Resposta: a₅ = 73, e 145 = a₇.

> [!pegadinha] Índice tem de ser natural
> Para saber se um número pertence à sequência, resolva a equação e verifique se n é um natural positivo. Se aₙ = 5n + 1 e o número for 33, vem n = 6,4: não é termo.

Algumas afirmações sobre leis de formação se verificam por paridade. Em aₙ = n² + n + 1, o produto n(n + 1) é sempre par, por envolver dois consecutivos. Logo, aₙ é sempre ímpar.

## Recorrência

Uma sequência é definida por **recorrência** quando cada termo, a partir de um ponto, depende dos anteriores. São necessários os **termos iniciais** e a **regra**. Por exemplo:

    a₁ = 7  e  aₙ = 2 · aₙ₋₁ − 3, para n ≥ 2

Calculando em ordem: a₂ = 2 · 7 − 3 = 11, a₃ = 19, a₄ = 35 e a₅ = 67.

Para chegar a um termo distante é preciso calcular os anteriores, a menos que exista uma fórmula direta. Quando a recorrência soma um valor fixo, como aₙ = aₙ₋₁ + 6, a fórmula direta é imediata: aₙ = a₁ + 6(n − 1). Quando multiplica por um fator fixo, como aₙ = 3aₙ₋₁, temos aₙ = a₁ · 3ⁿ⁻¹.

> [!resolvido] Recorrência com dois passos
> Dados a₁ = 2, a₂ = 5 e aₙ = aₙ₋₁ + aₙ₋₂ + 1 para n ≥ 3, calcule a₆.
> a₃ = 5 + 2 + 1 = 8.
> a₄ = 8 + 5 + 1 = 14.
> a₅ = 14 + 8 + 1 = 23.
> a₆ = 23 + 14 + 1 = 38.
> Resposta: a₆ = 38.

Não pule termos na recorrência. Escreva cada índice ao lado do valor, para não responder com o termo vizinho do que foi pedido.

## Sequência de Fibonacci

Na **sequência de Fibonacci**, os dois primeiros termos são 1 e 1, e cada um dos seguintes é a soma dos dois anteriores:

    F₁ = 1, F₂ = 1  e  Fₙ = Fₙ₋₁ + Fₙ₋₂

A tabela lista os dez primeiros termos.

| n | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Fₙ | 1 | 1 | 2 | 3 | 5 |
| n + 5 | 6 | 7 | 8 | 9 | 10 |
| Fₙ₊₅ | 8 | 13 | 21 | 34 | 55 |

Algumas listas começam em 0, como 0, 1, 1, 2, 3, 5. É a mesma sequência com um termo a mais no início, o que muda a **posição** de cada número. Existe uma fórmula explícita, conhecida como fórmula de Binet, que usa a raiz de 5, mas nas provas é mais seguro somar os termos anteriores.

> [!pegadinha] O primeiro termo muda a posição
> Se a lista começa em 0, o número 34 é o décimo termo. Se começa em 1 e 1, é o nono. Leia o enunciado antes de contar.

Uma propriedade que sai da própria regra: a diferença entre dois termos consecutivos é o termo anterior a eles, pois Fₙ₊₁ − Fₙ = Fₙ₋₁.

## Reconhecendo padrões

Quando a lei não é dada, siga um roteiro:

1. calcule as **diferenças** entre termos vizinhos;
2. se não forem constantes, calcule as **razões**;
3. verifique quadrados, cubos e números conhecidos;
4. teste **duas sequências intercaladas**, nas posições ímpares e pares;
5. confira a regra em todos os termos dados.

O esquema resume as opções.

```mermaid Roteiro para descobrir o padrão de uma sequência
flowchart TD
  A["Compare termos vizinhos"] --> B{"Diferença constante?"}
  B -- "Sim" --> C["Soma de valor fixo"]
  B -- "Não" --> D{"Razão constante?"}
  D -- "Sim" --> E["Produto por valor fixo"]
  D -- "Não" --> F["Teste potências e intercalações"]
```

> [!resolvido] Sequências intercaladas
> Qual é o próximo termo de (3, 20, 6, 18, 12, 16)?
> Posições ímpares: 3, 6, 12, com o dobro a cada passo.
> Posições pares: 20, 18, 16, diminuindo 2.
> O sétimo termo está em posição ímpar.
> Resposta: 24.

Sequências periódicas se repetem em ciclos. Em (A, B, C, D, A, B, C, D, …), o período é 4. Para achar o termo 62, calcule o resto de 62 por 4, que é 2: o termo é o mesmo da posição 2, B. Quando o resto é zero, o termo é o último do ciclo. Com o mesmo método se descobre o dia da semana depois de um número de dias.

## Progressões aritméticas e geométricas

Duas famílias de sequências recorrentes são tão frequentes que têm nome próprio. Na **progressão aritmética (PA)**, cada termo é o anterior somado a um número fixo, a razão r. A lista (5, 9, 13, 17) tem r = 4. Na **progressão geométrica (PG)**, cada termo é o anterior multiplicado por um número fixo, a razão q. A lista (3, 6, 12, 24) tem q = 2.

Reconhecer a família é o primeiro passo para usar fórmulas diretas de termo geral e de soma. Se as diferenças entre vizinhos são iguais, trata-se de PA; se os quocientes são iguais, trata-se de PG. Uma lista constante, como (7, 7, 7), é ao mesmo tempo PA de razão 0 e PG de razão 1.

Nem toda sequência é PA ou PG. Os quadrados (1, 4, 9, 16) têm diferenças 3, 5 e 7 e quocientes diferentes, e por isso seguem outra regra. Antes de aplicar uma fórmula de progressão, confira pelo menos três termos consecutivos. Na forma recorrente, a PA se escreve aₙ = aₙ₋₁ + r, e a PG, aₙ = q · aₙ₋₁.

Às vezes a questão pede para garantir que um termo genérico tem certa propriedade. Em aₙ = 6n + 3, todo termo é múltiplo de 3 e ímpar, porque 6n + 3 = 3(2n + 1). Essa fatoração prova a afirmação para qualquer n, sem listar termos.

## Mapa da seção

| Forma de definir | Como calcular um termo |
| --- | --- |
| Termo geral | Substituir n na lei |
| Recorrência | Partir dos iniciais e avançar |
| Fibonacci | Somar os dois anteriores |
| Periódica | Usar o resto da divisão pelo período |
| Padrão oculto | Diferenças, razões e intercalações |

### Para fixar

- aₙ é o termo da posição n, e o índice indica a ordem.
- Um número pertence à sequência se a equação aₙ = número tiver solução natural.
- Recorrência exige termos iniciais e regra.
- Em Fibonacci, cada termo, a partir do terceiro, é a soma dos dois anteriores.
- Começar a lista em 0 altera as posições dos termos.
- Em ciclos, o resto da divisão pelo período localiza o termo.
