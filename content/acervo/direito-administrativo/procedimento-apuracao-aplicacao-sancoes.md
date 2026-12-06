---
id: "direito-administrativo/procedimento-apuracao-aplicacao-sancoes"
titulo: "Procedimento de apuração e aplicação de sanções"
objetivo: "Examinar a alimentação obrigatória do PNCP e dos cadastros federais CEIS e CNEP (art. 161)."
materias: ["direito-administrativo"]
base: [{"aula": "direito-administrativo/a22", "paginas": "160-174"}]
edital: ["cfoa:10.7", "geral:11.2", "pcpe:11"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-21"
fontes: ["Lei nº 14.133/2021 (arts. 157 a 168) — https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm", "Constituição da República Federativa do Brasil de 1988 (art. 5º, LIV e LV) — https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm"]
notas: "direito-administrativo/a22/s13: Estudo minucioso do rito processual sancionatório na Lei 14.133/2021: comissão de no mínimo dois servidores estáveis, prazo unificado de 15 dias úteis para defesa prévia, instrução probatória, prescrição quinquenal contada da ciência da infração e seus marcos interruptivos, impugnação ao edital e esclarecimento (art. 164), recursos administrativos e reconsideração (arts. 165 a 168), requisitos cumulativos da reabilitação (prazos de 1 e 3 anos e programa de integridade) e registro compulsório no PNCP e cadastros federais (CEIS e CNEP)."
costura: "nenhuma"
origem: [{"trecho": "direito-administrativo/a22/s13", "partes": "todas"}]
blocos: [{"titulo": "O devido processo legal sancionatório", "trecho": "direito-administrativo/a22/s13"}, {"titulo": "Prazos de defesa e comissão processante", "trecho": "direito-administrativo/a22/s13"}, {"titulo": "Instrução probatória e parecer jurídico obrigatório", "trecho": "direito-administrativo/a22/s13"}, {"titulo": "Impugnação ao edital e pedidos de esclarecimento", "trecho": "direito-administrativo/a22/s13"}, {"titulo": "Recursos administrativos e juízo de reconsideração", "trecho": "direito-administrativo/a22/s13"}, {"titulo": "Prescrição da pretensão punitiva: artigo 158, § 4º", "trecho": "direito-administrativo/a22/s13"}, {"titulo": "Reabilitação do contratado: requisitos e programa de integridade", "trecho": "direito-administrativo/a22/s13"}, {"titulo": "Cadastro de sanções: CEIS, CNEP e integração ao PNCP", "trecho": "direito-administrativo/a22/s13"}]
---
A punição de fornecedores no âmbito das compras governamentais não pode decorrer de arbítrio sumário. Toda penalidade administrativa pressupõe processo formal prévio, pautado pelo devido processo legal. A Lei nº 14.133/2021 estruturou um rito processual robusto nos arts. 157 a 168. Esse procedimento assegura o contraditório, disciplina a produção de provas, regula a impugnação de editais, padroniza os recursos e baliza a prescrição e a reabilitação das empresas punidas.

> [!objetivos]
> - Compreender o rito processual sancionatório e a comissão de no mínimo dois servidores estáveis (art. 158).
> - Analisar a disciplina da impugnação ao edital, pedidos de esclarecimento e recursos hierárquicos (arts. 164 e 165).
> - Dominar a sistemática da prescrição quinquenal punitiva contada da ciência da infração e suas causas interruptivas.
> - Conhecer as condições cumulativas para a reabilitação administrativa da empresa punida (art. 163).
> - Examinar a alimentação obrigatória do PNCP e dos cadastros federais CEIS e CNEP (art. 161).

## O devido processo legal sancionatório

Nenhuma sanção pode ser aplicada sem a prévia oportunidade de defesa do particular. O art. 157 e o art. 158 da Lei nº 14.133/2021 materializam as garantias constitucionais do art. 5º, incisos LIV e LV, da Constituição Federal. 

O procedimento varia conforme a gravidade da penalidade em perspectiva:
- Para a multa: o rito é simplificado, com prazo de defesa de 15 (quinze) dias úteis contado da intimação (art. 157). A lei não fixa prazo próprio para a advertência, mas a defesa prévia continua obrigatória por força da Constituição.
- Para sanções restritivas graves (impedimento de licitar ou declaração de inidoneidade): exige-se processo administrativo formal conduzido por comissão especial de servidores estáveis (art. 158).

O fluxograma a seguir esquematiza as fases fundamentais do processo sancionatório:

```mermaid Rito do processo administrativo sancionatório
flowchart TD
    A["Notícia da Irregularidade"] --> B["Portaria de Instauração e Designação da Comissão"]
    B --> C["Intimação do Acusado para Defesa Prévia (15 dias úteis)"]
    C --> D{"Houve Requerimento de Provas Pertinentes?"}
    D -- Sim --> E["Instrução Probatória e Deferimento de Provas"]
    E --> F["Alegações Finais do Acusado (15 dias úteis)"]
    D -- Não --> G["Relatório Conclusivo da Comissão Processante"]
    F --> G
    G --> H["Parecer Jurídico Obrigatório"]
    H --> I["Decisão da Autoridade Competente"]
```

## Prazos de defesa e comissão processante

A Lei nº 14.133/2021 unificou o prazo de manifestação defensiva do interessado. Diferentemente do regime da Lei nº 8.666/1993, que fragmentava prazos em 5 e 10 dias úteis, o novo estatuto consagrou o prazo padrão de **15 (quinze) dias úteis**.

A tabela a seguir compara o tratamento defensivo segundo a natureza da punição cogitada:

| Sanção em Perspectiva | Prazo de Defesa Escrita | Órgão Condutor do Procedimento | Fase Instrutória de Provas |
|---|---|---|---|
| **Multa (art. 157)** | **15 dias úteis** contados da intimação oficial | Autoridade administrativa fiscalizadora ou gestora | Análise dos documentos apresentados com a defesa escrita inicial |
| **Impedimento ou Inidoneidade (art. 158)** | **15 dias úteis** contados da intimação formal | Comissão processante com 2 ou mais servidores estáveis | Ampla instrução com possibilidade de perícias, testemunhas e alegações finais |

> [!lei] Lei 14.133/2021, art. 157
> Art. 157. Na aplicação da sanção prevista no inciso II do caput do art. 156 desta Lei, será facultada a defesa do interessado no prazo de 15 (quinze) dias úteis, contado da data de sua intimação.

### Requisitos subjetivos da comissão processante

A condução do processo punitivo para as sanções de impedimento e de inidoneidade não pode ser atribuída a um único agente público isolado. O art. 158 da Lei nº 14.133/2021 impõe a obrigatoriedade de atuação colegiada.

A comissão processante deve atender aos seguintes requisitos legais de investidura:

| Esfera Governamental | Composição Obrigatória da Comissão | Requisito de Vínculo Funcional |
|---|---|---|
| **Administração Direta, Autárquica e Fundacional** | No mínimo **2 (dois) membros** | Servidores públicos com **estabilidade formal** comprovada |
| **Órgão ou entidade cujo quadro não é formado de servidores estatutários (art. 158, § 1º)** | No mínimo **2 (dois) membros** | Empregados públicos dos quadros permanentes, de preferência com no mínimo 3 anos de serviço no órgão ou entidade |

> [!pegadinha]
> **Cuidado com cargos comissionados:** servidores temporários, terceirizados ou ocupantes exclusivamente de cargos em comissão **não podem** integrar a comissão processante sancionatória do art. 158. A estabilidade no serviço público ou a permanência no emprego estatal constitui exigência legal intransponível. A norma visa resguardar a imparcialidade das decisões punitivas contra pressões políticas indevidas.

## Instrução probatória e parecer jurídico obrigatório

Apresentada a defesa prévia no prazo de quinze dias úteis, o acusado pode requerer a produção de provas lícitas. Ele pode arrolar testemunhas, juntar laudos técnicos ou pedir vistorias periciais no canteiro de obras.

### Deferimento e indeferimento de provas

A comissão processante tem o dever de conduzir a instrução buscando a verdade material. Contudo, ela pode indeferir fundamentadamente os requerimentos de prova ilícitos, impertinentes, desnecessários ou manifestamente protelatórios (art. 158, § 3º).

Se a comissão deferir novas provas periciais ou testemunhais:
- A acusada será intimada para acompanhar todos os atos probatórios instrutórios.
- Encerrada a coleta probatória, abre-se novo prazo de **15 (quinze) dias úteis** para apresentação de alegações finais escritas.

### O papel da assessoria jurídica

Concluída a instrução, a comissão processante elabora relatório minucioso com a síntese dos fatos, as teses defensivas e a proposta motivada de punição ou arquivamento. 

Nos processos que visem à declaração de inidoneidade, o relatório da comissão é remetido compulsoriamente ao órgão de assessoramento jurídico da Administração (Procuradoria-Geral do Estado, da União ou do Município). A assessoria jurídica emite parecer técnico conclusivo sobre a legalidade do procedimento e a proporcionalidade da sanção antes do encaminhamento final ao Secretário ou Ministro de Estado (art. 156, § 6º, I).

## Impugnação ao edital e pedidos de esclarecimento

A higidez do certame licitatório depende do controle prévio das cláusulas do edital. Antes mesmo da abertura dos envelopes ou da disputa de lances, qualquer cidadão ou concorrente pode questionar exigências ilegais. O art. 164 da Lei nº 14.133/2021 disciplina esse direito republicano.

### Legitimidade e prazos do artigo 164

A legitimidade para impugnar edital ou formular pedidos de esclarecimento é universal:
- Todo cidadão ou entidade possui legitimidade ativa para contestar os termos do edital que contrariem os ditames legais.
- Qualquer pessoa pode solicitar esclarecimento sobre dúvidas nas cláusulas do instrumento convocatório.

Os prazos operam sob rigorosa contagem em dias úteis:

| Manifestação | Prazo Limite para Protocolo | Prazo da Administração para Resposta |
|---|---|---|
| **Impugnação ao Edital (art. 164)** | Até **3 (três) dias úteis** antes da abertura do certame | Até **3 (três) dias úteis**, devendo a resposta anteceder a data de início da sessão |
| **Pedido de Esclarecimento (art. 164)** | Até **3 (três) dias úteis** antes da abertura da sessão | Até **3 (três) dias úteis**, divulgado em sítio eletrônico oficial |

A resposta à impugnação ou ao pedido de esclarecimento deve ser disponibilizada publicamente em sítio eletrônico oficial para que todos os potenciais licitantes tenham acesso simultâneo às interpretações do órgão.

> [!atencao]
> A concessão de efeito suspensivo à impugnação não é automática. Em regra, a impugnação não impede a realização da sessão pública na data designada. Todavia, se a autoridade constatar risco iminente de nulidade insanável ou vício flagrante no edital, poderá suspender preventivamente o certame até a decisão definitiva da matéria.

## Recursos administrativos e juízo de reconsideração

O sistema recursal da Lei nº 14.133/2021 foi desenhado para harmonizar a ampla defesa com a celeridade procedimental dos certames públicos. Os arts. 165 a 168 estabelecem as hipóteses de cabimento, os prazos de tramitação e os efeitos das impugnações recursais.

### Hipóteses recursais e o prazo de três dias úteis

O recurso hierárquico é cabível contra os principais atos decisórios do procedimento licitatório:
- Ato que defere ou indefere pedido de pré-qualificação de interessado;
- Julgamento das propostas de preços e técnicas;
- Ato de habilitação ou inabilitação de concorrente;
- Anulação ou revogação da licitação pública;
- Extinção do contrato determinada por ato unilateral da Administração.

O prazo para interpor recurso contra esses atos é de **3 (três) dias úteis**, contados da data de intimação pessoal ou de divulgação formal da ata da sessão pública (art. 165, inciso I).

```mermaid Fluxo recursal no certame licitatório
flowchart LR
    A["Divulgação da Decisão ou Ata"] --> B["Manifestação Imediata da Intenção de Recorrer"]
    B --> C["Prazo de 3 Dias Úteis para Razões do Recurso"]
    C --> D["Prazo de 3 Dias Úteis para Contrarrazões"]
    D --> E["Juízo de Reconsideração (3 dias úteis)"]
    E --> F["Decisão Final da Autoridade Superior (10 dias úteis)"]
```

### Manifestação imediata e preclusão na sessão

Nas licitações processadas sob a modalidade pregão ou concorrência eletrônica, vigora a regra da **manifestação imediata da intenção de recorrer**. Ao término do julgamento ou da habilitação, a empresa inconformada deve declarar imediatamente na própria sessão pública sua intenção de interpor recurso.

Se o licitante não manifestar imediatamente sua intenção de recorrer (a lei não exige motivação nesse momento):
- Opera-se a preclusão lógica e temporal do direito de recorrer.
- A autoridade adjudica o objeto licitado ao vencedor sem aguardar prazos recursais adicionais.

Havendo manifestação imediata aceita, abre-se o prazo legal de 3 (três) dias úteis para a juntada das razões recursais formais. Em seguida, os demais concorrentes são intimados para protocolar eventuais contrarrazões em igual prazo de 3 (três) dias úteis.

### Inversão de fases e fase recursal única

A Lei nº 14.133/2021 estabeleceu como padrão o julgamento de propostas antes da análise de habilitação (art. 17). A habilitação só pode vir antes do julgamento por ato motivado e com previsão no edital: é essa exceção que a lei chama de inversão de fases (art. 17, § 1º). Em qualquer das duas ordens, os recursos contra o julgamento de propostas e contra os atos de habilitação ou inabilitação são apreciados em **fase recursal única** (art. 165, § 1º, II), e o prazo das razões começa com a ata de habilitação ou inabilitação ou, havendo inversão, com a ata de julgamento. Essa sistemática impede a paralisação do certame a cada fase intermediária, conferindo agilidade à contratação.

### Recursos contra sanções administrativas

Quando a decisão atacar a imposição de penalidades disciplinares, aplicam-se regras especiais de prazo e competência:
- Contra as sanções de **advertência, multa ou impedimento de licitar**: cabe recurso hierárquico no prazo de **15 (quinze) dias úteis** contados da intimação oficial (art. 166).
- Contra a **declaração de inidoneidade**: cabe **apenas pedido de reconsideração** à própria autoridade ministerial ou secretarial prolatora da decisão, no prazo de **15 (quinze) dias úteis**, decidido em até **20 (vinte) dias úteis** do recebimento (art. 167).

No recurso contra advertência, multa ou impedimento, a autoridade que aplicou a sanção tem **5 (cinco) dias úteis** para reconsiderar; se mantiver a decisão, a autoridade superior decide em até **20 (vinte) dias úteis** (art. 166, parágrafo único). Os prazos de 3 e 10 dias úteis, a seguir, valem só para os recursos do certame (art. 165).

### Juízo de retratação e decisão superior

O recurso administrativo do art. 165 será dirigido à própria autoridade que proferiu a decisão recorrida. Essa autoridade dispõe de **3 (três) dias úteis** para exercer o juízo de retratação:
- Se reconsiderar sua decisão: o ato viciado é reformado diretamente, dando-se ciência aos interessados.
- Se mantiver a decisão atacada: encaminhará os autos recursais acompanhados de sua justificativa fundamentada à autoridade superior competente, que deverá proferir decisão final no prazo de **10 (dez) dias úteis** (art. 165, § 2º).

## Prescrição da pretensão punitiva: artigo 158, § 4º

Um dos avanços mais salutares da Lei nº 14.133/2021 residiu na positivação do regime de prescrição da pretensão punitiva no art. 158, § 4º. Na vigência da legislação anterior, havia fundada celeuma jurisprudencial sobre o prazo prescricional para punir fornecedores em contratos estaduais e municipais.

### Prazo e termo inicial

A pretensão punitiva da Administração prescreverá no prazo de **5 (cinco) anos**. Esse prazo é contado da **ciência inequívoca da infração pelo órgão público**.

Não se conta o prazo do dia em que a fraude ocorreu na calada da noite, mas do dia em que o ente público tomou conhecimento inequívoco do fato (por relatório de fiscalização, denúncia autuada ou auditoria interna).

O cronograma a seguir ilustra a contagem da prescrição:

```mermaid Marcos temporais da prescrição quinquenal
flowchart LR
    A["Prática da Falha Contratual"] -.-> B["Ciência Inequívoca pelo Órgão Público"]
    B ==> C["Início do Prazo de 5 Anos"]
    C --> D["Interrupção: Instauração do Processo de Responsabilização"]
    D --> E["Suspensão: Acordo de Leniência ou Decisão Judicial"]
    E --> F["Consumação da Punição Regular"]
```

### Causas de interrupção e suspensão da prescrição

O curso do prazo quinquenal não corre de modo inexorável. O art. 158, § 4º, prevê uma causa de interrupção e duas de suspensão:

| Categoria | Causa Legal Concreta | Efeito Prático no Prazo Quinquenal |
|---|---|---|
| **Interrupção (inciso I)** | Instauração do processo de responsabilização | O prazo de 5 anos é zerado e recomeça a correr por inteiro a partir do ato inaugural. |
| **Suspensão (inciso II)** | Celebração de acordo de leniência (Lei nº 12.846/2013) | O prazo para de correr enquanto vigorar o acordo, voltando a fluir de onde parou. |
| **Suspensão (inciso III)** | Decisão judicial que inviabilize a conclusão da apuração administrativa | O prazo fica parado enquanto durar o impedimento judicial. |

> [!atencao]
> Distinga interrupção de suspensão:
> - Na **interrupção**, o prazo volta a correr do **zero** (reinicia a contagem dos cinco anos). A lei só prevê uma: a instauração do processo. O julgamento não interrompe a prescrição.
> - Na **suspensão**, o tempo já decorrido é aproveitado, pausando-se o relógio durante o acordo de leniência ou a decisão judicial que trava a apuração.

## Reabilitação do contratado: requisitos e programa de integridade

A declaração de inidoneidade e o impedimento de licitar não constituem penas perpétuas. O art. 5º, inciso XLVII, "b", da Constituição Federal veda expressamente penalidades de caráter perpétuo no ordenamento brasileiro. Atendendo a essa diretriz, o art. 163 da Lei nº 14.133/2021 estabelece o instituto da reabilitação administrativa.

A reabilitação é concedida pela própria autoridade pública que aplicou a sanção, extinguindo os efeitos impeditivos residuais da punição.

```mermaid Roteiro da reabilitação administrativa
flowchart TD
    A["Fornecedor Cumprindo Sanção de Impedimento ou Inidoneidade"] --> B["Reparação Integral do Prejuízo Causado ao Erário"]
    B --> C["Quitação Integral de Todas as Multas Cominadas"]
    C --> D["Decurso do Prazo Mínimo (1 ano para impedimento / 3 anos para inidoneidade)"]
    D --> E["Cumprimento das Condições Fixadas no Ato Punitivo"]
    E --> F{"Infração do art. 155, VIII (declaração ou documento falso) ou XII (ato lesivo da Lei 12.846)?"}
    F -- Sim --> G["Implantação ou Aperfeiçoamento de Programa de Integridade"]
    F -- Não --> H["Requerimento Formal de Reabilitação"]
    G --> H
    H --> I["Análise Jurídica Prévia Conclusiva e Decisão da Autoridade"]
    I --> J["Reabilitação Concedida e Baixa nos Cadastros Públicos"]
```

### Requisitos cumulativos de reabilitação

Para obter a reabilitação, o interessado deve comprovar cumulativamente o preenchimento de todas as exigências legais postas no art. 163:

| Requisito Legal | Conteúdo do Requisito no Art. 163 | Justificativa de Proteção Pública |
|---|---|---|
| **1. Reparação do Dano** | Reparação integral do dano causado à Administração Pública. | Não há reabilitação com prejuízo financeiro pendente suportado pelo erário. |
| **2. Pagamento de Multas** | Quitação plena de todas as multas administrativas aplicadas no caso. | Satisfação integral do crédito estatal decorrente da condenação pecuniária. |
| **3. Prazo Mínimo** | Transcurso de **1 ano** da aplicação do impedimento, ou de **3 anos** da inidoneidade. | Assegura que o infrator cumpra parcela relevante da penalidade pedagógica. |
| **4. Condições do Ato** | Cumprimento de outras condições e exigências impostas no ato punitivo. | Atendimento a exigências operacionais ou sanatórias específicas fixadas pela autoridade. |
| **5. Análise Jurídica Prévia** | Parecer com posicionamento conclusivo sobre o cumprimento dos requisitos (inciso V). | Controle de legalidade antes de devolver ao fornecedor o direito de contratar. |
| **Condição extra (parágrafo único)** | Implantação ou aperfeiçoamento de programa de integridade, só quando a sanção decorreu do art. 155, VIII (declaração ou documentação falsa) ou XII (ato lesivo da Lei nº 12.846/2013). | Garantia de que a empresa adotou mecanismos internos para prevenir novos ilícitos. |

> [!bizu]
> Prazos mínimos para pleitear a reabilitação:
> - **Impedimento:** decorrido **1 (um) ano** da aplicação da pena.
> - **Declaração de inidoneidade:** decorridos **3 (três) anos** da aplicação da pena.
> Note a coerência da lei: como a inidoneidade dura de 3 a 6 anos, a reabilitação só pode ser solicitada após cumprido o piso de 3 anos.

## Cadastro de sanções: CEIS, CNEP e integração ao PNCP

Para que as sanções produzam eficácia real e impeçam contratações fraudulentas por outros órgãos públicos, a Lei nº 14.133/2021 instituiu um sistema de transparência nacional unificado.

O art. 161 determina que os órgãos e entidades de todos os Poderes e esferas federativas devem informar e manter atualizados os dados das sanções que aplicarem, para publicidade no **CEIS** e no **CNEP**. O prazo legal é de **15 (quinze) dias úteis**, contados da data de aplicação da sanção. O PNCP não é cadastro do art. 161: ele dá acesso ao CEIS e ao CNEP (art. 174, § 3º, V).

A tabela a seguir apresenta os bancos de dados oficiais do controle de sanções:

| Cadastro Oficial | Órgão Gestor Central | Natureza das Informações Registradas | Integração Obrigatória |
|---|---|---|---|
| **PNCP (art. 174)** | Comitê Gestor da Rede Nacional de Contratações Públicas | Portal oficial de divulgação centralizada dos atos da lei. | Oferece acesso ao CEIS e ao CNEP (art. 174, § 3º, V). |
| **CEIS (art. 161)** | Poder Executivo federal | Cadastro Nacional de Empresas Inidôneas e Suspensas. | Alimentado por órgãos e entidades de todos os Poderes e entes federativos. |
| **CNEP (art. 161)** | Poder Executivo federal | Cadastro Nacional de Empresas Punidas com suporte na Lei Anticorrupção (Lei nº 12.846/2013). | Registra sanções decorrentes de atos lesivos. |

Antes de formalizar ou prorrogar o contrato, a Administração deve verificar a regularidade fiscal do contratado, consultar o CEIS e o CNEP e juntar ao processo as certidões negativas de inidoneidade, de impedimento e de débitos trabalhistas (art. 91, § 4º). Assim se certifica que o futuro contratado não tem restrição ativa que o impeça de celebrar o contrato.

> [!resolvido]
> **Questão prática de prova:**
> A sociedade empresária Delta foi punida pelo Estado de Pernambuco com declaração de inidoneidade para licitar e contratar pelo prazo de cinco anos em virtude de conluio fraudulento. Dois anos após a publicação da penalidade, a Delta ressarciu integralmente o erário pelos prejuízos causados e quitou todas as multas cominadas. Em seguida, formulou requerimento de reabilitação perante o Secretário de Estado, alegando que já reparou os danos e pagou as multas devidas.
>
> **Solução jurídica comentada:**
> O pedido de reabilitação deve ser liminarmente indeferido. Embora a Delta tenha ressarcido o dano e pago as multas, ela não cumpriu dois requisitos cumulativos indispensáveis previstos no art. 163 da Lei nº 14.133/2021:
> 1. Não decorreu o **prazo mínimo de 3 (três) anos** exigido expressamente para a reabilitação de inidoneidade (art. 163, inciso III). Passaram-se apenas dois anos da condenação.
> 2. O conluio para fraudar o caráter competitivo da licitação é também ato lesivo da Lei nº 12.846/2013 (art. 155, inciso XII). Para a sanção por essa infração, a lei impõe como condição obrigatória a **implantação ou o aperfeiçoamento de programa de integridade** (art. 163, parágrafo único), o qual sequer foi comprovado pela peticionária. Mesmo com tudo cumprido, a decisão ainda dependeria de análise jurídica prévia (art. 163, inciso V).

## Mapa da seção

A tabela a seguir sintetiza o procedimento sancionatório, impugnações e recursos:

| Etapa do Procedimento | Regra Legal Específica | Dispositivo na Lei nº 14.133/2021 |
|---|---|---|
| **Defesa Prévia** | Prazo de **15 dias úteis** contados da intimação, na multa e nas sanções de impedimento e inidoneidade. | Arts. 157 e 158 |
| **Comissão Processante** | Obrigatória para impedimento e inidoneidade: mínimo de **2 servidores estáveis** ou, sem quadro estatutário, empregados permanentes. | Art. 158, caput e § 1º |
| **Instrução e Provas** | Indeferimento motivado de provas protelatórias; alegações finais em **15 dias úteis**. | Art. 158, § 2º |
| **Parecer Jurídico** | Obrigatório antes da decisão final em processos de declaração de inidoneidade. | Art. 156, § 6º |
| **Impugnação ao Edital** | Até **3 dias úteis** antes da abertura; resposta em até **3 dias úteis** antes da sessão. | Art. 164 |
| **Recursos Licitatórios** | Prazo de **3 dias úteis** com manifestação imediata da intenção de recorrer em sessão (julgamento e habilitação). | Art. 165, I e § 1º |
| **Recursos contra Sanções** | Recurso em **15 dias úteis** (advertência, multa, impedimento): reconsideração em 5 e decisão em 20 dias úteis; inidoneidade só admite reconsideração, decidida em 20 dias úteis. | Arts. 166 e 167 |
| **Prescrição da Pretensão** | **5 anos** da ciência da infração; interrompe-se com a instauração; suspende-se com leniência ou decisão judicial. | Art. 158, § 4º |
| **Reabilitação: Prazos** | Requerimento após **1 ano** (impedimento) ou **3 anos** (inidoneidade), com análise jurídica prévia. | Art. 163, incisos III e V |
| **Alimentação dos Cadastros** | Prazo de **15 dias úteis** para informar a sanção ao CEIS e ao CNEP. | Art. 161 |

### Para fixar

- O processo administrativo sancionatório materializa o devido processo legal com contraditório pleno e ampla defesa antes de penalidades.
- O prazo de defesa é de quinze dias úteis na multa (art. 157) e no impedimento e na inidoneidade (art. 158); a lei não fixa prazo para a advertência.
- As sanções de impedimento de licitar e declaração de inidoneidade exigem condução por comissão de no mínimo dois servidores estáveis.
- A assessoria jurídica emite parecer técnico compulsório sobre o relatório da comissão antes da deliberação sobre inidoneidade.
- A impugnação ao edital e os pedidos de esclarecimento devem ser protocolados até três dias úteis antes da abertura da sessão pública (art. 164).
- Os recursos contra julgamento e habilitação possuem prazo de três dias úteis e exigem manifestação imediata da intenção de recorrer sob pena de preclusão.
- A pretensão punitiva prescreve em cinco anos contados da ciência inequívoca da infração pela Administração Pública (art. 158, § 4º).
- A reabilitação exige o preenchimento cumulativo de reparação integral do dano, quitação de multas, prazo mínimo, condições do ato punitivo e análise jurídica prévia.
- O prazo temporal mínimo para requerer reabilitação é de um ano para impedimento de licitar e de três anos para declaração de inidoneidade.
- Os órgãos públicos devem informar as sanções aplicadas ao CEIS e ao CNEP no prazo máximo de quinze dias úteis a contar de sua aplicação.
