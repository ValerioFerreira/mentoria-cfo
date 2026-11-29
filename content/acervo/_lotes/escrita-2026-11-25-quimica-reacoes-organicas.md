# Relatório de escrita: Química, Reações orgânicas (AGENTE-ESCRITA-20, 2026-11-25)

## Seções
| Seção | Status | Palavras / referência | Visuais | Quadros | Cobertura | Importância |
| --- | --- | --- | --- | --- | --- | --- |
| quimica/classificacao-reacoes-organicas | PRONTO_PARA_REVISAO | 2098 / 3430 (61%) | 8 | 8 | 0,63 | BASE (11) |
| quimica/reacoes-adicao | PRONTO_PARA_REVISAO | 3179 / 5800 (55%) | 8 | 12 | 0,61 | BASE (10) |
| quimica/reacoes-eliminacao | PRONTO_PARA_REVISAO | 1596 / 2750 (58%) | 5 | 6 | 0,61 | BASE |
| quimica/reacoes-substituicao | PRONTO_PARA_REVISAO | 4095 / 8150 (50%) | 15 | 13 | 0,68 | BASE |
| quimica/oxidacao-reducao-organica | PRONTO_PARA_REVISAO | 2508 / 4460 (56%) | 8 | 9 | 0,63 | MEDIA |
| quimica/esterificacao-grignard-biodiesel | PRONTO_PARA_REVISAO | 1673 / 2610 (64%) | 6 | 6 | 0,66 | BASE |

Validador: 0 erros e 0 avisos nas seis. check_citations: nenhuma citação legal (0 inexistentes). Os SMILES das figuras de molécula foram lidos no RDKit e as fórmulas conferem com os rótulos.

## Fixação
| Seção | Questões | Bancas | Inéditas novas |
| --- | --- | --- | --- |
| classificação | 4 | AOCP 2, Inédita MentorIA (já no banco) 2 | 0 |
| adição | 5 | AOCP 3, Inédita MentorIA 2 | 0 |
| eliminação | 4 | Inédita MentorIA 4 (não há outras candidatas) | 0 |
| substituição | 5 | AOCP 4, Inédita MentorIA 1 | 0 |
| oxidação e redução | 4 | AOCP 3, Inédita MentorIA 1 | 0 |
| esterificação | 4 | AOCP 2, Inédita MentorIA 2 | 0 |

Descarte: tec_3756006 (balanceamento de transesterificação): as fórmulas do enunciado são incoerentes (álcool C5H5OH e éster que não fecham a equação). Rever a questão no banco. tec_2906784 e tec_2906787 têm figura (equação em imagem), mas enunciado e resposta se entendem sem ela.

## Fontes oficiais ou de referência abertas
- W. Reusch, Virtual Textbook of Organic Chemistry (Michigan State University, em organicchemistrydata.org): alcanos, haletos de alquila, aromáticos (duas páginas), alcenos, carbonilas; ácidos carboxílicos, oxidações seletivas e organometálicos apenas por resumo de busca.
- IUPAC Gold Book (tióis, sulfetos, ácidos sulfônicos), por resumo de busca.
- ANP, página de biodiesel (primeiros 100 mil caracteres).
- JoVE (efeito de peróxido), por resumo de busca.
- OpenStax Organic Chemistry (ver pendências).

## Erros encontrados no material-base
- a21, págs. 17-18: apresenta a adição 1,4 em dieno conjugado como sempre majoritária; depende da temperatura (1,2 a frio, 1,4 a quente).
- a21, pág. 54: confunde os carbonos alfa e beta no mecanismo E2.
- a22, pág. 19: trata o fluoreto como bom grupo de saída (é o pior dos haletos).
- a22, págs. 24 (questão do p-cloronitrobenzeno): explica a troca de Cl por NH2 como SN1 com carbocátion no anel; é substituição nucleofílica aromática por adição e eliminação.
- a22, pág. 33: iguala "desativador" a "meta dirigente"; halogênios desativam e dirigem para orto e para.
- a22, págs. 12 e 56: sinal errado no cálculo do NOX (ligação com O ou outro átomo mais eletronegativo vale +1, não -1).
- a22, pág. 9: oxigênio do diol com NOX -1 na explicação.
- a22, pág. 61: oxidação de cicloalcano dá diácido, e o texto diz "diálcool".
- a22, pág. 62: diz que a oxidação de álcoois libera H2 (nas condições citadas forma-se água).
- a22, pág. 63: reativo de Fehling descrito com Cu+ (é Cu2+).
- a22, pág. 71: chama NaBH4 e LiAlH4 de agentes que "oxidam".
- a22, pág. 98: estequiometria errada da reação de ácido carboxílico com Grignard.

## Conferido e não conferido
Equações balanceadas e contas dos exercícios refeitas à mão. Sem fonte aberta, por serem conhecimento escolar consolidado: estabilidade de carbocátions, radicais e carbânions; hidroboração; temperaturas de 140 e 170 °C da desidratação do etanol; produto de Hofmann; teste de Lucas; teste de Baeyer; produtos de CO2 na oxidação enérgica de CH2 terminal; ácido adípico; síntese de Wurtz; descarboxilação com cal sodada; origem do oxigênio na esterificação de Fischer; estequiometria e catalisadores do biodiesel; "odorizante de gás combustível".

## PENDÊNCIAS para o revisor
- OpenStax: o orquestrador mandou parar de acessar a OpenStax (o rodapé restringe uso por IA; a decisão cabe ao dono). Três seções redigidas antes do aviso citam e usaram páginas dela e foram mantidas: quimica/classificacao-reacoes-organicas (6.1, 6.2, 6.3, 10.8), quimica/reacoes-adicao (6.1, 8.2, 8.4, 8.6, 9.3, 9.4, 14.2, 14.3, 19.4, 19.10) e quimica/reacoes-eliminacao (6.1, 11.7, 17.6). Decidir se as citações ficam ou se a conferência deve ser refeita em outra fonte.
- Substituição ficou em 50% da referência (limite inferior da faixa); o material-base tem muito texto de ligação, mecanismos repetidos e questões comentadas.
- Compostos sulfurados (edital geral:3.1d) cobertos de forma curta dentro de substituição.
- Combustão aparece brevemente em oxidação e redução; o assunto completo é de quimica/fogo-combustao (repetição proposital).
- Conferir no PDF os diagramas mermaid e as figuras de moléculas.

## Limites da autorrevisão
Uma releitura de correção durante a redação, concentrada em equações, contas e regras; não foram feitas três leituras integrais separadas.
