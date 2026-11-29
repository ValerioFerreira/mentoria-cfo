---
id: "matematica/logaritmos"
titulo: "Logaritmos: definição, propriedades e mudança de base"
objetivo: "Calcular logaritmos pela definição e pelas propriedades, mudar de base e resolver equações que envolvem expoentes desconhecidos."
materias: ["matematica"]
base: [{"aula": "matematica/a13", "paginas": "4-26"}]
edital: ["geral:4.7"]
prerequisitos: ["matematica/potenciacao-radiciacao"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 6 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
O logaritmo responde à pergunta inversa da potência: a que expoente se deve elevar uma base para obter um número. Com ele se resolvem equações como 2ˣ = 7, em que as bases não podem ser igualadas.

Ele aparece em juros compostos, escalas de intensidade e cálculo de tempo em processos de crescimento. As provas pedem a definição, as condições de existência, as propriedades e a mudança de base. Relembre as regras de potências.

> [!objetivos]
> - Converter entre forma exponencial e forma logarítmica.
> - Reconhecer as condições de existência e as consequências da definição.
> - Aplicar as propriedades do produto, do quociente e da potência.
> - Mudar de base e calcular logaritmos com valores aproximados.

## Definição e condições de existência

Sejam a e x reais positivos, com a ≠ 1. O **logaritmo** de x na base a é o expoente y tal que aʸ = x:

    logₐ x = y    equivale a    aʸ = x

O número x é o **logaritmando** (ou antilogaritmo), a é a **base** e y é o **logaritmo**. Assim, log₂ 32 = 5, porque 2⁵ = 32. E log₅ (1/25) = −2, porque 5⁻² = 1/25.

A expressão só existe quando três condições são respeitadas:

| Elemento | Condição | Por quê |
| --- | --- | --- |
| Logaritmando | x > 0 | Potências de base positiva são positivas |
| Base | a > 0 | Mesma razão |
| Base | a ≠ 1 | 1 elevado a qualquer número é 1 |

A pergunta que se faz, sempre, é: "a base elevada a quanto dá o logaritmando?".

> [!resolvido] Calculando pela definição
> Calcule log₈ 4.
> Chamamos o resultado de y: 8ʸ = 4.
> Escrevendo na base 2: 2^(3y) = 2², então 3y = 2.
> Resposta: y = 2/3.

Para achar uma base desconhecida, volte à potência. Se logₓ 81 = 4, então x⁴ = 81 = 3⁴, e, como a base deve ser positiva, x = 3.

Cuidado com a base. De x² = 36 saem 6 e −6, mas em logₓ 36 = 2 a base tem de ser positiva e diferente de 1, e apenas x = 6 é solução.

### Quando reduzir à mesma base não basta

Nas equações exponenciais simples, é possível reduzir os dois lados a uma mesma base: em 2ˣ = 64, a igualdade 2ˣ = 2⁶ dá x = 6. Já em 2ˣ = 7, não há potência inteira de 2 igual a 7. O logaritmo cria um nome para esse expoente, x = log₂ 7, e permite calculá-lo aproximadamente. A operação serve, portanto, para reverter a potenciação, assim como a divisão reverte a multiplicação.

Os exemplos abaixo mostram o caminho de ida e volta entre as duas formas. Em cada linha, a base é a mesma nas duas escritas, e o expoente de um lado se torna o resultado do logaritmo do outro.

| Forma exponencial | Forma logarítmica |
| --- | --- |
| 2⁶ = 64 | log₂ 64 = 6 |
| 10⁻³ = 0,001 | log 0,001 = −3 |
| 9^(1/2) = 3 | log₉ 3 = 1/2 |
| (1/2)⁻⁴ = 16 | log na base 1/2 de 16 = −4 |

## Consequências da definição e bases especiais

Decorrem diretamente da definição:

- logₐ 1 = 0, pois a⁰ = 1;
- logₐ a = 1, pois a¹ = a;
- logₐ aᵏ = k;
- a^(logₐ x) = x;
- logₐ x = logₐ y exatamente quando x = y.

Por exemplo, 7^(log₇ 12) = 12 e log₃ 3⁹ = 9.

Duas bases são especiais. O **logaritmo decimal** usa a base 10 e se escreve log x, sem indicar a base: log 1000 = 3 e log 0,01 = −2. O **logaritmo natural** usa o número e ≈ 2,718 e se escreve ln x: ln e = 1 e ln 1 = 0.

Vale decorar a convenção: "log" sem número indica base 10, e "ln" indica base e.

Convém memorizar alguns valores aproximados que costumam ser fornecidos: log 2 ≈ 0,301, log 3 ≈ 0,477 e log 7 ≈ 0,845. Use sempre os do enunciado.

## Propriedades operatórias

Para M e N positivos e base válida, valem as três propriedades abaixo.

| Propriedade | Fórmula | Exemplo |
| --- | --- | --- |
| Produto | logₐ (M · N) = logₐ M + logₐ N | log₂ (8 · 4) = 3 + 2 = 5 |
| Quociente | logₐ (M/N) = logₐ M − logₐ N | log₃ (81/9) = 4 − 2 = 2 |
| Potência | logₐ Mᵏ = k · logₐ M | log₅ 25³ = 3 · 2 = 6 |

As propriedades transformam produtos em somas, quocientes em diferenças e potências em produtos. Elas também funcionam no sentido contrário, para juntar vários logaritmos num só.

> [!pegadinha] Não existe logaritmo da soma
> logₐ (M + N) não é logₐ M + logₐ N. Da mesma forma, logₐ M / logₐ N não é logₐ (M − N).

A potência se aplica também à raiz: logₐ ⁿ√M = (1/n) · logₐ M. E há uma regra para a base elevada a um expoente:

    log de M na base aᵏ = (1/k) · logₐ M

Como 16 = 2⁴, log₁₆ x = (1/4) · log₂ x. Se log₂ x = k, então log₁₆ x = k/4.

> [!resolvido] Expandindo uma expressão
> Dados log 2 ≈ 0,301 e log 3 ≈ 0,477, calcule log 72.
> Fatorando: 72 = 2³ · 3².
> Então log 72 = 3 · 0,301 + 2 · 0,477.
> Resposta: 0,903 + 0,954 = 1,857.

> [!resolvido] Juntando logaritmos
> Se log₃ x + log₃ y = 5, quanto vale x · y?
> Pela propriedade do produto, log₃ (x · y) = 5.
> Pela definição, x · y = 3⁵.
> Resposta: 243.

O logaritmo de 5 sai de log 2, pois 5 = 10/2: log 5 = 1 − 0,301 = 0,699. Esse truque é frequente quando o enunciado só informa log 2.

A mesma ideia serve para números com vírgula. Como 0,6 = 6/10, temos log 0,6 = log 2 + log 3 − 1 = 0,301 + 0,477 − 1 = −0,222. O resultado é negativo porque 0,6 é menor que 1.

### Calculando várias expressões

Com as propriedades, expressões longas se reduzem a poucas contas. Seguem três situações típicas.

> [!resolvido] Soma de logaritmos de mesma base
> Calcule log₆ 4 + log₆ 9.
> Pelo produto: log₆ (4 · 9) = log₆ 36.
> Como 6² = 36, o valor é 2.
> Resposta: 2.

A expressão log 1250 − log 12,5 também se resolve pelo quociente: log (1250/12,5) = log 100 = 2. Já log₅ 125 − 2 · log₅ 5 vale 3 − 2 = 1. E se o enunciado informar log 2 ≈ 0,301 e log 3 ≈ 0,477, então log 24 = 3 · 0,301 + 0,477 = 1,380, enquanto log 162 = 0,301 + 4 · 0,477 = 2,209.

Quando a expressão aparece com letras, como log x² − log y, aplica-se a regra da potência ao primeiro termo, o que dá 2 · log x − log y, válido para x e y positivos. Se x puder ser negativo, log x² vale 2 · log │x│.

## Cologaritmo e ordem de grandeza

O **cologaritmo** é o oposto do logaritmo: colog x = −log x = log (1/x). Assim, colog 100 = −2.

Cologaritmos aparecem em química, na medida de acidez, em que o pH é o cologaritmo da concentração de íons hidrogênio: com concentração 10⁻⁵ mol por litro, o pH vale 5.

Em base 10, o logaritmo mostra a ordem de grandeza. Como log 500 ≈ 2,699, o número está entre 10² e 10³. Um inteiro N positivo com log N entre n e n + 1 tem n + 1 algarismos. Para 2³⁰, log 2³⁰ = 30 · 0,301 = 9,03, e o número tem 10 algarismos.

## Mudança de base

Para trocar a base a por uma base b:

    logₐ x = (log_b x)/(log_b a)

A base b pode ser qualquer valor válido, em geral 10 ou e.

> [!resolvido] Mudando para a base 10
> Calcule log₂ 12 com log 2 ≈ 0,301 e log 3 ≈ 0,477.
> log 12 = 2 · 0,301 + 0,477 = 1,079.
> Dividindo: log₂ 12 = 1,079/0,301 ≈ 3,58.
> Resposta: aproximadamente 3,58, entre 3 e 4, pois 8 < 12 < 16.

Duas consequências úteis são:

- logₐ b = 1/(log_b a);
- logₐ b · log_b c = logₐ c.

Por exemplo, log₂ 3 · log₃ 32 = log₂ 32 = 5.

Na mudança de base, o logaritmando vai para cima e a base antiga vai para baixo. Inverter os dois dá o recíproco do resultado.

Outro uso é comparar logaritmos de bases diferentes. Para calcular log₉ 27 sem tabela, passe para a base 3: log₃ 27 / log₃ 9 = 3/2. Para log₄ 8, a base 2 dá 3/2 também. Quando a base e o logaritmando são potências de um mesmo número, essa é a forma mais rápida.

Pode ocorrer de o enunciado dar um valor em letra. Se log₂ 3 = m, então log₂ 18 = log₂ 2 + 2 · log₂ 3 = 1 + 2m. Já log₃ 2 vale 1/m, pela troca entre base e logaritmando. Com essas duas regras, expressões como log₆ 12 se escrevem em função de m: (log₂ 12)/(log₂ 6) = (2 + m)/(1 + m).

Atente também para a diferença entre (log x)² e log x². A primeira eleva o logaritmo ao quadrado. A segunda eleva o logaritmando e, para x positivo, vale 2 · log x. Em x = 1000, (log x)² = 9, enquanto log x² = 6.
## Equações que usam logaritmos

Quando as bases não se igualam, tira-se o logaritmo dos dois lados. Em 3ˣ = 20, temos x · log 3 = log 20, e log 20 = 1 + 0,301 = 1,301. Logo x = 1,301/0,477 ≈ 2,73.

> [!resolvido] Tempo para dobrar
> Um valor cresce 5% ao mês. Dados log 2 ≈ 0,301 e log 1,05 ≈ 0,0212, em quantos meses ele dobra?
> A condição é 1,05ᵗ = 2.
> Aplicando log: t · 0,0212 = 0,301.
> t ≈ 14,2.
> Resposta: cerca de 14,2 meses, portanto o primeiro mês inteiro em que dobra é o 15º.

Em equações com logaritmos, ache as soluções e depois confira as condições de existência. Em log₂ x + log₂ (x − 2) = 3, vem x(x − 2) = 8, com raízes 4 e −2. Só x = 4 satisfaz x > 2.

## Mapa da seção

| Tema | Regra |
| --- | --- |
| Definição | logₐ x = y equivale a aʸ = x |
| Existência | x > 0, a > 0 e a ≠ 1 |
| Produto | Soma dos logaritmos |
| Quociente | Diferença dos logaritmos |
| Potência | Expoente multiplica |
| Mudança de base | log_b x sobre log_b a |

### Para fixar

- O logaritmo é o expoente: logₐ x = y significa aʸ = x.
- Existe somente com logaritmando positivo e base positiva diferente de 1.
- logₐ 1 = 0, logₐ a = 1 e a^(logₐ x) = x.
- Produto vira soma, quociente vira diferença e expoente vira fator.
- Não há propriedade para o logaritmo de uma soma.
- Mudança de base: logₐ x = log_b x / log_b a.
- logₐ b e log_b a são recíprocos.
- Depois de resolver, descarte soluções que violem a existência.
