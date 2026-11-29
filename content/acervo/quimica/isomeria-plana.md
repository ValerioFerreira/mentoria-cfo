---
id: "quimica/isomeria-plana"
titulo: "Isomeria plana"
objetivo: "Identificar isômeros e classificá-los em isomeria de cadeia, posição, função, compensação ou tautomeria."
materias: ["quimica"]
base: [{"aula": "quimica/a19", "paginas": "3-6"}]
edital: ["geral:3.2b"]
prerequisitos: ["quimica/funcoes-organicas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["UFSC, Química para Ciências Biológicas (material de curso, PDF) — https://uab.ufsc.br/biologia/files/2020/08/Qu%C3%ADmica-para-Ci%C3%AAncias-Biol%C3%B3gicas.pdf — consultado em 2026-11-25"]
notas: "SMILES e fórmulas conferidos com RDKit. Erros da fonte: ebulição do etanol informada como 98 °C (é cerca de 78 °C) e o valor de -24 °C do metoximetano chamado de ponto de fusão (é de ebulição)."
---

Duas substâncias podem ter exatamente os mesmos átomos e comportamentos muito diferentes: uma é líquida e bebível em doses controladas, a outra é um gás. Esse fenômeno é a **isomeria**. Reconhecer o tipo de diferença entre duas estruturas é um pedido frequente nas provas.

> [!objetivos]
> - Definir isômeros e distinguir isomeria plana de espacial.
> - Classificar pares nos cinco tipos de isomeria plana.
> - Reconhecer a tautomeria como um equilíbrio entre isômeros.

## Isômeros e tipos de isomeria

**Isômeros** são compostos diferentes com a **mesma fórmula molecular**. Etanol, CH₃CH₂OH, e metoximetano, CH₃OCH₃, são C₂H₆O. O etanol ferve a cerca de 78 °C, e o éter, a −24 °C, porque só o primeiro faz ligações de hidrogênio entre suas moléculas.

Na **isomeria plana**, ou constitucional, os átomos estão **ligados em ordem diferente**, e a diferença aparece na fórmula estrutural. Na **isomeria espacial** (estereoisomeria), a ligação é a mesma, mas muda a disposição no espaço. Esta seção trata da plana, que tem cinco tipos.

Para comparar dois desenhos, siga duas perguntas. Primeiro, a fórmula molecular é igual? Se não for, não há isomeria. Depois, os nomes são iguais? Se forem, é o mesmo composto desenhado de outro jeito; se forem diferentes, são isômeros e resta descobrir o tipo.

```mermaid Divisão da isomeria
flowchart TD
  I[Isomeria] --> P[Plana]
  I --> E[Espacial]
  P --> A[Cadeia, posição, função]
  P --> B[Metameria e tautomeria]
```

## Cadeia, posição e função

### Isomeria de cadeia

Os isômeros pertencem à **mesma função** e diferem no **tipo de cadeia**: normal ou ramificada, aberta ou fechada, homogênea ou heterogênea. O butano e o 2-metilpropano (C₄H₁₀) são um par; o but-1-eno e o ciclobutano (C₄H₈) são outro, entre cadeia aberta e fechada.

### Isomeria de posição

Mantêm-se a **função** e o **tipo de cadeia**, e muda a **posição** do grupo funcional, da insaturação ou de um ramo. Exemplos: propan-1-ol e propan-2-ol; but-1-eno e but-2-eno; 2-metil-hexano e 3-metil-hexano.

> [!pegadinha] Mesma molécula girada
> Desenhos que apenas viram a molécula, como CH₃CH(CH₃)CH₂CH₃ escrito de trás para a frente, representam o **mesmo composto**. Numere pelas regras e compare os nomes antes de dizer que são isômeros.

### Isomeria de função

Os isômeros pertencem a **funções diferentes**. Os pares mais comuns estão na tabela.

| Par de funções | Fórmula do exemplo | Compostos |
| --- | --- | --- |
| Álcool e éter | C₂H₆O | etanol e metoximetano |
| Aldeído e cetona | C₃H₆O | propanal e propanona |
| Ácido e éster | C₃H₆O₂ | ácido propanoico e etanoato de metila |
| Fenol, álcool aromático e éter | C₇H₈O | o-cresol, álcool benzílico e metoxibenzeno |

As estruturas mostram três isômeros de C₇H₈O.

```molecula Três isômeros de função de C7H8O
[{"smiles": "Cc1ccccc1O", "rotulo": "2-metilfenol"}, {"smiles": "OCc1ccccc1", "rotulo": "álcool benzílico"}, {"smiles": "COc1ccccc1", "rotulo": "metoxibenzeno"}]
```

Não confunda o par aldeído e cetona com isomeria de posição: a carbonila na ponta ou no meio muda a **função**, e não só o número.

## Contando isômeros planos

Para listar todos os isômeros de uma fórmula, parta da cadeia mais longa e vá encurtando, depois troque a posição dos grupos e, por fim, considere outras funções e anéis. A tabela mostra os resultados de fórmulas pequenas muito usadas.

| Fórmula | Isômeros planos | Compostos |
| --- | --- | --- |
| C₅H₁₂ | 3 | pentano, 2-metilbutano, 2,2-dimetilpropano |
| C₃H₈O | 3 | propan-1-ol, propan-2-ol, metoxietano |
| C₃H₆ | 2 | propeno, ciclopropano |
| C₃H₉N | 4 | propan-1-amina, propan-2-amina, N-metiletanamina, trimetilamina |

No C₆H₁₄ há cinco isômeros: hexano, 2-metilpentano, 3-metilpentano, 2,2-dimetilbutano e 2,3-dimetilbutano. No C₅H₁₀, entram alcenos e ciclanos, que são isômeros de cadeia entre si. Para C₄H₁₁N, há aminas primárias, secundárias e terciárias.

## Metameria e tautomeria

### Metameria ou compensação

Compostos de **mesma função** e cadeia **heterogênea** que diferem na **posição do heteroátomo**. O etoxietano, CH₃CH₂−O−CH₂CH₃, e o 1-metoxipropano, CH₃−O−CH₂CH₂CH₃, são C₄H₁₀O. Com aminas, o par é a dietilamina e a N-metilpropan-1-amina.

> [!resolvido] Classificando um par
> **Enunciado:** qual isomeria há entre CH₃COOCH₂CH₃ e CH₃CH₂COOCH₃?
>
> **Raciocínio:** ambos são ésteres, C₄H₈O₂, com cadeia heterogênea. Muda o lado em que fica o oxigênio ligado ao carbono, ou seja, a distribuição dos grupos em torno do heteroátomo.
>
> **Resposta:** metameria (compensação).

### Tautomeria

É um caso particular de isomeria de função em que os dois isômeros **se transformam um no outro** e coexistem em **equilíbrio dinâmico**. O mais comum é o equilíbrio **aldo-enólico** ou **ceto-enólico**: um H migra do carbono vizinho à carbonila para o oxigênio, enquanto a dupla passa a ligar os dois carbonos.

    CH₃CHO → CH₂=CHOH (reação reversível: etanal e etenol)

Em geral, a forma **carbonílica predomina** muito sobre o enol. O mesmo ocorre entre a propanona e o prop-1-en-2-ol.

> [!resolvido] Identificando o tautômero
> **Enunciado:** qual enol está em equilíbrio com a butanona pela migração de um H do carbono 3?
>
> **Raciocínio:** o H sai do CH₂ vizinho à carbonila (C3), vai ao oxigênio, e a dupla passa a ligar C2 e C3.
>
> **Resposta:** but-2-en-2-ol.

## Mapa da seção

A tabela resume como diferenciar.

| Tipo | O que muda |
| --- | --- |
| Cadeia | Tipo de cadeia |
| Posição | Lugar do grupo, ligação ou ramo |
| Função | Grupo funcional |
| Metameria | Lugar do heteroátomo |
| Tautomeria | Função, em equilíbrio |

### Para fixar

- Isômeros têm a mesma fórmula molecular e estruturas diferentes.
- Isomeria plana muda a ordem das ligações.
- Álcool e éter, aldeído e cetona, ácido e éster são pares de função.
- Metameria exige heteroátomo na cadeia.
- Tautomeria é equilíbrio dinâmico entre isômeros, com predomínio usual da forma carbonílica.
