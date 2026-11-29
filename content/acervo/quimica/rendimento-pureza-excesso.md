---
id: "quimica/rendimento-pureza-excesso"
titulo: "Rendimento, pureza e reagente limitante"
objetivo: "Resolver cálculos estequiométricos com rendimento, pureza de reagentes e reagente limitante ou em excesso."
materias: ["quimica"]
base: [{"aula": "quimica/a07", "paginas": "18-28"}]
edital: ["geral:2.1b"]
prerequisitos: ["quimica/estequiometria"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-16"
fontes: ["OpenStax, Chemistry 2e, 4.4 Reaction Yields — https://openstax.org/books/chemistry-2e/pages/4-4-reaction-yields — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 4.3 Reaction Stoichiometry — https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry — consultado em 2026-11-25"]
notas: "Fixação com três questões do banco e uma inédita sobre reagente limitante, ponto sem candidata do banco. Cobertura 0,52 (aviso): faltam termos dos exemplos e analogias do material-base, não reaproveitados."
---
Na prática, uma reação raramente entrega tudo o que a equação promete. O reagente pode conter impurezas, parte do produto se perde e um dos reagentes costuma acabar antes do outro. Esta seção ensina a corrigir o cálculo estequiométrico para essas três situações, que as provas frequentemente combinam em um mesmo enunciado.

> [!objetivos]
> - Calcular rendimento percentual e a massa de reagente para atingir uma meta.
> - Descontar impurezas antes de calcular e determinar o teor de uma amostra.
> - Identificar o reagente limitante e calcular a sobra do reagente em excesso.
> - Combinar pureza, limitante e rendimento na ordem correta.

## Rendimento de uma reação

A estequiometria calcula o **rendimento teórico**: a quantidade máxima de produto se todo o reagente limitante reagisse conforme a equação. A quantidade realmente obtida é o **rendimento real**. A razão entre as duas, em porcentagem, é o **rendimento percentual**:

    rendimento (%) = (quantidade obtida / quantidade teórica) × 100

Numerador e denominador precisam estar na mesma unidade. Pode ser massa, mols ou volume de gás nas mesmas condições.

As perdas têm várias causas: reações paralelas, equilíbrio químico que impede a conversão completa, condições mal ajustadas e perdas ao filtrar ou transferir o material. Quando o enunciado não fala em rendimento, admite-se 100%.

> [!resolvido] Rendimento da síntese de amônia
> **Enunciado.** De 28 kg de N₂, com hidrogênio suficiente, obtiveram-se 25,5 kg de NH₃. Qual o rendimento? (N = 14, H = 1)
> 1. N₂ + 3 H₂ → 2 NH₃: 28 g de N₂ formam 34 g de NH₃.
> 2. Teórico: 28 kg formam 34 kg.
> 3. Rendimento: 25,5 / 34 × 100 = 75%.
> **Resposta:** 75%.

### Quando a pergunta é o reagente

Se o objetivo é obter certa massa de produto com rendimento menor que 100%, é preciso planejar uma produção teórica **maior** que a desejada. Divida a meta pelo rendimento em forma decimal e só então use a equação.

> [!resolvido] Cal com 80% de rendimento
> **Enunciado.** Que massa de CaCO₃ puro é necessária para obter 224 g de CaO, se o rendimento é de 80%? (CaCO₃ = 100, CaO = 56)
> 1. Produção teórica: 224 / 0,80 = 280 g de CaO.
> 2. CaCO₃ → CaO + CO₂: 100 g formam 56 g.
> 3. 280 × 100 / 56 = 500 g.
> **Resposta:** 500 g de carbonato de cálcio.

> [!pegadinha] Multiplicar em vez de dividir
> Multiplicar a meta por 0,80 daria menos reagente do que o necessário. Com perdas, o consumo sempre aumenta: confira se a resposta ficou maior que a do cálculo sem perdas.

### Rendimento a partir de matéria-prima industrial

Nos enunciados industriais, as massas vêm em quilogramas ou toneladas. Não é preciso converter para gramas: se a proporção for montada em quilogramas nas duas linhas, a resposta sai em quilogramas. O cuidado está em não misturar as unidades entre as linhas.

A obtenção de ferro no alto-forno segue Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂. Com massas molares 160 g/mol para o óxido e 56 g/mol para o ferro, 160 kg de óxido formariam no máximo 112 kg de metal. Se 320 kg de óxido entregam 179,2 kg de ferro, o teórico é 224 kg e o rendimento é 179,2 / 224 = 80%. Caso o enunciado afirme que a matéria-prima tem impurezas, o desconto vem antes dessa comparação.

> [!resolvido] Síntese de um analgésico
> **Enunciado.** O ácido salicílico (C₇H₆O₃, 138 g/mol) reage com anidrido acético e forma ácido acetilsalicílico (C₉H₈O₄, 180 g/mol) e ácido acético, na proporção de 1 : 1 entre o salicílico e o produto. Que massa de produto sai de 276 kg de ácido salicílico com 75% de rendimento?
> 1. Teórico: 138 kg formam 180 kg; 276 kg formam 360 kg.
> 2. Real: 360 × 0,75 = 270 kg.
> **Resposta:** 270 kg de ácido acetilsalicílico.

### Reações em sequência

Em um processo com etapas, o produto de uma alimenta a seguinte. O rendimento global é o **produto** dos rendimentos das etapas, escritos como decimais, e não a média nem a soma. Duas etapas de 80% e 90% dão 0,80 × 0,90 = 0,72, ou 72%. Três etapas de 90% resultam em cerca de 73%, o que mostra como as perdas se acumulam.

## Pureza dos reagentes

Um reagente comercial costuma conter **impurezas**, substâncias que não participam da reação de interesse. A **pureza** (ou teor) é a porcentagem em massa do composto ativo na amostra:

    massa pura = massa da amostra × pureza

Só a massa pura entra na proporção. As impurezas continuam no resíduo ou na solução.

> [!resolvido] Calcário de 90%
> **Enunciado.** Que volume de CO₂, nas CNTP, resulta da decomposição de 500 g de um calcário com 90% de CaCO₃?
> 1. Massa pura: 500 × 0,90 = 450 g.
> 2. Mols: 450 / 100 = 4,5 mol de CaCO₃, que geram 4,5 mol de CO₂.
> 3. Volume: 4,5 × 22,4 = 100,8 L.
> **Resposta:** 100,8 L. A cal formada seria 4,5 × 56 = 252 g.

### Quanto de material impuro usar

Quando se pede a massa **da amostra**, o raciocínio é inverso: calcula-se primeiro a massa pura e depois se divide pela pureza. Para ter 500 g de CaCO₃ a partir de minério com 80% de pureza, são necessários 500 / 0,80 = 625 g.

### Teor determinado por análise

Medindo um produto, descobre-se quanto de substância pura havia. O gás liberado ou o precipitado formado são a pista.

> [!resolvido] Teor de um carbonato
> **Enunciado.** Uma amostra de 2,00 g de calcário libera, com excesso de ácido, 0,358 L de CO₂ nas CNTP. Qual o teor de CaCO₃?
> 1. n(CO₂) = 0,358 / 22,4 ≈ 0,016 mol.
> 2. CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂: há 0,016 mol de CaCO₃, ou 1,60 g.
> 3. Teor: 1,60 / 2,00 × 100 = 80%.
> **Resposta:** 80%.

Quando se pede só a porcentagem de um **elemento** no precipitado, multiplique a massa do precipitado pela fração mássica desse elemento na fórmula e divida pela massa da amostra. Se o composto pesado tem um átomo de P (31 u) em uma massa-fórmula de 142 u, por exemplo, a fração de fósforo é 31 / 142.

Não balanceie a impureza nem a inclua na proporção. Só considere o que ela faz se o enunciado disser que ela também reage.

### Reagentes comerciais: densidade e pureza juntas

Rótulos de ácidos concentrados trazem a densidade e a porcentagem em massa. Para achar a concentração em mol/L, imagine 1 L de líquido: a densidade dá a massa total, a pureza dá a massa de soluto e a massa molar converte em mols. Um ácido clorídrico com densidade 1,19 g/mL e 37% em massa de HCl tem, por litro, 1.190 g de solução. Dessa massa, 37% são 440 g de HCl, ou 440 / 36,5 ≈ 12 mol. A concentração é, portanto, próxima de 12 mol/L.

Com essa concentração, descobre-se o volume do frasco a usar numa reação. Para consumir 3 mol de HCl, bastam cerca de 250 mL. A pureza aqui não indica rendimento: ela só descreve o que há no frasco.

## Direta ou inversa

A maior parte das proporções estequiométricas é **direta**: mais reagente, mais produto. Há uma exceção que aparece quando se comparam porcentagens. Para a mesma quantidade de substância ativa, quanto **menor** a pureza, **maior** a massa de amostra. Pureza e massa total são inversamente proporcionais.

A tabela compara as duas situações.

| Situação | Relação | Operação |
| --- | --- | --- |
| Massa de reagente e massa de produto | direta | multiplicação em cruz |
| Pureza e massa de amostra para o mesmo teor | inversa | massa pura ÷ pureza |
| Rendimento e reagente para a mesma meta | inversa | meta ÷ rendimento |

Em grandezas diretamente proporcionais, a regra de três é resolvida com a multiplicação em cruz. Nas inversas, é preciso inverter uma das frações antes de cruzar, ou, o que é mais simples, calcular primeiro a quantidade fixa (a massa pura ou o produto teórico) e dividir. Reações reais pedem atenção a essa distinção sempre que aparecem porcentagens.

Na prática, basta pensar: o valor pedido deve ser maior ou menor que o de partida? Se um material com 50% de pureza precisa fornecer 450 g de substância ativa, são necessários 900 g, o dobro.

> [!bizu] Pureza e rendimento no lugar certo
> Pureza corrige o **reagente** que entra. Rendimento corrige o **produto** que sai. Para achar o reagente de uma meta, desfaça as duas correções no sentido contrário.

## Reagente limitante e reagente em excesso

Quando o enunciado informa a quantidade de **dois ou mais reagentes**, desconfie: eles raramente estão na proporção exata. O **reagente limitante** acaba primeiro e determina a quantidade de produto. O **reagente em excesso** sobra no final. 

Pense nos kits de lanche de um plantão. Cada kit leva 2 fatias de pão, 1 fruta e 1 suco. Com 20 fatias, 7 frutas e 12 sucos disponíveis, as frutas são os ingredientes que acabam primeiro: só dá para montar 7 kits. Sobrará pão (6 fatias) e suco (5 unidades), por mais que o restante seja farto. A receita não muda; quem determina o total é o item que rende o menor número de kits. Nas reações, os coeficientes fazem o papel da receita.

### Como identificar

1. Converta cada reagente em mols.
2. Divida cada número de mols pelo respectivo coeficiente.
3. O **menor** quociente indica o limitante.
4. Calcule o produto a partir dele e depois a sobra dos demais.

Não vale comparar massas nem mols brutos: a comparação precisa considerar os coeficientes.

Outro caminho dá o mesmo resultado. Escolha um dos reagentes e calcule quanto do outro seria preciso para consumi-lo todo. Se a quantidade necessária for maior que a disponível, o segundo é o limitante; se for menor, o primeiro é o limitante e o segundo sobra. Use o método que lhe parecer mais lógico.

> [!resolvido] Amônia com um reagente limitante
> **Enunciado.** Reagem 56 g de N₂ com 9 g de H₂. Qual a massa de NH₃ e a sobra? (N₂ + 3 H₂ → 2 NH₃)
> 1. N₂: 56 / 28 = 2 mol. H₂: 9 / 2 = 4,5 mol.
> 2. Quocientes: 2 / 1 = 2 e 4,5 / 3 = 1,5. O H₂ é o limitante.
> 3. NH₃: 4,5 × 2 / 3 = 3 mol, ou 51 g.
> 4. N₂ consumido: 1,5 mol, 42 g; sobra 56 − 42 = 14 g.
> **Resposta:** 51 g de amônia e 14 g de N₂ em excesso. Antes e depois, há 65 g.

A conferência por conservação é rápida: a soma das massas iniciais deve igualar produtos mais sobras.

No exemplo, a massa de hidrogênio é a menor e ele é o limitante, mas isso é coincidência. Quatro gramas de H₂ (2 mol) com 14 g de N₂ (0,5 mol) tornariam o nitrogênio limitante, apesar de ele pesar mais.

> [!resolvido] Fosfato de sódio
> **Enunciado.** Reagem 9 mol de NaOH com 4 mol de H₃PO₄: 3 NaOH + H₃PO₄ → Na₃PO₄ + 3 H₂O. Que massa de sal se forma e o que sobra? (Na₃PO₄ = 164; H₃PO₄ = 98)
> 1. Quocientes: 9 / 3 = 3 e 4 / 1 = 4. O NaOH limita.
> 2. Sal: 9 / 3 = 3 mol, ou 492 g.
> 3. Ácido consumido: 3 mol; sobra 1 mol, 98 g.
> **Resposta:** 492 g de fosfato de sódio e 98 g de ácido em excesso.

Se a questão pedir o rendimento de uma reação com limitante, o produto teórico é sempre o que o limitante permite, e nunca o que o reagente em excesso permitiria.

### Excesso percentual

Às vezes um reagente é fornecido de propósito em excesso para garantir o consumo do outro. O excesso percentual é calculado sobre a quantidade **necessária**:

    excesso (%) = (fornecido − necessário) / necessário × 100

Se a queima completa de um combustível requer 10 mol de O₂ e são fornecidos 12 mol, o excesso é de 20%. Como o ar tem cerca de 21% de oxigênio em mol, esses 12 mol correspondem a cerca de 57 mol de ar.

### Quando os reagentes vêm em unidades diferentes

Uma questão pode informar um reagente em massa e o outro em volume de solução ou de gás. Cada um é convertido em mols pelo seu próprio caminho: massa dividida pela massa molar, volume de gás pelo volume molar e volume de solução multiplicado pela concentração. Só depois se comparam os quocientes. Pretender comparar gramas com litros leva a erro certo.

Se o enunciado informa quanto de produto foi efetivamente obtido, a limitação e o rendimento se separam: o limitante dá o teto, e o valor medido, o rendimento. Uma sobra do reagente em excesso não é perda de rendimento, pois nunca poderia ter virado produto.

## Problemas combinados

Quando pureza, limitante e rendimento aparecem juntos, siga uma ordem fixa. O esquema mostra o caminho.

```mermaid Ordem de resolução com três correções
flowchart TD
  A[Descontar impurezas] --> B[Converter reagentes em mol]
  B --> C[Achar o limitante]
  C --> D[Calcular o produto teórico]
  D --> E[Aplicar o rendimento]
  E --> F[Calcular sobras pelo consumo real]
```

> [!resolvido] Alumínio impuro em ácido
> **Enunciado.** 60 g de alumínio com 90% de pureza reagem com 4,5 mol de HCl; o rendimento é 80%. Que volume de H₂, nas CNTP, é obtido? (Al = 27; 2 Al + 6 HCl → 2 AlCl₃ + 3 H₂)
> 1. Alumínio puro: 54 g, ou 2 mol.
> 2. Quocientes: Al 2 / 2 = 1; HCl 4,5 / 6 = 0,75. O ácido limita.
> 3. H₂ teórico: 4,5 × 3 / 6 = 2,25 mol.
> 4. Com 80%: 1,8 mol, ou 40,3 L.
> **Resposta:** cerca de 40,3 L de H₂.

No cálculo da sobra, use o que realmente reagiu. Se o enunciado não disser o contrário, admite-se que a fração não convertida permanece como reagente. Na resposta, indique sempre a unidade e o nome da substância, porque alternativas trocam o reagente em excesso pelo limitante.

## Mapa da seção

A tabela resume as correções.

| Situação | Fórmula de partida | Efeito |
| --- | --- | --- |
| Rendimento | obtido / teórico | reduz o produto |
| Pureza | pura = amostra × teor | reduz o reagente útil |
| Limitante | menor mol ÷ coeficiente | define o produto |
| Excesso | fornecido − consumido | sobra no final |
| Etapas | produto dos rendimentos | perdas se acumulam |

### Para fixar

- Rendimento é a quantidade obtida dividida pela teórica, vezes 100.
- Para uma meta com perdas, divida a meta pelo rendimento decimal.
- O rendimento global de etapas é o produto dos rendimentos.
- Somente a massa pura do reagente entra na proporção.
- O limitante tem a menor razão entre mols e coeficiente.
- A sobra é a quantidade inicial menos a consumida.
- A ordem é pureza, mols, limitante, teórico e rendimento.
