# Correções pós-auditoria — estatística

## `estatistica/distribuicao-poisson-eventos-raros-taxa-media`
- CORRIGIDO [ALTA] tabela chamava p · X de Poisson — prova: https://www.probabilitycourse.com/chapter11/11_1_3_merging_and_splitting_poisson_processes.php (filtragem: a contagem dos retidos é Poisson(pλ); p · X tem suporte em múltiplos de p) — linha da tabela passou a falar da contagem dos eventos retidos.
- CORRIGIDO [ALTA] n · p < 10 como condição suficiente — prova: https://openstax.org/books/introductory-statistics-2e/pages/4-6-poisson-distribution ("probability of success is small" e n grande) — regra exige n grande e p pequeno juntos; tirado "de concursos".
- CORRIGIDO [ALTA] abertura chamava as contagens de contínuas — prova: mesma página OpenStax ("The Poisson distribution is discrete") — "contagens (variáveis discretas) ao longo de um intervalo contínuo".
- DUVIDA [BAIXA] eventos simultâneos/identificação por média e variância — prioridade baixa, não tratada.

## `estatistica/moda-mediana-assimetria-distribuicao`
- CORRIGIDO [ALTA] "média e mediana sempre únicas" — prova: https://www.probabilitycourse.com/chapter3/3_3_0_chapter3_problems.php (mediana discreta pode ser um intervalo) — mediana única só com a convenção do ponto médio.
- CORRIGIDO [ALTA] média = mediana = moda em toda simétrica — prova: https://openstax.org/books/introductory-statistics-2e/pages/2-6-skewness-and-the-mean-median-and-mode e conta (Bin(3; 0,5): P(1) = P(2) = 0,375) — restrito a simétrica unimodal no texto, diagrama, tabela e "Para fixar"; exemplos da Bin(3; 0,5) bimodal e do dado amodal.
- CORRIGIDO [MEDIA] mediana como "duas metades exatas de 0,50" — prova: mesma página do probabilitycourse — "pelo menos metade de cada lado"; metades exatas só no caso contínuo (texto e "Para fixar").
- DUVIDA [BAIXA] ordem das medidas na assimetria sem ressalva — baixa prioridade, não tratada.

## `estatistica/tamanho-amostra-assimetria-curtose`
- CORRIGIDO [ALTA] nível de confiança como probabilidade de o intervalo já construído conter o parâmetro — prova: https://www.itl.nist.gov/div898/handbook/prc/section1/prc14.htm — redefinido como proporção dos intervalos que conteriam o parâmetro em amostragens repetidas.
- CORRIGIDO [ALTA] platicúrtica "mais dispersa" — prova: https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm (curtose = caudas pesadas ou leves em relação à normal) — coluna de interpretação passou a falar de caudas, com frase "curtose não é dispersão".
- CORRIGIDO [MEDIA] n cresce "ao quadrado" também com p(1 − p) — prova: conta n = z²p(1 − p)/E² (linear em p(1 − p)) — linha da tabela separa σ² (média) e p(1 − p) (proporção).
- DUVIDA [BAIXA] ordem moda/mediana/média como regra sem exceção — baixa prioridade, não tratada.
