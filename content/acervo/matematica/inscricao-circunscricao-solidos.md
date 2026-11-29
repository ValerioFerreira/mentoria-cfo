---
id: "matematica/inscricao-circunscricao-solidos"
titulo: "Inscrição e circunscrição de sólidos"
objetivo: "Relacionar as medidas de esferas, cubos, cilindros, cones e pirâmides inscritos e circunscritos usando cortes planos."
materias: ["matematica"]
base: [{"aula": "matematica/a16", "paginas": "43-56"}]
edital: ["geral:2.3"]
prerequisitos: ["matematica/corpos-redondos", "matematica/piramides"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.7 Volume and Surface Area — https://openstax.org/books/contemporary-mathematics/pages/10-7-volume-and-surface-area — consultado em 2026-11-25"]
notas: "11 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método."
---
Uma bola dentro de uma caixa justa, um globo que envolve um cubo, uma esfera apoiada no interior de um funil. Nesses problemas um sólido está encaixado em outro, e o que falta é uma medida ligando os dois. O método é sempre o mesmo: escolher um corte plano que mostre o contato, reconhecer um triângulo retângulo ou semelhante e escrever a relação.

> [!objetivos]
> - Diferenciar sólido inscrito de sólido circunscrito.
> - Relacionar esfera e cubo, esfera e cilindro, esfera e cone.
> - Relacionar esfera e pirâmide e encaixes entre cubo e cilindro.
> - Comparar volumes e áreas dos sólidos encaixados.

## Como atacar o problema

Um sólido está **inscrito** em outro quando fica dentro dele com o maior contato próprio do encaixe. A esfera inscrita **tangencia as faces** (ou a superfície) do sólido externo, que é **circunscrito** a ela. Um poliedro inscrito numa esfera tem todos os **vértices** na superfície esférica.

O quadro mostra a pergunta que define a relação.

| Encaixe | Onde há contato | Medida que se iguala |
| --- | --- | --- |
| Esfera dentro do cubo | centro das faces | diâmetro = aresta |
| Cubo dentro da esfera | vértices | diâmetro = diagonal do cubo |
| Esfera dentro do cilindro equilátero | bases e lateral | diâmetro = altura |
| Cilindro dentro da esfera | bordas das bases | diâmetro = diagonal da seção |

Depois, siga quatro passos: desenhe o corte pelo centro, marque o raio, ache o triângulo e só então calcule o volume ou a área pedidos.

## Esfera e cubo

Na esfera **inscrita** no cubo de aresta a, os pontos de contato são os centros das faces opostas. A distância entre eles é a aresta:

    2R = a

Na esfera **circunscrita**, os vértices do cubo estão na superfície. O maior segmento do cubo, a diagonal a√3, é o diâmetro:

    2R = a·√3

Há ainda a esfera tangente às doze arestas, cujo diâmetro é a diagonal de uma face, a√2.

> [!resolvido] Bola na caixa
> **Enunciado:** uma esfera está inscrita numa caixa cúbica de 20 cm de aresta. Que volume da caixa fica vazio? Use π = 3.
>
> **Raio:** 10 cm. **Esfera:** 4 · 3 · 1.000/3 = 4.000 cm³.
>
> **Caixa:** 8.000 cm³. **Vazio:** 4.000 cm³.

> [!resolvido] Cubo no globo
> **Enunciado:** qual é o volume do maior cubo que cabe numa esfera de raio √3?
>
> **Diagonal:** a√3 = 2√3, logo a = 2. **Volume:** 8.

Para o mesmo cubo, o raio circunscrito é √3 vezes o inscrito. Por isso, os volumes das duas esferas ficam na razão (√3)³ = 3√3.

> [!pegadinha] Face ou cubo
> A diagonal da face é a√2; a do cubo é a√3. Na esfera circunscrita vale a do cubo.

## Esfera e cilindro

Uma esfera só se inscreve num cilindro tocando as duas bases e a lateral se ele for **equilátero**: raio da base R e altura 2R. Nesse encaixe valem duas razões clássicas:

    volume da esfera / volume do cilindro = 2/3
    área da esfera / área total do cilindro = 2/3

De fato, o cilindro mede 2πR³ de volume, e a esfera, 4πR³/3. A área lateral do cilindro, 4πR², iguala a área da esfera.

Na esfera **circunscrita** a um cilindro de raio r e altura h, o corte pelo eixo dá um retângulo inscrito num círculo. A diagonal é o diâmetro:

    (2R)² = (2r)² + h²

> [!resolvido] Cilindro dentro da esfera
> **Enunciado:** um cilindro de raio 3 e altura 8 está inscrito numa esfera. Qual é o raio da esfera?
>
> **Retângulo:** lados 6 e 8, diagonal 10. **Raio:** 5.

> [!resolvido] Três bolas num tubo
> **Enunciado:** três bolas iguais ocupam exatamente um tubo cilíndrico, encostadas nas paredes e nas tampas. Que fração do tubo elas preenchem?
>
> **Dados:** altura 6R. **Tubo:** 6πR³. **Bolas:** 3 · 4πR³/3 = 4πR³.
>
> **Fração:** 4/6 = 2/3.

## Cubo e cilindro

No cubo inscrito no cilindro, os vértices ficam nas bordas das bases: a diagonal da face é o diâmetro, a√2 = 2r, e a altura é a. No cilindro inscrito no cubo, r = a/2 e h = a.

> [!resolvido] Viga cúbica
> **Enunciado:** do maior modo possível, corta-se um cubo de um cilindro de raio 5√2 e altura suficiente. Qual é a aresta?
>
> **Diagonal da face:** a√2 = 10√2, logo a = 10.

Nos dois casos, vale comparar o espaço ocupado. Um cubo inscrito num cilindro justo, de altura igual à aresta, ocupa a³ de um total de πa³/2, ou seja, 2/π do cilindro, cerca de 64%. Já o cilindro inscrito no cubo ocupa π/4 do cubo, perto de 78%. A conta transversal é a mesma de um quadrado inscrito ou circunscrito num círculo, pois a altura é comum aos dois sólidos e se cancela na razão.

Quando a questão traz sólidos diferentes dos vistos aqui, como um prisma dentro de um cilindro ou um cone dentro de um cubo, o raciocínio não muda. Visualize o corte que contém as duas dimensões envolvidas, identifique o que o contato iguala e só depois calcule o volume ocupado ou o que sobra.

> [!resolvido] Cone no cubo
> **Enunciado:** do maior cone que cabe num cubo de aresta 6, qual é o volume? Use π = 3.
>
> **Contato:** a base é o círculo inscrito numa face, r = 3, e a altura é a aresta, 6.
>
> **Volume:** 3 · 9 · 6/3 = 54, um quarto do volume do cubo, 216.

## Esfera e cone

O corte pelo eixo do cone com a esfera inscrita é um triângulo isósceles com um círculo inscrito. Com raio da base r, altura H e geratriz g, a semelhança entre o triângulo do vértice ao ponto de tangência e a metade da seção dá:

    R/r = (H − R)/g     ou     R = r·H/(r + g)

> [!resolvido] Esfera no funil
> **Enunciado:** uma esfera está inscrita num cone de raio 5 e altura 12. Qual é o raio?
>
> **Geratriz:** 13. **Raio:** 5 · 12/(5 + 13) = 60/18 = 10/3.

Na esfera **circunscrita** ao cone, o centro está no eixo, a H − R da base, e vale R² = r² + (H − R)².

> [!resolvido] Cone dentro da esfera
> **Enunciado:** um cone de raio 6 e altura 12 está inscrito numa esfera. Qual é o raio?
>
> **Equação:** R² = 36 + (12 − R)². Desenvolvendo, 24R = 180 e R = 7,5.

No cone **equilátero**, de altura H, o raio inscrito é H/3 e o circunscrito, 2H/3.

## Esfera e pirâmide

Na pirâmide regular, corte pelo vértice e pelos apótemas de duas faces opostas, quando a base tem número par de lados. Aparece um triângulo de base 2m (m é o apótema da base) e lados g. A fórmula repete a do cone, com m no lugar de r:

    R = m·H/(m + g)

Para qualquer poliedro circunscrito a uma esfera, vale também R = 3·V/área total, pois o sólido se divide em pirâmides de altura R com vértice no centro.

> [!resolvido] Esfera numa pirâmide
> **Enunciado:** uma pirâmide regular de base quadrada de lado 6 e altura 4 tem uma esfera inscrita. Qual é o raio?
>
> **Apótemas:** m = 3 e g = 5. **Raio:** 3 · 4/8 = 1,5.
>
> **Conferência:** V = 48 e área total 96, e 3 · 48/96 = 1,5.

No tetraedro regular de altura H, o raio inscrito é H/4 e o circunscrito, 3H/4.

> [!bizu] Contato manda
> Toca faces: use o raio inscrito. Toca vértices: use o raio circunscrito.

## Mapa da seção

A tabela resume as relações.

| Par | Relação |
| --- | --- |
| esfera no cubo | 2R = a |
| esfera em volta do cubo | 2R = a√3 |
| cilindro na esfera | (2R)² = (2r)² + h² |
| esfera no cone | R = rH/(r + g) |
| poliedro e esfera inscrita | R = 3V/área |

### Para fixar

- A esfera inscrita toca faces; o poliedro inscrito toca a esfera pelos vértices.
- No cubo, o diâmetro inscrito é a aresta e o circunscrito é a√3.
- A esfera ocupa 2/3 do cilindro equilátero que a envolve.
- Cilindro inscrito: a diagonal da seção é o diâmetro da esfera.
- Cubo no cilindro: a diagonal da face é o diâmetro.
- Esfera no cone: R = rH/(r + g).
- No tetraedro regular, os raios são H/4 e 3H/4.
