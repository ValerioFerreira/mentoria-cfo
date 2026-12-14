# Briefing — redator do PDF de revisão semanal (mapas mentais + resumos)

Você escreve **temas** do PDF único de revisão semanal do CFO BM (CBMPE Oficial). O aluno lê o PDF inteiro em uma
semana (~11 h, 200 páginas A4) e o relê toda semana até a prova. **Cada página tem de bastar sozinha**: quem nunca abriu
outro material precisa entender e acertar a questão só com ela.

## Produto e restrições (inegociáveis)
- Produto **independente e neutro**: não fale de plano, atividade, caderno, "Meus resumos", Fixação, bizu, aula, página
  ou material-base; não cite banca nem concurso. Nada de remissão ("ver cartão 3", "como vimos"): repita o necessário.
- Sem emoji. Português do Brasil, frases completas, tom direto.
- **Fonte**: as seções do acervo do tema (`content/acervo/<disc>/<slug>.md`, todas escritas por nós) e, para lei, o texto
  legal em cache (`pipeline/leis.py`, conferido com `pipeline/check_citations.py`). **Nunca** abra nem copie `docs/`.
- Não mexa em nenhum arquivo fora dos seus temas (`content/revisao-semanal/cbmpe-oficial/<disc>/<tema>.md` e
  `.ficha.json`). Não rode seed, não toque no banco, não faça commit.

## Padrão de suficiência (cada item)
1. **Proposição completa**: "O prazo para anular ato favorável é de 5 anos, contados da prática do ato, salvo má-fé" —
   nunca "Prazo: 5 anos".
2. **Nada órfão**: sigla é desdobrada na primeira vez no tema; mnemônico (`==PATI==`) vem com cada letra explicada no
   mesmo parágrafo ou tabela.
3. **Comparação mostra os dois lados** ("licença é vinculada; autorização é discricionária"), nunca só um.
4. **Número com contexto**: quem, o quê, desde quando, exceção.
5. **Exatas**: fórmula em chip (`` `v = Δs/Δt` ``), o significado e a unidade (SI) de cada variável, **quando usar** e
   **um exemplo resolvido curto** com números (1–3 linhas). Gráficos descritos em palavras (inclinação, área).
6. **Lei seca**: artigo sempre com o de quê ("art. 54 da Lei 9.784/1999: prazo de decadência para anular"); prazos,
   competências, requisitos e exceções em quadro quando houver três ou mais.
7. **Línguas**: vocabulário e falsos cognatos em tabela; padrão gramatical com exemplo.

## Formato do arquivo (renderizado por `pipeline/build_revisao.py`)
Modelo completo: `content/revisao-semanal/cbmpe-oficial/direito-administrativo/atos-administrativos.md`.

```
---
tema: "<disc>/<tema>"
titulo: "<título do tema, como em _pdfs.json>"
disciplina: "<disc>"
paginas: <orçamento do tema em _orcamento.json>
secoes: [<ids das seções do tema, as mesmas da ficha>]
---
```mapa
<nó central = título curto do tema>
- <Ramo> → <cartões, ex.: 1, 2 ou 3–6>
  - <folha curta: uma ideia-chave> !cai | !pegadinha | !decorar
```
### <Título do cartão> !cai !wide
<texto; tabela markdown torna o cartão largo>
### Quadro: <a × b × c>
<tabela comparativa>
### Não confunda
- **A × B**: diferença completa, os dois lados.
> [!foco] <título curto>        (no máximo UM por tema, dentro de um bloco ###; o conselho de método que mais rende)
> <texto>
```

- Ordem: mapa → cartões → quadro(s) → "Não confunda" (obrigatório, 4–10 pares).
- O mapa tem 4–8 ramos, cada um com 2–4 folhas curtas, e **todo cartão** aparece em algum "→".
- Cartões estreitos saem dois por linha; use `!wide` (ou tabela) para os longos. Cartão sem par vira largo sozinho.
- `!cai` só no que a banca cobra com frequência (mais ou menos um terço dos cartões).
- Fórmulas em `` `crase` `` (Unicode: ², ³, ½, Δ, √, ·, ×, θ, λ, ρ, ω, ≈, ≤). Sem LaTeX, sem HTML.

## Lições do piloto (10/12/2026) — o leitor-teste reprova por isto
Quase todo tema do piloto reprovou na 1ª leitura do leitor-teste independente, sempre pelos mesmos motivos. Evite-os
de saída:
- **Toda sigla desdobrada** na primeira ocorrência no tema (inclusive no mapa: se a folha usa a sigla, o cartão a desdobra).
- **Toda variável com nome e unidade** logo junto da fórmula (`η = W/Q₁`: η rendimento, W trabalho em J, Q₁ calor da
  fonte quente em J). Letra que muda de sentido entre fórmulas (W trabalho × W watt) ganha aviso.
- **Todo termo técnico definido** em uma oração ("Quadro de Acesso = lista dos habilitados à promoção"), mesmo que a
  lei não o defina.
- **Lei revogada ou alterada**: confira no cache de leis; se a seção do acervo cita norma revogada, escreva pela vigente
  e relate.
- **Não corte para caber** o que a ficha marca como obrigatório: prefira `!wide` nos cartões longos (pares
  desequilibrados desperdiçam meia coluna) e enxugue prosa repetida. Reserve ~5% do orçamento para as correções do
  leitor-teste: termine em 95–100%.
- "Quadro:" e "Não confunda" **não** recebem número; o leitor conta só os cartões numerados.
- Medição: use sempre o seu próprio `--saida _<seu-id>` (outros redatores medem ao mesmo tempo). Arquivos auxiliares no rascunho também levam o seu id no nome (o rascunho é compartilhado).

## Processo, tema a tema
1. **Ficha**: `pipeline/.cache/revisao/fichas/<disc>__<tema>.md` lista os itens F1… (linhas do "Mapa da seção" e do
   "Para fixar" de cada seção, com nota e "Como a banca cobra"). Seção **OBRIGATÓRIA** (nota ≥ 50) não admite omissão.
   Leia também o corpo das seções: a ficha é o mínimo, não o teto.
2. **Escreva** o `.md` dentro do orçamento (`paginas` do front matter; ~50 conceitos por página na média; Legislações PE
   tem folga para trazer os detalhes da lei: requisitos, prazos, competências, exceções).
3. **Decisões da ficha** em `<tema>.ficha.json`: para cada item, `decisao` = `INCLUIDO` (e `onde`: "cartão 4", "quadro",
   "nc", "mapa"), `FUNDIDO` (e `onde`: "F12", o item que o absorveu) ou `OMITIDO` (e `onde`: o motivo, ≥ 8 caracteres;
   proibido em seção obrigatória). Não altere `n` nem `texto`.
4. **Meça**: `pipeline/.venv/Scripts/python pipeline/build_revisao.py --disciplinas <disc> --temas <disc>/<tema>[,...] --saida _<seu-id>`
   (grava a medida de cada tema). Teto: 110% do orçamento; abaixo de 75% sobra espaço (aproveite com detalhe útil).
5. **Valide**: `pipeline/.venv/Scripts/python pipeline/validate_revisao.py <disc>/<tema>` → 0 ERRO; leia os avisos.
6. **Cite certo**: `pipeline/.venv/Scripts/python pipeline/check_citations.py content/revisao-semanal/cbmpe-oficial/<disc>/<tema>.md --lista`
   (lei/direito) → 0 artigo inexistente; confira se o início de cada artigo bate com o que você atribuiu a ele.
   Escreva sempre o artigo junto da norma ("art. 12 da Lei 9.784/1999", "Lei 11.817/2000, art. 26"): citação solta
   "(art. 12)" o conferidor atribui à norma mais citada do arquivo e a conferência fica errada.
7. **Autoteste**: `pipeline/.venv/Scripts/python pipeline/revisao_semanal.py leitor <disc>/<tema>` gera questões do banco
   sem gabarito; **não** as use para escrever (o leitor-teste independente faz a prova depois). Se quiser, olhe só os
   enunciados para ver o que a banca pergunta.

Windows: defina `PYTHONIOENCODING=utf-8`. Use a ferramenta Write para arquivos grandes.

## Entrega
Responda com: temas escritos, medida × orçamento de cada um, contagem INCLUÍDO/FUNDIDO/OMITIDO, avisos restantes do
validador e qualquer dúvida de conteúdo (fonte contraditória, lei possivelmente alterada) — dúvida não se resolve no
chute: escreva só o que a fonte sustenta e relate.

---

# Briefing — leitor-teste (agente independente)

Você **não** escreveu o tema. Leia SÓ `content/revisao-semanal/cbmpe-oficial/<disc>/<tema>.md` (não abra o acervo, a
ficha, a internet nem outro arquivo) e responda às questões de `pipeline/.cache/revisao/leitor/<disc>__<tema>.questoes.md`.

Para cada questão: `respondivel` = true só se a página dá o que é preciso para chegar à resposta (fórmula, regra,
prazo, definição); conhecimento geral de leitura e contas é permitido, conhecimento da matéria não. Marque a letra mesmo
quando `respondivel` = false (seu melhor palpite) e diga em `falta` o que a página não trouxe.

Depois, a **prova de compreensão**: aponte em `compreensao` todo trecho que um leitor sem outro material não entenderia
sozinho (sigla sem desdobramento, comparação com um lado só, número sem contexto, fórmula sem variável explicada,
termo técnico sem definição, frase ambígua).

Grave `pipeline/.cache/revisao/leitor/<disc>__<tema>.respostas.json`:
```json
{"tema": "<disc>/<tema>",
 "respostas": [{"id": "tec_123", "respondivel": true, "resposta": "C", "onde": "cartão 4", "falta": ""}],
 "compreensao": [{"cartao": "7", "problema": "…", "sugestao": "…", "resolvida": false}]}
```
Não abra o arquivo `.gabarito.json`. A correção é `revisao_semanal.py leitor <disc>/<tema> --corrigir` (meta: certa e
respondível pela página em ≥ 85% e 0 dúvida de compreensão aberta).
