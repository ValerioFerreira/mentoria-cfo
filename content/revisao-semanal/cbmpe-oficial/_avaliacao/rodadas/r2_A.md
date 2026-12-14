# Revisor A · rodada 2 · vereditos sobre B e C e revisão dos meus achados

Fontes das conferências: texto extraído do PDF (`A_text.txt`), recortes a 300 dpi (`imgA/c15.png`, `imgA/c181.png`), `pipeline/leis.py art cf 42 142`, `content/edital/direito-administrativo.json`, `content/subjects.json`, `content/revisao-semanal/cbmpe-oficial/_ajustes.json` e a contagem de `### ... !cai` nos `.md`. Nada foi alterado no projeto.

---

## 1. Achados do Revisor B

### B1 (CRÍTICO, p. 131, acumulação do militar): CONCORDO
- **No PDF (p. 131, cartão 4):** "Posse em cargo civil permanente leva à reserva, salvo acumulação na saúde." e, no fim do cartão, "Essas regras valem também para os militares dos Estados (PM e bombeiros), pelo art. 42 da CF."
- **Na CF (cache):**
  - art. 142, § 3º, II (EC 77/2014): reserva "ressalvada a hipótese prevista no art. 37, inciso XVI, alínea c" (só saúde);
  - art. 142, § 3º, VIII: aplica-se ao militar o art. 37, XVI, c, "na forma da lei e com prevalência da atividade militar";
  - art. 42, § 3º (EC 101/2019): "Aplica-se aos militares dos Estados [...] o disposto no art. 37, inciso XVI, com prevalência da atividade militar". É o inciso inteiro (a, b e c).
- **Conclusão:** a frase da saúde está certa para as Forças Armadas, mas a extensão genérica aos estaduais erra a acumulação, justamente o ponto que um candidato a oficial do CBMPE é cobrado (professor + militar estadual). A severidade CRÍTICO se mantém.
- **Correção:** a de B serve. Sugiro citar também o VIII: "Posse em cargo civil permanente leva à reserva, salvo a acumulação da saúde (art. 142, § 3º, II e VIII). Já o militar estadual acumula em todas as hipóteses do art. 37, XVI, com prevalência da atividade militar (art. 42, § 3º)." Trocar a última frase por "As demais regras valem também para os militares dos Estados (art. 42, § 1º)."
- Arquivo: `content/revisao-semanal/cbmpe-oficial/direito-constitucional/<tema de defesa do Estado>.md`.

### B2 (IMPORTANTE, p. 156, "pós-, pré-, pró- sempre hífen"): CONCORDO
- O quadro diz literalmente "ex-, vice-, sem-, além-, recém-, pós-, pré-, pró- | sempre hífen". Pelo Acordo, só as formas tônicas levam hífen; as átonas se aglutinam (prever, preestabelecer, pospor, promover). Hífen é assunto recorrente em prova. Severidade e correção de B mantidas.

### B3 (IMPORTANTE, p. 177) + C M-6 (MENOR): UNIFICO como um achado só, AJUSTO para MENOR
- No PDF: "(exatamente quando Cov = 0)". Os dois revisores reconhecem que a frase está **matematicamente correta**. O problema é só de leitura apressada, e o próprio tema desfaz a dúvida no "Não confunda" da p. 180.
- **Severidade:** MENOR, porque não ensina nada errado.
- **Correção única:** a de C, "E(XY) = E(X)·E(Y) quando Cov = 0 (o que ocorre, em particular, se forem independentes; a recíproca é falsa)".

### B4 (IMPORTANTE, pp. 2–3, 32 págs./dia × 36–37 físicas): CONCORDO
- No PDF (p. 2): "Cerca de 32 páginas por dia, perto de 1 h 46 min na primeira leitura". O roteiro conta páginas de leitura fracionárias, e o aluno vira mais folhas por causa dos brancos.
- A causa está em boa parte no achado C I-3 (cerca de 26 páginas-equivalentes de branco). Corrigir I-3 reduz a diferença; mostrar o intervalo físico de cada dia ("Dia 1: págs. 6 a 42") a resolve de vez.
- Severidade IMPORTANTE mantida: afeta o uso diário do caderno.

### B5 (IMPORTANTE, "CAI MUITO" em 50% dos cartões): CONCORDO
- Conferi a contagem nos `.md`: **418 de 839** cartões (sem os "Não confunda") têm `!cai`. O número de B está certo.
- Com metade marcada, o selo perde o papel de filtro que a p. 2 promete. Severidade IMPORTANTE (certeza alta no fato; o teto de cerca de 1/3 é sugestão razoável).

### B6 (IMPORTANTE, p. 251, títulos de Processo e Licitações): CONCORDO no fato, AJUSTO a correção
- **O que o edital pede (`content/edital/direito-administrativo.json`):**
  - item 10: "Processo administrativo (Lei Estadual nº 11.781/2000 e Lei Federal nº 9.784/1999)";
  - item 11.1: "Licitações públicas (Lei nº 14.133/2021)" (modalidades, critérios, contratação direta, fases);
  - item 11.2: "Contratos administrativos (Lei nº 14.133/2021)".
  - `content/subjects.json` só traz a disciplina (7 questões), sem os itens.
- **O que o PDF entrega:**
  - Lei 9.784/1999: aparece de forma espalhada em Atos e Poderes (arts. 2º, 12, 13, 15, 29, 48 a 50, 54 e 55). O item 10 está coberto de forma razoável, embora o tema com esse título trate só da lei de PE.
  - **Licitações não têm nenhum cartão.** Não há modalidades, critérios de julgamento nem dispensa ou inexigibilidade como tema; só uma menção de passagem na p. 250 e a "carona 50%" na p. 251.
- **Por que está assim:** `_ajustes.json` registra que os dois temas são de "incidência zero" (0,1 pág. cada). É, portanto, decisão consciente de orçamento, não descuido.
- **Correção:**
  1. Renomear agora, como B propõe: "Processo administrativo em Pernambuco (Lei 11.781/2000)" e "Contratos administrativos (Lei 14.133/2021)".
  2. Registrar em `HISTORICO.md` §21 a pergunta ao dono: o item 11.1 do edital fica sem nenhum conteúdo; aceita? O `CLAUDE.md` diz que licitações estão "fora do edital (`skip`)" para as questões, mas o edital estruturado as lista como itens 10 e 11.1. Essa contradição precisa ser resolvida pelo dono.
- **Ponto novo no mesmo tema (verificar):** a p. 251 diz "Os prazos contam-se em dias úteis e ficam suspensos de 20 de dezembro a 20 de janeiro, salvo nas licitações."
  - A Lei 9.784/1999 conta prazos de modo **contínuo** (art. 66, § 2º, conferido no cache), e a suspensão de 20/12 a 20/01 é regra do CPC (art. 220).
  - A Lei 11.781/2000 não está no cache, e a seção do acervo (`processo-administrativo-estadual-lei-11-781.md`) não traz nem a contagem em dias úteis dos prazos nem a suspensão. Ela só diz que os atos se praticam em dias úteis (art. 23).
  - Se a lei de PE não tiver essa regra, o cartão ensina o contrário do que a banca cobra na "mistura entre a lei estadual e a federal" (o próprio acervo, linha 216, aponta essa pegadinha). Nesse caso a severidade seria **CRÍTICO**.
  - **Certeza:** baixa. Verificar no texto oficial da Lei 11.781/2000 e nas alterações posteriores.

### B7 (IMPORTANTE, densidade de Estatística): CONCORDO, UNIFICO com o meu A3
- Um único achado transversal: **densidade dos cartões acima do tempo prometido.**
  - A3: Direito Administrativo, pp. 8–11 (cartão 12 com mais de 200 palavras).
  - B7: Estatística, pp. 177–184 (Weibull, Erlang, Cantelli, Cp de Mallows, matriz chapéu); Química, p. 35.
  - C também aponta isso na impressão geral.
- Severidade IMPORTANTE, certeza média: cortar ou rebaixar depende da nota de incidência em `content/importance`.

### MENORES de B
- **B8** (mal- antes de l): CONCORDO. O quadro diz "mal: antes de vogal ou h"; mal-limpo e mal-lavado levam hífen.
- **B9** (ênclise ao infinitivo na locução): CONCORDO, MENOR.
- **B10** ("del" antes de ano): CONCORDO. A recomendação é preferência, não proibição. MENOR, certeza média.
- **B11** (minúscula, p. 146): CONCORDO.
- **B12** (espaço faltando, p. 183): não conferi; fica com a certeza de B.
- **B13** (repetições em DA, Dia 5) e **B14** (repetições em Biologia): CONCORDO. A remissão interna ("ver cartão 3 de Poderes") não é remissão a outro material e é aceitável.
- **B15** (órfãs, "Não confunda" partido): CONCORDO. É da mesma família de C I-1/I-2.
- **B16** (cabeçalho truncado ou com o tema anterior): UNIFICO com o meu A7 e com C M-1 (ver seção 3).
- **B17** (mapa no pé da página): CONCORDO como sugestão de layout. Entra no mesmo ajuste do motor que C I-1.
- **B18** (coluna "PRESSÃO ARTERIAL" com pulso): CONCORDO.
- **B19** ("a banca" genérico): AJUSTO para "verificar com o dono". O briefing proíbe **citar** a banca; o genérico não identifica nenhuma. Trocar por "as provas" custa pouco e elimina a dúvida, mas não é erro.
- **B20** (roteiro sem a página de cada língua): CONCORDO. É útil e barato.
- **B21** (Nivelamento no fim de LP): DISCORDO de tratá-lo como achado. É escolha editorial; sem evidência de prejuízo, fica como sugestão.

---

## 2. Achados do Revisor C

### I-1 (IMPORTANTE, faixa de abertura órfã no pé da página): CONCORDO
- Conferi no texto: as pp. 32, 61 e 176 terminam com "DIA n · PARTE x DE 2 / <DISCIPLINA>" sem nenhum conteúdo abaixo.
- As pp. 32 e 61 estão na minha parte e eu não as apontei na rodada 1. Falha minha; o achado é sólido.
- A correção é no motor (`break-before: page` ou manter com o primeiro tema), não no `.md`.

### I-2 (IMPORTANTE, pp. 203 e 239 quase vazias): CONCORDO
- As duas páginas têm só 2 ou 3 linhas de "Não confunda".
- Severidade: aceito IMPORTANTE pelo custo no orçamento de leitura, embora não afete o conteúdo. Para mim, seria limite entre IMPORTANTE e MENOR.

### I-3 (IMPORTANTE, cerca de 26 páginas-equivalentes de branco): CONCORDO
- Bate com as minhas observações (pp. 8, 42, 49, 74, 79, 83) e explica parte de B4.
- O ganho de 8 a 10 páginas é estimativa; certeza média, como C diz.

### I-4 (IMPORTANTE, x̄ e p̂ deslocados): CONCORDO
- Conferi a 300 dpi:
  - p. 15: "(x̄, s)" sai com a barra sobre a vírgula, lido como "(x,̄ s)";
  - p. 181: "(p̂ − p₀)" sai como "(p^− p₀)".
- É a notação central de inferência e eu não a vi na rodada 1 (as pp. 14–19 são minhas). Achado sólido.

### MENORES de C
- **M-1** (cabeçalho corrido): UNIFICO com A7 e B16 (ver seção 3).
- **M-2** ("pico a pico = T", p. 196): CONCORDO. Conferi a linha "entre −A e +A; pico a pico = T". "Pico a pico" é termo consagrado para 2A, e a p. 202 o usa nesse sentido.
- **M-3** (régua fora de ordem, p. 270): CONCORDO. "120 dias (demais recursos)" vem depois de "10 anos".
- **M-4** (produto pela soma só para dois): CONCORDO.
- **M-5** (sinal de W entre Física e Química): CONCORDO. É uma boa ponte didática.
- **M-6**: unificado com B3 (seção 1).
- **M-7** (cabeçalho de tabela que não se repete): UNIFICO com o meu A5 (pp. 47, 65, 81) num único achado de motor. Lista completa de páginas: 47, 65, 81, 178, 206, 259 e 275.
- **M-8** ("desrespeito a superior" duplicado, p. 191): CONCORDO. Conferi "serviço, desrespeito a superior, insubordinação,".

---

## 3. Sobreposições unificadas

| Achado unificado | Origem | Severidade | Correção |
|---|---|---|---|
| Ambiguidade "Cov = 0" (p. 177) | B3 + C M-6 | MENOR | redação de C, com "a recíproca é falsa" |
| Cabeçalho corrido com o tema ou a disciplina anterior, ou truncado | A7 + B16 + C M-1 | MENOR (vira IMPORTANTE só se o dono quiser o caderno "folheável") | no motor: mostrar a disciplina ou o tema que ocupa a maior parte da página (ou "A / B"); título curto do mapa quando o título longo trunca. Páginas: as minhas (14, 23, 25, 32, 34, 36, 45, 56, 61, 69, 74, 90) + B (89, 98, 105, 139–142, 173) + C (197–261) |
| Densidade acima do tempo prometido | A3 + B7 (+ impressão de C) | IMPORTANTE, certeza média | cortar ou rebaixar o que tem incidência baixa; quebrar parágrafos-bloco em quadros |
| Tabela quebrada sem cabeçalho repetido | A5 + C M-7 | MENOR | `thead` repetido no motor |
| Faixas órfãs, mapa no pé da página, órfãs de "Não confunda" | C I-1 + B17 + B15 | IMPORTANTE (I-1), MENOR (demais) | regras de quebra no motor ou em `_ajustes.json` |

---

## 4. Revisão dos meus achados (rodada 1)

| Achado | Decisão | Motivo |
|---|---|---|
| **A1** EC 141/2026, repouso de 2 dias e 42 h na transição (pp. 49, 53) | **MANTENHO IMPORTANTE** | O cache mostra "Vide EC 141 (Vigência)" no art. 7º, XV e o novo § 2º; o acervo já tem a regra. Omissão de norma em vigor na data da prova. |
| **A2** título "Código de Ética" sem conteúdo (pp. 4, 62–69) | **REBAIXO para MENOR** | É o mesmo tipo de B6 (título promete o que não há), e o edital estruturado (`legislacoes-pe.json`) não lista o Decreto 22.114. Corrigir o título basta. |
| **A3** densidade em DA | **MANTENHO IMPORTANTE**, unificado com B7 | ver seção 3 |
| **A4** STF "de 35 a 70 anos" (p. 88) | MANTENHO MENOR | o art. 101 diz "mais de 35 e menos de 70" |
| **A5** tabela sem cabeçalho repetido | MANTENHO MENOR, unificado com C M-7 | ver seção 3 |
| **A6** faixa sobre "Espanhola." (p. 90) | MANTENHO MENOR | confirmado em zoom |
| **A7** cabeçalho corrido | MANTENHO MENOR, unificado com B16 e C M-1 | ver seção 3 |
| **A8** frase truncada "Unhas: ..." (p. 31) | MANTENHO MENOR | |
| **A9** numeração "1." e "2)" (p. 27) | MANTENHO MENOR | |
| **A10** "barreira 3% ou 15 deputados" (p. 49) | MANTENHO MENOR | só vale a partir de 2030; em 2026, 2,5% ou 13 |
| **A11** HC sem o art. 142, § 2º (p. 52) | **REBAIXO para "sugestão"** | o cartão 4 da p. 131 já traz a regra, e uma remissão interna resolve |

**Omissões minhas que os outros pegaram na minha parte:** C I-1 (pp. 32 e 61) e C I-4 (pp. 14–19). Aceito as duas.

---

## 5. Contagem consolidada sob a minha ótica

| Severidade | Achados |
|---|---|
| CRÍTICO | 1 confirmado (B1) + 1 a verificar (prazos em dias úteis e suspensão de 20/12 a 20/01 na Lei 11.781, p. 251) |
| IMPORTANTE | A1, B2, B4, B5, B6 (renomear + decisão do dono sobre o item 11.1), densidade (A3 + B7), C I-1, I-2, I-3, I-4 |
| MENOR | os demais, com as unificações da seção 3 |

**Notas revistas:** Conteúdo 8,5 (B1 pesa); Didática 7; Layout 7 (I-1, I-3 e I-4 pesam mais do que eu vi na rodada 1).
