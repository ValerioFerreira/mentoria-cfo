# Matéria-prima da costura de informatica/excel-formulas-referencias

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/a06/s06

O domínio rigoroso dos mecanismos de fixação de coordenadas e das rotinas matemáticas nativas constitui o alicerce operacional dos cálculos no Microsoft Excel. Em atividades de segurança pública, defesa civil e comando operacional, planilhas gerenciais exigem fórmulas robustas que combinem referências imutáveis a alíquotas ou tabelas de parâmetros, cruzamento de dados entre relatórios externos e processamento aritmético exato de valores. Compreender o comportamento das células sob cópia ou movimentação assegura a integridade absoluta das análises estatísticas e financeiras da corporação.

> [!objetivos]
> - Diferenciar o comportamento posicional de referências relativas, absolutas e mistas durante a cópia de fórmulas.
> - Compreender a alternância sequencial de fixações acionada pelo atalho funcional F4.
> - Aplicar a sintaxe formal de vínculos externos entre abas da mesma pasta e entre arquivos independentes.
> - Dominar a mecânica de cálculo das funções matemáticas nativas: ARRED, FATORIAL, RAIZ, ÍMPAR, MOD e MULT.

### Mapa e Para fixar de informatica/a06/s06

## Mapa do capítulo

```mermaid Síntese de referências e funções matemáticas no Excel
flowchart TD
    A["Mecânica de Referências e Funções"] --> B["Tipos de Referências"]
    B --> B1["Relativa: A1 (Translada em cópia)"]
    B --> B2["Absoluta: $A$1 (Imutável com cifrão)"]
    B --> B3["Mista: $A1 ou A$1 (Trava linha ou coluna)"]
    B --> B4["Invariância: Ctrl+X preserva coordenadas"]
    
    A --> C["Referências Externas"]
    C --> C1["Mesma Pasta: =Planilha!Célula"]
    C --> C2["Nome com Espaço: ='Aba Longa'!A1"]
    C --> C3["Outro Arquivo: =[Pasta.xlsx]Aba!Célula"]
    
    A --> D["Estrutura das Funções"]
    D --> D1["Ponto e vírgula (;): Separa argumentos"]
    D --> D2["Dois-pontos (:): Intervalo contínuo"]
    D --> D3["Sem argumentos: =HOJE() e =ALEATÓRIO()"]
    
    A --> E["Rotinas Matemáticas"]
    E --> E1["ARRED: Positivo (decimais), Negativo (dezenas)"]
    E --> E2["FATORIAL: Multiplicação sucessiva até 1"]
    E --> E3["RAIZ: Raiz positiva; Erro #NÚM! em negativos"]
    E --> E4["ÍMPAR e PAR: Afastamento do marco zero"]
    E --> E5["MOD: Resto da divisão; Sinal segue o divisor"]
    E --> E6["MULT: Produto contínuo em lote"]
```

### Para fixar

- Referências relativas variam proporcionalmente ao serem copiadas, adaptando suas coordenadas às novas posições da grade.
- A referência absoluta (`$A$1`) utiliza o cifrão para travar simultaneamente a coluna e a linha contra qualquer adaptação.
- A tecla de atalho `F4` atua como um comutador cíclico de quatro fases entre formatos relativos, absolutos e mistos.
- Operações de recorte (`Ctrl + X`) ou de movimentação de células nunca alteram as fórmulas originais, preservando suas coordenadas.
- Referências a outras abas utilizam a sintaxe `=Planilha!Célula`, enquanto arquivos externos usam colchetes (`=[Pasta.xlsx]Aba!Célula`).
- O ponto e vírgula (`;`) separa argumentos individuais, enquanto os dois-pontos (`:`) delimitam intervalos contínuos de células.
- A função `ARRED` com parâmetro negativo arredonda grandezas inteiras para as potências de dez mais próximas (dezenas ou centenas).
- As funções `ÍMPAR` e `PAR` afastam os valores do marco zero, e o sinal retornado por `MOD` segue obrigatoriamente o sinal do divisor.
