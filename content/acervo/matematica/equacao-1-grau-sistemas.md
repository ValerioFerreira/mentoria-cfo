---
id: "matematica/equacao-1-grau-sistemas"
titulo: "Equação do 1º grau e sistemas de equações"
objetivo: "Resolver equações do 1º grau e sistemas lineares, montando-os a partir de problemas e interpretando suas soluções."
materias: ["matematica"]
base: [{"aula": "matematica/a08", "paginas": "3-12"}, {"complemento": "mat-geometria-analitica.md", "parte": "8. Sistemas de equações lineares e a interpretação geométrica"}]
edital: ["geral:4.8", "geral:5.5", "pcpe:4", "pcpe:5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-11"
fontes: ["OpenStax, College Algebra 2e, 7.1 Systems of Linear Equations: Two Variables — https://openstax.org/books/college-algebra-2e/pages/7-1-systems-of-linear-equations-two-variables — consultado em 2026-11-25"]
notas: "A parte geométrica reaproveita o complemento autoral mat-geometria-analitica (parte 8). Matrizes e regra de Cramer geral pertencem a Raciocínio Lógico; aqui entra só o determinante 2 × 2 para classificar. Cerca de 61% da referência, que inclui conversa e questões comentadas. Aviso de cobertura: faltam termos dos exemplos de lá (nomes, lugares, números)."
---
Equacionar um problema é escrevê-lo como uma igualdade com uma quantidade desconhecida. Resolvida a igualdade, descobre-se o valor procurado. Quando há duas ou três incógnitas, usam-se várias equações ao mesmo tempo, que formam um sistema.

Essas ferramentas resolvem problemas de preços, idades, efetivos, mistura de itens e distribuição de recursos. Nesta seção você aprende a resolver equações do 1º grau, a montar sistemas, a escolher o método de resolução e a identificar quando há uma, nenhuma ou infinitas soluções.

> [!objetivos]
> - Resolver equações do 1º grau, inclusive com parênteses e frações.
> - Traduzir problemas em equações e conferir a resposta no enunciado.
> - Resolver sistemas 2 × 2 por substituição, adição e comparação.
> - Classificar sistemas como possível determinado, indeterminado ou impossível.

## Equação do 1º grau

Uma **equação** é uma igualdade com pelo menos uma letra desconhecida, a **incógnita**. O lado esquerdo do sinal de igual é o **primeiro membro**, e o direito, o **segundo membro**. A equação do 1º grau com uma incógnita pode ser escrita como:

    ax + b = 0,  com a ≠ 0

O número que torna a igualdade verdadeira é a **raiz** ou **solução**. Em 4x − 12 = 0, a raiz é 3, pois 4 · 3 − 12 = 0. A solução é única: x = −b/a.

As equações de 2º grau e as inequações, que usam sinais como < e ≥, têm técnicas próprias. São do 1º grau x + 5 = 2x − 1 e 3(x − 2) = 9. Já x² = 4 e x³ − x = 0 têm grau maior. Uma equação com x no denominador, como 2/x = 5, exige cuidado: a incógnita não pode ser zero.

### O princípio da balança

Uma equação é como uma balança equilibrada: retirar o mesmo peso dos dois pratos mantém o equilíbrio. Pode-se somar, subtrair, multiplicar ou dividir os dois lados pela mesma quantidade sem alterar a solução, desde que não se multiplique nem divida por zero. O atalho "passar para o outro lado trocando a operação" resume essa regra: o que soma passa subtraindo, e o que multiplica passa dividindo.

### Roteiro de resolução

1. Elimine os denominadores, multiplicando todos os termos pelo MMC.
2. Desfaça os parênteses pela distributiva, atento aos sinais.
3. Leve os termos com incógnita para um lado e os números para o outro.
4. Reduza os termos semelhantes.
5. Divida pelo coeficiente da incógnita.
6. Substitua a resposta na equação original.

> [!resolvido]
> **Enunciado**: resolva `(x + 3)/4 − (x − 1)/6 = 2`.
>
> 1. O MMC de 4 e 6 é 12. Multiplique tudo por 12: `3(x + 3) − 2(x − 1) = 24`.
> 2. Distribua: `3x + 9 − 2x + 2 = 24`.
> 3. Reduza: `x + 11 = 24`.
> 4. Isole: `x = 13`.
> 5. Confira: `16/4 − 12/6 = 4 − 2 = 2`.
>
> **Resposta**: x = 13.

> [!pegadinha]
> Ao multiplicar por 12, o termo **2** do lado direito também é multiplicado e vira 24. Outro erro comum é esquecer que o sinal negativo diante da fração atinge o numerador inteiro: −2(x − 1) é −2x + 2.

### Casos sem solução única

Ao reduzir, a incógnita pode desaparecer. Se sobra uma frase falsa, como 3 = 7, a equação é **impossível**. Se sobra uma verdade, como 5 = 5, qualquer valor serve e a equação é uma **identidade**. Por exemplo, 2(x + 4) = 2x + 3 vira 8 = 3, impossível. Já 3(x − 1) = 3x − 3 é identidade.

## Da linguagem à equação

Quase toda questão exige montar a equação antes de resolver. A tabela abaixo traz traduções úteis.

| No enunciado | Em linguagem algébrica |
| --- | --- |
| um número aumentado de 8 | x + 8 |
| o dobro de um número | 2x |
| a terça parte | x/3 |
| três números consecutivos | n, n + 1, n + 2 |
| dois pares consecutivos | 2n e 2n + 2 |
| o triplo menos 4 | 3x − 4 |

Escolha com cuidado a quantidade que será a incógnita. Em geral, a menor ou a que o problema mais cita facilita a conta.

> [!resolvido]
> **Enunciado**: um servidor tem 3 vezes a idade do filho. Daqui a 12 anos terá o dobro. Qual a idade de cada um hoje?
>
> 1. Filho: x. Pai: 3x.
> 2. Daqui a 12 anos: 3x + 12 = 2(x + 12).
> 3. 3x + 12 = 2x + 24, logo x = 12.
> 4. O pai tem 36. Confira: aos 48, ele tem o dobro de 24.
>
> **Resposta**: filho 12 anos, pai 36.

Nos problemas de idade, o tempo passa igual para todos: some o mesmo número a cada um. Nos de dinheiro, escreva o total antes e depois. Nos de efetivo, lembre-se de que a resposta precisa ser um número natural; se der fração, há erro na montagem.

Outro modelo frequente é o de **partes** de um total. Se três setores dividem 200 itens e o primeiro recebe x, o segundo x + 20 e o terceiro 2x, então 4x + 20 = 200, com x = 45. Cada setor recebe 45, 65 e 90 itens.

Antes de marcar, teste a resposta no **texto** do problema, e não só na equação. Se a equação foi montada errada, ela confirma o erro.

### Balanço de entradas e saídas

Em muitos problemas, o total muda em etapas: pessoas embarcam e desembarcam, itens entram e saem do estoque. Escreva o que se tem no começo, some o que entra, subtraia o que sai e iguale ao total final.

> [!resolvido]
> **Enunciado**: uma lancha de transporte sai do cais com 34 passageiros. Na primeira parada, descem 9 pessoas e sobem x mulheres e 4 crianças. Chega ao destino com 41 passageiros. Quantas mulheres subiram?
>
> 1. Balanço: 34 − 9 + x + 4 = 41.
> 2. Reduza: 29 + x = 41.
> 3. Subtraia 29 dos dois membros: x = 12.
>
> **Resposta**: 12 mulheres.

## Sistemas de equações do 1º grau

Com duas incógnitas, uma só equação não basta. A equação x + y = 10 tem infinitos pares, como (4, 6) e (7, 3). É preciso uma segunda informação independente. Um **sistema** reúne as equações que devem valer ao mesmo tempo, e a solução satisfaz todas.

### Método da substituição

Isole uma incógnita em uma equação e substitua na outra. É o melhor método quando alguma incógnita já tem coeficiente 1.

> [!resolvido]
> **Enunciado**: num estacionamento há 38 veículos entre motos e carros, com 118 rodas. Quantos são os carros?
>
> 1. Carros c, motos m: c + m = 38 e 4c + 2m = 118.
> 2. Da primeira, m = 38 − c.
> 3. 4c + 2(38 − c) = 118, logo 2c + 76 = 118 e c = 21.
> 4. m = 17.
>
> **Resposta**: 21 carros e 17 motos.

### Método da adição

Some ou subtraia as equações para eliminar uma incógnita, multiplicando-as antes se necessário para obter coeficientes opostos.

> [!resolvido]
> **Enunciado**: resolva `3x + 2y = 16` e `5x − 4y = 12`.
>
> 1. Multiplique a primeira por 2: `6x + 4y = 32`.
> 2. Some à segunda: `11x = 44`, logo `x = 4`.
> 3. Na primeira: `12 + 2y = 16`, logo `y = 2`.
>
> **Resposta**: (4, 2).

### Método da comparação

Isole a mesma incógnita nas duas equações e iguale as expressões. Para y = 2x − 1 e y = x + 4, igualam-se: 2x − 1 = x + 4, o que dá x = 5 e y = 9.

A tabela a seguir ajuda a escolher o método.

| Situação | Método indicado |
| --- | --- |
| uma incógnita já isolada ou com coeficiente 1 | substituição |
| coeficientes iguais ou opostos | adição |
| duas expressões para a mesma incógnita | comparação |

### Três incógnitas

Com três equações e três incógnitas, elimine uma letra e reduza a um sistema 2 × 2. Em x + y + z = 12, x − y = 1 e y − z = 2, da segunda x = y + 1 e da terceira z = y − 2. Substituindo, 3y − 1 = 12, logo y = 13/3. Se o contexto pedir pessoas, uma fração indica dados incompatíveis. Quando somamos equações, procuramos a combinação que zera uma letra.

Às vezes não é preciso achar cada incógnita. Se 2a + b = 11 e a + 2b = 13, somar as duas dá 3a + 3b = 24, logo a + b = 8, sem descobrir os valores.

## Classificação e interpretação geométrica

Cada equação ax + by = c representa uma **reta** no plano. A solução do sistema é o ponto comum às retas. Há três possibilidades.

| Retas | Sistema | Soluções |
| --- | --- | --- |
| concorrentes | possível e determinado (SPD) | uma |
| coincidentes | possível e indeterminado (SPI) | infinitas |
| paralelas distintas | impossível (SI) | nenhuma |

```grafico Retas concorrentes de um sistema possível e determinado
{"tipo": "funcao", "titulo": "y = 10 − x e y = x − 2", "eixoX": "x", "eixoY": "y", "dominio": [0, 10], "funcoes": [{"expr": "10 - x", "rotulo": "x + y = 10"}, {"expr": "x - 2", "rotulo": "x − y = 2"}], "pontos": [{"x": 6, "y": 4, "rotulo": "(6, 4)"}]}
```

O gráfico mostra duas retas que se cruzam no ponto (6, 4), a única solução.

### O determinante

Para a₁x + b₁y = c₁ e a₂x + b₂y = c₂, calcule:

    D = a₁·b₂ − a₂·b₁

- Se D ≠ 0, o sistema é SPD.
- Se D = 0, é SPI quando c₁ e c₂ seguem a mesma proporção dos coeficientes, e SI quando não seguem.

Em x + 2y = 3 e 2x + 4y = 6, D = 4 − 4 = 0 e a segunda é o dobro da primeira: infinitas soluções. Em x + 2y = 3 e 2x + 4y = 7, D = 0, mas 6 ≠ 7: nenhuma solução.

> [!resolvido]
> **Enunciado**: para que valor de k o sistema `kx + 3y = 9` e `2x + y = 5` não tem solução única? O que acontece nesse caso?
>
> 1. D = k · 1 − 2 · 3 = k − 6.
> 2. Solução única falha se k = 6.
> 3. Então 6x + 3y = 9, que equivale a 2x + y = 3, contradiz 2x + y = 5.
> 4. O sistema fica impossível.
>
> **Resposta**: k = 6 gera sistema impossível.

### Sistema com uma equação do 2º grau

Se uma equação é do 2º grau, como y = x² e y = x + 2, use substituição: x² = x + 2, ou seja, x² − x − 2 = 0, com raízes 2 e −1. Há dois pontos de solução: (2, 4) e (−1, 1).

Um sistema com duas equações **proporcionais** não tem solução única, porque a segunda repete a primeira. Duas equações só determinam duas incógnitas quando trazem informações diferentes. Em sistemas como 3x + 2y = 43 e 6x + 4y = 86, há uma só informação repetida.

```mermaid Passos para resolver um problema com sistema
flowchart LR
  A["Definir incógnitas"] --> B["Escrever as equações"]
  B --> C["Escolher o método"]
  C --> D["Resolver e conferir no enunciado"]
```

## Mapa da seção

A tabela resume os conceitos e os procedimentos.

| Tema | Ideia | Verificação |
| --- | --- | --- |
| Equação do 1º grau | ax + b = 0, uma raiz | substituir na equação |
| Identidade ou impossível | letra desaparece | verdade ou falsidade |
| Substituição | isolar e trocar | duas incógnitas |
| Adição | coeficientes opostos | somar equações |
| Classificação | D ≠ 0 ou D = 0 | SPD, SPI, SI |

### Para fixar

- A equação do 1º grau ax + b = 0, com a ≠ 0, tem a única raiz −b/a.
- Fazer a mesma operação nos dois lados mantém a solução, exceto multiplicar ou dividir por zero.
- Se a incógnita desaparece, a equação é impossível ou é identidade.
- Um sistema exige, em regra, tantas equações independentes quantas incógnitas.
- Substituição, adição e comparação dão o mesmo resultado.
- D ≠ 0 indica solução única; D = 0 indica infinitas soluções ou nenhuma.
- Retas concorrentes, coincidentes e paralelas correspondem a SPD, SPI e SI.
