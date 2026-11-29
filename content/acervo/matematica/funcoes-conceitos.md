---
id: "matematica/funcoes-conceitos"
titulo: "Plano cartesiano, relações e conceito de função"
objetivo: "Reconhecer quando uma relação é função e determinar domínio, imagem e gráfico a partir da lei, de diagramas ou do plano cartesiano."
materias: ["matematica"]
base: [{"aula": "matematica/a09", "paginas": "3-30"}]
edital: ["geral:5.1", "geral:4.1", "geral:4.5", "pcpe:6"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-12"
fontes: ["OpenStax, Algebra and Trigonometry 2e, Key Concepts do capítulo 3 — https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-key-concepts — consultado em 2026-11-25"]
notas: "Tamanho entre 50% e 60% da referência: a base é repetitiva e dominada por questões resolvidas; todos os tópicos têm explicação, exemplo e cuidados."
---
Uma função é uma regra que liga cada valor de entrada a um único valor de saída. O preço de um abastecimento depende dos litros, o tempo de um deslocamento depende da distância, e o volume de água gasto num combate a incêndio depende dos minutos de bombeamento.

Nas provas, o assunto aparece de forma direta, com perguntas sobre domínio, imagem, gráficos e diagramas. Aparece também como base para funções do primeiro grau, quadráticas, exponenciais e logarítmicas.

> [!objetivos]
> - Localizar pontos no plano cartesiano e identificar quadrantes e eixos.
> - Montar o produto cartesiano de dois conjuntos e contar as relações possíveis.
> - Decidir se uma relação é função, por diagrama, por pares ordenados ou por gráfico.
> - Determinar domínio, contradomínio e imagem, inclusive quando há frações e raízes.
> - Ler informações em gráficos, como raízes, sinal, crescimento e valores de função.

## Par ordenado e plano cartesiano

Um **par ordenado** (a, b) é um par em que a posição importa. O primeiro número é a **abscissa** e o segundo é a **ordenada**. Por isso (2, 5) e (5, 2) são pares diferentes, enquanto os conjuntos {2, 5} e {5, 2} são iguais.

Dois pares ordenados são iguais somente quando as abscissas coincidem e as ordenadas coincidem:

    (a, b) = (c, d)  exatamente quando  a = c  e  b = d

> [!resolvido] Igualdade de pares ordenados
> Encontre x e y para que (2x − 1, y + 4) = (7, 10).
> Igualamos as abscissas: 2x − 1 = 7, logo 2x = 8 e x = 4.
> Igualamos as ordenadas: y + 4 = 10, logo y = 6.
> Resposta: x = 4 e y = 6.

O **plano cartesiano** é formado por duas retas numéricas perpendiculares que se cruzam na **origem** O = (0, 0). A reta horizontal é o **eixo das abscissas** (eixo x). A reta vertical é o **eixo das ordenadas** (eixo y). Cada par ordenado corresponde a exatamente um ponto do plano, e cada ponto corresponde a um par.

Os dois eixos dividem o plano em quatro **quadrantes**, numerados no sentido anti-horário a partir da região de sinais positivos. O esquema abaixo mostra a numeração e os sinais de cada região.

```svg Quadrantes do plano cartesiano e sinais das coordenadas
<svg viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="600" height="400" fill="#ffffff"/>
<line x1="60" y1="200" x2="540" y2="200" stroke="#0e1b2e" stroke-width="2"/>
<line x1="300" y1="30" x2="300" y2="370" stroke="#0e1b2e" stroke-width="2"/>
<polygon points="540,194 556,200 540,206" fill="#0e1b2e"/>
<polygon points="294,30 300,14 306,30" fill="#0e1b2e"/>
<text x="552" y="222" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">x</text>
<text x="314" y="24" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">y</text>
<text x="420" y="100" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#2563eb">1º quadrante (+, +)</text>
<text x="180" y="100" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#7c3aed">2º quadrante (−, +)</text>
<text x="180" y="310" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d9640f">3º quadrante (−, −)</text>
<text x="420" y="310" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#059669">4º quadrante (+, −)</text>
<circle cx="300" cy="200" r="4" fill="#d4301f"/>
<text x="286" y="220" text-anchor="end" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">O (0, 0)</text>
</svg>
```

Os pontos que ficam **sobre os eixos** não pertencem a quadrante algum:

- se y = 0, o ponto está no eixo x, como (4, 0) ou (−3, 0);
- se x = 0, o ponto está no eixo y, como (0, 7) ou (0, −2);
- se x = 0 e y = 0, o ponto é a própria origem.

> [!pegadinha] Ponto no eixo não está em quadrante
> Um item pode afirmar que o ponto (0, 5) pertence ao 1º quadrante. É falso. Ele está sobre o eixo y, e os eixos são as fronteiras que separam os quadrantes.

O sinal das coordenadas permite localizar um ponto sem desenhar. Suponha que uma equipe marque sua posição em um mapa quadriculado, com o escritório na origem. O ponto (−3, 2) indica três unidades para oeste e duas para norte, portanto no 2º quadrante.

## Produto cartesiano

O **produto cartesiano** de A por B, escrito A × B, é o conjunto de todos os pares ordenados em que o primeiro elemento vem de A e o segundo vem de B:

    A × B = {(x, y) | x ∈ A e y ∈ B}

Se uma viatura pode sair com o motorista do conjunto M = {Ana, Beto} e o chefe do conjunto C = {Caio, Duda, Eva}, os pares possíveis formam M × C. Cada par é uma combinação de motorista e chefe. A contagem segue o princípio multiplicativo:

    n(A × B) = n(A) · n(B)

No exemplo, há 2 · 3 = 6 pares. A tabela abaixo organiza o produto cartesiano de A = {1, 2} por B = {3, 4, 5}, com A nas linhas e B nas colunas.

| A × B | 3 | 4 | 5 |
| --- | --- | --- | --- |
| 1 | (1, 3) | (1, 4) | (1, 5) |
| 2 | (2, 3) | (2, 4) | (2, 5) |

Há três propriedades que as provas costumam explorar:

- em geral, **A × B ≠ B × A**, pois a ordem dos pares se inverte; a igualdade ocorre quando A = B ou quando um dos conjuntos é vazio;
- n(A × B) = n(B × A), porque a quantidade de pares é a mesma;
- se A ou B for o conjunto vazio, o produto cartesiano também é vazio.

### Produto cartesiano de intervalos

Quando os conjuntos são infinitos, o produto cartesiano vira uma região do plano. Para A = [1, 4] e B = [2, 3], todos os pares com 1 ≤ x ≤ 4 e 2 ≤ y ≤ 3 formam um **retângulo cheio**, com as bordas incluídas. Basta marcar os quatro cantos, (1, 2), (1, 3), (4, 2) e (4, 3), e pintar o interior.

Se um dos intervalos for aberto, as bordas correspondentes ficam de fora. Se um conjunto for finito e o outro um intervalo, o resultado são segmentos de reta separados. Por exemplo, {1, 2} × [0, 3] é formado por dois segmentos verticais, nas retas x = 1 e x = 2.

Na representação gráfica, o primeiro conjunto (A) vai para o eixo x e o segundo (B) vai para o eixo y.

## Relações entre conjuntos

Uma **relação binária** de A em B é qualquer subconjunto de A × B. Em palavras simples, é uma escolha de alguns pares, ou de todos eles, ou de nenhum.

Considere A = {1, 2, 3} e B = {2, 4, 6}. A regra "y é o dobro de x" seleciona os pares (1, 2), (2, 4) e (3, 6). Esse conjunto é uma relação de A em B. Já o conjunto {(1, 2), (5, 4)} não é relação de A em B, porque 5 não pertence a A.

O **diagrama de flechas** representa a relação desenhando A à esquerda e B à direita, com uma flecha para cada par. A flecha sai do elemento de A (conjunto de partida) e chega ao elemento de B (conjunto de chegada).

### Quantas relações existem

Cada relação é um subconjunto de A × B. Um conjunto com k elementos tem 2ᵏ subconjuntos. Logo:

    número de relações de A em B = 2^(n(A) · n(B))

Entre essas relações está a **relação vazia**, que não contém par algum. Quando o enunciado pede relações **não vazias**, subtraímos 1.

> [!resolvido] Contagem de relações não vazias
> O conjunto P tem 3 elementos e o conjunto Q tem 2 elementos. Quantas relações não vazias de P em Q existem?
> Primeiro, n(P × Q) = 3 · 2 = 6 pares.
> Depois, o total de relações é 2⁶ = 64.
> Retirando a relação vazia, restam 64 − 1 = 63.
> Resposta: 63 relações não vazias.

## O que é uma função

Uma **função** de A em B é uma relação em que **todo** elemento de A tem **exatamente um** correspondente em B. Escrevemos f: A → B. O conjunto A é o **domínio**, o conjunto B é o **contradomínio**, e o elemento de B ligado a x é a **imagem** de x, escrita f(x), lida "f de x".

Há duas condições, e as duas precisam valer ao mesmo tempo:

1. **Nenhum elemento do domínio pode ficar sem flecha.** Todo x de A tem imagem.
2. **Nenhum elemento do domínio pode ter duas flechas.** A imagem de cada x é única.

O contrário é permitido. Pode sobrar elemento no contradomínio, e dois elementos do domínio podem ter a mesma imagem.

O quadro abaixo compara quatro situações para A = {a, b, c} e B = {1, 2, 3}.

| Pares da relação | É função? | Motivo |
| --- | --- | --- |
| (a, 1), (b, 2), (c, 3) | Sim | Cada elemento tem uma imagem |
| (a, 1), (b, 1), (c, 1) | Sim | Imagens repetidas são permitidas |
| (a, 1), (b, 2) | Não | O elemento c ficou sem imagem |
| (a, 1), (a, 2), (b, 3), (c, 3) | Não | O elemento a tem duas imagens |

O esquema abaixo resume o teste que se aplica a qualquer relação.

```mermaid Teste para saber se uma relação de A em B é função
flowchart TD
  R["Relação de A em B"] --> Q1{"Todo x de A tem par?"}
  Q1 -- "Não" --> N["Não é função"]
  Q1 -- "Sim" --> Q2{"Algum x tem dois pares?"}
  Q2 -- "Sim" --> N
  Q2 -- "Não" --> F["É função de A em B"]
```

> [!pegadinha] Quem pode sobrar
> A sobra proibida é no conjunto de partida. Um item que diz "não é função, porque o número 8 de B não recebe flecha" está errado. Elementos do contradomínio podem ficar sem flecha.

Um cadastro funciona como função quando cada servidor tem uma única matrícula: a regra "servidor → matrícula" atribui a cada pessoa um só número. Já a regra "servidor → telefone" pode falhar, se alguém tiver dois telefones ou nenhum.

## Domínio, contradomínio, imagem e lei de formação

O **conjunto imagem** Im(f) reúne apenas os elementos do contradomínio que realmente recebem flecha. Por isso a imagem está sempre contida no contradomínio:

    Im(f) ⊂ B

A imagem pode ser igual ao contradomínio, mas não precisa. Se f: {1, 2, 3} → {2, 4, 6, 8, 10} é dada por f(x) = 2x, então o domínio é {1, 2, 3}, o contradomínio é {2, 4, 6, 8, 10} e a imagem é {2, 4, 6}.

A **lei de formação** (ou lei de correspondência) é a regra que calcula a imagem. Uma função fica definida por três coisas: domínio, contradomínio e lei. Duas funções com a mesma lei e domínios diferentes são funções diferentes.

Para achar a imagem de um número, substituímos x pelo número em toda a expressão, com parênteses para não errar o sinal.

> [!resolvido] Calculando valores da função
> Dada f(x) = x² − 3x + 4, calcule f(2), f(−1) e f(a + 1).
> f(2) = 2² − 3 · 2 + 4 = 4 − 6 + 4 = 2.
> f(−1) = (−1)² − 3 · (−1) + 4 = 1 + 3 + 4 = 8.
> f(a + 1) = (a + 1)² − 3(a + 1) + 4 = a² + 2a + 1 − 3a − 3 + 4 = a² − a + 2.
> Resposta: 2, 8 e a² − a + 2.

O caminho inverso também é pedido: dada a imagem, achar o elemento. Se f(x) = 4x − 5 e queremos f(x) = 19, resolvemos 4x − 5 = 19 e obtemos x = 6.

> [!resolvido] Função definida por partes
> Uma taxa de armazenamento é f(t) = 40, se 0 < t ≤ 5, e f(t) = 40 + 6(t − 5), se t > 5, com t em dias. Quanto se paga por 3 dias e por 9 dias?
> Para t = 3, vale a primeira sentença: f(3) = 40.
> Para t = 9, vale a segunda: f(9) = 40 + 6 · 4 = 64.
> Resposta: R$ 40 e R$ 64.

Em funções **definidas por partes**, o primeiro passo é sempre descobrir em que intervalo o valor de x se encaixa. Só depois se aplica a fórmula daquele trecho.

Cuidado com a notação: f(x) é o valor da função no ponto x, e f é a função inteira. Em f(x + 2), substituímos o x da lei por (x + 2), o que não é o mesmo que f(x) + 2. Para f(x) = x², temos f(x + 2) = x² + 4x + 4, enquanto f(x) + 2 = x² + 2.

## Domínio de funções dadas por fórmula

Quando o enunciado só dá a lei, o domínio é o **maior conjunto de números reais** para o qual a expressão tem resultado real. Nas funções mais cobradas, as restrições são as da tabela a seguir.

| Presença na fórmula | Condição | Exemplo |
| --- | --- | --- |
| Denominador com x | denominador ≠ 0 | f(x) = 5/(x − 2): x ≠ 2 |
| Raiz de índice par com x | radicando ≥ 0 | f(x) = √(x + 6): x ≥ −6 |
| Raiz par no denominador | radicando > 0 | f(x) = 1/√(x − 1): x > 1 |
| Raiz de índice ímpar | nenhuma restrição | f(x) = ∛(x − 4): todo real |
| Polinômio | nenhuma restrição | f(x) = x³ − x: todo real |

Há ainda a restrição dos logaritmos, que exigem logaritmando positivo e base positiva e diferente de 1.

Quando mais de uma restrição aparece, o domínio é a **interseção** das condições: x precisa satisfazer todas.

> [!resolvido] Raiz e fração juntas
> Determine o domínio de g(x) = √(8 − 2x)/(x + 1).
> A raiz exige 8 − 2x ≥ 0, logo −2x ≥ −8 e x ≤ 4. Ao dividir por número negativo, o sinal da desigualdade se inverte.
> O denominador exige x + 1 ≠ 0, logo x ≠ −1.
> Juntando as condições, D = {x ∈ ℝ | x ≤ 4 e x ≠ −1}.
> Resposta: todos os reais menores ou iguais a 4, exceto −1.

Nas **funções racionais**, aquelas dadas por um quociente de polinômios, o domínio retira todos os zeros do denominador. Em h(x) = (x + 1)/(x² − 9), o denominador zera em x = 3 e x = −3. Então D = ℝ − {−3, 3}.

Mesmo que um fator se cancele, o ponto excluído continua fora. A expressão (x² − 1)/(x − 1) vale x + 1 para x ≠ 1, mas não está definida em x = 1.

> [!pegadinha] Simplificar não amplia o domínio
> Calcule o domínio antes de simplificar. Cancelar o fator (x − 1) esconde a restrição x ≠ 1, e a banca oferece "todos os reais" como alternativa errada.

Em problemas reais, o contexto também restringe o domínio. Se q(n) é o gasto com n refeições, n precisa ser um número natural. Se A(l) é a área de um canteiro de lado l, só interessa l > 0.

## Gráfico de uma função

O **gráfico** de f é o conjunto dos pontos (x, f(x)) do plano, com x no domínio. Quando o domínio é finito, o gráfico são pontos isolados. Quando o domínio é um intervalo, os pontos formam uma curva.

Para esboçar um gráfico, monta-se uma tabela de valores. A tabela abaixo calcula f(x) = x + 1 em cinco pontos.

| x | −2 | −1 | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- |
| f(x) | −1 | 0 | 1 | 2 | 3 |

O gráfico correspondente é uma reta, mostrada na figura seguinte, com os pontos em que ela corta os eixos.

```grafico Gráfico da função f(x) = x + 1
{"tipo": "funcao", "titulo": "f(x) = x + 1", "eixoX": "x", "eixoY": "f(x)", "dominio": [-3, 3], "funcoes": [{"expr": "x + 1", "rotulo": "f(x)"}], "pontos": [{"x": -1, "y": 0, "rotulo": "(−1, 0)"}, {"x": 0, "y": 1, "rotulo": "(0, 1)"}]}
```

### Teste da reta vertical

Como cada x tem uma única imagem, uma reta vertical pode cortar o gráfico de uma função **no máximo uma vez**. Se alguma reta vertical o cortar em dois pontos ou mais, a curva não é gráfico de função de x. Uma circunferência falha no teste. Uma parábola com eixo vertical passa. Uma parábola "deitada", com eixo horizontal, falha.

```grafico Parábola com eixo vertical passa no teste da reta vertical
{"tipo": "funcao", "titulo": "g(x) = x² − 4", "eixoX": "x", "eixoY": "g(x)", "dominio": [-3, 3], "funcoes": [{"expr": "x**2 - 4", "rotulo": "g(x)"}], "pontos": [{"x": -2, "y": 0, "rotulo": "raiz"}, {"x": 2, "y": 0, "rotulo": "raiz"}, {"x": 0, "y": -4, "rotulo": "mínimo"}]}
```

A figura acima mostra g(x) = x² − 4. Retas verticais a tocam em um só ponto, mas retas horizontais podem tocá-la em dois. O teste da vertical decide se é função. A reta horizontal só diz se há imagens repetidas.

> [!pegadinha] Vertical, não horizontal
> Cortar o gráfico duas vezes numa reta horizontal não impede que a curva seja função. O que impede é cortar duas vezes numa reta vertical.

### O que o gráfico informa

Muitas questões não pedem a fórmula. Pedem a leitura da curva. Os elementos principais são:

- **domínio:** a projeção do gráfico sobre o eixo x;
- **imagem:** a projeção sobre o eixo y;
- **zeros (raízes):** abscissas em que o gráfico corta o eixo x, isto é, f(x) = 0;
- **intercepto vertical:** o ponto (0, f(0)), quando 0 está no domínio;
- **sinal:** f(x) > 0 onde a curva está acima do eixo x, e f(x) < 0 onde está abaixo;
- **crescimento:** f cresce quando, ao andar para a direita, a curva sobe, e decresce quando desce;
- **máximo e mínimo:** o maior e o menor valor de f(x) no intervalo observado.

Uma bola cheia na extremidade de um trecho indica que o ponto pertence ao gráfico. Uma bola vazia indica que não pertence. Essa convenção define se o intervalo do domínio é fechado ou aberto.

> [!resolvido] Lendo um gráfico por pontos
> O gráfico de f, definida em [−2, 4], liga em linha reta os pontos (−2, −3), (1, 3) e (4, 0). Qual é o domínio, a imagem e o número de raízes?
> O domínio é o intervalo percorrido no eixo x: [−2, 4].
> Os valores de y vão de −3 até 3, então Im(f) = [−3, 3].
> No primeiro trecho, y sai de −3 e chega a 3, logo cruza o eixo x uma vez, em x = −0,5.
> No segundo trecho, y desce de 3 a 0 e toca o eixo x só em x = 4.
> Resposta: D = [−2, 4], Im = [−3, 3] e duas raízes, −0,5 e 4.

Um gráfico que sobe de uma ponta à outra descreve uma grandeza que aumenta, como o total de litros bombeados ao longo do tempo. Um patamar horizontal indica uma fase em que a grandeza não se altera, como uma bomba desligada.

> [!bizu] Eixos e papéis
> Domínio se lê deitado (eixo x). Imagem se lê em pé (eixo y).

## Funções como modelos de situações

Muitos problemas pedem que o candidato escreva a lei antes de calcular. O método tem quatro passos:

1. identificar a grandeza de entrada e dar a ela um nome, como x ou t;
2. identificar a grandeza de saída, que depende da primeira;
3. escrever a conta que transforma uma na outra;
4. registrar quais valores de entrada fazem sentido na situação.

Considere um reservatório com 8000 litros que perde 350 litros por minuto durante um combate. Depois de t minutos, o volume é V(t) = 8000 − 350t. O tempo não pode ser negativo, e o volume também não. A segunda condição dá 8000 − 350t ≥ 0, ou t ≤ 160/7, cerca de 22,86 minutos. O domínio adotado é o intervalo [0, 160/7], e a imagem é [0, 8000].

Perceba que a fórmula 8000 − 350t aceita qualquer número real. É a situação que recorta o domínio. Fora desse intervalo, a conta até pode ser feita, mas deixa de descrever o reservatório.

> [!resolvido] Montando a lei a partir do enunciado
> Um serviço de reboque cobra R$ 90 fixos e R$ 4 por quilômetro rodado. Escreva o preço como função da distância e diga quanto se paga por 35 km.
> A entrada é a distância d, em quilômetros, e a saída é o preço P.
> A parte fixa é 90, e a parte variável é 4d. Logo P(d) = 90 + 4d, com d ≥ 0.
> Para d = 35: P(35) = 90 + 4 · 35 = 90 + 140 = 230.
> Resposta: P(d) = 90 + 4d e o preço de 35 km é R$ 230.

Tabelas também definem funções. Se uma planilha mostra o efetivo de plantão em cada dia da semana, a regra "dia → número de servidores" é uma função, desde que cada dia apareça com um único valor. O domínio são os dias listados, e a imagem são os efetivos que aparecem, sem repetir números iguais.

A tabela abaixo mostra um exemplo de função dada apenas por uma lista de valores.

| Dia | Segunda | Terça | Quarta | Quinta |
| --- | --- | --- | --- | --- |
| Efetivo | 12 | 15 | 12 | 18 |

Nessa função, o domínio tem quatro elementos e a imagem é {12, 15, 18}, com apenas três. O valor 12 aparece em dois dias, o que é permitido.

## Mapa da seção

A tabela seguinte reúne os conceitos centrais e o que perguntar sobre cada um.

| Conceito | Ideia central | Cuidado |
| --- | --- | --- |
| Par ordenado | Posição importa | (a, b) ≠ (b, a) em geral |
| Produto cartesiano | n(A) · n(B) pares | A × B ≠ B × A em geral |
| Relação | Subconjunto de A × B | São 2^(n(A) · n(B)) |
| Função | Todo x, uma só imagem | Sobra permitida em B |
| Domínio por fórmula | Evitar divisão por zero e raiz par negativa | Interseção das condições |
| Gráfico | Pontos (x, f(x)) | Teste da reta vertical |

### Para fixar

- Em um par ordenado (a, b), a é a abscissa e b é a ordenada; a ordem importa.
- Pontos sobre os eixos não pertencem a quadrante algum.
- n(A × B) = n(A) · n(B), e há 2^(n(A) · n(B)) relações de A em B, incluindo a vazia.
- Função exige que todo elemento do domínio tenha uma única imagem.
- Elementos do contradomínio podem sobrar, e a imagem pode ser menor que o contradomínio.
- Denominador não pode ser zero, e radicando de índice par não pode ser negativo.
- Simplificar a expressão não devolve ao domínio um valor excluído.
- Um gráfico é de função de x quando nenhuma reta vertical o corta mais de uma vez.
