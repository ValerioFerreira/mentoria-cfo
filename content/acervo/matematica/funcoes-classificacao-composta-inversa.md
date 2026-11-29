---
id: "matematica/funcoes-classificacao-composta-inversa"
titulo: "Funções injetora, sobrejetora, bijetora, par, ímpar, composta e inversa"
objetivo: "Classificar funções quanto à injetividade, paridade e monotonicidade, compor funções e obter a inversa quando ela existir."
materias: ["matematica"]
base: [{"aula": "matematica/a09", "paginas": "31-50"}]
edital: ["geral:4.1", "pcpe:6"]
prerequisitos: ["matematica/funcoes-conceitos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 3 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-key-concepts — consultado em 2026-11-25"]
notas: "Aviso de cobertura da fonte abaixo de 0,6: os termos faltantes são números, nomes e frases das questões resolvidas e da conversa do material-base, não conceitos. Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
Saber que uma relação é função é só o começo. As provas perguntam se ela repete imagens, se alcança todo o contradomínio, se tem simetria, como se encaixa com outra função e se pode ser desfeita.

Cada uma dessas perguntas tem um teste curto, por definição ou pelo gráfico. Relembre apenas que, em uma função f: A → B, cada elemento do domínio A tem uma única imagem no contradomínio B, e que a imagem Im(f) é o conjunto dos valores realmente atingidos.

> [!objetivos]
> - Identificar funções injetoras, sobrejetoras e bijetoras por definição, diagrama e gráfico.
> - Reconhecer funções crescentes, decrescentes, pares e ímpares.
> - Calcular funções compostas e respeitar a ordem da composição.
> - Obter a função inversa de uma função bijetora e interpretar seu gráfico.

## Funções injetoras, sobrejetoras e bijetoras

### Função injetora

Uma função é **injetora** (ou injetiva) quando elementos diferentes do domínio têm imagens diferentes. Escrita de dois modos equivalentes:

    se x₁ ≠ x₂, então f(x₁) ≠ f(x₂)
    se f(x₁) = f(x₂), então x₁ = x₂

O segundo modo é o mais usado para provar. Em f(x) = 3x − 4, supor 3a − 4 = 3b − 4 leva a a = b, portanto f é injetora. Já f(x) = x², definida em todos os reais, não é injetora, pois f(−5) = f(5) = 25.

Numa repartição, a regra "servidor → número de matrícula" é injetora: duas pessoas não compartilham matrícula. A regra "servidor → setor de lotação" quase nunca é, porque várias pessoas trabalham no mesmo setor.

### Função sobrejetora

Uma função é **sobrejetora** (ou sobrejetiva) quando todo elemento do contradomínio é imagem de alguém. Em outras palavras:

    Im(f) = B

A sobrejetividade depende do contradomínio escolhido. A função f(x) = x² de ℝ em ℝ não é sobrejetora, pois nenhum número negativo é atingido. A mesma lei, de ℝ em ℝ₊ (reais não negativos), é sobrejetora.

> [!atencao] A lei sozinha não decide
> Para classificar uma função, olhe domínio e contradomínio. Trocar um deles pode transformar uma função não sobrejetora em sobrejetora, ou uma não injetora em injetora.

### Função bijetora

Uma função **bijetora** é injetora e sobrejetora ao mesmo tempo. Cada elemento de B recebe exatamente uma flecha. Em conjuntos finitos, uma bijeção só existe se A e B têm a mesma quantidade de elementos.

A tabela abaixo compara quatro funções de A = {1, 2, 3} em conjuntos diferentes.

| Função (pares) | Contradomínio | Injetora? | Sobrejetora? |
| --- | --- | --- | --- |
| (1, a), (2, b), (3, c) | {a, b, c, d} | Sim | Não |
| (1, a), (2, a), (3, b) | {a, b} | Não | Sim |
| (1, a), (2, b), (3, c) | {a, b, c} | Sim | Sim |
| (1, a), (2, a), (3, a) | {a, b} | Não | Não |

Quando a função é injetora e sobrejetora ao mesmo tempo, a alternativa completa é "bijetora", mesmo que as duas outras palavras também sejam verdadeiras.

### Teste da reta horizontal

No gráfico, trace retas horizontais. A função é injetora quando nenhuma reta horizontal corta o gráfico mais de uma vez. É sobrejetora quando toda reta horizontal de altura pertencente ao contradomínio corta o gráfico ao menos uma vez.

```grafico A reta horizontal corta a parábola em dois pontos e a reta uma só vez
{"tipo": "funcao", "titulo": "Teste da reta horizontal", "eixoX": "x", "eixoY": "y", "dominio": [-3, 3], "funcoes": [{"expr": "x**2", "rotulo": "x²"}, {"expr": "2*x + 1", "rotulo": "2x + 1"}], "pontos": [{"x": -2, "y": 4, "rotulo": "mesma altura"}, {"x": 2, "y": 4, "rotulo": "mesma altura"}]}
```

Na figura, a reta y = 4 encontra a parábola em x = −2 e x = 2. Logo, x² não é injetora em ℝ. A reta y = 2x + 1 só atinge cada altura uma vez.

Em resumo, a reta vertical decide se a curva é função, e a reta horizontal decide se a função é injetora.

## Funções monotônicas

Uma função é **crescente** em um intervalo quando valores maiores de x produzem valores maiores de f(x). É **decrescente** quando valores maiores de x produzem valores menores. É **constante** quando o valor não muda. Uma função é chamada **monotônica** no intervalo quando mantém um só desses comportamentos de crescimento ou decrescimento.

| Comportamento | Condição para x₁ < x₂ | Exemplo |
| --- | --- | --- |
| Crescente | f(x₁) < f(x₂) | f(x) = 2x |
| Decrescente | f(x₁) > f(x₂) | f(x) = −x + 1 |
| Não decrescente | f(x₁) ≤ f(x₂) | função em degraus que só sobe |
| Constante | f(x₁) = f(x₂) | f(x) = 7 |

Toda função estritamente crescente, ou estritamente decrescente, é injetora, pois não consegue repetir valores. A recíproca não é verdadeira: uma função pode ser injetora sem ser monotônica, como f(x) = 1/x em ℝ − {0}.

Um mesmo gráfico pode ter trechos crescentes e decrescentes. A função x² decresce para x < 0 e cresce para x > 0. Por isso se diz em qual **intervalo** o comportamento ocorre.

> [!pegadinha] "Crescente" e "positiva" não são a mesma coisa
> Crescente descreve a variação; positiva descreve o sinal. A função f(x) = x − 10 é crescente em todos os reais, mas é negativa para x < 10.

## Paridade: funções pares e ímpares

A **paridade** é uma simetria. Ela exige que o domínio seja simétrico: se x pertence a ele, −x também pertence.

- **Função par:** f(−x) = f(x) para todo x. O gráfico é simétrico em relação ao **eixo y**.
- **Função ímpar:** f(−x) = −f(x) para todo x. O gráfico é simétrico em relação à **origem**.

Se nenhuma das duas igualdades vale para todos os x, a função **não é par nem ímpar**. A única função que é par e ímpar ao mesmo tempo, num domínio simétrico, é a função nula f(x) = 0.

> [!resolvido] Testando a paridade
> Classifique f(x) = x⁴ − 2x², g(x) = x³ + 5x e h(x) = x² + x.
> f(−x) = (−x)⁴ − 2(−x)² = x⁴ − 2x² = f(x), logo f é par.
> g(−x) = (−x)³ + 5(−x) = −x³ − 5x = −g(x), logo g é ímpar.
> h(−x) = x² − x. Não é igual a h(x) = x² + x nem a −h(x) = −x² − x. Basta o ponto x = 1: h(1) = 2 e h(−1) = 0.
> Resposta: f é par, g é ímpar e h não é nem par nem ímpar.

Em polinômios, há um atalho: só expoentes pares (o termo constante conta como x⁰) indicam função par; só expoentes ímpares indicam função ímpar. A mistura dos dois tipos indica que não é nem uma coisa nem outra.

```grafico Função par x² e função ímpar x³
{"tipo": "funcao", "titulo": "Simetrias", "eixoX": "x", "eixoY": "y", "dominio": [-2, 2], "funcoes": [{"expr": "x**2", "rotulo": "par: x²"}, {"expr": "x**3", "rotulo": "ímpar: x³"}], "pontos": [{"x": -1, "y": 1, "rotulo": "(−1, 1)"}, {"x": -1, "y": -1, "rotulo": "(−1, −1)"}]}
```

Se uma função ímpar está definida em zero, então f(0) = 0, pois f(0) = −f(0). A figura anterior mostra x³ passando pela origem.

> [!pegadinha] Par ou ímpar não é o contrário um do outro
> "Se f não é par, então é ímpar" é falso. A maior parte das funções não é nenhuma das duas.

## Função composta

Compor duas funções é aplicar uma depois da outra. Dadas f: A → B e g: B → C, a **composta** g∘f, lida "g composta com f", é a função de A em C definida por:

    (g∘f)(x) = g(f(x))

Primeiro se aplica f, a função de dentro, e depois g, a de fora. A ordem de leitura é da direita para a esquerda.

O esquema abaixo mostra o caminho do elemento x.

```mermaid Caminho de x na função composta g de f
flowchart LR
  A["x em A"] -- "aplica f" --> B["f(x) em B"]
  B -- "aplica g" --> C["g(f(x)) em C"]
```

Numa frota, suponha que a distância percorrida em t horas seja d(t) = 60t quilômetros e que o consumo de combustível em d quilômetros seja c(d) = d/10 litros. A composta c(d(t)) = 60t/10 = 6t informa o consumo diretamente a partir do tempo.

> [!resolvido] Composta nas duas ordens
> Sejam f(x) = 2x + 3 e g(x) = x² − 1. Calcule g(f(x)) e f(g(x)).
> Para g(f(x)), trocamos o x de g pela expressão de f: (2x + 3)² − 1 = 4x² + 12x + 9 − 1 = 4x² + 12x + 8.
> Para f(g(x)), trocamos o x de f pela expressão de g: 2(x² − 1) + 3 = 2x² + 1.
> As duas expressões são diferentes. Em x = 1, a primeira vale 24 e a segunda vale 3.

A composição, em geral, **não é comutativa**: f∘g ≠ g∘f. Pode haver coincidência em casos particulares, mas nunca por regra.

Para calcular um número, não é preciso achar a expressão geral. Em f(g(2)), com as funções acima, calcula-se g(2) = 3 e depois f(3) = 9.

### Composta de uma função com ela mesma

A notação f(f(x)) significa aplicar f duas vezes. Se f(x) = 5 − 2x, então f(f(x)) = 5 − 2(5 − 2x) = 4x − 5. Repare que o sinal negativo do coeficiente apareceu duas vezes e virou positivo.

### Descobrindo uma das funções

Às vezes se conhece a composta e uma das funções, e se pede a outra.

> [!resolvido] Achando a função de dentro
> Sabe-se que g(x) = 3x − 1 e que g(f(x)) = 6x + 5. Encontre f(x).
> Aplicando g à expressão desconhecida: 3 · f(x) − 1 = 6x + 5.
> Isolando: 3 · f(x) = 6x + 6 e f(x) = 2x + 2.
> Conferência: g(2x + 2) = 6x + 6 − 1 = 6x + 5.
> Resposta: f(x) = 2x + 2.

Quando se conhece a função de dentro, como em f(x + 2) = x², faz-se a troca t = x + 2. Então x = t − 2 e f(t) = (t − 2)². Voltando à variável x: f(x) = x² − 4x + 4.

> [!atencao] Domínio da composta
> Em g(f(x)), x precisa estar no domínio de f e o valor f(x) precisa estar no domínio de g. Se f(x) = x − 3 e g(x) = √x, então g(f(x)) = √(x − 3) só existe para x ≥ 3.

## Função inversa

A **função inversa** f⁻¹ desfaz o que f faz. Se f leva a em b, f⁻¹ leva b de volta a a:

    f(a) = b  equivale a  f⁻¹(b) = a

Dizemos que f é **invertível** quando tem inversa, e só existe inversa se f for **bijetora**, isto é, injetora e sobrejetora simultaneamente. Se f não for injetora, um mesmo b viria de dois valores, e a volta não seria função. Se não for sobrejetora, algum b ficaria sem par na volta. O domínio de f⁻¹ é o contradomínio de f, e o contradomínio de f⁻¹ é o domínio de f.

As composições de uma função com sua inversa devolvem o ponto de partida:

    f⁻¹(f(x)) = x     e     f(f⁻¹(x)) = x

> [!pegadinha] O expoente −1 não é fração
> f⁻¹(x) não significa 1/f(x). Para f(x) = x + 4, a inversa é x − 4, enquanto 1/f(x) = 1/(x + 4).

### Passo a passo para obter a inversa

1. Escreva y = f(x).
2. Troque x e y de lugar.
3. Isole y.
4. Escreva y como f⁻¹(x) e confira o domínio.

> [!resolvido] Inversa de uma função fracionária
> Determine a inversa de f(x) = (x + 1)/(x − 2), definida para x ≠ 2.
> Trocando as variáveis: x = (y + 1)/(y − 2).
> Multiplicando: x(y − 2) = y + 1, ou seja, xy − 2x = y + 1.
> Reunindo y: xy − y = 2x + 1 e y(x − 1) = 2x + 1.
> Logo f⁻¹(x) = (2x + 1)/(x − 1), para x ≠ 1.
> Conferência: f(3) = 4 e f⁻¹(4) = 9/3 = 3.

Quando se pede apenas um valor, há um atalho. Para saber f⁻¹(10) com f(x) = 3x − 5, resolva f(x) = 10: 3x = 15 e x = 5. Não é preciso montar a expressão da inversa.

Algumas funções só têm inversa depois de restringir o domínio. A função x², com domínio e contradomínio em ℝ₊, é bijetora, e a inversa é √x.

### Gráfico da inversa

Se (a, b) está no gráfico de f, então (b, a) está no gráfico de f⁻¹. Por isso os dois gráficos são **simétricos em relação à reta y = x**, a bissetriz dos quadrantes ímpares.

```grafico Uma função, sua inversa e a reta y = x
{"tipo": "funcao", "titulo": "f(x) = 2x − 4 e sua inversa", "eixoX": "x", "eixoY": "y", "dominio": [-1, 6], "funcoes": [{"expr": "2*x - 4", "rotulo": "f(x)"}, {"expr": "(x + 4)/2", "rotulo": "inversa"}, {"expr": "x", "rotulo": "y = x"}], "pontos": [{"x": 4, "y": 4, "rotulo": "(4, 4)"}]}
```

No gráfico, a reta f(x) = 2x − 4 e a inversa (x + 4)/2 se encontram em (4, 4), que está sobre y = x. Como a função é crescente, ela e a inversa só se cruzam sobre essa reta. A inversa de uma função crescente também é crescente.

## Mapa da seção

A tabela a seguir reúne os testes de cada classificação.

| Propriedade | Teste algébrico | Teste no gráfico |
| --- | --- | --- |
| Injetora | f(a) = f(b) só se a = b | Horizontal corta no máximo uma vez |
| Sobrejetora | Im(f) = contradomínio | Toda altura do contradomínio é atingida |
| Par | f(−x) = f(x) | Simetria no eixo y |
| Ímpar | f(−x) = −f(x) | Simetria na origem |
| Composta | g(f(x)), de dentro para fora | Não se lê direto no gráfico |
| Inversa | Trocar x e y | Espelho em y = x |

### Para fixar

- Injetora não repete imagem; sobrejetora tem imagem igual ao contradomínio; bijetora reúne as duas.
- Reta vertical testa se é função, e reta horizontal testa injetividade.
- Função estritamente crescente ou decrescente é injetora.
- Função par é simétrica ao eixo y, e função ímpar é simétrica à origem; ambas exigem domínio simétrico.
- Em g(f(x)) aplica-se f primeiro; a composição em geral não é comutativa.
- Só funções bijetoras têm inversa.
- f⁻¹(x) não é 1/f(x).
- Os gráficos de f e de f⁻¹ são simétricos em relação à reta y = x.
