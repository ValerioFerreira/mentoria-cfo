---
tema: "raciocinio-logico/exercicios-resolvidos"
titulo: "Lógica em exemplos resolvidos"
disciplina: "raciocinio-logico"
paginas: 2
secoes: ["lei:rl-exemplos"]
---
```mapa
Lógica em exemplos
- Quantificadores → 1
  - todo ↔ algum... não !cai
  - nenhum ↔ algum
- Negações → 2, 3
  - não (se p, então q) = p e não q !cai
  - De Morgan: nega as partes e troca e/ou
- Equivalências e tabela → 4, 5
  - contrapositiva: se não q, então não p !decorar
  - n proposições simples = 2ⁿ linhas
- Dedução → 6, 9
  - comece pela informação forte
  - duas falas contraditórias: só uma é verdadeira !pegadinha
- Argumentos e diagramas → 7, 8
  - válido: premissas V nunca dão conclusão F
  - afirmar o consequente é inválido !pegadinha
- Contagem e probabilidade → 10, 11
  - ordem importa: arranjo; não importa: combinação !cai
  - pelo menos um = 1 − nenhum
```

### Negar "todo", "algum" e "nenhum" !cai
Símbolos do tema: `~p` (não p), `∧` (e), `∨` (ou), `→` (se..., então...), `≡` (equivale a).

**Caso.** Negue "Todos os inscritos fizeram a prova". **Passo 1**: basta **um** inscrito que não fez. **Passo 2**: troque "todo" por "algum... não" e mantenha o resto. **Resposta**: "Algum inscrito não fez a prova" (ou "nem todo inscrito fez"). **Errado**: "Nenhum inscrito fez a prova", a **contrária**: as duas podem ser falsas juntas.

**Outros**: "Nenhum documento foi assinado" → "Algum documento foi assinado"; "Algum servidor chegou atrasado" → "Nenhum servidor chegou atrasado".

### Negar a condicional
**Caso.** Negue "Se o relatório está pronto, então a reunião acontece". **Passo 1**: `p → q` só é falsa com p V e q F. **Passo 2**: `~(p → q) ≡ p ∧ ~q`: repita o antecedente, troque "se..., então" por "e" e negue o consequente. **Resposta**: "O relatório está pronto **e** a reunião não acontece". **Errados**: "Se o relatório não está pronto, a reunião não acontece" (inversa) e "Se o relatório está pronto, a reunião não acontece" (a negação de uma condicional não é uma condicional).

### Negar "e" e "ou" (leis de De Morgan)
**Regra**: negue cada parte e troque o conectivo: `~(p ∧ q) ≡ ~p ∨ ~q`; `~(p ∨ q) ≡ ~p ∧ ~q`.

**Caso 1.** "Pedro estuda e trabalha" → negação: "Pedro não estuda **ou** não trabalha" (basta falhar uma parte).

**Caso 2.** "Ana viaja ou fica em casa" → negação: "Ana não viaja **e** não fica em casa" ("Ana **nem** viaja **nem** fica em casa").

**Caso 3.** "Não é verdade que Lia canta e dança" equivale a "Lia não canta ou não dança".

### Equivalências da condicional !cai
**Caso.** O que equivale a "Se Carla é aprovada, então ela comemora"? **Passo 1**: contrapositiva `p → q ≡ ~q → ~p` (inverta a ordem e negue as duas partes): "Se Carla **não** comemora, então **não** foi aprovada". **Passo 2**: forma com "ou", `p → q ≡ ~p ∨ q` (negue só o antecedente e troque a seta por "ou"): "Carla **não** é aprovada **ou** comemora". **Não equivalem**: a recíproca "Se comemora, foi aprovada" e a inversa "Se não é aprovada, não comemora".

**Caminho inverso** (`p ∨ q ≡ ~p → q`): "Estudo ou não passo" = "Se **não** estudo, então não passo".

### Tabela-verdade curta
**Caso 1.** Linhas da tabela de `(p ∧ q) → r`: 3 proposições simples distintas, `2³ = 8` linhas.

**Caso 2.** Com p V, q F e r F: `p ∧ q` = F (a conjunção exige as duas V) e `F → F` = V. **Resposta**: `(p ∧ q) → r` é verdadeira.

**Caso 3.** `p → (p ∨ q)` é tautologia? Nas 4 linhas (p, q) = VV, VF, FV, FF, `p ∨ q` vale V, V, V, F e a condicional vale V, V, V, V (só F → F no último caso, que é V). **Resposta**: sim, só V na última coluna (só F seria contradição; V e F, contingência).

### Deduzir a partir de premissas verdadeiras
**Caso.** São verdadeiras: (1) "Se João vai à festa, Maria vai"; (2) "Se Maria vai, Lúcia não vai"; (3) "Lúcia foi à festa". **Passo 1**: comece pela proposição simples (3): Lúcia foi. **Passo 2**: em (2), o consequente "Lúcia não vai" é F; condicional V com consequente F exige antecedente F: Maria **não** foi. **Passo 3**: em (1), "Maria vai" é F, logo João **não** foi. **Resposta**: nem João nem Maria foram. Cuidado: condicional com antecedente F é V e **nada diz** do consequente.

### Argumento válido × inválido !cai !wide
**Válido** = é impossível ter as premissas V e a conclusão F. **Teste**: tente premissas V com conclusão F; se conseguir, é inválido. Primeira premissa de todos: "Se estudo, passo" (`p → q`).

| Segunda premissa | Conclusão | Nome | Veredito |
|---|---|---|---|
| Estudei (p) | passei (q) | modus ponens | válido |
| Não passei (~q) | não estudei (~p) | modus tollens | válido |
| Passei (q) | estudei (p) | afirmação do consequente | **inválido** (passou sem estudar: premissas V, conclusão F) |
| Não estudei (~p) | não passei (~q) | negação do antecedente | **inválido** (mesmo contraexemplo) |

As duas inválidas são **falácias formais** (erro de forma com aparência de raciocínio correto). Validade é da **forma**, não do conteúdo: um argumento válido com premissa falsa pode ter conclusão falsa.

### Silogismo com diagramas
**Caso.** "Todo atleta é disciplinado" e "Algum estudante é atleta". **Passos**: o círculo dos atletas fica **dentro** do dos disciplinados; o dos estudantes corta o dos atletas, e essa parte comum fica dentro dos disciplinados. **Resposta**: "Algum estudante é disciplinado" é **necessária**. **Não necessárias**: "Todo estudante é disciplinado" e "Algum disciplinado não é estudante" (cada uma falha em algum desenho). A conclusão só vale se aparecer em **todos** os desenhos possíveis. Com "nenhum": "Nenhum A é B" (círculos separados) e "Todo C é A" dão "Nenhum C é B".

### Verdade e mentira
**Caso.** Uma só de três pessoas quebrou um vaso. A: "Foi B". B: "Não fui eu". C: "Não fui eu". Só uma fala a verdade. **Atalho**: as falas de A e B são **contraditórias** (uma afirma e a outra nega o mesmo fato), então exatamente uma delas é verdadeira; como só há uma verdade, C mente: foi C. **Conferência**: se fosse A, B e C diriam a verdade; se fosse B, A e C; se fosse C, só B. **Resposta**: C quebrou; B fala a verdade.

### Contagem simples
**Caso 1.** Senha de 2 letras (26 opções cada, com repetição) seguidas de 3 algarismos (10 cada): etapas em sequência ("e") **multiplicam**, `26 · 26 · 10 · 10 · 10 = 676.000`.

**Caso 2.** Entre 6 pessoas, escolher presidente, vice e secretário: a **ordem importa** (cargos diferentes), arranjo `6 · 5 · 4 = 120`. Escolher uma comissão de 3: a ordem **não importa**, combinação `C(6, 3) = 120 ÷ 3! = 120 ÷ 6 = 20`.

**Caso 3.** Anagramas (reordenações das letras) de AMOR: `4! = 24`. De ARARA (três A e dois R): `5! ÷ (3! · 2!) = 120 ÷ 12 = 10`.

### Probabilidade simples
**Regra**: `P = casos favoráveis ÷ casos possíveis`, com resultados igualmente prováveis.

**Caso 1.** Urna com 3 bolas vermelhas e 5 azuis: P(vermelha) = `3/8`.

**Caso 2.** Dois dados: P(soma 7)? Possíveis `6 · 6 = 36`; favoráveis (1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1) = 6. **Resposta**: `6/36 = 1/6`.

**Caso 3.** Três lançamentos de moeda: P(pelo menos uma cara) = 1 − P(nenhuma cara) = `1 − (1/2)³ = 7/8`.

**Caso 4.** Da mesma urna, duas vermelhas seguidas **sem reposição**: `3/8 · 2/7 = 6/56 = 3/28` (a segunda retirada tem uma bola a menos).

### Não confunda
- **Negação × contrária de "todo"**: a negação de "todo A é B" é "algum A não é B"; "nenhum A é B" é a contrária, e as duas podem ser falsas.
- **Negação × equivalente da condicional**: a negação de "se p, então q" é "p e não q"; as equivalentes são "se não q, então não p" e "não p ou q".
- **Modus tollens × negação do antecedente**: negar o consequente permite negar o antecedente; negar o antecedente não permite concluir nada sobre o consequente.
- **Conclusão necessária × possível**: necessária aparece em todos os diagramas; possível aparece só em alguns.
- **Arranjo × combinação**: cargos diferentes (a ordem muda o resultado) pedem arranjo; comissão (a ordem não muda) pede combinação.
- **"Pelo menos um" × "exatamente um"**: "pelo menos um" é 1 − P(nenhum); "exatamente um" soma só os casos com um único sucesso.
