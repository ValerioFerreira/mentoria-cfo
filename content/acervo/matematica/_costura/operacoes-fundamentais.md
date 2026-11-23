# Matéria-prima da costura de matematica/operacoes-fundamentais

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de matematica/a01/s02

A multiplicação e a divisão representam ferramentas poderosas de escalonamento quantitativo na aritmética. Em operações de defesa civil e segurança pública, calcular a capacidade de transporte de frotas e dimensionar rações operacionais exige domínio dessas operações. Também demanda distribuição equitativa de efetivos por turnos de guarda e conferência de escalas de plantão.

Neste capítulo, estudaremos a multiplicação como soma de parcelas repetidas, o algoritmo dos produtos parciais e suas propriedades formais. Em seguida, analisaremos a divisão euclidiana, a relação fundamental do resto e os critérios práticos de divisibilidade. Esses conceitos são cobrados com rigor técnico nas provas.

> [!objetivos]
> - Compreender a multiplicação como adição repetida de fatores e dominar seu algoritmo armado.
> - Aplicar as propriedades comutativa, associativa, distributiva e os elementos neutro e absorvente.
> - Dominar a relação fundamental da divisão euclidiana: D = d · q + r, com 0 ≤ r < d.
> - Executar o algoritmo da chave com registro correto de zeros intermediários no quociente.
> - Identificar e aplicar com rapidez os critérios de divisibilidade por 2, 3, 4, 5, 6, 8, 9 e 10.

### Mapa e Para fixar de matematica/a01/s02

## Mapa do Capítulo

```mermaid Mapa Conceitual do Capitulo
flowchart TD
    M_OP_BAS2["Operacoes Fundamentais II"]
    M_OP_BAS2 --> M_MULT["Multiplicacao: Soma repetida, Produtos Parciais e Propriedades (Neutro 1, Absorvente 0)"]
    M_OP_BAS2 --> M_DIV["Divisao Euclidiana: D = d · q + r com 0 ≤ r < d (Resto maximo: d - 1)"]
    M_OP_BAS2 --> M_CHAVE["Algoritmo da Chave: Atencao aos zeros intermediarios no quociente"]
    M_OP_BAS2 --> M_CRIT["Criterios de Divisibilidade: Regras para 2, 3, 4, 5, 6, 8, 9 e 10"]
```

---

### Para fixar

- **Multiplicação**: adição de parcelas iguais; fatores e produto; comutativa e associativa.
- **Elementos especiais do produto**: elemento neutro é 1; elemento absorvente é 0.
- **Identidade fundamental da divisão**: `D = d · q + r`, com a restrição obrigatória de que `0 ≤ r < d`.
- **Resto máximo**: o maior resto admissível em uma divisão inteira por um divisor `d` é sempre `d - 1`.
- **Zeros no quociente**: ao descer um dígito que não atinja o divisor, registra-se zero no quociente antes de descer o próximo algarismo.
- **Divisibilidade por 3 e 9**: verifica-se pela soma dos algarismos do número.
- **Divisibilidade por 6**: exige que o número seja par (divisível por 2) e tenha soma dos algarismos múltiplo de 3.
- **Divisibilidade por 5 e 10**: por 5 termina em 0 ou 5; por 10 termina estritamente em zero.
