# Acervo — plano e andamento dos lotes de escrita

Decisão do dono (24/11/2026): escrever os lotes em sequência, sem parar para revisão. O dono inicia o revisor quando
quiser; ele pode revisar vários lotes de uma vez. Coordenação: esta sessão de escrita; cada tema é escrito por um agente.

- Ordem de serviço dos agentes: `ORDEM-DE-SERVICO.md`.
- Índice de cada lote para o revisor: `LOTE-NN-<disciplina>.md`.
- Relatório de cada tema: `escrita-<data>-<disciplina>-<tema>.md`.
- Reservas em `../_fila-escrita.json` (só pelo `pipeline/acervo_fila.py`). Não rodar `--gerar` com lote aberto.
- Nada é commitado, gravado no banco ou transformado em PDF pela escrita.

## Lotes

Fila completa em 25/11/2026. Ver `RESUMO-GERAL.md`.

| Lote | Disciplina | Itens | Frentes (agente: temas) | Situação |
| --- | --- | ---: | --- | --- |
| 1 | Informática | 41 | 01 nuvem; 02 segurança; 03 Excel; 04 Calc; 05 Windows; 06 Hardware | FECHADO em 24/11, aguarda revisão |
| 2 | Língua Espanhola | 24 | 07: leitura, vocabulário, artigos, substantivos, pronomes (13); 08: preposições, verbos (11) | FECHADO em 25/11, aguarda revisão |
| 3 | Língua Inglesa | 29 | 09: leitura, classes de palavras (14); 10: verbos, período e discurso (15) | FECHADO em 25/11, aguarda revisão |
| 4 | Matemática | 53 | 11: números a medidas (15); 12: funções, sequências (16); 13: geometrias (15); 14: trigonometria (7) | FECHADO em 25/11, aguarda revisão |
| 5 | Química | 66 | 15: matéria, inorgânicas (11); 16: reações (9); 17: soluções, termoquímica, equilíbrio (14); 18: eletroquímica, radioatividade (7); 19: orgânica (13); 20: reações orgânicas, aplicada (12) | FECHADO em 25/11, aguarda revisão |

## Como retomar se a sessão for interrompida

1. Ler esta tabela e os relatórios já gravados.
2. Em uma frente interrompida, os itens reservados com `.md` em PRONTO_PARA_REVISAO estão feitos; os demais (sem arquivo
   ou em RASCUNHO sem pendência registrada) devem ser retomados por um agente com o mesmo identificador.
3. Rodar `pipeline/acervo_validar.py` em todos os itens do lote antes de fechar o índice.

## OpenStax: decidido pelo dono

Em 25/11 um agente (AGENTE-ESCRITA-17) viu no rodapé de uma página da OpenStax (13.3) uma restrição ao uso por IA, e o
acesso foi suspenso. No mesmo dia o dono **liberou o uso** como fonte de conferência. As citações já feitas ficam.
