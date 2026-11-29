# Relatório de escrita: Química, Química orgânica (fundamentos, funções e isomeria) (AGENTE-ESCRITA-19, 2026-11-25)

## Seções
As 13 estão em PRONTO_PARA_REVISAO, com 0 erros no validador e 0 artigos inexistentes no check_citations. Todas são NOVA.

| Seção (quimica/) | Palavras / referência | Visuais | Quadros | Cobertura | Importância |
| --- | --- | --- | --- | --- | --- |
| introducao-quimica-organica | 1861 / 3290 (57%) | 9 | 7 | 0,62 | BASE (16) |
| hibridizacao-carbono | 2325 / 4520 (51%) | 10 | 10 | 0,53 | MEDIA (35) |
| classificacao-cadeias | 937 / 1490 (63%) | 5 | 4 | 0,65 | MEDIA (35) |
| hidrocarbonetos-classificacao | 1664 / 3310 (50%) | 6 | 5 | 0,59 | BASE (7) |
| nomenclatura-hidrocarbonetos | 3190 / 6380 (50%) | 12 | 12 | 0,58 | MEDIA |
| propriedades-hidrocarbonetos | 1718 / 3250 (53%) | 6 | 7 | 0,59 | BASE (23) |
| funcoes-organicas | 1444 / 2780 (52%) | 8 | 5 | 0,64 | MEDIA (59) |
| nomenclatura-funcoes | 3011 / 6020 (50%) | 12 | 12 | 0,68 | MEDIA (59) |
| propriedades-compostos-organicos | 2031 / 3950 (51%) | 6 | 6 | 0,56 | MEDIA (44) |
| isomeria-plana | 855 / 1040 (82%) | 5 | 3 | 0,65 | BASE (1) |
| isomeria-geometrica | 954 / 1530 (62%) | 4 | 4 | 0,59 | BASE (22) |
| isomeria-optica | 3409 / 6790 (50%) | 10 | 13 | 0,64 | MEDIA (58) |
| acidez-basicidade-organica | 3310 / 6620 (50%) | 10 | 13 | 0,67 | MEDIA (51) |

Várias seções ficaram coladas no piso de 50% da faixa usual.

## Fixação
| Seção | Questões | AOCP | Inédita MentorIA (já no banco) |
| --- | --- | --- | --- |
| introducao-quimica-organica | 4 | 1 | 3 |
| hibridizacao-carbono | 4 | 1 | 3 |
| classificacao-cadeias | 3 | 0 | 3 |
| hidrocarbonetos-classificacao | 4 | 2 | 2 |
| nomenclatura-hidrocarbonetos | 5 | 1 | 4 |
| propriedades-hidrocarbonetos | 4 | 2 | 2 |
| funcoes-organicas | 4 | 3 | 1 |
| nomenclatura-funcoes | 4 | 1 | 3 |
| propriedades-compostos-organicos | 4 | 1 | 3 |
| isomeria-plana | 3 | 1 | 2 |
| isomeria-geometrica | 3 | 2 | 1 |
| isomeria-optica | 4 | 1 | 3 |
| acidez-basicidade-organica | 4 | 2 | 2 |

Total de 50 questões, nenhuma inédita nova e nenhum descarte formal. Questões que dependiam de figura ficaram de fora. Várias exportações foram feitas com `--max 40`, porque o padrão de 12 não trazia as candidatas pertinentes.

## Avisos restantes
Só cobertura da fonte abaixo de 0,6 (hibridização, hidrocarbonetos, nomenclatura e propriedades de hidrocarbonetos, propriedades dos compostos, isomeria geométrica). Os termos apontados como ausentes são verbos, vocativos, endereços e descrições de figuras do material-base.

## Fontes abertas
- IUPAC Blue Book 2013, capítulos P-2, P-4 e P-9 (iupac.qmul.ac.uk), por resumo dirigido; do P-9 só os primeiros 100 mil caracteres.
- UFSC, Química para Ciências Biológicas (PDF), por um único resumo dirigido sobre propriedades e reações. A segunda consulta, sobre acidez, não extraiu texto.
- NIST WebBook, pentano (fusão e ebulição).
- OpenStax (Chemistry 2e 20.1; Organic Chemistry 1.9, 1.10 e 3.1), aberta ANTES da ordem de não usá-la.

## Erros encontrados no material-base
- a16: classificação primário a quaternário restrita a carbono sp³; carbono sp descrito como "sp²" no resumo; tabela de comprimentos traz C=O no lugar de C=C; aromaticidade amarrada a anel de seis carbonos.
- a17: dienos chamados de olefinas; grupos "o-, m- e p-toluil" (o arila é tolila); etano com interação "dipolo-dipolo"; três ligações C-C do buta-1,3-dieno ditas iguais; alcinos mais reativos que alcenos sem ressalva; regra de numeração dos menores localizadores apresentada como regra nova.
- a18: passo de formação de amida chamado de ácido-base de Lewis; ordem de prioridade sem nitrila, anidrido e haleto de acila; acetato escrito H3COOH-; CH3I comparado consigo mesmo; amidas tratadas como bases como as aminas; fermentação chamada de oxidação.
- a19: ebulição do etanol 98 °C; -24 °C do éter chamado de fusão; cis-trans limitado a anel saturado; E-Z "exige três grupos diferentes"; meso dito "não aquiral"; exemplo meso chamado 1,2-bromobutano; prioridade por "massa atômica".
- a20: F2, Cl2, Br2 e I2 no lugar dos ânions haleto; faixas de pKa arbitrárias para forte e fraco.

## Conferido e não conferido
Todos os SMILES foram conferidos com RDKit (validade, fórmula molecular e descritores R/S e E/Z). Nomes IUPAC e contas foram conferidos à mão, sem software de nomenclatura.

Sem conferência em fonte aberta (valores e fatos de referência escolar):
- datas e autores da parte histórica; isótopos do carbono; comprimento C-C do benzeno; ângulos de água e amônia;
- pontos de ebulição (exceto pentano), frações do petróleo, propriedades do 1,2-dicloroeteno e dos ácidos maleico e fumárico, solubilidade do pentanol;
- TODOS os valores de pKa e pKb da seção de acidez; energia de conformação do etano; talidomida;
- nomes usuais; regra do anel como estrutura principal nas recomendações de 2013; regras de oxidação, saponificação e Markovnikov.

## PENDÊNCIAS para o revisor
1. OpenStax: o rodapé restringe o uso por IA e a decisão cabe ao dono. Citam a OpenStax em `fontes`: `introducao-quimica-organica`, `hibridizacao-carbono` (inclusive a tabela de comprimentos e energias de ligação, tirada da 1.9, e os ângulos da 1.10), `classificacao-cadeias` e `hidrocarbonetos-classificacao`. As citações foram mantidas. As outras nove não usam a OpenStax como fonte. Há seções de outros agentes em `content/acervo/quimica` com a mesma citação.
2. Conferir os pKa e pKb de `acidez-basicidade-organica`: os créditos do Firecrawl acabaram e o PDF da UFSC não foi legível para essa consulta.
3. `fontes` de acidez e de isomeria plana citam o PDF da UFSC, que sustenta pouco do texto dessas duas (na plana e na acidez ele não foi consultado sobre o assunto específico): trocar por fonte adequada ou retirar.
4. Os SVG (hibridização, Fischer), os mermaid e os gráficos não foram renderizados.
5. Nomenclatura: a seção ensina a convenção escolar de cadeia principal (insaturações primeiro) e avisa que a IUPAC 2013 inverteu a ordem. Confirmar a escolha.
6. `tec_3141162` (acidez): o gabarito considera a água base no equilíbrio IV, lido nos dois sentidos; item discutível, vale revisar.

## Limites da autorrevisão
Não houve três leituras integrais separadas de cada texto. Houve revisão durante a escrita, validador, check_citations e conferência por RDKit. O texto-fonte foi lido uma vez, em versão filtrada (sem blocos de questões) para as sete últimas seções; na de classificação dos hidrocarbonetos, as primeiras 80 linhas (introdução, págs. 3-4) não foram lidas.
