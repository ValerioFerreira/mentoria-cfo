# Escrita: Química, Reações e cálculos químicos (AGENTE-ESCRITA-16, 2026-11-25)

## Seções e status
As nove estão em PRONTO_PARA_REVISAO (.md e .fixacao.json), com 0 erro no validador e 0 artigo inexistente (não há citações de lei).

| Seção | Tipo | Importância | Palavras / ref. | Visuais | Quadros | Cobertura | Fixação |
|---|---|---|---|---|---|---|---|
| classificacao-reacoes | CORRECAO | BASE | 1171 / 960 | 3 | 3 | 0,63 | 4 AOCP, 0 inéditas |
| balanceamento-tentativas | NOVA | BASE | 3144 / 5330 | 9 | 10 | 0,53 | 5 AOCP (uma C/E), 0 |
| balanceamento-redox | NOVA | MEDIA | 4488 / 8800 | 9 | 17 | 0,52 | 6 AOCP (uma C/E), 0 |
| massa-atomica-leis-ponderais | CORRECAO | MEDIA | 2859 / 5680 | 7 | 10 | 0,61 | 3 AOCP + 1 inédita nova |
| mol-massa-molar-volume-molar | CORRECAO | MEDIA | 2373 / 3800 | 5 | 8 | 0,59 | 3 AOCP, 0 |
| gases-ideais | NOVA | ALTA | 811 / 430 | 3 | 4 | sem texto-fonte medido | 3 AOCP, 0 |
| estequiometria | NOVA | ALTA | 1850 / 2120 | 5 | 7 | 0,54 | 4 AOCP, 0 |
| rendimento-pureza-excesso | NOVA | ALTA | 2339 / 3360 | 3 | 10 | 0,51 | 3 AOCP + 1 inédita nova |
| formula-molecular | NOVA | ALTA | 1591 / 2160 | 5 | 8 | 0,53 | 1 AOCP + 3 inéditas já no banco |

Não há candidatas Cebraspe nestas exportações.

## Descartes da Fixação
Cada .fixacao.json lista os ids e motivos. Os motivos são: outro assunto (a maior parte, pois o trecho do planejador mistura gases, soluções, polímeros e unidades com estes temas), figura essencial (tec_2189288, tec_958622, tec_1001393) e questão reservada a outra seção do tema.

## Avisos restantes
- Cobertura abaixo de 0,60 (tentativas, redox, mol, estequiometria, rendimento, fórmulas): os termos faltantes são sobretudo fórmulas, números, nomes e analogias dos exemplos do material-base, não reaproveitados, além de palavras de conversa. Para passar de 0,50 foram acrescentados parágrafos (vocabulário de enunciado, unidades, leitura de equações, analogias, exemplos extras). O revisor deve avaliar se algum soa como enchimento, sobretudo em tentativas e mol.
- Tamanho: classificação acima da faixa (solubilidade e oxirredução, pedida no edital). Gases acima (referência vem de complemento muito sintético; assunto ALTA). Redox cerca de 51% da referência e massa cerca de 50% (muita repetição de exemplos no material-base).
- Fórmulas: 8 quadros (um resolvido por método).

## O que mudou nas correções
- classificacao-reacoes: blocos reescritos com os mesmos títulos; nova parte de oxirredução; tabela de solubilidade; fila de reatividade completada; exemplos próprios; Fixação trocada (inéditas migradas por questões reais).
- massa-atomica-leis-ponderais: blocos reescritos; removidas remissões a página e o exemplo alheio do cloro; corrigida a ideia de que 1 u é a massa de um núcleon; proporções múltiplas, defeito de massa e massa molar como ponte; Fixação refeita.
- mol-massa-molar-volume-molar: costura feita; definição do mol de 2019; três condições de volume molar; parte nova de grandezas e densidade; removido o quadro do ouro; Fixação refeita. A dilatação anômala da água, presente na matéria-prima de costura, ficou fora (não está nos blocos nem na ficha).
- As respostas estão no fim dos três .revisao.md. Campos origem, blocos e costura foram mantidos.

## Fontes abertas
OpenStax Chemistry 2e (2.1, 2.3, 3.1, 3.2, 4.1 a 4.4, 9.2, 9.3), NIST (constantes CODATA, redefinição do mol, composição isotópica do cobre) e CIAAW (pesos atômicos). Wikipédia não foi usada. O Gold Book da IUPAC pediu verificação antirrobô e não foi usado.

## Conferências feitas
- Script de balanceamento (átomos e cargas) sobre os textos; os itens apontados são enunciados ainda sem coeficientes, semirreações incompletas de propósito ou esquemas genéricos (A + B).
- 39 resultados numéricos dos exemplos recalculados por script. Os gabaritos das questões usadas foram refeitos à mão e concordam com o banco.
- SMILES (CCO, COC, ácido acetilsalicílico) conferidos com RDKit. O SVG de Lewis foi renderizado e visto. Os diagramas mermaid não foram renderizados.

## Erros vistos no material-base
- a00/a07: definição antiga do mol (12 g de carbono-12) apresentada como atual; unidade u tratada como a massa de um próton ou nêutron.
- a07, pág. 15: "8 mols de A resultam em 20 mols de A" (o correto é C); equação do trinitrato de glicerina com O₂ nos dois lados.
- a07, págs. 19-20: na resolução do silício, a massa obtida aparece rotulada como SiO₂, e o resultado (84,3%) difere da alternativa (84,4%).
- a03, pág. 15: troca de lado na contagem de oxigênio de um exemplo.

## Dúvidas e PENDÊNCIAS para o revisor
- Sem fonte aberta nesta sessão (conhecimento consolidado, conferir por amostra): filas de reatividade de metais e ametais; solubilidade de sulfetos de alcalinoterrosos nas tabelas escolares; produtos do permanganato conforme o meio; valor de 24,5 L/mol a 25 °C; lei de Graham em massa; uso do analisador elementar e da espectrometria de massas.
- O item de edital geral:2.6a (célula galvânica e potencial) só é mencionado em balanceamento-redox; deve ser coberto pela seção de pilhas.
- geral:1.5a (Lewis) está resumido em formula-molecular, com prerequisito declarado em ligacao-covalente-lewis.
- Repetições com outras seções, intencionais e curtas: massa molar (massa × mol), volume molar (mol × gases), densidade (mol × propriedades dos materiais), Nox (classificação e redox).
- formula-molecular é ALTA e tem Fixação fraca em banco real (uma questão AOCP).
- tec_610229 (gases) traz figura de diagrama de fases, dispensável para a conta; o enunciado não dá a massa molar do UF₆ (o comentário informa).
- tec_3596313: o valor exato é 5,68 kg e a alternativa do banco é 5,6 kg (mantido o gabarito).

## Limites da autorrevisão
Não fiz as três leituras integrais. Reli por inteiro apenas a seção de mol, no fim; nas demais houve revisão durante a redação, validador, scripts e conferência pontual. Os textos que receberam inserções posteriores (tentativas, redox, rendimento, estequiometria, fórmulas, massa) pedem leitura corrida de coesão.
