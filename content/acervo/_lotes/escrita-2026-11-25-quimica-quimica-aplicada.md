# Relatório de escrita: Química, Química aplicada (AGENTE-ESCRITA-20, 2026-11-25)

## Seções
| Seção | Status | Palavras / referência | Visuais | Quadros | Cobertura | Importância |
| --- | --- | --- | --- | --- | --- | --- |
| quimica/petroleo-combustiveis | PRONTO_PARA_REVISAO | 4531 / 10140 (45%) | 11 | 16 | 0,71 | BASE (7) |
| quimica/polimeros | PRONTO_PARA_REVISAO | 835 / 600 (139%) | 6 | 4 | sem texto-fonte (complemento) | ALTA (98) |
| quimica/siderurgia | PRONTO_PARA_REVISAO | 947 / 730 (130%) | 4 | 4 | sem texto-fonte (complemento) | ALTA (98) |
| quimica/fogo-combustao | PRONTO_PARA_REVISAO | 1637 / 1750 (94%) | 8 | 6 | 0,66 | ALTA (98) |
| quimica/produtos-perigosos-fds | PRONTO_PARA_REVISAO | 1080 / 990 (109%) | 7 | 4 | sem texto-fonte (complemento) | ALTA (98) |
| quimica/agua-tratamento (item FIXACAO) | .md não tocado; Fixação em RASCUNHO | 703 / 3640 no .md atual | - | - | 0,18 no .md atual | ALTA (98) |

Validador: 0 erros nas cinco seções novas. check_citations: 0 inexistentes (em petróleo há uma citação à Lei 9.478/1997, norma que não está no cache de leis; art. 6º conferido no Planalto).

## Avisos restantes
- petróleo: abaixo da faixa usual (45%). As duas aulas-base repetem quase na íntegra gás natural, GLP, etapas do refino e adulteração, e trazem muitas questões comentadas.
- polímeros e siderurgia: acima da faixa (referência muito pequena, de complemento): três itens de edital em polímeros, exercícios resolvidos e, em siderurgia, o comportamento no fogo e a corrosão.

## Fixação
| Seção | Questões | Bancas | Inéditas novas |
| --- | --- | --- | --- |
| petróleo | 6 | AOCP 1, Inédita MentorIA (já no banco) 5 | 0 |
| polímeros | 4 | AOCP 2, Inédita MentorIA 2 | 0 |
| siderurgia | 4 | Inédita MentorIA 4 (não há AOCP/Cebraspe sobre o assunto nas candidatas) | 0 |
| fogo | 4 | Inédita MentorIA 4 | 0 |
| FDS | 5 | AOCP 1, Inédita MentorIA 4 | 0 |
| água | 3 | AOCP 1, Inédita MentorIA 2 | 0 |

Observações: os trechos de química aplicada compartilham um mesmo conjunto de candidatas (c01/s01); exportei com --max 90. As questões mentoria_mcn_quimica_405 e 531 servem ao fogo; 531 não foi repetida na água. mentoria_mcn_quimica_530 (cloração e pH) não foi usada na água porque o .md atual não ensina o efeito do pH; incluir na CORRECAO. Nenhum descarte registrado nos arquivos deste tema.

## Fontes oficiais ou de referência abertas
- Lei 9.478/1997 (Planalto), art. 6º.
- ANP: produção de derivados (primeiros 100 mil caracteres), gasolina (teor de etanol, Resolução CNPE 9/2025); notícia do E30 e curso de refino UFRN/NUPEG por resumo de busca.
- Portaria GM/MS 888/2021 (BVS), consultada para a água (não gerou texto, pois o .md não foi tocado).
- W. Reusch, Virtual Textbook, Polymers.
- CONAMA e UFMG (siderurgia), por resumo de busca.
- CBMDF, manual de comportamento do fogo (PDF no portal do CBMPB), trechos extraídos por busca de termos.
- MTE NR-20, CEVS-RS (NBR 14725), ANTT e NFPA, por resumo de busca.

## Conferido e não conferido
Equações e contas refeitas à mão; SMILES lidos no RDKit. Não conferidos em fonte aberta:
- petróleo: faixas de carbonos das frações, escala API, índice de octanagem 100/0, número de cetano, craqueamento a vapor, Merox, correlações de hidrotratamento, faixa de massa molar do GLP, classificação do carvão; a fórmula do teste da proveta (aumento × 2 + 1) só teve a correção de +1 confirmada por menção fragmentada à NBR 13992 (conferir).
- siderurgia: temperatura acima de 1500 °C, teores de carbono do gusa e do aço, 10,5% de cromo, 550 °C para perda de resistência (vêm do complemento autoral).
- polímeros: PEBD/PEAD, usos de PVAc e poliuretano, teores de enxofre vieram de Reusch ou do complemento.
- FDS: nomes e ordem das 16 seções e significado dos pictogramas vêm do complemento autoral (a página da UNECE recusou o acesso).
- fogo: concentração de 15% de oxigênio e classificação K conferidas no manual do CBMDF; tabela de gases vem do complemento.

## Erros encontrados no material-base e em textos antigos
- a17, pág. 47: equações de combustão incompleta do butano com coeficientes que não fecham (falta o 2 no C4H10).
- a17, pág. 53: propano escrito como C3H6.
- a17/a23: gasolina com 25% de etanol está desatualizada (30% na comum e 25% na premium desde 1/8/2025).
- a23, pág. 17: siglas de hidrodessulfurização e hidrodesnitrogenação trocadas.
- Texto antigo de agua-tratamento.md: "carvão ativado antropogênico" (sem sentido), partes duplicadas e citação a órgão específico (Corpo de Bombeiros) no texto.
- Complemento autoral (Parte 3): apresenta pH 6,0 a 9,0 como recomendação do padrão; na leitura da Portaria 888/2021 não há limite de pH isolado (o intervalo aparece nas tabelas de tempo de contato). Conferir.

## PENDÊNCIAS para o revisor
- quimica/agua-tratamento deve voltar como CORRECAO: .md com status APROVADO, mas com marcas [COSTURA], objetivo vazio, sem Mapa, 12 erros no validador e cobertura 0,18 (faltam flotação, separação magnética, tensão superficial, forças intermoleculares). A Fixação ficou em RASCUNHO. O status "APROVADO" do .md é indevido.
- Líquido combustível: a NR-20 usa mais de 60 até 93 °C, o complemento usa apenas "acima de 60 °C", e o manual do CBMDF adota outro limite para "inflamável" (menor que 80 °C). O texto cita a referência da NR-20 e avisa que outras normas variam.
- Candidata tec_3756006 (transesterificação) com enunciado incoerente: rever no banco (descartada em reações orgânicas).

## Limites da autorrevisão
Uma releitura de correção durante a redação; não foram feitas três leituras integrais separadas. Os diagramas mermaid não foram renderizados.
