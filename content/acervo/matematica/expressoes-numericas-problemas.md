---
id: "matematica/expressoes-numericas-problemas"
titulo: "Expressões numéricas e situações-problema"
objetivo: ""
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "34-43"}]
edital: ["geral:1.1", "pcpe:15"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-76"
fontes: ["Apostila teórica Aula 01 — MentorIA — consultado em 2026-11-01"]
notas: ""
costura: "pendente"
origem: [{"trecho": "matematica/a01/s04", "partes": ["Modelagem Aritmética de Situações-Problema", "Expressões Numéricas e Hierarquia Operatória"]}]
blocos: [{"titulo": "Modelagem Aritmética de Situações-Problema", "trecho": "matematica/a01/s04"}, {"titulo": "Expressões Numéricas e Hierarquia Operatória", "trecho": "matematica/a01/s04"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## Modelagem Aritmética de Situações-Problema

Resolver uma situação-problema exige transcrever o enunciado da linguagem natural para a linguagem matemática. O candidato deve identificar com clareza as incógnitas. Também precisa reconhecer os dados fixos e a pergunta da questão:

### Conceito de Maioria Absoluta
Um problema clássico envolve eleições e quóruns de votação. A maioria simples exige apenas o maior número de votos entre os concorrentes. Já a maioria absoluta exige mais da metade do total de votantes:
- Exemplo da página 35 da fonte: em uma votação com 236 pessoas, qual é a maioria absoluta?
  - A metade exata vale `236 / 2 = 118`.
  - A regra exige estritamente mais da metade. Logo, 118 votos não bastam.
  - São necessários pelo menos `118 + 1 = 119` votos para atingir a maioria absoluta.

### Modelagem de Custos com Parcela Fixa e Variável
Muitos problemas descrevem custos compostos por taxa fixa somada a tarifa unitária:
- Uma empresa cobra taxa fixa de R$ 600,00 mais tarifa de R$ 15,00 por participante.
  - O custo total `V` em função do número `p` de pessoas é: `V = 600 + 15p`.
  - Para um contingente de `p = 50` bombeiros:
    `V = 600 + 15 · 50 = 600 + 750 = 1.350` reais.

```mermaid Etapas de Resolucao de Situacoes Problema
flowchart TD
    ETAPAS["Resolucao de Situacoes-Problema"]
    ETAPAS --> E1["Leitura e Identificacao de Variaveis e Incognitas"]
    ETAPAS --> E2["Traducao Textual para Relacao Matematica"]
    ETAPAS --> E3["Execucao Rigorosa das Operacoes Aritmeticas"]
    ETAPAS --> E4["Validacao do Resultado no Contexto do Enunciado"]
```

---

## Expressões Numéricas e Hierarquia Operatória

Uma expressão numérica encadeia várias operações aritméticas. Elas devem ser processadas seguindo uma ordem mandatória de precedência. Ignorar essa hierarquia conduz a erros graves de gabarito:

### Ordem de Eliminação de Agrupamentos
Quando a expressão apresenta sinais gráficos de associação, a resolução processa-se de dentro para fora:
1. Primeiro eliminam-se os termos dentro dos **parênteses** `( )`.
2. Em seguida, resolvem-se as operações no interior dos **colchetes** `[ ]`.
3. Por último, processam-se as operações encerradas pelas **chaves** `{ }`.

### Precedência das Operações Matemáticas
Dentro de cada nível de agrupamento, as operações obedecem à seguinte ordem estrita:
1. **Primeira Prioridade**: potências e raízes, na ordem em que aparecem.
2. **Segunda Prioridade**: multiplicações e divisões, resolvidas da esquerda para a direita. Não há preferência arbitrária entre multiplicação e divisão.
3. **Terceira Prioridade**: adições e subtrações, resolvidas da esquerda para a direita.

```mermaid Hierarquia de Operacoes Numericas
flowchart TD
    HIER["Precedencia Operatoria"]
    HIER --> AGRUP["1. Agrupamentos: ( ) -> [ ] -> { }"]
    HIER --> NIVEL1["2. Potencias e Radicais"]
    HIER --> NIVEL2["3. Multiplicacoes e Divisoes (esquerda para direita)"]
    HIER --> NIVEL3["4. Adicoes e Subtracoes (esquerda para direita)"]
```

- Exemplo demonstrativo 1: calcule `20 - 3 · 2 + 4`.
  - Primeiro efetua-se a multiplicação prioritária: `3 · 2 = 6`.
  - A expressão reduz-se a: `20 - 6 + 4`.
  - Operando da esquerda para a direita: `20 - 6 = 14`; e `14 + 4 = 18`.
  - Erro comum a evitar: jamais faça `20 - 3 = 17` antes da multiplicação, o que resultaria em `17 · 2 + 4 = 38` (completamente errado).
- Exemplo demonstrativo 2 (com parênteses e colchetes): calcule `50 - [ 12 + (8 - 3 · 2)² ] ÷ 4`.
  - No interior dos parênteses: `3 · 2 = 6`. Logo, `8 - 6 = 2`.
  - A expressão torna-se: `50 - [ 12 + 2² ] ÷ 4`.
  - Resolve-se a potência interna: `2² = 4`.
  - No interior dos colchetes: `12 + 4 = 16`.
  - A expressão reduz-se a: `50 - 16 ÷ 4`.
  - Efetua-se a divisão antes da subtração: `16 ÷ 4 = 4`.
  - Finaliza-se o cálculo: `50 - 4 = 46`.

> [!pegadinha]
> **Base Negativa com e sem Parênteses**: a presença de parênteses altera drasticamente o resultado da potenciação. Na expressão `(-1)²`, a base inteira é negativa e o expoente par produz `+1`. Na expressão `-1²`, apenas o número um está elevado ao quadrado, preservando o sinal negativo exterior, resultando em `-1`. Em expressões numéricas com sinais negativos encadeados, mantenha os parênteses até efetuar todas as potenciações.

---

[COSTURA: ## Mapa da seção e ### Para fixar]
