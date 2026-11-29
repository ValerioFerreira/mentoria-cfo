---
id: "matematica/triangulo-retangulo-pitagoras"
titulo: "Triângulo retângulo: teorema de Pitágoras e relações métricas"
objetivo: "Resolver triângulos retângulos com Pitágoras, relações métricas e razões trigonométricas e estender o cálculo a triângulos quaisquer."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "42-51"}]
edital: ["geral:2.9", "geral:2.11", "pcpe:15"]
prerequisitos: ["matematica/triangulos-congruencia-semelhanca"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.8 Right Triangle Trigonometry — https://openstax.org/books/contemporary-mathematics/pages/10-8-right-triangle-trigonometry — consultado em 2026-11-25"]
notas: "9 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Cobertura 0.55: os termos ausentes vistos são sobretudo de fala, enunciados de questões e símbolos colados da fonte. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item."
---
Escada encostada num prédio, cabo que estaia um poste, rampa de acesso: sempre que há um ângulo reto, há um triângulo retângulo. As provas cobram o teorema de Pitágoras, as relações com a altura e o cálculo de um lado por seno, cosseno ou tangente. Também aparecem as leis dos senos e dos cossenos, que servem a qualquer triângulo.

> [!objetivos]
> - Aplicar o teorema de Pitágoras e reconhecer ternos pitagóricos.
> - Usar as relações métricas com a altura relativa à hipotenusa.
> - Calcular medidas com seno, cosseno e tangente de ângulos agudos.
> - Reconhecer quando usar as leis dos senos e dos cossenos.

## Teorema de Pitágoras

No triângulo retângulo, o lado oposto ao ângulo reto é a **hipotenusa**, o maior dos três. Os outros dois são os **catetos**. O quadrado da hipotenusa é igual à soma dos quadrados dos catetos:

    a² = b² + c²

Vale a recíproca: se três lados satisfazem a igualdade, o triângulo é retângulo. Compare o quadrado do maior lado com a soma dos outros quadrados: se for maior, o triângulo é obtusângulo; se menor, acutângulo.

### Ternos pitagóricos

São trios de inteiros que obedecem ao teorema: (3, 4, 5), (5, 12, 13), (8, 15, 17) e (7, 24, 25). Os múltiplos também servem, como (6, 8, 10) e (9, 12, 15). Uma equipe confere o esquadro de uma parede marcando 3 m num lado e 4 m no outro: a diagonal precisa medir 5 m.

> [!resolvido] Escada na parede
> **Enunciado:** uma escada de 10 m tem o pé a 6 m da parede. Que altura ela alcança? Se o pé for puxado para 8 m, quanto o topo desce?
>
> **Primeiro caso:** h² = 10² − 6² = 64, logo h = 8 m.
>
> **Segundo caso:** h² = 100 − 64 = 36, logo h = 6 m.
>
> **Resposta:** alcança 8 m e desce 2 m, o mesmo valor do avanço do pé só por coincidência dos números.

> [!pegadinha] Quem é a hipotenusa
> Quando se procura um cateto, **subtraia**: c² = a² − b². Somar os quadrados de um cateto e da hipotenusa é o erro mais comum.

Duas aplicações diretas: a diagonal do quadrado de lado L é L√2, e a altura do equilátero de lado L é L√3/2.

## Relações métricas

Traçando a **altura h relativa à hipotenusa**, ela divide a hipotenusa a em dois trechos: m, **projeção** do cateto b, e n, projeção do cateto c, com a = m + n. A altura gera dois triângulos menores, **semelhantes** ao original e entre si. Dessa semelhança saem as relações.

A figura identifica os elementos.

```svg Triângulo retângulo com altura relativa à hipotenusa e projeções
<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg">
  <polygon points="80,200 530,200 242,45" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="242" y1="45" x2="242" y2="200" stroke="#d4301f" stroke-width="2" fill="none"/>
  <rect x="242" y="186" width="14" height="14" fill="none" stroke="#d4301f"/>
  <text x="140" y="110" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">c</text>
  <text x="400" y="110" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">b</text>
  <text x="250" y="130" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">h</text>
  <text x="155" y="220" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#2563eb">n</text>
  <text x="380" y="220" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#2563eb">m</text>
  <text x="290" y="242" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">a = m + n</text>
</svg>
```

O quadro a seguir lista as relações.

| Relação | Leitura |
| --- | --- |
| b² = a·m | cateto² = hipotenusa × sua projeção |
| c² = a·n | o mesmo para o outro cateto |
| h² = m·n | altura² = produto das projeções |
| b·c = a·h | produto dos catetos = hipotenusa × altura |

A última vem da área: b·c/2 e a·h/2 medem a mesma região.

> [!resolvido] Altura e projeções
> **Enunciado:** num triângulo retângulo de catetos 9 e 12, calcule a hipotenusa, a altura relativa a ela e as projeções.
>
> **Hipotenusa:** √(81 + 144) = 15.
>
> **Altura:** 15h = 9 · 12, logo h = 7,2.
>
> **Projeções:** cateto 9: 81/15 = 5,4; cateto 12: 144/15 = 9,6.
>
> **Conferência:** 5,4 + 9,6 = 15 e 5,4 · 9,6 = 51,84 = 7,2².

A **mediana relativa à hipotenusa** mede metade dela, porque o ponto médio é o centro da circunferência que passa pelos três vértices. Esse raio vale a/2, e o raio da circunferência inscrita vale (b + c − a)/2.

> [!bizu] Projeção anda com o vizinho
> Cada cateto usa a projeção que encosta nele: b com m, c com n.

## Razões trigonométricas no ângulo agudo

Fixado um ângulo agudo α do triângulo retângulo, o **cateto oposto** fica à frente dele e o **adjacente** encosta nele.

    sen α = oposto/hipotenusa
    cos α = adjacente/hipotenusa
    tg α = oposto/adjacente = sen α/cos α

Vale a relação fundamental sen²α + cos²α = 1. Para ângulos complementares, o seno de um é o cosseno do outro: sen 30° = cos 60°.

Os ângulos notáveis aparecem na tabela.

| Razão | 30° | 45° | 60° |
| --- | --- | --- | --- |
| seno | 1/2 | √2/2 | √3/2 |
| cosseno | √3/2 | √2/2 | 1/2 |
| tangente | √3/3 | 1 | √3 |

Num triângulo de ângulos 30°, 60° e 90°, os lados são proporcionais a 1, √3 e 2. No de 45°, 45° e 90°, a 1, 1 e √2.

> [!resolvido] Altura por ângulo de visada
> **Enunciado:** um observador a 40 m da base de um prédio vê o topo sob ângulo de 30° com a horizontal. Os olhos estão a 1,70 m do chão. Qual é a altura do prédio? Use tg 30° ≈ 0,577.
>
> **Cateto oposto:** 40 · 0,577 = 23,08 m.
>
> **Altura total:** 23,08 + 1,70 = 24,78 m.

> [!resolvido] Escolhendo a razão
> **Enunciado:** uma rampa de 12 m faz 30° com o piso. Que desnível ela vence?
>
> **Dados:** hipotenusa e cateto oposto, portanto seno: h = 12 · 0,5 = 6 m.

## Triângulos quaisquer

Sem ângulo reto, usam-se duas leis. Nelas, a é o lado oposto ao ângulo A, e assim por diante.

    Lei dos senos:    a/sen A = b/sen B = c/sen C = 2R
    Lei dos cossenos: a² = b² + c² − 2·b·c·cos A

R é o raio da circunferência circunscrita. Use a lei dos **senos** quando conhecer um par lado e ângulo oposto. Use a dos **cossenos** com dois lados e o ângulo entre eles, ou com os três lados. Para A = 90°, cos A = 0 e ela vira Pitágoras. Para ângulos obtusos, sen x = sen(180° − x) e cos x = −cos(180° − x).

> [!resolvido] Lei dos senos
> **Enunciado:** num triângulo, o lado oposto a 30° mede 8. Quanto mede o lado oposto a 45°?
>
> **Proporção:** 8/(1/2) = b/(√2/2), logo b = 16 · √2/2 = 8√2.

> [!resolvido] Lei dos cossenos
> **Enunciado:** duas viaturas saem do mesmo ponto em retas que formam 120°. Uma percorre 3 km, a outra 5 km. Qual é a distância entre elas?
>
> **Cálculo:** cos 120° = −1/2. d² = 9 + 25 − 2·3·5·(−1/2) = 34 + 15 = 49.
>
> **Resposta:** 7 km.

> [!pegadinha] Sinal do cosseno obtuso
> Com ângulo obtuso, o termo −2bc·cos A fica positivo, e o lado oposto é maior que o dado por Pitágoras.

## Mapa da seção

O esquema orienta a escolha da ferramenta.

```mermaid Escolha da ferramenta para resolver um triângulo
flowchart TD
  A[Há ângulo reto?] -->|Sim| B[Só lados ou ângulo?]
  A -->|Não| C[Par lado e ângulo oposto?]
  B -->|Só lados| D[Pitágoras e relações métricas]
  B -->|Há ângulo| E[Seno, cosseno ou tangente]
  C -->|Sim| F[Lei dos senos]
  C -->|Não| G[Lei dos cossenos]
```

### Para fixar

- O quadrado da hipotenusa soma os quadrados dos catetos.
- Ternos 3-4-5 e 5-12-13 e seus múltiplos poupam contas.
- b·c = a·h e h² = m·n.
- A mediana da hipotenusa mede metade dela.
- Seno é oposto sobre hipotenusa; tangente é oposto sobre adjacente.
- A lei dos senos pede um par lado e ângulo oposto.
- A lei dos cossenos generaliza Pitágoras.
