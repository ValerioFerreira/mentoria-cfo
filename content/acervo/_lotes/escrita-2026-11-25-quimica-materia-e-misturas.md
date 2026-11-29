# Escrita — quimica/materia-e-misturas — AGENTE-ESCRITA-15 — 2026-11-25

## Seções e status

Todas em PRONTO_PARA_REVISAO; validador sem erros e sem avisos; check_citations sem citações de artigo.

| Seção | Tipo | Import. | Palavras / ref. | Visuais | Quadros | Cobertura | Fixação |
|---|---|---|---|---|---|---|---|
| materia-substancias-misturas | CORRECAO | MEDIA | 3.491 / 6.750 (52%) | 11 | 8 | 0,67 | 4 (4 AOCP) |
| fenomenos-fisicos-quimicos | CORRECAO | BASE | 1.462 / 1.340 (109%) | 5 | 4 | 0,72 | 3 (2 AOCP, 1 Inédita MentorIA do banco) |
| estados-fisicos-mudancas | CORRECAO | MEDIA | 3.894 / 7.230 (54%) | 17 | 10 | 0,67 | 5 (5 AOCP) |
| propriedades-materiais-pureza | CORRECAO | BASE | 2.081 / 2.510 (83%) | 7 | 5 | 0,73 | 3 (2 AOCP, 1 Inédita MentorIA do banco) |
| separacao-misturas | NOVA | MEDIA | 2.905 / 5.670 (51%) | 8 | 11 | 0,62 | 4 (4 AOCP) |

Nenhuma inédita nova. Tamanhos perto de 50%: o material-base repete definições em duas aulas e gasta muitas páginas com questões comentadas e figuras.

## Descartes da Fixação

Nas quatro CORRECAO, a Fixação antiga (inéditas genéricas, com prefixo "Incorreta") foi trocada por questões das candidatas; os ids antigos estão em `descartes` de cada JSON com o motivo. Preferi não usar tec_1407459 (considera "desaparecimento das substâncias iniciais" como evidência de reação; discutível).

## O que mudou em cada correção

- materia: fontes trocadas; exercício resolvido refeito (o antigo contava o óleo como uma substância); bizu errado das "letras maiúsculas"; granito, ouro 24 quilates e gases nobres corrigidos; diagramas acentuados; acréscimos sobre substância pura, coloides e contagem de fases.
- fenomenos: costura, objetivo, resolvido, Mapa e Para fixar; erro do bicarbonato puro efervescendo em água; ferrugem como óxido hidratado; remissão "página 20" removida.
- estados: costura; bloco duplicado de dilatação anômala fundido e retirado de `blocos`; antimônio retirado dos materiais que expandem; azeótropo corrigido; calor sensível e latente, pressão de vapor, diagramas de água e CO₂, dois resolvidos novos.
- propriedades: costura; exemplo igual ao do material-base trocado; propriedades intensivas e extensivas, tabela de densidades, casos em que um critério de pureza engana.

Resposta item por item em cada `.revisao.md`.

## Fontes principais (consultadas em 2026-11-25, por resposta a perguntas sobre a página)

OpenStax Chemistry 2e (1.2, 1.3, 1.4, 10.3, 10.4, 11.5); LibreTexts (separação de misturas; azeótropos e eutético, só trechos exibidos pela busca); material de curso da UNIFAP sobre separação.

## Erros do material-base

- Flocos da floculação descritos como flutuantes (em tratamento de água, em geral sedimentam).
- Antimônio listado entre os materiais que se expandem ao solidificar (não afirmado no acervo).
- Radônio com símbolo "Rb" (a08/a00, pág. 9 da a00).

## PENDÊNCIAS para o revisor

- Sem fonte aberta específica (conhecimento consolidado, conferir): temperaturas de ferro, cobre, metanol, octano, butano e metano da tabela de estados; calores latentes por grama (derivados dos valores molares); gálio, bismuto, silício e germânio; escala de Mohs; BLEVE; pontos de ebulição de metanol e acetona; condições de cada etapa da estação de tratamento de água (gradeamento, carvão, fluoretação).
- Termos da ficha não usados em separação (Soxhlet descrito sem figura de aparelhagem).

## Limites da autorrevisão

Os textos migrados foram lidos uma vez e corrigidos por substituições; não fiz três leituras integrais depois das edições. Os textos finais não foram relidos de ponta a ponta nem renderizados (diagramas mermaid não conferidos visualmente).
