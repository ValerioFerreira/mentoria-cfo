---
tema: "raciocinio-logico/argumentacao"
titulo: "Quantificadores, diagramas lógicos e argumentação"
disciplina: "raciocinio-logico"
paginas: 2.45
secoes: ["raciocinio-logico/argumentos-estrutura-basica-reconhecimento-classificacao-inducao", "raciocinio-logico/analogia-abducao-triade-peirce-falacias-formais", "raciocinio-logico/falacias-informais-ii-emocoes-generalizacoes-causalidade", "raciocinio-logico/transitividade-condicional-regras-inferencia", "raciocinio-logico/falacias-informais-i-ad-hominem-autoridade", "raciocinio-logico/verificacao-validade-diagramas-premissas-tabela-verdade", "raciocinio-logico/questoes-classicas-valores-indeterminados-visao-geral", "raciocinio-logico/conectivos-logicos-questoes-classicas-metodo-quatro", "raciocinio-logico/argumentos-dedutivos-validade-veracidade-silogismo-categorico", "raciocinio-logico/sentencas-abertas-quantificadores-negacao-proposicoes-quantificadas", "raciocinio-logico/proposicoes-categoricas-quadrado-logico-diagramas"]
---
```mapa
Argumentação
- Argumento → 1
  - premissas + conclusão
  - dedutivo: válido ou inválido !cai
  - indutivo, analogia, abdução: forte ou fraco
- Validade → 2, 4, 5
  - válido = premissas V nunca dão conclusão F !cai
  - modus ponens e modus tollens !decorar
  - método das quatro etapas
- Quantificadores → 6, 7
  - negar "todo": algum... não !cai
  - diagramas: testar todos os desenhos
- Falácias → 3, 8, 9
  - formais: afirmar o consequente, negar o antecedente !pegadinha
  - ad hominem, espantalho, falso dilema
  - causa, generalização, ambiguidade
```

### Argumento: dedução, indução, analogia e abdução !cai !wide
| Tipo | O que faz | Avaliação |
|---|---|---|
| Dedutivo (analítico) | tira das premissas o que já estava nelas | **válido** ou **inválido** |
| Indutivo (sintético) | generaliza casos (lei científica) ou aplica uma fração a um indivíduo | **mais forte** ou **mais fraco**, nunca válido |
| Analogia | A e B têm p, q, r; A tem z; logo B provavelmente tem z | indutivo: fortalece com mais casos e semelhanças relevantes; enfraquece com desanalogias |
| Abdução | propõe a **melhor explicação** (hipótese) para fatos observados | mais forte ou mais fraca conforme novas evidências |

A indução fica **mais forte** com mais observações, percentual maior na premissa ou conclusão **mais modesta**. **Tríade de Peirce** (combina dois de três: regra, caso, resultado): dedução conclui o **resultado**; indução, a **regra**; abdução, a **hipótese** (caso).

**Argumento** = premissas (razões) + conclusão ligadas por inferência; frase isolada não é argumento. Premissa vem depois de *pois, porque, visto que, dado que, uma vez que*; conclusão, depois de *logo, portanto, por conseguinte, assim*, ou com estimativa (*deve, talvez, possivelmente*), em qualquer posição do texto. **Argumento** tenta provar uma tese em disputa; **explicação** dá a causa de um fato já aceito.

### Validade × veracidade !cai
**Validade** é da forma do argumento: é válido quando é **impossível** ter todas as premissas V e a conclusão F. **Veracidade** é das proposições. Só a combinação premissas V com conclusão F é proibida no válido: com premissa falsa a conclusão pode ser falsa, e premissas e conclusão V não provam validade.

Testes: (a) **condicional associada** `(P1 ∧ P2 ∧ ... ∧ Pn) → C` é tautologia (verifique na tabela-verdade de `2ⁿ` linhas); (b) **conclusão falsa**: suponha C falsa e tente manter as premissas V; se for impossível, é válido; (c) **premissas verdadeiras**: parta da premissa em formato fácil e deduza.

### Falácias formais
**Falácia** (sofisma) é raciocínio errado com aparência de correto: **formal** = dedução inválida pela forma; **informal** = erro de conteúdo, relevância ou linguagem. Argumento válido com premissa falsa **não** é falácia. **Afirmação do consequente**: `p → q`; `q`; logo `p` (ou concluir `q → p`). **Negação do antecedente**: `p → q`; `~p`; logo `~q` (ou concluir `~p → ~q`).

### Regras de inferência !cai !wide
| Regra | Premissas | Conclusão |
|---|---|---|
| Modus ponens | `p → q`; `p` | `q` |
| Modus tollens | `p → q`; `~q` | `~p` |
| Silogismo hipotético (transitividade) | `p → q`; `q → r` | `p → r` |
| Silogismo disjuntivo | `p ∨ q`; `~p` | `q` |
| Dilema construtivo | `p → q`; `r → s`; `p ∨ r` | `q ∨ s` |
| Dilema destrutivo | `p → q`; `r → s`; `~q ∨ ~s` | `~p ∨ ~r` |

Para encadear, use a contrapositiva (`p → q ≡ ~q → ~p`) e `p ∨ q ≡ ~p → q`. Atalhos: `~p → p` verdadeira obriga p V; `p → ~p` verdadeira obriga p F.

### Questões de valores: método das quatro etapas
(1) Ache o **formato fácil** (proposição simples, conjunção V, disjunção F ou condicional F), que fixa valores. (2) Passe para símbolos. (3) Propague os valores pelas demais premissas. (4) Teste as alternativas: só serve a que é V em todos os casos. Cuidados: condicional com antecedente F é V e **nada diz** do consequente (valor indeterminado: a alternativa que dele depende não é necessária); numa cadeia de condicionais V, o último consequente F torna F todos os antecedentes; afirmações ditas **falsas** entram como F; "nem p nem q" = "não p e não q"; "ou... ou" exige valores diferentes.

### Quantificadores e negação !cai
**Sentença aberta** tem variável e não tem valor lógico; o quantificador a fecha. **Universal** `∀`: todo, qualquer, cada, nenhum. **Existencial** `∃`: existe, algum, pelo menos um (não significa "um só").
Negações: "todo A é B" → "algum A não é B"; "nenhum A é B" → "algum A é B"; "algum A é B" → "nenhum A é B"; "algum A não é B" → "todo A é B". O contexto ("com óculos", "nesta sala") não muda na negação. "Todo A é B" equivale a "se é A, então é B" (a recíproca não vale).

### Quadrado lógico, silogismo e diagramas !wide
Formas: **A** (todo, universal afirmativa), **E** (nenhum, universal negativa), **I** (algum, particular afirmativa), **O** (algum... não, particular negativa). **Contraditórias** (A–O, E–I): uma é V e a outra F. **Contrárias** (A–E): não podem ser ambas V, podem ser ambas F. **Subcontrárias** (I–O): não podem ser ambas F. **Subalternas** (A–I, E–O): mesma qualidade, quantidade diferente.

**Silogismo categórico**: termo **maior** = predicado da conclusão; **menor** = sujeito da conclusão; **médio** = aparece nas premissas e some na conclusão. Regras: só três termos; médio universal ao menos uma vez; conclusão não vai além das premissas; acompanha a premissa mais fraca (negativa ou particular); de duas afirmativas não sai negativa; de duas particulares ou duas negativas nada se conclui.

**Diagramas**: todo A é B = A dentro de B; nenhum = círculos separados; algum = interseção. A conclusão só é necessária se valer em **todos** os desenhos possíveis.

### Falácias informais: ataque e desvio !wide
| Falácia | O que faz |
|---|---|
| Ad hominem | ataca quem fala: **ofensivo** (caráter), **circunstancial** (interesse ou posição do autor), ***tu quoque*** (incoerência entre dizer e fazer) |
| Apelo à autoridade | cita autoridade fora da área, vaga ("especialistas dizem") ou sem respaldo; citar perito identificado, da área e em consenso é legítimo |
| Apelo à ignorância | "ninguém provou que é falso, logo é verdadeiro" (ou o inverso) |
| Falso dilema | reduz as opções a dois extremos, escondendo as intermediárias |
| Pergunta complexa | pressupõe um fato ("parou de desviar verbas?"): sim e não incriminam |
| Espantalho | distorce a tese do oponente para refutá-la |
| Petição de princípio | a premissa já supõe a conclusão (círculo) |
| Conclusão irrelevante | premissas sem nexo com a tese defendida |
| Apelos ao povo, à piedade, à força e às consequências | trocam prova por adesão popular, pena, ameaça ou efeitos desejados |
| Falso escocês | redefine o grupo para excluir o contraexemplo ("não é um verdadeiro...") |

### Falácias de generalização, causa e linguagem !wide
| Falácia | O que faz |
|---|---|
| Acidente × inversão | aplica a regra geral ao caso que pedia exceção × transforma a exceção em regra |
| Divisão × composição | passa a propriedade do todo (ou da média) a cada parte × das partes ao todo |
| Indutivas | generalização apressada (amostra pequena), falsa analogia (casos muito diferentes), falácia do jogador (ignora a independência: a moeda segue 50%) |
| Derrapagem (bola de neve) | cadeia de condicionais com elo fraco até um desfecho extremo |
| Falsa causa | causa comum (calor explica sorvete e afogamento), *post hoc* (veio antes, logo causou), inversão de causa e efeito, causa complexa ou insignificante |
| Equívoco, anfibologia, ênfase | ambiguidade da palavra, da construção da frase ou do destaque |

Causa genuína exige correlação, precedência da causa e exclusão de outras causas.

### Não confunda
- **Válido × verdadeiro**: validade é da forma do argumento; verdade é das proposições.
- **Modus tollens × negação do antecedente**: negar o consequente permite negar o antecedente; negar o antecedente não permite negar o consequente.
- **Modus ponens × afirmação do consequente**: afirmar o antecedente garante o consequente; afirmar o consequente não garante o antecedente.
- **Contrárias × contraditórias**: contrárias (todo × nenhum) podem ser ambas falsas; contraditórias (todo × algum não) têm sempre valores opostos.
- **Negar "todo" × "nenhum"**: a negação de "todo A é B" é "algum A não é B", não "nenhum A é B".
- **Argumento × explicação**: o argumento prova uma tese em disputa; a explicação dá a causa de um fato aceito.
