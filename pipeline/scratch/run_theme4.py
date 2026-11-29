import sys
from pathlib import Path
from audit_core import append_achados, append_report_block

THEME4_TEXT = """## Administração Pública na Constituição (direito-constitucional/administracao-publica)

### Administração Pública: princípios expressos — `direito-constitucional/administracao-publica-principios-expressos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Rigorosa análise do caput do art. 37 da CF/88 e dos cinco princípios expressos constitucionais da Administração Pública direta e indireta de qualquer dos Poderes da União, dos Estados, do DF e dos Municípios.
- **Lacunas**: Nenhuma. Apresenta o princípio da legalidade estrita, impessoalidade (vedação de promoção pessoal em publicidade governamental - art. 37, § 1º), moralidade administrativa e distinção de legalidade, publicidade (e suas exceções de segurança do Estado e intimidade) e eficiência (acrescentada pela EC 19/1998).
- **Didática**: O tratamento de cada letra do mnemônico **LIMPE** com exemplos concretos e jurisprudência do STF e STJ é exemplar.
- **Como eu explicaria**: Sistematizaria o art. 37, caput e § 1º na "Chave da Blindagem contra o Pessoalismo":
  - *Mnemônico Universal*: **LIMPE** (Legalidade, Impessoalidade, Moralidade, Publicidade, Eficiência);
  - *O Princípio da Impessoalidade em Duas Vertentes*:
    - 1. *Vertente Externa (Finalidade pública)*: A atuação estatal visa sempre ao interesse público geral, sendo nulo o ato praticado para beneficiar amigos ou prejudicar inimigos (desvio de finalidade);
    - 2. *Vertente Interna (Imputação volitiva e vedação de autopromoção - Art. 37, § 1º)*: Os atos não pertencem ao governante, mas ao órgão público. A publicidade dos atos, programas, obras, serviços e campanhas dos órgãos públicos **deve ter caráter exclusivamente educativo, informativo ou de orientação social**, dela **NÃO** podendo constar nomes, símbolos ou imagens que caracterizem promoção pessoal de autoridades ou servidores públicos.
  - *Súmula Vinculante 13 (Antinepotismo como decorrência direta dos princípios da moralidade e impessoalidade)*:
    - É inconstitucional a nomeação de cônjuge, companheiro ou parente em linha reta, colateral ou por afinidade, até o **3º grau**, para cargo em comissão, função de confiança ou função gratificada em qualquer dos Poderes da União, Estados, DF e Municípios, compreendido o ajuste mediante designações recíprocas (nepotismo cruzado).
    - *Ressalva do STF*: A vedação da SV 13 **não se aplica, em regra, a cargos puramente políticos** (Ministros de Estado e Secretários Estaduais/Municipais), ressalvada a hipótese de manifesto desvio de finalidade ou ausência absoluta de qualificação técnica para o cargo.
  - Referências: CF/88, art. 37, caput e § 1º; EC 19/1998; STF Súmula Vinculante 13 e RE 579.951/RN.
- **Forma**: Muito analítica e fluida (3818 palavras).
- **Fixação**: 3 questões comentadas (tec_2775266, tec_2775267, tec_2984645), gabaritos D, E e B comentados com precisão.
- **Sugestão de ação**: MANTER.

### Princípios implícitos, agentes públicos e concurso público — `direito-constitucional/principios-implicitos-agentes-publicos-concurso-publico`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Texto perfeitamente harmonizado com a jurisprudência das Cortes Superiores. Detalha a supremacia do interesse público sobre o privado, indisponibilidade do interesse público, autotutela (Súmulas 346 e 473 do STF), razoabilidade, proporcionalidade, continuidade dos serviços públicos e segurança jurídica / confiança legítima.
- **Lacunas**: Nenhuma. Apresenta o regime do concurso público (art. 37, I a IV) e a classificação dos agentes públicos de Hely Lopes Meirelles (agentes políticos, administrativos, honoríficos, delegados e credenciados).
- **Didática**: A explicação do direito subjetivo à nomeação com base no Tema 161 do STF é impecável.
- **Como eu explicaria**: Estruturaria as Regras do Concurso Público em três postulados constitucionais:
  - *1. Prazo de Validade e Prorrogação (Art. 37, III)*:
    - O prazo de validade do concurso público é de **até 2 anos**, prorrogável **uma única vez, por igual período**. O edital pode fixar prazo menor (ex.: 6 meses, 1 ano), mas a prorrogação deve ser estritamente por igual tempo;
  - *2. O Direito Subjetivo à Nomeação (STF Tema 161 - RE 598.099)*:
    - O candidato aprovado dentro do número de vagas previsto no edital possui **direito público subjetivo à nomeação** dentro do prazo de validade do concurso. A Administração só pode deixar de nomeá-lo em situações absolutamente excepcionais, imprevisíveis, graves e supervenientes (as 4 notas da excepcionalidade do STF);
  - *3. A Súmula 473 do STF (Autotutela Administrativa)*:
    - "A administração pode anular seus próprios atos, quando eivados de vícios que os tornam ilegais, porque deles não se originam direitos; ou revogá-los, por motivo de conveniência ou oportunidade, respeitados os direitos adquiridos, e ressalvada, em todos os casos, a apreciação judicial".
  - Referências: CF/88, art. 37, I a IV; STF RE 598.099/MS (Tema 161) e RE 837.311 (Tema 784); Súmulas 346 e 473 do STF.
- **Forma**: Padrão técnico irrepreensível.
- **Fixação**: 3 questões ricas (tec_3106699, tec_3145681, tec_3262136), gabaritos D, D e B comentados com clareza.
- **Sugestão de ação**: MANTER.

### Cargos em comissão, direitos sociais e remuneração — `direito-constitucional/cargos-comissao-direitos-sociais-remuneracao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Rigorosa distinção entre cargo em comissão e função de confiança no art. 37, V, garantias remuneratórias (art. 37, X e XI) e teto constitucional.
- **Lacunas**: Nenhuma. Aborda as regras dos subtetos estaduais e municipais e a aplicação isolada do teto em acumulações lícitas (Temas 377 e 384 do STF).
- **Didática**: A tabela de contraste entre Função de Confiança e Cargo em Comissão resolve as dúvidas clássicas de candidatos.
- **Como eu explicaria**: Estruturaria o art. 37, V e o Teto Remuneratório em dois quadros comparativos:
  - *Função de Confiança vs. Cargo em Comissão (Art. 37, V)*:
    - **Função de Confiança**: exercida **EXCLUSIVAMENTE por servidor ocupante de cargo efetivo**;
    - **Cargo em Comissão**: preenchido por servidores de carreira nos casos, condições e percentuais mínimos previstos em lei, **e também por pessoas estranhas ao serviço público** (livre nomeação e livre exoneração);
    - *Destinação constitucional obrigatória*: ambos destinam-se **apenas às atribuições de direção, chefia e assessoramento** (é inconstitucional criar cargo em comissão para atribuições burocráticas, técnicas ou operacionais comuns - STF Tema 1010).
  - *O Teto Remuneratório (Art. 37, XI)*:
    - *Teto Geral Nacional*: Subsídio mensal dos **Ministros do Supremo Tribunal Federal**;
    - *Subtetos nos Municípios*: O subsídio do **Prefeito**;
    - *Subtetos nos Estados e no DF*:
      - No Poder Executivo: subsídio do Governador;
      - No Poder Legislativo: subsídio dos Deputados Estaduais/Distritais;
      - No Poder Judiciário: subsídio dos Desembargadores do Tribunal de Justiça (limitado a 90,25% do subsídio dos Ministros do STF), aplicável também aos membros do Ministério Público, Procuradores e Defensores Públicos.
    - *Tema 377 e 384 do STF*: Nos casos de acumulação lícita de cargos públicos, o teto remuneratório deve incidir **isoladamente sobre a remuneração de cada um dos cargos**, e não sobre o somatório!
  - Referências: CF/88, art. 37, V, X e XI; STF RE 602.043 (Tema 377) e RE 612.975 (Tema 384); RE 1.041.210 (Tema 1010).
- **Forma**: Muito boa.
- **Fixação**: 3 questões comentadas (tec_2681281, tec_2063634, tec_2236457), gabaritos D, D e C corretos.
- **Sugestão de ação**: MANTER.

### Acumulação de cargos, mandato eletivo e regime do servidor — `direito-constitucional/acumulacao-cargos-mandato-eletivo-regime-servidor`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto fiel às hipóteses excepcionais de acumulação remunerada do art. 37, XVI e às regras do servidor público em exercício de mandato eletivo do art. 38.
- **Lacunas**: Nenhuma.
- **Didática**: A exposição do art. 38 e a compatibilidade de horários do Vereador é exposta de forma didática e objetiva.
- **Como eu explicaria**: Criaria a "Tabela do Artigo 38 (O Servidor no Mandato Eletivo)":
  - *1. Mandato Eletivo Federal, Estadual ou Distrital (Senador, Deputado Federal/Estadual/Distrital)*:
    - Afastamento do cargo público: **OBRIGATÓRIO**;
    - Opção de remuneração: **NÃO PODE OPTAR** (recebe o subsídio do mandato parlamentar).
  - *2. Mandato Eletivo de Prefeito e Vice-Prefeito*:
    - Afastamento do cargo público: **OBRIGATÓRIO**;
    - Opção de remuneração: **SIM, PODE OPTAR** (escolhe entre o subsídio de Prefeito ou a remuneração do cargo efetivo).
  - *3. Mandato Eletivo de Vereador*:
    - *Se houver compatibilidade de horários*: Exerce o mandato e o cargo público e **RECEBE AS DUAS REMUNERAÇÕES** cumulativamente;
    - *Se NÃO houver compatibilidade de horários*: Afasta-se do cargo público e **PODE OPTAR** pela sua remuneração.
  - *Regras comuns do Art. 38*:
    - O tempo de serviço é contado para todos os efeitos legais, **exceto para promoção por merecimento**;
    - Mantém o recolhimento das contribuições previdenciárias para o seu regime de previdência como se no cargo estivesse.
  - Referências: CF/88, arts. 37, XVI e XVII, e art. 38; STF RE 612.975/MT.
- **Forma**: Excelente estruturação e clareza.
- **Fixação**: 3 questões selecionadas (tec_2334285, tec_2579405, tec_2579409), gabaritos A, E e E comentados de forma rica.
- **Sugestão de ação**: MANTER.

### Estabilidade extraordinária e regime previdenciário dos servidores — `direito-constitucional/estabilidade-extraordinaria-regime-previdenciario-servidores`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA
- **Erros de conteúdo**: Nenhum. Análise da estabilidade ordinária de 3 anos do art. 41 (EC 19/1998) e da estabilidade excepcional do art. 19 do ADCT, bem como das reformas da previdência (EC 103/2019 no art. 40 da CF/88).
- **Lacunas**: Nenhuma. Aborda as quatro hipóteses constitucionais de perda do cargo do servidor estável (art. 41, § 1º) e os princípios do RPPS (caráter contributivo e solidário).
- **Didática**: A distinção entre reintegração, recondução, disponibilidade e aproveitamento (art. 41, §§ 2º e 3º) é impecável.
- **Como eu explicaria**: Estruturaria o "Quadrante da Movimentação do Servidor Estável" (Art. 41, §§ 2º e 3º):
  - *Cenário: O servidor estável 'A' foi demitido ilegalmente e ingressou na Justiça. Seu cargo foi ocupado pelo servidor 'B'. A Justiça anulou a demissão de 'A'. O que acontece?*
    1. **Reintegração de 'A'**: O servidor injustiçado 'A' é **reintegrado** ao cargo original, com ressarcimento integral de todas as remunerações e vantagens retroativas;
    2. **Destino de 'B' (Ocupante da vaga)**:
       - Se 'B' for **estável**: será **reconduzido** ao cargo de origem (sem direito a indenização), ou **aproveitado** em outro cargo de atribuições semelhantes, ou posto em **disponibilidade** remunerada proporcional ao tempo de serviço;
       - Se 'B' **não for estável**: é simplesmente exonerado ou reconduzido (se ocupava outro cargo na carreira).
  - *As 4 Hipóteses de Perda do Cargo do Servidor Estável (Art. 41, § 1º)*:
    - 1. Sentença judicial transitada em julgado;
    - 2. Processo administrativo disciplinar (PAD) no qual lhe seja assegurada ampla defesa;
    - 3. Procedimento de avaliação periódica de desempenho, na forma de Lei Complementar, assegurada ampla defesa;
    - 4. Excesso de despesa com pessoal (art. 169, § 4º da CF e LRF).
  - Referências: CF/88, art. 40 (EC 103/2019), art. 41 e art. 19 do ADCT; STF Súmula Vinculante 33.
- **Forma**: Muito sólida e técnica.
- **Fixação**: 3 questões comentadas (tec_2609619, tec_2609625, tec_2775268), gabaritos D, E e C corretos.
- **Sugestão de ação**: MANTER.

### Responsabilidade civil do Estado, improbidade e militares estaduais — `direito-constitucional/responsabilidade-civil-estado-improbidade-militares-estaduais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Texto atualizado com o Tema 940 do STF (dupla garantia e ação direta contra o Estado), com a Lei Federal nº 14.230/2021 (exigência de dolo específico na improbidade administrativa do art. 37, § 4º) e com as Emendas Constitucionais nº 101/2019 e 103/2019 aplicáveis aos militares estaduais (art. 42 da CF/88).
- **Lacunas**: Nenhuma.
- **Didática**: A explicitação do art. 37, § 6º e a diferenciação entre condutas comissivas (responsabilidade objetiva pelo risco administrativo) e omissivas (responsabilidade subjetiva por falta do serviço, ressalvada a custódia em presídios) orienta perfeitamente o estudante.
- **Como eu explicaria**: Estruturaria o Artigo 37, § 6º e o Tema 940 do STF na "Regra das Duas Fases da Responsabilidade":
  - *Fase 1: Vítima vs. Estado (Relação Externa)*:
    - A responsabilidade das pessoas jurídicas de direito público e das de direito privado prestadoras de serviços públicos é **OBJETIVA** (Teoria do Risco Administrativo). A vítima só precisa provar três elementos: 1. A conduta estatal; 2. O dano; 3. O nexo de causalidade. **NÃO precisa provar dolo nem culpa do agente!**
    - *Excludentes do nexo causal*: culpa exclusiva da vítima, caso fortuito/força maior e fato exclusivo de terceiro.
  - *Fase 2: Estado vs. Servidor (Ação Regressiva / Relação Interna)*:
    - O Estado, após pagar a indenização à vítima, tem direito de regresso contra o servidor público responsável pelo dano.
    - Na ação regressiva, a responsabilidade é **SUBJETIVA**: o Estado **tem que provar que o servidor agiu com DOLO ou CULPA**.
  - *A Tese do Tema 940 do STF (Princípio da Dupla Garantia)*:
    - A ação de indenização por dano causado por agente público deve ser ajuizada **EXCLUSIVAMENTE contra o Estado** ou a concessionária. O particular prejudicado **NÃO PODE ajuizar a ação diretamente contra o servidor público**, nem incluir o servidor no polo passivo em litisconsórcio passivo facultativo! Isso protege o particular (recebe do Estado solvente) e protege o agente público (não sofre perseguições pessoais no exercício da função).
  - *Militares Estaduais e Acumulação (Art. 42 e EC 101/2019)*: Os militares estaduais da área da saúde e da educação agora podem acumular seus cargos com outro cargo civil das mesmas áreas (saúde ou professor), desde que haja compatibilidade de horários.
  - Referências: CF/88, art. 37, §§ 4º e 6º, e art. 42; STF RE 1.027.633/SP (Tema 940); Lei 14.230/2021.
- **Forma**: Padrão editorial de excelência (3462 palavras).
- **Fixação**: 3 questões comentadas (tec_2984646, tec_3106700, tec_3145682), gabaritos B, D e A devidamente justificados.
- **Sugestão de ação**: MANTER.

---
"""

ACHADOS_T4 = [
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/administracao-publica-principios-expressos",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Explicar a impessoalidade em duas vertentes (finalidade publica e imputacao volitiva do art. 37 par. 1o com vedacao de autopromocao) e a Sumula Vinculante 13 (antinepotismo e ressalva dos cargos politicos)",
        "fonte": "CF/88 art. 37 caput e par. 1o; STF Sumula Vinculante 13"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/principios-implicitos-agentes-publicos-concurso-publico",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar as regras de concurso publico pelo direito subjetivo a nomeacao dos aprovados dentro das vagas do edital (STF Tema 161) e a autotutela administrativa da Sumula 473",
        "fonte": "CF/88 art. 37 III-IV; STF RE 598.099 (Tema 161) e Sumula 473"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/cargos-comissao-direitos-sociais-remuneracao",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Sistematizar a distincao entre funcao de confianca (privativa de concursado efetivo) e cargo em comissao no art. 37 V e o calculo isolado do teto remuneratorio na acumulacao licita (Temas 377 e 384)",
        "fonte": "CF/88 art. 37 V e XI; STF RE 602.043 (Tema 377) e RE 612.975 (Tema 384)"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/acumulacao-cargos-mandato-eletivo-regime-servidor",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Apresentar a tabela decisoria do art. 38 para mandato eletivo (parlamentar federal/estadual afasta sem opcao, prefeito afasta com opcao, vereador acumula se compativel)",
        "fonte": "CF/88 arts. 37 XVI e 38"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/estabilidade-extraordinaria-regime-previdenciario-servidores",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Ensinar o quadrante da movimentacao do servidor estavel no art. 41 paragrafos 2o e 3o (reintegracao do titular demitido e reconducao, aproveitamento ou disponibilidade do ocupante)",
        "fonte": "CF/88 art. 41 e ADCT art. 19"
    },
    {
        "disciplina": "direito-constitucional",
        "secao": "direito-constitucional/responsabilidade-civil-estado-improbidade-militares-estaduais",
        "tipo": "COMO_EU_EXPLICARIA",
        "prioridade": "BAIXA",
        "resumo": "Estruturar o art. 37 par. 6o nas duas fases da responsabilidade (externa objetiva pelo risco administrativo e interna subjetiva regressiva) e o Tema 940 do STF da dupla garantia",
        "fonte": "CF/88 art. 37 par. 6o; STF RE 1.027.633 (Tema 940) e Lei 14.230/2021"
    }
]

if __name__ == "__main__":
    append_report_block(THEME4_TEXT, mode="a")
    append_achados(ACHADOS_T4)
    print("Tema 4 gravado com sucesso no relatorio e achados.csv.")
