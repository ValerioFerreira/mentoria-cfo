---
id: "direito-administrativo/inexequibilidade-engenharia-desempate-negociacao-habilitacao-encerramento"
titulo: "Inexequibilidade na Engenharia, Desempate, Negociação, Habilitação e Encerramento"
objetivo: "Diferenciar retorno de fase, revogação, anulação, adjudicação e homologação no encerramento da licitação."
materias: ["direito-administrativo"]
base: [{"aula": "direito-administrativo/a21", "paginas": "100-113"}]
edital: ["cfoa:10.2", "geral:11.1", "pcpe:11"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-17"
fontes: ["Lei 14.133/2021 — https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm — consultado em 2026-10-31", "Constituição da República Federativa do Brasil de 1988 — https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm — consultado em 2026-10-31"]
notas: ""
costura: "nenhuma"
origem: [{"trecho": "direito-administrativo/a21/s09", "partes": "todas"}]
blocos: [{"titulo": "Propostas inexequíveis e garantia adicional na engenharia", "trecho": "direito-administrativo/a21/s09"}, {"titulo": "Critérios de desempate e ordem de preferência", "trecho": "direito-administrativo/a21/s09"}, {"titulo": "Negociação e fase de habilitação", "trecho": "direito-administrativo/a21/s09"}, {"titulo": "Encerramento: saneamento, revogação, anulação, adjudicação e homologação", "trecho": "direito-administrativo/a21/s09"}]
---
Concluindo o exame da fase de julgamento e avançando até o desfecho do processo licitatório, este terceiro capítulo aborda cinco pontos de presença constante nas provas. Começamos pelos patamares percentuais de inexequibilidade (75%) e de garantia adicional (85%) aplicáveis às obras e serviços de engenharia (Lei 14.133/2021, art. 59, §§ 4º e 5º). Em seguida, estudamos a ordem legal sucessiva dos critérios de desempate e de preferência (art. 60), a negociação de condições mais vantajosas (art. 61), as cinco dimensões da fase de habilitação (arts. 62 a 70) e, por fim, os atos decisórios da autoridade superior no encerramento da licitação: saneamento, revogação, anulação, adjudicação e homologação (arts. 71 e 147).

> [!objetivos]
> - Calcular os limiares de inexequibilidade (75%) e de garantia adicional (85%) nas obras e serviços de engenharia.
> - Aplicar na ordem legal os critérios de desempate e as regras subsidiárias de preferência entre propostas empatadas.
> - Identificar a dinâmica da negociação de condições mais vantajosas e as cinco dimensões da fase de habilitação.
> - Diferenciar retorno de fase, revogação, anulação, adjudicação e homologação no encerramento da licitação.

## Propostas inexequíveis e garantia adicional na engenharia

Ofertas com preços manifestamente inexequíveis ou superiores ao orçamento estimado são desclassificadas (Lei 14.133/2021, art. 59, III). Especificamente nas licitações de **obras e serviços de engenharia**, a lei fixou dois referenciais matemáticos sobre o valor orçado pela Administração: o corte de **75% (setenta e cinco por cento)** para caracterizar a inexequibilidade e a faixa abaixo de **85% (oitenta e cinco por cento)** para exigir garantia adicional (Lei 14.133/2021, art. 59, §§ 4º e 5º).

> [!lei] Lei 14.133/2021, art. 59, §§ 4º e 5º
> "§ 4º No caso de obras e serviços de engenharia, serão consideradas inexequíveis as propostas cujos valores forem inferiores a 75% (setenta e cinco por cento) do valor orçado pela Administração.
> § 5º Nas contratações de obras e serviços de engenharia, será exigida garantia adicional do licitante vencedor cuja proposta for inferior a 85% (oitenta e cinco por cento) do valor orçado pela Administração, equivalente à diferença entre este último e o valor da proposta, sem prejuízo das demais garantias exigíveis de acordo com esta Lei."

Para visualizar rapidamente o enquadramento de qualquer proposta em uma obra cujo orçamento estimado pela Administração seja de **R$ 1.000.000,00**, acompanhe o fluxograma e a tabela comparativa abaixo:

```mermaid Faixas de preço da proposta em obras e serviços de engenharia (art. 59, §§ 4º e 5º)
flowchart LR
    F1["Acima de 100% do orçado (> R$ 1 milhão)"] --> D1["Desclassificada por sobrepreço (salvo redução na negociação)"]
    F2["De 85% a 100% do orçado (R$ 850 mil a R$ 1 milhão)"] --> D2["Exequível normal (sem garantia adicional)"]
    F3["De 75% a menos de 85% do orçado (R$ 750 mil a < R$ 850 mil)"] --> D3["Exequível, mas EXIGE GARANTIA ADICIONAL (85% do orçado − proposta)"]
    F4["Inferior a 75% do orçado (< R$ 750 mil)"] --> D4["Reputada INEXEQUÍVEL pelo § 4º do art. 59"]
```

| Faixa percentual sobre o orçamento da Administração | Enquadramento jurídico (Lei 14.133/2021, art. 59, §§ 4º e 5º) | Simulação prática (Orçamento = R$ 1.000.000,00) |
|---|---|---|
| **Acima de 100% do valor orçado** | **Desclassificada** caso o licitante não aceite baixar o preço até o limite orçado durante a negociação (art. 59, III, e art. 61, § 1º). | Oferta de R$ 1.080.000,00. |
| **Entre 85% (inclusive) e 100% do orçado** | **Exequível ordinária**: o vencedor presta apenas a garantia contratual comum prevista no edital, sem acréscimo. | Oferta de R$ 900.000,00 (90% do orçado). |
| **Entre 75% (inclusive) e menos de 85% do orçado** | **Exequível com cautela**: obriga o vencedor a prestar **garantia adicional** igual à subtração entre **85% do valor orçado** e o **valor da proposta** (§ 5º). | Oferta de 800 mil reais (80% do orçado) → Garantia adicional = 850 mil − 800 mil = **50 mil reais**. |
| **Abaixo de 75% do valor orçado** | Reputada **inexequível** pela literalidade legal (§ 4º), admitindo-se diligência probatória segundo a jurisprudência do TCU (Súmula 262). | Oferta de 700 mil reais (70% do orçado). |

> [!pegadinha] Cálculo da garantia adicional e mudança em relação à Lei 8.666/1993
> Cuidado com dois erros comuns em prova:
> 1. Na antiga Lei 8.666/1993, os cortes na engenharia eram de 70% e 80%; na **Lei 14.133/2021**, eles subiram para **75% (inexequibilidade)** e **85% (garantia adicional)**;
> 2. A garantia adicional calcula-se, segundo o manual de licitações do TCU, pela diferença entre **85% do valor orçado** e a proposta. Atenção: a redação do § 5º ("diferença entre este último e o valor da proposta") também admite a leitura pela diferença entre o valor orçado inteiro e a proposta; confira o que a questão pede. Se o orçamento é de 100 mil reais (85% = 85 mil reais) e a proposta vencedora foi de 78 mil reais, a garantia adicional será de **7 mil reais** (85 mil − 78 mil).

## Critérios de desempate e ordem de preferência

Verificando-se igualdade entre duas ou mais propostas, a Administração deve aplicar os **quatro critérios de desempate** na exata **ordem sequencial** fixada pelo *caput* do art. 60 da Lei 14.133/2021. Caso a igualdade persista após os quatro critérios, aplicam-se sucessivamente as **quatro regras de preferência** do § 1º do art. 60 (sem prejuízo do empate ficto das microempresas e empresas de pequeno porte da Lei Complementar 123/2006, ressalvado no § 2º).

> [!lei] Lei 14.133/2021, art. 60, *caput*, I a IV
> "Art. 60. Em caso de empate entre duas ou mais propostas, serão utilizados os seguintes critérios de desempate, nesta ordem:
> I - disputa final, hipótese em que os licitantes empatados poderão apresentar nova proposta em ato contínuo à classificação;
> II - avaliação do desempenho contratual prévio dos licitantes, para a qual deverão preferencialmente ser utilizados registros cadastrais para efeito de atesto de cumprimento de obrigações previstos nesta Lei;
> III - desenvolvimento pelo licitante de ações de equidade entre homens e mulheres no ambiente de trabalho, conforme regulamento;
> IV - desenvolvimento pelo licitante de programa de integridade, conforme orientações dos órgãos de controle."

Compare na tabela a seguir a escada completa do desempate e as pegadinhas de prova em cada degrau:

| Ordem sucessiva | Critério ou preferência (Lei 14.133/2021, art. 60) | Ponto de atenção para a prova |
|---|---|---|
| **1º Critério (*caput*, I)** | **Disputa final**: os empatados enviam nova proposta logo após a classificação. | É sempre a primeira tentativa de desempate na sessão. |
| **2º Critério (*caput*, II)** | **Desempenho contratual prévio**, aferido preferencialmente no registro cadastral de atesto. | Premia o bom histórico em contratos administrativos anteriores. |
| **3º Critério (*caput*, III)** | **Ações de equidade entre homens e mulheres** no ambiente laboral (conforme regulamento). | Vem **antes** do programa de integridade! |
| **4º Critério (*caput*, IV)** | **Programa de integridade** (*compliance*), segundo diretrizes dos órgãos de controle. | Quarto critério principal do *caput*. |
| **1ª Preferência (§ 1º, I)** | Empresas sediadas no **território do Estado ou do DF** do órgão estadual/distrital licitante; ou, em **licitação municipal**, no **território do Estado onde se situa o Município**. | **Pegadinha clássica**: na licitação de um Município, a preferência é para empresas sediadas no **Estado** daquele Município, e **não** restrita ao território municipal! |
| **2ª Preferência (§ 1º, II)** | **Empresas brasileiras**. | Critério de nacionalidade societária. |
| **3ª Preferência (§ 1º, III)** | Empresas que invistam em **pesquisa e desenvolvimento (P&D) de tecnologia no Brasil**. | Fomento à inovação tecnológica interna. |
| **4ª Preferência (§ 1º, IV)** | Empresas que comprovem **práticas de mitigação** de gases de efeito estufa (Lei 12.187/2009 — Política Nacional sobre Mudança do Clima). | Sustentabilidade ambiental e climática. |
| **Solucao residual** | **Sorteio público** (previsto em regulamento caso todas as etapas acima terminem empatadas). | Ao contrário da Lei 8.666/1993 e da Lei 13.303/2016 (Lei das Estatais), a Lei 14.133/2021 não escreveu a palavra "sorteio" no art. 60, mas o regulamento o adota em último caso. |

## Negociação e fase de habilitação

Encerrado o julgamento, o agente ou comissão de contratação **poderá negociar condições mais vantajosas com o primeiro colocado** (Lei 14.133/2021, art. 61, *caput*). Se a oferta do líder ainda estiver acima do orçamento estimado e ele se recusar a baixá-la até o teto, será desclassificado. Nessa hipótese, a negociação poderá ser feita com os **demais licitantes**, respeitada a ordem de classificação inicialmente estabelecida (Lei 14.133/2021, art. 61, § 1º). A negociação é conduzida pelo agente ou comissão de contratação, na forma de regulamento, e seu resultado é divulgado a todos os licitantes e juntado aos autos (art. 61, § 2º).

Passa-se então à **fase de habilitação**, destinada a conferir os documentos que comprovam a aptidão do licitante para executar o objeto (Lei 14.133/2021, art. 62, *caput*). A habilitação abrange **quatro grupos de qualificações** listados nos incisos I a IV do art. 62 (desdobrando-se o inciso III nas vertentes fiscal, social e trabalhista):

```mermaid Dimensões da fase de habilitação na Lei 14.133/2021 (arts. 62 a 69)
flowchart TD
    H["Habilitação (art. 62)"] --> H1["I - Jurídica (art. 66): existência legal da pessoa e autorização para funcionar"]
    H --> H2["II - Técnica (art. 67): qualificação técnico-profissional e técnico-operacional"]
    H --> H3["III - Fiscal, social e trabalhista (art. 68): CPF/CNPJ, Fazendas, FGTS, CNDT e art. 7º, XXXIII, da CF"]
    H --> H4["IV - Econômico-financeira (art. 69): balanços dos 2 últimos exercícios e certidão negativa de falência"]
```

| Dimensão da habilitação | Base legal | Documentos e limites legais essenciais |
|---|---|---|
| **Habilitação jurídica** | Art. 66 | Comprova a existência legal da pessoa e a capacidade para contrair obrigações (registro comercial, estatuto ou contrato social e eventual autorização de funcionamento). |
| **Qualificação técnica** | Art. 67 | Abrange a qualificação **técnico-profissional** (profissional com acervo técnico) e a **técnico-operacional** (atestados da própria empresa). Os atestados só podem ser exigidos em parcelas de relevância com valor **≥ 4%** do total estimado, limitando-se os quantitativos mínimos a **até 50%** dessas parcelas (art. 67, §§ 1º e 2º). |
| **Fiscal, social e trabalhista** | Art. 68 | CPF/CNPJ; inscrição estadual/municipal; regularidade perante as Fazendas federal, estadual e municipal, a **Seguridade Social**, o **FGTS** e a **Justiça do Trabalho** (CNDT); e proibição de trabalho noturno/perigoso/insalubre a menores de 18 anos e de qualquer trabalho a menores de 16 anos, salvo aprendiz a partir de **14 anos** (CF, art. 7º, XXXIII). |
| **Econômico-financeira** | Art. 69 | Demonstra a saúde financeira por índices objetivos do edital, exigindo-se os **balanços e demonstrações contábeis dos 2 (dois) últimos exercícios sociais** (ou apenas do último, se a empresa tiver menos de 2 anos de criação — § 6º) e a **certidão negativa de feitos sobre falência**. |

> [!bizu] Cinco regras de ouro sobre o procedimento de habilitação (arts. 63, 64 e 70)
> - **Apenas do vencedor (art. 63, II)**: os documentos de habilitação são exigidos **somente do licitante vencedor**, salvo quando houver inversão de fases.
> - **Regularidade fiscal sempre após o julgamento (art. 63, III)**: mesmo que ocorra inversão de fases, as certidões de **regularidade fiscal** só são cobradas **após o julgamento das propostas** e unicamente do mais bem classificado.
> - **Reserva de cargos para PcD e reabilitados (art. 63, IV)**: o licitante deve declarar que cumpre a reserva legal de vagas para pessoas com deficiência e reabilitados da Previdência Social.
> - **Vedação a documentos novos e exceção de diligência (art. 64, I e II)**: entregues os documentos, não cabe substituí-los nem juntar novos, **salvo em diligência** para: (i) complementar dados sobre documentos já entregues visando apurar **fatos preexistentes à abertura do certame**; ou (ii) **atualizar documentos cujo prazo de validade expirou** após o recebimento das propostas.
> - **Dispensa de habilitação (art. 70, III)**: pode ser dispensada (total ou parcialmente) nas contratações para **entrega imediata**, nas compras de valor **inferior a 1/4 do limite de dispensa por valor** (art. 75, II) e em produtos para **pesquisa e desenvolvimento (P&D) até R$ 392.952,63** (valor vigente desde 1º/1/2026, Decreto nº 12.807/2025; o texto original da lei fixava R$ 300 mil).

## Encerramento: saneamento, revogação, anulação, adjudicação e homologação

Superadas as fases de julgamento e habilitação e julgados eventuais recursos administrativos, os autos sobem à **autoridade superior**, que adotará uma entre quatro providências decisórias (Lei 14.133/2021, art. 71, *caput*, I a IV):

> [!lei] Lei 14.133/2021, art. 71, *caput* e §§ 1º a 3º
> "Art. 71. Encerradas as fases de julgamento e habilitação, e exauridos os recursos administrativos, o processo licitatório será encaminhado à autoridade superior, que poderá:
> I - determinar o retorno dos autos para saneamento de irregularidades;
> II - revogar a licitação por motivo de conveniência e oportunidade;
> III - proceder à anulação da licitação, de ofício ou mediante provocação de terceiros, sempre que presente ilegalidade insanável;
> IV - adjudicar o objeto e homologar a licitação.
> § 1º Ao pronunciar a nulidade, a autoridade indicará expressamente os atos com vícios insanáveis, tornando sem efeito todos os subsequentes que deles dependam, e dará ensejo à apuração de responsabilidade de quem lhes tenha dado causa.
> § 2º O motivo determinante para a revogação do processo licitatório deverá ser resultante de fato superveniente devidamente comprovado.
> § 3º Nos casos de anulação e revogação, deverá ser assegurada a prévia manifestação dos interessados."

Na Lei 14.133/2021, tanto a **adjudicação** (atribuição formal do objeto ao vencedor) quanto a **homologação** (aprovação final da regularidade do certame) são praticadas pela **autoridade superior** (inciso IV do art. 71). Compare as diferenças clássicas entre a revogação e a anulação do certame:

| Aspecto comparativo | Revogação da licitação (art. 71, II e §§ 2º e 3º) | Anulação da licitação (art. 71, III, §§ 1º e 3º, e arts. 147 a 149) |
|---|---|---|
| **Causa determinante** | Razões de **mérito administrativo** (conveniência e oportunidade) fundadas obrigatoriamente em **fato superveniente comprovado** (§ 2º). | Presença de **ilegalidade insanável** (se o defeito for sanável, a autoridade determina o retorno dos autos para correção — inciso I). |
| **Competência e iniciativa** | Exclusiva da Administração Pública (autoridade superior). | Administração (**de ofício** ou por **provocação de terceiros**) ou Poder Judiciário. |
| **Efeitos e contraditório** | Efeitos prospectivos (*ex nunc*); exige **prévia manifestação dos interessados** (§ 3º). | Desconstitui os atos viciados e os dependentes (*ex tunc*; a modulação por até 6 meses, prorrogável uma vez, do art. 148, § 2º, é regra da nulidade do **contrato**), exige **contraditório prévio** (§ 3º) e impõe apurar responsabilidades (§ 1º). |

Atenção especial merece o filtro consequencialista do art. 147 da Lei 14.133/2021: mesmo diante de um vício insanável, a suspensão ou a **declaração de nulidade** só será decretada se constituir **medida de interesse público**, após avaliar impactos econômicos, sociais, ambientais e os custos de paralisação e de nova licitação. Se anular causar dano maior ao interesse público do que manter o ajuste, o poder público **optará pela continuidade do contrato**, resolvendo a irregularidade em perdas e danos e punindo quem deu causa ao vício (art. 147, parágrafo único). Caso a nulidade seja efetivamente pronunciada, a Administração continua obrigada a **indenizar o contratado** pelo que ele executou até a data em que a nulidade for declarada ou tornada eficaz e por outros prejuízos regularmente comprovados, desde que a nulidade não lhe seja imputável, promovendo-se a responsabilização de quem lhe deu causa (art. 149).

## Mapa da seção

| Tema central | Base na Lei 14.133/2021 | Regra-chave para a prova |
|---|---|---|
| **Inexequibilidade e garantia na engenharia** | Art. 59, §§ 4º e 5º | Proposta **< 75%** do orçado = **inexequível**. Proposta **≥ 75% e < 85%** do orçado = exige **garantia adicional** igual a (85% do orçado − valor da proposta). |
| **Ordem de desempate** | Art. 60, *caput*, I a IV | 1º) Disputa final → 2º) Desempenho contratual prévio → 3º) Equidade entre homens e mulheres → 4º) Programa de integridade. |
| **Preferência subsidiária** | Art. 60, § 1º, I a IV | 1º) Sediadas no Estado/DF (mesmo em licitação municipal!) → 2º) Empresas brasileiras → 3º) Investimento em P&D no País → 4º) Mitigação climática (Lei 12.187/2009). |
| **Habilitação** | Arts. 62 a 70 | Cobrada só do vencedor (salvo inversão). Regularidade fiscal **sempre após o julgamento**. Balanços dos **2 últimos exercícios**. Dispensável em entrega imediata, compras < 1/4 da dispensa e P&D até R$ 392.952,63 (2026). |
| **Encerramento do certame** | Arts. 71 e 147 a 149 | **Adjudicação e homologação** cabem ambas à **autoridade superior**. Revogação exige **fato superveniente comprovado**. Revogação e anulação exigem **contraditório prévio**. |

### Para fixar

- Nas obras e serviços de engenharia, propostas inferiores a 75% do valor orçado são consideradas inexequíveis, enquanto propostas inferiores a 85% (e iguais ou superiores a 75%) exigem garantia adicional equivalente à diferença entre 85% do orçado e o valor ofertado (art. 59, §§ 4º e 5º).
- A ordem legal dos quatro critérios principais de desempate é: disputa final, avaliação de desempenho contratual prévio, ações de equidade entre homens e mulheres no trabalho e programa de integridade (art. 60, *caput*).
- Na primeira preferência subsidiária de desempate em licitações municipais, o benefício alcança as empresas estabelecidas no território do Estado em que o Município se localiza, e não apenas no território municipal (art. 60, § 1º, I).
- As certidões de regularidade fiscal são cobradas, em qualquer cenário procedimental, unicamente do concorrente colocado em primeiro lugar e sempre depois de concluído o julgamento das ofertas (art. 63, III).
- No encerramento da licitação, tanto a adjudicação quanto a homologação competem à autoridade superior, e qualquer decisão de revogação ou anulação exige prévia manifestação dos interessados (art. 71, IV e § 3º).
- A declaração de nulidade requer análise prévia das consequências econômicas e sociais para verificar se atende ao interesse público, sem eximir a Administração de indenizar o contratado a quem a nulidade não seja imputável pelo que executou até a declaração ou eficácia da nulidade e por outros prejuízos comprovados (arts. 147 e 149).
