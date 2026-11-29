---
id: "matematica/geometria-analitica-circunferencia"
titulo: "Geometria analítica: circunferência"
objetivo: "Escrever a equação da circunferência, obter centro e raio e decidir posições de pontos, retas e outras circunferências."
materias: ["matematica"]
base: [{"complemento": "mat-geometria-analitica.md", "parte": "7. Circunferência"}]
edital: ["geral:5.3"]
prerequisitos: ["matematica/geometria-analitica-ponto-reta"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-13"
fontes: ["MentorIA, complemento autoral de Geometria analítica — content/complements/mat-geometria-analitica.md — consultado em 2026-11-25", "OpenStax, Intermediate Algebra 2e, 11.1 Distance and Midpoint Formulas; Circles — https://openstax.org/books/intermediate-algebra-2e/pages/11-1-distance-and-midpoint-formulas-circles — consultado em 2026-11-25"]
notas: "8 quadros (acima de 1 por 250 palavras) porque há um [!resolvido] por método. Itens genéricos do edital (características das figuras; comprimentos, áreas e volumes; problemas geométricos) são atendidos pelo conteúdo e pelos problemas, sem repetir o enunciado do item. RASCUNHO só por ERRO da Fixação: apenas 1 candidata do assunto; 2 inéditas excedem o limite de 25% calculado sobre candidatas de outros assuntos."
---
No plano cartesiano, uma circunferência é descrita por uma equação do segundo grau em x e y. O alcance de uma antena, a área de cobertura de um posto ou a borda de uma praça cabem nesse modelo. As provas pedem para achar o centro e o raio, reconhecer se uma equação representa mesmo uma circunferência e verificar se um ponto ou uma reta a toca.

> [!objetivos]
> - Escrever a equação reduzida a partir do centro e do raio.
> - Passar da equação geral para centro e raio.
> - Classificar a posição de pontos e retas em relação à circunferência.
> - Comparar duas circunferências e achar a reta tangente num ponto.

## Equações

A **circunferência** é o conjunto dos pontos que distam r de um centro C(a, b). Aplicando a distância entre dois pontos, d = √((x − a)² + (y − b)²), e elevando ao quadrado, chega-se à **equação reduzida**:

    (x − a)² + (y − b)² = r²

Com centro na origem, resta x² + y² = r². A circunferência é tangente ao eixo x quando |b| = r e ao eixo y quando |a| = r. Ela passa pela origem quando a² + b² = r².

> [!pegadinha] Sinais do centro
> Em (x + 3)² + (y − 2)² = 16, o centro é (−3, 2) e o raio é 4, e não 16.

> [!resolvido] Diâmetro conhecido
> **Enunciado:** escreva a equação da circunferência de diâmetro AB, com A(−2, 1) e B(4, 9).
>
> **Centro:** ponto médio (1, 5). **Diâmetro:** √(36 + 64) = 10, logo r = 5.
>
> **Equação:** (x − 1)² + (y − 5)² = 25.

### Equação geral

Desenvolvendo os quadrados, obtém-se a **equação geral**:

    x² + y² + D·x + E·y + F = 0

Nela, x² e y² têm coeficientes iguais (reduzidos a 1) e **não há termo xy**. Então:

    centro = (−D/2, −E/2)
    r² = D²/4 + E²/4 − F

Há circunferência somente se r² > 0. Se r² = 0, a equação representa um único ponto; se r² < 0, nenhum ponto. Outro caminho é **completar quadrados**.

> [!resolvido] Centro e raio
> **Enunciado:** ache centro e raio de 2x² + 2y² − 12x + 8y − 6 = 0.
>
> **Dividir por 2:** x² + y² − 6x + 4y − 3 = 0.
>
> **Completar:** (x − 3)² + (y + 2)² = 3 + 9 + 4 = 16.
>
> **Resposta:** centro (3, −2) e raio 4.

> [!resolvido] É circunferência
> **Enunciado:** x² + y² + 4x − 2y + 9 = 0 representa uma circunferência?
>
> **Teste:** r² = 4 + 1 − 9 = −4. **Resposta:** não; nenhum ponto real satisfaz.

## Posições de pontos e retas

Para um ponto P, calcule o quadrado de sua distância ao centro e compare com r². Menor: **interior**; igual: **na circunferência**; maior: **exterior**. Para o centro (2, −1) e r = 5, o ponto (5, 3) dá 9 + 16 = 25, portanto está na curva.

Para uma reta, compare a distância d do centro a ela, calculada por |a·x₀ + b·y₀ + c|/√(a² + b²), com o raio.

| Comparação | Posição da reta | Pontos comuns |
| --- | --- | --- |
| d < r | secante | dois |
| d = r | tangente | um |
| d > r | exterior | nenhum |

Outra forma é substituir a reta na equação da circunferência: o discriminante Δ da equação resultante é positivo, nulo ou negativo nos três casos.

> [!resolvido] Pontos de interseção
> **Enunciado:** onde a reta y = x + 1 corta x² + y² = 25?
>
> **Substituição:** x² + (x + 1)² = 25, ou x² + x − 12 = 0.
>
> **Raízes:** 3 e −4. **Pontos:** (3, 4) e (−4, −3).

> [!resolvido] Raio pela tangência
> **Enunciado:** escreva a circunferência de centro (1, 2) tangente à reta 3x + 4y + 4 = 0.
>
> **Raio:** |3 + 8 + 4|/5 = 3. **Equação:** (x − 1)² + (y − 2)² = 9.

Numa secante a uma distância d do centro, a corda mede 2·√(r² − d²). Com r = 5 e d = 3, a corda mede 8.

### Tangente num ponto

A tangente é **perpendicular ao raio** no ponto de contato. Em (3, 4), na circunferência x² + y² = 25, o raio tem inclinação 4/3, e a tangente, −3/4: 3x + 4y − 25 = 0.

## Duas circunferências

Sejam d a distância entre os centros e R ≥ r os raios.

| Condição | Posição |
| --- | --- |
| d > R + r | exteriores |
| d = R + r | tangentes externas |
| R − r < d < R + r | secantes |
| d = R − r, com d > 0 | tangentes internas |
| d < R − r | uma dentro da outra |

Se d = 0 e os raios são diferentes, são **concêntricas**.

> [!resolvido] Alcance de duas antenas
> **Enunciado:** antenas em (0, 0) e (8, 6) têm alcances de 7 km e 4 km. As regiões se sobrepõem?
>
> **Distância:** √(64 + 36) = 10. **Comparação:** 10 < 7 + 4 = 11 e 10 > 7 − 4.
>
> **Resposta:** sim, as circunferências são secantes.

> [!bizu] Tudo é distância
> Ponto, reta ou outra circunferência: calcule uma distância a partir do centro e compare com o raio.

## Mapa da seção

O esquema organiza a resolução.

```mermaid Passos para analisar uma equação de circunferência
flowchart TD
  A[Equação dada] --> B[Coeficientes de x² e y² iguais e sem xy?]
  B -->|Não| C[Não é circunferência]
  B -->|Sim| D[Calcule r ao quadrado]
  D -->|Positivo| E[Centro e raio]
  D -->|Zero ou negativo| C
  E --> F[Compare distâncias com o raio]
```

### Para fixar

- Na equação reduzida, o lado direito é o quadrado do raio.
- Na geral, o centro é (−D/2, −E/2).
- r² = D²/4 + E²/4 − F deve ser positivo.
- Ponto interior tem distância ao centro menor que r.
- Reta tangente dista r do centro.
- A tangente é perpendicular ao raio no ponto de contato.
- Circunferências secantes têm R − r < d < R + r.
