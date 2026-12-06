# Correção do acervo — segunda fila (FIXACAO ALTA e DUVIDA MEDIA)

Complemento de `pipeline/briefs/acervo-correcao-auditoria.md` (leia-o primeiro: ambiente, fontes primárias, regra de lei
nova, Fixação, validação e limites valem igualmente). A primeira fila (todos os ERRO e as DUVIDA ALTA, 403 seções)
terminou em 06/12/2026. Esta fila trata, por seção, os achados **FIXACAO de prioridade ALTA** e **DUVIDA de prioridade
MEDIA** da auditoria r2.

## Comandos
- Lote: `pipeline/.venv/Scripts/python pipeline/acervo_correcoes.py --fila2 --pendentes <disc> -n N` (dado pelo coordenador).
- Achados da seção: `pipeline/.venv/Scripts/python pipeline/acervo_correcoes.py --fila2 --achados <disc>/<slug>`.
- Texto da questão do banco (enunciado, alternativas, gabarito) para conferir comentário: o `.fixacao.json` traz só
  id, gabarito, comentário e notas; o enunciado está em `pipeline/.cache/acervo/questoes/_pdf.json` (exportado da produção
  em 06/12/2026; procure pelo id). Questão `mentoria_*` também está lá.

## Achado FIXACAO (questões da seção)
- **Comentário ou nota errada** (contradiz a lei, o gabarito ou a própria seção; notas de alternativas deslocadas ou
  trocadas; "Correta:" fora do gabarito): corrija `comentario` e `alternativas` no `.fixacao.json`. Nunca mude `id`,
  `gabarito` nem enunciado.
- **Gabarito duvidoso, duas respostas, enunciado truncado, figura essencial ausente, lei revogada que muda a resposta**:
  a questão sai (regra do dono de 26/11/2026) — remova de `questoes` e acrescente em `descartes`
  `{"id": "<id>", "motivo": "Retirada do sistema: dúvida de gabarito ou de enunciado (regra de 26/11/2026). <motivo curto>"}`.
  Confirme antes: leia o enunciado e as alternativas no `_pdf.json` e a fonte.
- **Cobertura ou variedade** ("as questões só cobram X", "nenhuma cobra Y", "menos de 3 questões"): não há como escolher
  questões novas sem o banco. Não mexa; registre `ADIADO [ALTA] cobertura — <resumo>`.
- Comentário que cita banca ou concurso específico: neutralize (regra de neutralidade, `pipeline/briefs/neutralidade.md`).

## Achado DUVIDA MEDIA
Confirme na fonte primária. Procede: corrija (veredito CORRIGIDO). Não procede: FALSO. Sem fonte segura: DUVIDA (não
mexa). Divergência legítima entre gramáticas ou autores: em vez de escolher um lado, uma frase curta avisando que há
divergência resolve (CORRIGIDO).

## Ferramentas web
Os créditos do Firecrawl podem estar esgotados: use WebSearch e WebFetch (carregue com ToolSearch
`select:WebSearch,WebFetch` se estiverem adiadas). Leis federais: se o Planalto recusar, cópia oficial em
`pipeline/.cache/leis-oficiais/leis/*.clean.txt` (diga no registro).

## Registro
Logo após cada seção, ao fim de `content/acervo/_revisao/didatica/r2/_correcoes/fila2/<disc>.md` (crie com o título
`# Segunda fila (FIXACAO ALTA e DUVIDA MEDIA) — <Disciplina>`):
```
## `<disc>/<slug>`
- CORRIGIDO [FIXACAO ALTA] <id da questão>: <achado> — prova: <link ou "enunciado no _pdf.json + art. X"> — <o que mudou>
- RETIRADA [FIXACAO ALTA] <id>: <motivo>
- ADIADO [FIXACAO ALTA] cobertura — <resumo>
- FALSO [DUVIDA MEDIA] <achado> — prova: <link> — <por que estava certo>
- DUVIDA [DUVIDA MEDIA] <achado> — <o que faltou>
```
E ao fim de `content/acervo/<disc>/<slug>.revisao.md`:
```
# Correção pós-auditoria, segunda fila — <AAAA-MM-DD>
N achados conferidos: X corrigidos, Y retiradas, Z adiados, W falsos, V dúvidas. Ver r2/_correcoes/fila2/<disc>.md.
```
Valide cada seção (`pipeline/acervo_validar.py <arquivo>`, 0 erros; a lista de expressões proibidas casa substrings como
"pessoal,"). Sem commit. Só as seções do lote. Resposta final em até 8 linhas: contagens, questões retiradas, 3
correções principais, o que precisa do dono.
