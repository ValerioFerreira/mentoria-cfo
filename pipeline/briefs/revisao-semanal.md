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

---

# Anexo — PDF de revisão do CFOA (2º Tenente CFOA CBMPE, a partir de 14/12/2026)

Mesmo produto, mesmo padrão e mesmas regras acima; muda só o concurso. **Toda ferramenta leva `--concurso CBMPE_CFOA`**
(orçamento, fichas, medição, validação, leitor) e os arquivos ficam em `content/revisao-semanal/cbmpe-cfoa/<disc>/<tema>.md`.

- **Temas reaproveitados** (`cbmpe-cfoa/_reuso.json`): os 16 temas com exatamente as mesmas seções no CFO BM são lidos da
  pasta `cbmpe-oficial` (já passaram pelo leitor-teste) e têm as páginas presas às de lá. **Não os copie nem os edite**
  por aqui; correção neles vale para os dois PDFs e passa pelo fluxo do CFO BM (`--concurso CBMPE_OFICIAL`).
- **Temas com sufixo `~hash`** (ex.: `direito-constitucional/defesa-estado-ordem-social~6869c5`): o CFOA cobra só parte
  das seções do tema do CFO BM de mesmo nome. Parta do texto de lá como base, corte o que está fora das seções da ficha
  e ajuste ao orçamento. Os cartões, quadros e "Não confunda" mantidos continuam sob as mesmas regras (sigla desdobrada,
  os dois lados, número com contexto).
- **Matérias novas** (seções migradas dos volumes do CFOA em 14/12/2026): Direito Processual Penal Militar (CPPM,
  `cppm` no cache de leis: procedimento em sequência, prazos e competências em quadro), Direitos Humanos (DUDH, CEDAW
  `d4377`, CDPD `d6949`, PNDH-3 `d7037`, CF), Administração (autor → ideia central em quadro; modelos lado a lado) e
  Raciocínio Lógico (exatas: regra ou tabela-verdade + quando usar + exemplo resolvido curto). Algumas seções delas ainda
  dizem "capítulo anterior/seguinte": **não reproduza remissão**, escreva o conceito por inteiro.
- **Direito Administrativo do CFOA** cobra licitações (Lei 14.133/2021, `l14133`), improbidade (Lei 8.429/1992, `l8429`)
  e processo administrativo (Lei 9.784/1999), que no CFO BM eram de incidência zero: aqui têm questões e passam pelo
  leitor-teste como os demais.
- **Legislações PE do CFOA** tem os próprios temas (Código Disciplinar e Código de Ética; Estatuto e carreira;
  sindicância, investigação preliminar e normas da Administração estadual). Lei estadual fora do cache
  (ex.: Lei 11.781/2000): escreva só o que a seção do acervo sustenta e relate.
- Comandos: `revisao_semanal.py fichas <disc> --concurso CBMPE_CFOA`; `build_revisao.py --concurso CBMPE_CFOA
  --disciplinas <disc> --temas <disc>/<tema> --saida _<seu-id>`; `validate_revisao.py <disc>/<tema> --concurso CBMPE_CFOA`;
  `check_citations.py content/revisao-semanal/cbmpe-cfoa/<disc>/<tema>.md --lista`;
  `revisao_semanal.py leitor <disc>/<tema> --concurso CBMPE_CFOA [--corrigir]`. Montagem final:
  `build_revisao.py --concurso CBMPE_CFOA` → `material-pdf/revisao/cfoa.pdf`.


---

# Anexo — PDF de revisão do CFO PM (2º Tenente da PMPE, a partir de 19/12/2026)

Mesmo produto, mesmo padrão e mesmas regras; muda o concurso. **Toda ferramenta leva `--concurso PMPE_OFICIAL`** e os
arquivos ficam em `content/revisao-semanal/pmpe-oficial/<disc>/<tema>.md`. O dono aprovou 205 páginas em 19/12/2026.

- **Temas e fontes em `pmpe-oficial/_temas.json`** (o mapa do sistema não cobre o edital oficial da PMPE). 63 temas vêm
  prontos do CFO BM e do CFOA (`reuso`): **não os copie nem os edite**. Os novos têm três tipos de fonte:
  - seção do acervo (`<disc>/<slug>` → `content/acervo/<disc>/<slug>.md`);
  - `resumo:<disc>/<aNN>/<sNN>`: resumo analítico nosso, em `content/summaries/<disc>/<aNN>.json` (`segments[].analytic`).
    Pode estar desatualizado: confira na lei todo prazo, pena e artigo antes de escrever;
  - `lei:<nome>`: não há texto nosso. Cada item da ficha descreve **um ponto do edital que reúne vários conceitos**; escreva
    com as suas palavras a partir do texto legal em cache e cubra todas as partes do item.
- **No front matter**, `secoes` leva os mesmos ids da ficha, com o prefixo (`resumo:…`, `lei:…`).
- **Consulta às leis** (nunca leia a lei inteira): `pipeline/.venv/Scripts/python pipeline/leis.py lista | art <lei> 24 25 |
  buscar <lei> "expressão"`. Nomes: cp, cpp, cpm, cppm, cf, pe6123, pe6783, pe11781, l15358 (crime organizado, 2026), l15272,
  l12850, l9296, l12037, l9099, l8072, l11343, l10826, l9503, l14751, l13060, d12341, l13146, l10741, l13709, l12527,
  dl4657 (LINDB), dl3365, dl25, d592 (Pacto de direitos civis), d678 (Pacto de San José), d40, d98386, d3956, d65810, d99710.
  Textos soltos: `pipeline/.cache/leis_extra/` (Lei 4.132/1962 e Resolução 36/55 da ONU).
- **Vigência**: escreva pela redação vigente no cache. Onde mudança recente (leis de 2024 a 2026) altera resposta de questão
  antiga, diga a regra atual; se couber, "antes era X". Relate toda divergência entre o resumo e a lei.
- **Súmula e jurisprudência** não estão no cache: use as que a ficha, o resumo ou a seção trazem e as consolidadas de que
  você tem certeza do número e do teor; na dúvida, escreva a regra sem o número e relate.
- **Tratados**: nome do tratado, decreto brasileiro, o que protege, órgão de monitoramento (composição, mandato, como se
  aciona) e a diferença para o tratado parecido. Cite "art. 4º da Convenção Americana", nunca só "art. 4º".
- **Neutralidade**: o leitor estuda para um concurso policial, mas o texto continua sem citar concurso, banca ou cargo.
- Nos temas sem questões suficientes no banco, um **revisor contra a lei** confere cada afirmação além do leitor-teste.

# Anexo — PDFs de revisão do CFHP BM e CFHP PM (Soldados, 21/12/2026)

Mesmo produto; `--concurso CBMPE_SOLDADO` (pasta `cbmpe-soldado/`) ou `--concurso PMPE_SOLDADO` (`pmpe-soldado/`). Temas e fontes em
`_temas.json`. Para História de Pernambuco e Atualidades não há acervo nem lei: cada item `lei:` da ficha é um ponto do edital,
escrito a partir de fontes públicas confiáveis (duas fontes por fato; nada copiado; nunca `docs/`). Atualidades: todo número
que muda leva data; depois do redator, um **checador de fatos independente** confere cada afirmação antes do leitor-teste.
O banco mistura assuntos nas provas desses temas: o leitor marca `foraDoTema` e a nota sai sem essas questões.

# Anexo — PDF de revisão do Agente PCPE (Agente de Polícia da Polícia Civil de PE, 22/12/2026)

Mesmo produto, mesmo padrão; **toda ferramenta leva `--concurso PCPE_AGENTE`** e os arquivos ficam em
`content/revisao-semanal/pcpe-agente/<disc>/<tema>.md`. Prova de 60 questões de múltipla escolha (5 opções), mas o banco do
leitor-teste é quase todo certo/errado: a página tem de sustentar a assertiva exata (número, prazo, exceção, palavra absoluta).

- **Temas e fontes em `pcpe-agente/_temas.json`**: 61 temas vêm prontos do CFO BM, CFOA BM, CFO PM e CFHP (`reuso`; corrija
  na origem). Os 14 novos usam seção do acervo ou `resumo:<disc>/<aNN>/<sNN>` (resumo analítico nosso em
  `content/summaries/<disc>/<aNN>.json`, campo `segments[].analytic`). O resumo pode estar desatualizado: confira na lei todo
  prazo, pena, percentual e artigo antes de escrever e relate a divergência.
- **Leis no cache** (`leis.py art|buscar`): `l6404` (Lei das S.A.: demonstrações, reservas, dividendos), `pe6425` (Estatuto do
  Policial Civil), `pe6123` (Estatuto do Servidor de PE), `pelc137`, `pelc317`, `l11340` (Maria da Penha), `l9099` (Juizados),
  `cf`. A Constituição de PE e os Pronunciamentos do CPC **não** estão no cache: escreva só o que a seção do acervo ou o resumo
  sustenta e relate.
- **Contabilidade Geral** (10 das 60 questões): natureza "exatas + normas". Todo fato com o **lançamento** (D — conta /
  C — conta, valor) e um **exemplo numérico curto**; grupos do balanço e estrutura da DRE em quadro; cada CPC com número e o
  que define; percentuais da Lei 6.404/1976 com o artigo.
- **Raciocínio Lógico (conjuntos e matrizes)**: fonte nos resumos `raciocinio-logico/c01` e `c02` e nos complementos nossos
  `content/complements/rl-operacoes-conjuntos.md` e `rl-matrizes-determinantes.md`.
- **Estatística `variaveis-distribuicoes~5df3b9`**: o PCPE cobra só 2 das 23 seções do tema do CFO BM; parta do texto de
  `cbmpe-oficial/estatistica/variaveis-distribuicoes.md` e mantenha só variável aleatória discreta / função de probabilidade e
  distribuição uniforme contínua (com esperança e variância de cada uma, se a seção trouxer).
- **Neutralidade**: o leitor estuda para concurso policial, mas o texto não cita concurso, banca nem cargo.

## Auditoria do PDF do Agente (22/12/2026): variantes e medida
- **Variante de tema reaproveitado:** quando um tema pronto precisa mudar só para um concurso (corte fora do edital, troca de cartão, neutralidade), NÃO edite a origem: copie o `.md` e o `.ficha.json` para a pasta do concurso com o mesmo id do `_temas.json` e edite a cópia. Front matter: `paginas` novo, `titulo` pode mudar, `tema` e `secoes` como na origem. Ficha: `onde` renumerado; item de cartão cortado = OMITIDO com "fora do edital do <concurso> (variante): <motivo>" (o validador aceita como aviso). Rode `orcamento` depois: as páginas da variante viram as páginas fixas do tema. Leitor-teste de variante: gere o pacote com o concurso de ORIGEM (`leitor <tema> --concurso <origem>`; as questões vêm das seções de lá) e o leitor lê a página da variante; questões de assunto cortado = `foraDoTema`.
- **Medida:** sempre com `--disciplinas`; sem ela o `build_revisao.py` monta o PDF inteiro do concurso e regrava `_roteiro.json`.
- **Título de cartão** sem número ("### Conceito", não "### 1. Conceito"): a montagem numera.
