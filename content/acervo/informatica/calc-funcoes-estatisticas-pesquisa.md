---
id: "informatica/calc-funcoes-estatisticas-pesquisa"
titulo: "Calc: funções estatísticas e de pesquisa"
objetivo: "Calcular contagens, médias, posições e buscas em tabelas com as funções estatísticas e de pesquisa do Calc."
materias: ["informatica"]
base: [{"aula": "informatica/a07", "paginas": "41-49"}]
edital: ["geral:7.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-04"
fontes: ["Ajuda do LibreOffice, Funções estatísticas parte 1 — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060181.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Funções estatísticas (MAIOR e MENOR) — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060183.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Funções estatísticas (MÉDIA, MED, MODO, MÍNIMO, MÁXIMO) — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060184.html — consultado em 2026-11-24", "Ajuda do LibreOffice, Funções de planilha (PROCV e PROCH) — https://help.libreoffice.org/latest/pt-BR/text/scalc/01/04060109.html — consultado em 2026-11-24"]
notas: "Texto reescrito por inteiro (mantidos os títulos ## de blocos); removida a parte 'Exercícios Práticos e Questões Comentadas' (questões dentro da teoria), também retirada de blocos. Corrigido MODO: em empate o Calc devolve o menor valor (o texto antigo dizia o primeiro)."
costura: "nenhuma"
origem: [{"trecho": "informatica/a07/s04", "partes": "todas"}]
blocos: [{"titulo": "Funções de Contagem: CONT.NÚM, CONT.VALORES, CONT.SE e CONT.SES", "trecho": "informatica/a07/s04"}, {"titulo": "Medidas de Tendência Central: MÉDIA, MED e MODO", "trecho": "informatica/a07/s04"}, {"titulo": "Extremos Absolutos e Posições Relativas: MÍNIMO, MÁXIMO, MENOR e MAIOR", "trecho": "informatica/a07/s04"}, {"titulo": "Funções de Pesquisa e Referência: PROCV e PROCH", "trecho": "informatica/a07/s04"}]
---
Depois de lançar os dados, quase sempre é preciso perguntar algo a eles: quantas ocorrências houve, qual a média do tempo de resposta, qual foi o terceiro maior consumo ou qual o ramal de um posto. O LibreOffice Calc responde com **funções estatísticas**, que contam e resumem números, e com **funções de pesquisa**, que localizam informações numa tabela. As provas pedem o resultado dessas fórmulas e exploram diferenças entre funções de nome parecido.

> [!objetivos]
> - Escolher entre CONT.NÚM, CONT.VALORES, CONT.SE e CONT.SES.
> - Calcular MÉDIA, MED e MODO e distinguir cada medida.
> - Obter extremos e posições com MÍNIMO, MÁXIMO, MENOR e MAIOR.
> - Montar buscas com PROCV e PROCH, exatas e aproximadas.

## Funções de Contagem: CONT.NÚM, CONT.VALORES, CONT.SE e CONT.SES

Contar não é somar: as funções desta família informam **quantas células** atendem a certa característica. A tabela compara as principais.

| Função | Conta | Sintaxe |
|---|---|---|
| **CONT.NÚM** | Células com números, inclusive datas e horas | `=CONT.NÚM(A1:A9)` |
| **CONT.VALORES** | Células não vazias, de qualquer tipo | `=CONT.VALORES(A1:A9)` |
| **CONTAR.VAZIO** | Células vazias | `=CONTAR.VAZIO(A1:A9)` |
| **CONT.SE** | Células que cumprem uma condição | `=CONT.SE(intervalo; critério)` |
| **CONT.SES** | Linhas que cumprem várias condições | `=CONT.SES(intervalo1; critério1; intervalo2; critério2)` |

Suponha o intervalo `A1:A5` com o número 15, o texto `Recife`, uma célula vazia, a data 24/11/2026 e o número 0.

- `=CONT.NÚM(A1:A5)` devolve **3**: o 15, a data e o zero.
- `=CONT.VALORES(A1:A5)` devolve **4**: tudo, menos a célula vazia.
- `=CONTAR.VAZIO(A1:A5)` devolve **1**.

Em intervalos, a CONT.NÚM ignora textos e vazios. A CONT.VALORES conta também mensagens de erro e textos vazios produzidos por fórmulas, porque a célula tem conteúdo.

Zero não é vazio: uma célula com **0** está preenchida: entra na CONT.NÚM, na CONT.VALORES e no cálculo da média.

### Contagem com condição

O **critério** vai entre aspas quando é texto ou comparação: `"Apto"`, `">=60"`, `"<>Folga"`. Um número simples pode ir sem aspas: `=CONT.SE(B2:B9;10)`. Para comparar com o valor de uma célula, junte o operador ao endereço: `">"&D1`.

Considere o quadro de um teste físico, base dos exemplos.

| Linha | A (nome) | B (idade) | C (resultado) |
|---|---|---|---|
| 2 | Ana | 24 | Apto |
| 3 | Bruno | 35 | Inapto |
| 4 | Carla | 41 | Apto |
| 5 | Davi | 29 | Apto |
| 6 | Elisa | 35 | Apto |

> [!resolvido] Uma e duas condições
> 1. Quantos têm 35 anos ou mais? `=CONT.SE(B2:B6;">=35")` conta 35, 41 e 35: **3**.
> 2. Quantos são aptos? `=CONT.SE(C2:C6;"Apto")`: **4**.
> 3. Aptos com menos de 30 anos? `=CONT.SES(B2:B6;"<30";C2:C6;"Apto")` conta as linhas 2 e 5: **2**.

Na CONT.SES, as condições valem **ao mesmo tempo** para a mesma linha (lógica do "e"), e os intervalos devem ter o mesmo tamanho. Ao contrário da SOMASES, não existe intervalo de soma.

Atenção aos limites: `">60"` e `">=60"` não são iguais, pois o primeiro deixa de fora quem tem **exatamente** 60. Leia se o enunciado diz "mais de" ou "a partir de".

## Medidas de Tendência Central: MÉDIA, MED e MODO

Essas três funções resumem um conjunto em um número representativo.

| Função | Medida | Como é obtida |
|---|---|---|
| **MÉDIA** | Média aritmética | Soma dos números dividida pela quantidade de números |
| **MED** | Mediana | Valor do meio da lista ordenada |
| **MODO** | Moda | Valor que mais se repete |

**MÉDIA** considera apenas os números. Textos e células vazias de um intervalo não entram nem na soma nem na divisão; o zero entra. Com 8, vazio e 4, a média é 6; com 8, 0 e 4, é 4.

**MED** ordena os valores antes de procurar o centro, de modo que a posição deles na planilha não importa:

- quantidade **ímpar**: a mediana é o elemento central. Em {14, 3, 9, 20, 5}, a ordem é 3, 5, **9**, 14, 20.
- quantidade **par**: é a média dos dois centrais. Em {12, 4, 10, 6}, a ordem é 4, **6**, **10**, 12, e a mediana é 8.

**MODO** devolve o valor mais frequente. Em {2, 7, 7, 3, 7, 2}, a moda é 7. Se dois valores empatam na maior frequência, o Calc devolve o **menor** deles; se nenhum valor se repete, a função retorna erro.

> [!resolvido] As três medidas no mesmo conjunto
> Tempos de resposta em minutos: 9, 6, 15, 6 e 14.
> 1. MÉDIA: (9 + 6 + 15 + 6 + 14) / 5 = 50 / 5 = **10**.
> 2. MED: ordenados 6, 6, **9**, 14, 15, resultado **9**.
> 3. MODO: o 6 aparece duas vezes, resultado **6**.

> [!pegadinha]
> Três nomes parecidos, três contas diferentes: **MED** é mediana (e não média), **MODO** é moda e **MOD** é o resto de uma divisão. Na mediana, ordenar a lista é obrigatório.

## Extremos Absolutos e Posições Relativas: MÍNIMO, MÁXIMO, MENOR e MAIOR

**MÍNIMO** e **MÁXIMO** devolvem o menor e o maior número de uma lista. Aceitam vários argumentos, misturando intervalos e valores: `=MÁXIMO(A1:A4; 100)`. Textos em intervalos são ignorados, e, se não houver número nenhum, o resultado é 0.

**MENOR** e **MAIOR** buscam uma **posição** na classificação. Têm exatamente dois argumentos: o conjunto de dados e a posição `k`.

- `=MAIOR(dados; k)` devolve o k-ésimo maior valor;
- `=MENOR(dados; k)` devolve o k-ésimo menor valor.

A tabela usa o intervalo `D1:D6` com os valores 18, 5, 27, 5, 31 e 12, que ordenados são 5, 5, 12, 18, 27, 31.

| Fórmula | Resultado | Observação |
|---|---|---|
| `=MÍNIMO(D1:D6)` | 5 | Menor valor |
| `=MÁXIMO(D1:D6)` | 31 | Maior valor |
| `=MAIOR(D1:D6;2)` | 27 | Segundo maior |
| `=MENOR(D1:D6;2)` | 5 | Valores repetidos ocupam posições seguidas |
| `=MENOR(D1:D6;3)` | 12 | Terceiro menor |
| `=MAIOR(D1:D6;1)` | 31 | Igual ao MÁXIMO |

Com `k` igual a 1, MAIOR equivale a MÁXIMO, e MENOR, a MÍNIMO. O `k` é **obrigatório**: sem ele, a fórmula está incompleta. Se `k` for maior que a quantidade de números, o resultado é erro.

> [!pegadinha]
> Em `=MAIOR(A1:A8;3)`, o número 3 é a **posição**, não um valor a comparar nem a quantidade de resultados. Já em `=MÁXIMO(A1:A8;3)`, o 3 é **mais um número** da lista.

Combinadas, essas funções resumem dados sem que se ordene a planilha: `=MAIOR(C2:C40;1)+MAIOR(C2:C40;2)` soma os dois maiores gastos de combustível do período.

## Funções de Pesquisa e Referência: PROCV e PROCH

As funções de pesquisa localizam um valor numa tabela e trazem uma informação relacionada a ele. **PROCV** é a procura **vertical**: percorre uma coluna de cima para baixo. **PROCH** é a **horizontal**: percorre uma linha da esquerda para a direita.

    =PROCV(valor_procurado; matriz; índice_da_coluna; ordenado)

| Argumento | Significado |
|---|---|
| **valor procurado** | O que se quer achar: texto, número ou célula |
| **matriz** | O intervalo da tabela; a busca é feita na **primeira coluna** dele |
| **índice da coluna** | Posição, **dentro da matriz**, da coluna que traz a resposta (1, 2, 3…) |
| **ordenado** | `FALSO` ou 0: busca exata. `VERDADEIRO`, 1 ou omitido: busca aproximada |

Observe a tabela de postos, no intervalo `B2:D5`.

| Linha | B (código) | C (posto) | D (ramal) |
|---|---|---|---|
| 2 | P10 | Boa Viagem | 201 |
| 3 | P20 | Casa Amarela | 305 |
| 4 | P30 | Várzea | 412 |
| 5 | P40 | Ibura | 518 |

> [!resolvido] Busca exata
> `=PROCV("P30";B2:D5;3;FALSO)`
> 1. Procura `P30` na coluna B, a primeira da matriz, e o encontra na linha 4.
> 2. Conta três colunas **a partir da matriz**: B é 1, C é 2, D é 3.
>
> Resposta: **412**.

Para achar o ramal a partir do **nome** do posto, a matriz precisa começar na coluna C: `=PROCV("Ibura";C2:D5;2;FALSO)` devolve 518. A PROCV não procura à esquerda: a chave sempre fica na primeira coluna da matriz, e o índice conta dali para a direita.

Com `FALSO`, a tabela pode estar em qualquer ordem; se o valor não existir, surge o erro `#N/D` (não disponível). Se o índice for maior que o número de colunas da matriz, a fórmula também retorna erro.

### Busca aproximada

Com o último argumento `VERDADEIRO` ou omitido, o Calc supõe a primeira coluna em **ordem crescente**. Se não achar o valor, fica com o **maior valor menor** que o procurado. É o que se usa em faixas.

| A (nota mínima) | B (conceito) |
|---|---|
| 0 | Insuficiente |
| 50 | Regular |
| 70 | Bom |
| 90 | Ótimo |

Com essa tabela em `A1:B4` (sem o cabeçalho), `=PROCV(82;A1:B4;2;VERDADEIRO)` não encontra 82, recua até 70 e devolve **Bom**.

> [!pegadinha]
> Omitir o quarto argumento **não** significa busca exata. O padrão é a busca **aproximada**, que, numa lista fora de ordem, pode trazer um resultado errado sem avisar.

### Pesquisa horizontal

    =PROCH(valor_procurado; matriz; índice_da_linha; ordenado)

A lógica é a mesma, com linhas e colunas trocadas: a busca acontece na **primeira linha** da matriz, e a resposta vem da linha indicada, na mesma coluna. Se a linha 1 traz os meses `Jan`, `Fev` e `Mar` em `B1:D1` e a linha 3 traz as ocorrências 42, 38 e 51, então `=PROCH("Mar";B1:D3;3;FALSO)` devolve **51**.

Para memorizar: a pesquisa **vertical** desce a primeira coluna e anda para a direita; a **horizontal** percorre a primeira linha e desce.

## Mapa da seção

O esquema ajuda a escolher a função pela pergunta.

```mermaid Escolha da função pela pergunta
flowchart TD
  Q["O que preciso saber?"] --> C["Quantas células"]
  Q --> R["Um valor representativo"]
  Q --> P["Extremo ou posição"]
  Q --> B["Dado ligado a uma chave"]
  C --> C1["CONT.NÚM, CONT.VALORES, CONT.SE, CONT.SES"]
  R --> R1["MÉDIA, MED, MODO"]
  P --> P1["MÍNIMO, MÁXIMO, MENOR, MAIOR"]
  B --> B1["PROCV na coluna, PROCH na linha"]
```

### Para fixar

- CONT.NÚM conta números e datas; CONT.VALORES conta tudo o que não está vazio.
- CONT.SE aceita uma condição; CONT.SES exige que todas sejam cumpridas na mesma linha.
- Na MÉDIA, textos e vazios ficam de fora, mas o zero entra.
- MED ordena os dados; com quantidade par, faz a média dos dois centrais.
- MODO devolve o valor mais repetido e, em empate, o menor deles.
- MAIOR e MENOR exigem o conjunto e a posição `k`.
- PROCV busca na primeira coluna da matriz, e o índice é contado dentro dela.
- `FALSO` pede busca exata; o padrão omitido é a aproximada, que exige ordem crescente.
- PROCH busca na primeira linha e devolve o valor de outra linha, na mesma coluna.
