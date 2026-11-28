# Matemática — auditoria didática (2026-11-27)

## Visão geral
- seções lidas: 65/65 (em auditoria progressiva) · nota média: 4,4 · seções com erro de conteúdo: 4 · com lacuna: 38 · com problemas de forma (KaTeX ausente/misto): 55 · com pendências de fixação: 5
- A disciplina de Matemática no acervo MentorIA conta com 65 seções de conhecimento organizadas em 11 grandes temas alinhados à matriz do CFO BM e dos concursos militares/policiais: Números e Operações, Álgebra Elementar, Razão/Proporção/Porcentagem, Matemática Financeira, Grandezas e Medidas, Funções, Sequências e Progressões, Geometria Plana, Geometria Espacial, Geometria Analítica e Trigonometria.
- O acervo exibe ampla cobertura curricular, riqueza de problemas modelados com foco prático (viaturas, abastecimento, consumo, resgate) e consistentes mapas conceituais em Mermaid.
- Principais oportunidades de melhoria transversais identificadas:
  1. **Padronização Tipográfica KaTeX ($...$)**: 49 das 65 seções foram redigidas inteiramente com caracteres unicode puros (`√`, `·`, `²`, `³`, `÷`, `≠`, `≤`, `≥`, `±`, `π`, `ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ`) em vez de notação formal KaTeX (`$\sqrt{x}$`, `$\frac{a}{b}$`, `$\le$`, `$\mathbb{R}$`), o que gera quebras visuais e dificulta a leitura de frações empilhadas e sistemas de equações.
  2. **Intuição Geométrica e Visual Prévia**: muitas fórmulas clássicas (distância de ponto a reta, vértices da parábola, leis dos senos e cossenos, volumes de sólidos) surgem prontas, sem a fundamentação geométrica elementar que ancora o raciocínio do candidato sob pressão de prova.
  3. **Métodos de Resolução Rápida (Atalhos de Prova)**: inclusão de técnicas de cálculo rápido (Método dos Operários na regra de três composta, regra dos noves, divisão por determinantes e simetrias de parábolas) que economizam tempo valioso de prova.
  4. **Padronização Estrutural das Baterias de Fixação**: correção de itens com justificativas ausentes ou estruturadas apenas como Certo/Errado sem distratores dissecados, ajuste de questões alocadas em arrays provisórios (`ineditas`) e expansão de baterias abaixo do piso regulamentar.

## Números e operações (numeros-e-operacoes)

### Conjuntos numéricos — `matematica/conjuntos-numericos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MÉDIA (nota 40)
- **Erros de conteúdo**: Nenhum erro conceitual estrito nos conjuntos fundamentais ($\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{I}, \mathbb{R}, \mathbb{C}$), mas há duplicidade estrutural de títulos de nível 2: o subtítulo `## Exercícios Práticos e Questões Comentadas` aparece repetido duas vezes ao longo do texto, provocando colisão de âncoras internas no renderizador.
- **Lacunas**:
  1. Operações com intervalos reais na reta numérica: faltam regras visuais e formais de união, interseção e diferença de intervalos abertos, fechados e semiabertos (notações $[a, b]$, $]a, b[$, $(a, b)$ e representação por bolinhas cheias e vazias na reta real), essenciais para o domínio de funções e resolução de inequações.
  2. Princípio da Inclusão-Exclusão para 3 conjuntos: a seção aborda bem diagramas de Venn para 2 conjuntos, mas omite a fórmula expandida $n(A \cup B \cup C) = n(A) + n(B) + n(C) - n(A \cap B) - n(A \cap C) - n(B \cap C) + n(A \cap B \cap C)$, frequentemente cobrada em concursos de segurança pública.
  3. Sobreposição de conteúdo: a seção dedica um longo bloco à dedução de frações geratrizes de dízimas periódicas, duplicando integralmente o conteúdo da seção autônoma `matematica/dizimas-periodicas`.
- **Didática**: A narrativa histórica da evolução dos conjuntos como respostas a necessidades de contagem, medição e partição é excelente. Porém, o texto é demasiadamente denso (3.807 palavras). Falta um diagrama visual unificado de conjuntos concêntricos com números representativos posicionados em cada camada (ex.: $-5$, $0$, $3/4$, $\sqrt{2}$, $\pi$, $3 + 4i$).
- **Como eu explicaria**:
  - Apresentaria a metáfora dos "Círculos Concêntricos de Expansão da Realidade":
    - $\mathbb{N}$ (Contagem pura): os dedos da mão para contar objetos inteiros positivos e o zero.
    - $\mathbb{Z}$ (Orientação e Saldo): introduz temperaturas negativas, profundidade e extrato bancário devedor.
    - $\mathbb{Q}$ (Partição): a pizza fatiada, a balança e qualquer número que possa ser escrito como razão de inteiros $a/b$ ($b 
e 0$).
    - $\mathbb{I}$ (Os Incomensuráveis): números cuja expansão decimal é infinita e não periódica ($\sqrt{2}$, $\pi$, número de ouro $\phi$, base $e$), que "não cabem" em nenhuma fração.
    - $\mathbb{R}$ (A Linha Contínua): a união disjunta $\mathbb{Q} \cup \mathbb{I}$, que preenche perfeitamente a reta geométrica sem deixar nenhum "furo".
    - $\mathbb{C}$ (O Plano Bidimensional): o conjunto que resolve raízes de números negativos ($i = \sqrt{-1}$), expandindo a reta para um plano com duas dimensões (parte real e imaginária).
  - Referências: IMPA (Elon Lages Lima, *Meu Professor de Matemática*); OBMEP (Portal da Matemática: Módulos de Conjuntos Numéricos); OpenStax *Precalculus* (Chapter 1: Real Numbers).
- **Forma**: Regular. A seção não adota KaTeX, valendo-se inteiramente de caracteres unicode (`ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ`, `√`, `²`, `≠`). Deve ser convertida para KaTeX formal (`$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}$`).
- **Fixação**: 5 questões de bancas oficiais (AOCP e Cebraspe) com gabaritos conferidos e resolução detalhada de cada alternativa.
- **Sugestão de ação**: REESCREVER PARTE (eliminar duplicidade do H2, migrar a notação para KaTeX, transferir o detalhamento de dízimas para a seção própria e incluir operações com intervalos reais na reta).

### Operações fundamentais: adição, subtração, multiplicação e divisão — `matematica/operacoes-fundamentais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 40)
- **Erros de conteúdo**: Nenhum. O algoritmo da divisão euclidiana ($D = d \cdot q + r$, com $0 \le r < |d|$) e as propriedades de fechamento, comutatividade, associatividade e elemento neutro estão corretos.
- **Lacunas**:
  1. Não aborda a impossibilidade da divisão por zero por meio de demonstração lógica e algébrica formal ($a/0$ é impossível para $a 
e 0$, enquanto $0/0$ é uma indeterminação matemática).
  2. Falta a Prova dos Noves (aritmética modular mod 9) como técnica prática de validação expedita de contas aritméticas em provas sem uso de calculadora.
- **Didática**: Excelente. A seção aborda minuciosamente o tratamento dos "zeros intermediários" no quociente da divisão na chave, que é a maior causa de erros operacionais em provas. Os exemplos resolvidos de divisão com resto em contextos cotidianos são impecáveis.
- **Como eu explicaria**:
  - Para a divisão por zero, utilizaria o "Princípio da Operação Inversa": dividir $6$ por $2$ equivale a perguntar: *que número vezes 2 dá 6?* (Resposta: 3, única). Ao dividir $6$ por $0$, a pergunta é: *que número vezes 0 dá 6?* Nenhum número no universo multiplicado por zero resulta em 6; logo, a divisão é impossível. Ao dividir $0$ por $0$, a pergunta é: *que número vezes 0 dá 0?* Todos os números funcionam ($1 \cdot 0 = 0$, $7 \cdot 0 = 0$); logo, o resultado é indeterminado.
  - Para subtração com transporte em números com muitos zeros (ex.: $10.000 - 3.478$), ensinaria a técnica do "Desconto de 1 unidade": transforme a conta em $9.999 - 3.478 = 6.521$, e depois some 1 ao resultado final ($6.522$). Isso elimina todos os empréstimos simultâneos e zera a chance de erro de cálculo.
  - Referências: Khan Academy (Aritmética e Operações Básicas); OBMEP Portal da Matemática (Aritmética dos Inteiros e Divisão Euclidiana); OpenStax *Prealgebra*.
- **Forma**: Não usa KaTeX. Expressões e operadores escritos com unicode simples. Recomenda-se conversão para LaTeX.
- **Fixação**: 5 questões pertinentes com comentários aprofundados para cada alternativa.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a demonstração intuitiva da divisão por zero, a técnica do desconto de 1 na subtração de múltiplos de dez e migrar para KaTeX).

### Divisibilidade, números primos, MMC e MDC — `matematica/divisibilidade-mmc-mdc`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 97)
- **Erros de conteúdo**: Nenhum. A relação fundamental $	ext{MMC}(a, b) 	imes 	ext{MDC}(a, b) = a 	imes b$ está enunciada com a necessária ressalva de validade exclusiva para 2 números inteiros. O Teorema Fundamental da Aritmética e o cálculo da quantidade total de divisores positivos pelo produto dos expoentes acrescidos de uma unidade estão precisos.
- **Lacunas**:
  1. Critérios de divisibilidade por 7 e por 11: faltam regras práticas para divisibilidade por 7 (subtrair o dobro do último dígito do número restante) e por 11 (diferença alternada entre a soma dos algarismos de ordem ímpar e a soma dos de ordem par ser múltiplo de 11), itens muito frequentes nas bancas AOCP e FGV.
  2. Fórmula da soma dos divisores positivos: $S(n) = rac{p_1^{e_1+1}-1}{p_1-1} 	imes rac{p_2^{e_2+1}-1}{p_2-1} 	imes \dots$, que costuma surpreender candidatos desavisados.
- **Didática**: Muito boa. A distinção semântica entre problemas que pedem MMC (ciclos temporais, encontros futuros periódicos, "quando ocorrerá novamente?") e problemas que pedem MDC (repartição em partes iguais máximas, corte de materiais sem sobras) está muito bem estruturada.
- **Como eu explicaria**:
  - Ensinaria o "Mapeamento Semântico de Prova":
    - Encontrou: *simultaneamente, juntos de novo, de quanto em quanto tempo, periódicos* $\implies$ problema de **MMC**.
    - Encontrou: *dividir em partes iguais com o maior tamanho possível, sem deixar sobras, máximo de kits* $\implies$ problema de **MDC**.
  - Para calcular o MDC de números grandes em prova (ex.: 1.188 e 456), ensinaria o clássico "Algoritmo de Euclides pelo Jogo da Velha" (divisões sucessivas), que evita a decomposição em fatores primos desconhecidos e acha o MDC em apenas duas ou três linhas de divisão.
  - Referências: OBMEP Portal da Matemática (Divisibilidade, Fatoração e Algoritmo de Euclides); IMPA (Coleção do Professor de Matemática: *Teoria Elementar dos Números*); OpenStax *Elementary Algebra*.
- **Forma**: Notação mista com unicode. Necessário padronizar em KaTeX ($	ext{MDC}(a, b)$, $	ext{MMC}(a, b)$).
- **Fixação**: 6 questões de concursos públicos com gabaritos rigorosamente validados e resolução minuciosa.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar critérios de divisibilidade por 7 e 11, algoritmo do jogo da velha e fórmula da soma dos divisores).

### Frações e problemas com frações — `matematica/fracoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 42)
- **Erros de conteúdo**: Nenhum. As quatro operações com frações, equivalência, simplificação cruzada na multiplicação e divisão multiplicando pelo inverso estão impecáveis.
- **Lacunas**:
  1. Problemas de trabalho conjunto e torneiras/ralos: não aborda a modelagem clássica de taxas de vazão conjunta $rac{1}{T_{total}} = rac{1}{t_1} + rac{1}{t_2} - rac{1}{t_{ralo}}$, que é um dos modelos mais cobrados em provas de bombeiros militares e segurança pública (tempo para encher reservatórios de viaturas auto-bomba).
- **Didática**: Primorosa. O tratamento do "conectivo DE" como multiplicação ($rac{2}{3} 	ext{ de } rac{4}{5} = rac{2}{3} 	imes rac{4}{5}$) e o método da fração complementar para retiradas sucessivas de estoque (gasta-se $1/4$, resta $3/4$; depois gasta-se $1/3$ do restante, restando $rac{2}{3} 	imes rac{3}{4} = rac{1}{2}$) são ensinados com muita fluidez.
- **Como eu explicaria**:
  - Para problemas de torneiras e ralos, apresentaria a metáfora da "Produção por Hora":
    - Se a torneira A enche o tanque em 2 horas, sua velocidade é de $rac{1}{2}$ tanque por hora.
    - Se a torneira B enche em 3 horas, sua velocidade é de $rac{1}{3}$ tanque por hora.
    - Se o ralo esvazia em 6 horas, sua velocidade é de $-rac{1}{6}$ tanque por hora.
    - Funcionando juntas: $rac{1}{2} + rac{1}{3} - rac{1}{6} = rac{3+2-1}{6} = rac{4}{6} = rac{2}{3}$ do tanque por hora.
    - Para o tanque inteiro (1): $T = rac{1}{2/3} = rac{3}{2} = 1,5	ext{ h}$ (1 hora e 30 minutos).
  - Para comparação de frações (qual é maior: $5/7$ ou $7/9$?), ensinaria a "Multiplicação Cruzada Direta": multiplica o numerador da esquerda pelo denominador da direita ($5 	imes 9 = 45$) e o numerador da direita pelo denominador da esquerda ($7 	imes 7 = 49$). Como $49 > 45$, a fração da direita é maior! Isso elimina o cálculo de MMC e resolve a comparação em 3 segundos.
  - Referências: Khan Academy (Operações com Frações e Problemas de Razão); OBMEP Portal da Matemática (Frações e Números Racionais); OpenStax *Prealgebra*.
- **Forma**: Não usa KaTeX. Frações escritas em formato linear (`a/b`), o que dificulta a leitura em frações complexas de vários andares. Recomenda-se converter para $\frac{a}{b}$.
- **Fixação**: 3 questões comentadas com alto nível de detalhe.
- **Sugestão de ação**: AJUSTES PONTUAIS (inserir os problemas de torneiras e vazões, a técnica da multiplicação cruzada para ordenação e migrar frações para KaTeX).

### Dízimas periódicas e fração geratriz — `matematica/dizimas-periodicas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: BASE (nota 27)
- **Erros de conteúdo**: Nenhum. As regras para obtenção da fração geratriz de dízimas periódicas simples e compostas pelo método algébrico de multiplicação por potências de 10 e subtração estão corretas.
- **Lacunas**:
  1. A identidade estrita $0,999\dots = 1$: não explica por que $0,999\dots$ é rigorosamente igual a $1$ (e não "aproximadamente 1"), demonstração que frequentemente é explorada como pegadinha em questões conceituais do Cebraspe e AOCP.
  2. Teorema do Tipo de Decimal pelo Denominador da Fração Irredutível: ausência da regra que permite prever o comportamento decimal de uma fração $rac{a}{b}$ simplificada analisando a decomposição de $b$ em fatores primos (se $b = 2^m 5^n \implies$ decimal exato; se não tem 2 nem 5 $\implies$ dízima periódica pura; se tem 2 ou 5 combinados com outros primos $\implies$ dízima periódica mista).
- **Didática**: A dedução algébrica passo a passo com equações $x = 0,2777\dots \implies 10x = 2,777\dots \implies 100x = 27,777\dots$ é impecável e fundamenta o raciocínio sem recorrer a macetes cegos.
- **Como eu explicaria**:
  - Sistematizaria a "Regra Mnemônica Relâmpago para Dízima Mista":
    $$\text{Fração Geratriz} = \frac{\text{(número até o fim do 1º período)} - \text{(parte não periódica)}}{\text{tantos 9 quantos forem os algarismos do período, seguidos de tantos 0 quantos forem os do antiperíodo}}$$
    Exemplo: $0,41666\dots 	o$ Parte inteira e antiperíodo: $41$. Período: $6$ (1 dígito $\implies$ um 9). Antiperíodo: $41$ (2 dígitos $\implies$ dois zeros).
    $$\text{Geratriz} = \frac{416 - 41}{900} = \frac{375}{900} = \frac{5}{12}$$
  - Demonstração intuitiva de $0,999\dots = 1$:
    1. Sabemos que $\frac{1}{3} = 0,333\dots$
    2. Multiplique ambos os membros por $3$:
       $$3 \times \frac{1}{3} = 3 \times 0,333\dots \implies 1 = 0,999\dots$$
    A igualdade é exata e encerra qualquer dúvida ontológica sobre dízimas!
  - Referências: OBMEP Portal da Matemática (Dízimas Periódicas e Fração Geratriz); IMPA (*A Matemática do Ensino Fundamental*); OpenStax.
- **Forma**: Não usa KaTeX. Equações dispostas em texto plano.
- **Fixação**: 3 questões bem comentadas com gabaritos exatos.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a demonstração de $0,999\dots = 1$, o teste do denominador para classificação do decimal e padronização KaTeX).

### Potenciação e radiciação — `matematica/potenciacao-radiciacao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: BASE (nota 40)
- **Erros de conteúdo**: Pequena imprecisão conceitual na propriedade da raiz do quadrado: ao enunciar $\sqrt{x^2} = x$, restringe-se tacitamente a $x \ge 0$, mas deve-se advertir enfaticamente que para qualquer $x \in \mathbb{R}$, $\sqrt{x^2} = |x|$. Essa ausência induz ao erro comum em bancas de afirmar que $\sqrt{(-7)^2} = -7$.
- **Lacunas**:
  1. Transformação de radicais duplos: não ensina a fórmula de desdobramento de radicais duplos em radicais simples: $\sqrt{A \pm \sqrt{B}} = \sqrt{rac{A+C}{2}} \pm \sqrt{rac{A-C}{2}}$, onde $C = \sqrt{A^2 - B}$, assunto recorrente em provas militares (CFO, EsPCEx, AFA).
  2. Racionalização com radicais cúbicos no denominador ($rac{1}{\sqrt[3]{a} \pm \sqrt[3]{b}}$), utilizando as identidades de soma e diferença de cubos.
- **Didática**: A tabela das potências de 2 (de $2^0$ a $2^{10} = 1.024$) e dos quadrados perfeitos até $25^2 = 625$ é um dos maiores acertos pedagógicos da seção. A mnemônica do "sol e sombra" para expoentes fracionários ($a^{m/n} = \sqrt[n]{a^m}$, quem está ao sol vai para a sombra interna da raiz, e quem está na sombra externa vai para o expoente) é muito eficiente.
- **Como eu explicaria**:
  - Enfatizaria a distinção visual entre base protegida e base desprotegida:
    - $(-3)^2 = (-3) 	imes (-3) = +9$ (a base inteira, com seu sinal, está abraçada pelos parênteses).
    - $-3^2 = -(3^2) = -9$ (apenas o número 3 está sob o expoente; o sinal de menos é uma multiplicação externa por $-1$).
  - Para radicais duplos, explicaria o "Método da Soma e Produto sob a Raiz": expressar $\sqrt{A \pm 2\sqrt{B}}$ encontrando dois números $x$ e $y$ tais que $x + y = A$ e $x \cdot y = B$. Então, $\sqrt{A \pm 2\sqrt{B}} = \sqrt{x} \pm \sqrt{y}$. Exemplo: $\sqrt{5 + 2\sqrt{6}} \implies$ soma 5 e produto 6 são 3 e 2 $\implies \sqrt{3} + \sqrt{2}$. Isso resolve questões difíceis em 5 segundos sem fórmulas pesadas.
  - Referências: OpenStax *College Algebra* (Chapter 1: Radicals and Rational Exponents); OBMEP Portal da Matemática (Potenciação e Radiciação no Ensino Médio); Khan Academy.
- **Forma**: Não usa KaTeX. Usa notação informal como `√(³√729)` e `625^(1/2)`. Urgente converter para $\sqrt{\sqrt[3]{729}}$ e $625^{1/2}$.
- **Fixação**: 4 questões de alto nível técnico com gabaritos corretos e detalhados.
- **Sugestão de ação**: AJUSTES PONTUAIS (corrigir a definição de $\sqrt{x^2} = |x|$, incluir radicais duplos e migrar para KaTeX).

### Potências de dez e notação científica — `matematica/potencias-de-dez-notacao-cientifica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: BASE (nota 28)
- **Erros de conteúdo**: Nenhum na teoria.
- **Lacunas**:
  1. Operações de adição e subtração com notações científicas de potências diferentes: a seção ensina a multiplicar e dividir potências de 10, mas omite a regra obrigatória para somar e subtrair valores em notação científica, que exige ajustar os expoentes para a mesma potência de 10 antes de operar as mantissas (ex.: $3,4 	imes 10^5 + 5,2 	imes 10^4 = 3,4 	imes 10^5 + 0,52 	imes 10^5 = 3,92 	imes 10^5$).
- **Didática**: Clara e concisa. A delimitação da mantissa no intervalo $[1, 10)$ está rigorosamente posta.
- **Como eu explicaria**:
  - Utilizaria a analogia da "Balança de Conservação de Ordem":
    - Se a vírgula anda para a direita, a mantissa aumenta de valor $\implies$ o expoente da potência de 10 é penalizado e diminui no mesmo número de casas.
    - Se a vírgula anda para a esquerda, a mantissa encolhe de valor $\implies$ o expoente da potência de 10 ganha bônus e aumenta na mesma proporção.
    *O produto final permanece em perfeito equilíbrio!*
  - Exemplo prático de bombeiros: converter a capacidade de uma represa de $45.000.000	ext{ m}^3$ ou o diâmetro de uma partícula de fuligem de $0,0000025	ext{ m}$ para notação científica passo a passo.
  - Referências: OpenStax *University Physics* (Measurement and Scientific Notation); Khan Academy; OBMEP.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões, mas a questão `mentoria_matematica_003_4359f2` está com anomalia de preenchimento estrutural: não possui o dicionário `alternativas` preenchido (possui apenas o `comentario` e o gabarito C), violando o padrão das demais questões do acervo.
- **Sugestão de ação**: AJUSTES PONTUAIS (reestruturar a questão na fixação, incluir adição/subtração em notação científica e converter para KaTeX).

### Expressões numéricas e problemas aritméticos — `matematica/expressoes-numericas-problemas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 36)
- **Erros de conteúdo**: Nenhum. A hierarquia de operações (parênteses, colchetes e chaves; potenciação/radiciação; multiplicação/divisão; adição/subtração) está correta e alerta sobre a convenção esquerda-direita para operações de mesma prioridade.
- **Lacunas**:
  1. A barra de fração como sinal de agrupamento invisível: não alerta sobre a armadilha clássica do sinal negativo antes de uma fração com numerador composto, ex.: $-rac{a+b}{c} = rac{-a-b}{c}$. A barra horizontal funciona como parêntese protetor implícito.
- **Didática**: A modelagem contextualizada de problemas com custos fixos e variáveis e problemas com quantidades que se compensam estabelece uma ponte pedagógica exemplar entre a aritmética elementar e a futura álgebra de funções afins.
- **Como eu explicaria**:
  - Ensinaria o "Método das Ilhas Operatórias":
    - Identifique todos os sinais de $+$ e $-$ que estejam fora de qualquer parêntese. Eles funcionam como barreiras (semáforos) que dividem a expressão numérica em "ilhas independentes".
    - Resolva cada ilha separadamente (calculando suas potências, multiplicações e divisões internas).
    - No final, junte os valores finais de cada ilha em uma simples conta de adição e subtração. Isso impede que o candidato misture termos indevidos.
  - Referências: Khan Academy (Expressões Numéricas e PEMDAS); OBMEP Portal da Matemática (Expressões Aritméticas); OpenStax *Prealgebra*.
- **Forma**: Não usa KaTeX formal.
- **Fixação**: 4 questões com excelente detalhamento e gabaritos auditados.
- **Sugestão de ação**: AJUSTES PONTUAIS (inserir o alerta sobre barra de fração como parêntese implícito e migrar notação para KaTeX).

## Álgebra elementar: expressões, equações e inequações (algebra-elementar)

### Expressões algébricas, produtos notáveis e fatoração — `matematica/expressoes-algebricas-produtos-notaveis`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum erro conceitual. O quadrado da soma $(a+b)^2 = a^2 + 2ab + b^2$, quadrado da diferença $(a-b)^2 = a^2 - 2ab + b^2$, produto da soma pela diferença $(a+b)(a-b) = a^2 - b^2$, cubo da soma e da diferença e as técnicas de fatoração por fator comum, agrupamento, trinômio quadrado perfeito e trinômio do 2º grau estão corretos.
- **Lacunas**:
  1. Identidades de soma e diferença de cubos: faltam as fatorações clássicas $a^3 + b^3 = (a + b)(a^2 - ab + b^2)$ e $a^3 - b^3 = (a - b)(a^2 + ab + b^2)$, essenciais para simplificação de frações algébricas e cálculo de limites/racionalizações.
  2. Identidades auxiliares de produtos notáveis: ausência da expressão de $a^2 + b^2$ em função da soma $S = a+b$ e do produto $P = ab$ ($a^2 + b^2 = S^2 - 2P$) e de cubos ($a^3 + b^3 = S^3 - 3PS$), truque predileto das bancas para evitar que o candidato perca tempo resolvendo sistemas quadráticos.
  3. Fatoração de trinômios pelo artifício de Sophie Germain e identidade de Argand ($x^4 + x^2 + 1 = (x^2 + x + 1)(x^2 - x + 1)$).
- **Didática**: A visualização geométrica dos produtos notáveis (quadrado dividido em 4 retângulos de áreas $a^2$, $ab$, $ab$ e $b^2$) é mencionada, mas merece um diagrama ou representação explícita que fixe o porquê do termo do meio "$2ab$".
- **Como eu explicaria**:
  - Apresentaria o alerta da "Amputação Algébrica": jamais escrever $(a + b)^2 = a^2 + b^2$! Mostraria a prova concreta: $(3 + 4)^2 = 7^2 = 49$, enquanto $3^2 + 4^2 = 9 + 16 = 25 \ne 49$. O termo retangular $2ab = 2 \times 3 \times 4 = 24$ é a ponte que completa os 49.
  - Para fatoração por agrupamento com 4 termos ($ax + bx + ay + by$), ensinaria o "Mnemônico dos Pares Amigos": divide ao meio em dois blocos, puxa o fator comum de cada bloco ($x(a+b) + y(a+b)$) e depois puxa o parêntese comum $((a+b)(x+y))$.
  - Referências: OBMEP Portal da Matemática (Produtos Notáveis e Fatoração Algébrica); OpenStax *College Algebra* (Factoring Polynomials); Khan Academy.
- **Forma**: Não usa KaTeX ($). Notação toda em unicode (`x² − 25 = (x − 5)(x + 5)`). Converter para notação KaTeX formal.
- **Fixação**: 4 questões com excelente embasamento e gabaritos auditados.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar as fórmulas de soma/diferença de cubos, as relações de $S^2-2P$ e padronizar KaTeX).

### Equações do 1º grau e sistemas lineares — `matematica/equacao-1-grau-sistemas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. As propriedades das igualdades, a resolução da equação do 1º grau $ax + b = 0$ ($x = -b/a$, com $a \ne 0$) e os métodos da substituição e da adição para sistemas $2 \times 2$ estão impecáveis.
- **Lacunas**:
  1. Classificação e discussão de sistemas lineares $2 \times 2$ por determinantes: a seção aborda superficialmente a existência de solução única, mas omite a sistematização formal via determinantes da matriz dos coeficientes ($D, D_x, D_y$):
     - Sistema Possível e Determinado (SPD): $D \ne 0$ (retas concorrentes em um único ponto);
     - Sistema Possível e Indeterminado (SPI): $D = D_x = D_y = 0$ (retas coincidentes, infinitas soluções proporcionais);
     - Sistema Impossível (SI): $D = 0$ e ($D_x \ne 0$ ou $D_y \ne 0$) (retas paralelas distintas, nenhuma solução).
  2. Discussão de sistemas em função de parâmetros literais (determinar o valor de $k$ para o qual o sistema não tem solução), tema queridinho das bancas AOCP e Cebraspe.
- **Didática**: A modelagem de situações reais (problemas de torneiras, idades, frota de motos e carros) é muito bem contextualizada e conduz o candidato sem tropeços da linguagem verbal para a linguagem matemática.
- **Como eu explicaria**:
  - Para sistemas com frações, ensinaria o "Gás Paralisante do MMC": multiplique a equação inteira (ambos os lados) pelo MMC dos denominadores logo na primeira linha. As frações desaparecem instantaneamente, transformando um sistema assustador em números inteiros amigáveis.
  - Para a discussão gráfica de sistemas, usaria a metáfora das "Duas Viaturas em Rota":
    - Retas se cruzam em uma esquina $\implies$ 1 ponto de encontro (SPD).
    - Viaturas em rodovias paralelas que nunca se tocam $\implies$ 0 encontro (SI).
    - Mesma viatura em cima do mesmo trajeto $\implies$ todos os pontos em comum (SPI).
  - Referências: OpenStax *Elementary Algebra* (Systems of Linear Equations); IMPA (Álgebra Linear e Geometria Elementar); OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX. Fórmulas em unicode.
- **Fixação**: 5 questões de concursos públicos com justificativas detalhadas para cada alternativa.
- **Sugestão de ação**: AJUSTES PONTUAIS (incluir a classificação formal de sistemas por determinantes com retas concorrentes/paralelas/coincidentes e migrar para KaTeX).

### Equação do 2º grau: conceito, resolução, discriminante e relações de Girard — `matematica/equacao-2-grau`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. A dedução do método de completar quadrados, a fórmula de Bhaskara, o estudo do discriminante ($\Delta > 0$, $\Delta = 0$, $\Delta < 0$) e as relações de Girard para equações quadráticas ($S = -b/a$, $P = c/a$) e para a composição $x^2 - Sx + P = 0$ estão exemplares.
- **Lacunas**:
  1. Equações irracionais e a armadilha das "raízes estranhas": a seção cita equações irracionais, mas falta um destaque de advertência rigorosa sobre a verificação obrigatória de raízes no enunciado original após elevar ambos os membros ao quadrado (pois elevar ao quadrado pode introduzir raízes espúrias onde o radicando se torna negativo ou uma igualdade falsa como $2 = -2$).
  2. Equações biquadradas com soluções complexas e análise de quantas raízes reais existem em função dos sinais de $y_1$ e $y_2$ ($y = x^2$).
- **Didática**: Excelente. A valorização da resolução por Soma e Produto antes da fórmula de Bhaskara poupa minutos preciosos na prova: quando $a = 1$, procurar dois números cuja soma seja $-b$ e o produto seja $c$ é a habilidade que separa os candidatos rápidos dos lentos.
- **Como eu explicaria**:
  - Regra prática de Soma e Produto em 2 passos:
    1. Olhe para o produto $P = c$: se $P > 0$, as duas raízes têm o mesmo sinal (ambas positivas ou ambas negativas); se $P < 0$, têm sinais opostos (uma positiva e uma negativa).
    2. Olhe para a soma $S = -b$: ajuste os sinais para bater com a soma.
    Exemplo: $x^2 - 7x + 12 = 0 \implies P = +12$ (mesmo sinal). Fatores de 12: 1 e 12, 2 e 6, 3 e 4. A soma é $+7 \implies$ raízes $3$ e $4$. Resolvido mentalmente em 3 segundos!
  - Para equações irracionais (ex.: $\sqrt{x+4} = x - 2$), criar o selo `[!cuidado]`: *"A elevação ao quadrado é um pacto arriscado: ela elimina a raiz, mas pode convidar impostores! Sempre teste suas soluções na equação de partida antes de marcar o gabarito."*
  - Referências: OBMEP Portal da Matemática (Equações do Segundo Grau e Relações de Girard); IMPA (*A Matemática do Ensino Médio*, Vol. 1); Khan Academy.
- **Forma**: Não usa KaTeX formal.
- **Fixação**: 5 questões de bancas oficiais detalhadas alternativa a alternativa.
- **Sugestão de ação**: MANTER (com pequeno acréscimo do alerta sobre verificação obrigatória de raízes estranhas em equações irracionais e migração para KaTeX).

### Inequações do 1º e 2º graus, produto, quociente e modulares — `matematica/inequacoes`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum erro conceitual. O estudo dos sinais da parábola, o quadro de sinais (tabela de varal) para produto e quociente, a regra de inversão da desigualdade ao multiplicar/dividir por número negativo e as inequações modulares ($|x| < k \iff -k < x < k$; $|x| > k \iff x < -k \text{ ou } x > k$) estão exatos.
- **Lacunas**:
  1. Inequação-quociente e a tentação fatal de "multiplicar cruzado": a seção ensina a passar tudo para o primeiro membro e tirar MMC, mas falta um aviso enfático com chamada em destaque proibindo a multiplicação cruzada em inequações com incógnita no denominador, alertando que o sinal do denominador é desconhecido ($x$ pode ser negativo, o que inverteria a desigualdade sem o candidato perceber).
  2. Condição de existência estrita no denominador ($D(x) \ne 0$): reforçar que as raízes do denominador NUNCA podem ter bolinha cheia (intervalo fechado) no conjunto solução, mesmo quando a inequação trouxer $\ge$ ou $\le$.
- **Didática**: A tabela de varal (quadro de sinais) para inequações produto e quociente é muito visual e facilita o acompanhamento da regra dos sinais verticalmente em cada intervalo.
- **Como eu explicaria**:
  - Ensinaria o "Protocolo Anti-Cruzamento":
    $$\frac{P(x)}{Q(x)} \ge k \implies \textbf{NUNCA FAÇA } P(x) \ge k \cdot Q(x)!$$
    *Motivo: você não sabe se $Q(x)$ é positivo (mantém o sinal) ou negativo (inverte o sinal). A única rota segura e infalível é: passe o $k$ subtraindo para a esquerda, faça o MMC, deixe uma única fração $\frac{N(x)}{D(x)} \ge 0$ e monte o Varal de Sinais.*
  - Para inequações modulares, a metáfora da "Distância à Origem":
    - $|x| < 5$: a distância de $x$ até o zero é menor que 5 metros $\implies x$ está preso entre $-5$ e $+5$ (intervalo compacto interno).
    - $|x| > 5$: a distância de $x$ até o zero é maior que 5 metros $\implies x$ fugiu para longe: ou está à esquerda de $-5$ ($x < -5$) ou à direita de $+5$ ($x > 5$) (intervalos externos infinitos).
  - Referências: OpenStax *College Algebra* (Inequalities and Absolute Value); IMPA (*A Matemática do Ensino Médio*); OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX ($). Notação toda com `<=`, `>=`, `−`, etc.
- **Fixação**: 5 questões. Atenção crítica: a questão `tec_503460` está com o dicionário de alternativas ausente (`SEM_ALTS` no verificador), contendo apenas comentário corrido, em desacordo com as diretrizes do acervo.
- **Sugestão de ação**: AJUSTES PONTUAIS (corrigir a estrutura da questão na fixação, inserir o alerta contra multiplicação cruzada em inequações quociente e converter para KaTeX).

## Razão, proporção e porcentagem (proporcionalidade)

### Razão e proporção: grandezas direta e inversamente proporcionais — `matematica/razao-proporcao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. As propriedades fundamentais das proporções ($a/b = c/d \iff ad = bc$, soma dos antecedentes sobre soma dos consequentes igual à razão original) e a conceituação de grandezas diretamente proporcionais (quociente constante: $y/x = k$) e inversamente proporcionais (produto constante: $y \cdot x = k$) estão impecáveis.
- **Lacunas**:
  1. Gráficos cartesianos comparativos de proporcionalidade: embora cite que a relação direta é linear e a inversa é hiperbólica, falta a visualização gráfica explícita comparando a reta que passa pela origem ($y = kx$) com o ramo de hipérbole equilátera ($y = k/x$).
- **Didática**: Excelente. A analogia do quociente vs produto constante ancora o teste prático que o candidato deve aplicar para identificar se duas grandezas são diretas ou inversas.
- **Como eu explicaria**:
  - Fixaria o "Teste Prático dos Dedos":
    - Aumentou a primeira grandeza: *a segunda também sobe na mesma proporção?* (As duas setas apontam para cima $\implies$ DIRETA $\implies$ divisão constante: $\frac{A}{B} = k$).
    - Aumentou a primeira grandeza: *a segunda é forçada a cair na mesma proporção?* (Uma seta sobe e a outra desce $\implies$ INVERSA $\implies$ produto constante: $A \times B = k$).
  - Referências: OBMEP Portal da Matemática (Razões e Proporções); Khan Academy; OpenStax *Prealgebra*.
- **Forma**: Não usa KaTeX. Proporções dispostas em texto plano (`a/b = c/d`). Converter para $\frac{a}{b} = \frac{c}{d}$.
- **Fixação**: 3 questões bem estruturadas com gabaritos conferidos.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Divisão em partes proporcionais — `matematica/divisao-proporcional`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MÉDIA (nota 52)
- **Erros de conteúdo**: Nenhum. A divisão direta, a divisão inversa (convertida em direta aos inversos dos números) e o uso da constante de proporcionalidade $k$ estão corretos.
- **Lacunas**:
  1. Divisão composta (mista): falta exemplificar a divisão em partes simultaneamente proporcionais a uma grandeza e inversamente proporcionais a outra (ex.: partilha de uma gratificação proporcional ao tempo de serviço e inversamente proporcional ao número de faltas do servidor militar).
- **Didática**: Muito boa. O método da constante $k$ ($x = a k, y = b k, z = c k \implies (a+b+c)k = \text{Total}$) é o método mais limpo e seguro para evitar frações desnecessárias.
- **Como eu explicaria**:
  - Para a divisão mista (direta a $A$ e inversa a $B$), ensinaria a unificar em uma única coluna direta: a fração $A/B$. Multiplica-se pelo MMC dos denominadores de $B$ para encontrar coeficientes inteiros e aplica-se o método $k$ normalmente. Isso resolve a questão em 4 linhas sem equações quilométricas.
  - Referências: OBMEP Portal da Matemática (Divisão Proporcional); IMPA (*Matemática do Ensino Fundamental*).
- **Forma**: Não usa KaTeX.
- **Fixação**: 4 questões com justificativas completas.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar exemplo resolvido de divisão mista direta e inversa simultânea e migrar para KaTeX).

### Escalas e representação gráfica — `matematica/escalas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. A fórmula fundamental da escala linear $E = \frac{d}{D} = \frac{\text{medida no desenho}}{\text{medida real}}$ e a conversão de unidades (centímetros para metros e quilômetros) estão corretas.
- **Lacunas**:
  1. Escalas de área e escalas de volume: omite a regra fundamental de que a razão entre áreas em um mapa é o quadrado da escala linear ($E^2 = \frac{A_{\text{mapa}}}{A_{\text{real}}}$) e a razão entre volumes ou capacidades em maquetes/modelos é o cubo da escala linear ($E^3 = \frac{V_{\text{modelo}}}{V_{\text{real}}}$). Essa é a pegadinha clássica em provas militares (ex.: cálculo da área de uma mancha de incêndio em hectares a partir de uma foto aérea ou cálculo do volume de água em uma maquete de represa).
- **Didática**: A visualização de plantas baixas e mapas é clara, mas precisa focar no perigo das unidades mistas (nunca dividir centímetro por quilômetro sem igualar as potências de dez).
- **Como eu explicaria**:
  - Ensinaria o "Protocolo dos 5 Zeros": para passar de quilômetro para centímetro na escala, acrescente 5 zeros ($1\text{ km} = 1.000\text{ m} = 100.000\text{ cm}$). Uma escala de $1 : 50.000$ significa que $1\text{ cm}$ no papel equivale a $50.000\text{ cm} = 500\text{ m} = 0,5\text{ km}$ no terreno.
  - Para escalas de área e volume, destacar o quadro `[!pegadinha]`: *"Comprimento é $E^1$. Área é bidimensional: use $E^2$! Volume é tridimensional: use $E^3$! Se a escala da maquete de um caminhão-pipa é $1:10$ e a maquete leva 5 litros, o caminhão real não leva 50 litros, leva $5 \times 10^3 = 5.000$ litros!"*
  - Referências: IBGE (Noções Básicas de Cartografia e Escalas); OpenStax; OBMEP.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar o tratamento de escalas para áreas $E^2$ e volumes $E^3$ e migrar para KaTeX).

### Velocidade média, consumo e vazão — `matematica/velocidade-media-vazao`
- Nota: 3 · Prioridade: ALTA · Importância no edital: ALTA (nota 86)
- **Erros de conteúdo**: Nenhum erro conceitual. As definições de velocidade escalar média ($v_m = \Delta s / \Delta t$) e vazão ($Q = V / \Delta t$) estão corretas.
- **Lacunas**:
  1. Velocidade média em trechos sucessivos: não deduz a clássica velocidade média harmônica para duas metades iguais de distância ($v_m = \frac{2 v_1 v_2}{v_1 + v_2}$) e a média aritmética para tempos iguais ($v_m = \frac{v_1 + v_2}{2}$), distinção indispensável em provas.
  2. Bateria de fixação deficiente: contém apenas 2 questões de fixação para uma seção extensa de 1.949 palavras (o validador estipula no mínimo 3 questões na razão de 1 por 800 palavras).
- **Didática**: Apenas 1 exemplo resolvido no corpo de um texto longo de quase 2.000 palavras. O tema exige muito mais exemplos resolvidos práticos passo a passo de abastecimento, consumo de viaturas em km/L e vazão de esguichos de combate a incêndio em litros por minuto e metros cúbicos por hora.
- **Como eu explicaria**:
  - Demonstraria por que a velocidade média em distâncias iguais NUNCA é a média aritmética simples: *"Se você vai a 40 km/h e volta a 60 km/h pelo mesmo caminho, sua velocidade média não é 50 km/h! Como você andou mais devagar na ida, passou mais tempo a 40 km/h do que a 60 km/h. O tempo maior 'puxa' a média para baixo: $v_m = \frac{2 \times 40 \times 60}{40 + 60} = \frac{4800}{100} = 48\text{ km/h}$"*.
  - Para vazão de viatura auto-bomba (combate a incêndio): se uma bomba lança $12\text{ m}^3/\text{h}$, quantos litros por segundo ela cospe? Mostraria o método do Fator de Conversão em cadeia:
    $$12 \frac{\text{m}^3}{\text{h}} = 12 \times \frac{1.000\text{ L}}{3.600\text{ s}} = \frac{12.000}{3.600} = \frac{10}{3} \approx 3,33\text{ L/s}$$
  - Referências: Halliday & Resnick Vol. 1 (Velocidade Média); OpenStax *University Physics*; Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: Insuficiente (apenas 2 questões). Deve ser expandida para no mínimo 4 questões representativas de bancas militares.
- **Sugestão de ação**: REESCREVER PARTE (expandir urgentemente a bateria de fixação de 2 para 4 a 5 questões, incluir mais exemplos resolvidos práticos e a dedução da média harmônica de velocidade).

### Regra de três simples e composta — `matematica/regra-de-tres`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. A análise de grandezas diretas e inversas e a montagem das proporções estão corretas.
- **Lacunas**:
  1. Método do Processo e Produto (Método dos Operários / Causas e Efeitos): a seção utiliza exclusivamente o método tradicional das setinhas, mas omite o método prático das causas e efeitos, que é a técnica mais poderosa e à prova de falhas para resolver qualquer regra de três composta com 4, 5 ou 6 grandezas sem desenhar setas.
- **Didática**: Boa condução na regra de três simples. Porém, na regra de três composta, muitos candidatos se confundem na direção das setas quando há mais de 3 colunas.
- **Como eu explicaria**:
  - Ensinaria o "Método das Causas e Efeitos (Processo vs Produto)":
    - **Causas (Processo)**: tudo que trabalha para realizar o serviço (operários/bombeiros, máquinas, horas por dia, dias, eficiência, rendimento).
    - **Efeito (Produto)**: o resultado final tangível gerado pelo esforço (metros de muro construídos, hectares apagados, peças fabricadas, dificuldade do terreno).
    - Regra infalível do Xis:
      $$\text{Causas}_1 \times \text{Efeito}_2 = \text{Causas}_2 \times \text{Efeito}_1$$
      Tudo o que é causa multiplica em linha reta; ao chegar na coluna do efeito, as retas se cruzam em "X". Uma única equação linear resolve qualquer problema de 6 grandezas em menos de 1 minuto, sem risco de errar setas!
  - Referências: OBMEP Portal da Matemática (Regra de Três Simples e Composta); Khan Academy; IMPA.
- **Forma**: Não usa KaTeX.
- **Fixação**: 4 questões com justificativas minuciosas.
- **Sugestão de ação**: MANTER (com inserção do Método do Processo e Produto como via alternativa rápida de resolução).

### Porcentagem e cálculo percentual — `matematica/porcentagem`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. As três representações (fracionária, decimal e percentual) e o cálculo de porcentagem de quantidades estão exatos.
- **Lacunas**:
  1. Operações entre porcentagens: alertar sobre operações que confundem candidatos, como $\sqrt{64\%} = \sqrt{64/100} = 8/10 = 80\%$ (e não $8\%$) e $(10\%)^2 = (1/10)^2 = 1/100 = 1\%$, pegadinhas clássicas de assertivas do Cebraspe.
- **Didática**: Muito fluida. O uso de fatores decimais multiplicativos ($10\% = 0,10$; $1\% = 0,01$) facilita a conexão com o cálculo mental e a matemática financeira.
- **Como eu explicaria**:
  - Ensinaria a "Decomposição Mental 10% / 1%":
    - Para achar $10\%$, ande 1 casa com a vírgula para a esquerda.
    - Para achar $1\%$, ande 2 casas com a vírgula para a esquerda.
    - Qualquer porcentagem complexa de cabeça se monta somando blocos:
      $35\%$ de $840 = 3 \times (10\%) + \frac{1}{2} \times (10\%) = 3 \times 84 + 42 = 252 + 42 = 294$.
  - Referências: Khan Academy (Porcentagem e Aplicações); OBMEP Portal da Matemática; OpenStax.
- **Forma**: Não usa KaTeX formal.
- **Fixação**: 3 questões bem comentadas.
- **Sugestão de ação**: MANTER (com adição das pegadinhas de raiz e potência de porcentagens).

### Aumentos e descontos sucessivos — `matematica/aumentos-descontos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. O fator de multiplicação de aumento ($1 + i$) e de desconto ($1 - i$), e a demonstração de que aumentos sucessivos não se somam aritmeticamente ($F_{\text{acumulado}} = F_1 \times F_2 \dots$) estão impecáveis.
- **Lacunas**:
  1. Fórmula C + C + (C x C)/100 para dois aumentos: falta apresentar a clássica fórmula de atalho para a taxa acumulada de dois aumentos ou descontos sucessivos ($i_{\text{acum}} = i_1 + i_2 + \frac{i_1 \cdot i_2}{100}$), muito usada para marcar gabaritos imediatos em vestibulares e concursos.
- **Didática**: O combate à falácia de que "aumento de 20% seguido de desconto de 20% volta ao preço original" é muito contundente e bem ilustrado.
- **Como eu explicaria**:
  - Apresentaria a "Técnica da Moeda de R$ 100": sempre que a questão der apenas percentuais sem citar nenhum valor em dinheiro, atribua à mercadoria o valor base de R$ 100,00!
    - R$ 100 com aumento de 20% $\to$ vira R$ 120.
    - R$ 120 com desconto de 20% (desconto de R$ 24) $\to$ vira R$ 96.
    - Conclusão imediata: no final, houve prejuízo real de 4% ($100 - 96 = 4$). Nenhuma fórmula é necessária e o candidato não erra.
  - Referências: OBMEP Portal da Matemática (Aumentos e Descontos Sucessivos); OpenStax; Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 4 questões com excelente detalhamento e gabaritos corretos.
- **Sugestão de ação**: MANTER (com inserção da fórmula de dois aumentos e da técnica da moeda de R$ 100).

### Variação percentual e porcentagem de porcentagem — `matematica/variacao-percentual`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. A fórmula da variação percentual relativa $\Delta\% = \frac{V_f - V_i}{V_i} \times 100$ e a distinção crucial entre "pontos percentuais" (diferença aritmética simples entre duas taxas) e "variação percentual relativa" (crescimento proporcional sobre a taxa base) estão perfeitas.
- **Lacunas**:
  1. Problemas de recuperação de perda: calcular qual o percentual de aumento necessário para recuperar uma perda de $x\%$ (ex.: se uma ação caiu 50%, ela não precisa subir 50% para voltar ao original, precisa subir 100%; se caiu 20%, precisa subir 25%, pela fórmula $i_{\text{rec}} = \frac{p}{1 - p}$).
- **Didática**: A distinção entre pontos percentuais e variação relativa é de nível sênior, desarmando uma das maiores armadilhas de bancas examinadoras e do jornalismo econômico.
- **Como eu explicaria**:
  - Para recuperação de perda, utilizaria o "Mnemônico da Escada de Volta":
    - Se perdeu $20\%$ ($1/5$), a base encolheu para $4/5$. Para subir de volta a 1 unidade, você precisa de $1/4$ da nova base $\implies +25\%$.
    - Se perdeu $25\%$ ($1/4$), precisa ganhar $1/3 \implies +33,33\%$.
    - Se perdeu $50\%$ ($1/2$), precisa ganhar $1/1 \implies +100\%$.
  - Referências: OBMEP Portal da Matemática; OpenStax; Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 4 questões com comentários aprofundados.
- **Sugestão de ação**: MANTER (com acréscimo da tabela de recuperação de perdas e migração para KaTeX).

## Matemática financeira (matematica-financeira)

### Conceitos fundamentais e regimes de capitalização — `matematica/juros-conceitos-regimes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. Conceitos de capital ($C$), juros ($J$), taxa ($i$), prazo ($n$ ou $t$), montante ($M = C + J$) e a comparação conceitual entre regime simples (crescimento linear por P.A.) e regime composto (crescimento exponencial por P.G.) estão corretos.
- **Lacunas**:
  1. Comparação gráfica e o ponto de inflexão $t = 1$: falta ilustrar claramente a comparação dos montantes no gráfico cartesiano, destacando que para prazos inferiores a 1 período ($0 < t < 1$) o montante a juros simples é MAIOR que a juros compostos ($M_s > M_c$), em $t = 1$ eles se igualam ($M_s = M_c$), e para $t > 1$ o composto dispara ($M_c > M_s$). Esse é um dos temas teóricos favoritos de bancas como Cesgranrio e AOCP.
- **Didática**: Excelente introdução. Os exemplos ilustrativos com evolução mês a mês mostram com clareza o efeito "juros sobre juros".
- **Como eu explicaria**:
  - Apresentaria o "Quadro dos Três Momentos da Capitalização":
    - $0 < t < 1$: Regime Simples ganha (a reta fica acima da curva exponencial).
    - $t = 1$: Empate técnico ($M_{\text{simples}} = M_{\text{composto}}$).
    - $t > 1$: Regime Composto explode exponencialmente (a curva ultrapassa a reta e abre distância infinita).
  - Referências: Samanez (Matemática Financeira); Assaf Neto (Matemática Financeira e suas Aplicações); OpenStax.
- **Forma**: Não usa KaTeX. Migrar para equações formatadas.
- **Fixação**: 6 questões de concursos públicos com resolução passo a passo.
- **Sugestão de ação**: MANTER (com inserção do gráfico comparativo dos regimes e do comportamento para $0 < t < 1$).

### Juros simples e montante linear — `matematica/juros-simples`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. As fórmulas $J = C \cdot i \cdot t$ e $M = C(1 + i \cdot t)$, a obrigatoriedade de compatibilizar a unidade de tempo da taxa com o prazo e a contagem de tempo (ano comercial de 360 dias vs ano civil de 365 dias) estão corretas.
- **Lacunas**:
  1. Desconto Simples Comercial (por fora) vs Racional (por dentro): a seção foca quase exclusivamente no cálculo de juros e montante, mas omite a teoria formal de desconto bancário simples:
     - Desconto Comercial/Bancário: calculado sobre o valor nominal futuro ($D_c = N \cdot i \cdot t$, $V_a = N(1 - i \cdot t)$);
     - Desconto Racional/Verdadeiro: calculado sobre o valor atual presente ($D_r = \frac{N \cdot i \cdot t}{1 + i \cdot t}$, $V_a = \frac{N}{1 + i \cdot t}$);
     - Relação fundamental: $D_c > D_r$ e $\frac{1}{D_r} - \frac{1}{D_c} = \frac{1}{N}$.
     Este tópico é cobrado nominalmente no edital de diversos concursos da área militar e administrativa.
- **Didática**: A seção é muito rica e detalhada, porém excessivamente longa (4.255 palavras). Sugere-se criar um subtítulo dedicado exclusivamente ao Desconto Comercial e Racional para organizar melhor a leitura.
- **Como eu explicaria**:
  - Para a compatibilização de taxa e tempo, criaria a regra do "Cachorrinho e Dono": a taxa $i$ e o prazo $t$ devem estar SEMPRE passeando na mesma coleira de unidade. Se a taxa é mensal, o tempo TEM que estar em meses! Nunca multiplique taxa ao ano por tempo em meses sem antes converter (dividindo por 12).
  - Para os descontos simples, a metáfora da base de cálculo:
    - *Desconto Comercial (Por Fora)*: o banco é esperto, calcula o desconto sobre o valor total do cheque futuro ($N$).
    - *Desconto Racional (Por Dentro)*: o cálculo é justo, o desconto é o juro que o dinheiro real de hoje ($V_a$) renderia até a data do vencimento.
  - Referências: Assaf Neto; Samanez; Portal da Matemática OBMEP.
- **Forma**: Não usa KaTeX formal.
- **Fixação**: 6 questões comentadas com alto rigor.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar tópico estruturado de Desconto Simples Comercial vs Racional e padronizar KaTeX).

### Juros compostos e montante exponencial — `matematica/juros-compostos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. A fórmula do montante composto $M = C(1 + i)^t$, o isolamento do capital presente $C = M / (1+i)^t$ e a determinação de juros $J = M - C = C[(1+i)^t - 1]$ estão impecáveis.
- **Lacunas**:
  1. Cálculo de tempo com logaritmos: faltam exemplos explícitos de cálculo do prazo $t$ quando a incógnita está no expoente (ex.: em quanto tempo um capital dobra a uma taxa de $10\%$ ao ano?), exigindo a aplicação de logaritmos: $t = \frac{\log(M/C)}{\log(1+i)}$, situação padrão em questões de nível médio/superior.
  2. A "Regra dos 72": atalho prático amplamente difundido para estimar o tempo de duplicação do capital ($t \approx 72 / i_{\%}$).
- **Didática**: Muito didática. Os passos de fatoração e aplicação de potências estão claros. A resolução guiada com tabela de potenciação dada na prova simula exatamente a realidade do candidato.
- **Como eu explicaria**:
  - Ensinaria o "Mnemônico da Fatura do Cartão (Bola de Neve)": nos juros compostos, cada juro gerado no mês ganha vida própria e passa a gerar novos filhotes de juros no mês seguinte. É a PG financeira.
  - Para encontrar o prazo em questões sem tabela de potências, estruturar o passo a passo com logaritmos decimais em 3 linhas diretas: isola $(1+i)^t$, aplica $\log$ em ambos os membros, tomba o expoente $t$ pela regra do peteleco e divide os logaritmos dados no enunciado.
  - Referências: OpenStax *College Algebra*; Assaf Neto; Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 5 questões de concursos públicos com gabaritos conferidos e detalhamento de cálculo.
- **Sugestão de ação**: MANTER (com inserção do exemplo de determinação de prazo via logaritmos e da Regra dos 72).

### Taxas nominal, efetiva, equivalente e proporcional — `matematica/taxas-nominal-efetiva-equivalente`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. A distinção entre taxa nominal (aquela cuja unidade de tempo não coincide com a de capitalização, exigindo proporcionalidade simples no período de capitalização) e taxa efetiva (aquela em que unidade e capitalização coincidem) está precisa. As fórmulas de taxas equivalentes em juros compostos ($(1 + i_{\text{ano}}) = (1 + i_{\text{mês}})^{12}$) estão perfeitas.
- **Lacunas**:
  1. Taxa Real vs Taxa Aparente (Equação de Fisher): falta incluir a fórmula de Fisher para correção monetária e inflação: $(1 + i_{\text{aparente}}) = (1 + i_{\text{real}})(1 + i_{\text{inflação}})$, muito cobrada para verificar o ganho real de investimentos.
- **Didática**: A tabela comparativa entre taxa proporcional (regime simples) e taxa equivalente (regime composto) é primorosa e desfaz de vez a confusão de achar que $1\%$ ao mês é equivalente a $12\%$ ao ano em juros compostos ($(1,01)^{12} \approx 1,1268 \implies 12,68\%$).
- **Como eu explicaria**:
  - Criaria o alerta `[!pegadinha]`: *"Viu a expressão '24% ao ano com capitalização mensal'? ISSO É UMA TAXA NOMINAL (MENTIROSA)! O ano finge que é a taxa, mas a capitalização é mensal. Primeiro passo obrigatório: ache a taxa mensal real dividindo por 12 ($24\% / 12 = 2\%\text{ ao mês}$). A taxa efetiva anual verdadeira será $(1,02)^{12} - 1 \approx 26,82\%$."*
  - Para a Equação de Fisher, a regra prática: para taxas pequenas, a taxa real é aproximadamente a aparente menos a inflação ($i_{\text{real}} \approx i_{\text{aparente}} - i_{\text{inflação}}$); para cálculo exato na prova, use sempre o produto dos fatores $(1 + i_a) = (1 + i_r)(1 + I)$.
  - Referências: Assaf Neto; Samanez; Portal da Matemática OBMEP.
- **Forma**: Não usa KaTeX.
- **Fixação**: 5 questões de concursos comentadas minuciosamente.
- **Sugestão de ação**: MANTER (com adição da Equação de Fisher e migração para KaTeX).

### Convenções linear e exponencial — `matematica/convencoes-exponencial-linear`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 64)
- **Erros de conteúdo**: Nenhum. O cálculo de montantes para períodos não inteiros de capitalização sob a convenção linear (mista: juros compostos para a parte inteira e juros simples para a fração residual) e sob a convenção exponencial (juros compostos diretos com expoente fracionário) está rigoroso.
- **Lacunas**:
  1. Comparação de valores: destacar explicitamente que a convenção linear sempre resulta em montante ligeiramente superior à convenção exponencial para períodos fracionários ($M_{\text{linear}} > M_{\text{exponencial}}$ para $0 < f < 1$), motivo pelo qual o mercado financeiro e os bancos tradicionalmente preferem a convenção linear na cobrança de empréstimos.
- **Didática**: Excelente. Os 5 exemplos resolvidos dissecam as duas convenções com contas numéricas abertas, permitindo ao aluno comparar os centavos de diferença.
- **Como eu explicaria**:
  - Explicaria a convenção linear como a "Estratégia do Sanduíche Financeiro":
    - Camada 1: Calcule os juros compostos normais até o último período inteiro fechado ($M_k = C(1+i)^k$).
    - Camada 2: Pegue esse montante intermediário e aplique juros simples apenas sobre ele durante a fração de dias restante ($M_{\text{final}} = M_k (1 + i \cdot \frac{d}{30})$).
  - Referências: Samanez; Assaf Neto; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 5 questões comentadas.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

---

## Grandezas e unidades de medida (medidas)

### Sistema Internacional e conversão de unidades — `matematica/unidades-de-medida`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. Os prefixos do SI (quilo, hecto, deca, deci, centi, mili, micro, nano), as regras de conversão linear (fator 10), de superfície/área (fator $10^2 = 100$), de volume (fator $10^3 = 1.000$) e as equivalências fundamentais de capacidade ($1\text{ m}^3 = 1.000\text{ L}$, $1\text{ dm}^3 = 1\text{ L}$, $1\text{ cm}^3 = 1\text{ mL}$) e massa ($1\text{ tonelada} = 1.000\text{ kg}$) estão corretas.
- **Lacunas**:
  1. Unidades agrárias: detalhar a conversão de unidades agrárias frequentemente cobradas em provas de perícia e bombeiros: hectare ($1\text{ ha} = 10.000\text{ m}^2 = 1\text{ hm}^2$), are ($1\text{ a} = 100\text{ m}^2$) e alqueire (destacando que alqueire varia por região: paulista de $24.200\text{ m}^2$, mineiro de $48.400\text{ m}^2$).
  2. Densidade volumétrica da água: a relação direta $1\text{ L de água pura} \approx 1\text{ kg}$, logo $1\text{ m}^3 \text{ de água} \approx 1.000\text{ kg} = 1\text{ tonelada}$, crucial para dimensionamento de viaturas de bombeiro.
- **Didática**: A tabela de conversão por deslocamento de casas decimais é muito clara e prática.
- **Como eu explicaria**:
  - Ensinaria o "Mnemônico da Escada Métrica":
    - Na escada linear (comprimento): cada degrau que desce multiplica por 10; cada degrau que sobe divide por 10.
    - Na escada de área: cada degrau vale $10^2 = 100$ (duas casas por degrau).
    - Na escada de volume: cada degrau vale $10^3 = 1.000$ (três casas por degrau).
  - Para fixar a tríplice equivalência de bombeiros:
    $$1\text{ m}^3 = 1.000\text{ dm}^3 = 1.000\text{ L} = 1\text{ tonelada de água}$$
    $$1\text{ dm}^3 = 1\text{ L} = 1\text{ kg de água}$$
    $$1\text{ cm}^3 = 1\text{ mL} = 1\text{ grama de água}$$
  - Referências: INMETRO (Quadro Geral de Unidades de Medida); OpenStax *Physics*; Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 6 questões de concursos públicos com resolução passo a passo.
- **Sugestão de ação**: MANTER (com adição das medidas agrárias e equivalência de massa d'água).

### Medidas de tempo e sistema sexagesimal — `matematica/medidas-de-tempo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 55)
- **Erros de conteúdo**: Nenhum. As relações $1\text{ h} = 60\text{ min} = 3.600\text{ s}$, $1\text{ dia} = 24\text{ h}$, adição e subtração com transporte sexagesimal (base 60) e a conversão de decimais de hora para minutos/segundos estão perfeitas.
- **Lacunas**:
  1. A armadilha do decimal de hora: reforçar o aviso enfático de que $2,5\text{ horas}$ NÃO É $2\text{ horas e } 50\text{ minutos}$, e sim $2\text{ horas e } 30\text{ minutos}$ ($2\text{ h} + 0,5 \times 60\text{ min}$), e que $3,2\text{ horas} = 3\text{ h e } 12\text{ min}$ (e não 20 minutos!). Essa é a armadilha número um em provas de concursos policiais e militares.
- **Didática**: O algoritmo de soma e subtração armada no sistema sexagesimal com empréstimo de 60 unidades é muito bem exemplificado.
- **Como eu explicaria**:
  - Fixaria o quadro `[!pegadinha]`: *"Hora não é dinheiro! O relógio conta em base 60, não em base 100. Sobrou $0,4\text{ hora}$? Multiplique por 60 para achar os minutos: $0,4 \times 60 = 24\text{ minutos}$, e nunca 40 minutos!"*
  - Referências: Khan Academy (Unidades de Tempo e Sistema Sexagesimal); OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões bem estruturadas.
- **Sugestão de ação**: MANTER (com reforço no alerta sobre conversão de frações decimais de hora).

## Funções (funcoes)

### Conceito de função, domínio, contradomínio e imagem — `matematica/funcoes-conceitos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. A definição formal de função como relação unívoca de $A$ em $B$ (onde todo elemento do domínio possui um único correspondente no contradomínio) e as restrições clássicas de domínio no corpo dos números reais (denominador não nulo e radicando de índice par não negativo) estão precisas.
- **Lacunas**:
  1. Condições de existência simultâneas combinadas: faltam exemplos práticos guiados de determinação de domínio envolvendo frações com radicais no denominador ($f(x) = \frac{\sqrt{x-2}}{\sqrt{5-x}}$) e funções que combinam raízes pares com logaritmos ($f(x) = \sqrt{\log_2(x-3)}$).
  2. Bateria de fixação deficiente em volume: a seção possui 4.005 palavras mas conta com apenas 4 questões de fixação (o parâmetro do validador estipula no mínimo 5 a 6 questões para seções deste porte).
- **Didática**: A metáfora da "Máquina de Transformação" (onde a matéria-prima é o valor de entrada $x$, a engrenagem interna é a lei matemática $f(x)$ e o produto final ejetado é $y$) é uma das melhores abordagens pedagógicas do acervo. O Teste da Reta Vertical no plano cartesiano é muito bem explicado.
- **Como eu explicaria**:
  - Para as restrições de domínio em $\mathbb{R}$, ensinaria o "Mnemônico dos Dois Mandamentos dos Reais":
    1. *Não dividirás por zero:* qualquer expressão no denominador deve ser estritamente diferente de zero ($D(x) \ne 0$).
    2. *Não tirarás raiz quadrada de número negativo:* qualquer expressão dentro de raiz de índice par deve ser maior ou igual a zero ($R(x) \ge 0$). Se a raiz estiver no denominador, una os dois mandamentos: $R(x) > 0$.
  - Referências: Stewart (*Cálculo*, Vol. 1 - Funções e Modelos); OpenStax *Precalculus* (Functions); IMPA (*A Matemática do Ensino Médio*, Vol. 1); Khan Academy.
- **Forma**: Não usa KaTeX. Todas as expressões em texto puro.
- **Fixação**: 4 questões com excelente detalhamento de alternativas. Deve ser acrescida de 1 a 2 questões para sanar o aviso do validador.
- **Sugestão de ação**: AJUSTES PONTUAIS (expandir a bateria de fixação para 5 ou 6 questões, incluir exemplos de restrições de domínio combinadas e migrar para KaTeX).

### Classificação, composição e inversão de funções — `matematica/funcoes-classificacao-composta-inversa`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. As definições de função injetora (elementos distintos têm imagens distintas), sobrejetora ($\text{Im}(f) = \text{CD}(f)$), bijetora (injetora e sobrejetora) e a composição $f(g(x))$ estão rigorosas.
- **Lacunas**:
  1. Gráficos de função inversa e a simetria pela reta $y = x$: não ilustra o fato geométrico basilar de que o gráfico da função inversa $f^{-1}(x)$ é a reflexão especular exata do gráfico de $f(x)$ em relação à bissetriz dos quadrantes ímpares ($y = x$).
  2. Alerta sobre a não comutatividade da composição: alertar formalmente que, em geral, $f(g(x)) \ne g(f(x))$.
- **Didática**: O método prático para encontrar a lei da função inversa em 2 passos (Passo 1: onde tem $y$ escreva $x$, onde tem $x$ escreva $y$; Passo 2: isole o novo $y$) é perfeito e poupa o candidato de abstrações algébricas vazias.
- **Como eu explicaria**:
  - Para a classificação, utilizaria a "Analogia dos Alvos e Arqueiros":
    - *Injetora*: cada flecha que atinge o alvo atinge uma marca diferente (nunca há dois arqueiros acertando o mesmo ponto). Pode haver alvos não atingidos.
    - *Sobrejetora*: todos os alvos do estande são atingidos por pelo menos uma flecha (não sobra ninguém sem flecha).
    - *Bijetora*: o cenário perfeito de paridade: cada alvo é atingido por exatamente uma flecha! Somente aqui podemos fazer o filme rodar ao contrário (inverter a função).
  - Referências: IMPA (Elon Lages Lima); OpenStax *College Algebra*; OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões bem estruturadas e comentadas.
- **Sugestão de ação**: MANTER (com inserção do gráfico de simetria da função inversa e conversão para KaTeX).

### Função afim: taxa de variação e representação gráfica — `matematica/funcao-afim`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. A lei geral $f(x) = ax + b$, a interpretação do coeficiente angular $a = \frac{\Delta y}{\Delta x} = \tan \alpha$ como taxa média de variação constante e do coeficiente linear $b$ como intercepto do eixo vertical $(0, b)$ estão exatas.
- **Lacunas**:
  1. Equação fundamental da reta por ponto e declive: falta apresentar a fórmula da reta que passa por um ponto conhecido $(x_0, y_0)$ com coeficiente angular $a$: $y - y_0 = a(x - x_0)$ (muito útil quando o problema não fornece o ponto de corte do eixo $y$).
- **Didática**: A associação com modelos reais de corrida de aplicativo e tarifas telefônicas (taxa fixa da bandeirada $b$ mais custo variável por quilômetro rodado $ax$) é impecável.
- **Como eu explicaria**:
  - Fixaria o cálculo mental relâmpago do coeficiente angular:
    $$a = \frac{\text{o quanto subiu no } y}{\text{o quanto andou para frente no } x}$$
    Se a reta passa por $(2, 5)$ e $(4, 11)$, o $y$ subiu de 5 para 11 ($\Delta y = 6$) enquanto o $x$ andou de 2 para 4 ($\Delta x = 2$). O coeficiente angular é $a = 6 / 2 = 3$. O candidato acha a taxa em 3 segundos.
  - Referências: Khan Academy (Funções Lineares e Afins); OBMEP Portal da Matemática; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão da fórmula $y - y_0 = a(x - x_0)$).

### Função constante, linear e identidade — `matematica/funcao-constante-identidade-linear`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 55)
- **Erros de conteúdo**: Nenhum. A distinção entre função afim geral ($b \ne 0$), função linear ($b = 0$, $f(x) = ax$), função identidade ($a = 1, b = 0$, $f(x) = x$) e função constante ($a = 0$, $f(x) = c$) está perfeitamente demonstrada.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A demonstração de que a função linear passa obrigatoriamente pela origem $(0, 0)$ e obedece à propriedade aditiva de proporcionalidade estrita ($f(k \cdot x) = k \cdot f(x)$) é muito clara.
- **Como eu explicaria**:
  - Manteria a abordagem atual, frisando que a função linear é a expressão matemática pura da regra de três direta, enquanto a função afim com $b \ne 0$ NÃO admite regra de três simples entre $x$ e $y$ devido à existência do termo fixo $b$.
  - Referências: OpenStax; OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com padronização KaTeX).

### Estudo do sinal da função afim e inequações do 1º grau — `matematica/funcao-afim-sinal`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. A determinação da raiz $x = -b/a$ e a regra de sinais (para reta crescente: negativa antes da raiz, positiva depois; para decrescente: positiva antes, negativa depois) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A visualização do eixo horizontal como o "nível do mar" (onde o zero da função está na praia, valores acima do eixo são montanhas com sinal positivo e valores abaixo são profundezas submarinas com sinal negativo) ancora com perfeição o sinal geométrico.
- **Como eu explicaria**: Manter a abordagem atual.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER.

### Função quadrática: forma geral, coeficientes e parábola — `matematica/funcao-quadratica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. A lei $f(x) = ax^2 + bx + c$ ($a \ne 0$), a concavidade voltada para cima ($a > 0$) e para baixo ($a < 0$), o papel do coeficiente $c$ como intercepto do eixo $y$ no ponto $(0, c)$ e a influência de $b$ na inclinação da parábola ao cortar o eixo $y$ estão irretocáveis.
- **Lacunas**:
  1. A forma fatorada da função quadrática: $f(x) = a(x - x_1)(x - x_2)$, fundamental para reconstruir a lei da função quando o gráfico exibe as raízes e mais um ponto qualquer.
  2. A forma canônica: $f(x) = a(x - x_v)^2 + y_v$, que explicita as coordenadas do vértice sem necessidade de fórmulas prévias.
- **Didática**: O detalhe sobre o coeficiente $b$ indicar se a curva cruza o eixo $y$ subindo ($b > 0$), descendo ($b < 0$) ou no próprio vértice ($b = 0$) é um dos pontos mais cobrados pela banca AOCP e está brilhantemente explicado.
- **Como eu explicaria**:
  - Para reconstruir a lei a partir do gráfico, destacaria o "Mnemônico dos 3 Formatos":
    - Deu as duas raízes e um ponto? Use a Forma Fatorada: $y = a(x - x_1)(x - x_2)$.
    - Deu o vértice e um ponto? Use a Forma Canônica: $y = a(x - x_v)^2 + y_v$.
    - Deu 3 pontos genéricos? Monte o sistema na Forma Geral: $y = ax^2 + bx + c$.
  - Referências: IMPA (*A Matemática do Ensino Médio*, Vol. 1); OpenStax *College Algebra*; OBMEP.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões bem estruturadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar as formas fatorada e canônica da quadrática e migrar para KaTeX).

### Zeros da função quadrática e interseções com os eixos — `matematica/funcao-quadratica-raizes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. O estudo do discriminante ($\Delta > 0 \implies$ duas raízes reais distintas; $\Delta = 0 \implies$ uma raiz real dupla com a parábola tangenciando o eixo $x$; $\Delta < 0 \implies$ nenhuma raiz real, parábola flutuando sem tocar o eixo $x$) está correto.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A relação direta entre o sinal de $\Delta$ e o número de pontos de interseção com o eixo horizontal está muito bem amarrada.
- **Como eu explicaria**: Manter a abordagem atual.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER.

### Estudo do sinal da função quadrática e inequações — `matematica/funcao-quadratica-sinal`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. O mapeamento dos sinais para $a > 0$ e $a < 0$ com $\Delta > 0, = 0, < 0$ está completo.
- **Lacunas**: Nenhuma.
- **Didática**: O uso da mnemônica do "varal MA-CA-MA" (Mesmo de $a$, Contrário de $a$, Mesmo de $a$) para $\Delta > 0$ simplifica imensamente a resolução de inequações do 2º grau.
- **Como eu explicaria**: Manter a abordagem.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões em `questoes` e 1 questão em `ineditas`, totalizando 4 questões com excelente embasamento.
- **Sugestão de ação**: MANTER (com padronização KaTeX).

### Vértice da parábola, máximos, mínimos e problemas de otimização — `matematica/funcao-quadratica-vertice`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. As coordenadas do vértice $x_v = -b/(2a)$ e $y_v = -\Delta/(4a)$, a distinção entre ponto de máximo/mínimo ($x_v$) e valor máximo/mínimo ($y_v$), e o eixo de simetria vertical estão impecáveis.
- **Lacunas**:
  1. Cálculo de $y_v$ por valor numérico: falta destacar a dica de ouro de que $y_v = f(x_v)$, evitando que o candidato tenha que calcular $\Delta = b^2 - 4ac$ quando os coeficientes forem números grandes.
  2. Posição simétrica do $x_v$ como média das raízes: $x_v = \frac{x_1 + x_2}{2}$.
- **Didática**: Fantástica aplicação em problemas de otimização de bombeiros e física (alcance e altura máxima de jatos d'água de mangueiras, lucro máximo em eventos beneficentes, área retangular máxima delimitada por comprimento fixo de cerca).
- **Como eu explicaria**:
  - Ensinaria o "Mnemônico da Pergunta de Prova":
    - Se a prova perguntar: *"QUAL É A ALTURA MÁXIMA / QUAL O LUCRO MÁXIMO?"* $\implies$ a resposta é o **$y_v$** (o valor da grandeza vertical).
    - Se a prova perguntar: *"QUANDO ACONTECE / QUAL O PREÇO QUE GERA O MÁXIMO / EM QUANTOS SEGUNDOS?"* $\implies$ a resposta é o **$x_v$** (a condição horizontal). Essa distinção semântica elimina mais de 50% dos erros dos alunos!
  - Para calcular o $y_v$ sem o terror do $-\Delta/(4a)$: calcule primeiro $x_v = -b/(2a)$ (que é uma conta facílima) e jogue o número achado direto dentro da função! Exemplo: $y = -x^2 + 6x - 5 \implies x_v = -6/(-2) = 3 \implies y_v = -(3)^2 + 6(3) - 5 = -9 + 18 - 5 = 4$. Conta limpa sem fração de delta.
  - Referências: Stewart (*Cálculo*); OpenStax; IMPA (*A Matemática do Ensino Médio*).
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão do atalho $y_v = f(x_v)$ e da média das raízes).

### Funções polinomiais, racionais e divisão de polinômios — `matematica/funcoes-polinomiais-racionais`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MÉDIA (nota 60)
- **Erros de conteúdo**: Nenhum. Definição de polinômios, Teorema do Resto de D'Alembert ($P(a) = R$ na divisão por $x - a$) e o dispositivo prático de Briot-Ruffini estão corretos.
- **Lacunas**:
  1. Relações de Girard para polinômios do 3º grau: falta apresentar as relações de soma e produto para equações cúbicas $ax^3 + bx^2 + cx + d = 0$:
     $$x_1 + x_2 + x_3 = -\frac{b}{a}, \quad x_1 x_2 + x_1 x_3 + x_2 x_3 = \frac{c}{a}, \quad x_1 x_2 x_3 = -\frac{d}{a}$$
     assunto recorrente nas provas militares do CFO e vestibulares tradicionais.
  2. Teorema das Raízes Racionais: o teste de possíveis raízes racionais $p/q$, onde $p$ divide o termo independente e $q$ divide o coeficiente líder.
- **Didática**: A apresentação do dispositivo de Briot-Ruffini com setinhas e operações de "baixa o primeiro, multiplica pelo divisor e soma com o próximo" é muito clara.
- **Como eu explicaria**:
  - Para as Relações de Girard de qualquer grau, ensinaria a "Dança dos Sinais Alternados":
    - O denominador de todas as relações é sempre o chefe $a$.
    - Os numeradores seguem em ordem: $b, c, d, e \dots$
    - Os sinais alternam: $-, +, -, + \dots$
    Assim, ninguém precisa decorar fórmulas complicadas: Soma das raízes 1 a 1: $-b/a$. Soma dos produtos 2 a 2: $+c/a$. Produto das raízes: $-d/a$.
  - Referências: Complexo de Ensino Poliedro; OBMEP Portal da Matemática (Polinômios e Equações Algébricas); OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar Relações de Girard para 3º grau e Teorema das Raízes Racionais).

### Função exponencial: propriedades, gráficos e modelagem — `matematica/funcao-exponencial`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. A lei $f(x) = a^x$ ($a > 0$ e $a \ne 1$), o domínio real, conjunto imagem $\mathbb{R}_+^*$, gráfico crescente ($a > 1$) e decrescente ($0 < a < 1$) e interseção obrigatória no ponto $(0, 1)$ estão perfeitos.
- **Lacunas**:
  1. Assíntota horizontal $y = 0$: falta formalizar o conceito de reta assíntota horizontal (a curva se aproxima indefinidamente do eixo $x$, mas nunca o toca nem o ultrapassa).
- **Didática**: A modelagem de proliferação bacteriana, resfriamento térmico de corpos e decaimento radioativo (tempo de meia-vida) estabelece forte apelo prático.
- **Como eu explicaria**:
  - Compararia a função exponencial com a função afim através da metáfora do "Boato vs Carteiro":
    - Função afim: o carteiro entrega 5 cartas por dia ($5, 10, 15, 20 \dots$ soma constante).
    - Função exponencial: o boato se espalha dobrando a cada hora ($1, 2, 4, 8, 16, 32, 64, 128 \dots$ multiplicação constante).
  - Referências: OpenStax *College Algebra* (Exponential and Logarithmic Functions); Stewart *Cálculo*; OBMEP.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões com gabaritos detalhados.
- **Sugestão de ação**: MANTER (com destaque para a assíntota horizontal).

### Logaritmos: definição, propriedades operatórias e mudança de base — `matematica/logaritmos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. A definição $\log_b a = c \iff b^c = a$, as condições de existência ($a > 0$, $b > 0$ e $b \ne 1$), logaritmo do produto, do quociente, da potência e a fórmula da mudança de base estão corretos.
- **Lacunas**:
  1. Propriedades complementares de potência na base:
     $$\log_{b^k} a = \frac{1}{k} \log_b a \quad \text{e} \quad \log_{b^k} (a^p) = \frac{p}{k} \log_b a$$
     e a identidade $b^{\log_b a} = a$, que simplifica drasticamente expressões em questões avançadas.
- **Didática**: A regra do "peteleco no expoente" ($\log a^k = k \log a$) é excelente. Os exemplos passo a passo com $\log 2 = 0,301$ e $\log 3 = 0,477$ ensinam o aluno a calcular $\log 5 = \log(10/2) = 1 - \log 2 = 0,699$, clássico de concursos.
- **Como eu explicaria**:
  - Ensinaria o "Mnemônico do Carrossel (Giro do Logaritmo)":
    $$\log_b a = c \iff b \text{ dá uma cabeçada em } c \text{ e cospe o } a \implies b^c = a$$
  - Para $\log 5$, o bizu supremo: jamais trave quando a questão der $\log 2$ e pedir $\log 5$. O número 5 é uma fração disfarçada: $5 = 10 / 2 \implies \log 5 = \log 10 - \log 2 = 1 - 0,3 = 0,7$!
  - Referências: OBMEP Portal da Matemática (Logaritmos); IMPA (*A Matemática do Ensino Médio*); Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão das propriedades da potência na base).

### Função logarítmica: gráficos, domínio e inversão com a exponencial — `matematica/funcao-logaritmica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. A caracterização da função logarítmica como a inversa natural da exponencial, o domínio restrito a reais positivos ($x > 0$), a imagem sendo toda a reta real ($\mathbb{R}$), a assíntota vertical $x = 0$ e o ponto fixo de corte $(1, 0)$ estão precisos.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A simetria especular entre os gráficos de $y = a^x$ e $y = \log_a x$ em relação à reta $y = x$ fecha perfeitamente o ciclo teórico de inversão de funções iniciado no início do tema.
- **Como eu explicaria**: Manter a abordagem.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER.

---

## Sequências e progressões (sequencias)

### Sequências numéricas e leis de formação — `matematica/sequencias-numericas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 65)
- **Erros de conteúdo**: Nenhum. Leis de recorrência vs fórmulas de termo geral expressas explicitamente em função de $n$, sequências de termos constantes, periódicos e a Sequência de Fibonacci ($F_n = F_{n-1} + F_{n-2}$) estão corretas.
- **Lacunas**:
  1. Problemas de sequências de figuras e padrões periódicos com resto de divisão: incluir a técnica clássica de descobrir o $n$-ésimo elemento de uma sequência periódica dividindo $n$ pelo tamanho do ciclo e olhando exclusivamente para o resto da divisão.
- **Didática**: Boa transição entre a intuição visual de figuras em malhas e a expressão algébrica analítica.
- **Como eu explicaria**:
  - Para padrões periódicos em provas de raciocínio lógico-matemático (ex.: sequência de letras CFO-BMCFO-BM... qual a 2.025ª letra?):
    - Conte o tamanho do ciclo repetitivo: "C-F-O-B-M" tem 5 letras.
    - Divida $2.025$ por $5$: quociente $405$ e resto $0$.
    - Se o resto é zero, é a última letra do ciclo ("M"). Se o resto fosse 1, seria "C"; se 2, "F", etc. Resolvido sem desenhar letras!
  - Referências: OBMEP Portal da Matemática (Sequências e Padrões); Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão do método dos ciclos periódicos por resto da divisão).

### Progressão Aritmética (PA): termo geral, propriedades e interpolação — `matematica/progressao-aritmetica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. A definição de razão constante $r = a_{n} - a_{n-1}$, o termo geral $a_n = a_1 + (n-1)r$, a relação entre dois termos quaisquer $a_n = a_k + (n-k)r$, a soma dos $n$ primeiros termos de Gauss $S_n = \frac{(a_1 + a_n)n}{2}$ e a interpolação aritmética estão impecáveis.
- **Lacunas**:
  1. Artifício dos termos simétricos em PA: falta apresentar a clássica notação para 3 termos consecutivos em PA: $(x - r, x, x + r)$, cuja soma resulta diretamente em $3x = \text{Soma}$, permitindo achar o termo do meio em uma única linha de conta (e para 4 termos: $x - 3y, x - y, x + y, x + 3y$ com razão $2y$).
  2. Termo médio em PA ímpar: em uma PA com número ímpar de termos, a soma é o produto do número de termos pelo termo central ($S_n = n \cdot a_{\text{médio}}$).
- **Didática**: A história de Carl Friedrich Gauss somando os números de 1 a 100 na infância pelo pareamento dos extremos ($1+100=101, 2+99=101 \dots$) é narrada de forma cativante e fixa a dedução da fórmula de soma.
- **Como eu explicaria**:
  - Ensinaria o "Atalho da Simetria": se o enunciado disser *"Três números em PA somam 21"*, JAMAIS monte $a_1 + (a_1+r) + (a_1+2r) = 21$. Escreva $(x - r) + x + (x + r) = 21 \implies 3x = 21 \implies x = 7$. O termo do meio caiu no seu colo instantaneamente!
  - Para interpolação de $k$ meios aritméticos entre $A$ e $B$, a fórmula rápida da razão: $r = \frac{B - A}{k + 1}$.
  - Referências: OBMEP Portal da Matemática (Progressões Aritméticas); IMPA (*A Matemática do Ensino Médio*); Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão do artifício dos termos simétricos e atalho da interpolação).

### Progressão Geométrica (PG): termo geral, soma finita, soma infinita e produto — `matematica/progressao-geometrica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. A razão $q = a_n / a_{n-1}$, termo geral $a_n = a_1 \cdot q^{n-1}$, soma finita $S_n = \frac{a_1(q^n - 1)}{q - 1}$, a condição estrita de convergência da soma infinita ($|q| < 1 \implies S_\infty = \frac{a_1}{1 - q}$) e o produto dos termos $P_n = \sqrt{(a_1 \cdot a_n)^n}$ estão corretos.
- **Lacunas**:
  1. Artifício de termos simétricos em PG: representação de 3 termos em PG como $(x/q, x, xq)$, cujo produto é imediatamente $x^3 = \text{Produto}$.
  2. Dízimas periódicas como soma de PG infinita: mostrar a conexão formal entre a fração geratriz de $0,333\dots = \frac{3}{10} + \frac{3}{100} + \dots$ e a fórmula da PG infinita $S_\infty = \frac{a_1}{1 - q}$.
- **Didática**: Excelente. A dedução da soma infinita através do limite da soma finita quando $q^n \to 0$ para $|q| < 1$ desmistifica o porquê de somar infinitas parcelas positivas e chegar a um número finito.
- **Como eu explicaria**:
  - Para a soma de PG infinita, usaria a metáfora do "Salto da Rã de Zenão": uma rã pula metade da distância ($1/2$), depois metade do que falta ($1/4$), depois metade ($1/8$)... Ela dá infinitos pulos, mas nunca passa da parede do final da sala ($1$ metro total):
    $$S_\infty = \frac{1/2}{1 - 1/2} = \frac{1/2}{1/2} = 1\text{ metro!}$$
  - Referências: OpenStax *Calculus* (Sequences and Series); IMPA; OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões de alto nível comentadas alternativa por alternativa.
- **Sugestão de ação**: MANTER (com acréscimo dos termos simétricos em PG e aplicação em dízimas).

## Geometria plana (geometria-plana)

### Ponto, reta, plano e ângulos — `matematica/geometria-ponto-reta-angulos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. Postulados de Euclides, conceitos primitivos, posições relativas de retas no plano (paralelas, concorrentes e perpendiculares), classificação de ângulos (agudo, reto, obtuso, raso), ângulos complementares, suplementares e replementares, ângulos opostos pelo vértice (OPV) e o paralelismo cortado por transversal (alternos internos/externos, colaterais e correspondentes) estão rigorosos.
- **Lacunas**:
  1. Ângulo entre os ponteiros de um relógio: falta a fórmula clássica para calcular o menor ângulo entre o ponteiro das horas e o dos minutos às $H$ horas e $M$ minutos:
     $$\theta = \left|30H - \frac{11}{2}M\right|^\circ$$
     (se $\theta > 180^\circ$, toma-se o replementar $360^\circ - \theta$). Questão clássica e recorrente nas bancas militares e na FGV.
- **Didática**: A visualização em Z (letra Z) para reconhecer alternos internos congruentes é didática e fixa a regra visual imediatamente.
- **Como eu explicaria**:
  - Para o relógio, deduziria pelas velocidades angulares: o ponteiro dos minutos anda $360^\circ / 60 = 6^\circ/\text{min}$. O ponteiro das horas anda $30^\circ / 60 = 0,5^\circ/\text{min}$. A velocidade de afastamento relativo é $6 - 0,5 = 5,5^\circ = \frac{11}{2}^\circ$ por minuto. Daí brota naturalmente a fórmula $\theta = |30H - 5,5M|$.
  - Referências: OBMEP Portal da Matemática (Geometria Básica e Ângulos); Khan Academy; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com acréscimo da fórmula dos ponteiros do relógio e padronização KaTeX).

### Circunferência e círculo: arcos, setores e áreas — `matematica/circunferencia-circulo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Comprimento $C = 2\pi R$, área do círculo $A = \pi R^2$, setor circular por regra de três e fórmula de radianos ($A = \frac{\alpha R^2}{2}$), segmento circular e coroa circular ($A = \pi(R^2 - r^2)$) estão precisos.
- **Lacunas**:
  1. Potência de Ponto (Relações métricas na circunferência): falta apresentar os três teoremas clássicos de segmentos secantes e tangentes:
     - Duas cordas secantes que se cruzam internamente: $PA \cdot PB = PC \cdot PD$;
     - Duas retas secantes que partem de um ponto externo $P$: $PA \cdot PB = PC \cdot PD$ (segmento externo vezes o total);
     - Uma secante e uma tangente externa: $PT^2 = PA \cdot PB$.
  2. Ângulos excêntricos internos e externos: $\alpha_{\text{int}} = \frac{\text{arco}_1 + \text{arco}_2}{2}$ e $\alpha_{\text{ext}} = \frac{\text{arco}_1 - \text{arco}_2}{2}$.
- **Didática**: A distinção conceitual e anatômica entre *circunferência* (o contorno unidimensional, o anel) e *círculo* (a região bidimensional preenchida, o disco da moeda) é enfatizada com precisão.
- **Como eu explicaria**:
  - Para a área do setor e do comprimento do arco, usaria a "Metáfora da Pizza Fatiada": o círculo todo tem $360^\circ$. Um setor de $60^\circ$ é uma fatia de $60/360 = 1/6$ da pizza toda. Logo, sua área é simplesmente $\frac{1}{6} \times \pi R^2$, e a borda da casca é $\frac{1}{6} \times 2\pi R$. Nenhuma fórmula pesada precisa ser decorada, basta enxergar a fração da pizza!
  - Referências: OBMEP Portal da Matemática (Círculo, Circunferência e Ângulos Inscritos); IMPA (*Geometria Euclidiana Plana*); Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões bem resolvidas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar teoremas da potência de ponto e ângulos excêntricos).

### Congruência e semelhança de triângulos — `matematica/triangulos-congruencia-semelhanca`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum no texto conceitual. Casos de congruência (LAL, ALA, LLL, LAAo) e critérios de semelhança (AA, LAL, LLL) estão corretos.
- **Lacunas**:
  1. Razão entre perímetros e razão entre áreas: ressaltar com destaque que se a razão linear de semelhança entre dois triângulos é $k = \frac{a_1}{a_2}$, a razão entre seus perímetros e alturas é $k$, mas a razão entre suas ÁREAS é $k^2$ ($A_1 / A_2 = k^2$). Esse é o erro mais frequente cometido em bancas examinadoras.
- **Didática**: O critério Ângulo-Ângulo (AA) para semelhança rápida em triângulos que compartilham um ângulo e têm lados paralelos é muito bem exemplificado.
- **Como eu explicaria**:
  - Fixaria o quadro de alerta `[!pegadinha]`: *"Triângulo de lados dobrados ($k = 2$)? O perímetro dobra ($2 \times$), mas a área QUADRUPLICA ($2^2 = 4 \times$)! Se a maquete de um terreno triangular tem escala $1:100$, a área real do terreno não é 100 vezes maior, é $100^2 = 10.000$ vezes maior!"*
  - Referências: OBMEP Portal da Matemática; OpenStax; IMPA.
- **Forma**: Não usa KaTeX.
- **Fixação**: A questão `mentoria_matematica_014_7b4daa` apresenta inconsistência estrutural: está cadastrada sem o dicionário formal de alternativas (`alternativas: null`), trazendo apenas o gabarito E e comentário corrido de Certo/Errado. Deve ser estruturada adequadamente.
- **Sugestão de ação**: AJUSTES PONTUAIS (corrigir a questão na fixação, adicionar o tratamento de razão de áreas $k^2$ e migrar para KaTeX).

### Teorema de Tales e cálculo de área de triângulos — `matematica/tales-area-triangulo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. O Teorema de Tales no feixe de paralelas, o Teorema da Bissetriz Interna ($x/y = a/b$), a fórmula elementar da área $A = (b \cdot h)/2$, a fórmula trigonométrica ($A = \frac{1}{2} a b \sin \theta$) e a Fórmula de Heron ($A = \sqrt{p(p-a)(p-b)(p-c)}$ com $p = (a+b+c)/2$) estão corretas.
- **Lacunas**:
  1. Área do triângulo equilátero expressa diretamente pelo lado: $A = \frac{L^2 \sqrt{3}}{4}$ e altura $h = \frac{L\sqrt{3}}{2}$, fórmulas que devem estar na ponta da língua do candidato para não perder tempo derivando Pitágoras na hora da prova.
  2. Área em função do inraio e circunraio: $A = p \cdot r$ (onde $r$ é o raio do círculo inscrito) e $A = \frac{abc}{4R}$ (onde $R$ é o raio do circunscrito).
- **Didática**: Muito didático. A Fórmula de Heron para calcular a área quando se conhecem apenas os 3 lados sem nenhuma altura é explicada com contas numéricas limpas.
- **Como eu explicaria**:
  - Para a Fórmula Trigonométrica da Área, a mnemônica do "Abraço do Ângulo":
    $$A = \frac{\text{lado}_1 \times \text{lado}_2 \times \sin(\text{ângulo entre eles})}{2}$$
    É a fórmula mais rápida do concurso para triângulos não retângulos quando se conhece um ângulo notável ($30^\circ, 45^\circ, 60^\circ$).
  - Referências: OBMEP Portal da Matemática (Áreas de Figuras Planas); IMPA (*Geometria Euclidiana Plana*).
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com destaque para a fórmula da área do triângulo equilátero e $A = p \cdot r$).

### Triângulo retângulo e Teorema de Pitágoras — `matematica/triangulo-retangulo-pitagoras`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. O Teorema de Pitágoras ($a^2 = b^2 + c^2$) e todas as relações métricas decorrentes da semelhança dos triângulos internos com a altura relativa à hipotenusa ($b^2 = a \cdot m$, $c^2 = a \cdot n$, $h^2 = m \cdot n$, $a \cdot h = b \cdot c$) estão impecáveis.
- **Lacunas**:
  1. Triângulos Pitagóricos Notáveis: faltam as ternas pitagóricas primitivas que resolvem 80% das questões de concurso sem cálculo:
     - Terno $3 - 4 - 5$ (e seus múltiplos: $6-8-10$, $9-12-15$, $15-20-25$);
     - Terno $5 - 12 - 13$;
     - Terno $8 - 15 - 17$;
     - Terno $7 - 24 - 25$.
  2. Triângulos especiais $30^\circ-60^\circ-90^\circ$ (triângulo egípcio: cateto menor $x$, hipotenusa $2x$, cateto maior $x\sqrt{3}$) e $45^\circ-45^\circ-90^\circ$ (metade do quadrado: catetos $x, x$, hipotenusa $x\sqrt{2}$).
- **Didática**: Excelente. A relação métrica $a \cdot h = b \cdot c$ demonstrada pela equivalência da área calculada de dois modos distintos (base vezes altura dividida por 2) ancora a intuição lógica do estudante.
- **Como eu explicaria**:
  - Ensinaria o "Radar dos Triângulos Prontos": ao olhar para uma hipotenusa 10 e cateto 6, não perca tempo aplicando Pitágoras! Enxergue imediatamente a terna $3-4-5$ multiplicada por 2 $\implies$ o outro cateto é 8. Ao olhar para um cateto oposto a $30^\circ$, saiba de cor que ele vale exatamente a metade da hipotenusa!
  - Referências: OBMEP Portal da Matemática (Teorema de Pitágoras e Relações Métricas); Khan Academy; IMPA.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão da tabela de ternas pitagóricas e triângulos especiais $30-60-90$).

### Pontos notáveis do triângulo: cevianas e centros geométricos — `matematica/pontos-notaveis-triangulo`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. A definição e propriedades dos quatro centros estão precisas:
  - Baricentro ($G$): encontro das medianas, centro de gravidade, divide cada mediana na proporção de $2:1$ (duas partes do vértice, uma da base);
  - Incentro ($I$): encontro das bissetrizes internas, centro da circunferência inscrita, equidistante dos lados;
  - Circuncentro ($C$): encontro das mediatrizes, centro da circunferência circunscrita, equidistante dos vértices (localizado no ponto médio da hipotenusa em triângulos retângulos);
  - Ortocentro ($H$): encontro das alturas (coincidente com o vértice do ângulo reto em triângulos retângulos).
- **Lacunas**:
  1. A coincidência no triângulo equilátero: destacar que no triângulo equilátero todos os quatro pontos notáveis ($G, I, C, H$) coincidem em um único ponto geométrico central, onde a altura é simultaneamente mediana, mediatriz e bissetriz.
- **Didática**: A regra do $2/3$ e $1/3$ no baricentro é extremamente clara.
- **Como eu explicaria**:
  - Mnemônico clássico "BICO":
    - **B**aricentro $\to$ Medianas (gravidade, razão 2:1);
    - **I**ncentro $\to$ Bissetrizes (círculo **I**nscrito, perto dos lados);
    - **C**ircuncentro $\to$ Mediatrizes (círculo **C**ircunscrito, perto dos vértices);
    - **O**rtocentro $\to$ Alturas.
  - Para triângulo retângulo: o circuncentro é SEMPRE o ponto médio da hipotenusa (o que prova que a mediana relativa à hipotenusa mede metade da hipotenusa: $m_a = a/2$).
  - Referências: IMPA (*Geometria Euclidiana Plana*); OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões com gabaritos detalhados.
- **Sugestão de ação**: MANTER (com o mnemônico BICO e propriedade da mediana da hipotenusa).

### Quadriláteros notáveis e polígonos convexos — `matematica/quadrilateros-poligonos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Soma dos ângulos internos $S_i = (n-2) \cdot 180^\circ$, soma dos externos $S_e = 360^\circ$ (invariante para qualquer polígono convexo), número total de diagonais $d = \frac{n(n-3)}{2}$, propriedades e hierarquia de inclusão dos quadriláteros (trapézios, paralelogramos, retângulos, losangos e quadrados) e fórmulas de áreas estão completas.
- **Lacunas**:
  1. Diagonais que passam pelo centro: em polígonos regulares com número par de lados, o número de diagonais que passam pelo centro geométrico é exatamente $d_{\text{centro}} = n/2$ (em polígonos de número ímpar de lados, nenhuma passa pelo centro).
- **Didática**: O diagrama de árvore/Venn mostrando que todo quadrado é simultaneamente retângulo e losango desmonta uma das maiores pegadinhas de bancas examinadoras.
- **Como eu explicaria**:
  - Para a dedução intuitiva da soma dos ângulos internos $S_i = (n-2) \cdot 180^\circ$: escolha um vértice qualquer do polígono de $n$ lados e trace todas as diagonais possíveis a partir dele. Você vai fatiar o polígono em exatamente $(n - 2)$ triângulos! Como a soma dos ângulos de cada triângulo é $180^\circ$, a soma do polígono todo é $(n - 2) \times 180^\circ$. A fórmula nunca mais é esquecida.
  - Referências: OBMEP Portal da Matemática (Polígonos Convexos e Diagonais); Khan Academy; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inserção das diagonais pelo centro e migração para KaTeX).

### Inscrição e circunscrição de polígonos regulares — `matematica/inscricao-circunscricao-poligonos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. As relações métricas de lado ($L$) e apótema ($a$) para triângulo equilátero ($L = R\sqrt{3}, a = R/2$), quadrado ($L = R\sqrt{2}, a = \frac{R\sqrt{2}}{2}$) e hexágono regular ($L = R, a = \frac{R\sqrt{3}}{2}$) inscritos em circunferência de raio $R$ estão corretas.
- **Lacunas**:
  1. Teorema de Pitot para quadriláteros circunscritíveis: um quadrilátero admite circunferência inscrita se, e somente se, a soma dos lados opostos for igual: $a + c = b + d$.
  2. Quadriláteros inscritíveis em circunferência: condição necessária e suficiente de que os ângulos opostos sejam suplementares ($\hat{A} + \hat{C} = 180^\circ$ e $\hat{B} + \hat{D} = 180^\circ$).
- **Didática**: A decomposição do hexágono regular em 6 triângulos equiláteros idênticos de lado igual ao raio da circunferência circunscrita ($L = R$) é muito bem ilustrada.
- **Como eu explicaria**:
  - Para o Teorema de Pitot, explicaria pela igualdade dos segmentos tangentes a partir de um ponto externo: traçando as 4 tangentes dos vértices, os lados se decompõem em pares congruentes que provam visualmente $a + c = b + d$.
  - Referências: IMPA (*Geometria Euclidiana Plana*); OBMEP Portal da Matemática.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com acréscimo do Teorema de Pitot e quadriláteros inscritíveis).

### Simetrias no plano: reflexão, translação e rotação — `matematica/simetrias`
- Nota: 3 · Prioridade: ALTA · Importância no edital: MÉDIA (nota 60)
- **Erros de conteúdo**: Nenhum no texto conceitual. As isometrias planas (reflexão axial, reflexão pontual/central, rotação em torno de um ponto e translação por vetor) e a conservação de distâncias e ângulos estão claras.
- **Lacunas**:
  1. Bateria de fixação desarticulada no JSON: as 3 questões elaboradas para a seção encontram-se isoladas no array provisório `ineditas` de `simetrias.fixacao.json`, enquanto o array oficial `questoes` está completamente vazio (`[]`), fazendo com que o validador registre 0 questões na seção.
- **Didática**: Muito boa abordagem visual de eixos de simetria em letras do alfabeto e placas de sinalização de trânsito.
- **Como eu explicaria**: Manter a abordagem.
- **Forma**: Não usa KaTeX.
- **Fixação**: Crítica. Transferir imediatamente as 3 questões do array `ineditas` para o array `questoes` no arquivo de fixação.
- **Sugestão de ação**: AJUSTES PONTUAIS (migração das 3 questões inéditas para o array oficial de questões e padronização KaTeX).

---

## Geometria espacial (geometria-espacial)

### Poliedros e prismas: Relação de Euler e cálculos métricos — `matematica/poliedros-prismas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. A Relação de Euler para poliedros convexos ($V - A + F = 2$), os 5 Poliedros de Platão, o cálculo da quantidade de arestas pela contagem de lados das faces ($2A = \sum n_i F_i$), diagonal do paralelepípedo retângulo ($D = \sqrt{a^2+b^2+c^2}$), área total e volume ($V = A_{\text{base}} \cdot h$) estão impecáveis.
- **Lacunas**:
  1. Soma dos ângulos de todas as faces de um poliedro convexo: $S = (V - 2) \cdot 360^\circ$, fórmula muito prática para resolver questões teóricas sem precisar calcular as faces uma a uma.
- **Didática**: O mnemônico dos poliedros de Platão "TODI" (Tetraedro 4, Octaedro 8, Dodecaedro 12, Icosaedro 20, além do Hexaedro/Cubo 6) e a dedução da diagonal do bloco retangular aplicando Pitágoras duas vezes são exemplares.
- **Como eu explicaria**:
  - Para a Relação de Euler, a mnemônica clássica:
    $$\textbf{V}amos \textbf{F}azer \textbf{D}ois \textbf{A}migos \implies V + F = A + 2 \iff V - A + F = 2$$
  - Para contar arestas sem erro: cada aresta é compartilhada por exatamente duas faces. Portanto, some todos os lados de todas as faces e divida por 2 ($A = \frac{\text{total de lados}}{2}$).
  - Referências: OBMEP Portal da Matemática (Poliedros e Prismas); IMPA (*A Matemática do Ensino Médio*, Vol. 2); OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão da soma dos ângulos das faces $S = (V-2)360^\circ$).

### Pirâmides e troncos de pirâmide — `matematica/piramides`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. O volume da pirâmide $V = \frac{1}{3} A_{\text{base}} \cdot h$, a relação pitagórica no triângulo retângulo interno entre apótema da pirâmide ($g$), altura ($h$) e apótema da base ($m$): $g^2 = h^2 + m^2$, o tetraedro regular (altura $h = \frac{a\sqrt{6}}{3}$, área total $A = a^2\sqrt{3}$ e volume $V = \frac{a^3\sqrt{2}}{12}$) e o tronco de pirâmide estão corretos.
- **Lacunas**:
  1. Razão volumétrica de troncos de pirâmides semelhantes: enfatizar a regra do cubo da razão linear ($\frac{V_{\text{topo}}}{V_{\text{total}}} = \left(\frac{h}{H}\right)^3$), que permite calcular o volume do tronco subtraindo a pirâmide menor da maior em 2 linhas de conta ($V_{\text{tronco}} = V_{\text{total}} - V_{\text{topo}}$) sem aplicar a fórmula complexa de Heron com raízes de áreas de bases.
- **Didática**: A visualização de que o volume da pirâmide é exatamente um terço do prisma de mesma base e mesma altura é muito bem conduzida.
- **Como eu explicaria**:
  - Ensinaria a evitar a fórmula assustadora do tronco de pirâmide ($V = \frac{h}{3}(A_B + \sqrt{A_B A_b} + A_b)$): *"Em 95% das provas, o tronco vem de um corte paralelo! Use a semelhança: se a altura foi cortada na metade ($k = 1/2$), o volume da pirâmide do topo é $(1/2)^3 = 1/8$ do total. O tronco que sobrou embaixo é obrigatoriamente $7/8$ do volume total! Resolvido de cabeça!"*
  - Referências: IMPA (*Geometria Espacial*); OBMEP Portal da Matemática; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões bem estruturadas.
- **Sugestão de ação**: MANTER (com destaque para o atalho da semelhança de volumes no tronco).

### Corpos redondos: cilindro, cone e esfera — `matematica/corpos-redondos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. As fórmulas de cilindro ($V = \pi R^2 h$, $A_L = 2\pi R h$), cone ($V = \frac{1}{3}\pi R^2 h$, $A_L = \pi R g$, $g^2 = h^2 + R^2$) e esfera ($V = \frac{4}{3}\pi R^3$, $A = 4\pi R^2$), além das seções meridianas e corpos equiláteros ($h = 2R$ no cilindro equilátero; $g = 2R$ no cone equilátero) estão perfeitas.
- **Lacunas**:
  1. Planificação da superfície lateral do cone: o ângulo central do setor circular da lateral planificada: $\theta = 360^\circ \times \frac{R}{g}$ (ou $\theta = 2\pi \frac{R}{g}$ radianos), muito cobrado em problemas de fabricação de cones e embalagens.
  2. Fuso esférico (área) e cunha esférica (volume) por proporcionalidade direta com o ângulo $\alpha$ em relação a $360^\circ$.
- **Didática**: Excelente. A comparação entre o prisma/cilindro (topo reto, $V = A_b \cdot h$) e a pirâmide/cone (termina em ponta, $V = \frac{1}{3} A_b \cdot h$) fixa a anatomia dos sólidos espaciais.
- **Como eu explicaria**:
  - Regra mnemônica do "Termina em Ponta, Divide por 3":
    - Prédio reto (prisma e cilindro): base vezes altura.
    - Chapéu de bruxa ou casquinha de sorvete (pirâmide e cone): tem ponta aguda $\implies$ divide por 3!
  - Para a casca e o recheio da esfera: a casca da laranja (área) tem a área de 4 círculos de mesmo raio ($A = 4\pi R^2$). O suco da laranja (volume) tem a fração com 3 no denominador e 3 no expoente: $V = \frac{4}{3}\pi R^3$.
  - Referências: OpenStax *University Physics*; OBMEP Portal da Matemática; IMPA.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com adição do ângulo de planificação do cone e cunha/fuso esférico).

### Inscrição e circunscrição de sólidos geométricos — `matematica/inscricao-circunscricao-solidos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. A esfera inscrita no cubo ($2R = a \implies R = a/2$), esfera circunscrita ao cubo ($2R = D_{\text{cubo}} = a\sqrt{3} \implies R = \frac{a\sqrt{3}}{2}$), cilindro equilátero circunscrito à esfera e cone com esfera inscrita/circunscrita estão impecáveis.
- **Lacunas**:
  1. A Razão de Ouro de Arquimedes: ressaltar com destaque histórico e visual o Teorema de Arquimedes sobre o cilindro equilátero circunscrito à esfera:
     $$\frac{V_{\text{esfera}}}{V_{\text{cilindro}}} = \frac{\frac{4}{3}\pi R^3}{2\pi R^3} = \frac{2}{3} \quad \text{e} \quad \frac{A_{\text{esfera}}}{A_{\text{total cilindro}}} = \frac{4\pi R^2}{6\pi R^2} = \frac{2}{3}$$
     Tanto o volume quanto a área total da esfera correspondem a exatamente dois terços do cilindro equilátero que a envolve!
- **Didática**: A recomendação metodológica de "fatiar o sólido tridimensional por uma seção meridiana plana" para transformar um problema tridimensional complexo em um problema simples de geometria plana (círculo inscrito em quadrado ou triângulo isósceles) é a melhor diretriz didática possível.
- **Como eu explicaria**: Manter a abordagem do corte bidimensional, reforçando a relação 2/3 de Arquimedes.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com destaque para o Teorema de Arquimedes e migração para KaTeX).

---

## Geometria analítica (geometria-analitica)

### Ponto e reta no plano cartesiano — `matematica/geometria-analitica-ponto-reta`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. A distância entre dois pontos ($d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$), ponto médio, baricentro ($G = \frac{A+B+C}{3}$), condição de alinhamento de três pontos por determinante nulo, equação geral da reta ($Ax + By + C = 0$), equação reduzida ($y = mx + q$), condição de paralelismo ($m_1 = m_2$), perpendicularismo ($m_1 \cdot m_2 = -1$), distância de ponto a reta ($d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$) e cálculo da área do triângulo por coordenadas ($A = \frac{1}{2}|D|$) estão exatos.
- **Lacunas**:
  1. Posição relativa entre duas retas no plano e ângulo agudo de concordância: fórmula da tangente do ângulo agudo entre duas retas:
     $$\tan \theta = \left|\frac{m_1 - m_2}{1 + m_1 \cdot m_2}\right|$$
  2. Distância entre duas retas paralelas: $d = \frac{|C_1 - C_2|}{\sqrt{A^2 + B^2}}$, fórmula que evita ter que escolher um ponto arbitrário de uma reta para aplicar a distância tradicional.
- **Didática**: A visualização de que a fórmula da distância euclidiana nada mais é do que o Teorema de Pitágoras disfarçado em coordenadas cartesianas fixa com facilidade o porquê dos quadrados das diferenças.
- **Como eu explicaria**:
  - Para a perpendicularidade de retas: o coeficiente angular de uma é o *inverso do oposto* da outra ($m_2 = -1/m_1$). Se uma reta sobe a uma inclinação de $2/3$, a reta perpendicular desce despencando a $-3/2$. Fácil de lembrar e rápido de calcular.
  - Para a distância de ponto a reta $d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$: a estrutura é um "copia e cola com módulo em cima e Pitágoras embaixo": pegue a equação da reta igualada a zero, substitua as coordenadas do ponto nos lugares de $x$ e $y$ dentro do módulo no numerador, e no denominador divida pela raiz da soma dos quadrados dos coeficientes de $x$ e $y$.
  - Referências: OBMEP Portal da Matemática (Geometria Analítica: Ponto e Reta); IMPA (*A Matemática do Ensino Médio*, Vol. 3); OpenStax *Calculus*.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inserção da fórmula da distância entre paralelas e padronização KaTeX).

### Circunferência no plano cartesiano — `matematica/geometria-analitica-circunferencia`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. A dedução da equação reduzida $(x - a)^2 + (y - b)^2 = R^2$ pela distância do centro $C(a, b)$ ao ponto genérico $P(x, y)$, a expansão para a equação geral $x^2 + y^2 - 2ax - 2by + (a^2+b^2-R^2) = 0$, a técnica de completar quadrados e as posições relativas (ponto interno, sobre a curva ou externo; reta secante, tangente ou exterior calculando a distância do centro à reta) estão corretas.
- **Lacunas**:
  1. Determinação relâmpago de centro e raio a partir da equação geral: falta ensinar o método prático que evita o tedioso método de completar quadrados na hora da prova:
     $$a = -\frac{D}{2}, \quad b = -\frac{E}{2}, \quad R = \sqrt{a^2 + b^2 - F}$$
     com a condição de existência da circunferência real ($a^2 + b^2 - F > 0$).
  2. Bateria de fixação desarticulada no JSON: a seção possui apenas 1 questão no array `questoes`, e 2 questões isoladas no array `ineditas` (`mentoria_acervo_matematica_ga_circunferencia_01` e `02`). É necessário transferir as 2 inéditas para o array principal para recompor a bateria regulamentar de 3 questões.
- **Didática**: A classificação da reta comparando a distância do centro à reta ($d_{C, r}$) com o raio $R$ ($d < R \implies$ secante; $d = R \implies$ tangente; $d > R \implies$ exterior) é a rota mais didática e elegante, evitando a resolução de sistemas quadráticos com Bhaskara.
- **Como eu explicaria**:
  - Ensinaria a "Regra da Metade com Sinal Trocado": dada a equação geral $x^2 + y^2 - 6x + 8y - 11 = 0$:
    - Olhe para quem acompanha o $x$ ($-6$): divida por 2 e inverta o sinal $\implies a = +3$.
    - Olhe para quem acompanha o $y$ ($+8$): divida por 2 e inverta o sinal $\implies b = -4$. O centro é $(3, -4)$!
    - Para achar o raio: $R^2 = a^2 + b^2 - (\text{termo independente}) = 3^2 + (-4)^2 - (-11) = 9 + 16 + 11 = 36 \implies R = 6$.
    *O candidato acha o centro e o raio em 10 segundos sem completar nenhum quadrado!*
  - Referências: OBMEP Portal da Matemática (Circunferência na Geometria Analítica); IMPA; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: Regular (1 questão oficial + 2 em `ineditas`). Unificar as 3 questões no array principal `questoes`.
- **Sugestão de ação**: AJUSTES PONTUAIS (unificar as questões na fixação, incluir o método rápido do centro/raio por coeficientes e migrar para KaTeX).

## Trigonometria (trigonometria)

### Razões trigonométricas no triângulo retângulo — `matematica/razoes-trigonometricas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. As definições de seno ($\text{cateto oposto} / \text{hipotenusa}$), cosseno ($\text{cateto adjacente} / \text{hipotenusa}$) e tangente ($\text{cateto oposto} / \text{cateto adjacente}$), a complementaridade dos ângulos ($\sin(90^\circ - \theta) = \cos \theta$ e $\tan(90^\circ - \theta) = \cot \theta$) e a tabela dos ângulos notáveis de $30^\circ, 45^\circ, 60^\circ$ estão impecáveis.
- **Lacunas**:
  1. Razões trigonométricas recíprocas: introduzir secante ($\sec \theta = 1/\cos \theta$), cossecante ($\csc \theta = 1/\sin \theta$) e cotangente ($\cot \theta = 1/\tan \theta$).
  2. Demonstração elementar da Relação Fundamental: mostrar que $\sin^2 \theta + \cos^2 \theta = 1$ é a tradução direta do Teorema de Pitágoras no triângulo retângulo: $(b/a)^2 + (c/a)^2 = \frac{b^2+c^2}{a^2} = \frac{a^2}{a^2} = 1$.
- **Didática**: A clássica cantiga/tabela da construção dos ângulos notáveis (coloca $1, 2, 3$ no seno e $3, 2, 1$ no cosseno, passa raiz em tudo e divide por 2) é extremamente eficaz.
- **Como eu explicaria**:
  - Ensinaria o mnemônico internacional "SOH-CAH-TOA":
    - **SOH**: **S**in = **O**pposite / **H**ypotenuse;
    - **CAH**: **C**os = **A**djacent / **H**ypotenuse;
    - **TOA**: **T**an = **O**pposite / **A**djacent.
  - Para a tabela dos notáveis, o ritmo mnemônico: *"Um, dois, três... três, dois, um... raiz em cada um e divide por dois! A tangente é diferente: raiz de três sobre três, um, raiz de três!"*
  - Referências: Khan Academy (Trigonometria Básica); OBMEP Portal da Matemática (Razões Trigonométricas no Triângulo Retângulo); OpenStax *Algebra and Trigonometry*.
- **Forma**: Não usa KaTeX ($). Notação toda com unicode puro (`√2/2`, `√3/3`). Converter urgentemente para $\\frac{\\sqrt{2}}{2}$ e $\\frac{\\sqrt{3}}{3}$.
- **Fixação**: 4 questões de concursos públicos comentadas com elevado rigor.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Ciclo trigonométrico, arcos côngruos e redução ao 1º quadrante — `matematica/ciclo-trigonometrico`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. O círculo trigonométrico de raio unitário ($R = 1$), eixos vertical do seno e horizontal do cosseno, eixo vertical tangente na origem dos arcos ($x = 1$), conversão radianos-graus ($\pi\text{ rad} = 180^\circ$), arcos côngruos ($\alpha + 2k\pi$, $k \in \mathbb{Z}$) e as regras de redução ao primeiro quadrante com análise do sinal por quadrante estão precisos.
- **Lacunas**:
  1. Eixo das cotangentes: incluir a reta horizontal tangente no polo norte $(0, 1)$ para a leitura direta geométrica da cotangente.
  2. Sinais nos quatro quadrantes: sistematizar a regra prática de sinais para seno, cosseno e tangente.
- **Didática**: Excelente. A associação do eixo vertical ("quem não tem sono fica de pé $\implies$ seno") e horizontal ("quem tem sono fica deitado $\implies$ cosseno") é clássica e infalível.
- **Como eu explicaria**:
  - Para os sinais nos 4 quadrantes, ensinaria a regra da palavra mnemônica "SETAC":
    - **S**eno: positivo em cima (1º e 2º quadrantes);
    - **C**osseno: positivo à direita (1º e 4º quadrantes);
    - **T**angente: positiva nos quadrantes ímpares (1º e 3º, onde seno e cosseno têm o mesmo sinal).
  - Para redução ao 1º quadrante, a regra do "Falta ou Passa de $180^\circ$ e $360^\circ$":
    - 2º Quadrante: quanto FALTA para $180^\circ$? Ex.: $150^\circ \to$ faltam $30^\circ$ ($\sin 150^\circ = \sin 30^\circ$, $\cos 150^\circ = -\cos 30^\circ$).
    - 3º Quadrante: quanto PASSOU de $180^\circ$? Ex.: $210^\circ \to$ passou $30^\circ$ ($\sin 210^\circ = -\sin 30^\circ$, $\cos 210^\circ = -\cos 30^\circ$).
    - 4º Quadrante: quanto FALTA para $360^\circ$? Ex.: $330^\circ \to$ faltam $30^\circ$ ($\sin 330^\circ = -\sin 30^\circ$, $\cos 330^\circ = \cos 30^\circ$).
    *O aluno reduz qualquer ângulo em 1 segundo sem decorar fórmulas!*
  - Referências: OBMEP Portal da Matemática (Círculo Trigonométrico e Redução ao Primeiro Quadrante); IMPA (*Trigonometria e Números Complexos*); Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 4 questões comentadas detalhadamente.
- **Sugestão de ação**: MANTER (com conversão para KaTeX).

### Lei dos Senos e Lei dos Cossenos — `matematica/leis-senos-cossenos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. A Lei dos Senos com o diâmetro circunscrito ($\frac{a}{\sin \hat{A}} = \frac{b}{\sin \hat{B}} = \frac{c}{\sin \hat{C}} = 2R$) e a Lei dos Cossenos ($a^2 = b^2 + c^2 - 2bc \cos \hat{A}$) estão impecáveis.
- **Lacunas**:
  1. Classificação do triângulo pelo sinal do cosseno na Lei dos Cossenos:
     - Se $a^2 < b^2 + c^2 \implies \cos \hat{A} > 0 \implies$ triângulo ACUTÂNGULO;
     - Se $a^2 = b^2 + c^2 \implies \cos \hat{A} = 0 \implies$ triângulo RETÂNGULO (Pitágoras puro);
     - Se $a^2 > b^2 + c^2 \implies \cos \hat{A} < 0 \implies$ triângulo OBTUSÂNGULO (sendo $a$ o maior lado).
  2. O caso do cosseno de ângulo obtuso na Lei dos Cossenos: frisar o alerta de que para ângulo obtuso ($90^\circ < \hat{A} < 180^\circ$), $\cos \hat{A}$ é NEGATIVO, logo o termo $-2bc \cos \hat{A}$ vira POSITIVO ($+2bc |\cos \hat{A}|$), aumentando a hipotenusa.
- **Didática**: A regra prática de quando usar cada lei em uma questão de prova é um dos pontos altos da seção.
- **Como eu explicaria**:
  - Ensinaria o "Radar da Escolha da Lei":
    - *Viu 2 ângulos e 1 lado (ou perguntou o raio do círculo circunscrito)?* $\implies$ Use **LEI DOS SENOS** (pareie lados com seus ângulos opostos).
    - *Viu 3 lados e 1 ângulo (ou 2 lados abraçando um ângulo para achar o terceiro)?* $\implies$ Use **LEI DOS COSSENOS** (é o Pitágoras corrigido pelo termo $-2bc \cos \hat{A}$).
  - Referências: OBMEP Portal da Matemática (Lei dos Senos e Lei dos Cossenos); IMPA; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 3 questões comentadas.
- **Sugestão de ação**: MANTER (com inserção do critério de classificação de triângulos por $a^2$ vs $b^2+c^2$).

### Identidades trigonométricas fundamentais e transformações de arcos — `matematica/identidades-trigonometricas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. A relação fundamental $\sin^2 x + \cos^2 x = 1$, as identidades derivadas $\sec^2 x = 1 + \tan^2 x$ e $\csc^2 x = 1 + \cot^2 x$, as fórmulas de adição e subtração de arcos (seno, cosseno e tangente da soma e da diferença) e as fórmulas do arco duplo ($\sin 2x = 2\sin x \cos x$, $\cos 2x = \cos^2 x - \sin^2 x$) estão exatas.
- **Lacunas**:
  1. Fórmulas de Transformação em Produto (Fórmulas de Prostaférese): faltam as clássicas transformações de soma e diferença em produto:
     $$\sin p + \sin q = 2 \sin\frac{p+q}{2} \cos\frac{p-q}{2}$$
     $$\cos p + \cos q = 2 \cos\frac{p+q}{2} \cos\frac{p-q}{2}$$
     $$\cos p - \cos q = -2 \sin\frac{p+q}{2} \sin\frac{p-q}{2}$$
     indispensáveis para resolver equações trigonométricas da forma $\sin 5x + \sin 3x = 0$ igualando fatores a zero.
  2. Fórmulas do Arco Metade: $\sin^2(x/2) = \frac{1 - \cos x}{2}$ e $\cos^2(x/2) = \frac{1 + \cos x}{2}$.
- **Didática**: A memorização do seno e cosseno da soma por meio dos versos da "Canção do Exílio" de Gonçalves Dias ("Minha terra tem palmeiras, onde canta o Sabiá: seno A cosseno B, seno B cosseno A...") é pedagógica e inesquecível.
- **Como eu explicaria**:
  - Para o cosseno da soma: *"O cosseno é do contra e egoísta! Ele junta cosseno com cosseno, seno com seno, e troca o sinal: $\cos(a + b) = \cos a \cos b - \sin a \sin b$ (Coça-coça, senta-senta, com sinal invertido!)"*.
  - Para a tangente da soma: *"Tem gente que ama, tem gente que beija; hum, tem gente que ama e beija: $\tan(a+b) = \frac{\tan a + \tan b}{1 - \tan a \tan b}$"*.
  - Referências: IMPA (*Trigonometria e Números Complexos*); OBMEP Portal da Matemática; OpenStax.
- **Forma**: Não usa KaTeX ($). Notação toda com unicode.
- **Fixação**: 5 questões de concursos públicos comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar as fórmulas de Prostaférese e arco metade e migrar para KaTeX).

### Equações trigonométricas fundamentais — `matematica/equacoes-trigonometricas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. As famílias de soluções das três equações fundamentais:
  - $\sin x = \sin \alpha \implies x = \alpha + 2k\pi \text{ ou } x = \pi - \alpha + 2k\pi$;
  - $\cos x = \cos \alpha \implies x = \pm \alpha + 2k\pi$;
  - $\tan x = \tan \alpha \implies x = \alpha + k\pi$;
  e a resolução de equações quadráticas em $\sin x$ ou $\cos x$ por mudança de variável ($y = \sin x$) com posterior teste de validade no intervalo $[-1, 1]$ estão impecáveis.
- **Lacunas**:
  1. Equações lineares da forma $a \sin x + b \cos x = c$: falta demonstrar o método clássico do ângulo auxiliar (dividir toda a equação por $\sqrt{a^2 + b^2}$, transformando o primeiro membro em $\sin(x + \theta)$), frequentemente cobrado em certames militares de nível médio.
- **Didática**: Muito boa. A representação geométrica dos arcos correspondentes no ciclo trigonométrico para ler visualmente as soluções antes de escrever as expressões com o parâmetro inteiro $k \in \mathbb{Z}$ evita confusões com múltiplos giros.
- **Como eu explicaria**:
  - Ensinaria o protocolo de 2 etapas para equações em intervalo restrito (ex.: em $[0, 2\pi)$):
    1. Ache as soluções imediatas na primeira volta do ciclo olhando para as projeções dos eixos;
    2. Liste as raízes em ordem crescente. Se a questão pedir a "soma de todas as raízes", quase sempre as raízes são simétricas e a soma resulta em um múltiplo limpo de $\pi$ (ex.: $\pi$, $2\pi$, $3\pi$), permitindo conferência imediata.
  - Referências: OBMEP Portal da Matemática (Equações Trigonométricas); IMPA; OpenStax.
- **Forma**: Não usa KaTeX.
- **Fixação**: 4 questões comentadas.
- **Sugestão de ação**: MANTER (com inclusão do método do ângulo auxiliar para $a \sin x + b \cos x = c$).

### Inequações trigonométricas — `matematica/inequacoes-trigonometricas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. A identificação das regiões no ciclo trigonométrico para $\sin x > k$, $\cos x < k$ e a escrita do conjunto solução em intervalos radianos com o período $2k\pi$ estão corretas.
- **Lacunas**:
  1. Inequações que atravessam a origem dos arcos ($0$ rad): falta detalhar o cuidado imperativo na escrita da solução para intervalos como $\cos x \ge 1/2$ na primeira volta $[0, 2\pi)$. O aluno desavisado tende a escrever incorretamente $[-\pi/3, \pi/3]$, esquecendo que o intervalo padrão de concurso é $[0, 2\pi)$, devendo ser expresso como a união de dois intervalos disjuntos: $[0, \pi/3] \cup [5\pi/3, 2\pi)$.
- **Didática**: O passo a passo gráfico traçando a reta vertical ou horizontal de corte no ciclo e destacando o arco correspondente no sentido anti-horário é muito claro.
- **Como eu explicaria**:
  - Ensinaria o "Protocolo Anti-Horário Obrigatório":
    - O ciclo trigonométrico é uma pista de atletismo que só corre no sentido anti-horário!
    - Ao marcar um arco solução $[A, B]$, o ponto $A$ é sempre o ponto de partida e $B$ o ponto de chegada andando no sentido anti-horário. Se você cruzar a linha de chegada dos $0^\circ / 360^\circ$, fatie a resposta em dois pedaços: da largada até $2\pi$, e do $0$ até a chegada.
  - Referências: IMPA (*Trigonometria e Números Complexos*); OBMEP Portal da Matemática; OpenStax.
- **Forma**: Não usa KaTeX ($). Notação toda com unicode (`≤`, `≥`, `π`).
- **Fixação**: 4 questões comentadas.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar o alerta de travessia do zero na primeira volta e migrar para KaTeX).

### Funções trigonométricas: seno, cosseno e tangente — `matematica/funcoes-trigonometricas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Os gráficos de senoide, cossenoide e tangentoide, domínio, conjunto imagem ($[-1, 1]$ para seno e cosseno; $\mathbb{R}$ para tangente), período fundamental ($2\pi$ para seno/cosseno e $\pi$ para tangente), descontinuidades da tangente nos pontos $x = \frac{\pi}{2} + k\pi$ com assíntotas verticais e a análise minuciosa de cada parâmetro na função harmônica geral $f(x) = A + B \sin(C x + D)$ estão perfeitos.
- **Lacunas**:
  1. Paridade de funções trigonométricas: destacar que a função cosseno é PAR ($\cos(-x) = \cos x$, gráfico simétrico em relação ao eixo $y$), enquanto as funções seno e tangente são ÍMPARES ($\sin(-x) = -\sin x$ e $\tan(-x) = -\tan x$, gráficos simétricos em relação à origem).
- **Didática**: A dissecação gráfica dos parâmetros da onda $y = A + B \sin(C x + D)$ é magistral:
  - $A$: deslocamento vertical (altura da linha média da onda);
  - $B$: amplitude da oscilação (imagem vai de $A - |B|$ até $A + |B|$);
  - $C$: modula a frequência e altera o período: $T = \frac{2\pi}{|C|}$;
  - $D$: deslocamento horizontal de fase (avança ou atrasa o início da onda por $-D/C$).
- **Como eu explicaria**:
  - Para encontrar o período em qualquer questão de prova sem pensar:
    $$T = \frac{2\pi}{\text{número que está colado no } x}$$
    Exemplo: $f(x) = 5 - 3 \cos(4x + 1) \implies$ o número colado no $x$ é 4. O período é $T = \frac{2\pi}{4} = \frac{\pi}{2}$. A amplitude é 3. A linha média é 5. A imagem vai de $5 - 3 = 2$ até $5 + 3 = 8$. Questão inteira resolvida em 5 segundos apenas inspecionando os números!
  - Referências: Stewart (*Cálculo*, Vol. 1 - Modelos Matemáticos e Ondas); OpenStax *Precalculus*; Khan Academy.
- **Forma**: Não usa KaTeX.
- **Fixação**: 5 questões de alto nível comentadas alternativa a alternativa.
- **Sugestão de ação**: MANTER (com adição da paridade das funções trigonométricas e conversão completa para KaTeX).

---

## Entre seções
- A disciplina de Matemática no acervo MentorIA exibe uma arquitetura pedagógica robusta, consistente e de notável rigor conceitual, organizada em 11 temas que cobrem com fidelidade a matriz programática do CFO BM e dos concursos militares e de segurança pública.
- A progressão cognitiva recomendada para o aluno percorre a seguinte jornada:
  1. *Fundamentos Aritméticos e Numéricos (Temas 1 e 5)*: Consolidação dos conjuntos numéricos ($\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{I}, \mathbb{R}$), operações fundamentais com restos, divisibilidade, frações, dízimas e potenciação, ancorando a precisão operatória e o domínio das unidades de medida do Sistema Internacional;
  2. *Álgebra e Proporcionalidade (Temas 2, 3 e 4)*: Transição do raciocínio aritmético para o algébrico (produtos notáveis, fatoração, equações e sistemas lineares), operando com razão, proporção, regra de três composta pelo método dos operários, porcentagens sucessivas e modelagem em matemática financeira (juros simples e compostos);
  3. *Teoria de Funções e Progressões (Temas 6 e 7)*: Estudo relacional e funcional (domínio, imagem, composição, inversa), aprofundamento das famílias afim, quadrática, exponencial e logarítmica, integradas ao estudo discreto de sequências numéricas (PA e PG);
  4. *Geometrias e Trigonometria (Temas 8, 9, 10 e 11)*: Fechamento espacial do aprendizado, partindo dos axiomas da geometria euclidiana plana (triângulos retângulos, semelhança, Tales, polígonos e círculos), expandindo para a terceira dimensão (prismas, pirâmides, corpos redondos e sólidos inscritos), associando a álgebra analítica de pontos, retas e circunferências no plano cartesiano, e coroando a formação com a trigonometria no triângulo, ciclo e funções harmônicas.
- As conexões conceituais entre seções vizinhas são fluidas. Recomenda-se, prioritariamente, a migração global da tipografia matemática de unicode para KaTeX formal ($...$), garantindo harmonia visual e acabamento editorial profissional em todo o acervo.

---

## Fontes consultadas
1. **IMPA (Instituto de Matemática Pura e Aplicada)**: Coleção do Professor de Matemática (Elon Lages Lima: *Meu Professor de Matemática*, *A Matemática do Ensino Médio* Volumes 1, 2 e 3, *Geometria Euclidiana Plana*, *Trigonometria e Números Complexos*). Rio de Janeiro: SBM/IMPA.
2. **OBMEP (Portal da Matemática)**: Módulos de Ensino Fundamental e Médio (Conjuntos, Aritmética dos Inteiros, Frações, Álgebra Elementar, Funções, Progressões, Geometria Plana e Espacial, Trigonometria). Disponível em: <https://portaldaobmep.impa.br>.
3. **OpenStax — Rice University**: *Prealgebra 2e*, *Elementary Algebra 2e*, *College Algebra 2e*, *Algebra and Trigonometry 2e*, *Precalculus 2e*, *Calculus Volume 1*. OpenStax CNX. Disponível em: <https://openstax.org/subjects/math>.
4. **Khan Academy**: Cursos de Aritmética, Pré-Álgebra, Álgebra 1 e 2, Geometria e Trigonometria. Disponível em: <https://pt.khanacademy.org/math>.
5. **INMETRO**: *Quadro Geral de Unidades de Medida* — Sistema Internacional de Unidades (SI). 1ª ed. brasileira, 2021. Disponível em: <http://www.inmetro.gov.br>.
6. **Stewart, James**: *Cálculo — Volume 1*. 8ª ed. São Paulo: Cengage Learning, 2016.
7. **Assaf Neto, Alexandre**: *Matemática Financeira e suas Aplicações*. 14ª ed. São Paulo: Atlas, 2019.
8. **Samanez, Carlos Patricio**: *Matemática Financeira*. 5ª ed. São Paulo: Pearson Prentice Hall, 2010.
9. **Iezzi, Gelson et al.**: *Fundamentos de Matemática Elementar* (Volumes 1 a 11). São Paulo: Atual Editora.
10. **Bancas Examinadoras Oficiais**: Provas anteriores e cadernos de questões de concursos militares e de segurança pública (Instituto AOCP, Cebraspe, FGV, Vunesp, IBFC e Fundação Cesgranrio).
