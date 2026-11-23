---
id: "matematica/divisibilidade-mmc-mdc"
titulo: "Divisibilidade, números primos, MMC e MDC"
objetivo: ""
materias: ["matematica"]
base: [{"aula": "matematica/a01", "paginas": "16-20"}, {"aula": "matematica/a03", "paginas": "5-8"}, {"complemento": "mat-complementos-edital.md", "parte": "3. Divisibilidade, fatoração, MDC e MMC (item 1.3)"}]
edital: ["geral:1.3", "geral:1.4"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-76, AGENTE-MATC-79"
fontes: ["Apostila teórica Aula 01 — MentorIA — consultado em 2026-11-01", "material-base: matematica/a03"]
notas: ""
costura: "pendente"
origem: [{"trecho": "matematica/a01/s02", "partes": ["Critérios Práticos de Divisibilidade"]}, {"trecho": "matematica/a03/s01", "partes": ["Múltiplos, números primos e divisibilidade", "Determinação do Mínimo Múltiplo Comum (MMC)"]}]
blocos: [{"titulo": "Critérios Práticos de Divisibilidade", "trecho": "matematica/a01/s02"}, {"titulo": "Múltiplos, números primos e divisibilidade", "trecho": "matematica/a03/s01"}, {"titulo": "Determinação do Mínimo Múltiplo Comum (MMC)", "trecho": "matematica/a03/s01"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## Critérios Práticos de Divisibilidade

Os critérios de divisibilidade permitem verificar se um número inteiro é divisível por outro sem necessidade de armar a conta completa:

| Divisor | Critério Prático de Reconhecimento | Exemplo de Aplicação |
|---|---|---|
| **Por 2** | O número deve ser par (terminar em 0, 2, 4, 6 ou 8). | 1.458 é divisível por 2 (termina em 8). |
| **Por 3** | A soma de todos os seus algarismos deve ser múltiplo de 3. | 7.416 -> 7+4+1+6 = 18 (18 é divisível por 3). |
| **Por 4** | Os dois últimos algarismos formam um número divisível por 4 ou terminam em 00. | 5.324 é divisível por 4 (24 é múltiplo de 4). |
| **Por 5** | O algarismo final das unidades é 0 ou 5. | 8.945 é divisível por 5 (termina em 5). |
| **Por 6** | O número deve ser divisível por 2 e por 3 simultaneamente. | 4.122 é par e a soma dos dígitos é 9 (divisível por 6). |
| **Por 8** | Os três últimos algarismos formam um múltiplo de 8 ou terminam em 000. | 12.048 é divisível por 8 (048 é múltiplo de 8). |
| **Por 9** | A soma de todos os seus algarismos deve ser múltiplo de 9. | 28.539 -> 2+8+5+3+9 = 27 (múltiplo de 9). |
| **Por 10** | O algarismo final das unidades é obrigatoriamente 0. | 50.480 é divisível por 10 (termina em zero). |

```mermaid Criterios Rapidos de Divisibilidade
flowchart TD
    TESTE_D["Verificacao de Divisibilidade"]
    TESTE_D --> C2["Por 2: Termina em par"]
    TESTE_D --> C3["Por 3: Soma dos digitos e multiplo de 3"]
    TESTE_D --> C5["Por 5: Termina em 0 ou 5"]
    TESTE_D --> C6["Por 6: Cumpre C2 e C3 juntos"]
    TESTE_D --> C9["Por 9: Soma dos digitos e multiplo de 9"]
```

---

## Múltiplos, números primos e divisibilidade

Os múltiplos de um inteiro positivo n decorrem do produto n · k, com k natural (0, 1, 2, ...). Há infinitos múltiplos para todo número natural não nulo. Um número natural maior que 1 é primo quando possui exatamente dois divisores naturais: 1 e ele mesmo. O número 2 é o único primo par; os demais são ímpares.

A sucessão dos primeiros primos compreende 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 e 47. De acordo com o Teorema Fundamental da Aritmética, todo número composto decompõe-se de forma única em fatores primos.

```mermaid Sucessão inicial dos números primos
flowchart LR
    A["Números Primos"] --> B["2, 3, 5, 7"]
    A --> C["11, 13, 17, 19"]
    A --> D["23, 29, 31, 37"]
    A --> E["41, 43, 47..."]
```

Os critérios práticos de divisibilidade facilitam a fatoração: divisível por 2 se o final for par; por 3 se a soma dos algarismos for múltipla de 3; e por 5 se terminar em 0 ou 5. Esses critérios aceleram os cálculos sem exigir divisões longas.

## Determinação do Mínimo Múltiplo Comum (MMC)

O Mínimo Múltiplo Comum (MMC) de inteiros positivos é o menor número natural não nulo divisível por todos eles. Seu cálculo realiza-se com a decomposição simultânea em fatores primos, dividindo-se os números até que todos atinjam 1. O MMC é o produto dos divisores primos utilizados.

| Etapa | Valores em fatoração | Divisor primo |
| :--- | :--- | :--- |
| Inicial | 5, 10, 15, 20, 50 | 2 |
| Divisão por 2 | 5, 5, 15, 10, 25 | 2 |
| Divisão por 2 | 5, 5, 15, 5, 25 | 3 |
| Divisão por 3 | 5, 5, 5, 5, 25 | 5 |
| Divisão por 5 | 1, 1, 1, 1, 5 | 5 |
| Final | 1, 1, 1, 1, 1 | Produto: 2² · 3 · 5² = 300 |

O MMC entre 5, 10, 15, 20 e 50 resulta em 300. Propriedades úteis simplificam o cálculo:
1. *Eliminação de divisores:* se um número divide outro presente no conjunto, pode ser descartado do cálculo (5 e 10 dividem 50).
2. *Múltiplo global:* se um termo é divisível por todos os outros, ele próprio é o MMC.
3. *Primos entre si:* se não compartilham fatores primos, o MMC é o produto direto entre eles.

[COSTURA: ## Mapa da seção e ### Para fixar]
