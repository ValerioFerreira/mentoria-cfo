---
id: "matematica/inequacoes"
titulo: "Inequações do 1º e do 2º grau e inequação-quociente"
objetivo: "Resolver inequações do 1º e do 2º grau, de produto e de quociente, representando o conjunto solução."
materias: ["matematica"]
base: [{"aula": "matematica/a08", "paginas": "32-53"}]
edital: ["geral:1.2", "geral:4.8", "geral:4.5", "pcpe:4"]
prerequisitos: ["matematica/equacao-2-grau"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 2.7 Linear Inequalities and Absolute Value Inequalities — https://openstax.org/books/college-algebra-2e/pages/2-7-linear-inequalities-and-absolute-value-inequalities — consultado em 2026-11-25"]
notas: "O item geral:4.5 (funções racionais) é tratado aqui só no que diz respeito ao domínio e ao sinal do quociente; o estudo da função racional está na seção de funções polinomiais e racionais. Cerca de 51% da referência, que repete resoluções comentadas. Aviso de cobertura: faltam palavras de tom do material-base."
---
As equações e inequações de 1º e de 2º graus formam um conjunto de ferramentas. Uma inequação compara duas expressões por um sinal de desigualdade. Em vez de um número, a resposta costuma ser um intervalo ou uma união de intervalos: todos os valores que tornam a frase verdadeira. Elas aparecem em problemas de limites, como o maior número de pessoas que um orçamento comporta ou o intervalo em que um lucro é positivo.

Nesta seção você aprende as propriedades das desigualdades, a escrever intervalos e a resolver inequações do 1º grau, do 2º grau, de produto e de quociente.

> [!objetivos]
> - Usar os sinais de desigualdade e representar soluções por intervalos.
> - Resolver inequações do 1º grau, atentando para o sinal ao multiplicar por negativo.
> - Resolver inequações do 2º grau pelo estudo do sinal da parábola.
> - Resolver inequações produto e quociente com quadro de sinais.
> - Interpretar o resultado em problemas com restrições.

## Desigualdades e suas propriedades

Há quatro sinais de desigualdade, que a tabela abaixo mostra com a leitura.

| Sinal | Leitura | Inclui o extremo |
| --- | --- | --- |
| > | maior que | não |
| ≥ | maior ou igual a | sim |
| < | menor que | não |
| ≤ | menor ou igual a | sim |

A diferença entre uma **equação** e uma **inequação** está na resposta. A equação 2x = 10 tem apenas x = 5. A inequação 2x > 10 tem infinitos valores: todo x maior que 5.

### Propriedades

- Somar ou subtrair o mesmo número aos dois membros **mantém** o sentido.
- Multiplicar ou dividir os dois membros por um número **positivo** mantém o sentido.
- Multiplicar ou dividir por um número **negativo inverte** o sentido.
- Se a < b e b < c, então a < c (**transitividade**).
- Desigualdades de mesmo sentido podem ser somadas: se a < b e c < d, então a + c < b + d.

Não se subtraem duas desigualdades de mesmo sentido, nem se multiplicam quando há números negativos. Para positivos, quem inverte os dois lados troca o sentido: se 2 < 5, então 1/2 > 1/5.

> [!pegadinha]
> Em −3x ≤ 12, dividir por −3 dá x **≥** −4. Quem mantém o sinal encontra x ≤ −4, exatamente o conjunto contrário. Confira com um valor: x = 0 satisfaz −3 · 0 ≤ 12 e está em x ≥ −4.

Um teste rápido resume a ideia: escolha um número do conjunto achado e substitua nos dois lados, o esquerdo e o direito. Se a desigualdade ficar falsa, algo se perdeu. Vale testar também um número de fora, que deve tornar a frase falsa.

## Intervalos reais

Vale relembrar os **conjuntos numéricos** em que a resposta pode viver: naturais (ℕ), inteiros (ℤ), racionais (ℚ) e reais (ℝ). Se o enunciado não restringe, a incógnita é real, e entre dois números há infinitos outros. O conjunto solução costuma ser escrito como intervalo. Colchete **voltado para dentro** inclui o extremo; voltado para fora (ou parêntese) exclui. O infinito sempre fica aberto.

| Condição | Intervalo | Na reta |
| --- | --- | --- |
| 2 ≤ x ≤ 6 | [2, 6] | bolas cheias em 2 e 6 |
| 2 < x < 6 | ]2, 6[ | bolas vazias |
| 2 ≤ x < 6 | [2, 6[ | cheia em 2, vazia em 6 |
| x > 2 | ]2, +∞[ | semirreta aberta |
| x ≤ 6 | ]−∞, 6] | semirreta fechada |

Há duas formas de indicar o resultado. A **representação explícita** usa o símbolo do intervalo, e o esquema na reta mostra os extremos. Também se usa a escrita por descrição, como S = {x ∈ ℝ | x > 2}. Se o problema restringe x aos naturais ou inteiros, a resposta é uma lista, e não um intervalo.

**União** junta soluções ("ou"); **interseção** exige cumprir as duas condições ("e").

```svg Representação do intervalo fechado em 2 e aberto em 6
<svg viewBox="0 0 600 90" xmlns="http://www.w3.org/2000/svg">
  <line x1="30" y1="50" x2="570" y2="50" stroke="#0e1b2e" stroke-width="2" fill="none"/>
  <line x1="180" y1="50" x2="420" y2="50" stroke="#d4301f" stroke-width="7" fill="none"/>
  <circle cx="180" cy="50" r="9" fill="#d4301f" stroke="#d4301f"/>
  <circle cx="420" cy="50" r="9" fill="#ffffff" stroke="#d4301f" stroke-width="3"/>
  <text x="174" y="82" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e">2</text>
  <text x="414" y="82" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#0e1b2e">6</text>
  <text x="280" y="30" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#0e1b2e">[2, 6[</text>
</svg>
```

## Inequação do 1º grau

Resolve-se como a equação, com o cuidado do sinal negativo: ax + b > 0 resulta em x > −b/a se a > 0, e em x < −b/a se a < 0.

> [!resolvido]
> **Enunciado**: resolva `5 − 2(x + 3) ≥ x − 7`.
>
> 1. Distribua: 5 − 2x − 6 ≥ x − 7.
> 2. Reduza: −2x − 1 ≥ x − 7.
> 3. Junte os termos: −3x ≥ −6.
> 4. Divida por −3 e inverta: x ≤ 2.
>
> **Resposta**: S = ]−∞, 2].

### Inequações simultâneas e sistemas

Em 3 < 2x + 1 ≤ 11, aplique a mesma operação às três partes: subtraia 1 (2 < 2x ≤ 10) e divida por 2, obtendo 1 < x ≤ 5. Quando há duas inequações separadas ligadas por "e", resolva cada uma e faça a **interseção**. Em x − 2 > 0 e 4 − x > 0, as soluções x > 2 e x < 4 dão ]2, 4[.

**Aplicação.** Um posto tem R$ 3.000 para coletes de R$ 135 cada, com taxa fixa de entrega de R$ 180. A condição é 135n + 180 ≤ 3.000, ou seja, 135n ≤ 2.820 e n ≤ 20,9. Como n é natural, o máximo é **20 coletes**.

## Inequação do 2º grau

Para resolver ax² + bx + c > 0 (ou com <, ≥, ≤), estude o **sinal do trinômio**. O coeficiente a, chamado **coeficiente dominante**, define o formato da curva. Passos:

1. Leve tudo para um membro.
2. Ache as raízes de ax² + bx + c = 0.
3. Esboce a parábola: concavidade para cima se a > 0, para baixo se a < 0.
4. Marque as regiões em que o sinal atende à pergunta.

```grafico Parábola y = x² − 5x + 4, negativa entre as raízes
{"tipo": "funcao", "titulo": "y = x² − 5x + 4", "eixoX": "x", "eixoY": "y", "dominio": [0, 5.5], "funcoes": [{"expr": "x**2 - 5*x + 4", "rotulo": "y"}], "pontos": [{"x": 1, "y": 0, "rotulo": "1"}, {"x": 4, "y": 0, "rotulo": "4"}]}
```

O gráfico mostra a curva abaixo do eixo entre 1 e 4 e acima fora desse trecho. É o caso de x² − 5x + 4 < 0, com solução ]1, 4[. Já x² − 5x + 4 ≥ 0 tem solução x ≤ 1 ou x ≥ 4. A tabela resume o resultado quando há duas raízes x₁ < x₂.

| Inequação | a > 0 | a < 0 |
| --- | --- | --- |
| trinômio > 0 | x < x₁ ou x > x₂ | x₁ < x < x₂ |
| trinômio < 0 | x₁ < x < x₂ | x < x₁ ou x > x₂ |

Com ≥ ou ≤, as raízes entram na solução. A regra de memória é: **fora das raízes, o sinal do trinômio é o sinal de a; entre elas, o sinal contrário**.

### Sem duas raízes distintas

Se Δ = 0, o trinômio tem o sinal de a em todo x diferente da raiz, onde vale zero. Se Δ < 0, tem o sinal de a em todos os reais. Para x² − 4x + 4 > 0, a solução é ℝ − {2}. Para x² + 2x + 5 < 0, é vazia, e para x² + 2x + 5 > 0 é ℝ.

> [!resolvido]
> **Enunciado**: resolva `−x² + 2x + 8 ≥ 0`.
>
> 1. Raízes de −x² + 2x + 8 = 0: x = −2 e x = 4.
> 2. Como a = −1 < 0, a parábola é positiva entre as raízes.
> 3. Com ≥, as raízes entram.
>
> **Resposta**: S = [−2, 4].

Se preferir, multiplique os dois membros por −1 e inverta o sinal: x² − 2x − 8 ≤ 0, com a mesma solução.

> [!pegadinha]
> Não "extraia a raiz" de x² > 9 como x > 3. A solução é x < −3 **ou** x > 3, pois um número negativo grande também tem quadrado maior que 9. Do mesmo modo, x² < 9 dá −3 < x < 3.

### Duas inequações ao mesmo tempo

Quando o problema exige que duas inequações valham juntas, resolva cada uma e faça a interseção das soluções. Desenhe as duas retas, uma embaixo da outra, e marque o trecho coberto pelas duas.

> [!resolvido]
> **Enunciado**: determine os inteiros que satisfazem x² − 8x + 12 < 0 e −x² + 5x + 14 > 0.
>
> 1. A primeira tem raízes 2 e 6 e a > 0: 2 < x < 6.
> 2. A segunda tem raízes −2 e 7 e a < 0: −2 < x < 7.
> 3. A interseção é 2 < x < 6.
>
> **Resposta**: 3, 4 e 5.

Outro caso é a dupla desigualdade com trinômio, como 0 < x² − 4x + 3 ≤ 8. Divida em duas: x² − 4x + 3 > 0 dá x < 1 ou x > 3; x² − 4x − 5 ≤ 0 dá −1 ≤ x ≤ 5. A interseção é [−1, 1[ ∪ ]3, 5].

## Inequações modulares

O **módulo** |x| é a distância de x até o zero. Daí vêm duas regras, para k > 0:

    para |u| < k:   −k < u < k
    para |u| > k:   u < −k  ou  u > k

Em |x − 4| ≤ 3, temos −3 ≤ x − 4 ≤ 3, ou seja, 1 ≤ x ≤ 7: os pontos a no máximo 3 unidades de 4. Em |2x + 1| > 5, resolve-se 2x + 1 < −5 ou 2x + 1 > 5, o que dá x < −3 ou x > 2.

Se k é negativo, |u| < k não tem solução e |u| > k vale para todo u em que a expressão existe. Para |u| ≤ 0, só há a solução u = 0.

> [!resolvido]
> **Enunciado**: quantos inteiros satisfazem |3 − 2x| < 7?
>
> 1. −7 < 3 − 2x < 7.
> 2. Subtraia 3: −10 < −2x < 4.
> 3. Divida por −2 e inverta: −2 < x < 5.
> 4. Inteiros: −1, 0, 1, 2, 3 e 4.
>
> **Resposta**: 6 inteiros.

## Inequação-produto

Em (x − 1)(x + 4) > 0, estude o sinal de **cada fator** e combine, num procedimento conhecido como **jogo de sinais**. Monte um **quadro de sinais**: ordene as raízes de todos os fatores, divida a reta em intervalos e multiplique os sinais.

> [!resolvido]
> **Enunciado**: resolva `(x − 3)(x + 2) ≤ 0`.
>
> 1. Raízes: −2 e 3.
> 2. Para x < −2, os sinais são (−)(−) = +.
> 3. Entre −2 e 3: (−)(+) = −.
> 4. Para x > 3: (+)(+) = +.
> 5. O sinal pedido é negativo ou zero.
>
> **Resposta**: S = [−2, 3].

Com três ou mais fatores, o método é o mesmo. Fator elevado a potência **par** não muda o sinal na raiz; fator de potência ímpar muda. Em (x − 1)²(x − 5) < 0, o quadrado é positivo fora de x = 1, então basta x − 5 < 0, com x ≠ 1.

## Inequação-quociente

Em uma razão, o sinal segue a mesma regra do produto, mas o **denominador nunca pode ser zero**. Os valores que zeram o denominador ficam sempre **excluídos**, mesmo com ≥ ou ≤. Os que zeram o numerador entram apenas com ≥ ou ≤.

> [!resolvido]
> **Enunciado**: resolva `(x − 2)/(x + 1) ≤ 0`.
>
> 1. Raiz do numerador: 2. Do denominador: −1 (excluída).
> 2. Para x < −1: (−)/(−) = +.
> 3. Entre −1 e 2: (−)/(+) = −.
> 4. Para x > 2: positivo.
> 5. O zero entra em x = 2.
>
> **Resposta**: S = ]−1, 2].

### Comparação com um número

Não multiplique pelo denominador sem saber o sinal dele. Para (2x + 1)/(x − 3) > 1, leve tudo ao primeiro membro: (2x + 1 − x + 3)/(x − 3) = (x + 4)/(x − 3) > 0. As raízes são −4 e 3, e a solução é x < −4 ou x > 3.

> [!pegadinha]
> Multiplicar em cruz em inequação-quociente é erro, porque o denominador pode ser negativo e inverter o sinal. Sempre iguale a comparação a zero e use o quadro de sinais.

### Quocientes com trinômios

Quando numerador e denominador são do 2º grau, estude cada um como trinômio e combine. Antes de montar o quadro, fatore o que for possível e verifique se algum fator zera o denominador. Um fator que se cancela entre numerador e denominador continua excluindo o ponto, porque a expressão original não existe ali. Em (x² − 5x + 6)/(x² − 1) < 0, o numerador é negativo entre 2 e 3 e o denominador, entre −1 e 1. O quociente é negativo quando só um dos dois é negativo: ]−1, 1[ ∪ ]2, 3[.

## Problemas com limites

Muitas frases do cotidiano escondem uma desigualdade. A tabela ajuda a traduzi-las.

| Frase | Sinal |
| --- | --- |
| no máximo, não ultrapassa | ≤ |
| no mínimo, pelo menos | ≥ |
| menos que, inferior a | < |
| mais que, superior a | > |
| entre a e b, inclusive | a ≤ x ≤ b |

Quando a quantidade é de pessoas ou objetos, depois de resolver, escolha o inteiro correto. Um resultado x < 12,4 permite no máximo 12; um resultado x > 12,4 exige no mínimo 13. Arredondar do lado errado é uma falha comum.

Resumindo, defina a incógnita, escreva a condição, resolva e interprete o resultado. Planos de cobrança também geram desigualdades. Um plano A custa R$ 40 fixos mais R$ 2 por unidade, e o plano B custa R$ 70 mais R$ 1,25 por unidade. B é mais barato quando 70 + 1,25n < 40 + 2n, isto é, 0,75n > 30 e n > 40. A partir de 41 unidades, vale B.

## Domínio e aplicações

O **domínio** de uma expressão são os valores que ela aceita. Raiz quadrada exige radicando maior ou igual a zero; denominador exige valor diferente de zero. Em √(x² − 9), é preciso x ≤ −3 ou x ≥ 3. Em 1/√(5 − x), x < 5. Uma função racional tem domínio em que o denominador não se anula, como f(x) = 1/(x − 2), definida para x ≠ 2. Quando há várias condições ao mesmo tempo, como raiz no denominador e outra raiz no numerador, o domínio é a interseção de todas. Em √(x − 1)/(x − 4), exigem-se x ≥ 1 e x ≠ 4, e a resposta se escreve [1, 4[ ∪ ]4, +∞[. O sinal de uma função racional assume valores positivos e negativos conforme o quadro de sinais, e muda apenas nos pontos em que numerador ou denominador pode zerar.

Em um problema sobre o tempo, a resposta também depende do sentido. Se um estoque começa com 180 itens e perde 12 por dia, resta menos de 60 quando 180 − 12t < 60, isto é, t > 10: a partir do 11º dia completo.

Problemas de lucro seguem a mesma lógica. Se o lucro diário é L(x) = −x² + 14x − 40, há lucro quando L(x) > 0: as raízes são 4 e 10, e a faixa lucrativa é 4 < x < 10 unidades.

## Mapa da seção

A tabela mostra o método para cada tipo.

| Tipo | Método | Cuidado |
| --- | --- | --- |
| 1º grau | isolar x | inverter se dividir por negativo |
| 2º grau | raízes e parábola | sinal de a fora das raízes |
| modular | trocar por dupla desigualdade | sinal de k |
| produto | quadro de sinais | potências pares |
| quociente | quadro de sinais | excluir zeros do denominador |
| domínio | condição de existência | raiz e denominador |

### Para fixar

- Multiplicar ou dividir uma inequação por número negativo inverte o sentido.
- Extremo incluído usa colchete para dentro; infinito é sempre aberto.
- Fora das raízes, o trinômio tem o sinal de a; entre elas, o oposto.
- Se Δ < 0, o trinômio tem o sinal de a em todos os reais.
- Em produto e quociente, estude o sinal de cada fator no quadro de sinais.
- Raízes do denominador nunca entram na solução.
- Não multiplique em cruz sem conhecer o sinal do denominador.
- Em problemas, confira o domínio e se a resposta deve ser inteira.
