---
id: "matematica/funcao-exponencial"
titulo: "Função exponencial"
objetivo: "Analisar o gráfico e as transformações da função exponencial e resolver equações, inequações e problemas de crescimento e decaimento."
materias: ["matematica"]
base: [{"aula": "matematica/a12", "paginas": "5-23"}, {"complemento": "mat-complementos-edital.md", "parte": "7. Equações e inequações exponenciais (itens 4.6 e 4.8)"}]
edital: ["geral:4.6"]
prerequisitos: ["matematica/potenciacao-radiciacao"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 6 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-key-concepts — consultado em 2026-11-25", "Complemento autoral MentorIA, partes 5 a 7 — content/complements/mat-complementos-edital.md — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. O trecho matematica/c02/s01 é compartilhado com a seção de polinômios e traz muitas questões de MMC fora do assunto. Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
Na função exponencial, a variável está no expoente. Ela descreve quantidades que se multiplicam por um mesmo fator a cada intervalo, como uma população de bactérias que dobra, um capital a juros compostos ou uma substância que perde metade da massa em prazos iguais.

As provas cobram a condição sobre a base, o gráfico, as transformações e a solução de equações e inequações. Relembre as regras de potências: aᵐ · aⁿ = aᵐ⁺ⁿ, (aᵐ)ⁿ = aᵐⁿ, a⁰ = 1 e a⁻ⁿ = 1/aⁿ.

> [!objetivos]
> - Definir a função exponencial e justificar as restrições sobre a base.
> - Reconhecer o gráfico para bases maiores e menores que 1 e suas propriedades.
> - Aplicar translações, reflexões e módulo ao gráfico.
> - Resolver equações e inequações exponenciais.
> - Modelar crescimento e decaimento.

## Definição

Chama-se **função exponencial** de base a a função f: ℝ → ℝ₊* dada por

    f(x) = aˣ,   com a > 0 e a ≠ 1

O símbolo ℝ₊* indica os reais positivos. A base precisa obedecer às duas condições:

- **a = 1:** teríamos f(x) = 1 para todo x, uma função constante;
- **a = 0:** para x positivo daria 0, e para x negativo haveria divisão por zero;
- **a < 0:** expoentes como 1/2 produziriam raízes de números negativos, fora dos reais.

Com a = −4, por exemplo, f(1/2) seria √(−4), que não existe em ℝ.

Não confunda a posição da variável. Em f(x) = x³, ela está na base, e a função é polinomial. Em f(x) = 3ˣ, ela está no expoente, e a função é exponencial. As duas crescem de modos bem diferentes.

## Gráfico e propriedades

O comportamento depende da base. Se **a > 1**, a função é **crescente**. Se **0 < a < 1**, é **decrescente**. A figura compara os dois casos.

```grafico Bases maior e menor que 1
{"tipo": "funcao", "titulo": "2ˣ e (1/2)ˣ", "eixoX": "x", "eixoY": "y", "dominio": [-3, 3], "funcoes": [{"expr": "2**x", "rotulo": "a = 2"}, {"expr": "0.5**x", "rotulo": "a = 1/2"}], "pontos": [{"x": 0, "y": 1, "rotulo": "(0, 1)"}, {"x": 1, "y": 2, "rotulo": "(1, 2)"}, {"x": -1, "y": 2, "rotulo": "(−1, 2)"}]}
```

As duas curvas da figura são simétricas em relação ao eixo y, pois (1/2)ˣ = 2⁻ˣ. As propriedades comuns e as particulares estão reunidas na tabela.

| Propriedade | a > 1 | 0 < a < 1 |
| --- | --- | --- |
| Domínio | ℝ | ℝ |
| Imagem | y > 0 | y > 0 |
| Ponto fixo | (0, 1) | (0, 1) |
| Monotonicidade | Crescente | Decrescente |
| x muito negativo | y se aproxima de 0 | y cresce sem limite |

A reta y = 0 é uma **assíntota horizontal**: a curva se aproxima dela, mas não a toca. Por isso aˣ **nunca é zero nem negativo**. A função é injetora, e de ℝ em ℝ₊* é bijetora. O gráfico passa ainda por (1, a), o que permite reconhecer a base.

Em outras palavras, o ponto (0, 1) é comum a todas as bases, e a ordenada em x = 1 revela qual é a base.

### O que acontece nas extremidades

Dizemos que a função **tende** a um valor quando se aproxima dele sem precisar alcançá-lo. Para a > 1, quando x vai a menos infinito, aˣ tende a zero, e quando x vai a mais infinito, aˣ cresce sem limite. Para 0 < a < 1, acontece o contrário. Veja os valores de 2ˣ: em x = −10, vale 1/1024, quase zero; em x = 10, vale 1024. A função é **estritamente** crescente, pois valores maiores de x sempre dão resultados maiores.

Para construir o gráfico básico, bastam três pontos, (−1, 1/a), (0, 1) e (1, a), unidos por uma curva suave que se aproxima do eixo x de um dos lados. Quanto maior a base acima de 1, mais acentuada é a subida: em x = 3, a curva de 3ˣ vale 27, e a de 2ˣ vale 8.

> [!resolvido] Descobrindo a lei pelo gráfico
> Uma função f(x) = k · aˣ passa por (0, 5) e (2, 45). Determine k e a.
> De f(0) = 5 vem k · 1 = 5, logo k = 5.
> De f(2) = 45 vem 5a² = 45, então a² = 9 e a = 3, pois a > 0.
> Resposta: f(x) = 5 · 3ˣ.

## Transformações do gráfico

A partir de y = aˣ, outras curvas são obtidas sem calcular muitos pontos.

| Nova função | Efeito no gráfico |
| --- | --- |
| aˣ + k | Sobe k unidades; desce se k < 0. A assíntota vira y = k |
| aˣ⁻ʰ | Desloca h unidades para a direita; para a esquerda se h < 0 |
| C · aˣ, C > 0 | Estica ou comprime na vertical; passa por (0, C) |
| aᵏˣ, k > 0 | Estica ou comprime na horizontal |
| −aˣ | Reflete no eixo x; imagem y < 0 |
| a⁻ˣ | Reflete no eixo y |
| a^│x│ | Copia o lado x ≥ 0 por simetria em relação ao eixo y |

Há uma coincidência importante: multiplicar por uma potência da própria base é o mesmo que deslocar na horizontal. Como 9 · 3ˣ = 3ˣ⁺², o gráfico vai duas unidades para a esquerda.

```grafico Deslocamentos de y = 2ˣ
{"tipo": "funcao", "titulo": "Translações", "eixoX": "x", "eixoY": "y", "dominio": [-3, 3], "funcoes": [{"expr": "2**x", "rotulo": "2ˣ"}, {"expr": "2**x - 1", "rotulo": "2ˣ − 1"}, {"expr": "2**(x - 2)", "rotulo": "deslocada 2 à direita"}], "pontos": [{"x": 0, "y": 0, "rotulo": "(0, 0)"}, {"x": 2, "y": 1, "rotulo": "(2, 1)"}]}
```

Na figura, 2ˣ − 1 passa pela origem e tem assíntota y = −1, com imagem y > −1. A curva deslocada à direita passa por (2, 1).

Numa **composição de transformações**, aplique uma de cada vez, de dentro para fora: primeiro o que age sobre x, depois o fator que multiplica a função e por último a soma. Para y = −2ˣ⁻¹ + 4, desloca-se 2ˣ uma unidade à direita, reflete-se no eixo x e sobem-se 4 unidades. A imagem fica y < 4.

Atenção à imagem depois da translação vertical: em y = aˣ + k, ela é y > k, e não y > 0, porque a assíntota também se move.

Quando o enunciado diz "obtenha o gráfico" de uma função derivada, identifique primeiro a curva básica. Em y = (1/2)^│x│, a parte com x ≥ 0 é a própria curva decrescente, e o lado esquerdo é o espelho dela no eixo y. O resultado tem o pico em (0, 1) e tende a zero nos dois lados. A alteração do sinal da função inteira, como em −aˣ, produz o espelho no eixo x e muda a imagem para os negativos.

## Equações exponenciais

Como a função é injetora, para a > 0 e a ≠ 1:

    aˣ = aʸ   exatamente quando   x = y

O objetivo é escrever os dois lados com a mesma base.

> [!resolvido] Mesma base
> Resolva 25ˣ⁺¹ = 125ˣ⁻¹.
> Escrevemos tudo na base 5: 5^(2x + 2) = 5^(3x − 3).
> Igualando os expoentes: 2x + 2 = 3x − 3, logo x = 5.
> Resposta: x = 5.

> [!resolvido] Fator comum
> Resolva 3ˣ⁺¹ + 3ˣ = 108.
> Colocando 3ˣ em evidência: 3ˣ(3 + 1) = 108.
> Então 3ˣ = 27 = 3³.
> Resposta: x = 3.

> [!resolvido] Mudança de variável
> Resolva 4ˣ − 10 · 2ˣ + 16 = 0.
> Com y = 2ˣ, y > 0, temos y² − 10y + 16 = 0.
> As raízes são y = 2 e y = 8.
> De 2ˣ = 2 vem x = 1, e de 2ˣ = 8 vem x = 3.
> Resposta: S = {1, 3}.

> [!pegadinha] Raiz negativa não vale
> Como aˣ é sempre positivo, descarte y ≤ 0. Em 9ˣ − 2 · 3ˣ − 3 = 0, y² − 2y − 3 = 0 dá y = 3 ou y = −1. Só y = 3 serve, e a única solução é x = 1.

Quando não é possível igualar as bases, como em 2ˣ = 7, a resposta é um logaritmo, x = log₂ 7, que está entre 2 e 3, pois 4 < 7 < 8.

## Inequações exponenciais

A comparação de expoentes segue a monotonicidade:

- se **a > 1**, o sentido da desigualdade **se mantém**;
- se **0 < a < 1**, o sentido **se inverte**.

> [!resolvido] Base menor que 1
> Resolva (1/3)^(2x − 1) ≥ 1/27.
> Escrevemos 1/27 = (1/3)³.
> A base está entre 0 e 1, então invertemos: 2x − 1 ≤ 3.
> Resposta: x ≤ 2.

Com base maior que 1, 2^(x²) < 512 equivale a x² < 9, ou seja, −3 < x < 3.

Quando houver soma de termos, prefira a mudança de variável. Em 4ˣ − 6 · 2ˣ + 8 ≤ 0, com y = 2ˣ, resolvemos y² − 6y + 8 ≤ 0, cujo resultado é 2 ≤ y ≤ 4. Voltando à variável original, 2 ≤ 2ˣ ≤ 4 dá 1 ≤ x ≤ 2. Se a solução em y incluir valores negativos, eles são desconsiderados, pois aˣ é sempre positivo.

## Crescimento e decaimento

Modelos exponenciais têm a forma

    N(t) = N₀ · b^(t/T)

em que N₀ é o valor inicial, b é o fator de multiplicação e T é o intervalo em que ele ocorre. Há crescimento se b > 1 e decaimento se 0 < b < 1. Se uma quantidade cresce p% por período, o fator é 1 + p/100. Se decresce p%, o fator é 1 − p/100.

A **meia-vida** é o tempo para a quantidade cair à metade. Uma amostra de 80 g com meia-vida de 6 horas segue m(t) = 80 · (1/2)^(t/6). Depois de 18 horas restam 80/8 = 10 g.

> [!resolvido] Quando se atinge um valor
> Uma cultura começa com 300 bactérias e dobra a cada 4 horas. Em quanto tempo chega a 4800?
> N(t) = 300 · 2^(t/4) = 4800.
> Então 2^(t/4) = 16 = 2⁴.
> Resposta: t/4 = 4, logo t = 16 horas.

A diferença para o crescimento linear é grande. Somando 300 por período, em quatro períodos haveria 1500 bactérias, e dobrando a cada período há 4800.

Um capital aplicado a juros compostos também segue o modelo: M(t) = C · (1 + i)ᵗ, em que i é a taxa por período, em forma decimal. Com C = 2000 reais e i = 10% ao mês, o montante após dois meses é 2000 · 1,1² = 2420 reais. A cada mês o valor é multiplicado por 1,1, de modo que o aumento em reais fica maior a cada período, embora o percentual não mude.

Já um bem que perde 20% do valor por ano segue V(t) = V₀ · 0,8ᵗ. Se custava 50 mil reais, depois de dois anos vale 50 · 0,64 = 32 mil reais. Verifique sempre qual é a unidade de tempo do expoente: se o fator vale por ano e o enunciado fala em meses, use t/12.

## Mapa da seção

| Tema | Ideia-chave |
| --- | --- |
| Definição | aˣ, com a > 0 e a ≠ 1 |
| Gráfico | Passa em (0, 1); assíntota y = 0 |
| a > 1 | Crescente |
| 0 < a < 1 | Decrescente |
| Equações | Mesma base, fator comum ou troca de variável |
| Inequações | Manter ou inverter conforme a base |
| Modelos | N₀ · b^(t/T) |

### Para fixar

- A base é positiva e diferente de 1, e a imagem de aˣ são os reais positivos.
- Toda curva y = aˣ passa por (0, 1) e se aproxima do eixo x sem tocá-lo.
- Base maior que 1 dá função crescente; entre 0 e 1, decrescente.
- Somar k desloca a assíntota para y = k.
- Potências de mesma base iguais têm expoentes iguais.
- Na troca de variável, só valem valores positivos para y.
- Em inequações com base entre 0 e 1, a desigualdade se inverte.
- Crescimento de p% por período tem fator 1 + p/100.
