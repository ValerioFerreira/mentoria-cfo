---
id: "matematica/potencias-de-dez-notacao-cientifica"
titulo: "Potências de dez e notação científica"
objetivo: "Operar com potências de dez e escrever números em notação científica."
materias: ["matematica"]
base: [{"aula": "matematica/a02", "paginas": "6-9"}]
edital: ["geral:1.1", "geral:2.2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-79"
fontes: ["Inmetro. Sistema Internacional de Unidades (SI). Tradução da 9ª edição do BIPM (gov.br/inmetro).", "Iezzi, Gelson et al. Fundamentos de Matemática Elementar. São Paulo: Atual."]
notas: "Acima da faixa por causa do parágrafo sobre ordem de grandeza, acrescentado na correção de 06/12/2026 para cumprir o objetivo de comparar ordens."
costura: "feita"
origem: [{"trecho": "matematica/a02/s01", "partes": ["Potências de dez e propriedades operatórias", "Notação científica e normalização"]}]
blocos: [{"titulo": "Potências de dez e propriedades operatórias", "trecho": "matematica/a02/s01"}, {"titulo": "Notação científica e normalização", "trecho": "matematica/a02/s01"}]
---
Números muito grandes ou muito pequenos, como a distância até o Sol ou o tamanho de uma bactéria, ficam mais fáceis de ler e de comparar com potências de dez. A notação científica escreve qualquer número como um valor entre 1 e 10 multiplicado por uma potência de dez. As provas pedem a conversão e as operações com esses números.

> [!objetivos]
> - Aplicar as propriedades das potências de dez em multiplicações e divisões.
> - Escrever números na forma de notação científica normalizada.
> - Comparar ordens de grandeza.
## Potências de dez e propriedades operatórias

As potências de base dez fundamentam o sistema posicional decimal. Uma potência de dez com expoente inteiro positivo expressa a unidade seguida de zeros correspondentes ao número do expoente. Dessa forma, 10¹ vale 10, 10² resulta em 100, 10³ representa 1.000 e 10⁶ atinge 1.000.000. O expoente zero resulta na unidade (10⁰ = 1).

Quando o expoente é um inteiro negativo, a potência representa uma fração decimal da unidade, correspondendo ao inverso da potência positiva. Assim, 10⁻¹ equivale a 0,1; 10⁻² vale 0,01; 10⁻³ equivale a 0,001; e 10⁻⁶ corresponde a 0,000001. A quantidade de casas decimais após a vírgula é determinada pelo módulo do expoente negativo.

```mermaid Operações com potências de base dez
flowchart LR
    A["Operações de base 10"] --> B["Multiplicação: 10ᵃ · 10ᵇ = 10ᵃ⁺ᵇ"]
    A --> C["Divisão: 10ᵃ / 10ᵇ = 10ᵃ⁻ᵇ"]
    A --> D["Inverso: 1 / 10ⁿ = 10⁻ⁿ"]
```

Na multiplicação de potências de mesma base, mantém-se a base dez e somam-se algebricamente os expoentes. Por exemplo, (11 · 10⁹) · (6 · 10⁻⁶) = 66 · 10³ = 66.000. Na divisão, conserva-se a base e subtrai-se o expoente do divisor: (15 · 10⁹) / (3 · 10⁻⁵) = 5 · 10⁹⁻⁽⁻⁵⁾ = 5 · 10¹⁴.

## Notação científica e normalização

A notação científica permite registrar magnitudes macroscópicas ou microscópicas de maneira padronizada. Um número está escrito em notação científica quando assume o formato A · 10ⁿ, no qual a mantissa A obedece à condição estrita 1 ≤ A < 10 e o expoente n é um número inteiro.

Para normalizar um valor, desloca-se a vírgula até restar um único algarismo diferente de zero antes dela. Se a vírgula caminhar para a esquerda, o expoente será positivo e igual ao número de casas andadas. Se caminhar para a direita, o expoente será negativo. Ao converter 12000 para notação científica, reescreva como 1,2 · 10⁴. Para decimais como 0,00003 e 0,0014, o deslocamento gera 3 · 10⁻⁵ e 1,4 · 10⁻³. Da mesma forma, 5319821 se expressa como 5,319821 · 10⁶, enquanto 24693 torna-se 2,4693 · 10⁴.

| Número original | Sentido do deslocamento | Notação científica | Ordem de grandeza |
| :--- | :--- | :--- | :--- |
| 542.000.000.000.000.000 | 17 posições para esquerda | 5,42 · 10¹⁷ | 10¹⁸ |
| 45.000 | 4 posições para esquerda | 4,5 · 10⁴ | 10⁵ |
| 0,000000076 | 8 posições para direita | 7,6 · 10⁻⁸ | 10⁻⁷ |
| 0,0032 | 3 posições para direita | 3,2 · 10⁻³ | 10⁻² |

A **ordem de grandeza** é a potência de dez mais próxima do número. Com o número escrito como A · 10ⁿ, compara-se A com √10 ≈ 3,16 (o ponto médio entre 10⁰ e 10¹ na escala de potências): se A < 3,16, a ordem é 10ⁿ; se A ≥ 3,16, é 10ⁿ⁺¹. Assim, 2,4693 · 10⁴ tem ordem 10⁴, e 4,5 · 10⁴ tem ordem 10⁵. Alguns livros usam 5 como corte em vez de 3,16; se o enunciado indicar o critério, siga-o. Para comparar dois números, compare primeiro as ordens: 10¹⁸ está 14 ordens acima de 10⁴.

Em operações de produto e quociente, multiplicam-se ou dividem-se primeiramente as mantissas e depois ajusta-se a potência de dez para manter a mantissa no intervalo [1, 10). Por exemplo, (4 · 10⁵) · (5 · 10⁴) = 20 · 10⁹ = 2,0 · 10¹⁰. As regras principais da aritmética preservam a coerência básica do cálculo.

> [!resolvido] Produto em notação científica
> **Enunciado:** calcule (3 · 10⁵) · (4 · 10⁻²) e escreva o resultado em notação científica.
>
> 1. Coeficientes: 3 · 4 = 12.
> 2. Potências: 10⁵ · 10⁻² = 10³.
> 3. Resultado parcial: 12 · 10³.
> 4. Normalização: 12 = 1,2 · 10¹, logo 1,2 · 10⁴.
>
> **Resposta:** 1,2 · 10⁴, ou seja, 12.000.

> [!pegadinha] Coeficiente fora da faixa
> 12 · 10³ está correto como valor, mas não está em notação científica, porque o coeficiente passou de 10. É preciso ajustar o expoente.

## Mapa da seção

A tabela resume as regras.

| Situação | Regra | Exemplo |
| --- | --- | --- |
| Multiplicação | somam-se os expoentes | 10³ · 10⁴ = 10⁷ |
| Divisão | subtraem-se os expoentes | 10⁵ ÷ 10² = 10³ |
| Potência de potência | multiplicam-se os expoentes | (10²)³ = 10⁶ |
| Expoente negativo | inverso da potência | 10⁻³ = 0,001 |
| Notação científica | a · 10ⁿ com 1 ≤ a < 10 | 45.000 = 4,5 · 10⁴ |

### Para fixar

- Na notação científica, o coeficiente fica entre 1 e 10, podendo ser 1 e nunca 10.
- Andar a vírgula uma casa para a esquerda aumenta o expoente em 1.
- Andar a vírgula uma casa para a direita diminui o expoente em 1.
- Números menores que 1 têm expoente negativo: 0,00072 = 7,2 · 10⁻⁴.
- Na multiplicação, multiplicam-se os coeficientes e somam-se os expoentes.
- 10⁰ vale 1.