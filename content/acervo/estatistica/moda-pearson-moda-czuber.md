---
id: "estatistica/moda-pearson-moda-czuber"
titulo: "Moda de Pearson e moda de Czuber"
objetivo: "Escolher o método adequado conforme os dados fornecidos."
materias: ["estatistica"]
base: [{"aula": "estatistica/a03", "paginas": "13-27"}]
edital: ["geral:4.1", "geral:MAT-3", "pcpe:1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-33"
fontes: ["BUSSAB, Wilton de Oliveira; MORETTIN, Pedro Alberto. Estatística Básica. 9. ed. São Paulo: Saraiva, 2017."]
notas: "estatistica/a03/s02: Conteúdo escrito a partir do conhecimento didático padrão de Estatística; todos os cálculos foram refeitos em Python. Dados fictícios. A fórmula da mediana em classes é apresentada de forma breve, porque a mediana é tema de outro volume."
costura: "nenhuma"
origem: [{"trecho": "estatistica/a03/s02", "partes": "todas"}]
blocos: [{"titulo": "Uma tabela para estudar os dois métodos", "trecho": "estatistica/a03/s02"}, {"titulo": "Moda de Pearson", "trecho": "estatistica/a03/s02"}, {"titulo": "Moda de Czuber", "trecho": "estatistica/a03/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "estatistica/a03/s02"}]
---
Quando os dados estão em classes, a moda bruta (o ponto médio da classe modal) é grosseira: ela ignora o que acontece nas classes vizinhas. Dois métodos melhoram a estimativa. A **moda de Pearson** usa a relação aproximada entre a média, a mediana e a moda. A **moda de Czuber** usa as frequências da classe modal e de suas duas vizinhas. As duas fórmulas caem com frequência em prova, e o desafio é lembrar qual é qual e aplicá-las sem trocar os termos.

> [!objetivos]
> - Aplicar a fórmula de Pearson, Mo = 3·Md − 2·x̄.
> - Calcular a moda de Czuber com Δ1 e Δ2.
> - Interpretar a posição da moda em distribuições assimétricas.
> - Escolher o método adequado conforme os dados fornecidos.

## Uma tabela para estudar os dois métodos

Os dois métodos serão aplicados ao mesmo conjunto. A tabela traz o tempo de deslocamento, em minutos, de 30 viaturas, com as frequências e os dados auxiliares.

| Classe (minutos) | Frequência (fᵢ) | Ponto médio | Frequência acumulada |
| --- | --- | --- | --- |
| 0 ⊢ 10 | 2 | 5 | 2 |
| 10 ⊢ 20 | 6 | 15 | 8 |
| 20 ⊢ 30 | 9 | 25 | 17 |
| 30 ⊢ 40 | 8 | 35 | 25 |
| 40 ⊢ 50 | 5 | 45 | 30 |

A classe modal é 20 ⊢ 30, com 9 viaturas. A moda bruta seria 25, o ponto médio. Os métodos de Pearson e de Czuber refinam esse valor.

```grafico Tempo de deslocamento de 30 viaturas
{"tipo": "histograma", "titulo": "Tempo de deslocamento de 30 viaturas", "eixoX": "minutos", "eixoY": "viaturas",
 "classes": [[0, 10], [10, 20], [20, 30], [30, 40], [40, 50]], "frequencias": [2, 6, 9, 8, 5]}
```

## Moda de Pearson

Karl Pearson observou que, em distribuições moderadamente assimétricas, a distância entre a média e a moda é cerca de **três vezes** a distância entre a média e a mediana. Em símbolos:

    x̄ − Mo ≈ 3 · (x̄ − Md)    e, portanto,    Mo ≈ 3·Md − 2·x̄

Os símbolos são: x̄ é a média, Md é a mediana e Mo é a moda. A fórmula é uma **estimativa empírica**: serve para distribuições de assimetria leve ou moderada, e não é exata.

Para aplicar, é preciso conhecer a média e a mediana.

- **Média:** Σ PMᵢ · fᵢ / n = (10 + 90 + 225 + 280 + 225)/30 = 830/30 ≈ 27,67 minutos.
- **Mediana:** é o valor que divide os dados ao meio. A posição é n/2 = 15, que cai na classe 20 ⊢ 30, pois a acumulada até a classe anterior é 8 e a acumulada nessa classe é 17. Com a interpolação: Md = 20 + 10 · (15 − 8)/9 = 20 + 70/9 ≈ **27,78** minutos.

Aplicando Pearson: Mo = 3 · 27,78 − 2 · 27,67 = 83,33 − 55,33 = **28,00** minutos. Com as frações exatas, 3 · (250/9) − 2 · (83/3) = 250/3 − 166/3 = 84/3 = 28.

> [!resolvido] Moda de Pearson com média e mediana dadas
> **Enunciado.** Uma distribuição tem média 52 e mediana 50. Estime a moda pelo método de Pearson e diga que tipo de assimetria há.
>
> **Raciocínio.** Aplica-se Mo = 3·Md − 2·x̄. A posição relativa das três medidas indica a assimetria.
>
> **Conta.** Mo = 3 · 50 − 2 · 52 = 150 − 104 = 46.
>
> **Resposta.** Mo ≈ 46. Como média (52) > mediana (50) > moda (46), a assimetria é **positiva**, com a cauda alongada à direita.

### Assimetria e posição das medidas

A ordem entre média, mediana e moda revela a forma da distribuição.

| Forma | Ordem das medidas | Cauda |
| --- | --- | --- |
| Simétrica unimodal | x̄ = Md = Mo | Igual dos dois lados |
| Assimetria positiva | x̄ > Md > Mo | Alongada à direita |
| Assimetria negativa | x̄ < Md < Mo | Alongada à esquerda |

A média é a medida mais puxada pela cauda, a moda é a menos puxada, e a mediana fica no meio. Essa ordem é a regra para distribuições unimodais de assimetria moderada, não uma lei sem exceções (há casos, sobretudo em dados discretos, em que ela falha). Numa distribuição simétrica com duas modas, média e mediana coincidem no centro, mas as modas ficam fora dele. Na tabela das viaturas, x̄ (27,67) e Md (27,78) quase coincidem com a moda estimada (28), o que indica uma distribuição quase simétrica.

> [!bizu]
> Para lembrar a ordem na assimetria positiva, pense em **M**édia maior, depois **M**ediana, depois **M**oda, do maior para o menor: a cauda direita puxa a média para cima. Na negativa, a ordem se inverte.

## Moda de Czuber

A moda de Czuber usa só a classe modal e as vizinhas. Chamamos de:

- l o limite inferior da classe modal;
- h a amplitude da classe;
- Δ1 a diferença entre a frequência da classe modal e a da classe **anterior**;
- Δ2 a diferença entre a frequência da classe modal e a da classe **posterior**.

Em termos das frequências, com f_mo a frequência da classe modal, f_ant a da classe anterior e f_post a da posterior, Δ1 = f_mo − f_ant e Δ2 = f_mo − f_post. A fórmula é:

    Mo = l_inf + h · Δ1 / (Δ1 + Δ2) = l_inf + h · (f_mo − f_ant) / (2·f_mo − f_ant − f_post)

As duas formas são idênticas: a segunda só substitui Δ1 e Δ2 pelas frequências. Muitos livros escrevem essas grandezas sem o traço baixo: fmo, fant e fpost para as frequências, Linf para o limite inferior e facant para a frequência acumulada anterior (no caso da mediana). Em notação compacta, Mo = Linf + h·(fmo − fant)/(2·fmo − fant − fpost). Reconhecer as abreviaturas evita confusão com a grafia de cada autor. Nessa grafia, Δ1 = fmo−fant e Δ2 = fmo−fpost, e a classe modal ocupa o centro do cálculo. Para iniciar qualquer questão de Czuber, faremos sempre os mesmos três passos: achar a classe modal, calcular fmo−fant e fmo−fpost e substituir na fórmula. Escrevendo a classe como 10 ⊢ 20, 20 ⊢ 30 ou 30 ⊢ 40, o limite inferior é o primeiro número, e a amplitude é a diferença entre os dois. A classe anterior e a posterior são as classes **adjacentes** à modal.

A lógica é intuitiva. Se a classe anterior tem frequência muito menor que a modal (Δ1 grande) e a posterior é parecida (Δ2 pequeno), a moda fica perto do limite superior da classe modal, perto da vizinha forte. Se Δ1 for pequeno, a moda fica perto do limite inferior.

Na tabela das viaturas: l = 20, h = 10, Δ1 = 9 − 6 = 3 e Δ2 = 9 − 8 = 1. Então Mo = 20 + 10 · 3/(3 + 1) = 20 + 7,5 = **27,5** minutos.

### De onde vem a fórmula

A fórmula de Czuber tem origem geométrica e pode ser lembrada com um desenho. No histograma, liga-se o topo esquerdo da barra modal ao topo esquerdo da barra seguinte, e o topo direito da barra anterior ao topo direito da modal. As duas retas se cruzam em um ponto, e a moda é a abscissa desse ponto. Por semelhança de **triângulos**, a distância do cruzamento até o limite inferior da classe, x, satisfaz x/(h − x) = Δ1/Δ2, o que dá x = h · Δ1/(Δ1 + Δ2). Somando o limite inferior (L_inf), tem-se a fórmula. Se Δ1 = Δ2, o cruzamento ocorre no meio da classe, e a moda de Czuber coincide com o ponto médio.

Esse raciocínio ajuda a conferir o resultado: o valor sempre cai **dentro da classe modal**, entre o limite inferior e o superior. Se a conta der algo fora desse intervalo, há erro de Δ.

> [!pegadinha]
> Trocar Δ1 e Δ2 na fórmula. Δ1 usa a classe **anterior** e vai no numerador. Δ2 usa a classe **posterior** e entra só no denominador. Trocar leva a 22,5, que está errado no exemplo.

> [!resolvido] Moda de Czuber
> **Enunciado.** Uma distribuição de tempos tem as classes 0 ⊢ 10, 10 ⊢ 20, 20 ⊢ 30, 30 ⊢ 40 e 40 ⊢ 50, com frequências 4, 10, 16, 12 e 2. Calcule a moda de Czuber.
>
> **Raciocínio.** Identifica-se a classe modal, a de frequência 16, e calculam-se Δ1 e Δ2 com as vizinhas.
>
> **Conta.** Classe modal: 20 ⊢ 30, com l = 20 e h = 10. Δ1 = 16 − 10 = 6. Δ2 = 16 − 12 = 4. Mo = 20 + 10 · 6/(6 + 4) = 20 + 6 = 26.
>
> **Resposta.** 26 minutos, valor entre o ponto médio (25) e o limite superior (30), porque a classe posterior (12) é mais forte que a anterior (10).

> [!resolvido] Czuber com faixa etária
> **Enunciado.** As idades de 100 agentes foram agrupadas em 20 ⊢ 30 (12 agentes), 30 ⊢ 40 (28), 40 ⊢ 50 (40) e 50 ⊢ 60 (20). Calcule a moda de Czuber da faixa etária.
>
> **Raciocínio.** A classe modal é a de 40 agentes. Usam-se as frequências adjacentes na fórmula direta.
>
> **Conta.** l_inf = 40, h = 10, f_mo = 40, f_ant = 28, f_post = 20. Mo = 40 + 10 · (40 − 28)/(2 · 40 − 28 − 20) = 40 + 10 · 12/32 = 40 + 3,75 = 43,75.
>
> **Resposta.** 43,75 anos. Δ1 = 12 e Δ2 = 20: a classe posterior é mais fraca que a anterior, e a moda fica mais perto da metade inferior da classe modal.

A fórmula para a mediana em classes, usada em Pearson, é Md = l_inf + h · (n/2 − F_ant)/f_md, em que F_ant é a frequência acumulada até a classe anterior à da mediana e f_md é a frequência da classe mediana. Ela é tratada em detalhe em outro volume.

### Comparação dos métodos

Com os mesmos dados da tabela das 30 viaturas, os valores são:

| Método | Fórmula | Valor |
| --- | --- | --- |
| Moda bruta | Ponto médio da classe modal | 25,0 |
| Czuber | l + h·Δ1/(Δ1 + Δ2) | 27,5 |
| Pearson | 3·Md − 2·x̄ | 28,0 |

Os valores são próximos, mas não iguais, porque cada método usa informações diferentes e nenhum é exato. Em prova, a questão indica qual método usar, e o aluno deve seguir a instrução.

```mermaid Escolha do método para estimar a moda
flowchart TD
  A[Dados em classes] --> B{Que informações a questão dá?}
  B -- Média e mediana --> C[Pearson: 3·Md − 2·x̄]
  B -- Frequências das classes --> D["Czuber: l + h·Δ1/(Δ1 + Δ2)"]
  B -- Só a classe modal --> E[Moda bruta: ponto médio]
```

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Aplicação direta de Pearson:** são dados média e mediana, e se pede a moda. A armadilha é trocar os coeficientes 3 e 2.
- **Aplicação direta de Czuber:** a questão fornece a tabela. O erro mais comum é trocar Δ1 e Δ2, ou usar a frequência bruta da classe vizinha, e não a diferença.
- **Assimetria:** a questão pede a ordem entre média, mediana e moda, ou o tipo de assimetria.
- **Distinção de métodos:** a banca pergunta qual método usa a mediana e qual usa as frequências vizinhas.
- **Condição de uso:** Pearson é empírica e aproximada, para assimetria moderada.

> [!atencao] Fórmula de Pearson
> A relação é Mo = 3·Md − 2·x̄: a **mediana** leva o 3, e a **média** leva o 2. Uma forma de conferir é usar uma distribuição simétrica: com x̄ = Md = 10, a moda é 3 · 10 − 2 · 10 = 10, o valor correto.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Pearson | Mo ≈ 3·Md − 2·x̄ | Estimativa empírica; assimetria moderada |
| Czuber | Mo = l + h·Δ1/(Δ1 + Δ2) | Δ1 com a anterior, Δ2 com a posterior |
| Δ | Diferença entre a frequência modal e a vizinha | É diferença, e não a frequência |
| Assimetria positiva | x̄ > Md > Mo | Cauda à direita |
| Assimetria negativa | x̄ < Md < Mo | Cauda à esquerda |
| Simetria (unimodal) | x̄ = Md = Mo | As três coincidem |

### Para fixar

- A moda de Pearson é Mo ≈ 3·Md − 2·x̄, uma estimativa para assimetria moderada.
- A moda de Czuber é Mo = l + h·Δ1/(Δ1 + Δ2).
- Δ1 é a frequência modal menos a da classe anterior; Δ2, menos a da classe posterior.
- Na assimetria positiva, x̄ > Md > Mo; na negativa, x̄ < Md < Mo.
- Em distribuição simétrica unimodal, média, mediana e moda coincidem (na simétrica bimodal, só média e mediana).
- Czuber usa as frequências vizinhas; Pearson usa a média e a mediana.
- A moda bruta, de Pearson e de Czuber são estimativas, e nenhuma é exata.
