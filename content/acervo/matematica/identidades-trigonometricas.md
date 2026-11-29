---
id: "matematica/identidades-trigonometricas"
titulo: "Identidades trigonométricas"
objetivo: "Aplicar as identidades fundamentais, de soma, de arco duplo, de arco metade e de soma em produto para calcular valores e simplificar expressões."
materias: ["matematica"]
base: [{"aula": "matematica/a17", "paginas": "49-73"}]
edital: ["geral:4.9"]
prerequisitos: ["matematica/ciclo-trigonometrico"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-14"
fontes: ["NIST Digital Library of Mathematical Functions, capítulo 4, seção 4.21 (Identities) — https://dlmf.nist.gov/4.21 — consultado em 2026-11-25", "OpenStax, Algebra and Trigonometry 2e, capítulo 9 (Trigonometric Identities and Equations), seção 9.3 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/9-3-double-angle-half-angle-and-reduction-formulas — consultado em 2026-11-25"]
notas: "Aviso de cobertura abaixo de 0,6: os termos faltantes são fragmentos de fórmulas extraídas do PDF (letras e expoentes colados), números e frases das questões resolvidas do material-base, e não conceitos."
---
Uma **identidade trigonométrica** é uma igualdade que vale para todos os arcos em que os dois lados existem. Ela permite trocar uma expressão por outra mais simples. As provas pedem o valor de uma razão a partir de outra, o seno de arcos como 15° ou 75° e a simplificação de expressões. Nesta seção, lembre que seno e cosseno são as coordenadas do ponto no ciclo de raio 1.

> [!objetivos]
> - Usar as relações de quociente, inversas e pitagóricas.
> - Aplicar paridade e cofunção para mudar o argumento.
> - Calcular seno, cosseno e tangente de somas, diferenças, dobros e metades.
> - Transformar somas em produtos e simplificar expressões.

Uma identidade difere de uma **equação**. A igualdade sen² x + cos² x = 1 vale para todo x. Já sen x = 1/2 vale apenas para alguns arcos.

## Relações básicas

### Quociente e inversas

Quatro razões se escrevem a partir do seno e do cosseno:

    tg x = sen x / cos x        cotg x = cos x / sen x
    sec x = 1 / cos x           cossec x = 1 / sen x

Cada uma só existe quando o denominador não é zero. Escrever tudo em seno e cosseno é o primeiro recurso para simplificar.

### Paridade

Os arcos x e −x são simétricos em relação ao eixo horizontal. Logo:

    sen (−x) = −sen x      (função ímpar)
    cos (−x) =  cos x      (função par)
    tg (−x)  = −tg x       (função ímpar)

A cossecante e a cotangente são ímpares, e a secante é par.

Por exemplo, em sen (−45°) + cos (−30°) + tg (−60°), o seno e a tangente trocam o sinal e o cosseno não. Fica −√2/2 + √3/2 − √3, isto é, −(√2 + √3)/2.

A paridade também reorganiza argumentos. Como sen (x − π/2) = −sen (π/2 − x), e o complemento troca seno por cosseno, resulta sen (x − π/2) = −cos x. Em geral, convém colocar primeiro o argumento positivo e só depois aplicar a cofunção.

### Cofunções

Arcos complementares trocam cada razão pela sua cofunção:

    sen (90° − x) = cos x        cos (90° − x) = sen x
    tg (90° − x)  = cotg x       sec (90° − x) = cossec x

Assim, sen 80° = cos 10°. Em radianos, o complemento é π/2 − x. Essas propriedades valem para qualquer arco, mesmo que não seja notável. Em ambos os sentidos, o seno de um é o cosseno do outro, e vice-versa. A tabela abaixo mostra exemplos verdadeiros em diferentes quadrantes.

| Arco | Complemento | Igualdade |
| --- | --- | --- |
| 18° | 72° | sen 18° = cos 72° |
| 120° | −30° | cos 120° = sen (−30°) |
| 210° | −120° | cotg 210° = tg (−120°) |

### Notação que pode aparecer

Algumas provas usam abreviaturas de origem inglesa. A tabela seguinte relaciona as duas formas de escrever, que são equivalentes.

| Em português | Outra notação |
| --- | --- |
| sen x, sen² x, sen 2x | sin x, sin² x, sin2x |
| tg x, tg² x | tan x, tan² x |
| cotg x, cotg² x | cot x, cot² x |
| 1 − sen² x | 1 − sin² x = cos² x |
| cos a · cos b | cos a cos b |

## Identidades pitagóricas

No ciclo, o ponto (cos x, sen x) está a uma distância 1 da origem. O teorema de Pitágoras dá a **relação fundamental**:

    sen² x + cos² x = 1

Dividindo por cos² x e por sen² x, saem as outras duas:

    1 + tg² x = sec² x
    1 + cotg² x = cossec² x

A tabela abaixo mostra as formas isoladas, que aparecem muito nas simplificações.

| Forma | Equivale a |
| --- | --- |
| 1 − sen² x | cos² x |
| 1 − cos² x | sen² x |
| sec² x − 1 | tg² x |
| cossec² x − 1 | cotg² x |
| (1 − cos x)(1 + cos x) | sen² x |

> [!resolvido] Achar uma razão a partir de outra
> **Enunciado:** sabe-se que cos x = −5/13 e que x está no terceiro quadrante. Calcule sen x e tg x.
> **Raciocínio:** sen² x = 1 − 25/169 = 144/169, então sen x = ±12/13. No terceiro quadrante, o seno é negativo. A tangente é (−12/13) / (−5/13).
> **Resposta:** sen x = −12/13 e tg x = 12/5.

Para usar a raiz, é preciso saber de antemão em que quadrante o arco está. Se x estiver no quarto quadrante, por exemplo, o cosseno é positivo e o seno é negativo. Com cos x = 0,8 nesse quadrante, sen x = −0,6 e tg x = −3/4.

> [!pegadinha] A raiz tem dois sinais
> Da relação fundamental sai sen x = ±√(1 − cos² x). **O quadrante decide o sinal.** Marcar o valor positivo sem olhar o quadrante é o erro mais frequente.

> [!resolvido] Simplificar com a relação fundamental
> **Enunciado:** simplifique E = (sen⁴ x − cos⁴ x) / (sen x − cos x), com sen x diferente de cos x.
> **Raciocínio:** o numerador é uma diferença de quadrados: (sen² x − cos² x)(sen² x + cos² x). O segundo fator vale 1. O primeiro é (sen x − cos x)(sen x + cos x).
> **Resposta:** E = sen x + cos x.

Outra simplificação usa o produto da soma pela diferença. Em F = sen² x / (1 + cos x), troque sen² x por 1 − cos² x. O numerador vira (1 − cos x)(1 + cos x) e, cancelando o fator 1 + cos x, resta F = 1 − cos x, para cos x diferente de −1.

Para **demonstrar** uma identidade, trabalhe com um lado de cada vez até obter o outro. Mostremos que tg x + cotg x = sec x · cossec x. O lado esquerdo é sen x / cos x + cos x / sen x. Com denominador comum, vira (sen² x + cos² x) / (sen x · cos x), ou seja, 1 / (sen x · cos x). Esse é exatamente o produto sec x · cossec x.

## Soma e diferença de arcos

O seno de uma soma **não** é a soma dos senos. Basta testar: sen (30° + 60°) = 1, mas sen 30° + sen 60° passa de 1,3. As fórmulas corretas são:

    sen (a ± b) = sen a · cos b ± cos a · sen b
    cos (a ± b) = cos a · cos b ∓ sen a · sen b
    tg (a ± b)  = (tg a ± tg b) / (1 ∓ tg a · tg b)

No seno, o sinal se mantém e os fatores se misturam. No cosseno, o sinal **se inverte** e os fatores se agrupam: cosseno com cosseno, seno com seno. A tangente exige que as tangentes existam e que o denominador não seja zero.

> [!bizu] Quem repete o sinal
> Seno é "misturado e fiel": seno com cosseno, mesmo sinal. Cosseno é "separado e do contra": iguais juntos, sinal trocado.

> [!resolvido] Seno de 15°
> **Enunciado:** calcule sen 15°.
> **Raciocínio:** escreva 15° = 45° − 30°. Então sen 15° = (√2/2)(√3/2) − (√2/2)(1/2) = √6/4 − √2/4.
> **Resposta:** sen 15° = (√6 − √2)/4, cerca de 0,259.

A tangente da soma resolve ângulos desconhecidos. Se a e b são agudos, com tg a = 2 e tg b = 3, então tg (a + b) = (2 + 3) / (1 − 6) = −1. A soma de dois ângulos agudos fica entre 0° e 180°, e nesse intervalo a tangente vale −1 em 135°. Logo, a + b = 135°.

Outros arcos se montam do mesmo modo. Como 75° = 45° + 30° e 105° = 60° + 45°, temos sen 75° = (√6 + √2)/4 e cos 105° = cos 60°·cos 45° − sen 60°·sen 45° = (√2 − √6)/4. Na tangente, tg 75° = (1 + √3/3) / (1 − √3/3) = 2 + √3.

A soma de arcos também confirma regras de redução. Em sen (180° − x), temos sen 180°·cos x − cos 180°·sen x = sen x. Em cos (90° + x), temos cos 90°·cos x − sen 90°·sen x = −sen x. Quem esquecer uma redução pode reconstruí-la assim em duas linhas.

Lidas ao contrário, as fórmulas **condensam** expressões. A soma sen 50°·cos 10° + cos 50°·sen 10° é sen 60° = √3/2. Já cos 70°·cos 25° + sen 70°·sen 25° é cos 45° = √2/2, porque o sinal positivo no desenvolvimento corresponde à diferença dos arcos.

Quando a questão dá apenas uma razão de cada arco, calcule as outras pela relação fundamental antes de aplicar a fórmula. Se sen a = 3/5 e cos b = 12/13, com a e b agudos, então cos a = 4/5, sen b = 5/13 e cos (a + b) = (4/5)(12/13) − (3/5)(5/13) = 33/65.

## Arco duplo

Fazendo b = a nas fórmulas de soma, obtêm-se as do **dobro**:

    sen 2x = 2 · sen x · cos x
    cos 2x = cos² x − sen² x
    cos 2x = 2 · cos² x − 1
    cos 2x = 1 − 2 · sen² x
    tg 2x  = 2 · tg x / (1 − tg² x)

As três formas do cosseno são iguais. Escolha a que usa o dado disponível: com o seno, a última; com o cosseno, a do meio.

> [!resolvido] Dobro de um ângulo do segundo quadrante
> **Enunciado:** sen x = 4/5, com x no segundo quadrante. Calcule sen 2x e cos 2x.
> **Raciocínio:** cos x = −3/5. Então sen 2x = 2·(4/5)·(−3/5) = −24/25 e cos 2x = 1 − 2·16/25 = −7/25.
> **Resposta:** sen 2x = −24/25 e cos 2x = −7/25.

Com a tangente, o cálculo é direto: se tg x = 1/2, então tg 2x = (2·1/2) / (1 − 1/4) = 4/3. O **arco triplo** sai da soma 2x + x: sen 3x = 3·sen x − 4·sen³ x. Com sen x = 1/3, resulta sen 3x = 1 − 4/27 = 23/27.

Outro recurso é elevar ao quadrado uma soma. Se sen x + cos x = 7/5, então (sen x + cos x)² = 1 + sen 2x = 49/25, e sen 2x = 24/25.

## Arco metade

Isolando as razões nas duas formas de cos 2x e trocando 2x por x, chega-se às fórmulas da **metade**:

    sen² (x/2) = (1 − cos x) / 2
    cos² (x/2) = (1 + cos x) / 2
    tg² (x/2)  = (1 − cos x) / (1 + cos x)

Ao extrair a raiz, o sinal depende do quadrante de **x/2**, e não do quadrante de x. Há também formas da tangente sem raiz:

    tg (x/2) = sen x / (1 + cos x) = (1 − cos x) / sen x

> [!resolvido] Metade de um arco
> **Enunciado:** cos x = 7/25, com x entre 270° e 360°. Calcule sen (x/2) e cos (x/2).
> **Raciocínio:** x/2 está entre 135° e 180°, segundo quadrante: seno positivo e cosseno negativo. Temos sen² (x/2) = (1 − 7/25)/2 = 9/25 e cos² (x/2) = (1 + 7/25)/2 = 16/25.
> **Resposta:** sen (x/2) = 3/5 e cos (x/2) = −4/5.

Com a forma sem raiz, tg 22,5° = sen 45° / (1 + cos 45°) = √2 − 1. Já a tangente do ângulo metade com raiz exige o mesmo cuidado de sinal do seno e do cosseno.

As mesmas relações servem para reduzir o grau de uma expressão: cos² x = (1 + cos 2x)/2 e sen² x = (1 − cos 2x)/2. Assim, sen² x · cos² x = (sen 2x / 2)² = sen² 2x / 4. Elas também aparecem em movimentos periódicos, porque transformam um quadrado em uma única função do dobro do ângulo.

## Soma em produto

Somar e subtrair as fórmulas de soma de arcos gera as identidades de **transformação em produto**. Chame de M a semissoma (A + B)/2 e de D a semidiferença (A − B)/2:

| Expressão | Produto |
| --- | --- |
| sen A + sen B | 2 · sen M · cos D |
| sen A − sen B | 2 · sen D · cos M |
| cos A + cos B | 2 · cos M · cos D |
| cos A − cos B | −2 · sen M · sen D |

Repare no sinal negativo da diferença de cossenos. No caminho inverso, um produto vira soma. Por exemplo:

    sen a · cos b = [sen (a + b) + sen (a − b)] / 2

> [!resolvido] Quociente de somas
> **Enunciado:** simplifique Q = (sen 75° + sen 15°) / (cos 75° + cos 15°).
> **Raciocínio:** M = 45° e D = 30°. O numerador é 2·sen 45°·cos 30° e o denominador, 2·cos 45°·cos 30°. Os fatores 2 e cos 30° se cancelam.
> **Resposta:** Q = tg 45° = 1.

Um caso frequente é a diferença entre um seno e um cosseno. Primeiro troque o cosseno pelo seno do complemento. Assim, sen 80° − cos 40° é sen 80° − sen 50°, que vale 2·sen 15°·cos 65°. 

## Como atacar uma simplificação

Não há receita única, mas a ordem abaixo costuma funcionar. Comece reduzindo todas as razões ao mesmo ângulo e ao menor número possível de funções. Depois procure fatores comuns, diferenças de quadrados e a expressão sen² x + cos² x. O fluxograma resume o caminho.

```mermaid Roteiro para simplificar uma expressão trigonométrica
flowchart TD
  A[Há arcos diferentes?] -->|Sim| B[Use paridade, soma ou dobro]
  A -->|Não| C[Escreva em seno e cosseno]
  B --> C
  C --> D[Procure fatoração]
  D --> E[Aplique a relação fundamental]
  E --> F[Cancele e anote restrições]
```

Para conferir o resultado, teste um arco fácil, como 30°, na expressão original e na final. Se os valores diferem, há erro. Valores iguais num único arco não provam a identidade, mas eliminam alternativas. Evite ângulos como 0° ou 45° no teste, porque neles várias expressões diferentes coincidem.

> [!atencao] Cancelar exige condição
> Só se cancela um fator diferente de zero. A forma simplificada vale apenas onde a expressão original existe.

## Mapa da seção

A tabela reúne as fórmulas centrais.

| Grupo | Fórmula-chave |
| --- | --- |
| Pitagórica | sen² x + cos² x = 1 |
| Paridade | cosseno par; seno e tangente ímpares |
| Soma | sen (a + b) = sen a·cos b + cos a·sen b |
| Dobro | sen 2x = 2·sen x·cos x |
| Metade | sen² (x/2) = (1 − cos x)/2 |
| Produto | sen A + sen B = 2·sen M·cos D |

### Para fixar

- Uma identidade vale para todo arco em que os dois lados existem.
- A secante ao quadrado é 1 mais a tangente ao quadrado.
- O quadrante define o sinal ao extrair a raiz.
- O seno da soma não é a soma dos senos.
- No cosseno da soma, o sinal se inverte.
- Cos 2x admite três formas: cos² x − sen² x, 2·cos² x − 1 e 1 − 2·sen² x.
- O sinal do arco metade depende do quadrante de x/2.
- A diferença de cossenos gera um produto de senos com sinal negativo.
