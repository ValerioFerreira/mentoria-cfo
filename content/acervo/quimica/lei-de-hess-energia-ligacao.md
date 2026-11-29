---
id: "quimica/lei-de-hess-energia-ligacao"
titulo: "Lei de Hess e energia de ligação"
objetivo: "Calcular variações de entalpia pela soma de etapas, pela lei de Hess, e pelas energias das ligações rompidas e formadas."
materias: ["quimica"]
base: [{"aula": "quimica/a12", "paginas": "22-25"}]
edital: ["geral:2.2a", "geral:2.2b"]
prerequisitos: ["quimica/termoquimica-entalpia"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 5.3 Enthalpy (lei de Hess e entalpias de formação) — https://openstax.org/books/chemistry-2e/pages/5-3-enthalpy — consultado em 2026-11-25", "OpenStax Chemistry 2e, 7.5 Strengths of Ionic and Covalent Bonds — https://openstax.org/books/chemistry-2e/pages/7-5-strengths-of-ionic-and-covalent-bonds — consultado em 2026-11-25"]
notas: "Passa um pouco da faixa usual (1.620 palavras; referência 1.290) porque o material-base é quase só exercício e a seção precisa explicar os dois métodos. Aviso de cobertura por números e palavras de exercícios do texto-base."
---

Nem toda reação pode ser feita num calorímetro: algumas são lentas, outras param no meio ou formam misturas. Ainda assim, é possível saber o calor envolvido, somando reações já medidas ou comparando as ligações que se rompem com as que se formam. Esta seção apresenta os dois métodos, muito usados em cálculos de prova.

A variação de entalpia, ΔH = H(produtos) − H(reagentes), é o calor trocado à pressão constante. Ela é negativa em processos exotérmicos e positiva em endotérmicos.

> [!objetivos]
> - Enunciar a lei de Hess e justificar por que ela vale.
> - Inverter, multiplicar e somar equações termoquímicas para chegar a uma reação desejada.
> - Calcular ΔH a partir das energias de ligação.
> - Reconhecer os limites das energias médias de ligação.

## Lei de Hess

A **lei de Hess** afirma que, se uma reação pode ser escrita como a soma de várias etapas, o seu ΔH é a **soma dos ΔH das etapas**. Isso vale mesmo que as etapas nunca ocorram daquele modo.

A razão é que a entalpia é uma **função de estado**: o ΔH depende apenas do estado inicial e do final, e não do caminho. Descer do décimo andar ao térreo em uma viagem ou com paradas produz a mesma diferença de altura.

O esquema mostra dois caminhos entre o carbono e o dióxido de carbono.

```mermaid Dois caminhos de grafite a dióxido de carbono com a mesma variação total
flowchart LR
  A[C grafite e O2] -->|ΔH = −393,5 kJ| C[CO2]
  A -->|ΔH1 = −110,5 kJ| B[CO e meio O2]
  B -->|ΔH2 = −283,0 kJ| C
```

Pela rota indireta, −110,5 + (−283,0) = −393,5 kJ, o mesmo valor da direta. Por isso se calcula a formação do CO, difícil de medir isoladamente, porque a queima do carbono sempre produz um pouco de CO₂: ΔH(C → CO) = −393,5 − (−283,0) = −110,5 kJ.

### Regras de manipulação

A tabela indica o que acontece com o ΔH em cada operação.

| Operação na equação | Efeito no ΔH |
| --- | --- |
| Inverter o sentido | troca o sinal |
| Multiplicar os coeficientes por n | multiplica por n |
| Dividir os coeficientes por n | divide por n |
| Somar equações | soma os valores |

Na soma, uma substância que aparece dos dois lados **no mesmo estado físico** se cancela, na quantidade comum. H₂O(l) e H₂O(g) não se cancelam, porque são estados diferentes.

### Como montar a soma

1. Escreva a equação **alvo**.
2. Para cada substância que aparece em **uma só** das equações dadas, ajuste aquela equação: lado certo (inverta se preciso) e coeficiente certo (multiplique).
3. Deixe por último substâncias que aparecem em várias, como O₂; elas se acertam sozinhas.
4. Some, cancele e confira se o resultado é a equação alvo.
5. Some os ΔH já modificados.

As equações dadas são as **reações parciais**, e a equação procurada é a **reação global**. O ponto de partida mais seguro é a substância que só aparece em uma das parciais, porque ela decide sem dúvida se aquela equação deve ser invertida e por quanto deve ser multiplicada. Quando uma mesma substância sobra dos dois lados em quantidades diferentes, corta-se a parte comum e o excedente permanece no lado que tinha mais. Por exemplo, 3 H₂O nos produtos e 1 H₂O nos reagentes deixam 2 H₂O nos produtos.

> [!resolvido] Formação do acetileno
> **Enunciado:** calcule o ΔH de 2 C(grafite) + H₂(g) → C₂H₂(g), dados: (I) C + O₂ → CO₂, ΔH = −393,5 kJ; (II) H₂ + ½ O₂ → H₂O(l), ΔH = −285,8 kJ; (III) C₂H₂ + 5/2 O₂ → 2 CO₂ + H₂O(l), ΔH = −1.300 kJ.
>
> **Raciocínio:** são necessários 2 mol de C à esquerda: I × 2 (−787,0). Um mol de H₂ à esquerda: II como está (−285,8). C₂H₂ deve estar à direita: III invertida (+1.300). A soma cancela 2 CO₂, 1 H₂O e 5/2 O₂.
>
> **Resposta:** ΔH = −787,0 − 285,8 + 1.300 = +227,2 kJ por mol de acetileno.

O resultado positivo mostra que o acetileno tem entalpia maior que a dos elementos, um composto **endotérmico**.

> [!pegadinha] Sinal e multiplicador juntos
> Um item típico inverte uma equação e esquece o sinal, ou multiplica os coeficientes e mantém o ΔH. Toda alteração da equação precisa aparecer no valor.

### Entalpias de formação são um caso da lei

A fórmula ΔH° = Σ n·ΔH°f(produtos) − Σ n·ΔH°f(reagentes) decorre da lei de Hess. Ela imagina que os reagentes são **desmontados** nas substâncias simples (o inverso da formação, por isso o sinal negativo) e que essas substâncias formam os produtos. Para a reação CaCO₃(s) → CaO(s) + CO₂(g), com ΔH°f de −1.207, −635 e −393,5 kJ/mol, tem-se ΔH° = (−635 − 393,5) − (−1.207) = +178,5 kJ. A decomposição do calcário absorve calor.

Em tabelas termodinâmicas, os valores costumam vir a 298 K e podem estar em J/mol. Para a reação 4 NH₃(g) + 5 O₂(g) → 4 NO(g) + 6 H₂O(g), com formações de −46.110 J/mol (NH₃), +90.250 J/mol (NO) e −241.818 J/mol (H₂O), tem-se 4 × 90.250 + 6 × (−241.818) − 4 × (−46.110) = −905.468 J, ou cerca de −905 kJ. O O₂ entra com zero.

> [!resolvido] Gás de água
> **Enunciado:** o carvão reage com vapor segundo C(s) + H₂O(g) → CO(g) + H₂(g). Obtenha o ΔH com (I) C + ½ O₂ → CO, ΔH = −110,5 kJ, e (II) H₂ + ½ O₂ → H₂O(g), ΔH = −241,8 kJ.
>
> **Raciocínio:** CO deve ficar à direita: I como está. H₂O(g) deve ficar à esquerda: II invertida, +241,8 kJ. O ½ O₂ aparece dos dois lados e se cancela.
>
> **Resposta:** ΔH = −110,5 + 241,8 = +131,3 kJ, processo endotérmico.

### Lei de Hess em diagramas

Num **diagrama de entalpia**, cada degrau é um estado, e a seta entre eles representa o ΔH. A soma das setas de um caminho é igual à de qualquer outro com o mesmo início e fim. Uma seta percorrida ao contrário entra com sinal trocado. Se o diagrama mostra os reagentes 46 kJ acima do produto, por mol de produto, a formação é exotérmica, com ΔH = −46 kJ, e a decomposição desse mol exige +46 kJ.

## Energia de ligação

A **energia de ligação** (ou entalpia de ligação) é a energia necessária para romper **um mol** de uma determinada ligação, com reagentes e produtos no **estado gasoso**. Romper ligação **sempre absorve** energia, e formar ligação **sempre libera** a mesma quantidade.

    H₂(g) → 2 H(g)    ΔH = +436 kJ

Quanto maior a energia, mais forte a ligação. Em geral, ligações múltiplas são mais fortes e mais curtas que as simples entre os mesmos átomos. A tabela reúne valores médios aproximados.

| Ligação | kJ/mol | Ligação | kJ/mol |
| --- | --- | --- | --- |
| H–H | 436 | O=O | 498 |
| C–H | 415 | O–H | 464 |
| C–C | 345 | N–H | 390 |
| C=C | 611 | N≡N | 946 |
| C≡C | 837 | H–Cl | 432 |
| C–O | 350 | Cl–Cl | 243 |

Os números variam um pouco entre tabelas. Use sempre os valores do enunciado.

### Como calcular

Imagine a reação em duas fases: primeiro rompem-se as ligações dos reagentes, formando átomos soltos; depois os átomos se unem nos produtos.

    ΔH = Σ E(ligações rompidas) − Σ E(ligações formadas)

Passos:

1. Desenhe as fórmulas estruturais, com todas as ligações.
2. Conte as ligações de cada tipo, **vezes o coeficiente** da equação.
3. Some a energia gasta nos reagentes e a liberada nos produtos.
4. Subtraia: rompidas menos formadas.

A ordem da subtração muda de um método para o outro. Com entalpias de formação, faz-se produtos menos reagentes. Com energias de ligação, são as quebradas (reagentes) menos as formadas (produtos).

> [!resolvido] Síntese da amônia
> **Enunciado:** calcule o ΔH de N₂(g) + 3 H₂(g) → 2 NH₃(g) com os valores da tabela.
>
> **Raciocínio:** rompidas: 1 N≡N (946) + 3 H–H (3 × 436 = 1.308) = 2.254 kJ. Formadas: cada NH₃ tem 3 N–H, logo 6 × 390 = 2.340 kJ.
>
> **Resposta:** ΔH = 2.254 − 2.340 = −86 kJ, próximo do valor experimental de cerca de −92 kJ.

> [!resolvido] Combustão do metano
> **Enunciado:** para CH₄(g) + 2 O₂(g) → CO₂(g) + 2 H₂O(g), use C–H = 415, O=O = 498, O–H = 464 e C=O (no CO₂) = 799 kJ/mol.
>
> **Raciocínio:** rompidas: 4 × 415 + 2 × 498 = 2.656 kJ. Formadas: o CO₂ tem 2 C=O (1.598) e as duas águas têm 4 O–H (1.856), total 3.454 kJ.
>
> **Resposta:** ΔH = 2.656 − 3.454 = −798 kJ.

A ligação C=O no dióxido de carbono é mais forte que a C=O média de outros compostos, e por isso o enunciado costuma dar o valor específico.

### Atalho e limites

Ligações que existem iguais dos dois lados podem ser canceladas, na quantidade comum, sem mudar o resultado. É útil em moléculas grandes, desde que a contagem seja cuidadosa.

O método fornece uma **estimativa**, porque:

- usa energias **médias**, e a força de uma ligação varia conforme a molécula;
- vale para o **estado gasoso**; se houver líquido ou sólido, é preciso somar a entalpia da mudança de estado;
- não considera interações especiais, como a ressonância do benzeno.

> [!pegadinha] Estado físico
> Se o enunciado pede a combustão com água **líquida**, o cálculo por ligações dá o valor para água gasosa. Falta somar a condensação, cerca de −44 kJ por mol de água.

## Mapa da seção

A tabela ajuda a escolher o método pelos dados.

| Dados do enunciado | Método | Conta |
| --- | --- | --- |
| Equações com ΔH | lei de Hess | ajustar e somar |
| ΔH°f das substâncias | formação | produtos − reagentes |
| Energias de ligação | ligações | rompidas − formadas |
| Várias combustões | Hess | combustões como etapas |

### Para fixar

- O ΔH de uma reação não depende do caminho: é a soma dos ΔH das etapas.
- Inverter troca o sinal; multiplicar a equação multiplica o ΔH.
- Só se cancelam substâncias iguais no mesmo estado físico.
- Romper ligações absorve energia; formá-las libera.
- ΔH ≈ energias rompidas menos energias formadas, em fase gasosa.
- Com entalpias de formação, a ordem é produtos menos reagentes.
- Energias médias dão valores aproximados.
