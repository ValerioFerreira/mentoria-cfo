---
id: "matematica/triangulos-congruencia-semelhanca"
titulo: "Triângulos: classificação, congruência e semelhança"
objetivo: "Classificar triângulos, calcular seus ângulos e usar critérios de congruência e de semelhança para achar medidas."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "27-37"}]
edital: ["geral:2.1", "geral:2.7", "pcpe:15"]
prerequisitos: ["matematica/geometria-ponto-reta-angulos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.3 Triangles — https://openstax.org/books/contemporary-mathematics/pages/10-3-triangles — consultado em 2026-11-25"]
notas: "10 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
O triângulo é o polígono mais simples e o mais usado para calcular medidas. Telhados, treliças de pontes e escadas apoiadas em paredes formam triângulos. As provas pedem a classificação, o valor de um ângulo ou, com muita frequência, um comprimento obtido por semelhança, como a altura de um prédio a partir da sua sombra.

> [!objetivos]
> - Classificar triângulos pelos lados e pelos ângulos.
> - Aplicar a soma dos ângulos internos e o teorema do ângulo externo.
> - Reconhecer os critérios de congruência.
> - Usar a semelhança para calcular lados, perímetros e áreas.

## Elementos e classificação

**Triângulo** é a figura formada por três segmentos que ligam três pontos não colineares. Tem três lados, três vértices e três ângulos internos. Costuma-se chamar de a o lado oposto ao vértice A, de b o oposto a B e de c o oposto a C.

### Condição de existência

Três medidas só servem de lados quando qualquer uma delas fica **abaixo da soma das outras** (e acima da diferença entre elas). Basta testar o maior lado: ele tem de ser menor que a soma dos demais. Com 3 m, 4 m e 8 m de barras não se monta um triângulo, pois 8 > 3 + 4. Se dois lados medem 5 e 9, o terceiro fica entre 4 e 14, sem incluir os extremos.

Em um mesmo triângulo, ao **maior lado** opõe-se o **maior ângulo**.

### Pelos lados e pelos ângulos

O quadro abaixo reúne as duas classificações.

| Critério | Tipo | Característica |
| --- | --- | --- |
| Lados | escaleno | três lados diferentes |
| Lados | isósceles | pelo menos dois lados iguais |
| Lados | equilátero | três lados iguais |
| Ângulos | acutângulo | três ângulos agudos |
| Ângulos | retângulo | um ângulo de 90° |
| Ângulos | obtusângulo | um ângulo obtuso |

No **isósceles**, os ângulos da base, opostos aos lados iguais, são iguais. No **equilátero**, os três ângulos medem 60°. Todo equilátero também é isósceles quando a definição usa "pelo menos dois"; algumas questões adotam "exatamente dois", então leia o enunciado.

> [!pegadinha] Acutângulo exige os três
> Todo triângulo tem pelo menos dois ângulos agudos. Só é acutângulo se os três forem agudos.

## Ângulos de um triângulo

A soma dos ângulos internos é sempre **180°**:

    α + β + γ = 180°

Basta traçar, por um vértice, a paralela ao lado oposto: os três ângulos se rearranjam formando um ângulo raso.

O **ângulo externo** é o formado por um lado e pelo prolongamento do lado vizinho. Ele é suplementar do interno do mesmo vértice e vale a **soma dos dois internos não adjacentes**. A soma dos três externos, um por vértice, é 360°.

> [!resolvido] Ângulo externo
> **Enunciado:** num triângulo, um ângulo externo mede 118° e um dos internos não adjacentes mede 47°. Quais são os outros dois ângulos internos?
>
> **Não adjacente:** 118 − 47 = 71°. **Adjacente:** 180 − 118 = 62°.
>
> **Conferência:** 47 + 71 + 62 = 180.

> [!resolvido] Triângulo isósceles
> **Enunciado:** o ângulo do vértice de um telhado isósceles mede 112°. Quanto medem os ângulos da base?
>
> **Cálculo:** 180 − 112 = 68, dividido por 2.
>
> **Resposta:** 34° cada.

## Congruência

Há **congruência** quando um triângulo repete exatamente o outro: cada lado e cada ângulo tem um correspondente de mesma medida. Um pode ser cópia do outro girada ou refletida. Não é preciso comparar as seis medidas: bastam certos grupos de três, os **critérios**.

A tabela a seguir mostra o que precisa ser igual em cada critério.

| Critério | Dados iguais |
| --- | --- |
| LLL | os três lados |
| LAL | dois lados e o ângulo entre eles |
| ALA | dois ângulos e o lado entre eles |
| LAAo | um lado, um ângulo adjacente e o ângulo oposto |
| Cateto e hipotenusa | só em triângulos retângulos |

O critério LAAo também é escrito como AAL. Já **não** são critérios o caso de dois lados e um ângulo fora deles (LLA), que pode gerar dois triângulos diferentes, nem o de três ângulos (AAA), que garante apenas a forma.

> [!resolvido] Usando LAL
> **Enunciado:** os segmentos AC e BD se cortam no ponto M, que é o ponto médio de ambos. Se AB = 7 m, quanto mede CD?
>
> **Raciocínio:** MA = MC, MB = MD e os ângulos em M são opostos pelo vértice, logo iguais. Pelo caso LAL, os triângulos AMB e CMD são congruentes.
>
> **Resposta:** CD = AB = 7 m.

Esse recurso mede larguras inacessíveis, como a de um açude: constroem-se em terra os triângulos iguais e mede-se o lado correspondente.

## Semelhança

Dois triângulos são **semelhantes** quando têm os ângulos correspondentes iguais e os lados correspondentes **proporcionais**. A constante é a **razão de semelhança** k:

    a/a' = b/b' = c/c' = k

Um triângulo de lados 6, 8 e 10 é semelhante a um de 9, 12 e 15, com razão 2/3 do primeiro para o segundo.

### Critérios

- **AA:** dois ângulos iguais (o terceiro sai da soma 180°).
- **LAL:** dois lados proporcionais e o ângulo entre eles igual.
- **LLL:** três lados proporcionais.

A congruência é a semelhança de razão 1. Todo par de triângulos congruentes é semelhante, mas a recíproca é falsa. Todos os equiláteros são semelhantes entre si; dois isósceles só o são se um ângulo correspondente coincidir.

Uma reta **paralela a um lado**, que corta os outros dois, forma um triângulo semelhante ao original. É a figura mais cobrada.

> [!bizu] Ordene antes de dividir
> Escreva os vértices na ordem dos ângulos iguais (ABC semelhante a DEF). Assim AB corresponde a DE, BC a EF e AC a DF.

> [!resolvido] Altura pela sombra
> **Enunciado:** no mesmo instante, uma estaca de 1,5 m projeta sombra de 2 m, e uma torre de treinamento projeta sombra de 24 m. Qual é a altura da torre?
>
> **Raciocínio:** os raios solares são paralelos, e estaca e torre são verticais. Os triângulos são semelhantes por AA.
>
> **Proporção:** h/24 = 1,5/2, logo h = 24 · 0,75 = 18 m.

> [!resolvido] Paralela a um lado
> **Enunciado:** no triângulo ABC, D está em AB e E em AC, com DE paralelo a BC. Se AD = 4, DB = 6 e DE = 5, quanto mede BC?
>
> **Razão:** AD/AB = 4/10. Atenção: o lado do triângulo grande é AB = AD + DB.
>
> **Cálculo:** 5/BC = 4/10, logo BC = 12,5.

> [!pegadinha] Parte não é lado
> AD/DB compara pedaços de um lado e não vale para DE/BC. Na razão de semelhança use AD/AB.

### Base média

O segmento que une os **pontos médios** de dois lados é paralelo ao terceiro e mede a **metade** dele. É semelhança de razão 1/2.

## Perímetros e áreas em figuras semelhantes

Se a razão de semelhança é k, as medidas de comprimento correspondentes (lados, alturas, medianas, perímetros) estão na razão **k**. As áreas estão na razão **k²**.

> [!resolvido] Razão das áreas
> **Enunciado:** dois canteiros triangulares semelhantes têm áreas de 32 m² e 72 m². O menor tem perímetro de 28 m. Qual é o perímetro do maior?
>
> **Razão das áreas:** 72/32 = 9/4. **Razão dos lados:** √(9/4) = 3/2.
>
> **Perímetro:** 28 · 3/2 = 42 m.

> [!pegadinha] Área não cresce como o lado
> Triplicar os lados multiplica a área por 9. Quem usa a razão dos lados para a área cai na alternativa errada.

## Mapa da seção

O esquema resume como decidir entre as duas relações.

```mermaid Decisão entre congruência e semelhança de triângulos
flowchart TD
  A[Ângulos correspondentes iguais?] -->|Não| B[Sem relação]
  A -->|Sim| C[Semelhantes]
  C --> D[Razão k igual a 1?]
  D -->|Sim| E[Congruentes]
  D -->|Não| F[Lados em k e áreas em k²]
```

### Para fixar

- Num triângulo, o maior lado deve ficar abaixo da soma dos outros.
- Os ângulos internos somam 180°, e os externos, 360°.
- O ângulo externo é a soma dos dois internos não adjacentes.
- LLL, LAL, ALA e LAAo garantem a congruência.
- Dois ângulos iguais bastam para a semelhança.
- Paralela a um lado forma triângulo semelhante.
- A base média mede metade do terceiro lado.
- A razão das áreas é o quadrado da razão dos lados.
