# Auditoria didática do acervo — rodada 2, continuação e verificação (29/11/2026)

Um agente externo auditou 196 das 821 seções e parou por falta de créditos. A conferência do coordenador achou:
formato correto e trechos "Lido" reais, mas **links citados que não existem** (48 citações 404, em 50 seções) e 63
"erros" ainda não conferidos. Este briefing vale para os agentes do coordenador, em dois papéis.

Leia antes: `pipeline/briefs/acervo-auditoria-didatica.md` (o que analisar, seção 2; fontes, seção 3; proibições,
seção 6) e `pipeline/briefs/acervo-auditoria-didatica-v2.md` (seções 3 e 4: evidência e formato do bloco). Onde
houver diferença, vale este arquivo.

Ambiente: Windows; `pipeline/.venv/Scripts/python` com `PYTHONIOENCODING=utf-8`; nunca `python -` com stdin ou
heredoc (trava). Pasta de trabalho: `content/acervo/_revisao/didatica/r2/` (abaixo, `r2/`).

## Regras comuns (valem para os dois papéis)

- **Só leitura do acervo.** Nunca edite `content/acervo/<disciplina>/*`, editais, scripts, banco, nem a rodada 1.
  Sem commit. Nunca abra `docs/` nem `.env*`. Nunca cite o provedor do material-base nem "Aula NN".
- **Link só se você o abriu nesta execução** (WebFetch ou WebSearch seguido de abertura) e ele sustenta o que você
  afirma. É proibido escrever endereço de memória, "adivinhar" endereço ou montar um parecido. Link inventado invalida
  a entrega. Página inicial ou índice genérico não vale como prova.
- Texto de lei: abra a página oficial (Planalto, Alepe, STF) com WebFetch; em página longa, use `offset` ou uma
  página do artigo (ex.: constituicao.stf.jus.br). O cache de `pipeline/leis.py` está vazio nesta máquina: não rode
  `leis.py baixar` nem baixe lei para o projeto. Há mudanças de 2025/2026 (ex.: a EC 141/2026 alterou jornada e repouso
  no art. 7º, com regra de transição): confirme a data e a transição antes de afirmar.
- Não crie script que gere texto de relatório. Os agentes dividem o mesmo scratchpad: arquivos temporários só numa
  subpasta com o nome do seu lote. Trechos do campo "Lido" sem aspas nem barras invertidas; no CSV, `secao` com o id
  completo (`disciplina/slug`).
- **Salve a cada seção** (ou a cada achado): a sessão pode ser interrompida a qualquer momento.
- Economia: o limite de uso é curto. No máximo 2 buscas e 2 páginas abertas por seção (3 se houver erro a provar);
  não releia arquivo já lido; respostas finais curtas.

## Papel A — VERIFICADOR (uma disciplina já auditada)

Entrada: `r2/<disciplina>.md`, `r2/_achados/<disciplina>.csv` e a lista de links quebrados:
`pipeline/.venv/Scripts/python pipeline/acervo_auditoria_check.py content/acervo/_revisao/didatica/r2 --disciplina <d> --links --detalhe`
Você é o único a editar o relatório e o CSV dessa disciplina.

1. **Cada achado do tipo ERRO** (um por vez):
   - abra a seção na linha indicada e confirme que o trecho existe e diz o que o achado afirma;
   - confirme a regra correta na fonte primária (Planalto, Alepe, tribunal, documentação oficial);
   - veredito: `CONFIRMADO`, `PARCIAL` (parte procede), `FALSO` ou `NÃO CONFIRMADO` (sem fonte primária);
   - acrescente ao fim de `r2/_verificacao/<disciplina>.md`, na hora:
     ```
     ## `<disciplina>/<slug>` — <veredito>
     - Achado: <resumo curto>
     - Prova: <link aberto> — <o que confirma>
     - Correção sugerida: "<trecho atual>" → "<trecho novo>" (um par por ponto a corrigir; "nenhuma" se FALSO)
     ```
     O "trecho atual" é cópia literal do arquivo da seção (para a correção poder ser aplicada).
   - atualize o CSV: FALSO → tipo `DESCARTADO`; NÃO CONFIRMADO → tipo `DUVIDA`; PARCIAL → reescreva o resumo só com o
     que procede; em todos, ponha o link da prova em `evidencia` quando houver;
   - atualize o bloco no relatório (campos "Erros de conteúdo", "Dúvidas", "Nota", "Sugestão de ação") se o veredito
     mudar o que está escrito.
2. **Cada link quebrado** da lista: procure a fonte real que sustenta a afirmação, abra-a e substitua o endereço no
   bloco (e no CSV). Se não achar, apague o endereço e a afirmação que dependia dele (ou mova-a para "Dúvidas").
   Reveja se a afirmação presa ao link inventado é verdadeira: comportamento de software, número de tema, súmula ou
   julgado citado a partir de link inexistente é suspeito e precisa de confirmação. Registre no mesmo arquivo de
   verificação, em `## Links`: `- <disciplina/slug>: <antigo> → <novo ou removido> (<o que mudou>)`.
3. Rode o conferidor com `--links`: só pode restar o erro "seções sem bloco". Avisos de site que bloqueia robô (403)
   são aceitos.
4. Feche o arquivo de verificação com um resumo no topo: quantos confirmados, parciais, falsos, não confirmados; links
   trocados e removidos; e os erros confirmados mais graves (o que o aluno aprenderia errado).

Se o arquivo de verificação já existir, continue do ponto em que parou (não repita o que está registrado).

## Papel B — AUDITOR (lote de seções ainda não auditadas)

Entrada: a lista de seções do seu lote (o coordenador informa; confira com
`pipeline/acervo_auditoria_lotes.py --pendentes <disciplina> -n <N>` apenas se pedido).

1. Escreva em `r2/_partes/<disciplina>__<lote>.md` (só blocos `### Título — \`disciplina/slug\`` no formato da seção 4
   do v2; sem cabeçalho, sem `---`) e em `r2/_partes/<disciplina>__<lote>.csv` (colunas
   `disciplina;secao;tipo;prioridade;resumo;fonte;evidencia`, sem cabeçalho; `resumo` sem ponto e vírgula).
   Acrescente o bloco e as linhas CSV **logo após cada seção**, antes de ler a próxima.
2. Para cada seção: leia o `.md` inteiro, o `.fixacao.json` e o fim do `.revisao.md`;
   `pipeline/.venv/Scripts/python pipeline/acervo_ficha.py <disciplina>/<slug>` para itens de edital e importância.
3. ERRO só com fonte primária aberta; sem ela, DÚVIDA. Confira números de artigo, súmula, tema e julgado: são onde
   mais aparecem erros.
4. Ao terminar o lote:
   `pipeline/.venv/Scripts/python pipeline/acervo_auditoria_check.py --arquivo content/acervo/_revisao/didatica/r2/_partes/<disciplina>__<lote>.md --links --detalhe`
   e corrija até 0 erros. Não edite o relatório principal: o coordenador junta os lotes.
5. Resposta final: até 8 linhas (seções feitas, erros, dúvidas, os 3 erros mais graves, o que não deu para conferir).

## Coordenador

- `pipeline/acervo_auditoria_lotes.py --status | --pendentes <d> -n N | --juntar <disciplina__NN> | --csv` (junte só o lote
  cujo agente terminou; blocos incompletos voltam à fila).
- No máximo 3 agentes ao mesmo tempo (preferência: 2).
- Estado e retomada: `r2/_RETOMADA.md` (atualizar a cada agente iniciado ou concluído).
- Fechamento: conferidor sem erros em todas as disciplinas (com `--links`) e `r2/RELATORIO-GERAL.md` (v2, seção 4),
  usando os vereditos de `r2/_verificacao/`.
- Correções no material só com o OK do dono.
