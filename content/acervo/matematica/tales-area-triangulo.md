---
id: "matematica/tales-area-triangulo"
titulo: "Teorema de Tales e área do triângulo"
objetivo: "Aplicar o teorema de Tales a feixes de paralelas e calcular a área de um triângulo conforme os dados conhecidos."
materias: ["matematica"]
base: [{"aula": "matematica/a15", "paginas": "38-41"}]
edital: ["geral:2.8", "geral:2.3", "pcpe:15"]
prerequisitos: ["matematica/triangulos-congruencia-semelhanca"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["OpenStax, Contemporary Mathematics, 10.6 Area — https://openstax.org/books/contemporary-mathematics/pages/10-6-area — consultado em 2026-11-25"]
notas: "7 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item. 797 palavras (faixa até 748): Heron, área por dois lados e ângulo, bissetriz e os exercícios resolvidos por método."
---
O teorema de Tales relaciona comprimentos separados por retas paralelas, e a área do triângulo é a base de quase todo cálculo de superfícies. Terrenos entre ruas paralelas e lotes triangulares são os cenários comuns. A dificuldade está em montar a proporção na ordem certa e em escolher a fórmula de área compatível com os dados.

> [!objetivos]
> - Montar proporções com o teorema de Tales.
> - Usar o teorema da bissetriz interna.
> - Escolher e aplicar a fórmula adequada de área do triângulo.

## Teorema de Tales

Um **feixe de paralelas** (três ou mais retas paralelas) cortado por duas **transversais** determina nelas **segmentos proporcionais**. Se as paralelas cortam a primeira transversal nos pontos A, B e C e a segunda em D, E e F, vale:

    AB/BC = DE/EF
    AB/AC = DE/DF

Os segmentos precisam ser comparados na mesma ordem: o trecho entre a primeira e a segunda paralela de um lado com o trecho correspondente do outro.

A figura mostra duas transversais cortando três paralelas.

```svg Feixe de três paralelas cortado por duas transversais
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
  <line x1="60" y1="50" x2="540" y2="50" stroke="#5b6778" stroke-width="2" fill="none"/>
  <line x1="60" y1="120" x2="540" y2="120" stroke="#5b6778" stroke-width="2" fill="none"/>
  <line x1="60" y1="225" x2="540" y2="225" stroke="#5b6778" stroke-width="2" fill="none"/>
  <line x1="194" y1="20" x2="106" y2="240" stroke="#2563eb" stroke-width="3" fill="none"/>
  <line x1="322" y1="20" x2="454" y2="240" stroke="#d4301f" stroke-width="3" fill="none"/>
  <text x="158" y="45" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">A</text>
  <text x="130" y="115" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">B</text>
  <text x="88" y="220" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">C</text>
  <text x="352" y="45" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">D</text>
  <text x="394" y="115" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">E</text>
  <text x="457" y="220" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">F</text>
</svg>
```

> [!resolvido] Lotes entre ruas paralelas
> **Enunciado:** três ruas paralelas cortam duas avenidas. Numa avenida, os quarteirões medem 60 m e 90 m. Na outra, o primeiro mede 80 m. Quanto mede o segundo?
>
> **Proporção:** 60/90 = 80/x.
>
> **Cálculo:** 60x = 7.200, logo x = 120 m.

> [!resolvido] Proporção com o total
> **Enunciado:** num feixe de paralelas, AB = x, BC = x + 2, DE = 6 e DF = 15. Quanto vale x?
>
> **Preparação:** EF = DF − DE = 9.
>
> **Proporção:** x/(x + 2) = 6/9. Então 9x = 6x + 12, e x = 4.

> [!pegadinha] Medida horizontal não entra
> Tales compara trechos das **transversais**. Os segmentos sobre as próprias paralelas não são proporcionais por esse teorema; para eles, use semelhança de triângulos.

Aplicado a um triângulo, o teorema diz que uma paralela a um lado divide os outros dois na mesma razão.

### Teorema da bissetriz interna

A bissetriz de um ângulo interno divide o lado oposto em partes **proporcionais aos lados vizinhos**. Se a bissetriz de A corta BC em D:

    BD/AB = DC/AC

Num triângulo com AB = 8, AC = 12 e BC = 15, as partes estão na razão 8 para 12, ou 2 para 3. Como somam 15, BD = 6 e DC = 9.

## Área do triângulo

A área é metade do produto de uma base pela altura **relativa a ela**:

    A = b·h/2

A **altura** é o segmento perpendicular à base (ou ao seu prolongamento) que parte do vértice oposto. No triângulo obtusângulo, algumas alturas caem fora da figura. Qualquer lado pode ser a base, e o produto lado vezes altura dá sempre o mesmo resultado. Por isso dois triângulos de mesma base e mesma altura têm a mesma área, e a mediana divide um triângulo em duas partes de áreas iguais.

### Fórmulas conforme os dados

A tabela indica a fórmula para cada conjunto de informações.

| Dados | Área |
| --- | --- |
| base e altura | b·h/2 |
| catetos (triângulo retângulo) | b·c/2 |
| lado L do equilátero | L²·√3/4 |
| dois lados e o ângulo entre eles | a·b·sen C/2 |
| três lados | fórmula de Heron |
| lados e raio inscrito r | p·r |
| lados e raio circunscrito R | a·b·c/(4R) |

Nas três últimas linhas, p é o **semiperímetro**, (a + b + c)/2.

A área do equilátero sai do teorema de Pitágoras (o quadrado da hipotenusa é a soma dos quadrados dos catetos): a altura divide a base ao meio, logo h = L√3/2.

> [!resolvido] Equilátero pelo perímetro
> **Enunciado:** um canteiro equilátero tem 24 m de contorno. Qual é a sua área?
>
> **Lado:** 24/3 = 8 m. **Área:** 64·√3/4 = 16√3 m², cerca de 27,7 m².

> [!resolvido] Fórmula de Heron
> **Enunciado:** um terreno triangular tem lados de 13 m, 14 m e 15 m. Qual é a área?
>
> **Semiperímetro:** p = 21.
>
> **Heron:** A = √(p(p − a)(p − b)(p − c)) = √(21·8·7·6) = √7.056 = 84 m².

> [!resolvido] Dois lados e o ângulo
> **Enunciado:** duas cercas de 10 m e 6 m formam um ângulo de 30°. Qual é a área do triângulo que elas determinam? Use sen 30° = 0,5.
>
> **Cálculo:** 10 · 6 · 0,5/2 = 15 m².

> [!bizu] Altura é perpendicular
> Só use um segmento como altura se ele formar 90° com a base. O lado inclinado não serve.

## Mapa da seção

O quadro sintetiza as ferramentas.

| Situação | Ferramenta |
| --- | --- |
| paralelas e transversais | Tales |
| bissetriz interna | partes proporcionais aos lados vizinhos |
| base e altura | b·h/2 |
| só os lados | Heron |

### Para fixar

- Paralelas determinam segmentos proporcionais nas transversais.
- Compare os trechos sempre na mesma ordem.
- A bissetriz divide o lado oposto na razão dos lados vizinhos.
- A área é metade da base vezes a altura correspondente.
- No equilátero, a área é L²√3/4.
- Heron usa o semiperímetro e os três lados.
- A mediana divide o triângulo em duas áreas iguais.
