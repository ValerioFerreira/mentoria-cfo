# Matéria-prima da costura de informatica/excel-funcoes-matematicas-estatisticas

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/a06/s07

O domínio rigoroso das funções matemáticas e estatísticas no Microsoft Excel e no Microsoft 365 é indispensável em concursos. Nas provas, as questões exigem muito mais do que a simples identificação de nomes de fórmulas. O examinador cobra o cálculo do resultado numérico exato, a compreensão da ordem de precedência matemática e a interpretação de intervalos e critérios condicionais.

Compreender a sintaxe das funções de arredondamento, a mecânica da família da soma simples e condicional, a distinção entre contagens numéricas e de valores preenchidos, bem como as medidas de tendência central e de extremos, assegura pontuação decisiva. O candidato deve dominar os separadores canônicos do Excel em português: o ponto e vírgula (`;`) para separar argumentos distintos e os dois-pontos (`:`) para delimitar intervalos contíguos de células.

> [!objetivos]
> - Aplicar as constantes e operadores matemáticos com destaque para as funções `PI`, `POTÊNCIA`, `TRUNCAR`, `INT` e `PAR`.
> - Dominar a sintaxe e a lógica de processamento de `SOMA`, `SOMAQUAD`, `SOMASE` e `SOMASES`.
> - Diferenciar com exatidão as contagens realizadas por `CONT.NÚM`, `CONT.VALORES`, `CONTAR.VAZIO`, `CONT.SE` e `CONT.SES`.
> - Calcular medidas estatísticas essenciais: média aritmética com `MÉDIA` e `MÉDIAA`, mediana com `MED` e moda com `MODO`.
> - Extrair valores extremos por meio de `MÍNIMO`, `MÁXIMO`, `MENOR` e `MAIOR`, dominando a obrigatoriedade do argumento de posição.

### Mapa e Para fixar de informatica/a06/s07

## Mapa do Capítulo

O fluxograma integrado abaixo sintetiza o processo decisório para identificação e aplicação das funções matemáticas e estatísticas fundamentais do Microsoft Excel:

```mermaid Decisão de Funções Matemáticas e Estatísticas
flowchart TD
    Inicio["Demanda de Cálculo na Planilha"] --> Tipo{"Qual é o objetivo principal?"}
    
    Tipo -->|"Somar valores"| FSoma{"Há condições lógicas?"}
    FSoma -->|"Sem condição"| S1["SOMA(A1:A10)"]
    FSoma -->|"1 condição"| S2["SOMASE(int; crit; [soma])"]
    FSoma -->|"Várias condições (E)"| S3["SOMASES(soma; int1; crit1; ...)"]
    
    Tipo -->|"Contar células"| FCont{"Qual o conteúdo da célula?"}
    FCont -->|"Apenas números e datas"| C1["CONT.NÚM(intervalo)"]
    FCont -->|"Qualquer dado não vazio"| C2["CONT.VALORES(intervalo)"]
    FCont -->|"Contagem com critérios"| C3["CONT.SE / CONT.SES"]
    
    Tipo -->|"Medidas centrais"| FCen{"Qual indicador estatístico?"}
    FCen -->|"Média aritmética"| M1["MÉDIA (ignora texto) vs MÉDIAA"]
    FCen -->|"Valor do meio"| M2["MED (ordena e obtém centro)"]
    FCen -->|"Valor mais repetido"| M3["MODO / MODO.ÚNICO (frequência)"]
    
    Tipo -->|"Extremos"| FExt{"Qual a posição exigida?"}
    FExt -->|"Maior ou menor absoluto"| E1["MÁXIMO / MÍNIMO"]
    FExt -->|"k-ésima posição ordinal"| E2["MAIOR(int; k) / MENOR(int; k)"]
```

*Figura 4: Fluxograma lógico para seleção analítica de fórmulas matemáticas e estatísticas no Excel.*

---

### Para fixar

1. **Constante `PI` e potência**: a função `=PI()` retorna a constante matemática com 15 casas e nunca admite argumentos internos; a função `=POTÊNCIA(base; exp)` equivale ao operador `^`.
2. **Arredondamento e truncamento**: a função `TRUNCAR` corta as casas sem arredondar; a função `INT` arredonda para baixo (ambas divergem nos negativos, onde `INT(-3,55) = -4` e `TRUNCAR(-3,55) = -3`).
3. **Mecânica do `PAR`**: arredonda para longe do zero até atingir o próximo inteiro par (`PAR(35) = 36`).
4. **Sintaxe do `SOMASE`**: recebe o intervalo testado, o critério e, por último de forma opcional, o intervalo de soma.
5. **Inversão no `SOMASES`**: exige o intervalo de soma obrigatoriamente na primeira posição, associando múltiplos pares sob o operador lógico restritivo E.
6. **Contagem numérica versus de valores**: `CONT.NÚM` computa apenas números e datas; `CONT.VALORES` contabiliza qualquer célula preenchida, incluindo textos e erros.
7. **Mediana e moda**: `MED` ordena a amostra e captura o valor central (média dos dois do meio se a quantidade for par); `MODO` retorna o valor de maior frequência repetida.
8. **Resto da divisão**: a função matemática `MOD(número; divisor)` devolve o resto inteiro da divisão e não guarda relação com a moda estatística.
9. **Extremos parametrizados**: `MAIOR(matriz; k)` e `MENOR(matriz; k)` exigem obrigatoriamente o parâmetro ordinal `k` na segunda posição, correspondendo ao `MÁXIMO` e `MÍNIMO` quando `k = 1`.
