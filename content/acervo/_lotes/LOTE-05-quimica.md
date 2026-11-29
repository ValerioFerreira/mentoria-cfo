# Lote 5 — Química: índice para o revisor

Fechado em 2026-11-25. 66 itens. Nada commitado, nada gravado no banco, nenhum PDF.

## Situação (validador rodado no fechamento)

| Grupo | Itens |
| --- | ---: |
| NOVA prontas para revisão, 0 erro | 58 |
| CORRECAO prontas para revisão, 0 erro | 7 |
| FIXACAO em rascunho (`agua-tratamento`) | 1 |

Relatórios: `escrita-2026-11-25-quimica-*.md`. Autores: AGENTE-ESCRITA-15 (matéria, inorgânicas), 16 (reações), 17 (soluções, termoquímica, equilíbrio), 18 (eletroquímica, radioatividade), 19 (orgânica), 20 (reações orgânicas, aplicada).

## Pendências que exigem decisão

1. **OpenStax:** liberada pelo dono em 25/11 (ver `RESUMO-GERAL.md`). 47 seções de Química a citam em `fontes`.
2. **`agua-tratamento`:** devolver como CORRECAO (marcas `[COSTURA]`, 12 erros, cobertura 0,18).
3. **Validador:** a dupla seta de equilíbrio (U+21CC) cai na regra de emoji; os textos usam "→" com aviso. Se a regra for corrigida, restaurar. O validador também barrou uma URL do CEFET-MG em `fontes`.
4. **Banco (dono):** `tec_531202` (conta dá cerca de 139 mL; banco diz 280 mL), `tec_3756006` (enunciado incoerente), `tec_3141162` (item discutível), `tec_3596313` (conta dá 5,68 kg; alternativa 5,6 kg, gabarito mantido).
5. **Leis:** incluir a Lei 9.478/1997 no cache (art. 6º conferido no Planalto).
6. **Nomenclatura orgânica:** adotada a convenção escolar (insaturação define a cadeia principal), com aviso sobre a IUPAC 2013; confirmar.
7. **Fontes a trocar:** `isomeria-plana` e `acidez-basicidade-organica` citam um PDF da UFSC consultado sobre outro assunto.
8. **Cobertura do edital:** o item geral:2.6a (célula galvânica) aparece só de passagem em `balanceamento-redox`; conferir se `pilhas` o cobre.
9. **Complemento:** `quim-aplicada-complementos.md` fala em "norma da CNEN"; a vigente aparece como ANSN 3.01 (2025). Conferir.

## Onde ler com mais cuidado

- Dados sem fonte aberta: pKa e pKb, pontos de ebulição, calores, ΔHf, Ka, Kps, faixas de indicadores, meias-vidas, solubilidades, 24,5 L/mol, siderurgia, seções e pictogramas da FDS, teste da proveta, tratamento de água, BLEVE.
- Limite entre inflamável e combustível: o texto segue a NR-20 e avisa que outras normas variam.
- Muitas seções entre 50% e 55% da referência; algumas bem acima (produto de solubilidade 179%).
- Cobertura entre 0,50 e 0,60 em várias seções, com texto acrescentado: verificar enchimento.
- Figuras SVG, mermaid, gráficos e moléculas não foram renderizados. Nenhuma frente fez as três leituras integrais.

## Tabela completa

| Tema | Seção | Tipo | Texto | Fixação | Palavras | % ref. | Questões (inéd.) | Erros | Avisos | Art. inex. |
|---|---|---|---|---|---|---|---|---|---|---|
| materia-e-misturas | materia-substancias-misturas | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3491 | 52% | 4 (0) | 0 | 0 | 0 |
| materia-e-misturas | fenomenos-fisicos-quimicos | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1462 | 109% | 3 (0) | 0 | 0 | 0 |
| materia-e-misturas | estados-fisicos-mudancas | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3894 | 54% | 5 (0) | 0 | 0 | 0 |
| materia-e-misturas | propriedades-materiais-pureza | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2081 | 83% | 3 (0) | 0 | 0 | 0 |
| materia-e-misturas | separacao-misturas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2905 | 51% | 4 (0) | 0 | 0 | 0 |
| funcoes-inorganicas | numero-de-oxidacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2184 | 51% | 5 (0) | 0 | 0 | 0 |
| funcoes-inorganicas | teorias-acido-base | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 944 | 68% | 3 (0) | 0 | 0 | 0 |
| funcoes-inorganicas | acidos-inorganicos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1276 | 54% | 3 (0) | 0 | 0 | 0 |
| funcoes-inorganicas | bases-inorganicas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1061 | 72% | 3 (0) | 0 | 0 | 0 |
| funcoes-inorganicas | sais-inorganicos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1171 | 53% | 3 (0) | 0 | 0 | 0 |
| funcoes-inorganicas | oxidos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1138 | 61% | 3 (0) | 0 | 0 | 0 |
| reacoes-e-calculos | classificacao-reacoes | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1171 | 122% | 4 (0) | 0 | 1 | 0 |
| reacoes-e-calculos | balanceamento-tentativas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3144 | 59% | 5 (0) | 0 | 1 | 0 |
| reacoes-e-calculos | balanceamento-redox | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 4488 | 51% | 6 (0) | 0 | 1 | 0 |
| reacoes-e-calculos | massa-atomica-leis-ponderais | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2859 | 50% | 4 (1) | 0 | 0 | 0 |
| reacoes-e-calculos | mol-massa-molar-volume-molar | CORRECAO | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2373 | 62% | 3 (0) | 0 | 1 | 0 |
| reacoes-e-calculos | gases-ideais | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 811 | 189% | 3 (0) | 0 | 1 | 0 |
| reacoes-e-calculos | estequiometria | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1850 | 87% | 4 (0) | 0 | 1 | 0 |
| reacoes-e-calculos | rendimento-pureza-excesso | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2339 | 70% | 4 (1) | 0 | 1 | 0 |
| reacoes-e-calculos | formula-molecular | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1591 | 74% | 4 (0) | 0 | 2 | 0 |
| solucoes | dispersoes-solubilidade | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2401 | 59% | 3 (0) | 0 | 0 | 0 |
| solucoes | concentracao-solucoes | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2205 | 76% | 3 (0) | 0 | 1 | 0 |
| solucoes | diluicao-mistura-solucoes | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1667 | 61% | 3 (0) | 0 | 1 | 0 |
| solucoes | preparo-solucoes-vidraria | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3349 | 51% | 4 (0) | 0 | 0 | 0 |
| solucoes | titulacao-padronizacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2663 | 50% | 4 (0) | 0 | 1 | 0 |
| termoquimica-cinetica | termoquimica-entalpia | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3014 | 50% | 4 (0) | 0 | 1 | 0 |
| termoquimica-cinetica | lei-de-hess-energia-ligacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1620 | 126% | 3 (0) | 0 | 2 | 0 |
| termoquimica-cinetica | velocidade-ordem-reacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2107 | 50% | 3 (0) | 0 | 1 | 0 |
| termoquimica-cinetica | energia-ativacao-fatores | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1898 | 50% | 4 (0) | 0 | 0 | 0 |
| equilibrio-quimico | constante-equilibrio | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1687 | 66% | 3 (0) | 0 | 1 | 0 |
| equilibrio-quimico | deslocamento-equilibrio | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1132 | 88% | 3 (0) | 0 | 0 | 0 |
| equilibrio-quimico | equilibrio-ionico-kps | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1148 | 179% | 3 (0) | 0 | 2 | 0 |
| equilibrio-quimico | ph-poh | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1500 | 70% | 3 (0) | 0 | 0 | 0 |
| equilibrio-quimico | hidrolise-tampao-ostwald | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1257 | 72% | 3 (0) | 0 | 1 | 0 |
| eletroquimica | pilhas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3416 | 62% | 5 (0) | 0 | 0 | 0 |
| eletroquimica | eletrolise | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1907 | 77% | 5 (0) | 0 | 0 | 0 |
| eletroquimica | corrosao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1147 | 90% | 4 (0) | 0 | 0 | 0 |
| radioatividade | emissoes-radioativas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2145 | 51% | 4 (0) | 0 | 0 | 0 |
| radioatividade | meia-vida-datacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1816 | 56% | 4 (0) | 0 | 0 | 0 |
| radioatividade | transmutacao-fissao-fusao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1832 | 52% | 4 (0) | 0 | 0 | 0 |
| radioatividade | protecao-radiologica | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1817 | 57% | 4 (1) | 0 | 1 | 0 |
| quimica-organica | introducao-quimica-organica | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1861 | 57% | 4 (0) | 0 | 0 | 0 |
| quimica-organica | hibridizacao-carbono | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2325 | 51% | 4 (0) | 0 | 1 | 0 |
| quimica-organica | classificacao-cadeias | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 937 | 63% | 3 (0) | 0 | 0 | 0 |
| quimica-organica | hidrocarbonetos-classificacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1664 | 50% | 4 (0) | 0 | 1 | 0 |
| quimica-organica | nomenclatura-hidrocarbonetos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3190 | 50% | 5 (0) | 0 | 1 | 0 |
| quimica-organica | propriedades-hidrocarbonetos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1718 | 53% | 4 (0) | 0 | 1 | 0 |
| quimica-organica | funcoes-organicas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1444 | 52% | 4 (0) | 0 | 0 | 0 |
| quimica-organica | nomenclatura-funcoes | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3011 | 50% | 4 (0) | 0 | 0 | 0 |
| quimica-organica | propriedades-compostos-organicos | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2031 | 51% | 4 (0) | 0 | 1 | 0 |
| quimica-organica | isomeria-plana | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 855 | 82% | 3 (0) | 0 | 0 | 0 |
| quimica-organica | isomeria-geometrica | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 954 | 62% | 3 (0) | 0 | 1 | 0 |
| quimica-organica | isomeria-optica | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3409 | 50% | 4 (0) | 0 | 0 | 0 |
| quimica-organica | acidez-basicidade-organica | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3310 | 50% | 4 (0) | 0 | 0 | 0 |
| reacoes-organicas | classificacao-reacoes-organicas | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2098 | 61% | 4 (0) | 0 | 0 | 0 |
| reacoes-organicas | reacoes-adicao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 3179 | 55% | 5 (0) | 0 | 0 | 0 |
| reacoes-organicas | reacoes-eliminacao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1596 | 58% | 4 (0) | 0 | 0 | 0 |
| reacoes-organicas | reacoes-substituicao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 4095 | 50% | 5 (0) | 0 | 0 | 0 |
| reacoes-organicas | oxidacao-reducao-organica | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 2508 | 56% | 4 (0) | 0 | 0 | 0 |
| reacoes-organicas | esterificacao-grignard-biodiesel | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1673 | 64% | 4 (0) | 0 | 0 | 0 |
| quimica-aplicada | petroleo-combustiveis | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 4531 | 45% | 6 (0) | 0 | 1 | 0 |
| quimica-aplicada | polimeros | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 835 | 139% | 4 (0) | 0 | 1 | 0 |
| quimica-aplicada | siderurgia | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 947 | 130% | 4 (0) | 0 | 1 | 0 |
| quimica-aplicada | fogo-combustao | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1637 | 94% | 4 (0) | 0 | 0 | 0 |
| quimica-aplicada | produtos-perigosos-fds | NOVA | PRONTO_PARA_REVISAO | PRONTO_PARA_REVISAO | 1080 | 109% | 5 (0) | 0 | 0 | 0 |
| quimica-aplicada | agua-tratamento | FIXACAO | APROVADO | RASCUNHO | 703 | 19% | 3 (0) | 12 | 0 | 0 |
