# Escrita 2026-11-24 — informatica/calc (LibreOffice Calc) — AGENTE-ESCRITA-04

## Seções e status

| Seção | Status | Imp. | Palavras / ref. | Visuais | Quadros | Cobertura | Fixação (banco) |
|---|---|---|---|---|---|---|---|
| calc-interface-menus | PRONTO_PARA_REVISAO | ALTA | 2306 / 2550 | 10 | 6 | 0,69 | 5 (AOCP 5) |
| calc-formulas-referencias | **RASCUNHO** (1 erro) | MÉDIA | 2180 / 2950 | 11 | 7 | 0,61 | 5 (AOCP 5) |
| calc-funcoes-matematicas | PRONTO_PARA_REVISAO | MÉDIA | 1801 / 2450 | 9 | 8 | 0,66 | 4 (AOCP 4) |
| calc-funcoes-estatisticas-pesquisa | PRONTO_PARA_REVISAO | MÉDIA | 1644 / 2270 | 8 | 6 | 0,61 | 5 (AOCP 3, IGEDUC 1, Inédita MentorIA do banco 1) |
| calc-funcoes-logicas-texto-data-detetive | PRONTO_PARA_REVISAO | ALTA | 1874 / 2670 | 10 | 7 | 0,61 | 6 (AOCP 4, Inédita MentorIA do banco 2) |

Nenhuma inédita nova. Avisos restantes: nenhum. Citações de artigo: 0 (0 inexistentes). Cópia acusada: 0.

Descartes:
- tec_2775547 (interface): gabarito discutível; o Calc executa macros em Python ligadas à planilha.
- tec_4162285 (referências): PRODUTO não é o nome da função no Calc em português (MULT); há duas alternativas com erro.

## PENDÊNCIAS para o revisor

1. **calc-formulas-referencias, ERRO "não use LaTeX"**. Falso positivo: a regra `\$[^$\n]+\$` casa com referências de planilha (`$A$1`, `$D$1`, `$A1+B$2`, `$Planilha2.A1`), mesmo entre crases e em mermaid. Todas as ocorrências acusadas foram listadas e são referências. Sem solução dentro das regras (o cifrão de largura dupla é proibido). Decidir: ajustar o validador (ignorar código em linha e blocos) ou liberar; depois mudar `.md` e `.fixacao.json` para PRONTO_PARA_REVISAO. O briefing antigo diz que "$A$1" passa, e a seção `excel-formulas-referencias` (não é minha, consta APROVADO) acusa hoje o mesmo erro.
2. **Atalho de precedentes**: usei `Shift+F9` (ajuda 7.0, 7.4, 7.6 e atual); o material-base traz `Shift+F7`. O texto avisa dos dois.
3. **tec_3143818** (Proteger planilha, 7.0, "Inserir linhas"): as opções de inserir e excluir linhas e colunas na janela não foram conferidas em página oficial. Conferir no programa ou retirar a questão (sobram 4).
4. **Afirmações não conferidas em página aberta** (conhecimento do programa): cores do realce de valores; campo Idioma na barra de status; itens dos menus Arquivo, Estilos e parte de Exibir (as páginas desses menus do Calc não abriram); opções de Proteger planilha; sentido da seta do Detetive; nomes das etapas 2 a 4 do assistente de gráfico; descrição do CSV (uma planilha); FATORIAL de decimal usa a parte inteira; EXT.TEXTO, NÚM.CARACT, ARRUMAR (só a lista de funções foi vista).
5. As fontes de ajuda são da versão "latest" em pt-BR (e 7.x para atalhos).

## O que mudou em cada correção

Nas cinco: os textos migrados foram **reescritos por inteiro** (não só por Edit), porque os problemas eram generalizados: remissões a páginas, exemplos do material-base, diagramas sem acentuação, linguagem rebuscada, lacunas e a parte "Exercícios Práticos e Questões Comentadas" com questões dentro da teoria (retirada, também de `blocos`). Os demais títulos `##` foram mantidos. Fixações: mantidas as questões antigas que servem, prefixos trocados para "Correta:"/"Errada:", questões acrescentadas; `origemFixacao` e `trecho` preservados. Resposta item a item em cada `.revisao.md`.

- Interface: menus que faltavam, abas, proteção de planilha; parte nova "Tabelas de dados, destaque e exportação" (incluída em `blocos`); retirados ".formula" e o atalho de foco na Caixa de nome; comentário de tec_4014294 sem o atalho do Autofiltro não conferido.
- Referências: `F4` (não `Shift+F4`); precedência oficial (negação acima de `^`); `;` separa argumentos, `!` interseção, `~` união; alça de preenchimento; referências a outro arquivo.
- Matemáticas: ABS, ALEATÓRIO, RAIZ, POTÊNCIA, MDC, TETO, ARREDMULTB, variantes de arredondamento; sinal do MOD.
- Estatísticas e pesquisa: MODO em empate devolve o menor valor; exemplos e tabelas próprios.
- Lógicas, texto, data: serial de datas corrigido (31/12/1899 = 1); NÃO, CONCATENAR, atalhos (parte nova "Atalhos de teclado do Calc", em `blocos`); Detetive.

## Fontes oficiais principais

Ajuda do LibreOffice (help.libreoffice.org, pt-BR): operadores, atalhos de planilha e gerais, barra de fórmula, barra de status, menus Dados e Planilha, funções lógicas, de texto, matemáticas, estatísticas, de planilha, data e hora, DIA.DA.SEMANA, Detetive, séries; notas da versão 7.4 (16.384 colunas); linha do tempo em libreoffice.org.

## Erros do material-base

- DIA.DA.SEMANA(3) e (14): as datas indicadas estão deslocadas um dia (3 é 02/01/1900; 14 é 13/01/1900); data inicial padrão é 30/12/1899 como dia zero.
- Explicação final de INT e TRUNCAR com os comportamentos trocados.
- `;` apresentado como operador de união (no Calc a união é `~`).
- `Shift+F7` para precedentes.
- Observação sobre a ajuda oficial: a tabela de tipos de DIA.DA.SEMANA diz que o tipo 2 começa no domingo, mas o exemplo da própria página confirma segunda-feira = 1 (segui o exemplo).

## Dúvidas e repetições

- Atalhos como `F2`, `F4`, `Ctrl+F2`, `Ctrl+F8`, `Ctrl+1` aparecem em mais de uma seção (cada uma é autossuficiente).
- Gráficos (item geral:7.5) ficaram resumidos em calc-funcoes-logicas-texto-data-detetive, cujo título não os menciona; avaliar se merecem seção própria.

## Limites da autorrevisão

Conferi os cálculos dos exemplos e as regras centrais contra a ajuda oficial durante a redação e rodei o validador. **Não fiz as três releituras integrais separadas** (banca, iniciante, forma) dos arquivos gravados. O PDF e as figuras (svg e mermaid) não foram renderizados.
