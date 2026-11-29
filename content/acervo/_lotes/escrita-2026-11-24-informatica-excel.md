# Escrita — informatica/excel — AGENTE-ESCRITA-03 — 2026-11-24

## Seções e status

| Seção | Status | Palavras / ref. | Visuais | Quadros | Pegadinhas | Cobertura | Importância |
| --- | --- | --- | --- | --- | --- | --- | --- |
| excel-funcoes-matematicas-estatisticas | PRONTO_PARA_REVISAO | 5005 / 7070 (71%) | 17 | 19 | 4 | 0.66 | ALTA (tema) |
| excel-funcoes-pesquisa | PRONTO_PARA_REVISAO | 2507 / 2660 (94%) | 7 | 6 | 2 | 0.63 | ALTA (tema) |
| excel-funcoes-logicas-texto-data | PRONTO_PARA_REVISAO | 2225 / 2340 (95%) | 7 | 8 | 2 | 0.73 | ALTA (tema) |
| excel-graficos-filtros-tabelas-dinamicas | PRONTO_PARA_REVISAO | 3120 / 5130 (61%) | 9 | 6 | 2 | 0.74 | ALTA (tema) |
| excel-auditoria-validacao-consolidacao | PRONTO_PARA_REVISAO | 2455 / 3850 (64%) | 9 | 4 | 1 | 0.65 | ALTA (tema) |
| excel-funcoes-financeiras | PRONTO_PARA_REVISAO | 2419 / 2390 (101%) | 9 | 5 | 1 | 0.76 | ALTA (tema) |
| excel-erros-macros-analise | PRONTO_PARA_REVISAO | 2908 / 3960 (73%) | 7 | 6 | 2 | 0.65 | ALTA (tema) |

## Fixação

- excel-funcoes-matematicas-estatisticas: 6 questões; banco por banca: AOCP 6; inéditas novas: 0. Descartes: nenhum.
- excel-funcoes-pesquisa: 6 questões; banco por banca: AOCP 1, FUMARC 1, Inédita MentorIA 4; inéditas novas: 0. Descartes: tec_2254172 (outro assunto: precedência de operadores); tec_1900924 (outro assunto: precedência de operadores e referências); tec_3401336 (outro assunto: modelo de dados e relações entre tabelas).
- excel-funcoes-logicas-texto-data: 6 questões; banco por banca: AOCP 6; inéditas novas: 0. Descartes: tec_3558723 (outro assunto: função financeira LUCRO).
- excel-graficos-filtros-tabelas-dinamicas: 6 questões; banco por banca: AOCP 4, IGEDUC 1, IBADE 1; inéditas novas: 0. Descartes: nenhum.
- excel-auditoria-validacao-consolidacao: 4 questões; banco por banca: Inédita MentorIA 3; inéditas novas: 1. Descartes: mentoria_mcn_informatica_170_063bd0 (outro assunto: função financeira VF); mentoria_mcn_informatica_171_35e38f (outro assunto: função financeira VP); mentoria_mcn_informatica_277_079108 (outro assunto: função financeira VP).
- excel-funcoes-financeiras: 5 questões; banco por banca: AOCP 1, Inédita MentorIA 4; inéditas novas: 0. Descartes: nenhum.
- excel-erros-macros-analise: 4 questões; banco por banca: AOCP 1, Inédita MentorIA 2; inéditas novas: 1. Descartes: tec_1932364 (outro assunto: função financeira NPER); tec_1125601 (outro assunto: atalho de Formatar Células); mentoria_mcn_informatica_173_187654 (outro assunto: função financeira PGTO).

## Avisos restantes

- Nenhum aviso e nenhum erro nas sete seções; check_citations sem citações inexistentes.

## O que mudou em cada correção

- **excel-funcoes-matematicas-estatisticas**: Costura feita (abertura, objetivos, Mapa e Para fixar) e objetivo preenchido. Acrescentados: categorias de funções, função ABS (tópico da ficha sem texto próprio), aninhamento e Inserir Função. Corrigidos: CONTAR.VAZIO também conta fórmulas que devolvem texto vazio (o texto dizia o contrário); CONT.NÚM com valores digitados na fórmula; PI com argumento é recusado na digitação; MODO é função de compatibilidade (MODO.ÚNICO e MODO.MULT); MAIOR/MENOR com k inválido devolve #NÚM! e inversão de argumentos não é erro de sintaxe; separador de milhar retirado das fórmulas; ARRED com negativos; alerta sobre @ e # como separadores retirado. Retiradas legendas numeradas e quadros em excesso. Fixação: de 3 para 6.
- **excel-funcoes-pesquisa**: Objetivo reescrito. Acrescentada a parte ÍNDICE com CORRESP (cobrada nas questões) e os erros #N/D e #REF! do PROCV. Corrigido o exemplo do PROCH (linha 4 da matriz, e não quatro linhas abaixo). PROCX e ÚNICO: indicada a ausência no Excel 2019. Retiradas legendas numeradas. Fixação refeita: saíram duas questões de precedência; entraram cinco.
- **excel-funcoes-logicas-texto-data**: Objetivo reescrito. Incluídos CARACTUNICODE (tópico da ficha que faltava), NÚM.CARACT, UNICODE, MUDAR, a função DATA e o tipo 2 de DIA.DA.SEMANA. Corrigido o exemplo de PROCURAR (o texto usava um caso que não provava a diferença de maiúsculas). Retirados exemplos com nomes de instituição. Fixação: saiu a questão da função financeira LUCRO; entraram quatro AOCP.
- **excel-graficos-filtros-tabelas-dinamicas**: Abertura e objetivo reescritos. Incluídos gráficos de ações, superfície, funil, mapa e combinação, atalhos Alt+F1 e F11, opções de classificação, segmentação de dados e linha do tempo. Corrigidos: gráfico dinâmico não se expande sozinho; dispersão pode ter linhas (frase retirada); bolha representa o valor pelo tamanho. Retiradas menções à banca. Fixação: de 3 para 6.
- **excel-auditoria-validacao-consolidacao**: Costura feita e objetivo preenchido. Retiradas as partes Quadro Sinóptico (virou o Mapa) e Questões Comentadas (questão não vai na teoria), e as linhas e questões sobre VF/VP, que pertencem à seção de funções financeiras; blocos atualizado. Acrescentados precedente e dependente, setas vermelhas, Mostrar Fórmulas, Verificação de Erros, outras formas de consolidar e Power Query. Corrigidos: Contagem na consolidação; restrição dos vínculos (origem e destino na mesma planilha). Fixação refeita: 3 do banco e 1 inédita.
- **excel-funcoes-financeiras**: Costura feita e objetivo preenchido. Corrigido erro numérico: TAXA(12; -1000; 10000) dá cerca de 2,92% ao mês (o texto dizia 3,00%, que só aparece pelo formato sem casas decimais); NPER do exemplo dá 81,3 períodos, ou seja, 82 depósitos. Substituída uma pegadinha sem sentido sobre arredondamento. Incluída tabela de outras funções financeiras. Criada a Fixação (5 do banco).
- **excel-erros-macros-analise**: Costura feita e objetivo preenchido. Retirada a parte Questões Comentadas (uma delas trazia o resultado errado de TAXA); blocos atualizado. Corrigidos: =SOMA(A1 A10) gera #NULO!, não #NOME?; TAXA tenta 20 iterações; .xlsm não é o único formato que guarda macros. Acrescentados opções do Gravar Macro, Central de Confiabilidade, modo de segurança, formas de achar vazios e duplicatas, padronização e relacionamento de dados. Fixação refeita: 3 do banco e 1 inédita.

## Fontes oficiais principais

Páginas de support.microsoft.com abertas em 2026-11-24: CONTAR.VAZIO, MODO, CONT.NÚM, PROCX, PROCV, CORRESP, Criar uma Tabela Dinâmica, TAXA; Consolidar dados (conferida pelo resultado de busca: a URL curta deu 404). A página 'Funções do Excel (por categoria)' vem do texto anterior (consulta de 2026-11-02); não a reabri.

## Erros do material-base

- TAXA(12; -1000; 10000) apresentada como 3,00%; o valor é cerca de 2,92%.
- Valor presente do exemplo de VP citado em um ponto como -3.993,02; o correto é -3.992,71.
- Guia Desenvolvedor habilitada pela Central de Confiabilidade; o caminho é Opções, Personalizar Faixa de Opções.

## Dúvidas e PENDÊNCIAS para o revisor

- Nenhum erro de validador pendente.
- Afirmações mantidas do texto antigo ou acrescentadas por conhecimento do programa, sem página oficial aberta: menus e atalhos de auditoria, validação, gráficos, formatação condicional, filtros e macros; modo de segurança (Ctrl e /safe); comportamento de MULT, MÉDIAA, SOMA com texto, DATA e DIA.DA.SEMANA; tabela de outras funções financeiras. Vale conferência por amostra.
- Seção de pesquisa: ÍNDICE com CORRESP foi acrescentada (não está na ficha).
- Gráficos: atalho de criação de Tabela retirado por falta de confirmação.
- As duas inéditas (auditoria e erros-macros) são 25% do total de cada arquivo; o banco não tinha questões suficientes.
- Várias questões aproveitadas do banco são 'Inédita MentorIA' (ver contagem por banca): o banco tem poucas reais para auditoria, macros e financeiras.
- Repetições entre seções: precedência de operadores (matemáticas x fórmulas e referências); TAXA em financeiras e erros.

## Limites da autorrevisão

Li integralmente o texto migrado das sete seções antes de corrigir (leitura de correção e de lacunas). Não fiz as três leituras integrais separadas do texto final: depois das edições, conferi pelo validador e pelo conferidor de citações, sem reler os arquivos. Do texto-fonte, li só parte: matemáticas (págs. 88-91), lógicas (132), gráficos (137-140 e 145-146), auditoria (152-162), financeiras (163-168) e erros (171-177); a seção de pesquisa foi conferida pela lista de tópicos da ficha. O texto antigo mantém trechos de estilo rebuscado que não reescrevi, sobretudo em lógicas, pesquisa e financeiras.
