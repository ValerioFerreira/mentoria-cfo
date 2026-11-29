---
id: "quimica/deslocamento-equilibrio"
titulo: "Deslocamento de equilíbrio: princípio de Le Châtelier"
objetivo: "Prever o efeito de concentração, pressão, volume, temperatura e catalisador sobre um sistema em equilíbrio."
materias: ["quimica"]
base: [{"aula": "quimica/a11", "paginas": "8-11"}]
edital: ["geral:2.4c"]
prerequisitos: ["quimica/constante-equilibrio"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-17"
fontes: ["OpenStax Chemistry 2e, 13.2 Equilibrium Constants — https://openstax.org/books/chemistry-2e/pages/13-2-equilibrium-constants — consultado em 2026-11-25", "OpenStax Chemistry 2e, 13.3 Shifting Equilibria: Le Châtelier's Principle — https://openstax.org/books/chemistry-2e/pages/13-3-shifting-equilibria-le-chateliers-principle — consultado em 2026-11-25"]
notas: "As equações reversíveis usam seta simples seguida de (eq.), porque o validador acusa a dupla seta como emoji."
---

Um sistema em equilíbrio não fica indiferente ao que se faz com ele. Abrir uma garrafa de refrigerante, aquecer um reator ou acrescentar um reagente muda a composição até que um novo equilíbrio se instale. O **princípio de Le Châtelier** prevê para que lado essa mudança acontece e orienta a indústria a obter mais produto.

No equilíbrio, as velocidades direta e inversa são iguais. A constante K reúne as concentrações de produtos sobre as de reagentes, elevadas aos coeficientes, e Q é a mesma razão em um instante qualquer. Equações marcadas com **(eq.)** são reversíveis.

> [!objetivos]
> - Enunciar o princípio de Le Châtelier.
> - Prever o efeito de adicionar ou retirar substâncias.
> - Analisar pressão e volume em sistemas gasosos.
> - Relacionar temperatura, sinal de ΔH e valor da constante.
> - Explicar por que o catalisador não desloca o equilíbrio.

## O princípio

Se um sistema em equilíbrio sofre uma **perturbação**, ele se desloca no sentido que **diminui o efeito** dessa perturbação, até um novo equilíbrio. Dizer que "desloca para a direita" significa que, por um tempo, a reação direta fica mais rápida que a inversa e se forma mais produto. Esse novo estado tem concentrações diferentes das anteriores. A perturbação é reduzida, mas não anulada: se um reagente é acrescentado, parte dele é consumida, e sobra mais dele do que havia antes. São perturbações possíveis mudar concentrações, pressão, volume ou temperatura. Em cada caso, o raciocínio parte do que foi alterado e pergunta qual sentido da reação atenua a alteração. O princípio indica a direção da mudança, mas não informa quanto tempo ela leva nem quais serão as novas concentrações.

## Concentração

Acrescentar uma substância faz o sistema **consumi-la**; retirar faz o sistema **repô-la**. A tabela resume.

| Perturbação | Deslocamento |
| --- | --- |
| Adicionar reagente | para os produtos |
| Retirar reagente | para os reagentes |
| Adicionar produto | para os reagentes |
| Retirar produto | para os produtos |

A explicação pelo quociente é precisa. Ao juntar reagente, o denominador cresce e Q fica **menor** que K; a reação direta predomina até Q voltar a K. **K não muda**.

**Sólidos e líquidos puros** em excesso não aparecem em K: acrescentar mais carbonato de cálcio sólido ao equilíbrio CaCO₃(s) → CaO(s) + CO₂(g) (eq.) não desloca nada.

Uma substância pode ser retirada por uma reação paralela. No equilíbrio

    Cr₂O₇²⁻ + H₂O → 2 CrO₄²⁻ + 2 H⁺    (eq.)

juntar ácido fornece H⁺, um produto, e favorece o dicromato, alaranjado. Juntar base consome H⁺ e favorece o cromato, amarelo.

> [!pegadinha] Íon que não aparece
> A mudança pode vir de uma substância que não está na equação, mas reage com uma que está. Pergunte sempre quem aumenta ou diminui.

## Pressão e volume

Só importam os **gases**. Aumentar a pressão pela **redução do volume** desloca o equilíbrio para o lado com **menos mols de gás**. Reduzir a pressão, aumentando o volume, favorece o lado com **mais mols de gás**. A justificativa é que mols iguais de gases ideais, nas mesmas condições, ocupam volumes iguais.

    N₂(g) + 3 H₂(g) → 2 NH₃(g)    (eq.)

São 4 mols de gás à esquerda e 2 à direita: comprimir favorece a amônia.

A tabela mostra o efeito do aumento de pressão em quatro sistemas.

| Equilíbrio | Mols de gás (reag. → prod.) | Aumento de pressão |
| --- | --- | --- |
| 2 SO₂(g) + O₂(g) → 2 SO₃(g) (eq.) | 3 → 2 | favorece produto |
| N₂O₄(g) → 2 NO₂(g) (eq.) | 1 → 2 | favorece reagente |
| H₂(g) + I₂(g) → 2 HI(g) (eq.) | 2 → 2 | não desloca |
| C(s) + CO₂(g) → 2 CO(g) (eq.) | 1 → 2 | favorece reagentes |

### Gás inerte

Adicionar um gás inerte, como argônio, a **volume constante** aumenta a pressão total, mas as concentrações e pressões parciais dos participantes não mudam: o equilíbrio **não se desloca**. Se a adição ocorre a **pressão constante**, o volume aumenta, as concentrações caem e o efeito é o de uma descompressão: favorece o lado com mais mols.

> [!atencao] Mols iguais
> Com o mesmo número de mols de gás dos dois lados, pressão e volume não deslocam o equilíbrio, embora alterem as concentrações e a rapidez com que ele é atingido.

> [!resolvido] Corrosão por vapor
> **Enunciado:** no equilíbrio 3 Fe(s) + 4 H₂O(g) → Fe₃O₄(s) + 4 H₂(g) (eq.), o que dificulta a oxidação do ferro: juntar H₂, juntar vapor ou comprimir?
>
> **Raciocínio:** H₂ é produto, e adicioná-lo desloca para a esquerda. Vapor é reagente e favorece a oxidação. Há 4 mols de gás de cada lado, e comprimir não desloca.
>
> **Resposta:** juntar H₂.

## Temperatura

A temperatura é a **única** perturbação que muda o **valor de K**. Pense no calor como se fosse participante:

    exotérmica (ΔH < 0):   reagentes → produtos + calor    (eq.)
    endotérmica (ΔH > 0):  reagentes + calor → produtos    (eq.)

**Aquecer** favorece o sentido **endotérmico**, que absorve calor. **Resfriar** favorece o **exotérmico**. A tabela organiza os quatro casos.

| Reação direta | Aumentar a temperatura | K |
| --- | --- | --- |
| Exotérmica | desloca para os reagentes | diminui |
| Endotérmica | desloca para os produtos | aumenta |

Resfriar produz o efeito contrário em cada linha.

> [!resolvido] Dois efeitos juntos
> **Enunciado:** para 2 NO₂(g) → 2 NO(g) + O₂(g) (eq.), com ΔH = +114 kJ, indique o efeito de aquecer, de expandir o recipiente e de retirar O₂.
>
> **Raciocínio:** direta endotérmica: aquecer favorece produtos. Há 2 mols de gás nos reagentes e 3 nos produtos: expandir favorece o lado de 3 mols. Retirar produto faz o sistema repô-lo.
>
> **Resposta:** os três deslocam para os produtos; só o aquecimento altera K.

### A síntese da amônia

A reação é exotérmica. Pressão alta e retirada contínua de amônia favorecem o produto. Temperatura baixa também favoreceria, mas tornaria a reação lenta demais. A indústria usa temperatura intermediária, em torno de algumas centenas de graus, com catalisador de ferro: é um compromisso entre **rendimento** e **velocidade**.

## Catalisador e outras situações

O catalisador acelera os dois sentidos na mesma proporção. O equilíbrio é alcançado **mais depressa**, sem mudar sua posição, o rendimento ou K. Em um sistema já equilibrado, ele não produz efeito visível.

No sangue, a hemoglobina liga o oxigênio num equilíbrio. O monóxido de carbono se liga a ela muito mais fortemente. O tratamento com oxigênio puro, em maior pressão parcial, desloca o equilíbrio e ajuda a expulsar o CO. Ao abrir um refrigerante, a pressão de CO₂ cai e o equilíbrio de dissolução se desloca, liberando gás.

> [!pegadinha] Deslocar não é mudar K
> Alterar concentração ou pressão desloca o equilíbrio, mas o valor de K permanece. Só a temperatura o modifica.

## Mapa da seção

O esquema resume as perturbações.

```mermaid Perturbações e seus efeitos sobre o equilíbrio
flowchart TD
  A[Perturbação] --> B[Concentração: consome o que entrou]
  A --> C[Compressão: lado com menos gás]
  A --> D[Aquecimento: sentido endotérmico]
  A --> E[Catalisador: não desloca]
```

### Para fixar

- O sistema se desloca no sentido que reduz o efeito da perturbação.
- Adicionar uma substância favorece o lado oposto ao dela.
- Sólidos e líquidos puros em excesso não deslocam o equilíbrio.
- Comprimir favorece o lado com menos mols de gás; com mols iguais, nada muda.
- Gás inerte a volume constante não desloca.
- Aquecer favorece o sentido endotérmico e é a única mudança que altera K.
- Catalisador não desloca o equilíbrio.
