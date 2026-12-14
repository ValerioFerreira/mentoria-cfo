# Revisor B · rodada 2 (discussão)

Conferi cada achado no PDF (dump de texto, recortes a 150–300 dpi), na fonte `.md`, no cache de leis (`leis.py`), nos editais (`content/edital/*.json`), no catálogo e no briefing `pipeline/briefs/revisao-semanal.md`.

---

## 1. Achados do Revisor A

### A1. Repouso semanal de 2 dias (EC 141/2026): CONCORDO, rebaixo para MENOR e corrijo a redação

**O que o cache confirma:**
- Art. 7º, XIII: 8 h por dia e 40 h por semana, "Redação dada pela EC 141/2026".
- Art. 7º, XV: continua "repouso semanal remunerado, preferencialmente aos domingos", com a nota "(Vide EC 141/2026) (Vigência)". O texto novo do inciso não está no cache.
- Art. 7º, § 2º (novo): convenção ou acordo coletivo pode adotar regime compensatório que assegure, na média, **2 dias de repouso semanal no mês**, com pelo menos 1 dia dentro de cada semana de trabalho.
- Art. 7º, § 3º (novo): lei pode prever regimes diferenciados.
- O acervo (`direitos-trabalhadores-trinta-quatro-incisos-art.md`, l. 112–116) afirma 2 dias a partir de 16/12/2026. Ele dá a transição da jornada como 44 h até 15/12/2026, 42 h a partir de 16/12/2026 e 40 h a partir de 16/12/2027.

**Por que concordo com o fato:** o § 2º novo só faz sentido se o XV passou a prever 2 dias. A omissão existe, e "repouso semanal" não aparece em nenhuma página do PDF.

**Por que rebaixo:**
- O dono deixou o ponto fora de propósito: `HISTORICO.md` §21 diz "descanso semanal de dois dias (EC 141/2026), fora do texto porque não foi confirmado".
- O texto exato do XV novo não está no cache. Pôr "2 dias desde 16/12/2026" sem ver o dispositivo contraria a regra "sem certeza, não invente".
- O XV não é cobrado de militares. O art. 142, § 3º, VIII estende aos militares só alguns incisos do art. 7º (VIII, XII, XVII, XVIII, XIX e XXV), e o XV não está entre eles.

**Correção proposta (sem afirmar o que não está confirmado):**
- Na linha "Jornada", acrescentar: "repouso semanal remunerado (XV) e, com a EC 141/2026, compensação coletiva que garanta na média 2 dias de repouso por semana no mês (§ 2º)".
- Isso é o que o cache sustenta. A redação nova do XV fica para quando o texto da emenda for conferido.

**Mapa da p. 49:** concordo com o ajuste secundário. A ficha já traz a transição ("42 horas desde 16/12/2026 e 40 a partir de 16/12/2027"), e na data da prova valem 42 h. O mapa diz só "40 por semana", o que é armadilha para uma questão literal sobre o momento da prova. Esse ajuste fica como MENOR.

### A2. Título promete o Código de Ética: CONCORDO, IMPORTANTE, e a correção é renomear

**O que o edital mostra:**
- `content/edital/legislacoes-pe.json` (edital do CFO BM) lista a Lei 11.817/2000, o Decreto 50.014/2020, o Estatuto (Lei 6.783), a Lei 15.187/2013 e a Lei 14.751/2023. Não lista o Decreto 22.114/2000.
- A palavra "ética" só aparece no item do Estatuto, arts. 26 a 48, e esse conteúdo já está no tema `estatuto-carreira`.
- `content/subjects.json` não menciona o Código de Ética.
- O Decreto 22.114 existe no `catalog.json`, mas como complemento "Item 3 do edital CFOA".

**Conclusão:** o título "Código Disciplinar e Código de Ética" foi herdado do nome do grande tema do acervo (`codigo-disciplinar-etica~cdcfcb`), que é compartilhado com o CFOA. No PDF do CFO BM o tema não tem nada de ética, e o título promete um conteúdo que não está lá.

**Correção:** no front matter do `.md`, `titulo: "Código Disciplinar dos militares de Pernambuco e Decreto 50.014/2020"`. Isso muda o sumário e os cabeçalhos.

Não é omissão de conteúdo, porque o edital não cobra o decreto.

### A3. Cartões densos em Direito Administrativo: CONCORDO, IMPORTANTE (média)

- O cartão 9 da p. 8 tem cerca de 290 palavras e 8 assuntos.
- O mesmo padrão aparece na minha parte, no DPM (tabelas de pena da p. 211) e na Estatística (pp. 178–183, achado B7).
- Ver também a seção 3, sobre a relação com C I-3.

### A4. "de 35 a 70 anos" (STF, p. 88): CONCORDO, MENOR

- Confirmei no dump, linha "11 ministros, brasileiros natos, de 35 a 70 anos".
- Há outra ocorrência a conferir: "35 a 70 anos DECORAR", no mapa da p. 157 ou próxima. A correção deve valer para as duas.

### A5. Cabeçalho de tabela não se repete na quebra: CONCORDO, MENOR

É o mesmo achado de C M-7 e deve ser fundido com ele. A correção é uma só, no motor.

### A6. Faixa listrada cobre "Espanhola." (p. 90): AJUSTO para MENOR, de baixo impacto

- No recorte a 150 dpi, a faixa só encosta no ponto final. A palavra é legível.
- Na p. 105 ("…Língua Inglesa.") não há sobreposição.
- Fica como correção cosmética no CSS.

### A7. Cabeçalho corrido com a disciplina errada: CONCORDO, MENOR

- É o mesmo achado do meu B16 e do C M-1. Proponho um achado único, com a lista de páginas dos três revisores.
- Na página em que uma disciplina nova começa, o cabeçalho deve ser o da nova disciplina. Isso é mais grave que o tema errado e deve ser o primeiro a corrigir.

### A8. Frase truncada sobre o enchimento capilar (p. 31): CONCORDO, MENOR

O texto foi confirmado.

### A9. Numeração "1." seguida de "2)" (p. 27): CONCORDO, MENOR

O texto foi confirmado.

### A10. Barreira só com a regra final no mapa (p. 49): CONCORDO, MENOR

- O mapa diz "barreira: 3% ou 15 deputados". O cartão 17 traz a transição correta.
- Como o mapa é o que se relê primeiro, vale a correção proposta.

### A11. HC e punição disciplinar militar (p. 52): CONCORDO, MENOR

- A remissão é barata e o ponto é dos mais cobrados para militar.
- O conteúdo existe na p. 139, e o achado é de lugar, não de omissão.

---

## 2. Achados do Revisor C

### I-1. Faixa de abertura de disciplina órfã no pé da página: CONCORDO, IMPORTANTE

- Conferi a p. 176: a faixa "DIA 5 · PARTE 2 DE 2 / ESTATÍSTICA" ocupa o pé da página, e o conteúdo começa na 177.
- A faixa é o marcador que o roteiro manda o aluno procurar. Órfã, ela também atrapalha a contagem "comece na página X" (ver o meu B20).
- A correção vai no motor, com `break-after: avoid` ou um salto de página.

### I-2. Páginas quase vazias por transbordo (pp. 203 e 239): CONCORDO, IMPORTANTE

Confirmei pelo texto:

| Página | Palavras | Fim do último bloco |
|---|---|---|
| 203 | 56 | y ≈ 103 pt, de 842 |
| 239 | 69 | y ≈ 105 pt, de 842 |

A melhor correção é cortar 2 ou 3 linhas no `.md`, sem mexer no motor.

### I-3. Brancos por cartões que não se dividem: CONCORDO com o fato; AJUSTO a correção (IMPORTANTE)

**Peso contra o meu B4 (pedido do coordenador):**
- O B4 aponta que o roteiro promete cerca de 32 páginas por dia, mas cada dia ocupa 36 a 37 páginas físicas (e 50 no dia 3, por causa das duas línguas).
- A diferença soma cerca de 33 páginas físicas a mais na semana.
- O I-3 mede cerca de 26 páginas-equivalentes de branco. A maior parte da distância entre página "lida" e página física **é** esse branco.
- Portanto, preencher os brancos não piora o B4: melhora. Menos branco quer dizer menos páginas físicas para o mesmo texto, e o número físico se aproxima do prometido.

**Didática:**
- Partir um cartão no meio prejudica a unidade de releitura, que é "um conceito completo de relance", e o aluno vira a página no meio da ideia.
- Por isso proponho uma ordem de preferência:
  1. **Reordenar ou parear os cartões dentro do tema** para preencher as colunas. É a correção sem custo didático e cabe ao motor ou ao redator.
  2. **Dividir no `.md` os cartões longos demais** em dois cartões autônomos, cada um com um conceito (o mesmo remédio de A3 e do meu B7). Assim se ganha espaço e didática ao mesmo tempo.
  3. **Só então deixar quebrar entre páginas**, e só cartões `!wide` e tabelas com mais de 1/3 de página. O título vai junto com ao menos 3 linhas, e o cabeçalho da tabela se repete (A5 e M-7).

**B4 continua de pé, mas a correção muda:** o "Como usar" deve dar o intervalo de **páginas físicas** de cada dia (que o roteiro já conhece), em vez de prometer cerca de 32 páginas. Isso vale com ou sem a correção do I-3.

### I-4. Barra e circunflexo deslocados (x̄, p̂, β̂): CONCORDO, IMPORTANTE

- Confirmei a p. 181 a 300 dpi: "z = (p̂ − p₀)" sai como "(p^− p₀)", com o circunflexo solto depois do p.
- Na legenda, o "p̂" fica com o acento torto.
- Os combinantes U+0304 e U+0302 estão no texto das pp. 15, 181 e 183.
- Também se tratam no `.md`, com caracteres pré-compostos onde existirem e "p-chapéu" ou "x-barra" na primeira ocorrência. Como a fonte de reserva é do motor, a correção definitiva é a de fonte que C propõe.

### M-1. Cabeçalho mostra o tema do topo: CONCORDO, MENOR

É o mesmo achado de A7 e do meu B16. Fundir os três.

### M-2. "pico a pico = T" (p. 196): CONCORDO, MENOR

- Confirmei: "entre −A e +A; pico a pico = T".
- Na p. 202, "pico a pico" é usado para tensão. A colisão de termos é real.

### M-3. Régua dos prazos fora de ordem (p. 270): CONCORDO, MENOR

Confirmei: "…10 anos (…), 120 dias (demais recursos)".

### M-4. "Produto pela soma" vale só para dois elementos (p. 201): CONCORDO, MENOR

O texto foi confirmado.

### M-5. Convenção de sinal da 1ª lei entre Física e Química: CONCORDO, MENOR

- O texto foi confirmado nas pp. 194 e 230.
- Proponho pôr a linha no "Não confunda" do tema de Física, que o aluno lê no dia anterior, ou nos dois.

### M-6. "E(XY) = E(X)E(Y) se independentes (exatamente quando Cov = 0)": CONCORDO, MENOR; o meu B3 desce para MENOR

- É o mesmo achado do meu B3.
- C argumenta bem que a frase é tecnicamente correta e só ambígua. Por isso rebaixo o B3 de IMPORTANTE para MENOR e adoto a redação de C.

### M-7. Tabelas quebradas sem cabeçalho: CONCORDO, MENOR

Fundir com A5.

### M-8. "desrespeito a superior" duas vezes (p. 191): AJUSTO para mantê-lo e reescrever

- O CPM, art. 88, II, cita duas coisas diferentes:
  - alínea a: crime de "desrespeito a superior", que abrange o capítulo, inclusive o art. 160;
  - alínea b: "arts. 160, 161, 162, 235, 291".
- Então a repetição vem da própria lei e não é erro.
- Mesmo assim, para o aluno parece cochilo. Sugiro "…insubordinação e deserção, e ainda nos arts. 160 (desrespeito diante de outro militar), 161…". O art. 160 se chama "Desrespeitar superior diante de outro militar", e essa redação explica por que a lei o cita à parte.

---

## 3. Reavaliação dos meus achados

### B1. Militar estadual e acumulação (p. 131): MANTENHO como CRÍTICO

- Reconferi o art. 42, § 3º (EC 101/2019): aplica-se aos militares dos Estados o art. 37, XVI, inteiro, com prevalência da atividade militar.
- A p. 131 diz "Posse em cargo civil permanente leva à reserva, salvo acumulação na saúde" e estende isso aos militares dos Estados.
- Nenhum dos dois colegas leu essa página. C conferiu o art. 37, XVI, b, mas não o art. 42, § 3º.
- Para candidato a oficial bombeiro, esse é o tipo de questão que se erra por causa do material.

### B2. Hífen com "pré-, pós-, pró-" (p. 156): MANTENHO como IMPORTANTE

A regra "sempre hífen" está errada para as formas átonas (prever, pospor, procriar), e a AOCP cobra hífen.

### B3. Covariância e independência: REBAIXO para MENOR

Ver M-6.

### B4. Páginas por dia, físicas × lidas: MANTENHO como IMPORTANTE e mudo a correção

- O "Como usar" deve dar o intervalo físico de cada dia, por exemplo "Dia 1: págs. 6 a 42".
- O I-3 deve ser aplicado para reduzir esse intervalo.

### B5. "CAI MUITO" em 50% dos cartões: REBAIXO para MENOR, mas não é só escolha

- O critério vem da incidência, mas o próprio briefing (`pipeline/briefs/revisao-semanal.md`, l. 58) fixa a calibração: "`!cai` só no que a banca cobra com frequência (mais ou menos um terço dos cartões)".
- O PDF está em 50% (418 de 839). Em Biologia são 76%, em Química 68% e em DPM 65%. Isso está fora da regra que a produção deu a si mesma.
- Não leva a erro de questão, por isso desce de severidade.
- Correção: nas disciplinas acima de 50%, tirar o selo dos cartões de menor incidência até chegar perto de 1/3.

### B6. Títulos dos temas de Direito Administrativo: MANTENHO a parte do processo; RETIRO a de licitações

**Processo administrativo:** o edital do CFO BM (`content/edital/direito-administrativo.json`) diz "Processo administrativo (Lei Estadual nº 11.781/2000 e Lei Federal nº 9.784/1999)". O título "Processo administrativo e Lei 9.784/1999" esconde a lei estadual, que é o que o tema trata. Corrigir para "Processo administrativo (Lei PE 11.781/2000 e Lei 9.784/1999)". Fica como MENOR.

**Licitações e contratos:** o item está no edital (11.1 e 11.2), e o título está certo. A cobertura curta (0,5 pág.) é decisão registrada no `_orcamento.md`, por incidência zero: as aulas a20–a22 têm `onlyContests` CFOA e PCPE. É escolha, não erro, e retiro esta parte.

### B7. Densidade da Estatística e das tabelas de pena do DPM: MANTENHO como IMPORTANTE e fundo com A3

O remédio é o mesmo, dividir o cartão em conceitos autônomos, e serve também ao I-3.

### MENORES B8 a B21

- Mantenho B8 a B15, B17 e B18.
- B16 fica fundido com A7 e M-1.
- B19 ("a banca" genérico): mantenho com certeza média.
- B20: mantenho e amplio. O roteiro deve dar o início físico de cada bloco, o que resolve junto com B4 e I-1.
- B21 (Nivelamento no fim de LP): mantenho.

---

## 4. Contagem final consolidada (minha visão)

### CRÍTICO (1)
- B1.

### IMPORTANTE (9)
- A2.
- A3 + B7, fundidos.
- B2.
- B4.
- I-1.
- I-2.
- I-3, com a correção ajustada.
- I-4.

### MENOR
- A1 (rebaixado, com a redação limitada ao que o cache confirma).
- B3 = M-6.
- B5 (rebaixado).
- B6, só a parte do processo administrativo.
- A4 a A11, sem A7 (que entra na fusão abaixo), e M-2 a M-5, M-7 e M-8.
- B8 a B21.
- A7 + M-1 + B16, fundidos.
- A5 + M-7, fundidos.
