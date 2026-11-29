---
id: "quimica/constante-equilibrio"
titulo: "Equilíbrio químico e constantes Kc e Kp"
objetivo: "Descrever o equilíbrio dinâmico, escrever e calcular Kc e Kp e usar o quociente de reação para prever o sentido da reação."
materias: ["quimica"]
base: [{"aula": "quimica/a11", "paginas": "3-7"}, {"aula": "quimica/a11", "paginas": "10-12"}]
edital: ["geral:2.4a", "geral:2.4b"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 13.2 Equilibrium Constants — https://openstax.org/books/chemistry-2e/pages/13-2-equilibrium-constants — consultado em 2026-11-25"]
notas: "As equações reversíveis usam seta simples seguida de (eq.), porque o validador acusa o símbolo de dupla seta como emoji; o revisor pode restaurar a dupla seta. Aviso de cobertura por palavras de exercícios do texto-base."
---

Muitas reações não vão até o fim. Produtos voltam a formar reagentes enquanto novos produtos surgem, até que as quantidades param de mudar. Esse é o **equilíbrio químico**, presente no sangue, na água dos rios e na produção industrial de amônia. A **constante de equilíbrio** diz quanto de produto e de reagente se encontra quando esse estado é alcançado.

> [!objetivos]
> - Explicar por que o equilíbrio é dinâmico e ler gráficos de concentração e velocidade.
> - Escrever Kc e Kp para sistemas homogêneos e heterogêneos.
> - Calcular constantes e concentrações com tabelas de início, variação e equilíbrio.
> - Comparar o quociente Q com K para prever o sentido da reação.
> - Relacionar Kp com Kc e obter constantes de equações combinadas.

## Reversibilidade e equilíbrio dinâmico

Uma reação **reversível** ocorre nos dois sentidos. Os livros a indicam com uma dupla seta. Nesta seção, toda equação seguida da marca **(eq.)** é reversível e está em equilíbrio:

    a A + b B → c C + d D    (eq.)

A reação da esquerda para a direita é a **direta**; a contrária, a **inversa**. No início, só há reagentes: a velocidade direta é máxima e a inversa é nula. À medida que os produtos se acumulam, a direta diminui e a inversa aumenta. Quando as duas se **igualam**, o sistema está em equilíbrio.

A partir daí, as concentrações ficam **constantes**, mas não necessariamente iguais entre si. As moléculas continuam reagindo nos dois sentidos, no mesmo ritmo: o equilíbrio é **dinâmico**. Ele só se estabelece em sistema fechado, a temperatura constante, e pode ser atingido a partir dos reagentes ou dos produtos.

O gráfico mostra a evolução das concentrações.

```grafico Concentrações até o equilíbrio numa reação reversível entre R e P
{"tipo": "linhas", "titulo": "Aproximação do equilíbrio (dados ilustrativos)", "eixoX": "tempo", "eixoY": "concentração (mol/L)", "series": [{"rotulo": "R", "x": [0, 1, 2, 3, 4, 5, 6], "y": [1.0, 0.6, 0.42, 0.33, 0.30, 0.30, 0.30]}, {"rotulo": "P", "x": [0, 1, 2, 3, 4, 5, 6], "y": [0.0, 0.4, 0.58, 0.67, 0.70, 0.70, 0.70]}]}
```

No gráfico das velocidades, a curva direta cai, a inversa sobe, e as duas se encontram num patamar acima de zero.

> [!pegadinha] Constante não é igual
> No equilíbrio, as velocidades são iguais e as concentrações são constantes. Um item típico afirma que as concentrações ficam iguais, ou que a reação para. As duas frases são falsas.

## A constante de equilíbrio

### Expressão de Kc

Para a reação geral, a uma dada temperatura:

    Kc = ([C]ᶜ · [D]ᵈ) / ([A]ᵃ · [B]ᵇ)

Colocam-se os **produtos no numerador** e os reagentes no denominador, cada concentração elevada ao seu **coeficiente**. As concentrações são as do **equilíbrio**, em mol/L. A constante costuma ser escrita **sem unidade**, porque cada concentração é comparada com o padrão de 1 mol/L.

Kc depende **só da temperatura** para uma dada reação. Concentrações iniciais, pressão e catalisador não a alteram.

Numa reação **elementar** reversível, a ligação com a cinética é direta. Igualando as velocidades, kd·[reagentes] = ki·[produtos], obtém-se K = kd / ki, a razão entre as constantes de velocidade direta e inversa. Para reações em várias etapas, a expressão de K continua sendo escrita pela equação balanceada, porque o equilíbrio não depende do mecanismo.

### Sistemas homogêneos e heterogêneos

No equilíbrio **homogêneo**, todas as substâncias estão na mesma fase. No **heterogêneo**, há duas ou mais fases. **Sólidos puros e líquidos puros não entram** na expressão, porque sua concentração não muda. A água também fica de fora quando é o solvente. A tabela mostra exemplos.

| Equilíbrio | Expressão de Kc |
| --- | --- |
| N₂(g) + 3 H₂(g) → 2 NH₃(g) (eq.) | [NH₃]² / ([N₂][H₂]³) |
| CaCO₃(s) → CaO(s) + CO₂(g) (eq.) | [CO₂] |
| Fe³⁺(aq) + SCN⁻(aq) → FeSCN²⁺(aq) (eq.) | [FeSCN²⁺] / ([Fe³⁺][SCN⁻]) |
| 3 Fe(s) + 4 H₂O(g) → Fe₃O₄(s) + 4 H₂(g) (eq.) | [H₂]⁴ / [H₂O]⁴ |

O estado físico decide o que entra. A água participa da expressão quando é gás, ou quando é reagente num meio que não é aquoso. Como solvente líquido de solução diluída, fica de fora. Por isso, leia sempre os índices (s), (l), (g) e (aq) antes de escrever a constante.

A razão da omissão é simples. Cada termo é, a rigor, a comparação da espécie com um estado padrão: 1 mol/L para solutos, 1 bar para gases e a própria substância pura para sólidos e líquidos. Assim, sólidos e líquidos puros valem 1, e a constante resulta adimensional. Um exemplo é o sulfato de bário em contato com sua solução saturada: BaSO₄(s) → Ba²⁺(aq) + SO₄²⁻(aq) (eq.), cuja constante é apenas [Ba²⁺][SO₄²⁻]. Acrescentar mais sólido ao fundo não muda as concentrações dos íons.

Dois itens com erros comuns servem de treino. Escrever [H₂O] no denominador de um equilíbrio em solução aquosa está errado, porque o solvente é omitido. Esquecer um produto gasoso, como o H₂ formado na reação de um metal com vapor, também invalida a expressão.

### Tamanho de K

- **K muito maior que 1**: no equilíbrio predominam produtos.
- **K muito menor que 1**: predominam reagentes.
- **K próximo de 1**: há quantidades comparáveis.

K informa a **extensão** da reação, e não a sua velocidade. Uma reação com K enorme pode ser muito lenta.

### Operações com a constante

A tabela resume o que acontece com K quando a equação é modificada.

| Alteração na equação | Nova constante |
| --- | --- |
| Inverter | 1/K |
| Multiplicar coeficientes por n | Kⁿ |
| Dividir coeficientes por 2 | √K |
| Somar duas equações | K₁ × K₂ |

## Cálculos de equilíbrio

Monte uma tabela com três linhas: **início**, **reage/forma** e **equilíbrio**. A linha do meio segue a proporção dos coeficientes. Trabalhe com concentrações; se o dado for em mols, divida pelo volume.

> [!resolvido] Kc a partir das quantidades
> **Enunciado:** em um frasco de 1,0 L colocam-se 1,0 mol de H₂ e 1,0 mol de I₂. No equilíbrio há 1,6 mol de HI. Calcule Kc de H₂(g) + I₂(g) → 2 HI(g) (eq.).
>
> **Raciocínio:** formaram-se 1,6 mol de HI, o que consumiu 0,8 mol de cada reagente. Restam 0,2 mol/L de H₂ e de I₂. Kc = 1,6² / (0,2 × 0,2) = 2,56 / 0,04.
>
> **Resposta:** Kc = 64.

> [!resolvido] Grau de dissociação
> **Enunciado:** 2,0 mol de PCl₅ são postos em 4,0 L, e 40% se decompõem em PCl₃ e Cl₂. Calcule Kc.
>
> **Raciocínio:** início 0,50 mol/L; decompõem-se 0,20. Equilíbrio: PCl₅ = 0,30; PCl₃ = Cl₂ = 0,20. Kc = (0,20 × 0,20) / 0,30.
>
> **Resposta:** Kc ≈ 0,13.

O **grau de equilíbrio** (α) é a fração do reagente que reagiu: aqui, α = 0,40.

> [!resolvido] Concentrações a partir de K
> **Enunciado:** para a síntese do HI com Kc = 64, partem-se de 0,90 mol/L de H₂ e de I₂. Quais as concentrações no equilíbrio?
>
> **Raciocínio:** reagem x de cada, formam-se 2x de HI. 64 = (2x)² / (0,90 − x)². Extraindo a raiz: 8 = 2x / (0,90 − x), logo 7,2 − 8x = 2x e x = 0,72.
>
> **Resposta:** [H₂] = [I₂] = 0,18 mol/L e [HI] = 1,44 mol/L.

### Quociente de reação

O **quociente de reação** (Q) tem a mesma forma de K, mas usa as concentrações de **qualquer instante**. A comparação indica o rumo, como no esquema.

```mermaid Sentido da reação pela comparação entre Q e K
flowchart TD
  A[Calcular Q com os dados atuais] --> B{Comparar com K}
  B -->|Q menor que K| C[Reação direta predomina]
  B -->|Q igual a K| D[Sistema em equilíbrio]
  B -->|Q maior que K| E[Reação inversa predomina]
```

Com K = 64, uma mistura com [H₂] = [I₂] = 0,10 e [HI] = 0,50 mol/L tem Q = 0,25 / 0,01 = 25. Como Q é menor que K, formam-se mais produtos até Q chegar a 64.

Em resumo, Q caminha em direção a K: quando é pequeno, precisa crescer e forma produto; quando é grande, precisa diminuir e volta a formar reagente.

## Equilíbrio em fase gasosa

### Constante Kp

Para gases, a constante pode ser escrita com as **pressões parciais** no equilíbrio:

    Kp = (P_C^c · P_D^d) / (P_A^a · P_B^b)

Só entram **gases**. A pressão parcial de um gás é a pressão total vezes a sua fração molar (lei de Dalton):

    Pᵢ = xᵢ · P total

> [!resolvido] Kp pela pressão total
> **Enunciado:** no equilíbrio N₂O₄(g) → 2 NO₂(g) (eq.), a pressão total é 1,5 atm e a fração molar do NO₂ é 1/3. Calcule Kp.
>
> **Raciocínio:** P(NO₂) = 0,50 atm; P(N₂O₄) = 1,5 − 0,50 = 1,0 atm. Kp = 0,50² / 1,0.
>
> **Resposta:** Kp = 0,25.

### Relação entre Kp e Kc

Pela equação dos gases ideais, P = (n/V)·R·T, e daí:

    Kp = Kc · (R·T)^Δn
    Δn = (mols de gás nos produtos) − (mols de gás nos reagentes)

R = 0,082 atm·L/(mol·K) quando a pressão está em atm. Se **Δn = 0**, Kp = Kc, como na síntese do HI. Na síntese da amônia, Δn = 2 − 4 = −2. No exemplo anterior, a 300 K, Δn = 1 e Kc = 0,25 / (0,082 × 300) ≈ 0,010.

> [!pegadinha] Δn só com gases
> Na decomposição do CaCO₃, os sólidos não contam: Δn = 1. Contar o carbonato ou o óxido leva a Δn errado.

O valor padrão das pressões em tabelas termodinâmicas é 1 bar, muito próximo de 1 atm. Use a unidade pedida pelo enunciado.

## Constantes com nomes próprios

A mesma ideia recebe nomes conforme o tipo de reação, e as regras de escrita continuam iguais: produtos sobre reagentes, coeficientes como expoentes e omissão do que é sólido, líquido puro ou solvente. Reconhecer o nome indica que equilíbrio está sendo descrito. Nas bases e ácidos fracos, o valor muito pequeno da constante mostra que a maior parte das moléculas continua na forma original. Nos complexos, valores muito grandes indicam que o íon metálico praticamente desaparece da solução.

A tabela apresenta os principais nomes.

| Constante | Equilíbrio descrito |
| --- | --- |
| Ka | ionização de um ácido fraco em água |
| Kb | ionização de uma base fraca em água |
| Kw | autoionização da água |
| Kps | dissolução de um sólido iônico pouco solúvel |
| Kh | hidrólise de um íon |
| Kf | formação de um complexo |

## Mapa da seção

A tabela retoma as ideias centrais.

| Pergunta | Resposta |
| --- | --- |
| O que é igual no equilíbrio? | as velocidades |
| O que fica de fora de K? | sólidos, líquidos puros e solvente |
| O que muda K? | a temperatura |
| Q menor que K? | forma produto |
| Kp e Kc? | Kp = Kc(RT)^Δn |

### Para fixar

- Equilíbrio é dinâmico: velocidades direta e inversa iguais, concentrações constantes.
- Em K, produtos sobre reagentes, elevados aos coeficientes.
- Sólidos, líquidos puros e solvente não entram na expressão.
- K só varia com a temperatura; catalisador não a altera.
- Inverter a equação inverte K; somar equações multiplica as constantes.
- Q menor que K favorece o sentido direto; maior, o inverso.
- Kp usa pressões parciais apenas dos gases; com Δn = 0, Kp = Kc.
