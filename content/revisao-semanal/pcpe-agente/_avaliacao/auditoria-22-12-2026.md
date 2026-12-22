# Auditoria do PDF do Agente PCPE (22/12/2026)

Três auditores independentes leram o PDF montado em 22/12 (214 págs. no arquivo, 186,1 lidas), cada um com uma lente, e depois cada um leu os relatórios dos outros dois e se posicionou (concordo, discordo ou complemento) antes da consolidação:

- **A, exatidão jurídica, contábil e factual:** 2 críticos, 9 importantes, 11 menores;
- **B, didática, cobertura do edital e leitor sozinho:** 2 críticos, 13 importantes, 9 menores;
- **C, layout, paginação e exatas:** 2 críticos, 1 importante, 6 menores. Todas as contas dos 24 temas de exatas e de Contabilidade foram refeitas.

Os relatórios e a discussão ficaram no rascunho da sessão. Resultado: **205 págs. no arquivo e 175,98 lidas**, 7 dias dentro da tolerância, nenhum conteúdo perdido.

## Regra nova: variante do PCPE em vez de mexer na origem
Os temas reaproveitados que mudaram só para o Agente viraram **variantes**: cópia com o mesmo id em `pcpe-agente/<disc>/<tema>.md` + `.ficha.json` (o `theme_file` lê a cópia antes da origem). Assim os cinco PDFs já publicados no R2 não mudam. O validador valida a variante com as seções e a ficha da origem, e o OMITIDO de cartão fora do edital do Agente sai como aviso. Variantes criadas: agentes públicos, processo administrativo, defesa do Estado (`~6869c5`), crimes contra a dignidade sexual e a Administração, prisão e cautelares, investigação preliminar, crime organizado e hediondos, redação oficial, apresentações, redes e internet, funções.

## Aplicado

### Exatidão (temas próprios do PCPE)
- **A1:** legistas e peritos **tomam posse** perante o Secretário (art. 11, I, da Lei 6.425/1972); só aplicam pena.
- **A2/C6:** a Resolução CFC 750/1993 aparece como revogada a partir de 2017 (princípios implícitos na Estrutura Conceitual).
- **A3:** formas de provimento do art. 5º da Lei 6.425 e conceitos pela Lei 6.123; transferência = readaptação (art. 76).
- **A4:** auxílio-moradia com o texto do estatuto (20%/15%) e a Lei 10.913/1993 (95%).
- **A5:** prescrição: falta que também é crime prescreve no prazo penal, salvo abandono de cargo (5 anos).
- **A6:** advertência verbal não está no rol, mas pode ser aplicada (art. 199, parágrafo único).
- **A7:** mapa e cartão da Maria da Penha sem "vítima é sempre mulher" (STF, MI 7.452).
- **A8/C5:** ajuste a valor presente pela taxa efetiva (não 1.200 ÷ 12).
- **A9:** receita diferida com corte de 12 meses (circulante 12.000, não circulante 12.000).
- **A10:** juros a vencer embutidos em títulos são retificadoras (no cartão e no Não confunda).
- **A11:** requisito "sem inquérito" com a ressalva do STF (Tema 22).
- **A12–A22 (menores):** comissão prorrogável só para concluir processos; LC 137/2008 art. 5º, II; regime de caixa fora da contabilidade societária; Juizados "até a metade" e multa como dívida de valor desde a Lei 9.268/1996; lesão leve na Súmula 542; agravante do art. 61, II, f, e Tema 1.197; variação monetária é despesa financeira; revisão dirigida ao Secretário quando a pena foi de diretor; valor justo = preço de saída; DLPA dentro da DMPL; faltas fora das listas (IV, XIII, XVII).
- **C2:** compra com IPI e ICMS: estoque 820 (a partida não fechava).
- **C4:** frete creditado ao Caixa, não ao fornecedor. **C9:** interseção mínima "ou 0, se der negativo".

### Edital e didática
- **Cortes (fora do edital da Portaria 306/2026 ou repetidos):** hardware, controle de constitucionalidade, geometria analítica, trigonometria, variáveis aleatórias (tema novo, guardado em `_cortados/`), contagem e probabilidade de Raciocínio Lógico (fica a de Estatística), intervenção na propriedade. Geometria espacial e exponencial/logaritmo ficaram (problemas geométricos; funções).
- **B1:** processo administrativo sem conselhos militares; Lei 9.784/1999 com impedimento, suspeição, prazos, recurso, revisão e decadência; pegadinha "até o dobro" (federal) × "até 30 dias" (PE); decadência de 5 anos na Lei 11.781 (Lei 18.570/2024).
- **B2:** redação oficial de 0,4 para 1,4 pág. (expedientes, padrão ofício, vocativo e tratamento), conferida no Manual de 2018.
- **B4:** agentes públicos sem os cartões da Lei 8.112; quadro "Lei 8.112/1990 × estatuto de Pernambuco" (estágio de 3 anos pela Constituição).
- **B5:** cartão de problemas de associação e verdade ou mentira (exemplo de solução única, de C).
- **B11/B18:** Microsoft 365 (nuvem, coautoria, salvamento automático, compartilhamento) no lugar do Impress; grupos de discussão em redes.
- **B12:** Legislação Estadual +1,5 pág.: quadro falta → pena com quem aplica, remoção, vantagens e regime de trabalho (policial); licenças e vacância (servidores).
- **B13:** neutralidade: exemplos de bombeiro e de polícia militar fora de agentes públicos; defesa do Estado com Polícia Civil × Polícia Militar e polícia judiciária × administrativa.
- **B15, B17:** sem fé pública e sem medidas assecuratórias (conferido no edital).
- **B22, B23, B24:** sigla PM desdobrada; Lei 12.830 com os §§ 4º e 5º do art. 2º; Lei 12.850 com pena, aumento e perda do cargo.
- **B3/B21:** "Peso na prova" sem prometer proporção exata e "o caderno tem algumas páginas a mais" (só no PDF do PCPE, `PESO_NOVO`).

### Layout e ferramentas
- **C1:** o sumário perdia os três últimos temas de Processo Penal: divisão fixa das colunas (`TOC_FOLHAS`) e conferência automática na montagem (`conteudoPerdido.sumario-entradas`).
- **C3/B19:** "1 1." nos títulos de 4 temas novos; o validador passou a acusar título de cartão com número próprio.
- **Medidas por concurso:** cada medida grava o concurso e o arquivo do tema; o validador e a montagem só usam medida do mesmo arquivo e, havendo, do próprio concurso (antes, a medida de uma variante valia para a origem).
- **`leitor --corrigir`** exclui do placar as questões marcadas `foraDoTema` (regra já documentada, faltava no código).

### Leitor-teste dos temas que mudaram de conteúdo
conjuntos e matrizes 100% (5 fora do tema: quantificadores); estatuto do policial civil 100%; estatuto dos servidores 97,5%; redação oficial 87,5%; apresentações 100% (4 de LibreOffice fora do tema); processo administrativo 100% (5 de conselhos militares fora do tema); agentes públicos 88,9% (4 de detalhe da Lei 8.112 fora do tema). Nenhuma dúvida aberta.

## Não aplicado
- **B14:** "CNA da PRII" já está desdobrado no próprio tema de Morfologia (cartão de colocação pronominal).
- **B20:** o negrito do cartão já decodifica "REI FICA TREPADO" (C e A discordaram da explicação proposta); a ordem das dez etapas confere com o art. 158-B.
- **B16 (registro de preços em licitações):** o tema de intervenção saiu inteiro.
- **C7, C8:** páginas quase vazias foram reavaliadas no PDF remontado: resta só a pág. 149 (duas linhas finais dos Juizados no fim da parte do dia).
- **Neutralidade na origem** (bombeiro em agentes públicos do CFO BM): corrigida só na variante do PCPE; na origem, só com OK do dono, porque repagina os PDFs publicados.

## Para revisão humana
- Gabaritos duvidosos (AXIOMA, retirada só pela rotina com backup): tec_3600290 (estabilidade "no cargo" × "no serviço público"; o leitor marcou a do texto constitucional), tec_2969916.
- Inédita MentorIA `mentoria_mcn_legislacao-pcpe_007` trata transferência como movimentação por necessidade do serviço; a Lei 6.123 (art. 76) a define como readaptação.
- "Demissão a bem do serviço público" vem do art. 206 da Lei 6.123, aplicada ao policial pela remissão do art. 2º da Lei 6.425 (dedução do redator); a Lei 6.425 não fala em plantão (só dedicação integral e 200 horas, art. 25); o art. 31 tem dois incisos "XXII" no cache (o segundo tratado como XXXII).
- Item F38 da ficha do estatuto dos servidores diz "1, 2 e 4 anos" (texto do resumo); a lei e o tema dizem 1, 2 e 5.
- Fora do PCPE: no CFO BM, `direito-constitucional/defesa-estado-ordem-social` mede 3,2 págs. para 2,9 de orçamento desde a remontagem de 21/12 (acréscimos da auditoria do CFHP).
