# Correção do acervo e lançamento dos PDFs — estado e retomada

Fonte única de estado desta etapa (a auditoria terminou: ver `_RETOMADA.md`). Quem retomar lê este arquivo e
`pipeline/briefs/acervo-correcao-auditoria.md`.

## Pedido do dono (05/12/2026)
"Faça tudo, por ordem de prioridade": corrigir o material a partir da auditoria e lançar os PDFs.

## Ordem de prioridade
1. **Correção dos ERRO** (403 seções na fila; `pipeline/acervo_correcoes.py --status`). Ordem das disciplinas:
   biologia (primeiros socorros na frente), direito-administrativo, direito-constitucional, estatistica,
   lingua-portuguesa, quimica, informatica, direito-penal-militar, lingua-espanhola, legislacoes-pe, fisica, matematica,
   lingua-inglesa. Dentro da disciplina: seções com vereditos da fase A, depois as com mais ERRO de prioridade ALTA.
2. Fixações de Inglês devolvidas (`funcoes-comunicativas-registro`, `perfect-continuous`): pedidas à sessão
   "escritor-fixacoes" em 05/12.
3. Questões a retirar: os corretores as tiram das Fixações (`descartes`); depois `pipeline/questoes/duvidosas.py` →
   `web/scripts/questoes-retirar-duvidosas.ts` (local; produção com backup < 24 h e `--confirmo-producao`).
   As ~235 listadas nas pendências de `_RETOMADA.md` também entram.
4. Remontar os PDFs afetados (`pipeline/build_material.py --pdf ...`), validador e conferência.
5. Publicação: testes do site (`npm run typecheck`, `npm run test`, `npm run lint`), commit, mesclar `acervo-secoes` em
   `main`, deploy, envio ao R2 (`npx tsx scripts/material-r2.ts --acervo`) e `MATERIAL_ACERVO=on` na Vercel.
6. CFOA: migrar Administração, Raciocínio Lógico, Direito Processual Penal Militar e Direitos Humanos para o acervo
   (86 trechos sem destino), corrigir, montar os 32 PDFs.
7. Fase C da auditoria (relatório geral, visões gerais).

## Decisões do coordenador (a confirmar com o dono)
- Lei nova ou alterada em 2025–2026: o texto ensina a regra vigente hoje e, num `[!atencao]`, a regra anterior e a data
  da mudança (vale para EC 141/2026, Lei 15.371/2026, Lei 15.230/2025, Lei 15.295/2025, Leis 15.384 e 15.411/2026,
  CNPE 9/2026 e outras).

## Como retomar
1. `pipeline/.venv/Scripts/python pipeline/acervo_correcoes.py --status`.
2. Lote: `... acervo_correcoes.py --pendentes <disc> -n 10` → agente general-purpose com o prompt-modelo abaixo
   (no máximo 2 ao mesmo tempo, disciplinas diferentes).
3. Ao terminar: conferir o registro em `_correcoes/<disc>.md` e o validador
   (`pipeline/.venv/Scripts/python pipeline/acervo_validar.py --all --resumo`), anotar na tabela abaixo.

### Prompt-modelo do corretor
> Projeto: C:\Users\Administrador\Documents\Projetos\CFO-BM. Você é o CORRETOR do acervo, lote `<disc>__cNN`. Leia e
> siga pipeline/briefs/acervo-correcao-auditoria.md. Seções do lote, nesta ordem (prefixo <disc>/): <lista>.
> <Cuidados e fontes da matéria.> Registre cada seção em r2/_correcoes/<disc>.md assim que terminá-la. Seja econômico.
> Resposta final em até 8 linhas.

## Lotes
| Lote | Seções | Início | Situação |
|---|---|---|---|
| biologia__c01 | 10 (4 de primeiros socorros) | 05/12 | concluído: 32 corrigidos, 1 parcial; engasgo (AHA 2025), regra dos nove, choque neurogênico |
| biologia__c02 | 10 | 05/12 | concluído: 26 corrigidos, 1 dúvida; tec_701558 retirada (coração ficou com 2 questões) |
| biologia__c03 | 12 | 05/12 | concluído: 37 corrigidos |
| direito-constitucional__c01 | 10 (fase A) | 06/12 | concluído: 18 corrigidos, 1 falso, 3 dúvidas (EC 141, Lei 15.230 e 15.371 aplicadas) |
| biologia__c04 | 10 | 06/12 | cortado pelo limite: 1 seção feita, 9 voltam à fila |
| direito-constitucional__c02 | 12 (fase A) | 06/12 02:32 | concluído: 26 corrigidos, 1 parcial, 1 dúvida; 4 Fixações com 2 questões |
| direito-constitucional__c03 | 12 | 06/12 02:40 | concluído: 55 corrigidos, 2 dúvidas (aposentadoria compulsória, AO 2870) |
| direito-constitucional__c04 | 14 | 06/12 03:00 | concluído: 39 corrigidos, 4 parciais, 7 dúvidas |
| lingua-portuguesa__c01 | 12 | 06/12 03:30 | concluído: 40 corrigidos (13 por análise, sem fonte aberta) |
| quimica__c01 | 12 | 06/12 07:40 | concluído: 32 corrigidos, 5 parciais, 1 falso, 1 dúvida |
| quimica__c02 | 13 | 06/12 07:55 | concluído: 15 corrigidos, 1 dúvida (E32, CNPE 9/2026) |
| informatica__c01 | 14 (fase A) | 06/12 08:10 | concluído: 16 corrigidos, 1 parcial, 1 falso, 4 dúvidas; tec_2775243 retirada |
| misto__c01 | 21 (resto de Informática, Matemática, Inglês) | 06/12 08:25 | concluído: 20 corrigidos, 2 parciais |
| misto__c02 | 24 (Física e Espanhol) | 06/12 08:35 | interrompido pelo limite: 6 de Física e 6 de Espanhol feitas e registradas (sem ALTA restante); erro de validador em tipologia-coesao corrigido na retomada |
| biologia__c05 | 12 | 06/12 02:32 | concluído: 18 corrigidos (pólio só VIP, NT 64/2026) |
| biologia__c06 | 19 (final) | 06/12 02:45 | concluído: 27 corrigidos; tec_1902633 e tec_1429640 retiradas. **Biologia 64/64 tratada** |
| direito-administrativo__c04 | 14 | 06/12 02:55 | concluído: 33 corrigidos, 3 dúvidas; questão 124 retirada |
| estatistica__c01 | 12 | 06/12 03:10 | concluído: 30 corrigidos (contas refeitas), 4 dúvidas |
| estatistica__c02 | 12 | 06/12 03:36 | concluído: 25 corrigidos, 2 falsos, 2 dúvidas |
| estatistica__c03 | 14 | 06/12 07:45 | concluído: 14 corrigidos, 1 parcial, 5 dúvidas (frase do Iphan retirada pelo coordenador) |
| estatistica__c04 | 18 (final) | 06/12 08:05 | concluído: 30 corrigidos; tec_1014348 retirada. Estatística sem ALTA |
| direito-penal-militar__c01 | 17 (toda a matéria) | 06/12 08:20 | concluído: 23 corrigidos, 1 parcial, 2 dúvidas (súmulas do STM fora do ar) |
| lingua-portuguesa__c03 | 12 | 06/12 retomada | concluído: 25 corrigidos, 3 parciais, 1 falso; tec_2177375 retirada (duas respostas); ~18 por análise sem fonte aberta; "a banca a tratou" tirado de comentário (neutralidade) |
| lingua-portuguesa__c04 | 16 (final) | 06/12 retomada | concluído: 16 corrigidos (2 pelo Manual da Presidência; 14 por análise, sem fonte aberta). **Português sem pendência** |
| direito-constitucional__c05 | 6 (final) | 06/12 retomada | concluído: 7 corrigidos (CE-PE art. 97, V; BPC "igual ou inferior"; art. 49, V e lei delegada). **Direito Constitucional sem pendência** |
| direito-administrativo__c05 | 14 (final) | 06/12 retomada | concluído: 16 corrigidos (lei lida da cópia oficial local; Planalto recusou). **Direito Administrativo sem pendência** |
| quimica__c03 | 10 (final) | 06/12 retomada | concluído: 10 corrigidos (O₂ em pH 7, Geiger-Marsden, média isotópica, AgF, sílica, poliuretana). **Química sem pendência** |
| lingua-espanhola__c01 | 8 (final) | 06/12 retomada | concluído: 8 corrigidos, 1 parcial, 1 falso; "esta semana estudié" = variação (Nueva gramática §23.7–23.8, por fonte secundária). **Espanhol sem pendência** |
| legislacoes-pe__c01 | 8 (toda a matéria) | 06/12 retomada | concluído: 12 corrigidos, 3 parciais, 1 dúvida. **Dono decide**: estabilidade (Estatuto PE 10 anos × Lei 14.751 3 anos); Portaria SDS 395/2015 talvez revogada (sem fonte oficial). Firecrawl sem créditos ao final |
| pendencias-juridicas | dúvidas de DPM, DC e DA | 06/12 retomada | concluído: 7 de 8 resolvidas (Súmulas do STM pelo Regimento Interno 16ª ed.; AO 2870 harmonizada; RMS 28.243 sem número; Dec. 12.807; IRPJ/CSLL suavizado); tec_3569508 retirada. **Segue dúvida**: filiação do militar agregado (Res. TSE 23.609 art. 9º-A § 6º, TSE recusa conexão). DÚVIDAS MÉDIAS de DC (44, 231, 232, 256) e DA (90, 159, 164, 191) não tratadas |
| pendencias-ciencias | dúvidas de Bio, Quí, Est, Inf, Inglês | 06/12 retomada | concluído: semimetal (Red Book 2005 não recomenda abolir), aminas × aldeídos (NIST), P10/P90 generalizado, Alt+Q do Diga-me. **Segue dúvida (dono)**: Pampa "0,4%" provavelmente errado (≈3% em UCs, ≈0,6% proteção integral; falta CNUC); primeiros socorros (AHA 2024 403); Ctrl+P × Ctrl+C da caneta no PowerPoint pt-BR; Inglês: 3 correções sem dicionário oficial acessível |
| lingua-portuguesa__c02 | 12 | 06/12 08:40 | interrompido pelo limite: 9 seções feitas (8 registradas + 1 registrada na retomada), 3 voltaram à fila |
| direito-administrativo__c01 | 10 (fase A) | 05/12 | concluído: 16 corrigidos, 2 dúvidas (RMS 28.243; Decreto 12.807/2025) |
| direito-administrativo__c02 | 13 (11 fase A) | 05/12 | concluído: 22 corrigidos, 1 parcial, 1 falso, 5 dúvidas |
| direito-administrativo__c03 | 10 | 05/12 | concluído: 46 corrigidos, 2 parciais, 4 dúvidas (lei lida da cópia oficial em pipeline/.cache/leis-oficiais) |

## Notas
- 05/12: corretores com poucas páginas reabertas em achados MEDIA/BAIXA (anotado em cada registro); 3 seções de Biologia
  com Fixação de 2 questões (aviso antigo) e coração com 2 após retirada de tec_701558.
- 05/12: Planalto recusou conexão num lote; a cópia oficial em pipeline/.cache/leis-oficiais serviu de fonte.

## Segunda fila (06/12/2026): FIXACAO ALTA e DUVIDA MEDIA
A primeira fila (todos os 719 ERRO e as DUVIDA ALTA; 403 seções) terminou em 06/12. A segunda trata, por seção, os achados
FIXACAO de prioridade ALTA (comentário/nota errada, questão com duas respostas; cobertura fica ADIADA) e DUVIDA MEDIA:
308 seções. Briefing: `pipeline/briefs/acervo-correcao-fila2.md`; fila: `acervo_correcoes.py --fila2 --status|--pendentes|--achados`;
registro em `r2/_correcoes/fila2/<disc>.md`. DIDATICA, LACUNA, FORMA e COMO_EU_EXPLICARIA ficam para a Fase C.

| Lote | Seções | Início | Situação |
|---|---|---|---|
| direito-administrativo__f2-01 | 18 | 06/12 | concluído: 11 corrigidos, 3 retiradas, 11 adiados (cobertura), 2 falsos. Para o dono: multa civil na indisponibilidade (ADIs 7156/7236) pode estar desatualizada em prescricao-geral-intercorrente e improbidade-administrativa-base |
| direito-administrativo__f2-02 | 18 | 06/12 13h | concluído: 11 corrigidos, 14 adiados (cobertura), 2 falsos; Conselho de Disciplina pelo Decreto PE 28.841/2006; comentários das sanções da 14.133 reescritos |
| informatica__f2-01 | 18 | 06/12 13h | concluído: 44 corrigidos (16 seções com comentários e notas de OUTRA questão, refeitos do enunciado), 2 falsos, 6 adiados (cobertura) |
| direito-administrativo__f2-03 | 15 (final) | 06/12 13h20 | concluído: 6 corrigidos, 1 parcial, 2 falsos, 6 já feitos na 1ª fila (ARE 803.568; Informativo 1225 nas sanções do art. 12). **Direito Administrativo sem pendência na 2ª fila** |
| informatica__f2-02 | 7 (final) + navegadores | 06/12 13h50 | concluído: 12 corrigidos, 2 retiradas (tec_2775537 duas respostas; tec_607295 gabarito falso, PAE), 5 adiados (cobertura); 4 seções com comentários de outra questão refeitas; tec_3014242 incluída em windows-administracao-seguranca (exportada da produção, APPROVED). **Informática sem pendência na 2ª fila**; 3 seções seguem com 2 questões (decisão do dono) |
| estatistica__f2-01 | 18 | 06/12 | cortado pelo limite de uso: 17 feitas (19 corrigidos, 8 retiradas, 4 falsos); funcao-distribuicao-acumulada-mediana-moda volta à fila |
| lingua-espanhola__f2-01 | 15 | 06/12 14h | concluído: 9 corrigidos, 5 retiradas, 4 adiados, 7 falsos. tec_4005280 e tec_4005284 retiradas porque o enunciado da tec_4005279 (ditongação) foi colado na frente delas na extração (conferido no banco de produção). Fixações de marcadores-temporais (2) e numerais-ordinais-outros (1) abaixo do mínimo |
| lingua-espanhola__f2-02 | 14 (final) | 06/12 14h30 | concluído: 16 corrigidos, 1 parcial, 3 falsos, 1 retirada (tec_3627147: nenhuma alternativa completa a 3ª lacuna), 1 adiado. Estudo de caso com empresa real (fatos não confirmados) trocado por empresa fictícia. **Espanhol sem pendência na 2ª fila**; acentuacao, frase-oracao-paragrafo e tipologia-coesao com 2 questões |
| direito-penal-militar__f2-01 | 15 | 06/12 15h30 | concluído: 30 corrigidos (+9 achados na conferência das Fixações), 1 parcial, 3 falsos, 2 retiradas (tec_2782484; mentoria_mcn_direito-penal-militar_091_93b097). ADI 7555 (art. 232, § 3º, do CPM inconstitucional; art. 236, I a III, não recepcionado; o Planalto anota "Vide ADI 7555") aplicada em crimes-sexuais; lista de hediondos militares apresentada como interpretativa. 2 seções com 1 questão e 10 com 2 |
| direito-penal-militar__f2-02 | 15 (final) | 06/12 17h30 | concluído: 13 corrigidos, 1 parcial, 1 falso, +12 correções na Fixação (texto de lei errado em comentários; súmulas e julgados sem fonte removidos; Tema 1200 parafraseado com fidelidade). **Direito Penal Militar sem pendência na 2ª fila**; 3 divergências declaradas no texto; sumulas-parte-especial com 2 questões para 6.139 palavras |
| estatistica__f2-02 | 16 (final) | 06/12 19h | concluído (registros completos; commit pelo coordenador em 06/12 22h). **Estatística sem pendência na 2ª fila** |
| lingua-portuguesa__f2-01 | 15 | 06/12 14h15 | concluído: 26 corrigidos, 3 parciais, 2 falsos, 2 retiradas (tec_1429064 vírgula facultativa dada como obrigatória; tec_702578 duas leituras); divergências entre gramáticas avisadas no texto. Fixações de fundamentos-virgula e periodo-composto com 1 questão, funcoes-que-se-como com 2 |
| lingua-portuguesa__f2-02 | 15 | 06/12 15h | concluído: 15 corrigidos, 1 parcial; "um dos que" com plural como regra; vírgula após conectivo depois de ponto e vírgula facultativa; notas refeitas em 6 questões. concordancia-pronomes-oracoes, conjuncoes-coordenativas-efeitos e formas-abreviadas com 2 questões |
| lingua-portuguesa__f2-03 | 14 (final) | 06/12 17h | concluído: 17 corrigidos, 1 parcial, 1 falso; tec_3840862 ("assinale a INCORRETA") tinha as notas Correta/Incorreta invertidas; Lei 14.063/2020 (assinaturas) e Decreto 9.758/2019, art. 4º, na redação oficial. **Português sem pendência na 2ª fila**; 12 das 14 seções com 2 ou 3 questões |
| biologia__f2-01 | 14 | 06/12 18h | concluído: 20 corrigidos, 5 falsos (já corrigidos na 1ª fila), 8 retiradas (7 do agente + tec_1225160 pelo orquestrador: enunciado com data errada), 1 adiado. Pressão arterial pela Diretriz Brasileira de Hipertensão 2025 (só fontes secundárias); SNUC (RDS/RESEX de domínio público). **conceitos-fundamentais-ecologia-fluxo-energia ficou sem questão na Fixação**; 9 seções abaixo do mínimo |
| biologia__f2-02 | 13 (final) | 06/12 18h30 | concluído: 10 corrigidos, 3 parciais, 2 falsos, 2 retiradas novas (tec_3554792; tec_1721026 por aplicação estrita do AXIOMA: Angelman também vale). ATLS classe III sem o corte de 90 mmHg (9ª ed. com quadro da 10ª); vacina de chikungunya fora do SUS. **Biologia sem pendência na 2ª fila** |
| notas-incorreta | 28 questões | 06/12 19h30 | em andamento: questões "assinale a incorreta" com "Correta" nas alternativas verdadeiras (convenção: "Correta:" só no gabarito) |

## Estado em 06/12/2026, 12h30 (retomada)
- Primeira fila: **403/403 seções tratadas** (todos os ERRO de todas as prioridades). Dúvidas pendentes jurídicas e de
  ciências tratadas em lote próprio (registros "## Retomada das dúvidas (06/12/2026)" no fim de cada `_correcoes/<disc>.md`).
- Segunda fila: direito-administrativo__f2-01 concluído; estatistica__f2-01 com 17/18 (cortado pelo limite de uso).
  Faltam ~290 seções (`acervo_correcoes.py --fila2 --status`).
- PDFs do CFO BM remontados (102 OK na conferência; `build_material.py --concurso CBMPE_OFICIAL`), índice e espelho
  `web/content/acervo/_pdfs-index.json` atualizados; conferência independente: 765 seções com o título na página indicada,
  sha256 e páginas iguais ao índice; `materialForSegments` (MATERIAL_ACERVO=on, só local) liga 813 trechos às seções certas.
  **Remontar de novo os PDFs afetados ao fim da segunda fila.** Questões das Fixações exportadas da produção (só leitura):
  `npx tsx scripts/material-questoes.ts --acervo-pdf --remoto`.
- Banco local de desenvolvimento (`prisma dev`, porta 51218) subiu **vazio** (sem tabelas): não migrado nem semeado.
- Testes do site: typecheck OK; `npm run test` 687/688 (falha o integration `commerce/access` — plano de parceiro, sem
  relação com o acervo); `npm run lint` 9 erros antigos fora do acervo.
- Questões a retirar: `content/questoes/retiradas-duvida.json` (509). Aplicar na produção só com OK do dono e backup < 24 h.

### Decisões do dono pendentes
- **Espanhol, frase-oracao-paragrafo:** o estudo de caso atribuía a uma empresa real (Lazpiur) fatos que a fonte não confirma; foi trocado por empresa fictícia ("Metales del Valle"). Confirmar ou indicar outro texto real.
- **Extração do caderno TEC 40052xx (espanhol):** tec_4005280 e tec_4005284 trazem, no início do enunciado, o enunciado da tec_4005279 (defeito do extrator). No acervo só essas três aparecem; convém auditar o caderno inteiro no banco (`pipeline/questoes/auditoria.py`) antes de reimportar.
1. Estabilidade em PE: Estatuto (10 anos, sem revogação) × Lei 14.751/2023 (3 anos) — qual ensinar como vigente.
2. Portaria SDS 395/2015: talvez revogada (boletim SDS de 27/02/2016); sem fonte oficial.
3. Filiação do militar agregado: Res. TSE 23.609/2019, art. 9º-A, § 6º (Res. 23.729/2024) parece dispensar filiação; TSE recusa conexão.
4. Pampa "0,4%": provavelmente errado (≈3% em UCs; ≈0,6% proteção integral); falta o painel CNUC/MMA.
5. Primeiros socorros (três pontas, prancha longa): AHA 2024 inacessível; texto mantido.
6. PowerPoint: caneta Ctrl+P (seção) × Ctrl+C (página pt-BR da Microsoft).
7. Fórmula da garantia adicional (manual do TCU × letra do art. 59, § 5º): o comentário mostra as duas leituras.
8. Multa civil na indisponibilidade (ADIs 7156/7236): conferir prescricao-geral-intercorrente e improbidade-administrativa-base.
9. Confiabilidade: ~45 correções de Português por análise gramatical (sem fonte aberta); 3 de Inglês só com Wiktionary/Wikipedia;
   Súmulas 17 e 18 do STM só em fonte secundária; ADI 1021 não aberta.
- 06/12: `pipeline/acervo_fixacao_notas.py` confere em todas as Fixações se a nota "Correta" está só no gabarito (salvo
  "assinale a incorreta") e se o gabarito do arquivo bate com o banco de produção (_pdf.json): 0 ocorrências depois de
  corrigir tec_2853314 (Estatuto da Juventude, notas C/D/E trocadas; conferido no art. 18 da Lei 12.852).

## Retomada em 06/12/2026, 22h (coordenador)
- Commit do estatistica__f2-02 (concluído, sem commit) e das notas "assinale a incorreta": 31 questões em 28 Fixações
  passaram a "Correta:" só no gabarito (`a40ee648`); `acervo_fixacao_notas.py` = 0; validador 821/0.
- Abertos: misto__f2-01 (direito-constitucional 13 + quimica 12) e misto__f2-02 (fisica 15 + direito-penal-militar 2).
- Restam depois: matematica 11, lingua-inglesa 9 (inclui as 2 Fixações devolvidas), legislacoes-pe 9.

## Estado em 07/12/2026, 01h45 (coordenador)
- **Primeira fila 403/403 e segunda fila 308/308 concluídas.** Validador 821 seções, 0 erro; `acervo_fixacao_notas.py` 0.
- Fixações de balanceamento-redox e rendimento-pureza completadas com 7 questões do banco (conferidas).
- 173 Fixações seguem com 1 ou 2 questões (aviso, não erro): reforço é trabalho de escrita, decisão do dono.
- `_secoes.json` e `_pdfs.json` regerados (CFO BM: 102 PDFs, 765 seções, 0 pendência); questões exportadas da
  produção (3.333, todas APPROVED). PDFs do CFO BM sendo remontados (`build_material.py --concurso CBMPE_OFICIAL`).
- `duvidosas.py`: 546 na lista. Simulação na produção: **57 a retirar** (7 respostas de alunos, 2 em caderno aberto),
  451 já retiradas, 38 ficam por terem figura. Aplicar exige backup < 24 h e OK do dono.
- Site: `npm run typecheck` OK.
