# Língua Inglesa — auditoria didática (2026-11-27)

## Visão geral
- seções lidas: 33/33 · nota média: 4.70 · seções com erro de conteúdo: 0 · com lacuna: 2 · com erro de fixação: 2
- A disciplina de Língua Inglesa compreende 33 seções curriculares distribuídas em 4 grandes temas estruturantes no acervo do MentorIA: Leitura, interpretação e vocabulário (8 seções); Classes de palavras (9 seções); Verbos e tempos verbais (11 seções); e Estruturas do período e discurso (5 seções). A matriz atende com alta densidade aos editais do CFO BM e CFO PM, cobrindo desde habilidades instrumentais de compreensão textual até as mais sutis nuances sintáticas cobradas pelas principais bancas examinadoras (com destaque para o Instituto AOCP e Cebraspe).
- Os pontos fortes do acervo são expressivos: a vasta maioria dos textos foi integralmente reescrita com exemplos autorais próprios, livrando-se de remissões e dependências do material-base. As explicações priorizam a ordem canônica do aprendizado (o que é → como funciona → exemplos práticos → exceções e falsos cognatos → armadilhas de banca → esquemas visuais em tabelas e árvores Mermaid). As seções de tempos verbais e conectivos apresentam sistematizações didáticas de alto nível pedagógico, com diagramação fluida e regras claras de memorização.
- Não foram encontrados erros gramaticais ou de conteúdo teórico na língua inglesa nas 33 seções: conjugações, tempos verbais, regras de acentuação gráfica/ortográfica de particípios e gerúndios, classificações morfossintáticas e distinções semânticas estão rigorosamente corretas em consonância com as gramáticas de referência (Swan, Cambridge Grammar of English e British Council LearnEnglish).
- O diagnóstico crítico revelou dois problemas graves de **incoerência de fixação** decorrentes da migração de volumes antigos:
  1. `lingua-inglesa/funcoes-comunicativas-registro`: o arquivo `.fixacao.json` contém 3 questões que tratam exclusivamente de prefixos e sufixos (duplicando a questão `tec_520270` da seção `afixos` e inserindo duas inéditas sobre `mis-` e `-less`), deixando a seção com zero questões sobre funções da linguagem, registro formal/informal ou variação linguística.
  2. `lingua-inglesa/perfect-continuous`: o arquivo `.fixacao.json` contém 3 questões herdadas do complemento genérico `c01/s01` que abordam voz passiva, primeira condicional, terceira condicional e question tags, sem nenhuma questão que avalie os tempos perfeitos contínuos (*present, past e future perfect continuous*).
- Além desses dois casos prioritários, registraram-se ajustes pontuais de forma e lacunas em `cognatos-falsos-cognatos` (células vazias em tabela e ausência de palavras frequentes em prova como *novel* e *resume*), em `afixos` (duplicação de frase em alerta e omissão teórica de *priceless* vs. *worthless* cobrado no teste), em `verbos-auxiliares` (redundância desnecessária de 60 linhas de *phrasal verbs*) e em `adjetivos-comparativo-superlativo` (colagem de fragmentos contextuais de questões antigas no corpo da teoria).

---

## Leitura, interpretação e vocabulário (`lingua-inglesa/leitura-e-vocabulario`)

### Estratégias de leitura e interpretação de textos — `lingua-inglesa/estrategias-leitura`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 96)
- **Erros de conteúdo**: Nenhum. Conceitos de leitura instrumental, processos *top-down* e *bottom-up*, ordem SVO, *skimming*, *scanning*, inferência lexical, paráfrase e movimentos retóricos conferidos com precisão.
- **Lacunas**: Nenhuma para o perfil do edital geral:1. O acréscimo da tabela de gêneros discursivos (*news report, instructions, advertisement, opinion piece, abstract, correspondence*) supriu integralmente a exigência do concurso.
- **Didática**: Excelente progressão (o que se sabe antes de ler → âncora do verbo na frase SVO → matriz comparativa skimming/scanning/inferência → palavras de articulação lógica → roteiro prático de 5 passos → texto modelo guiado com aplicação direta).
- **Como eu explicaria**: Manteria a estrutura atual e reforçaria o "Semáforo da Leitura em Prova":
  - *Sinal Verde (Skimming inicial - 30s)*: ler título, subtítulo e primeira linha dos parágrafos para captar a ideia central (*gist*);
  - *Sinal Amarelo (Comando da questão)*: ler a pergunta antes do texto completo, sublinhando substantivos, números e datas que servirão de alvo;
  - *Sinal Vermelho (Scanning e Pente-Fino)*: varrer o parágrafo-alvo e pausar nas palavras de ressalva (*may, alleged, but, unless, only*). Fonte: British Council LearnEnglish (TeachingEnglish Reading Skills).
- **Forma**: Redação impecável, frases curtas, tabelas comparativas bem diagramadas e quadros de alerta contextualizados (`[!atencao]`, `[!bizu]`, `[!pegadinha]`).
- **Fixação**: 3 questões reais do Instituto AOCP comentadas alternativa por alternativa (`tec_2568111`, `tec_2566988`, `tec_1226695`). Gabaritos plenamente corretos.
- **Sugestão de ação**: MANTER.

### Cognatos e falsos cognatos — `lingua-inglesa/cognatos-falsos-cognatos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 96)
- **Erros de conteúdo**: Nenhum. As traduções e os equivalentes em inglês estão perfeitamente corretos.
- **Lacunas**: Ausência nas tabelas teóricas de pares clássicos de altíssima incidência nas bancas AOCP e Cebraspe:
  1. *Novel* (romance literário) × *Novela* de TV (*soap opera*), que aparece na própria questão 3 da fixação (`mentoria_mcn_lingua-inglesa_003_915529`), mas não consta no texto;
  2. *Resume* (retomar) / *Résumé* (currículo) × *Resumir* (*to summarize*), também na fixação mas ausente do texto;
  3. *Notice* (notar, perceber; aviso) × *Notícia* (*news*);
  4. *Preservative* (conservante químico de alimentos) × *Preservativo* (*condom*);
  5. *Intend* (pretender) vs. *Pretend* (fingir) — mencionado, mas merece destaque visual reforçado.
- **Didática**: A divisão por campos semânticos (verbos, pessoas/lugares, documentos/objetos, qualidades/ideias e cognatos parciais) é extremamente funcional.
- **Como eu explicaria**: Organizaria os termos pelo "Método dos 3 Grupos de Risco":
  - *Grupo 1: Trap Total (Parece mas nunca é)*: *actually* (na verdade), *pretend* (fingir), *attend* (comparecer), *parents* (pais), *sensible* (sensato);
  - *Grupo 2: Trap Parcial (O contexto decide)*: *application* (aplicação ou inscrição), *argument* (argumento ou bate-boca/discussão), *interest* (interesse ou juros bancários);
  - *Grupo 3: True Friends Vitais*: termos com sufixos regulares (-tion = -ção, -ty = -dade, -ous = -oso).
  Fonte: Cambridge Dictionary (False Friends in English).
- **Forma**: Ajuste necessário em tabelas: na tabela de Pessoas e Lugares (linha 79), o item `relative` tem a terceira coluna ("O sentido imaginado se diz") em branco; na tabela de Documentos (linha 101), `interest` também tem a terceira coluna vazia; e na linha 65, o item `push` usa redação anômala ("*pull* é puxar") diferente do padrão da tabela.
- **Fixação**: 3 questões inéditas MentorIA aprovadas (`mentoria_mcn_lingua-inglesa_001_497b22`, `mentoria_mcn_lingua-inglesa_002_669c1c`, `mentoria_mcn_lingua-inglesa_003_915529`). Comentários minuciosos.
- **Sugestão de ação**: AJUSTES PONTUAIS (completar as células vazias das tabelas e incluir *novel*, *resume* e *notice*).

### Textos não verbais e fatores pragmáticos — `lingua-inglesa/textos-nao-verbais-pragmatica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 96)
- **Erros de conteúdo**: Nenhum. Conceituação impecável de multimodalidade, fatores pragmáticos (*speaker meaning*), atos de fala indiretos, ironia, sarcasmo, trocadilhos (*puns*), paráfrase, citação, paródia e estilização.
- **Lacunas**: Nenhuma.
- **Didática**: Brilhante abordagem. Como provas impressas trazem tirinhas, charges e infográficos, a seção ensina um roteiro visual em 4 etapas (título/legenda → descrição objetiva da imagem → relação de confirmação/choque → intenção do emissor). O caso prático com análise de 4 gêneros (placa, cartaz de campanha, tirinha e gráfico) prepara o candidato para qualquer questão de prova.
- **Como eu explicaria**: Manteria a abordagem e acrescentaria o alerta do "Desfecho da Tirinha (*The Punchline Rule*)": em tirinhas de 3 ou 4 quadros (*comic strips*), a informação determinante para a questão de prova está quase invariavelmente no último quadro, que quebra a expectativa lógica construída nos quadros anteriores por meio de um contraste irônico entre fala e expressão facial. Fonte: Cambridge Grammar of English e British Council LearnEnglish.
- **Forma**: Estruturação exemplar, quadros de aviso e resumo claros.
- **Fixação**: 1 questão AOCP (`tec_3571056` sobre expressão figurada e contexto) e 2 inéditas com avisos e pedidos indiretos (`mentoria_mcn_lingua-inglesa_007_35afd1`, `mentoria_mcn_lingua-inglesa_008_882b06`). Gabaritos e comentários corretos.
- **Sugestão de ação**: MANTER.

### Prefixos e sufixos — `lingua-inglesa/afixos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. As regras de alteração semântica por prefixação e transposição gramatical por sufixação estão corretas.
- **Lacunas**:
  1. Omissão da pegadinha clássica *priceless* vs. *worthless*: a questão 3 da fixação (`mentoria_mcn_lingua-inglesa_192_6ec15c`) explora exatamente que *priceless* não significa "sem preço/sem valor", mas sim "inestimável/de valor incalculável" (antônimo prático de *worthless* = sem valor/inútil). Essa distinção indispensável não foi abordada no tópico do sufixo *-less* do texto teórico.
  2. Ausência de uma tabela sistemática de sufixos formadores de classes gramaticais: formadores de substantivos (-ment, -tion/-sion, -ity, -ship, -hood, -ance/-ence), formadores de adjetivos (-able/-ible, -al, -ous, -y, -ic, -ive) e formadores de verbos (-ize/-ise, -en, -ify).
- **Didática**: O diagrama Mermaid da família morfológica de *photograph* (*photographer, photographic, photography, photographically*) e a explicação dos 3 papéis sintáticos de *-ing* são pontos altos de clareza didática.
- **Como eu explicaria**: Criaria a "Bússola dos Afixos em Prova":
  - *Prefixo = Muda o Sentido (a classe quase nunca muda)*: *happy* (adj) → *unhappy* (adj); *connect* (verbo) → *disconnect* (verbo);
  - *Sufixo = Muda a Classe Gramatical (transposição sintática)*: *dark* (adj) + *-ness* → *darkness* (substantivo); *danger* (subst) + *-ous* → *dangerous* (adj); *wide* (adj) + *-en* → *widen* (verbo);
  - *Quadro Especial de Pegadinhas*: *priceless* (inestimável) vs. *worthless* (inútil); *childish* (infantil/pejorativo) vs. *childlike* (ingênuo/puro). Fonte: Michael Swan, *Practical English Usage* (Oxford) e Cambridge Grammar.
- **Forma**: No quadro `[!pegadinha]` (linha 94), há repetição literal da mesma frase duas vezes no parágrafo: *"Nem todo vocábulo em \*-ful\* possui par em \*-less\*"*.
- **Fixação**: 3 questões sólidas (`tec_520270`, `mentoria_mcn_lingua-inglesa_188_6b4925`, `mentoria_mcn_lingua-inglesa_192_6ec15c`). Comentários minuciosos.
- **Sugestão de ação**: AJUSTES PONTUAIS (remover frase duplicada e incluir a pegadinha *priceless* vs. *worthless* e a tabela de sufixos de transposição).

### Funções comunicativas, registro e variação linguística — `lingua-inglesa/funcoes-comunicativas-registro`
- Nota: 2 · Prioridade: ALTA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: No texto teórico, nenhum. O texto explica com excelência o modelo de Roman Jakobson (referencial, conativa, emotiva, fática, metalinguística e poética), os registros formal e informal e os quatro eixos de variação (diatópica, diacrônica, diastrática e diafásica).
- **Lacunas**: Nenhuma na teoria.
- **Didática**: A teoria é concisa, direta e muito bem esquematizada em tabelas e diagrama Mermaid.
- **Como eu explicaria**: A distinção entre as funções da linguagem fica cristalina com o "Esquema dos Seis Elementos da Comunicação":
  - Foco no Emissor → Emotiva (*I feel, I believe*);
  - Foco no Receptor → Conativa/Apelativa (Imperativos, *Please, verify*);
  - Foco no Assunto/Contexto → Referencial (Dados, manuais, notícias neutras);
  - Foco no Canal → Fática (*Can you hear me? Hello?*);
  - Foco no Código → Metalinguística (*'Noun' means...*);
  - Foco na Mensagem → Poética (Rimas, trocadilhos, estética).
  Fonte: Roman Jakobson, *Linguística e Comunicação* (Cultrix).
- **Forma**: Sem desvios formais no texto.
- **Fixação**: **ERRO CRÍTICO DE FIXAÇÃO**. O arquivo `funcoes-comunicativas-registro.fixacao.json` está 100% desconectado do conteúdo da seção:
  - Questão 1 (`tec_520270`): avalia sufixos adjetivadores `-al` e `-ous` em *fundamental* e *miraculous* (duplicada da seção `afixos`!);
  - Questão 2 (`mentoria_mcn_lingua-inglesa_041_55e988`): avalia prefixo `mis-` em *misunderstand* (questão de `afixos`!);
  - Questão 3 (`mentoria_mcn_lingua-inglesa_043_d5abbc`): avalia sufixo privativo `-less` em *fearless* (questão de `afixos`!).
  NENHUMA questão avalia funções comunicativas, funções da linguagem, registro formal/informal ou variação linguística britânica/americana. As 3 questões precisam ser substituídas por itens correspondentes ao tema.
- **Sugestão de ação**: REESCREVER PARTE (manter o texto teórico e substituir integralmente as questões da fixação).

### Expressões idiomáticas — `lingua-inglesa/expressoes-idiomaticas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Todas as dezenas de *idioms* e provérbios foram conferidos com os dicionários Cambridge e Oxford Idioms. Correção prévia de *a slap on the wrist* (pena branda) mantida com exatidão.
- **Lacunas**: Nenhuma. Cobertura excepcional de expressões operacionais de carga e esforço (*a lot on my plate, burn the midnight oil*), dilemas (*between a rock and a hard place, catch-22*), custos e tempo (*an arm and a leg, once in a blue moon*), armadilhas semânticas (*break a leg, face the music, pull someone's leg, a lame duck*) e tabela de provérbios com equivalentes tradicionais do português (*Every cloud has a silver lining, The early bird catches the worm, It takes two to tango, Don't cry over spilled milk*).
- **Didática**: Impecável. Diferenciação nítida entre *idiom* (expressão fixa de sentido figurado), *slang* (gíria efêmera de grupo) e *proverb* (conselho moral completo). Roteiro de 4 passos para inferência contextual de expressões desconhecidas.
- **Como eu explicaria**: Ensinaria a "Regra da Imagem Mental Absurda": se ao traduzir ao pé da letra surgir uma cena física bizarra ou impossível (*chover gatos e cães, quebrar a perna de alguém para desejar sucesso, pagar com um braço e uma perna, elefante na loja de porcelana*), acione o alerta imediato: trata-se de um *idiom*. O sentido real sempre estará no campo figurado abstrato (intensidade, boa sorte, custo exorbitante, pessoa desastrada). Fonte: Cambridge International Dictionary of Idioms.
- **Forma**: Excelente diagramação, tabelas temáticas limpas.
- **Fixação**: 3 questões pertinentes comentadas com clareza (`tec_1152433` sobre *give it to me straight*, `mentoria_mcn_lingua-inglesa_082_dbb9a2` sobre *under the weather*, `mentoria_mcn_lingua-inglesa_083_3382b9` sobre *spill the beans*). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

### Phrasal verbs — `lingua-inglesa/phrasal-verbs`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. As distinções entre verbos transitivos/intransitivos, separáveis, preposicionais inseparáveis e de três partes (*phrasal-prepositional verbs*) foram conferidas com o Cambridge Grammar.
- **Lacunas**: Nenhuma. Todas as combinações de alto rendimento (*call off, put out, look into, carry out, come up with, run out of, get away with, put up with, look forward to*) estão exemplificadas com seus equivalentes formais latinos de prova.
- **Didática**: A regra do pronome no meio nos verbos separáveis (*Turn it off*, nunca *\*Turn off it*) é tratada como ponto focal. Diagrama Mermaid de tomada de decisão é perfeito para o candidato memorizar a posição do objeto.
- **Como eu explicaria**: Para consolidar a distinção de três vias:
  - *1. Separável com Substantivo*: flexível (*Turn off the radio* = *Turn the radio off*);
  - *2. Separável com Pronome (A Armadilha de Prova)*: pronome é "sanduíche" obrigatório no meio (*Turn IT off* — nunca no fim);
  - *3. Preposicional e Três Partes*: o objeto (seja substantivo ou pronome) fica sempre colado no final, após a preposição (*look into it, put up with him, look forward to meeting you*). Fonte: British Council LearnEnglish (Phrasal verbs and multi-word verbs).
- **Forma**: Redação limpa e didática.
- **Fixação**: 3 questões sólidas (`tec_520275` da banca AOCP sobre *turns out*, `mentoria_mcn_lingua-inglesa_047_950aa5` sobre *call off*, `mentoria_mcn_lingua-inglesa_117_1d1a1c` sobre *run out of*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Conjunções e marcadores do discurso — `lingua-inglesa/conjuncoes-marcadores-discurso`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Conjunções coordenativas (FANBOYS), subordinadas adverbiais, correlativas com inversão sintática (*Not only did she pass...*), contraste entre conjunção e preposição (*because* vs. *because of*; *although* vs. *despite*) e marcadores discursivos conferidos com a norma culta.
- **Lacunas**: Nenhuma. Trata-se de uma das seções mais completas e estratégicas do acervo de língua inglesa (259 linhas de teoria).
- **Didática**: Riquíssima em diagramas conceituais Mermaid e tabelas de consulta rápida com relações lógicas e estruturas subsequentes exigidas (oração completa vs. sintagma nominal com verbo em *-ing*).
- **Como eu explicaria**: Ensinaria o "Maciço do Contraste":
  - *Com Sujeito + Verbo (Conjunção)*: *Although, Even though, Though, Whereas* + Oração;
  - *Com Nome ou Gerúndio (Preposição)*: *Despite, In spite of* + Substantivo / *-ing* (NUNCA existe *\*despite of*);
  - *Com Vírgula / Ponto e Vírgula (Advérbio de Transição)*: *However, Nevertheless, Nonetheless, Therefore*. Fonte: Cambridge Grammar of English e Michael Swan.
- **Forma**: Excelente formatação e estilo.
- **Fixação**: 3 questões representativas (`tec_2010540` sobre *when it comes to = regarding*, `mentoria_mcn_lingua-inglesa_179_6bd840` sobre correlação e inversão com *Not only did... but also*, `mentoria_mcn_lingua-inglesa_178_5633fc` sobre equivalência de *unless = if not*). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

---

## Classes de palavras (`lingua-inglesa/classes-de-palavras`)

### Estrutura da frase e substantivos: tipos, plural e gênero — `lingua-inglesa/estrutura-frase-substantivos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. As regras de ordem canônica SVO, quatro inversões sintáticas, contáveis vs. incontáveis, partitivos, plurais regulares, sibilantes, em *-o*, *-y*, *-f/-fe*, mutação vocálica, plurais invariáveis e formas clássicas greco-latinas estão rigorosamente corretas.
- **Lacunas**: Nenhuma. Abrange substantivos exclusivamente plurais (*scissors, trousers, police, people*), coletivos e substantivos com mudança de sentido contável/incontável (*paper, glass, iron, work, time, experience*).
- **Didática**: Ordem de explicação irrepreensível. A tabela comparativa contável vs. incontável e os diagramas Mermaid facilitam a fixação.
- **Como eu explicaria**: No tópico de contáveis e incontáveis, destacaria a "Fórmula da Água":
  - Se você não pode pedir "duas águas" sem subentender "dois copos/duas garrafas", a palavra é incontável. O mesmo vale para *information* (*two pieces of information*), *advice* (*a piece of advice*), *furniture* (*two pieces of furniture*) e *news* (sempre com verbo singular: *The news is good*).
  - Quantificadores: *Countable* = *Many / Few* (*How many?*); *Uncountable* = *Much / Little* (*How much?*). Fonte: Cambridge Grammar of English.
- **Forma**: Estrutura sólida e bem pontuada.
- **Fixação**: 3 questões bem comentadas (`tec_1376409` sobre substantivos abstratos, `mentoria_mcn_lingua-inglesa_152_de668c` sobre plurais irregulares, `mentoria_mcn_lingua-inglesa_153_807ba2` sobre concordância de incontáveis como *news*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Caso genitivo — `lingua-inglesa/caso-genitivo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Regras de apóstrofo no singular, plurais com e sem *-s*, nomes próprios terminados em *-s*, compostos, posse conjunta vs. posse separada, genitivo com tempo/lugares/organizações e distinção entre posse, contração de *is* e contração de *has*.
- **Lacunas**: Nenhuma.
- **Didática**: A leitura visual de trás para a frente (*the new teacher's desk* = a mesa do novo professor) resolve a maior dificuldade do estudante iniciante. O teste de reconhecimento das funções do *'s* é didaticamente impecável.
- **Como eu explicaria**: Usaria o "Teste do Vizinho Posterior":
  - Se após *'s* vier um substantivo que pertence ao termo anterior → **Posse (Genitivo)** (*Mary's car*);
  - Se após *'s* vier adjetivo, advérbio, preposição ou verbo em *-ing* → **Verbo IS** (*Mary's tired / Mary's working*);
  - Se após *'s* vier particípio passado (-ed ou 3ª coluna irregular) indicando ação concluída → **Verbo HAS** (*Mary's finished the task*).
  - Lembrete de ouro: *Its* (sem apóstrofo) = possessivo dele/dela para coisas; *It's* (com apóstrofo) = contração de *It is* ou *It has*. Fonte: Cambridge Grammar of English.
- **Forma**: Impecável.
- **Fixação**: 3 questões excelentes (`mentoria_mcn_lingua-inglesa_014_78a54d` sobre *children's*, `mentoria_mcn_lingua-inglesa_015_7c3de9` sobre posse conjunta *Mary and John's*, `mentoria_mcn_lingua-inglesa_160_c20c07` sobre tempo *ten minutes' walk* e padaria *chemist's*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Artigos definido, indefinidos e artigo zero — `lingua-inglesa/artigos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Regra fonética de *a* e *an* baseada no som consonantal vs. som vocálico rigorosamente exata (incluindo o som semivocálico /juː/ em *a university, a European* e o *h* mudo em *an hour, an honest man*). Casos de artigo definido *the* e artigo zero conferidos.
- **Lacunas**: Nenhuma.
- **Didática**: O fluxo Mermaid de tomada de decisão (*Referente identificável? → the; Singular contável? → a/an pelo som inicial; Plural/Incontável genérico? → artigo zero*) é perfeito.
- **Como eu explicaria**: Destacaria a regra dos "4 Cavaleiros do H Mudo":
  - Em inglês, o *H* é pronunciado com som soprado na imensa maioria das palavras (*a house, a hospital, a hero, a helicopter*).
  - Apenas 4 palavras principais têm *H* 100% mudo e exigem **AN**: *an hour* (uma hora), *an honest man* (um homem honesto), *an heir* (um herdeiro) e *an honor* (uma honra).
  - Já palavras iniciadas pela letra U com som de "you" (/juː/) pedem **A**: *a university, a uniform, a union, a unique case*. Fonte: British Council LearnEnglish.
- **Forma**: Muito bem diagramado.
- **Fixação**: 3 questões bem estruturadas (`tec_4048870` da AOCP sobre identificação dos artigos, `mentoria_mcn_lingua-inglesa_016_5cf0d2` sobre som de *hour/university*, `mentoria_mcn_lingua-inglesa_159_924833` sobre artigo zero com substantivos abstratos e nomes de países). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

### Pronomes pessoais, reflexivos, possessivos, demonstrativos e interrogativos — `lingua-inglesa/pronomes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Distinções entre pronomes retos e oblíquos, funções de *it* (anafórico e *dummy subject*), reflexivos (*myself... themselves*), funções de ênfase e autonomia (*by myself*), adjetivos possessivos vs. pronomes possessivos substantivos (*my/mine*), demonstrativos (*this/these/that/those*) e interrogativos (*who/whom/whose/what/which*) conferidos.
- **Lacunas**: Nenhuma.
- **Didática**: A diferenciação entre o adjetivo possessivo (que acompanha o nome) e o pronome possessivo substantivo (que fica sozinho substituindo o nome) é apresentada com exemplos paralelos cristalinos.
- **Como eu explicaria**: Utilizaria a "Regra do Guarda-Costas dos Possessivos":
  - O adjetivo possessivo (*my, your, his, her, its, our, their*) NUNCA anda sozinho: precisa de um substantivo "guarda-costas" logo depois (*This is my badge*);
  - O pronome possessivo (*mine, yours, his, hers, ours, theirs*) é "independente": já contém o substantivo dentro de si e nunca é seguido de nome (*This badge is mine*);
  - *Her* tem papel duplo: antes de nome é possessivo (*her locker*); após verbo ou preposição é pronome objeto (*I saw her / Talk to her*). Fonte: Cambridge Grammar of English.
- **Forma**: Excelente estruturação com tabelas completas e diagramas.
- **Fixação**: 3 questões pertinentes (`tec_1902511` da AOCP sobre antecedente anafórico de *she*, `mentoria_mcn_lingua-inglesa_162_67ce7c` sobre *by himself*, `mentoria_mcn_lingua-inglesa_165_0029bb` sobre uso formal de *whom* após preposição). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Pronomes indefinidos e dupla negação — `lingua-inglesa/pronomes-indefinidos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. Famílias de *some-*, *any-*, *no-* e *every-*, regra da não ocorrência de dupla negação, concordância verbal no singular para compostos e concordância variável de *most of, some of, all of, none of* conferidas.
- **Lacunas**: Nenhuma.
- **Didática**: O fluxo de decisão entre as famílias é direto e resolve as questões de prova com rapidez.
- **Como eu explicaria**: Ensinaria a "Balança da Negação em Inglês":
  - Em português usamos duas negações naturalmente ("Eu não vi ninguém");
  - No inglês culto padrão só cabe **uma marca negativa por oração**:
    - Ou o verbo é negativo + pronome neutro da família *any-*: *I didn't see anyone*;
    - Ou o verbo é afirmativo + pronome negativo da família *no-*: *I saw no one*.
    - Misturar as duas (*\*I didn't see no one*) é erro eliminatório em concurso.
  - Exceção de ouro para *some*: em perguntas que constituem ofertas ou pedidos cordiais esperando resposta afirmativa, usa-se *some* (*Would you like some coffee?*). Fonte: Michael Swan, *Practical English Usage*.
- **Forma**: Perfeito.
- **Fixação**: 3 questões sólidas (`mentoria_mcn_lingua-inglesa_021_be2512` sobre *isn't anybody*, `mentoria_mcn_lingua-inglesa_167_eb86b7` sobre *hardly anybody* e *none of*, `mentoria_mcn_lingua-inglesa_168_cb44d3` sobre *anything/nothing/nobody*). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

### Numerais e quantificadores — `lingua-inglesa/numerais-quantificadores`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Cardinais, ordinais irregulares, pontuação numérica inversa entre português e inglês (vírgula para milhares, ponto para decimais), quantificadores universais (*all, every, each*), determinantes duais (*both, either, neither*), e os intensificadores *too* e *enough* rigorosamente exatos.
- **Lacunas**: Nenhuma.
- **Didática**: O tratamento de *too* (intensidade excessiva impeditiva) vs. *enough* (posição pós-adjetiva obrigatória: *fast enough*, nunca *\*enough fast*) é um dos pontos altos do curso.
- **Como eu explicaria**: Fixaria a "Gangorra dos Quantificadores":
  - *Com Contáveis (Plural)*: *Many* (muitos) | *A few* (alguns / positivo) | *Few* (quase nenhum / escassez);
  - *Com Incontáveis (Singular)*: *Much* (muito) | *A little* (um pouco / positivo) | *Little* (quase nada / escassez crítica);
  - *A Regra do Enough*: antes de substantivos (*enough water*), mas sempre DEPOIS de adjetivos e advérbios (*tall enough, fast enough*). Fonte: Cambridge Grammar of English.
- **Forma**: Estruturação irrepreensível, com exercício modelo comentado de 5 passos.
- **Fixação**: 3 questões inéditas bem formuladas (`mentoria_mcn_lingua-inglesa_225_a1fd0a` sobre *little/few/a little/a few*, `mentoria_mcn_lingua-inglesa_226_7af0b2` sobre ordinais e notação numérica, `mentoria_mcn_lingua-inglesa_227_0223a1` sobre determinantes duais *both/either/neither*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Preposições — `lingua-inglesa/preposicoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Contraste *for* vs. *to*, dimensão espacial de *above* vs. *over*, pirâmide tridimensional de *in*, *on* e *at* para tempo e lugar, preposições de movimento (*into, out of, through, across, towards, along*), preposições fixas com regência de verbos em *-ing* e restrições sintáticas de *despite* vs. *in spite of*.
- **Lacunas**: Nenhuma.
- **Didática**: A hierarquia geométrica de *in* (geral/amplo/volume), *on* (superfície/vias/dias) e *at* (ponto exato/endereço com número/horas) resolve com extrema elegância a maior fonte de erros em provas de concurso.
- **Como eu explicaria**: Apresentaria a "Pirâmide In-On-At":
  - *Topo Pontual (AT)*: o ponto mais específico no relógio e no mapa (*at 8:00 a.m., at noon, at the bus stop, at 45 Elm Street*);
  - *Meio Linear/Superficial (ON)*: superfícies, ruas e dias com nome (*on the table, on Main Street, on Monday, on July 4th*);
  - *Base Ampla/Espacial (IN)*: dentro de um espaço tridimensional, cidades, países, meses e anos (*in the car, in Recife, in Brazil, in September, in 2026*).
  - Regra de ouro da concessão: use *despite* (sem *of*) ou *in spite of* (três palavras); JAMAIS escreva *\*despite of*. Fonte: British Council LearnEnglish.
- **Forma**: Muito bem formatado.
- **Fixação**: 3 questões completas (`mentoria_mcn_lingua-inglesa_172_6d52bb` sobre *in spite of, on the second floor, arrived at, on time*, `mentoria_mcn_lingua-inglesa_173_c46160` sobre *over* cobrindo paciente vs. *above*, `mentoria_mcn_lingua-inglesa_175_f29238` sobre *despite the fact that* e *on foot*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Adjetivos e graus comparativo e superlativo — `lingua-inglesa/adjetivos-comparativo-superlativo`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: ALTA (nota 96)
- **Erros de conteúdo**: Nenhum. Invariabilidade de gênero e número dos adjetivos, posições atributiva e predicativa, substantivos funcionando como modificadores adjetivos no singular (*shoe store*), substantivação coletiva com *the* e verbo no plural (*the homeless are*), particípios ativos em *-ing* vs. reativos em *-ed*, comparativos de igualdade, inferioridade e superioridade (-er than / more than), superlativos (the -est / the most) e formas irregulares (*good/better/best, bad/worse/worst, far/farther/further*).
- **Lacunas**: Nenhuma.
- **Didática**: A teoria gramatical é muito clara, mas a redação sofre em pontos específicos por costuras artificiais com exemplos oriundos de questões de prova antigas descontextualizadas (linhas 127 e 133: diálogo de pinguim adulto com filhote; linha 171: notícia de apartamento distante do metrô em Manhattan; linha 209: parágrafo isolado sobre IA da OpenAI e o vocábulo *stilted/contrived*). Esses fragmentos soam estranhos em um texto teórico unificado e devem ser polidos.
- **Como eu explicaria**: Organizaria a regra pela "Divisão Silábica 1 vs. 3":
  - *Adjetivos Curtos (1 sílaba ou 2 terminados em -y)*: recebem sufixo. Comparativo: *cold → colder than*; *busy → busier than*. Superlativo: *the coldest, the busiest*;
  - *Adjetivos Longos (3 ou mais sílabas)*: usam palavras auxiliares antes. Comparativo: *more expensive than*. Superlativo: *the most expensive*;
  - *Particípios Emocionais*: *-ing* é a causa ativa que gera a sensação (*an exhausting shift* = um plantão exaustivo); *-ed* é o estado psicológico sofrido pelo receptor (*an exhausted firefighter* = um bombeiro exausto). Fonte: Michael Swan, *Practical English Usage*.
- **Forma**: Polir os parágrafos com resquícios de enunciados de prova antigos nas linhas 127, 133, 171 e 209.
- **Fixação**: Bateria exemplar de 5 questões reais da AOCP (`tec_1902505` sobre *as... as*, `tec_520269` sobre *higher/lower*, `tec_4048845` sobre *healthier*, `tec_2523866` sobre *kinder / more empathetic / socially*, `tec_1152449` sobre *higher = greater*). Comentários impecáveis.
- **Sugestão de ação**: AJUSTES PONTUAIS (suavizar frases soltas de enunciados antigos no corpo do texto teórico).

### Advérbios — `lingua-inglesa/adverbios`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. Modificação de verbos, adjetivos, outros advérbios e frases inteiras (*sentence adverbs*), classes semânticas, distinção *hard* vs. *hardly*, *every day* vs. *everyday*, adjetivos terminados em *-ly* (*friendly, lively, deadly*), uso de *pretty* como intensidade, inversão sintática provocada por advérbios restritivos (*Rarely does he...*) e funções de *adjuncts, disjuncts e conjuncts*.
- **Lacunas**: Nenhuma.
- **Didática**: A seção atende tanto às cobranças operacionais de identificação mórfica quanto a itens de nível superior sobre papéis sintáticos (*disjuncts* expressando avaliação do falante com vírgula).
- **Como eu explicaria**: Destacaria o "Par Perigoso":
  - *Hard*: adjetivo (árduo) e advérbio de modo (com afinco): *He works hard* (trabalha muito);
  - *Hardly*: advérbio de restrição/frequência negativa ("quase não"): *He hardly works* (quase não trabalha);
  - *Every day* (separado) = advérbio de frequência ("todos os dias"): *I study every day*;
  - *Everyday* (junto) = adjetivo ("cotidiano/rotineiro"): *everyday problems*. Fonte: Cambridge Grammar of English e British Council LearnEnglish.
- **Forma**: Estruturação impecável, diagramas Mermaid bem desenhados.
- **Fixação**: 3 questões de identificação mórfica e sintática de advérbios da banca AOCP (`tec_4048891`, `tec_1419178`, `tec_520271`). Comentários minuciosos.
- **Sugestão de ação**: MANTER.

---

## Verbos e tempos verbais (`lingua-inglesa/verbos`)

### Verbos auxiliares: to be, to do e to have — `lingua-inglesa/verbos-auxiliares`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: ALTA (nota 97)
- **Erros de conteúdo**: Nenhum. Conjugações de *be* no presente e passado, formas de *do/does/did*, formas de *have/has/had*, construções enfáticas (*I do trust him*), inversão de perguntas sobre o sujeito sem *do*, contração informal *ain't* e papéis estruturais corretos.
- **Lacunas**: Nenhuma.
- **Didática**: A explicação da dupla função (verbo principal vs. verbo auxiliar) é excelente. No entanto, há redundância interna expressiva: as linhas 88 a 146 dedicam cerca de 60 linhas a listas genéricas de *phrasal verbs*, matéria que já possui uma seção autônoma de 182 linhas no Tema 1 (`phrasal-verbs.md`).
- **Como eu explicaria**: Focaria no "Papel do Auxiliar como Camareiro da Frase":
  - O verbo auxiliar não traz o significado central da ação; ele faz o trabalho pesado de carregar o tempo, a pessoa, a marca de negação (*not*) e a inversão interrogativa.
  - O verbo principal fica livre na forma base: *Did she call?* (e nunca *\*Did she called?*).
  - Com *to be*, o próprio verbo faz tudo sozinho: dispensa *do/does/did* (*Is he here?* e nunca *\*Does he is here?*). Fonte: British Council LearnEnglish.
- **Forma**: Reduzir a tabela repetitiva de *phrasal verbs* que desvia o foco do assunto central dos três auxiliares primários.
- **Fixação**: 4 questões sólidas (`tec_1453953` da AOCP sobre identificação de tempos verbais passados, `mentoria_mcn_lingua-inglesa_049_f5de27` sobre *Where were you*, `mentoria_mcn_lingua-inglesa_122_91b038` sobre forma base após *did*, `mentoria_mcn_lingua-inglesa_124_b732e9` sobre a contração coloquial *ain't*). Gabaritos corretos.
- **Sugestão de ação**: AJUSTES PONTUAIS (enxugar o trecho sobre phrasal verbs gerais mantendo o foco exclusivo nos auxiliares *be, do, have*).

### Present simple — `lingua-inglesa/present-simple`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. Usos (hábitos, verdades universais, estados permanentes, horários fixos de tabela), regras ortográficas de 3ª pessoa do singular (-s, -es, -ies, has), posicionamento de advérbios de frequência, formas com *be* e *there be*, e uso dos auxiliares *do/does/don't/doesn't*.
- **Lacunas**: Nenhuma.
- **Didática**: Excelente. Desfaz o mito frequente de que o *present simple* indica ações ocorrendo no instante da fala (função do *present continuous*).
- **Como eu explicaria**: Usaria a regra do "S de Exclusividade da 3ª Pessoa":
  - Em orações afirmativas, o *-s* só surge se o sujeito for singular de 3ª pessoa (*he, she, it* ou nome equivalente).
  - Em perguntas e negativas, o auxiliar *does / doesn't* já "roubou" o *-s*, de modo que o verbo principal OBRIGATORIAMENTE volta à forma base nua: *Does she work?* (nunca *\*Does she works?*); *He doesn't work* (nunca *\*He doesn't works*). Fonte: British Council LearnEnglish.
- **Forma**: Texto claro, parágrafos curtos, boa dosagem de tabelas.
- **Fixação**: 3 questões pertinentes (`mentoria_mcn_lingua-inglesa_054_277f2f` sobre verdades gerais, `mentoria_mcn_lingua-inglesa_125_b1aa52` sobre posição de advérbio de frequência, `mentoria_mcn_lingua-inglesa_194_edb052` sobre concordância de *does test / check / poses*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Past simple: verbos regulares e irregulares — `lingua-inglesa/past-simple`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Marcação de tempo definido encerrado, regras do sufixo regular *-ed*, fonética das desinências (/t/, /d/, /ɪd/), agrupamento didático dos irregulares por padrão fonético, uso do auxiliar *did/didn't*, perguntas de sujeito sem *did* e a locução habitual *used to*.
- **Lacunas**: Nenhuma.
- **Didática**: O agrupamento dos verbos irregulares por padrões de transformação (invariáveis *cut/hit/put*, alteração vocálica para *a*, alteração para *o*, finais em *-ought/-aught*, terminados em *-ew*, e pares que se confundem como *fall/feel, lie/lay, rise/raise, find/found*) é de um valor pedagógico extraordinário.
- **Como eu explicaria**: Reforçaria o contraste dos "Pares Gêmeos Perigosos":
  - *Fall (cair)* → passado *fell* | *Feel (sentir)* → passado *felt*;
  - *Lie (deitar-se)* → passado *lay* | *Lay (colocar algo)* → passado *laid* | *Lie (mentir - regular)* → passado *lied*;
  - *Rise (subir sozinho)* → passado *rose* | *Raise (erguer algo - regular)* → passado *raised*;
  - *Find (encontrar)* → passado *found* | *Found (fundar uma instituição - regular)* → passado *founded*. Fonte: Michael Swan, *Practical English Usage*.
- **Forma**: Impecável.
- **Fixação**: 3 questões excelentes (`tec_1376645` da AOCP sobre passados irregulares de *know, bring, begin, do*, `mentoria_mcn_lingua-inglesa_197_559097` sobre *did stand / occurred / was / didn't see*, `mentoria_mcn_lingua-inglesa_199_1b5087` sobre a perda do *d* em *did use to*). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

### Future simple: will e going to — `lingua-inglesa/future-simple`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. Contraste entre decisões espontâneas (*will*), previsões subjetivas, promessas, convites e ordens vs. intenções prévias e previsões com evidência empírica no presente (*be going to*), uso de *shall*, e orações temporais com *if/when* no presente com sentido futuro.
- **Lacunas**: Nenhuma.
- **Didática**: O fluxograma Mermaid de escolha da forma de futuro resolve qualquer dilema em prova com rapidez.
- **Como eu explicaria**: Ensinaria o "Teste do Telefone vs. da Mala":
  - O telefone toca de repente: você decide agora → *I'll answer it* (*will* = decisão no calor do momento);
  - As malas já estão prontas no quarto com as passagens compradas: você decidiu antes → *I am going to travel* (*going to* = plano consolidado);
  - Céu preto com trovões imediatos: você vê a prova com seus próprios olhos → *It is going to rain* (*going to* = evidência presente). Fonte: British Council LearnEnglish.
- **Forma**: Clara e fluida.
- **Fixação**: 3 questões sólidas (`mentoria_mcn_lingua-inglesa_057_6c1038` sobre evidência com *is going to rain*, `mentoria_mcn_lingua-inglesa_128_bd3ea9` sobre decisão imediata com *I'll answer*, `mentoria_mcn_lingua-inglesa_203_b16b47` sobre pergunta com *be going to* dispensando *does*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Tempos contínuos: present, past e future continuous — `lingua-inglesa/continuous-tenses`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 86)
- **Erros de conteúdo**: Nenhum. Estrutura nuclear *be + -ing*, regras ortográficas do gerúndio (queda do *e* mudo, *ie* virando *y*, dobra de CVC tônico), presente contínuo para fatos simultâneos e compromissos futuros, passado contínuo interrompido por ação pontual (*was doing when something happened*), futuro contínuo (*will be doing*), e a lista de verbos de estado (*stative verbs*).
- **Lacunas**: Nenhuma.
- **Didática**: A tabela de verbos que mudam de sentido conforme o uso (estado simples vs. ação deliberada em andamento: *have* posse vs. refeição; *think* opinião vs. reflexão; *taste* sabor vs. provar) protege o candidato contra uma das pegadinhas mais sofisticadas das bancas.
- **Como eu explicaria**: No encontro do passado contínuo com o passado simples, usaria a metáfora do "Filme e do Trovão":
  - A ação longa em andamento é o filme que estava rodando na fita → **Past Continuous** (*I was taking a shower...*);
  - O fato súbito que corta ou interrompe a cena é o trovão → **Past Simple** (*...when the lights went out*).
  - Conectivos: *While* puxa a ação contínua (*While I was showering...*); *When* puxa a interrupção (*...when the lights failed*). Fonte: Cambridge Grammar of English.
- **Forma**: Muito bem esquematizado.
- **Fixação**: 3 questões consistentes (`mentoria_mcn_lingua-inglesa_068_df63fc` sobre ortografia de *stopping/opening/making*, `mentoria_mcn_lingua-inglesa_204_71cf72` sobre tempos contínuos no passado e futuro, `mentoria_mcn_lingua-inglesa_205_3e4d60` sobre *is tasting* ação vs. *tastes* estado). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Tempos perfeitos: present, past e future perfect — `lingua-inglesa/perfect-tenses`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. *Present perfect* (passado ligado ao presente, ações iniciadas no passado que continuam, experiências de vida, notícias recentes), advérbios marcadores (*since, for, just, already, yet, ever, never, so far*), diferença entre *been* e *gone*, *past perfect* (anterioridade estrita no passado), e *future perfect* (conclusão antes de marco temporal com *by*).
- **Lacunas**: Nenhuma.
- **Didática**: A linha do tempo gráfica Mermaid do *past perfect* como o "passado do passado" (*had left* anterior a *arrived*) dissipa qualquer dúvida de interpretação.
- **Como eu explicaria**: Para consolidar a tríade perfeita:
  - *Present Perfect (have/has + pp)*: a ponte entre passado e presente. Proibido usar com data encerrada no passado (*yesterday, in 2020, two days ago* pedem passado simples!);
  - *Past Perfect (had + pp)*: a ação que aconteceu ANTES de outro passado já citado. O acontecimento nº 1 leva *had*; o acontecimento nº 2 leva o passado simples;
  - *Future Perfect (will have + pp)*: o prazo final. Quase sempre acompanhado de *BY* (*By next year, I will have graduated* = até o ano que vem, terei me formado). Fonte: British Council LearnEnglish.
- **Forma**: Diagramação clara e objetiva.
- **Fixação**: 4 questões de alto nível (`tec_1902506` da AOCP identificando frase com *have* pleno no presente simples vs. tempos perfeitos, `mentoria_mcn_lingua-inglesa_209_8de32d` sobre *had served / had already saved*, `mentoria_mcn_lingua-inglesa_210_3bc349` sobre *will have been leading / will have completed*, `mentoria_mcn_lingua-inglesa_212_edf361` sobre anterioridade com *had evacuated*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Tempos perfeitos contínuos — `lingua-inglesa/perfect-continuous`
- Nota: 2 · Prioridade: ALTA · Importância no edital: ALTA (nota 99)
- **Erros de conteúdo**: No texto teórico, nenhum. Estruturas *have/has been + -ing*, *had been + -ing* e *will have been + -ing*, contraste fundamental entre tempo simples (foco no resultado/quantidade) e tempo contínuo (foco no processo/duração), restrição dos verbos de estado, e o quadro-resumo dos 12 tempos verbais com o verbo *work* estão impecáveis.
- **Lacunas**: Nenhuma no texto.
- **Didática**: A tabela comparativa dos 12 tempos verbais conjugados na afirmativa, negativa e interrogativa com o mesmo verbo (*work*) é um patrimônio didático inestimável para revisão de véspera.
- **Como eu explicaria**: Ensinaria o "Dilema do Pintor de Paredes":
  - Se você quer mostrar o resultado das paredes prontas e pintadas → **Present Perfect Simple** (*I have painted three rooms today*);
  - Se você quer justificar por que está coberto de tinta, cansado e suado pelo esforço do processo → **Present Perfect Continuous** (*I have been painting rooms all day*).
  - Regra das perguntas: *How many?* pede o simples; *How long?* pede o contínuo. Fonte: British Council LearnEnglish e Michael Swan.
- **Forma**: Texto limpo, tabelas bem estruturadas.
- **Fixação**: **ERRO CRÍTICO DE FIXAÇÃO**. O arquivo `perfect-continuous.fixacao.json` está 100% desconectado do conteúdo da seção. As 3 questões foram herdadas do capítulo complementar genérico `lingua-inglesa/c01/s01` sem curadoria temática:
  - Questão 1 (`tec_2568098`): assertivas sobre voz passiva (*was designed*), conjunção temporal (*when*), concessão (*though*) e primeira condicional;
  - Questão 2 (`mentoria_mcn_lingua-inglesa_101_6d97f2`): terceira condicional (*Third Conditional*: *If they had left... would have caught*);
  - Questão 3 (`mentoria_mcn_lingua-inglesa_104_6c603e`): *question tag* com *Let's* (*shall we?*).
  NENHUMA das 3 questões avalia tempos perfeitos contínuos. É imperativo substituir as 3 questões por itens que cobrem *present, past ou future perfect continuous*.
- **Sugestão de ação**: REESCREVER PARTE (manter o excelente texto teórico e substituir integralmente a bateria de fixação).

### Verbos modais — `lingua-inglesa/verbos-modais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 99)
- **Erros de conteúdo**: Nenhum. Propriedades universais dos modais (sem *-s*, sem *to*, inversão na pergunta, negativa com *not*), *must* como obrigação e dedução afirmativa, *can't* como dedução negativa (impossibilidade), *mustn't* (proibição estrita) vs. *don't have to* (ausência de obrigação), modais de habilidade/permissão (*can, could, may*), modais de possibilidade (*may, might, could*), conselho (*should, ought to, had better*), semimodais (*need, dare*), e modais no passado (*modal + have + particípio*).
- **Lacunas**: Nenhuma. Seção completíssima e profunda (288 linhas).
- **Didática**: O contraste entre *mustn't* (proibido) e *don't have to* (opcional/dispensável) e a explicação de que *mustn't* NÃO é dedução negativa (que exige *can't*) abordam as duas maiores pegadinhas de modais em concursos.
- **Como eu explicaria**: Construiria a "Tabela da Certeza e da Lei":
  - *No Campo da Dedução*: Quase certeza que sim = *MUST* (*He must be rich*); Talvez sim, talvez não = *MAY / MIGHT / COULD* (*He may be rich*); Impossível / Quase certeza que não = *CAN'T* (*He can't be rich* — NUNCA use *\*mustn't* aqui);
  - *No Campo da Obrigação*: É proibido por lei = *MUSTN'T* (*You mustn't park here*); É obrigatório = *MUST / HAVE TO*; É opcional / você não precisa = *DON'T HAVE TO* (*You don't have to pay today*);
  - *No Passado*: *Should have + pp* = "devia ter feito e não fez" (arrependimento/crítica). Fonte: Cambridge Grammar of English e British Council LearnEnglish.
- **Forma**: Impecável. Diagrama Mermaid de intenção muito claro.
- **Fixação**: Bateria de 4 questões reais da banca AOCP (`tec_3596189` sobre *can = may* em possibilidade, `tec_2568106` sobre equivalência de *may* e *might*, `tec_1902514` sobre *should* como conselho, `tec_1419191` sobre *must* como obrigação de descartar palavras). Comentários excelentes e precisos.
- **Sugestão de ação**: MANTER.

### Voz passiva e estruturas causativas — `lingua-inglesa/voz-passiva`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. Transposição canônica ativa/passiva mantendo o tempo com *be*, tabela completa de transposição em 14 tempos e formas modais, emprego de *by* (agente) vs. *with* (instrumento), verbos com duplo objeto (*Ana was given a medal*), passivas impessoais (*It is said that... / The bridge is said to be...*), voz reflexiva e causativas com *have, make, let* e *get* (incluindo o serviço contratado *have something done*).
- **Lacunas**: Nenhuma.
- **Didática**: A tabela de equivalência nos 14 tempos e o fluxograma Mermaid de transposição transformam a voz passiva em um algoritmo matemático simples de memorizar.
- **Como eu explicaria**: Aplicaria a "Regra do Camaleão do Verbo BE":
  - Em qualquer voz passiva do inglês, quem sofre a ação vira o sujeito e o verbo principal vai SEMPRE para o particípio passado (3ª coluna).
  - O verbo *TO BE* é o camaleão: ele assume EXATAMENTE a mesma roupa e tempo que o verbo da frase ativa usava:
    - Verbo ativo no Present Simple (*cleans*) → *be* no Present Simple (*is cleaned*);
    - Verbo ativo no Present Continuous (*is cleaning*) → *be* no Present Continuous (*is being cleaned*);
    - Verbo ativo no Present Perfect (*has cleaned*) → *be* no Present Perfect (*has been cleaned*);
    - Verbo ativo com modal (*should clean*) → *be* com modal (*should be cleaned*). Fonte: British Council LearnEnglish.
- **Forma**: Redação fluida e precisa.
- **Fixação**: 4 questões excelentes (`tec_3596192` da AOCP sobre foco da passiva na linguagem científica, `tec_2279128` sobre identificação da passiva *has been watched*, `mentoria_mcn_lingua-inglesa_214_957dbf` sobre modal no passado *should have been warned*, `mentoria_mcn_lingua-inglesa_075_9b55d2` sobre causativa de serviço *had her hair cut*). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

### Imperativo e subjuntivo — `lingua-inglesa/imperativo-subjuntivo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 76)
- **Erros de conteúdo**: Nenhum. Formação do imperativo com a base sem sujeito, funções discursivas (ordem, instrução, conselho, aviso, pedido, convite, desejo), imperativo enfático com *do*, sugestões com *let's*, imperativo negativo com *don't* (incluindo *don't be*), subjuntivo mandativo presente na forma base sem *-s* após verbos e adjetivos de exigência, e o *were* irreal.
- **Lacunas**: Nenhuma.
- **Didática**: A discriminação das funções pragmáticas do imperativo (que compartilham a mesma forma gramatical mas dependem do suporte discursivo) prepara o aluno para a clássica questão de interpretação textual em placas e manuais.
- **Como eu explicaria**: Destacaria a "Regra do Verbo Pelado no Subjuntivo Mandativo":
  - Após verbos ou adjetivos que expressam urgência, conselho forte ou exigência (*demand, insist, suggest, recommend, vital, essential, important*) seguidos de *THAT*, o verbo da oração seguinte fica "pelado":
    - Não recebe *-s* na terceira pessoa: *The judge demanded that he stay* (nunca *\*stays*);
    - O verbo *be* fica na sua forma base pura: *It is vital that she be present* (nunca *\*she is present*);
    - A negativa coloca *not* direto antes do verbo, sem *do/does*: *We recommend that the patient not drive*. Fonte: Khan Academy Grammar e Swan.
- **Forma**: Estruturação sólida.
- **Fixação**: 4 questões ricas (`tec_401154` da AOCP identificando frase declarativa vs. imperativas, `mentoria_mcn_lingua-inglesa_078_ad4a87` sobre *let's*, `mentoria_mcn_lingua-inglesa_219_f4ecc2` sobre subjuntivo formal *install / not be locked*, `mentoria_mcn_lingua-inglesa_221_19cd70` sobre formas de imperativo). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Padrões verbais: infinitivo e gerúndio — `lingua-inglesa/padroes-verbais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 99)
- **Erros de conteúdo**: Nenhum. Listas e regras de regência verbal: verbo + *to + infinitive*, verbo + *bare infinitive* (sem *to* após modais, *had better, would rather, let, make* e verbos de percepção), verbo + *gerund (-ing)*, gerúndio obrigatório após qualquer preposição (incluindo *to* preposição em *look forward to, be used to, object to*), e verbos que mudam de sentido (*stop, remember, forget, try, regret, go on, mean*).
- **Lacunas**: Nenhuma.
- **Didática**: A tabela dos verbos com alteração semântica é uma das mais claras de toda a língua inglesa (*stopped to smoke* = parou a caminhada para fumar vs. *stopped smoking* = parou de fumar/largou o vício; *remember to lock* = lembrar de trancar no futuro vs. *remember locking* = lembrar de ter trancado no passado).
- **Como eu explicaria**: Ensinaria o "Radar das Duas Fórmulas":
  - *Fórmula 1 (To Preposição vs. To Infinitivo)*: depois de preposição, o verbo seguinte vai SEMPRE para o gerúndio *-ing*. Cuidado com o falso amigo: em *look forward to*, o *to* é preposição, por isso exige *-ing* (*look forward to meeting you*);
  - *Fórmula 2 (A Chave de Stop e Remember)*:
    - *To + infinitive* aponta para o FUTURO (parar para fazer algo novo; lembrar de cumprir uma obrigação futura);
    - *-ing* aponta para a MEMÓRIA OU ATIVIDADE EM SI (parar de fazer o hábito; lembrar-se de uma cena já ocorrida no passado). Fonte: Cambridge Grammar of English e British Council LearnEnglish.
- **Forma**: Texto conciso, direto e bem estruturado.
- **Fixação**: 4 questões excelentes (`mentoria_mcn_lingua-inglesa_096_9bb68f` sobre *enjoy training*, `mentoria_mcn_lingua-inglesa_132_73500c` sobre *look forward to meeting*, `mentoria_mcn_lingua-inglesa_144_ba80ca` sobre *make him run* vs. passiva *made to run*, `mentoria_mcn_lingua-inglesa_230_20d58b` sobre *stopped to help* e *remembers calling*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

---

## Estruturas do período e discurso (`lingua-inglesa/periodo-e-discurso`)

### Question tags, respostas curtas e wh-questions — `lingua-inglesa/question-tags-perguntas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 99)
- **Erros de conteúdo**: Nenhum. Regra geral de polaridade oposta, recuperação de auxiliares *do/does/did* nos tempos simples, casos especiais (*I am → aren't I?*; *Let's → shall we?*; imperativos → *will you?*; *there is → isn't there?*; indefinidos de pessoas retomados por *they* e de coisas por *it*), palavras intrinsecamente negativas (*never, hardly, nobody*) exigindo *tag* afirmativa, respostas curtas, concordância com *so / neither*, e estrutura de *wh-questions* distinguindo sujeito de objeto.
- **Lacunas**: Nenhuma.
- **Didática**: A progressão lógica é muito eficiente (regra geral → casos especiais de alta frequência em provas → respostas curtas → *wh-questions*).
- **Como eu explicaria**: Apresentaria a "Regra do Espelho Invertido e o Trio das Exceções":
  - *Espelho Invertido*: Frase Afirmativa (+) rebate em Tag Negativa (-) (*You work, don't you?*); Frase Negativa (-) rebate em Tag Afirmativa (+) (*You don't work, do you?*);
  - *Trio das Exceções que Despencam em Prova*:
    1. *I am* → vira **aren't I?** (*I am late, aren't I?*);
    2. *Let's* → vira **shall we?** (*Let's start, shall we?*);
    3. *Imperativo* → vira **will you?** (*Close the door, will you?*);
    4. Indefinidos de pessoa (*Everybody, Nobody*) levam o pronome **THEY** na tag (*Everybody came, didn't they?*). Fonte: Cambridge Grammar of English e LearnEnglish British Council.
- **Forma**: Excelente formatação e tabelas limpas.
- **Fixação**: 4 questões cirúrgicas (`mentoria_mcn_lingua-inglesa_147_ff0eac` sobre *aren't I?*, `mentoria_mcn_lingua-inglesa_104_6c603e` sobre *shall we?*, `mentoria_mcn_lingua-inglesa_095_98402a` sobre *how far* para distância, `mentoria_mcn_lingua-inglesa_229_57dd22` combinando *were they*, *shall we* e *isn't it*). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

### Orações condicionais — `lingua-inglesa/oracoes-condicionais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 99)
- **Erros de conteúdo**: Nenhum. Matriz das 5 condicionais (Zero: present + present; First: present + will; Second: past/were + would; Third: past perfect + would have + pp; Mixed: past perfect + would / past + would have), palavras substitutas de *if* (*unless, provided that, as long as, suppose, otherwise*), proibição de *would* dentro da *if clause*, e inversões formais sem *if* (*Had I known, Were I you, Should you need*).
- **Lacunas**: Nenhuma.
- **Didática**: Extremamente concisa (81 linhas), objetiva e de rápida apreensão. A tabela com a estrutura de cada condicional sintetiza tudo o que é cobrado em concurso.
- **Como eu explicaria**: Ensinaria a "Escadinha dos Tempos Verbais das If-Clauses":
  - *Degrau 0 (Verdade Universal)*: Presente + Presente (*If you heat ice, it melts*);
  - *Degrau 1 (Futuro Real)*: Presente + WILL (*If it rains, we will stay*);
  - *Degrau 2 (Hipótese no Presente)*: Passado (were) + WOULD (*If I had time, I would study*);
  - *Degrau 3 (Passado Irreal/Arrependimento)*: Past Perfect + WOULD HAVE + Particípio (*If I had studied, I would have passed*);
  - *Armadilhas Clássicas*: NUNCA coloque *would* colado no *if*; e lembre-se de que *unless* já significa *if not* (nunca use *not* depois de *unless*). Fonte: British Council LearnEnglish e Michael Swan.
- **Forma**: Muito concisa e bem formatada.
- **Fixação**: 4 questões precisas (`tec_1902513` da AOCP sobre primeira condicional, `mentoria_mcn_lingua-inglesa_137_2e1793` sobre condicional zero com *melts*, `mentoria_mcn_lingua-inglesa_101_6d97f2` sobre terceira condicional *would have caught*, `mentoria_mcn_lingua-inglesa_139_f5de39` sobre segunda condicional com *were*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Pronomes relativos e orações relativas — `lingua-inglesa/oracoes-relativas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 99)
- **Erros de conteúdo**: Nenhum. Funções e antecedentes de *who, whom, which, that, whose, where, when, why*, orações restritivas (*defining*, sem vírgula, aceitam *that* e omissão de pronome objeto) vs. explicativas (*non-defining*, com vírgula, vedam *that* e vedam omissão), *which* retomando oração inteira, e orações relativas reduzidas.
- **Lacunas**: Nenhuma.
- **Didática**: O roteiro de 4 passos para descobrir o antecedente correto de um pronome relativo no texto (analisando a concordância singular/plural do verbo que vem depois do relativo) responde diretamente ao formato predileto da banca AOCP.
- **Como eu explicaria**: Destacaria a "Regra de Ouro da Vírgula com THAT":
  - Viu vírgula antes do pronome relativo? É oração explicativa (*non-defining*).
  - Nesse caso, **É PROIBIDO USAR O PRONOME THAT**: use apenas *which* (para coisas) ou *who/whom* (para pessoas).
  - Outra regra de ouro: *whose* traduz-se por "cujo/cuja", indica posse e NUNCA aceita artigo depois dele (*whose car*, e nunca *\*whose the car*).
  - Omissão: só pode sumir o relativo se ele for OBJETO, ou seja, se logo depois dele vier um novo sujeito (*The book [that] I bought...*). Se depois do relativo vier o próprio verbo, ele é sujeito e NÃO PODE sumir (*The book that was published...*). Fonte: Cambridge Grammar of English.
- **Forma**: Muito bem redigida e organizada.
- **Fixação**: 4 questões pertinentes (`tec_3557040` da AOCP sobre *whose*, `tec_2919606` da AOCP sobre *which* substituindo *that* em restritivas de coisa, `mentoria_mcn_lingua-inglesa_102_2ace7c` sobre omissão de relativo objeto, `mentoria_mcn_lingua-inglesa_143_e123af` sobre *where* para lugar). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

### Orações adverbiais — `lingua-inglesa/oracoes-adverbiais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 99)
- **Erros de conteúdo**: Nenhum. Conectivos classificados rigorosamente em 7 categorias lógicas (tempo, lugar, razão/causa, modo, contraste/concessão, finalidade e resultado), regra da ausência de *will* após conectivos temporais, distinção oração subordinada vs. sintagma nominal com preposição (*because* vs. *because of/due to*; *although* vs. *despite/in spite of*), finalidade com modal (*so that*), precaução (*in case* vs. *if*), e mensuração de resultado (*so... that* vs. *such... that*).
- **Lacunas**: Nenhuma.
- **Didática**: A sistematização didática das orações adverbiais é impecável. A diferença entre prevenção (*in case* = leva o guarda-chuva para o caso de chover) e condição (*if* = só pega o guarda-chuva se estiver chovendo) evita uma das pegadinhas mais ardilosas das bancas.
- **Como eu explicaria**: Manteria a estrutura e reforçaria o macete do "So vs. Such":
  - *SO* anda sozinho com Adjetivo ou Advérbio: *so cold, so fast* (*The test was SO difficult THAT nobody finished*);
  - *SUCH* anda acompanhado de Substantivo: *such a long day, such difficult questions* (*It was SUCH a difficult test THAT nobody finished*).
  - Tempo futuro: depois de *when, as soon as, until, before, after*, use o Presente: *I will call you when I arrive* (NUNCA *\*when I will arrive*). Fonte: British Council LearnEnglish e Michael Swan.
- **Forma**: Limpa, objetiva e sem ruídos.
- **Fixação**: 4 questões perfeitamente alinhadas (`mentoria_mcn_lingua-inglesa_100_0898a3` sobre presente em *as soon as I arrive*, `mentoria_mcn_lingua-inglesa_133_00cc51` sobre *despite the heavy rain*, `mentoria_mcn_lingua-inglesa_135_c39bff` sobre finalidade com *so that he could*, `mentoria_mcn_lingua-inglesa_136_a2fe7f` sobre causa com *because of the storm*). Gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Discurso direto e indireto — `lingua-inglesa/discurso-direto-indireto`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Diferença entre *say* (*say to somebody*) e *tell* (*tell somebody*), regra universal do recuo temporal (*backshift* de presente para passado, passado/present perfect para past perfect, will para would, can para could, may para might, must para had to), exceções em que não há recuo (verbo de relato no presente ou verdades científicas universais), ajustes de pronomes e deítico-espaciais (*here → there, today → that day, yesterday → the day before, tomorrow → the next day*), perguntas relatadas em ordem direta sem *do/did*, e ordens/pedidos com *(not) to + base*.
- **Lacunas**: Nenhuma.
- **Didática**: O fluxograma Mermaid do recuo temporal e a tabela completa de conversão de marcadores temporais e espaciais são modelos de clareza pedagógica.
- **Como eu explicaria**: Ensinaria o "Checklist dos 4 Ajustes do Discurso Indireto":
  - *1. Verbo de Relato*: quem disse para quem? (*She told me that...* ou *She said that...*);
  - *2. Recuo do Tempo Verbal*: se o relato está no passado (*said, told, asked*), o verbo da fala dá um passo para trás no tempo (*am → was; worked/have worked → had worked; will → would; can → could*);
  - *3. Pronomes*: transfira para a perspectiva de quem está contando agora;
  - *4. Tempo e Lugar*: *today → that day; tomorrow → the next day; yesterday → the day before; here → there*.
  - Regra de ouro da pergunta indireta: a pergunta perde o tom interrogativo e vira frase afirmativa (sujeito antes do verbo, sem auxiliar *did* e sem ponto de interrogação: *He asked where I lived*, nunca *\*where did I live*). Fonte: British Council LearnEnglish.
- **Forma**: Excelente.
- **Fixação**: 4 questões muito sólidas (`mentoria_mcn_lingua-inglesa_085_e711e2` sobre *would call me the next day*, `mentoria_mcn_lingua-inglesa_086_bee241` sobre *where I lived*, `mentoria_mcn_lingua-inglesa_223_d501a4` sobre conversão de relato complexo com marcadores, `mentoria_mcn_lingua-inglesa_224_fe82b8` sobre eliminação de inversão em perguntas de sim/não com *if*). Gabaritos conferem.
- **Sugestão de ação**: MANTER.

---

## Entre seções

1. **Sobreposição Temática entre Conjunções e Orações Adverbiais**:
   - `conjuncoes-marcadores-discurso` (Tema 1, linhas 53-100 e 133-182) e `oracoes-adverbiais` (Tema 4, linhas 24-149) abordam a mesma taxonomia semântica de conectivos subordinados (tempo, causa, contraste/concessão, finalidade, resultado e condição), repetindo regras como *because* vs. *because of*, *although* vs. *despite* e *unless = if not*.
   - *Harmonização recomendada*: manter a divisão funcional atual, pois `conjuncoes-marcadores-discurso` foca nos conectivos do ponto de vista da coesão textual, marcadores conversacionais e leitura instrumental, enquanto `oracoes-adverbiais` foca na sintaxe da oração complexa subordinada. Recomenda-se apenas inserir uma remissão cruzada recíproca amigável no início de cada seção.

2. **Duplicação de Phrasal Verbs em Verbos Auxiliares**:
   - `verbos-auxiliares` (Tema 3, linhas 88 a 146) reproduz regras e listas de *phrasal verbs* gerais com *take off, call off, look into, run out of*, duplicando o objeto integral da seção autônoma `phrasal-verbs` (Tema 1).
   - *Harmonização recomendada*: enxugar essa subseção em `verbos-auxiliares`, mantendo apenas as combinações idiomáticas exclusivas dos verbos *be* (*be after, be off, be over, be up to*) e *do* (*do away with, do over, do without*), remetendo o candidato à seção específica `phrasal-verbs` para as regras gerais de transitividade e partículas separáveis.

3. **Incoerências de Fixação decorrentes de Migração de Complemento**:
   - Duas seções do acervo receberam baterias de fixação de trechos genéricos sem aderência temária: `funcoes-comunicativas-registro` (que recebeu 3 questões de afixos) e `perfect-continuous` (que recebeu questões de voz passiva, condicionais e question tags). A substituição dessas questões é a prioridade corretiva número 1 da disciplina.

---

## Fontes consultadas

- **British Council — LearnEnglish**:
  - *Present simple and continuous*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/present-simple
  - *Past simple and past continuous*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/past-simple
  - *Talking about the future*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/talking-about-future
  - *Modal verbs*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/modal-verbs
  - *Active and passive voice*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/active-passive-voice
  - *Relative clauses*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/relative-pronouns-relative-clauses
  - *Reported speech*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/reported-speech
  - *Questions and negatives*: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/questions-negatives
- **British Council — TeachingEnglish**:
  - *Skimming, Scanning and Gist Reading*: https://www.teachingenglish.org.uk/professional-development/teachers/teaching-knowledge-database/q-s/skimming
- **Cambridge Dictionary & Cambridge Grammar**:
  - *False friends and cognates*: https://dictionary.cambridge.org/dictionary/english/
  - *Nouns: countable and uncountable*: https://dictionary.cambridge.org/grammar/british-grammar/nouns-countable-and-uncountable
  - *Possession (The Genitive Case)*: https://dictionary.cambridge.org/grammar/british-grammar/possession-john-s-car-a-friend-of-mine
  - *Articles: a/an and the*: https://dictionary.cambridge.org/grammar/british-grammar/a-an-and-the
  - *Phrasal verbs and multi-word verbs*: https://dictionary.cambridge.org/grammar/british-grammar/phrasal-verbs-and-multi-word-verbs
  - *Prepositions of time and place (at, on, in)*: https://dictionary.cambridge.org/grammar/british-grammar/at-on-and-in-time
  - *In spite of and despite*: https://dictionary.cambridge.org/grammar/british-grammar/in-spite-of-and-despite
- **Oxford Learner's Dictionaries & Practical English Usage (Michael Swan)**:
  - *Practical English Usage*, 4th Edition, Oxford University Press, 2016.
- **Roman Jakobson**:
  - *Linguística e Comunicação*, Editora Cultrix, São Paulo.
- **Khan Academy**:
  - *Conditional and subjunctive verb moods*: https://www.khanacademy.org/ela/7th-and-8th-grade-grammar
