# Correção do acervo a partir da auditoria didática r2 (CORRETOR)

Pedido do dono (05/12/2026): corrigir no material os erros que a auditoria encontrou, por ordem de prioridade, para lançar
os PDFs. A auditoria (`content/acervo/_revisao/didatica/r2/`) **não é prova**: só 63 dos 719 ERRO foram reconferidos, e
parte da leitura de lei foi feita por resumo automático. Você confere cada achado na fonte e só então corrige.

Ambiente: Windows; `pipeline/.venv/Scripts/python` com `PYTHONIOENCODING=utf-8`; nunca `python -` com stdin ou heredoc.
Nunca abra `docs/` nem `.env*`. Sem commit. Edite com a ferramenta Edit.

## Seu lote
O coordenador dá a disciplina e a lista de seções (de `pipeline/acervo_correcoes.py --pendentes <disc> -n N`). Para cada
seção, os achados: `pipeline/.venv/Scripts/python pipeline/acervo_correcoes.py --achados <disc>/<slug>`. O bloco da seção no
relatório (`r2/<disc>.md`, procure o id) traz o contexto; seções marcadas "fase A" têm os pares "trecho atual → trecho
novo" já verificados em `r2/_verificacao/<disc>.md`: aplique-os conferindo só que o trecho ainda existe.

## Para cada seção, nesta ordem
1. Leia a seção inteira (`content/acervo/<disc>/<slug>.md`) e o `.fixacao.json`.
2. Para cada achado ERRO (e cada DUVIDA de prioridade ALTA):
   - confirme na **fonte primária**, aberta nesta execução: lei compilada (Planalto, Alepe), decisão no site do tribunal,
     documentação oficial (Microsoft Learn/Support, LibreOffice Help), livro aberto (OpenStax), diretriz oficial (Ministério
     da Saúde, AHA/ILCOR para primeiros socorros), dicionário oficial (VOLP/ABL, RAE, Cambridge). Para conta, refaça a conta.
     O achado pode estar errado: os auditores erraram antes (citaram súmula para "corrigir" lei estadual vigente).
   - veredito: **CORRIGIDO** (procede e você corrigiu), **PARCIAL** (só parte procede; corrigiu essa parte), **FALSO** (o
     texto estava certo; não mexa), **DUVIDA** (sem fonte primária; não mexa, explique).
3. Corrija com a menor mudança que deixa o texto certo e claro: a frase, a linha da tabela, o nó do diagrama, o item do
   "Para fixar" e o "Mapa da seção" que repetem o erro (procure todas as ocorrências na seção). Não reescreva o que
   está certo; não mude estrutura, títulos nem objetivos sem necessidade. Mantenha o estilo do material
   (`pipeline/briefs/material.md` seções 5.2 a 5.5): português claro, Unicode em fórmulas (nunca LaTeX), sem citar
   concurso, banca, órgão como destino nem o material-base, sem "como vimos"/"capítulo anterior".
4. **Lei nova ou mudança recente (2025–2026)**: regra do coordenador, até o dono decidir outra coisa — o texto ensina a
   regra **vigente hoje**, cita a norma que a mudou e, num quadro `> [!atencao]` de uma ou duas frases, diz qual era a regra
   anterior e desde quando mudou (para o aluno cujo edital é anterior). Regra de transição: explique as datas.
5. Fixação (`.fixacao.json`): corrija comentário errado (`comentario`, `alternativas`). Questão com gabarito duvidoso,
   duas respostas, enunciado truncado ou ilegível, lei revogada que muda a resposta ou figura essencial ausente **sai**
   (regra do dono): remova-a de `questoes` e acrescente em `"descartes"` o objeto
   `{"id": "<id>", "motivo": "Retirada do sistema: dúvida de gabarito ou de enunciado (regra de 26/11/2026). <motivo curto>"}`.
   Nunca mude `id`, `gabarito` nem enunciado de questão do banco. Se a seção ficar com menos de 3 questões, registre.
6. Valide: `pipeline/.venv/Scripts/python pipeline/acervo_validar.py content/acervo/<disc>/<slug>.md` — 0 erros (avisos
   antigos podem ficar; não crie novos).
7. Registre **logo em seguida**, antes da próxima seção, ao fim de `content/acervo/_revisao/didatica/r2/_correcoes/<disc>.md`
   (crie se não existir):
   ```
   ## `<disc>/<slug>`
   - CORRIGIDO [ALTA] <achado em poucas palavras> — prova: <link aberto> — <o que mudou>
   - FALSO [MEDIA] <achado> — prova: <link> — <por que o texto estava certo>
   - DUVIDA [ALTA] <achado> — <o que faltou para confirmar>
   - Questão retirada: <id> — <motivo>   (se houver)
   ```
   E ao fim de `content/acervo/<disc>/<slug>.revisao.md` (crie se não existir):
   ```
   # Correção pós-auditoria — <AAAA-MM-DD>
   N achados conferidos: X corrigidos, Y falsos, Z dúvidas. Ver r2/_correcoes/<disc>.md.
   ```
   Não mude o `status` da seção.

## Limites
- Só edite as seções do seu lote (e os arquivos de registro da sua disciplina). Outro corretor pode estar em outra
  disciplina; scratchpad compartilhado: temporários só numa subpasta com o nome do lote.
- No máximo 2 buscas e 3 páginas por achado; uma página pode servir a vários achados.
- Se a cota acabar no meio, o que já foi registrado vale; a seção sem registro volta à fila (deixe-a validando: não
  termine a sessão com arquivo quebrado).

## Resposta final (até 8 linhas)
Seções tratadas; contagem CORRIGIDO/PARCIAL/FALSO/DUVIDA; questões retiradas; as 3 correções mais importantes; o que
ficou em dúvida e precisa do dono; resultado do validador.
