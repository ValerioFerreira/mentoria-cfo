---
id: "quimica/mol-massa-molar-volume-molar"
titulo: "Mol, massa molar e volume molar"
objetivo: ""
materias: ["quimica"]
base: [{"aula": "quimica/a00", "paginas": "63-68"}, {"aula": "quimica/a07", "paginas": "6-10"}]
edital: ["geral:1.2b", "geral:1.7b"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-77"
fontes: ["ATKINS, P.; JONES, L. Princípios de Química: questionando a vida moderna e o meio ambiente. 5. ed. — Porto Alegre: Bookman, 2012 — referência conferida em 2026-11-02", "BIPM. The International System of Units (SI). 9. ed., 2019 — https://www.bipm.org/en/publications/si-brochure — consultado em 2026-11-02"]
notas: ""
costura: "pendente"
origem: [{"trecho": "quimica/a00/s04", "partes": ["O Conceito de Mol e a Constante de Avogadro", "Massa Molar e Relação Fundamental da Quantidade de Matéria", "Volume Molar de Gases nas CNTP", "Exercício Resolvido Integrado"]}]
blocos: [{"titulo": "O Conceito de Mol e a Constante de Avogadro", "trecho": "quimica/a00/s04"}, {"titulo": "Massa Molar e Relação Fundamental da Quantidade de Matéria", "trecho": "quimica/a00/s04"}, {"titulo": "Volume Molar de Gases nas CNTP", "trecho": "quimica/a00/s04"}, {"titulo": "Exercício Resolvido Integrado", "trecho": "quimica/a00/s04"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## O Conceito de Mol e a Constante de Avogadro

Em química, a escala ordinária contém um número imenso de partículas atômicas. Para quantificar essas entidades, o Sistema Internacional adotou o **mol**:

### Analogia e Significado do Mol
O mol funciona como uma unidade de contagem de objetos. Ele equivale à dezena (10 unidades) ou à dúzia (12 unidades). Se pensarmos em ovos, uma dúzia reúne 12 ovos. Do mesmo modo, um mol de ovos teria `6,022 · 10²³` ovos. Um bilhão possui 9 zeros. Já a constante de Avogadro tem 23 zeros após o valor 6,022. O mol é uma coisa gigantesca em termos de contagem numérica:
- **1 mol** contém exatamente **`6,022 · 10²³` entidades elementares**.
- Essa grandeza chama-se **Constante de Avogadro** (`N_A = 6,022 · 10²³ mol⁻¹`).
- O valor foi fixado como o número de átomos em 12 gramas de carbono-12 (`¹²C`).
- As entidades contadas em mols dependem da substância. Podem ser átomos, moléculas, íons ou fórmulas mínimas de compostos iônicos.

```mermaid O Conceito de Mol como Unidade de Contagem
flowchart LR
    DUZ["Duzia = 12 unidades (ex.: 12 ovos)"]
    CENT["Centena = 100 unidades"]
    MOL["1 mol = 6,022 · 10²³ entidades elementares (Avogadro)"]
    MOL --> ATOM["Atomos (ex.: 1 mol de Fe = 6,022·10²³ atomos)"]
    MOL --> MOLC["Moleculas (ex.: 1 mol de H2O = 6,022·10²³ moleculas)"]
    MOL --> IONS["Ions (ex.: 1 mol de Na⁺ = 6,022·10²³ cations)"]
```

---

## Massa Molar e Relação Fundamental da Quantidade de Matéria

A **massa molar** (`M`) é a massa em gramas de 1 mol de substância. Sua unidade usual é o **grama por mol (`g/mol`)**:

### Coincidência Numérica entre u e g/mol
Existe uma ponte direta entre a escala atômica e a escala de laboratório:
- O valor numérico da massa molar em `g/mol` coincide com a massa molecular em `u`.
- Uma molécula de água (`H₂O`) pesa `18 u`. Logo, 1 mol de água pesa exatamente 18 gramas.
- Um átomo de carbono pesa `12 u`. Portanto, 1 mol de carbono pesa 12 gramas.
- Uma molécula de glicose (`C₆H₁₂O₆`) tem `180 u`. Logo, 1 mol de glicose tem 180 gramas.

### A Equação Fundamental da Quantidade de Matéria
A quantidade de matéria em mols (`n`) presente em uma massa `m` em gramas é:
**`n = m / M`**

Dessa fórmula derivam duas relações práticas:
- Para achar a massa: **`m = n · M`**.
- Para achar a massa molar: **`M = m / n`**.

Se pesarmos 100 gramas de dióxido de carbono (`CO₂`, `M = 44,01 g/mol`), obteremos `n = 100 / 44,01 ≈ 2,27 mol` (2,27mol). Ao medir grandezas de laboratório, lembre-se de que 1 kg tem 1000 gramas e 1 metro cúbico tem 1000 litros. As medidas padronizadas evitam erros operacionais.

```mermaid Relacao entre Massa e Quantidade de Materia
flowchart TD
    REL["Equacao Fundamental: n = m / M"]
    REL --> CALCN["Achar Mols: n = m / M (divide a massa pela massa molar)"]
    REL --> CALCM["Achar Massa: m = n · M (multiplica os mols pela massa molar)"]
    REL --> AVOG["Achar Numero de Particulas: N = n · 6,022 · 10²³"]
```

> [!bizu]
> **Pureza do Ouro e Contagem Atômica em Joias**:
> O ouro puro de 24 quilates possui 99,99% de pureza (mais de 99% de teor de ouro). Em uma joia de 19,2 quilates, a fração mássica vale `19,2 / 24 · 99,99% ≈ 79,99%` de ouro. Se pagamos por uma peça de 10 gramas desse metal, ela contém 8 gramas de ouro puro. Com a massa atômica de `196,9 g/mol`, calculamos `n = 8 / 196,9 ≈ 0,040 mol`. Multiplicando pela constante de Avogadro, obteremos cerca de `0,040 · 6,0 · 10²³ ≈ 2,4 · 10²²` átomos de ouro (1022 átomos). Essa análise quantitativa é clássica em exames da área pericial.
> `1 mol de qualquer substância = Massa Molar (em gramas) = 6,022 · 10²³ partículas`.
> Exemplo: para o gás carbônico (`CO₂`, `M = 44 g/mol`), temos: `1 mol de CO₂ = 44 gramas = 6,022 · 10²³ moléculas`. Se o problema fornecer 88 g de `CO₂`, deduz-se imediatamente que temos `88 / 44 = 2 mols`, contendo `2 · 6,022 · 10²³ = 1,204 · 10²⁴` moléculas.

---

## Volume Molar de Gases nas CNTP

O **volume molar** é o volume ocupado por exatamente 1 mol de qualquer substância no estado gasoso sob condições especificadas de temperatura e pressão:

### As Condições Normais de Temperatura e Pressão (CNTP)
Pela hipótese de Avogadro, volumes iguais de gases quaisquer, submetidos à mesma temperatura e pressão, contêm o mesmo número de moléculas:
- As CNTP clássicas adotadas em concursos definem a temperatura de **0 °C (273,15 K)** e a pressão de **1 atmosfera (1 atm = 760 mmHg = 101.325 Pa)**.
- Nessas condições, **1 mol de qualquer gás ideal ocupa o volume fixo de aproximadamente 22,4 litros**:
  **`V_molar = 22,4 L/mol (nas CNTP)`**

O volume total `V` ocupado por uma quantidade `n` de mols gasosos nas CNTP é calculado por:
**`V = n · 22,4 L`**

```mermaid Volume Molar nas CNTP
flowchart LR
    MOLGAS["1 mol de qualquer gas nas CNTP (0 °C e 1 atm)"]
    MOLGAS --> PART["6,022 · 10²³ moleculas gasosas"]
    MOLGAS --> VOL["Ocupa rigorosamente 22,4 Litros"]
    MOLGAS --> MAS["Possui a massa molar (M) em gramas"]
```

---

## Exercício Resolvido Integrado

> [!resolvido]
> **Exercício Resolvido: Cálculo Integrado de Mols, Massa, Densidade e Volume Molar Passo a Passo**:
> Em uma operação de inspeção de segurança contra incêndio, uma viatura de produtos perigosos apreendeu um cilindro de armazenamento contendo 176 gramas de gás dióxido de carbono (`CO₂`). O gás encontrava-se sob condições normais de temperatura e pressão (CNTP: 0 °C e 1 atm). Dados: massas atômicas `C = 12 u`, `O = 16 u`; `N_A = 6,022 · 10²³ mol⁻¹`; volume molar nas CNTP = `22,4 L/mol`.
> a) Calcule a quantidade de matéria (`n`), em mols, de `CO₂` contida no cilindro.
> b) Determine o número total de moléculas de gás presentes no cilindro.
> c) Calcule o volume total, em litros, ocupado pelo gás nas CNTP.
> d) Determine a densidade absoluta do gás `CO₂` nas CNTP em `g/L`.
> 
> **Resolução passo a passo:**
> 1. Cálculo da massa molar do dióxido de carbono:
>    `M(CO₂) = 1 · 12 + 2 · 16 = 12 + 32 = 44 g/mol`.
> 2. Cálculo da quantidade de matéria em mols (`n`):
>    Aplicamos a equação fundamental:
>    `n = m / M = 176 g / 44 g/mol = 4 mols de CO₂`.
> 3. Cálculo do número de moléculas:
>    Multiplicamos o número de mols pela constante de Avogadro:
>    `N = n · N_A = 4 · (6,022 · 10²³) = 2,4088 · 10²⁴ moléculas de CO₂`.
> 4. Cálculo do volume ocupado nas CNTP:
>    Como cada mol ocupa 22,4 litros nas CNTP:
>    `V = n · 22,4 L = 4 · 22,4 = 89,6 litros de gás CO₂`.
> 5. Cálculo da densidade absoluta do gás nas CNTP:
>    A densidade relaciona a massa total ao volume total:
>    `d = m / V = 176 g / 89,6 L ≈ 1,964 g/L`.
>    (Note que também podemos calcular a densidade de qualquer gás nas CNTP dividindo sua massa molar pelo volume molar: `d = M / 22,4 = 44 / 22,4 ≈ 1,964 g/L`).

---

[COSTURA: ## Mapa da seção e ### Para fixar]
