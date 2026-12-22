# Revisor C · Rodada 1 · PDF de revisão semanal do CFOA (16/12/2026)

**Objeto:** `material-pdf/revisao/cfoa.pdf`, 138 páginas no arquivo e 116,6 lidas, montado em 16/12 às 00:41.

**Leitura com atenção total:**
- págs. 1–4: capa, como usar, roteiro e sumário;
- págs. 13–23 e 33–41: Língua Portuguesa;
- págs. 106–117: Administração;
- págs. 133–138: Raciocínio Lógico.

**Lente aplicada ao PDF inteiro:** layout e coerência.
- **Imagens:** as 138 páginas foram renderizadas a 50 dpi e lidas em folhas de contato de 8 páginas. As páginas com problema foram vistas de novo a 70–110 dpi.
- **Texto:** extraído com pymupdf.
- **Verificação HTML × PDF:** um script de conferência compara cada bloco do HTML da montagem (`li`, `p`, `td`) com o texto do PDF. O script fica fora do projeto, em `C:/Users/Administrador/AppData/Local/Temp/claude/s/247008147171/scratchpad/chk.py`.

**Contas e exemplos de Raciocínio Lógico refeitos, todos certos:**
- BANANA = 60;
- roda (5 pessoas) = 24;
- alternados 4! × 3! = 144;
- divisores de 216 = 16;
- C(6, 4) = 15 e C(9, 2) = 36;
- 6 × 3 = 18;
- 10 ÷ 40 = 0,25;
- 3/5 × 2/4 = 0,3;
- Bayes 0,012 ÷ 0,032 = 0,375;
- as 5 linhas de equivalências e negações, as combinações (p→r)∧(q→r) e (p→q)∧(p→r), os dilemas e os atalhos ~p→p e p→~p;
- tríade de Peirce, quadrado lógico, negações de quantificadores e regras do silogismo.

**Administração:** conferi autores, teorias e classificações contra as seções do acervo e contra a literatura padrão. Bateram, com exceção dos pontos abaixo:
- Fayol (14 princípios, PO3C);
- Mintzberg (10 papéis, 6 partes, configurações);
- Katz;
- Likert;
- Blake e Mouton;
- Fiedler;
- Hersey e Blanchard;
- French e Raven;
- Schein e Hofstede;
- Trice e Beyer;
- Daft;
- Handy;
- Lewin;
- Kotter e Schlesinger;
- Keith Davis;
- SWOT cruzada;
- Robbins;
- Burns e Stalker;
- Woodward;
- Lawrence e Lorsch.

**Língua Portuguesa:** as regras e os exemplos estão certos, com exceção de C15. Os temas reaproveitados já vêm com as correções de 14/12 (hífen pré-/pós-/pró-, "mal-" antes de l, ênclise ao infinitivo).

---

## CRÍTICO

### C1. A montagem apaga conteúdo na virada de página, sem aviso
**Certeza alta.** Conferido no texto extraído e, nas págs. 37 e 126, também na imagem.

Seis trechos que estão no HTML da montagem não aparecem no PDF. Todos estavam na fronteira entre duas páginas.

| # | Págs. | O que sumiu | Tema (.md) |
|---|---|---|---|
| a | 37→38 | **O mapa inteiro** de "Compreensão, interpretação e coesão textual" (raiz "Texto: leitura e coesão", 5 ramos). O título do tema ficou sozinho no pé da pág. 37, e a pág. 38 já começa no cartão 1. | `cbmpe-oficial/lingua-portuguesa/texto.md` (REUSO) |
| b | 126→127 | **Os cartões 3 e 4 de Licitações**: "Disputa, julgamento e habilitação" e "Impugnação e recursos !decorar" (impugnação até 3 dias úteis antes da abertura; recurso em 3 dias úteis, com intenção manifestada imediatamente). O mapa manda a "→ cartões 1–4", e a pág. 126 fica 42% em branco. | `cbmpe-cfoa/direito-administrativo/licitacoes-contratos.md`, linhas 52–56 |
| c | 29→30 | O item "Plebiscito × referendo" do "Não confunda". | `cbmpe-oficial/direito-constitucional/direitos-garantias-fundamentais.md` (REUSO) |
| d | 49→50 | A linha "Comandante não evita perda de instalação ou navio (arts. 199–201)", com as penas "reclusão 2 a 8 / 2 a 6 / detenção 1 a 2". | `direito-penal-militar/crimes-militares~a3c438.md` |
| e | 51→52 | O item "Peculato × peculato-furto" do "Não confunda". | `direito-penal-militar/crimes-militares~a3c438.md` |
| f | 129→130 | A linha "Tenentes: podem ser relator ou escrivão × vedados" do quadro Conselho de Disciplina × Conselho de Justificação. | `direito-administrativo/processo-administrativo.md` |

**Consequências:**
- O aluno perde um mapa inteiro e um cartão de prazos marcado como DECORAR.
- O mapa de Licitações aponta para cartões que não existem.

**O mesmo defeito existe no PDF do CFO BM (`cfo-bm.pdf`).** O script acusa 16 blocos ausentes. Confirmei à mão que não aparecem:
- "Polígono × ogiva";
- "Titularidade × exercício";
- a exceção de *priceless*;
- "Plebiscito × referendo";
- a linha dos arts. 199–201.

Os demais blocos acusados ainda precisam ser conferidos à mão.

**Correção proposta:**
1. Achar a causa no motor. A suspeita é a regra de 14/12 que deixa quadros e listas continuarem na página seguinte, ou a compactação de 5% dos temas: o bloco que deveria passar para a página seguinte se perde.
2. **Pôr no `build_revisao.py` uma conferência obrigatória:** todo `li`, `p`, `td`, `h3` e toda raiz de mapa do HTML precisa aparecer no texto do PDF. Se algum faltar, a montagem falha. O script acima é uma base pronta e roda em menos de 5 s.
3. Remontar os dois PDFs.

---

## IMPORTANTE

### C2. A Redação Oficial não cobre o que o edital do CFOA pede (REUSO)
**Onde:** pág. 40–41, `cbmpe-oficial/lingua-portuguesa/redacao-oficial.md`, com 0,4 pág.

**O problema:**
- O edital do CFOA (`content/edital/cfoa/lingua-portuguesa.json`) pede expressamente: "aspectos gerais, características fundamentais, padrões, **emprego e concordância dos pronomes de tratamento, ofício, requerimento, parecer**".
- O tema traz só três cartões: atributos, fecho e abreviações.
- Ficaram de fora:
  - Vossa × Sua Excelência;
  - Excelência × Senhoria;
  - o vocativo e o endereçamento;
  - o padrão ofício.
- A seção `pronomes-tratamento-vocativo-concordancia-estrutura-padrao` já está no front matter do tema e traz tudo isso.
- Requerimento e parecer **não** têm seção no acervo: isso é lacuna do acervo.
- A Língua Portuguesa vale 20 das 100 questões.

**Texto proposto (cartão novo, cerca de 0,2 pág.), "Pronomes de tratamento e padrão ofício":**

> **Vossa** Excelência quando se fala **com** a autoridade; **Sua** Excelência quando se fala **dela**. Excelência para chefes de Poder, ministros, parlamentares e magistrados; Senhoria para as demais autoridades e particulares. Vocativo: "Excelentíssimo Senhor" só para os chefes de Poder; os demais, "Senhor + cargo,". Endereçamento: "A Sua Excelência o Senhor". O padrão ofício unificou aviso, ofício e memorando.

Conferir a lista de autoridades na seção do acervo, linhas 31–40.

**De onde sai o espaço:** do Nivelamento (C6), que repete o próprio Dia 2. Como o tema é REUSO, isso exige:
- ou uma versão própria do CFOA, quebrando o reaproveitamento;
- ou 0,2 pág. a mais também no CFO BM.

Nos dois casos, é preciso o OK do dono.

**Certeza:** alta (edital e acervo conferidos).

### C3. "Desconcentração" tem sentidos opostos em Administração e em Direito
**Onde:** págs. 111 e 114 (Administração) × págs. 9, 12 e 32 (Direito Administrativo e Constitucional).

**A contradição:**
- Administração, pág. 114: "**desconcentração** espalha atividades fisicamente; **descentralização** transfere poder de decisão". O quadro da pág. 111 diz "física, espacial".
- Direito, págs. 12 e 32: a desconcentração "cria órgãos na mesma pessoa" (repartição interna de competências) e a descentralização "usa outra pessoa jurídica".
- É o mesmo par de termos, definido de dois jeitos no mesmo caderno, e os dois aparecem em "Não confunda".
- As duas definições estão certas, cada uma no seu campo. O aluno, porém, tende a levar uma para a prova da outra.

**Correção:** acrescentar ao "Não confunda" de `administracao/organizacao-estrutura.md`:

> **Desconcentração na Administração × no Direito:** aqui é espalhar atividades fisicamente; em Direito Administrativo, é repartir competências entre órgãos da mesma pessoa jurídica (a descentralização passa a outra pessoa).

**Certeza:** alta.

### C4. Cerca de 16,5 páginas de branco no pé das páginas
**Onde:** o motor, em `design/revisao/`.

**O que acontece:**
- O PDF tem 134 páginas de conteúdo para 116,6 páginas lidas. A diferença é quase toda branco no pé da página.
- Causa principal: a grade de 2 colunas anda em linhas. Quando um par de cartões altos não cabe no fim da página, os dois descem inteiros.

**Piores casos** (fração da página em branco):

| Pág. | Branco | O que acontece |
|---|---|---|
| 7 | 44% | — |
| 24 | 33% | — |
| 43 | 47% | Cartões 5 e 6 de Direito Penal Militar descem juntos. |
| 44 | 40% | Cartões 7 e 8 descem juntos. |
| 98 | 40% | — |
| 119, 120, 121 | 45%, 37%, 39% | Agentes públicos (REUSO): a coluna direita acaba no meio da página. |
| 126 | 42% | Agravado por C1-b. |

Os fins de dia (págs. 23, 41, 79 e 138) são esperados.

**Correção, em ordem de preferência:**
1. Trocar a grade de 2 colunas por fluxo em colunas (`column-count: 2`), com cartão estreito podendo quebrar entre parágrafos, nunca no meio de uma linha. Assim as duas colunas se equilibram.
2. Senão, a montagem detecta o par que deixa mais de 30% em branco e marca o cartão mais longo do par como largo (`!wide`).
3. Nas págs. 43–44, basta trocar a ordem dos cartões 5 a 8 do tema `parte-geral-crime~f12e18`.

**Ganho estimado:** 4 a 6 páginas, o que deixa os dias mais perto das 17 páginas prometidas no roteiro.

**Certeza:** alta (medição por página e imagens).

### C5. Páginas 2 e 3: espaço desperdiçado e texto do roteiro inexato
**O que se vê:**
- A pág. 3 tem 48% em branco e a pág. 2, 34%.
- O roteiro diz que os dias "misturam matérias de naturezas diferentes (jurídicas, **exatas**, gestão e linguagens)". Mas os Dias 3, 4 e 5 são só jurídicos, e a única exata é Raciocínio Lógico.
- A coluna "PÁGINAS" (17) convive com "PÁGS. DO CADERNO" (5–23, isto é, 19 folhas). O aluno pode achar que errou a conta.

**Duas soluções:**
- **A (economiza 1 página):** pôr o roteiro na pág. 2, logo abaixo de "Da segunda semana em diante". O "Roteiro" vira um `h3`, a introdução fica com uma frase e a tabela tem 7 linhas, o que cabe nos cerca de 270 pt livres. O sumário passa para a pág. 3.
- **B (agrega valor sem mudar a contagem):** usar o branco da pág. 3 para dois quadros:
  - "Quanto vale cada matéria", com as questões por matéria do edital-base de 2023: Português 20, Direito Administrativo 15, Legislações PE 15, Direito Penal Militar 10, Direito Constitucional 10, Direito Processual Penal Militar 10, Administração 10, Direitos Humanos 5, Raciocínio Lógico 5. Os números estão em `EXAM_CONFIGS`. A soma, 100, confere.
  - Uma grade de controle de 7 dias × 8 semanas, para marcar a leitura feita.

**Nas duas soluções:**
- trocar a frase por "Os dias têm o mesmo tamanho e alternam as matérias para a leitura não cansar";
- renomear a coluna "PÁGINAS" para "LEITURA (PÁGS.)".

**Certeza:** alta.

---

## MENOR

| # | Pág. | Arquivo | Trecho | Proposta | Certeza |
|---|---|---|---|---|---|
| C6 | 41 | `lingua-portuguesa/nivelamento~572353.md` | "Crase é a preposição a + o artigo a(s)" | O Nivelamento inteiro repete o próprio Dia 2: a crase da pág. 33, a denotação da pág. 36 e a compreensão da pág. 38. Cortar o tema e dar a 0,4 pág. à Redação Oficial (C2), ou ao menos levá-lo para outro dia (decisão do dono). | alta |
| C7 | 107–117, 133–138 | 7 temas novos: os 4 de Administração e os 3 de Raciocínio Lógico (47 cartões) | "1 1. TAYLOR E FORD" | Numeração dupla, porque os títulos no `.md` são `### 1. ...`. Tirar o "N. " dos títulos e fazer o `validate_revisao.py` recusar título de cartão que comece com número. | alta |
| C8 | 4, 35–37 | `lingua-portuguesa/semantica-estilistica~efbd49.md` | "Significação, figuras e variação linguística" | O tema do CFOA não tem variação linguística: as seções não a incluem e o edital do CFOA não a pede. Renomear para "Significação das palavras e figuras de linguagem". | alta |
| C9 | 34, 37, 23 | concordância (REUSO), semântica, sintaxe (REUSO) | "Silepse é a concordância pelo sentido" | A silepse aparece duas vezes no mesmo dia (págs. 34 e 37), com os mesmos três exemplos; elipse e zeugma repetem a pág. 23. No cartão 10 da semântica, ficar com as figuras de som e escrever "silepse: ver cartão 6 de Concordância". | alta |
| C10 | 20 | `cbmpe-oficial/lingua-portuguesa/sintaxe.md` (REUSO), motor | "2 COMPLEMENTOS E ADJUNTOS" | Título de cartão órfão no pé da página, com o corpo na pág. 21. Usar `.ch{break-after:avoid}`; a pág. 37 (C1-a) tem o mesmo problema com o título de tema. | alta |
| C11 | 110, 116 | motor; `organizacao-estrutura.md` e `cultura-mudanca-decisao.md` | "→ CARTÃO QUADRO" | O ramo aponta para um quadro sem número. O motor deve escrever "→ quadro" quando o alvo não é número. | alta |
| C12 | 106 | `administracao/fundamentos-teorias.md` | "Integração → cartões 5, 6: eficiência × eficácia" | Eficiência × eficácia não está nos cartões 5 e 6, só no "Não confunda" (pág. 109). Pôr uma linha no cartão 5 (neoclássica): "eficiência é fazer certo, com menos recursos (meios); eficácia, atingir a meta (fins)". | alta |
| C13 | 107 | `administracao/fundamentos-teorias.md` | "Princípios: planejamento..., execução e exceção" | A lista clássica tem quatro princípios. Escrever: "Quatro princípios: planejamento, preparo, controle e execução; à parte, o princípio da exceção (o gestor cuida só dos desvios)". Isso confirma a dúvida registrada no HISTORICO §22. | média (literatura padrão) |
| C14 | 109 | `administracao/fundamentos-teorias.md` | "Clássica, Relações Humanas e Burocracia dizem como administrar" | Segue o acervo (`teorias-estruturalista-neoclassica-comportamental.md`, linha 178). Há manuais que põem a Burocracia entre as teorias descritivas e explicativas. **Verificar** na fonte antes de manter. | baixa |
| C15 | 19 | `cbmpe-oficial/lingua-portuguesa/morfologia.md` (REUSO) | "requerer: não deriva de querer; segue beber" | No presente, a forma é *eu requeiro*: o verbo é irregular e não segue beber. Escrever: "requerer: no pretérito segue beber (requereu, requeresse; errado: requis); no presente, eu requeiro". | alta |
| C16 | 2, 17 | motor ("Como usar"); morfologia (REUSO) | "o que a banca cobra"; "a banca às vezes as classifica" | O CFOA não tem banca definida. Usar "o que mais cai nas provas", "detalhe que as questões costumam trocar" e "algumas questões as classificam". A decisão sobre "a banca" está pendente com o dono desde o CFO BM; no CFOA o argumento pesa mais. | alta |
| C17 | 138 | `raciocinio-logico/contagem-probabilidade.md` | "P(E dado H) = P(E ∩ H) ÷ P(H)" | As questões e o PDF do CFO BM (pág. 23) usam P(A\|B). Apresentar a notação: "P(E \| H), lê-se 'E dado H'". | alta |
| C18 | 133 | `raciocinio-logico/logica-proposicional.md` | "∧ e ∨ (mesmo nível: ... leia na ordem)" | A convenção mais usada em provas é ~, ∧, ∨, →, ⟷ (∧ antes de ∨). Escrever: "a ordem mais usada é ~, ∧, ∨, →, ⟷; as questões costumam pôr parênteses". **Verificar** na seção do acervo. | média |
| C19 | 135 | `raciocinio-logico/argumentacao.md` | "1. Ache o formato fácil ... 2) Passe para símbolos" | A numeração mistura "1." e "2)", como no achado já corrigido no CFO BM. Usar lista numerada. | alta |
| C20 | 56–59, 70–72, 74–79, 92–97 | motor + front matter | "PROVAS NO PROCESSO PENAL MILITAR E INSTRUÇÃO DA DESER…" | Cabeçalho corrido cortado no meio da palavra em 19 páginas. Criar um campo `curto:` no front matter. Sugestões: "Declaração Universal, CEDAW e CDPD"; "Direitos humanos na CF e PNDH"; "Lei processual, polícia judiciária e IPM"; "Busca, apreensão, prisões e liberdade"; "Provas e instrução da deserção"; "Sindicância e investigação preliminar". | alta |
| C21 | 67 × 129 | `legislacoes-pe/estatuto-carreira.md` × `direito-administrativo/processo-administrativo.md` | "oficial presumivelmente incapaz de permanecer na ativa" × "da ativa, da reserva ou reformado" | Os dois temas descrevem o alcance do Conselho de Justificação de modos diferentes. A pág. 129 fala ainda em "general do último posto", termo do texto federal (Lei 5.836/1972) que não existe no CBMPE. **Verificar** no texto estadual e alinhar. | baixa |

---

## Coerência com o PDF do CFO BM

**O que confere:**
- **Temas reaproveitados:** são idênticos, como esperado.
- **Penas do CPM:** as dos arts. 149, 187, 195, 298 e 303, o sursis e o livramento conferem palavra por palavra nos dois PDFs.
- **Comportamento das praças (Lei 11.817/2000, art. 46):** as tabelas batem (Excepcional 6 anos, Ótimo 4 anos...).
- **Acumulação do militar estadual:** pág. 102 do CFOA, já com a correção D1 de 14/12.
- **Contagem:** as fórmulas da combinação completa e do bloco (n − j + 1)!·j! batem.

**O que diverge** é só estilo e notação:
- multiplicação com "×" e "÷" no CFOA, com "·" e "/" no CFO BM;
- probabilidade condicional (C17).

**Falha do motor:** o apagamento de conteúdo (C1) também atinge o CFO BM.

---

## Notas (0 a 10)

| Conteúdo | Didática | Layout |
|---|---|---|
| 8 | 7,5 | 5 |

- **Conteúdo:** nas minhas páginas não achei erro que derrube questão no texto escrito. Raciocínio Lógico está 100% certo, e Administração e Português são precisos. A nota cai pelo conteúdo que some (C1) e pela lacuna da Redação Oficial (C2).
- **Layout:** pesam o C1, os cerca de 16 páginas de branco, a numeração dupla em duas disciplinas e os cabeçalhos cortados.

## As 3 melhorias que eu faria primeiro

1. **C1:** achar e corrigir o apagamento na virada de página, pôr na montagem a conferência HTML × PDF que falha a montagem, e remontar os dois PDFs (CFOA e CFO BM). É o único defeito que tira do aluno conteúdo que ele acha que tem.
2. **Motor de layout:**
   - colunas em fluxo, ou cartão largo automático no par que deixa branco (C4);
   - roteiro na pág. 2, ou o quadro "quanto vale cada matéria" na pág. 3 (C5);
   - título de cartão sem número (C7);
   - título curto no cabeçalho (C20);
   - "→ quadro" no mapa (C11).

   Tudo isso sem reescrever temas, com ganho de 4 a 7 páginas.
3. **Português do CFOA alinhado ao edital:**
   - cartão de pronomes de tratamento e padrão ofício na Redação Oficial, com o espaço tirado do Nivelamento redundante (C2 e C6, com OK do dono);
   - título da semântica sem "variação linguística" (C8);
   - a ponte "desconcentração" entre Administração e Direito (C3).
