# Lote 1 — Informática: índice para o revisor

Fechado em 2026-11-24. 41 itens da fila (temas redes-internet, seguranca, excel, calc, windows, hardware). Nada commitado, nada gravado no banco, nenhum PDF gerado.

## Situação

| Grupo | Itens | Estado |
| --- | ---: | --- |
| NOVA prontas para revisão | 23 | 0 erro no validador |
| CORRECAO prontas para revisão | 14 | 0 erro no validador |
| CORRECAO em rascunho | 1 | `calc-formulas-referencias` (1 erro) |
| FIXACAO em rascunho | 3 | `.md` aprovado, mas incompleto |

`check_citations.py`: 0 artigos inexistentes nos 41 itens.

## Relatórios por tema

| Tema | Autor | Relatório |
| --- | --- | --- |
| Redes e nuvem | AGENTE-ESCRITA-01 | `escrita-2026-11-23-informatica-redes-internet-nuvem.md` |
| Segurança | AGENTE-ESCRITA-02 | `escrita-2026-11-24-informatica-seguranca.md` |
| Excel | AGENTE-ESCRITA-03 | `escrita-2026-11-24-informatica-excel.md` |
| Calc | AGENTE-ESCRITA-04 | `escrita-2026-11-24-informatica-calc.md` |
| Windows | AGENTE-ESCRITA-05 | `escrita-2026-11-24-informatica-windows.md` |
| Hardware | AGENTE-ESCRITA-06 | `escrita-2026-11-24-informatica-hardware.md` |

## Pendências que exigem decisão

1. **Três seções "APROVADO" com texto incompleto** (marcas `[COSTURA]`, sem objetivo, Mapa e Para fixar): `controle-acesso-classificacao`, `windows-prompt-comando`, `perifericos-instalacao`. Precisam voltar como CORRECAO. A classificação FIXACAO impediu o autor de tocar no `.md`.
2. **Fixação dessas três:** o banco quase não tem candidatas do assunto.
   - controle de acesso: 1 inédita em 3 (acima de 25%);
   - prompt de comando: 3 questões AOCP fora das candidatas do trecho;
   - periféricos (instalação): 3 inéditas em 3. Rever a classificação do trecho `informatica/c01/s01`.
3. **Validador:** `calc-formulas-referencias` cai na regra de LaTeX por causa de `$A$1`/`$D$1`. A seção `excel-formulas-referencias` (fora do lote, aprovada) acusa o mesmo hoje. Ajustar a regra e depois marcar a seção do Calc e a Fixação como prontas.
4. **Gabaritos para o dono:** `tec_1663461` (nuvem), `tec_2775547` e `tec_4162285` (Calc), `tec_555813`, `tec_2921046` e `tec_347367` (Hardware).
5. **Calc:** conferir `tec_3143818` (opções de Proteger planilha); avaliar seção própria para gráficos; o atalho de precedentes diverge do material-base.

## Onde ler com mais cuidado

Nenhum tema passou pelas três releituras integrais pedidas. Em ordem de risco:

1. **Windows:** muitos caminhos de menu, nomes em português e comportamentos sem conferência oficial; posição da barra de tarefas a confirmar. 10 seções entre 37% e 48% da referência, abaixo da faixa usual: decidir se bastam ou se voltam para ampliar.
2. **Hardware:** fontes lidas só por trechos de busca; números técnicos (DDR, PCIe, USB, mídias, impressoras, monitores) sem conferência. Priorizar placa-mãe, memórias e armazenamento.
3. **Excel e Calc:** menus e atalhos conferidos só em parte; o Excel tem correções de conteúdo no texto antigo que merecem confirmação (lista no relatório).
4. **Segurança:** nas seções migradas, só foi revisto o apontado no parecer e o acrescentado.
5. **Nuvem:** valores de planos e armazenamento mudam com o tempo.

## Repetições entre seções

Registradas nos relatórios: periféricos, drivers, memória virtual e CMOS/BIOS (Hardware); energia, área de transferência, contas, backup e atalhos (Windows); precedência de operadores, PAR/ÍMPAR (Excel); malwares, nuvem e proxy × VPN (Segurança).

## Reservas

Os itens seguem reservados em `_fila-escrita.json` (AGENTE-ESCRITA-01 a 06). Liberar ou regerar a fila é com o revisor.

## Tabela completa (validador rodado no fechamento)

| Tema | Seção | Tipo | Texto | Fixação | Palavras | % ref. | Questões (inéd.) | Erros | Avisos | Art. inex. |
|---|---|---|---|---|---|---|---|---|---|---|
| redes-internet | nuvem-conceitos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2969 | 52% | 4 (0) | 0 | 0 | 0 |
| redes-internet | nuvem-servicos-implantacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2754 | 51% | 4 (0) | 0 | 0 | 0 |
| redes-internet | armazenamento-nuvem | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1873 | 53% | 4 (0) | 0 | 0 | 0 |
| redes-internet | ferramentas-colaborativas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1669 | 70% | 4 (0) | 0 | 0 | 0 |
| seguranca | controle-acesso-classificacao | FIXACAO | APROVADO | RASCUNHO | 1463 | 80% | 3 (1) | 8 | 1 | 0 |
| seguranca | antimalware | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 5161 | 71% | 8 (0) | 0 | 0 | 0 |
| seguranca | firewall-proxy | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 6632 | 68% | 10 (0) | 0 | 0 | 0 |
| seguranca | backup | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 4804 | 74% | 7 (0) | 0 | 0 | 0 |
| excel | excel-funcoes-matematicas-estatisticas | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 5005 | 71% | 6 (0) | 0 | 0 | 0 |
| excel | excel-funcoes-pesquisa | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2507 | 94% | 6 (0) | 0 | 0 | 0 |
| excel | excel-funcoes-logicas-texto-data | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2225 | 95% | 6 (0) | 0 | 0 | 0 |
| excel | excel-graficos-filtros-tabelas-dinamicas | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3120 | 61% | 6 (0) | 0 | 0 | 0 |
| excel | excel-auditoria-validacao-consolidacao | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2455 | 64% | 4 (1) | 0 | 0 | 0 |
| excel | excel-funcoes-financeiras | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2419 | 101% | 5 (0) | 0 | 0 | 0 |
| excel | excel-erros-macros-analise | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2908 | 73% | 4 (1) | 0 | 0 | 0 |
| calc | calc-interface-menus | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2306 | 90% | 5 (0) | 0 | 0 | 0 |
| calc | calc-formulas-referencias | CORRECAO | RASCUNHO | RASCUNHO | 2180 | 74% | 5 (0) | 1 | 0 | 0 |
| calc | calc-funcoes-matematicas | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1801 | 74% | 4 (0) | 0 | 0 | 0 |
| calc | calc-funcoes-estatisticas-pesquisa | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1644 | 72% | 5 (0) | 0 | 0 | 0 |
| calc | calc-funcoes-logicas-texto-data-detetive | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1874 | 70% | 6 (0) | 0 | 0 | 0 |
| windows | windows-introducao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1741 | 79% | 3 (0) | 0 | 0 | 0 |
| windows | windows-area-trabalho | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2276 | 47% | 3 (0) | 0 | 1 | 0 |
| windows | windows-menu-iniciar | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2450 | 48% | 3 (0) | 0 | 1 | 0 |
| windows | windows-janelas-explorador | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3063 | 39% | 4 (0) | 0 | 1 | 0 |
| windows | windows-painel-controle | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1864 | 57% | 3 (0) | 0 | 0 | 0 |
| windows | windows-configuracoes-sistema | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2236 | 38% | 3 (0) | 0 | 1 | 0 |
| windows | windows-configuracoes-dispositivos-personalizacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2179 | 39% | 3 (0) | 0 | 1 | 0 |
| windows | windows-configuracoes-contas-privacidade | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1751 | 44% | 3 (0) | 0 | 1 | 0 |
| windows | windows-arquivos-pastas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3017 | 37% | 4 (0) | 0 | 1 | 0 |
| windows | windows-prompt-comando | FIXACAO | APROVADO | RASCUNHO | 1010 | 81% | 3 (0) | 11 | 0 | 0 |
| windows | windows-ferramentas-sistema | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2083 | 39% | 3 (0) | 0 | 1 | 0 |
| windows | windows-utilitarios | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1762 | 38% | 3 (0) | 0 | 2 | 0 |
| windows | windows-administracao-seguranca | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2002 | 38% | 3 (0) | 0 | 1 | 0 |
| hardware | hardware-conceitos-bases | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2351 | 58% | 4 (0) | 0 | 1 | 0 |
| hardware | unidades-medida-informacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1632 | 85% | 5 (0) | 0 | 0 | 0 |
| hardware | perifericos-entrada-saida | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 4260 | 50% | 7 (0) | 0 | 0 | 0 |
| hardware | perifericos-instalacao | FIXACAO | APROVADO | RASCUNHO | 1041 | 77% | 3 (3) | 9 | 0 | 0 |
| hardware | placa-mae-bios-barramentos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3722 | 50% | 5 (0) | 0 | 0 | 0 |
| hardware | processador | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3023 | 50% | 5 (0) | 0 | 0 | 0 |
| hardware | memorias | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3733 | 50% | 5 (0) | 0 | 0 | 0 |
| hardware | armazenamento-secundario | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3262 | 52% | 5 (0) | 0 | 0 | 0 |
