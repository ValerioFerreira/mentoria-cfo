# Revisor C · rodada 1 · `material-pdf/revisao/cfo-bm.pdf` (276 págs.)

**Escopo lido por inteiro:** págs. 185 a 276. São Estatística (final), Direito Penal Militar, Física parte 2, Matemática parte 2, Língua Portuguesa parte 2, Química parte 2, Direito Administrativo parte 3, Informática parte 2 e Legislações PE (final).

**Lente de layout (as 276 págs.):**
- Todas as páginas renderizadas a 40 dpi, em folhas de contato.
- Medição automática do espaço em branco no pé de cada página.
- Localização das faixas de abertura de disciplina.
- Inventário dos caracteres fora do latim, com a fonte usada em cada glifo.
- Zoom de 90 a 400 dpi onde havia suspeita.

**Lente de exatas:** refiz as contas e as fórmulas de todas as páginas de exatas do PDF.

| Disciplina | Páginas | Resultado |
|---|---|---|
| Estatística | 15–23, 177–185 | todos os exemplos conferem |
| Química | 33–42, 230–239 | todos os exemplos conferem |
| Matemática | 56–61, 212–220 | todos os exemplos conferem |
| Física | 70–79, 193–203 | todos os exemplos conferem |

**Leis citadas em DPM e Direito Administrativo, conferidas com `leis.py`:**
- CPM, arts. 48 p.ú., 80, 84, 125, 131, 132, 305, 308 e 309, na redação da Lei 14.688/2023.
- CF, art. 37, XVI, b, na redação da EC 138/2025.

Tudo confere com o texto vigente.

---

## CRÍTICO

Nenhum achado.
- Não encontrei erro de conteúdo que leve o aluno a errar questão, nem nas minhas páginas nem nas contas de exatas do PDF inteiro.
- Conferi mais de 400 resultados numéricos.

---

## IMPORTANTE

### I-1. Faixa de abertura de disciplina órfã no pé da página
- **Páginas e disciplinas:**

  | Página | Disciplina |
  |---|---|
  | 32 | Química |
  | 61 | Legislações PE |
  | 176 | Estatística |
  | 192 | Física |
  | 211 | Matemática |
  | 220 | Língua Portuguesa |
  | 263 | Legislações PE |

- **Trecho:** "DIA 5 · PARTE 1 DE 2 / ESTATÍSTICA". A faixa fica sozinha no rodapé e o conteúdo só começa na página seguinte.
- **Problema:** a faixa anuncia a disciplina, mas o mapa e os cartões estão na outra página. Em sete pontos de transição o aluno vira a página e perde o "rótulo" do bloco. Na p. 204, ao contrário, a faixa abre a página como deveria.
- **Correção:**
  - No motor de montagem (`build_revisao.py` ou o CSS do template), aplicar `break-before: page` na faixa de abertura, ou `break-after: avoid` e manter junto do título do primeiro tema.
  - Não é questão de `.md`.
- **Certeza:** alta. Conferido pela posição da faixa, que não tem nenhum bloco abaixo dela, e visualmente.

### I-2. Páginas quase vazias por transbordo do "Não confunda"
- **Páginas:** 203 e 239.
- **Trechos:**
  - p. 203: "Amperímetro × voltímetro" e "Valor eficaz × pico", 2 itens e cerca de 93% da página em branco.
  - p. 239: "Ferro-gusa × aço", "Coagulação × floculação" e "Termoplástico × termofixo", 3 itens e cerca de 93% em branco.
- **Correção:**
  - Cortar ou fundir 2 a 3 linhas nos temas `fisica/topicos-complementares` e `quimica/quimica-aplicada`, para o quadro caber na página anterior.
  - Outra saída: permitir que o motor comprima um pouco o espaçamento quando sobram menos de 4 linhas.
  - Cada página dessas custa uma página inteira do orçamento de leitura.
- **Certeza:** alta.

### I-3. Muito espaço em branco por cartões que não se dividem
- **Páginas com 40% ou mais em branco:**

  | Página | Em branco |
  |---|---|
  | 8 | 43% |
  | 42 | 57% |
  | 49 | 40% |
  | 74 | 43% |
  | 79 | 74% |
  | 83 | 43% |
  | 165 | 64% |
  | 186 | 49% |
  | 187 | 47% |
  | 245 | 45% |
  | 271 | 53% |

- **Páginas com 35% a 39% em branco:** 246, 247, 266 e 276.
- **Trecho:** não se aplica, é layout. Exemplo nas minhas páginas: as págs. 186 e 187, de DPM, terminam a meia página porque o cartão seguinte, longo, não cabe e salta inteiro.
- **Problema:** somando tudo, são cerca de 26 páginas-equivalentes de branco no PDF. É fração relevante de um material que precisa caber em 7 dias de leitura (224 páginas lidas).
- **Correção:**
  - Deixar cartões longos (mais de 1/3 de página) quebrarem entre páginas, com o título do cartão sempre junto de pelo menos 3 linhas.
  - Ou reordenar os cartões dentro do tema para preencher as colunas.
- **Ganho estimado:** 8 a 10 páginas.
- **Certeza:** alta na medição; média no ganho estimado.

### I-4. Barra e circunflexo de estatística (x̄, p̂, β̂) saem deslocados
- **Páginas:** 14–19 e 181–184, cerca de 50 ocorrências. Também 75 e 155, com efeito menor.
- **Trechos e como aparecem:**

  | Página | Texto-fonte | Como sai impresso |
  |---|---|---|
  | 15 | "(x̄, s)" | "(x¯ s)", com a barra sobre a vírgula |
  | 184 | "Σ nᵢ·(x̄ᵢ − x̿)²" | "(xᵢ¯ − x̿)", com a barra depois do índice |
  | 181 | "z = (p̂ − p₀)" | "(p^− p₀)" |
  | 183 | "β̂ = (X'X)⁻¹X'y" | "β^ =" |
  | 183 | "Cov(β̂)" | o circunflexo cai sobre o parêntese |

- **Causa provável:** os acentos combinantes U+0304 e U+0302 são desenhados por uma fonte de reserva Type3 sem posicionamento de marca. Já os caracteres pré-compostos, como Ȳ, e o x̿ (U+033F) saem corretos.
- **Problema:** a notação de média amostral e de estimador é justamente o que a questão de estatística cobra. Com a barra solta, x̄ parece "x" seguido de sinal, e p̂ parece "p^".
- **Correção:**
  - No motor, forçar para essas sequências uma fonte com suporte a marcas combinantes, por exemplo NotoSansMath, que o PDF já embute para ⊢ e ≡.
  - Alternativa no `.md`: escrever "x-barra" na primeira ocorrência e trocar os combinantes por pré-compostos onde existirem.
- **Certeza:** alta. Verificado a 400 dpi nas págs. 15, 181, 183 e 184.

---

## MENOR

### M-1. Cabeçalho corrido mostra só o tema que estava no topo da página
- **Páginas:** 61, 74, 77, 197, 201, 214, 215, 217, 218, 219, 223, 228, 229, 232, 233, 236, 237, 250, 251, 252, 256, 258 e 261.
- **Trechos:**
  - p. 197: o cabeçalho diz "OSCILAÇÕES E ONDAS", mas a maior parte da página é Óptica geométrica.
  - p. 61: o cabeçalho diz "MATEMÁTICA FINANCEIRA", mas a página é quase toda Unidades de medida.
  - p. 74: o cabeçalho diz "CINEMÁTICA", mas a página abre o mapa de Dinâmica.
- **Correção:** quando um tema começa no meio da página, mostrar "Tema A / Tema B" ou o tema que ocupa a maior parte da página.
- **Certeza:** média. Pode ser decisão de projeto, mas atrapalha quem folheia buscando um assunto.

### M-2. "pico a pico = T" é ambíguo
- **Página:** 196 (MHS, tabela de elongação).
- **Trecho:** "entre −A e +A; pico a pico = T".
- **Problema:** em física e eletricidade, "pico a pico" designa a amplitude total 2A, não o período. Isso pode confundir com "valor de pico a pico" de tensão, da p. 202.
- **Correção:** "intervalo entre dois picos sucessivos = T".
- **Certeza:** média.

### M-3. Régua dos prazos fora de ordem
- **Página:** 270, quadro "MONTE A RÉGUA DOS NÚMEROS".
- **Trecho:** "10 anos (estabilidade da praça, …), 120 dias (demais recursos)".
- **Problema:** a régua deve ir do menor para o maior, mas "120 dias" aparece depois de "10 anos".
- **Correção:** colocar "120 dias (demais recursos)" entre "30 dias" e "6 meses".
- **Certeza:** alta.

### M-4. "Produto pela soma" vale só para dois elementos
- **Página:** 201, "Não confunda".
- **Trecho:** "em paralelo usam produto pela soma; capacitores … em série usam produto pela soma".
- **Correção:** "em paralelo, 1/Req = Σ 1/R (produto pela soma só para dois)", e o mesmo para capacitores em série.
- **Certeza:** alta. O impacto é baixo, porque o cartão 6 da mesma página traz a fórmula geral.

### M-5. Primeira lei da termodinâmica com convenções de sinal diferentes entre Física e Química
- **Páginas:** 194 e 230.
- **Trechos:**
  - Física (p. 194): "ΔU = Q − W", com W sendo o trabalho realizado pelo gás.
  - Química (p. 230): "ΔU = q + w", com w sendo o trabalho realizado sobre o sistema.
- **Problema:** as duas estão certas e cada uma explica a sua convenção. Mas o aluno lê ambas na mesma semana e pode trocar o sinal.
- **Correção:** acrescentar no "Não confunda" de Química uma linha "ΔU = q + w (trabalho sobre o sistema) × ΔU = Q − W da Física (trabalho do gás): mesmo conteúdo, sinal de W trocado".
- **Certeza:** alta.

### M-6. Parêntese sugere que independência equivale a Cov = 0
- **Página:** 177, cartão 2.
- **Trecho:** "E(XY) = E(X)·E(Y) se forem independentes (exatamente quando Cov = 0)".
- **Problema:** a frase está correta, porque E(XY) = E(X)E(Y) ocorre exatamente quando Cov = 0. Mas, lida depressa, parece dizer "independentes ⇔ Cov = 0", o que contradiz o "Não confunda" da p. 180: "Cov = 0 não garante independência".
- **Correção:** "E(XY) = E(X)·E(Y) quando Cov = 0 (o que ocorre, em particular, se forem independentes)".
- **Certeza:** média.

### M-7. Tabelas quebradas entre páginas, com repetição do cabeçalho inconsistente
- **Repetem o cabeçalho:** págs. 268 ("LICENÇA / REGRA") e 270 ("ORDEM / BENEFICIÁRIOS").
- **Não repetem:**

  | Página | Linhas que abrem a página |
  |---|---|
  | 178 | "ρ = Cov(X, Y)/(σX·σY)" e "CV = σ/μ" |
  | 206 | "Rigor excessivo (art. 174)…" |
  | 259 | "move / ren / del…" |
  | 275 | "Finanças (DF) e Diretoria…" |

  Nessas páginas as linhas continuam sem a linha de títulos, e o leitor não sabe qual coluna é qual.
- **Correção:** repetir o `thead` em toda tabela quebrada. No Paged.js, garantir `display: table-header-group` também nas tabelas sem cabeçalho visível, que hoje não repetem.
- **Certeza:** alta no fato; baixa no impacto. Na maioria dos casos a coluna é deduzível.

### M-8. Redundância na lista de crimes sem sursis
- **Página:** 191.
- **Trecho:** "desrespeito a superior, insubordinação, deserção e nos arts. 160 (desrespeito a superior)".
- **Problema:** "desrespeito a superior" aparece duas vezes na mesma lista.
- **Correção:** manter só a remissão "art. 160 (desrespeito a superior)", ou tirar o primeiro.
- **Certeza:** alta. Prioridade baixa.

---

## Contagem

| Severidade | Achados |
|---|---|
| CRÍTICO | 0 |
| IMPORTANTE | 4 (I-1 a I-4) |
| MENOR | 8 (M-1 a M-8) |

---

## Impressão geral (até 10 linhas)

**Conteúdo: 9/10.**
- Não achei nenhum erro de conta nas quatro disciplinas de exatas, depois de refazer todos os exemplos.
- As penas, os prazos e as redações do CPM, do Estatuto PE e da CF estão atualizados até 2023–2025.
- Os pontos fracos são só de redação: M-2, M-4 e M-6.

**Didática: 8/10.**
- Mapas com remissão a cartões, "Não confunda" certeiros e quadros "comece por…" são excelentes para revisão.
- Há cartões muito densos, sobretudo em Estatística (págs. 177–184) e na tabela de crimes do DPM, que estão no limite do legível em uma revisão semanal.
- Falta ligar convenções comuns a duas disciplinas (M-5).

**Layout: 6,5/10.**
- A identidade visual é limpa, o contraste é bom e os sub e sobrescritos estão nítidos.
- Pesam contra:
  - sete faixas de abertura órfãs (I-1);
  - duas páginas quase vazias (I-2);
  - cerca de 26 páginas-equivalentes de branco (I-3);
  - os acentos de estatística deslocados (I-4).

Os quatro problemas são corrigíveis no motor, sem reescrever conteúdo, e o ganho de 8 a 10 páginas folgaria o orçamento de leitura.
