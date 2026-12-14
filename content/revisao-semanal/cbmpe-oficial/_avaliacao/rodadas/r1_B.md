# Revisor B · 1ª rodada

**Leitura integral:** págs. 93–184 (índices 92–183): fim de Inglês, Espanhol inteiro, Biologia 2, Direito Constitucional 3, Legislações PE 2 (CE-PE, dentro de Direito Constitucional), Informática 1, Língua Portuguesa 1, Direito Administrativo 2 e Estatística 2.
**Lente transversal:** didática e uso real, nas págs. 2–5 e numa amostra de outras disciplinas: Química (págs. 34–36), Direito Penal Militar (185, 211), Direito Administrativo 3 (250–251), Língua Portuguesa 2 (228), Direito Administrativo 1 (6), mais as métricas do PDF inteiro.

**Conferências feitas:**
- Contas de Estatística refeitas uma a uma, todas certas.
- Leis conferidas no cache com `leis.py`: CF art. 144 (EC 142/2026), 42 e 142; ECA arts. 4º, 5º e 132; Lei Maria da Penha arts. 7º, 22 e 24-A.
- A CE-PE não está no cache. Conferi contra `content/acervo/.../constituicao-pernambuco-*.md`, e o ponto do voto secreto bate.

Nos itens abaixo, "pág." é a numeração do PDF (1/276).

---

## CRÍTICO

### B1. O cartão dá a regra federal de acumulação e a estende aos militares estaduais, o que está errado para eles
- **Onde:** pág. 131, Direito Constitucional › Defesa do Estado e ordem social, cartão 4.
- **Trecho:** "Posse em cargo civil permanente leva à reserva, salvo acumulação na saúde." Duas frases depois: "Essas regras valem também para os militares dos Estados".
- **Problema:** pelo art. 42, § 3º, da CF (EC 101/2019), o militar estadual acumula em **todas** as hipóteses do art. 37, XVI (professor, técnico-científico com professor e saúde), com prevalência da atividade militar.
  - Do jeito que está, o bombeiro leitor conclui que só pode acumular na saúde e erra a questão clássica: "oficial do CBMPE pode acumular cargo de professor?".
  - O PDF se contradiz: o tema de Agentes públicos e as fichas de Administração Pública (`agentes-publicos.md`, linha 45; `administracao-publica.ficha.json`) dizem o certo.
- **Correção:** no `.md` de `direito-constitucional/defesa-estado-ordem-social`, trocar por: "Posse em cargo civil permanente leva à reserva, salvo acumulação na saúde (art. 142, § 3º, II). O militar estadual pode acumular em todas as hipóteses do art. 37, XVI, com prevalência da atividade militar (art. 42, § 3º, EC 101/2019)." Depois, ajustar a frase "Essas regras valem também..." para não abranger a acumulação.
- **Certeza:** alta (texto da CF conferido no cache).

---

## IMPORTANTE

### B2. Hífen: "pré-, pós-, pró-" aparecem como "sempre hífen"
- **Onde:** pág. 156, Língua Portuguesa › Ortografia e acentuação, cartão 4 (quadro do hífen).
- **Trecho:** "ex-, vice-, sem-, além-, recém-, pós-, pré-, pró- | sempre hífen".
- **Problema:** pelo Acordo (Base XVI) e pelo VOLP, só as formas **tônicas** levam hífen (pré-escolar, pós-graduação, pró-reitor). As átonas aglutinam: prever, preestabelecer, pospor, promover. A questão "preestabelecido × pré-estabelecido" seria errada com esse quadro.
- **Correção:** separar numa linha "pré-, pós-, pró- tônicos | hífen | pré-escolar, pós-graduação (mas prever, preestabelecer, pospor: átonos juntam)".
- **Certeza:** alta.

### B3. Estatística: "exatamente quando Cov = 0" sugere que covariância zero equivale a independência
- **Onde:** pág. 177, Estatística › Variáveis aleatórias, cartão 2.
- **Trecho:** "E(XY) = E(X)·E(Y) se forem independentes (exatamente quando Cov = 0)".
- **Problema:** a frase é matematicamente defensável, porque E(XY) = E(X)E(Y) vale se e só se Cov = 0. Mas o parêntese cola em "independentes" e o leitor lê "independentes ⇔ Cov = 0". É justo a pegadinha que o próprio tema desfaz na pág. 178 e no "Não confunda" da pág. 180.
- **Correção:** "E(XY) = E(X)·E(Y) vale se forem independentes (e, em geral, sempre que Cov = 0; a recíproca não dá independência)". Ou retirar o parêntese.
- **Certeza:** alta (sobre a ambiguidade).

### B4. Roteiro e "Como usar" prometem 32 páginas por dia, mas o aluno vira 36 ou 37
- **Onde:** págs. 2 e 3.
- **Trecho:** "Cerca de 32 páginas por dia"; quadro do roteiro: Dia 1 = 32 págs., começa na 6, e o Dia 2 começa na 43.
- **Problema:** o roteiro conta "páginas lidas" fracionárias (`_roteiro.json`, `paginasLidas` 224,44). As páginas físicas de cada dia são outras:

  | Dia | Páginas físicas | Diferença sobre 32 |
  |---|---|---|
  | 1 | 6–42 = 37 | +5 |
  | 2 | 43–79 = 37 | +5 |
  | 3 | 80–129 = 50; ~35–36 sem a outra língua | +3 a +4 |
  | 4 | 130–165 = 36 | +4 |
  | 7 | 240–276 = 37 | +5 |

  - O aluno que conta páginas acha que está atrasado já no Dia 1.
  - "Cerca de 224 páginas" contra 271 páginas de conteúdo (257 sem a outra língua) gera a mesma estranheza.
- **Correção:** citar o intervalo físico em vez do número fracionário. Por exemplo: "Dia 1: págs. 6 a 42". Na pág. 2: "cerca de 35 páginas do caderno por dia (parte delas é mapa e espaço em branco)". Ou a coluna PÁGINAS passa a mostrar o intervalo.
- **Certeza:** alta (contado no PDF).

### B5. "CAI MUITO" aparece em metade dos cartões e perde a força de filtro (lente)
- **Onde:** PDF inteiro. Contei os `### ... !cai` nos `.md`, sem os "Não confunda".

  | Escopo | Cartões com CAI MUITO |
  |---|---|
  | Todo o PDF | 418 de 839 (50%) |
  | Biologia | 76% |
  | Química | 68% |
  | Direito Penal Militar | 65% |
  | Física | 55% |

- **Exemplos na minha parte:**
  - ECA/Estatuto/Maria da Penha (págs. 139–141): 9 de 12 cartões.
  - Primeiros socorros (págs. 128–129): 4 de 4.
  - Fisiologia (págs. 120–122): 6 de 8.
  - Espanhol › Pronomes (págs. 113–114): 6 de 10.
- **Problema:** a pág. 2 promete que o selo marca "o que a banca cobra com mais frequência". Com 50% marcado, o aluno da 2ª semana não sabe onde priorizar.
- **Correção:** teto de cerca de 1/3 dos cartões por tema (um ou dois), atribuído pela nota de incidência (`importance`) e não pelo redator. Pode haver um segundo nível só no mapa ("CAI").
- **Certeza:** alta quanto à frequência; média quanto ao teto ideal.

### B6. O título de dois temas de Direito Administrativo 3 não corresponde ao conteúdo (lente, fora da minha parte)
- **Onde:** sumário (pág. 5) e págs. 250–251.
- **Trecho:** o tema "Processo administrativo e Lei 9.784/1999" abre com o mapa "PROCESSO ESTADUAL (LEI 11.781/2000)" e trata só da lei de PE. "Licitações e contratos (Lei 14.133/2021)" tem 3 cartões, todos de **contratos** (mapa "CONTRATOS"), sem nada de licitação.
- **Problema:** o aluno procura no sumário a Lei 9.784 e as modalidades de licitação e encontra outra coisa. Se licitações estão fora do edital (`CLAUDE.md`: `skip`), o título não deveria prometê-las.
- **Correção:** renomear para "Processo administrativo em Pernambuco (Lei 11.781/2000)" e "Contratos administrativos (Lei 14.133/2021)", ou incluir o mínimo que o título promete.
- **Certeza:** alta (passo ao revisor dessa parte).

### B7. Densidade de Estatística acima do uso real
- **Onde:** pág. 179 (cartão 7), pág. 178 (cartão 3) e pág. 183 (cartão 5); amostra de Química na pág. 35 (cartão 4).
- **Trecho (pág. 183):** "Cp de Mallows = SQR_p/QMR_completo − n + 2p".
- **Problema:** parágrafos de 250 a 400 palavras sem respiro, com tópicos de baixíssimo rendimento para prova de nível médio-superior de oficial:
  - na pág. 179: Weibull, Laplace, beta, gama e Erlang;
  - na pág. 178: Cantelli;
  - na pág. 183: matriz chapéu, BLUE e Gauss-Markov;
  - na pág. 182: autocorrelação de defasagem k.

  A pág. 184 tem o melhor recurso do tema ("COMECE PELOS GRAUS DE LIBERDADE"), mas chega depois de páginas muito densas. Na amostra de outras disciplinas, as tabelas de penas de tempo de guerra de Direito Penal Militar (pág. 211, "morte / 20") seguem o mesmo padrão.
- **Correção:** cortar ou pôr em quadro "se sobrar tempo" o que não tem incidência na nota de importância. O espaço ganho vai para exemplos resolvidos curtos (que já funcionam bem: págs. 181 e 184).
- **Certeza:** média (depende da incidência real; verificar em `content/importance`).

---

## MENOR

### B8. Hífen com "mal-": falta o L
- **Onde:** pág. 156, mesmo quadro.
- **Trecho:** "mal: antes de vogal ou h".
- **Problema:** "mal-" também leva hífen antes de **l** (mal-limpo, mal-lavado).
- **Correção:** "mal: antes de vogal, h ou l".
- **Certeza:** alta.

### B9. Colocação pronominal: a locução com atrativo omite a ênclise ao infinitivo
- **Onde:** pág. 161, Língua Portuguesa, cartão 20.
- **Trecho:** "locução com atrativo: antes do auxiliar ou entre os verbos, sem hífen".
- **Problema:** "Não posso dizer-lhe" também é correto (ênclise ao infinitivo). O quadro dá a entender que só valem as duas formas citadas.
- **Correção:** acrescentar "ou depois do infinitivo (Não posso dizer-lhe)".
- **Certeza:** média-alta.

### B10. Espanhol: "nunca del" antes do ano é absoluto demais
- **Onde:** pág. 110, Espanhol › Artigos, cartão 5.
- **Trecho:** "de antes do ano, nunca del".
- **Problema:** a RAE (Dicionário pan-hispânico de dúvidas) admite "del 2010" para anos a partir de 2000, embora prefira "de".
- **Correção:** "prefira de antes do ano (de 1990, de 2024)".
- **Certeza:** média.

### B11. Erro de digitação: frase com inicial minúscula
- **Onde:** pág. 146, Informática › Segurança, cartão 1.
- **Trecho:** "a Restauração do Sistema do Windows não é backup".
- **Correção:** "A Restauração…".
- **Certeza:** alta.

### B12. Espaço faltando
- **Onde:** pág. 183, Estatística, cartão 2.
- **Trecho:** "os resíduos eᵢ = Yᵢ − Ŷᵢsomam zero".
- **Correção:** "Ŷᵢ somam". Provavelmente vem do subscrito; verificar o `.md`.
- **Certeza:** alta.

### B13. Repetições dentro do mesmo dia (Direito Administrativo 2, Dia 5)
- **Onde:** págs. 166 e 170, págs. 168 e 172–173.
- **O que se repete:**
  - delegação e avocação (art. 12, 13 e 15, Súmula 510): cartão 3 de Poderes e cartão 4 de Atos;
  - excesso × desvio de poder: cartão 9 de Poderes, cartão 13 de Atos e os dois "Não confunda";
  - licença × autorização: "Não confunda" da pág. 168 e quadro da pág. 171.
- **Problema:** cerca de meia página repetida em leitura consecutiva.
- **Correção:** manter num tema e trocar no outro por uma linha de remissão interna ("ver cartão 3 de Poderes"), o que não é remissão a outro material. Ou fundir.
- **Certeza:** alta.

### B14. Repetições em Biologia
- **Onde:** págs. 122, 127 e 121/126.
- **O que se repete:**
  - "Vacina × soro" aparece 4 vezes: cartão 8 e "Não confunda" da pág. 122; parágrafo e "Não confunda" da pág. 127.
  - A definição do IMC aparece nas págs. 121 e 126.
- **Correção:** deixar uma ocorrência por tema.
- **Certeza:** alta.

### B15. Linhas órfãs e "Não confunda" partido
- **Onde:** págs. 98, 185, 180 e 107.
  - Pág. 98: a linha "Above × over" fica sozinha no topo, separada do seu "Não confunda" (pág. 97).
  - Pág. 185: os 3 últimos itens do "Não confunda" de Correlação/ANOVA passam para a página de Direito Penal Militar.
  - Pág. 180: "(média 1/ λ)" quebra no meio da fração.
  - Pág. 107: "O plural muda a classe: joven → jóvenes" fica isolado no topo, longe do quadro de tildes.
- **Correção:** ajuste fino de quebra (`_ajustes.json`) ou cortar 1 ou 2 linhas no tema.
- **Certeza:** alta.

### B16. Cabeçalho corrido truncado ou com o tema anterior
- **Onde:** cabeçalho truncado com "…" nas págs. 139–142 ("…E LEI MARIA DA …") e 89 ("…FUNÇÕES ESSENCIAIS À JU…").
- **Problema:**
  - O cabeçalho mostra o tema que abre a página, não o predominante: pág. 98 "CLASSES DE PALAVRAS" (página quase toda de Verbos), pág. 105 "LÍNGUA INGLESA" (meia página de Espanhol) e pág. 173 "ATOS ADMINISTRATIVOS" (começa Serviços públicos).
  - Isso atrapalha quem folheia para achar a sua língua.
- **Correção:** usar o título curto do mapa ("ECA, JUVENTUDE E MULHER") no cabeçalho, e o tema da última seção aberta na página.
- **Certeza:** alta.

### B17. Mapa no pé da página, cartões só na seguinte
- **Onde:** págs. 119, 142 e 180.
- **Problema:** o mapa termina a página e os cartões começam na seguinte (em frente e verso, em outra folha). Isso enfraquece o "olhe o mapa e tente lembrar" justamente onde há troca de disciplina.
- **Correção:** opcional; preferir mapa no alto quando abre uma disciplina nova.
- **Certeza:** média (é escolha de layout).

### B18. Primeiros socorros: o cabeçalho do quadro de hemorragia não descreve a coluna
- **Onde:** pág. 129.
- **Trecho:** a coluna "PRESSÃO ARTERIAL" traz "normal; pulso abaixo de 100".
- **Correção:** "PRESSÃO E PULSO".
- **Certeza:** alta.

### B19. Menções genéricas a "a banca"
- **Onde:** pág. 2 ("o que a banca cobra"), pág. 159 ("a banca às vezes as classifica") e pág. 171 (cabeçalho de quadro "REGRA QUE A BANCA COBRA").
- **Problema:** não citam o nome da banca, mas a regra do produto diz "não cita banca".
- **Correção:** "as provas", "algumas questões", "REGRA QUE MAIS CAI". Verificar com o dono se o genérico é tolerado.
- **Certeza:** média (depende da interpretação da regra).

### B20. Roteiro sem a página de retomada depois da língua pulada
- **Onde:** pág. 3, Dia 3.
- **Problema:** o roteiro diz "Língua Inglesa ou Língua Espanhola" e "começa na pág. 80", mas não diz onde cada língua começa (90 e 105) nem que Biologia começa na pág. 119, no meio da página.
- **Correção:** "Língua Inglesa (págs. 90–105) ou Espanhola (105–119); Biologia a partir da pág. 119".
- **Certeza:** alta.

### B21. "Nivelamento: visão geral da língua" fica no fim de Língua Portuguesa (lente)
- **Onde:** pág. 228.
- **Problema:** um tema de base (sons, sílabas, crase facultativa, classes) vem depois de Redação oficial, ao fim da parte 2. Como "nivelamento", renderia mais abrindo a disciplina.
- **Correção:** levá-lo ao início da parte 1 (Dia 4) ou renomear (ex.: "Revisão relâmpago").
- **Certeza:** média.

---

## Lente: didática e uso real (respostas)

1. **"Como usar" e roteiro (págs. 2–5).**
   - **O que funciona:** são curtos e bem hierarquizados. As marcas do mapa estão explicadas, e "da segunda semana em diante" é o melhor conselho do caderno.
   - **O que atrapalha:**
     - O número de páginas por dia não bate com o que o aluno vira (B4).
     - Falta a página de retomada depois da língua pulada (B20).
     - A pág. 2 tem quase meia página em branco, onde caberiam o intervalo de páginas de cada dia ou um exemplo de mapa anotado.
     - O sumário (págs. 4–5) é útil, mas tem temas de meia página que parecem completos (Licitações, Processo; ver B6).
2. **Os mapas ajudam?**
   - **Função:** como índice e gatilho de lembrança, sim. Cada ramo traz 1 ou 2 pistas e o número do cartão, e as pistas com PEGADINHA ou DECORAR são boas perguntas de autoteste.
   - **Limite:** não são mapas relacionais (é uma grade de 5 a 8 caixas) e quase sempre repetem literalmente uma frase do cartão.
   - **Ramos de baixo valor:** há ramos triviais ("injunção: imperativo", "frase nominal × verbal", pág. 105; "Lei 13.460/2017", pág. 173), que não ajudam a lembrar nada.
   - **Sugestão:** em cada ramo, uma pista em forma de pergunta ou contraste ("licença × autorização?") em vez de um fato solto. E eliminar ramos de uma só palavra.
3. **"CAI MUITO" com critério?** Não. Aparece em cerca de 50% dos cartões, 76% em Biologia (B5). Tal como está, não diferencia.
4. **Densidade e o tempo de ~1 h 45 min.**
   - **Números:** média de 575 palavras por página (máximo 1.120) e 19 a 23 mil palavras por dia, o que exige ~200 palavras/min.
   - **Na primeira leitura:** é irreal para conteúdo jurídico e de Estatística; o ritmo plausível é de 120 a 150 palavras/min, ou seja, 2 h 30 min a 3 h.
   - **Da 2ª semana em diante:** é viável, seguindo o próprio conselho de ler mapa e "Não confunda".
   - **Sugestão:** a pág. 2 deve avisar que a primeira volta leva mais tempo (hoje diz "perto de 1 h 46 min na primeira leitura").
   - **Pontos que pesam mais:** os parágrafos-bloco de Estatística, Química (pág. 35, cartão 4) e Direito Administrativo; o melhor padrão são os quadros com exemplo e regra (Excel, Calc, conjunções, condicionais em Inglês).

---

## Impressão geral (até 10 linhas)

- **Conteúdo: 8,5/10.** Na minha parte (92 págs.) achei só um erro com potencial de derrubar questão (B1) e uma regra ortográfica generalizada demais (B2). As leis recentes estão atualizadas e conferem com o cache (EC 142/2026, Lei 15.383/2026, Lei 15.384/2026, Lei 15.240/2025, Lei 14.994/2024). Todas as contas de Estatística estão certas.
- **Didática: 6,5/10.** Os cartões são completos e os "Não confunda" são excelentes. Perde pontos por quatro razões: o selo CAI MUITO sem critério, os mapas que só repetem, a densidade incompatível com o tempo prometido na primeira leitura e as repetições no mesmo dia.
- **Layout: 7,5/10.** O visual é consistente e as tabelas não quebram mal. Os problemas são pontuais: cabeçalhos truncados ou com o tema anterior, linhas órfãs, mapa no pé da página, línguas começando no meio da página sem indicação no roteiro, e a página de "Como usar" meio vazia.

### Contagem
- CRÍTICO: 1 (B1)
- IMPORTANTE: 6 (B2–B7)
- MENOR: 14 (B8–B21)
