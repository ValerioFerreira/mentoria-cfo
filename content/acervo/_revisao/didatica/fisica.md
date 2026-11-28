# Física — auditoria didática (2026-11-27)

## Visão geral
- seções lidas: 41/41 · nota média: 4.54 · seções com erro de conteúdo conceitual: 0 · com descompasso em fixação: 3 · com lacunas/ajustes: 18 · seções nota 5: 23 · nota 4: 17 · nota 3: 1
- A disciplina de Física no acervo MentorIA conta com 41 seções de conhecimento organizadas em 9 grandes temas alinhados rigorosamente à matriz do CFO BM e dos principais concursos militares e vestibulares de alto rendimento: Fundamentos (Grandezas e Vetores), Cinemática, Dinâmica (Leis de Newton, Energia e Colisões), Estática e Hidrostática, Termologia e Termodinâmica, Ondulatória e Óptica Ondulatória, Óptica Geométrica, Eletricidade e Magnetismo, e Tópicos Complementares.
- Os pontos fortes do acervo são notáveis: rigor conceitual absoluto nas formulações teóricas (zero erros conceituais nos textos base), excelente encadeamento lógico nos mapas de seção (diagramas Mermaid), quadros funcionais de pegadinhas clássicas de bancas examinadoras, contextualização operacional rica voltada para a rotina do Corpo de Bombeiros e baterias de fixação com resolução alternativa por alternativa.
- Principais oportunidades de intervenção e prioridades identificadas na auditoria:
  1. **Fixação em Mega-Seções e Mínimo Regulamentar:** As seções `optica-geometrica-espelhos-refracao-lentes-instrumentos` (6.455 palavras) e `dinamica-nao-inercial-clima-eletricidade-universo` (6.749 palavras) possuem apenas 3 questões cada, deixando temas nucleares do edital sem cobertura de fixação (a régua exige de 8 a 10 questões para essa extensão). Outras 15 seções possuem apenas 2 questões e precisam receber +1 questão para atingir o mínimo regulamentar de 3 questões.
  2. **Descompasso Temático em Questões de Fixação:** Identificaram-se 3 casos de questões com problemas críticos no banco: 1) em `conceitos-fundamentais-cinematica-escalar`, a questão `tec_1407963` exige derivadas de polinômio de 4º grau de nível superior de engenharia e a `tec_2627336` possui erro material no enunciado da banca; 2) em `queda-livre-lancamentos-verticais-vacuo`, a questão `tec_3555318` trata da aceleração de um carro em pista horizontal; 3) em `lancamento-obliquo`, a questão `tec_1387526` trata de lançamento puramente vertical.
  3. **Lacuna Teórica em Eletromagnetismo:** A seção `imas-magnetismo-terrestre-campo-magnetico-corrente` precisa receber o tópico teórico da Força Magnética de Lorentz e Força sobre Condutores, que é cobrado na sua própria fixação (`tec_2562425`) mas não constava no corpo do texto.
  4. **Padronização Tipográfica KaTeX:** Conversão progressiva das fórmulas matemáticas em texto simples/unicode para a notação formal KaTeX/LaTeX nos tópicos de Fundamentos e Óptica.
- No plano didático geral, a disciplina de Física opera em patamar de grande solidez, com 56% das seções em nível de excelência máxima (Nota 5) e 41% em nível ótimo (Nota 4). Formulou-se uma proposta didática aprofundada ("Como eu explicaria") para cada uma das 41 seções com suporte na literatura aberta de referência internacional (OpenStax, Khan Academy, USP, IFSC, Halliday).

## Grandezas, unidades e vetores (fisica/fundamentos)

### Grandezas Físicas, Dimensões e Unidades — `fisica/grandezas-fisicas-dimensoes-unidades`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 87)
- **Erros de conteúdo**: Nenhum. As 7 unidades de base do SI (metro, quilograma, segundo, ampere, kelvin, mol, candela), as definições de grandezas derivadas, as regras de algarismos significativos e o critério de corte da ordem de grandeza pela média geométrica $\sqrt{10} \approx 3,16$ estão corretos.
- **Lacunas**:
  1. O edital vincula expressamente o item `geral:1.6` (Grandezas vetoriais e escalares), mas a seção quase não diferencia grandezas escalares de vetoriais, transferindo toda a carga conceitual para a seção subsequente `estudo-vetores`. É fundamental que a definição conceitual preliminar (módulo + unidade vs módulo + unidade + direção + sentido) conste logo aqui.
  2. Falta abordar a ambiguidade metrológica dos zeros à direita em números inteiros sem vírgula (ex.: uma medida de 1.500 m pode ter 2, 3 ou 4 algarismos significativos), ressaltando que a única forma inequívoca de expressar a exatidão instrumental é a notação científica ($1,5 \times 10^3\text{ m}$ vs $1,500 \times 10^3\text{ m}$).
  3. Ausência de um exemplo de determinação da dimensão de constantes físicas (como a constante da gravitação $G$ ou constante eletrostática $k$).
- **Didática**: A apresentação é clara, mas excessivamente descritiva no tópico de ordem de grandeza. Falta a representação visual da reta logarítmica para justificar intuitivamente por que o corte é feito em $3,16$ e não no arredondamento aritmético tradicional de $5,0$.
- **Como eu explicaria**:
  - Explicaria a ordem de grandeza com a metáfora da "Régua Logarítmica de Potências": em uma régua onde as marcas são $10^0 = 1$, $10^1 = 10$, $10^2 = 100$, o ponto físico médio no espaço entre 1 e 10 é a média geométrica $\sqrt{1 \times 10} = \sqrt{10} \approx 3,162$ (pois $\log_{10}(3,162) = 0,5$). Logo, qualquer valor menor que $3,16$ está na primeira metade da década (mais perto de $10^0$), e acima de $3,16$ já passou do ponto médio (mais perto de $10^1$).
  - No exemplo de análise dimensional, incluir a determinação da constante gravitacional universal $G$ a partir da Lei de Newton $F = G \frac{M m}{d^2} \implies [G] = \frac{[F][d^2]}{[M^2]} = \frac{(M L T^{-2})(L^2)}{M^2} = M^{-1} L^3 T^{-2}$, que é uma das questões mais clássicas de bancas de concurso militar.
  - Referências: OpenStax University Physics Vol 1 (Capítulo 1: *Units and Measurement* - seções 1.3 *Significant Figures* e 1.4 *Dimensional Analysis*); Halliday, Resnick, Walker (Mecânica, Cap. 1); IFSC/USP (Roteiros de Laboratório de Física Geral).
- **Forma**: Regular. O texto recorre quase exclusivamente a caracteres unicode simples (`N = x·10ʸ`, `[G] = M^a · L^b · T^c`, `1 <= x < 10`) em vez da formatação KaTeX recomendada pelo padrão editorial da plataforma (`$N = x \cdot 10^y$`, com $1 \le x < 10$). Recomenda-se converter as expressões para LaTeX para manter uniformidade visual nos PDFs e telas.
- **Fixação**: Contém apenas 2 questões (aviso no validador, que estipula entre 3 e 10 questões, na razão de 1 a cada 800 palavras). Os comentários das duas questões existentes são exemplares e dissecam todas as alternativas. Necessário adicionar 1 a 2 questões para suprir o mínimo regulamentar.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar a conceituação básica escalar vs vetorial, exemplo dimensional de constante física, conversão KaTeX e +1 questão na fixação).

### Estudo dos Vetores — `fisica/estudo-vetores`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. As regras do paralelogramo e do polígono, a dedução do módulo da resultante analítica via lei dos cossenos com sinal positivo ($R^2 = A^2 + B^2 + 2AB\cos\theta$), a diferença vetorial com sinal negativo ($D^2 = A^2 + B^2 - 2AB\cos\theta$), e a decomposição ortogonal estão impecáveis.
- **Lacunas**:
  1. A decomposição vetorial foca em $F_x$ e $F_y$, mas não menciona a notação canônica de versores unitários cartesianos ($\hat{i}, \hat{j}$ ou $\vec{i}, \vec{j}$), que aparece frequentemente em enunciados contemporâneos de concursos policiais e militares.
  2. Poderia haver uma breve conexão com o produto escalar e vetorial (apenas menção qualitativa para preparar o terreno de Trabalho mecânico $\vec{F} \cdot \vec{d}$ e Torque $\vec{r} \times \vec{F}$).
- **Didática**: Excelente. O mnemônico *"com o ângulo = cosseno, sem o ângulo = seno"* é perfeito para o candidato não errar a projeção em rampas e planos inclinados. O quadro resolvido de forças ortogonais e a explicação do polígono fechado gerando resultante nula são didaticamente claros.
- **Como eu explicaria**: Manteria a estrutura atual, que já é excelente, introduzindo apenas um diagrama cartesiano interativo dos versores $\vec{v} = v_x \hat{i} + v_y \hat{j}$ com a intuição: *"o versor $\hat{i}$ é apenas um carimbo que diz 'ande no eixo x' e o versor $\hat{j}$ diz 'ande no eixo y'"*. Referências: Khan Academy (Vetores e Escalares), OpenStax University Physics Vol 1 (Capítulo 2: *Vectors*).
- **Forma**: Ótima estruturação com Mermaid e quadros de alerta. Padronizar as fórmulas para KaTeX com setas de vetor ($\vec{R}, \vec{F}_1, \vec{F}_2$).
- **Fixação**: 2 questões comentadas com alto rigor analítico. Deve receber mais 1 questão para atender à régua de validação (mínimo de 3 questões).
- **Sugestão de ação**: AJUSTES PONTUAIS (KaTeX nos vetores, notação básica de versores e +1 questão na fixação).

## Cinemática (fisica/cinematica)

### Conceitos Fundamentais da Cinemática Escalar — `fisica/conceitos-fundamentais-cinematica-escalar`
- Nota: 4 · Prioridade: ALTA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum na teoria conceitual. Conceitos de referencial, relatividade do repouso/movimento, ponto material vs corpo extenso, instante vs intervalo de tempo, deslocamento escalar ($\Delta s$) vs distância percorrida ($d$) e velocidade escalar média são explicados com correção técnica.
- **Lacunas**:
  1. No tratamento de velocidade instantânea, menciona-se que é o limite de $\Delta s / \Delta t$ quando $\Delta t \to 0$, mas sem esclarecer visualmente o significado geométrico da velocidade instantânea como a inclinação (coeficiente angular) da reta tangente à curva no gráfico $s \times t$.
  2. Falta alertar sobre a armadilha clássica da média harmônica: quando um móvel percorre duas metades iguais de distância com velocidades $v_1$ e $v_2$, a velocidade média NÃO é a média aritmética $\frac{v_1 + v_2}{2}$, mas sim a média harmônica $v_m = \frac{2 v_1 v_2}{v_1 + v_2}$.
- **Didática**: Muito boa. Os exemplos de cálculo de velocidade média com viaturas e rodovias são bem contextualizados.
- **Como eu explicaria**:
  - Para a diferença entre deslocamento ($\Delta s = s_{final} - s_{inicial}$) e distância percorrida ($d = \sum |\Delta s_i|$), usaria a analogia do hodômetro vs GPS: *"O hodômetro do painel é fofoqueiro: mede cada metro andado, mesmo que você dê voltas e retorne à garagem ($d > 0$). O GPS do deslocamento só quer saber de onde você saiu e onde você parou: se você deu a volta na cidade e estacionou na mesma vaga, $\Delta s = 0$!"*.
  - Deduziria a fórmula $v_m = \frac{2 v_1 v_2}{v_1 + v_2}$ passo a passo para o caso de metades iguais de distância, contrastando com o caso de tempos iguais ($v_m = \frac{v_1 + v_2}{2}$).
  - Referências: OpenStax University Physics Vol 1 (Capítulo 3: *Motion Along a Straight Line*); Khan Academy (Posição, Deslocamento e Velocidade Média).
- **Forma**: Boa estrutura com Mermaid e tabelas. Necessário padronizar a notação para KaTeX ($v_m = \frac{\Delta s}{\Delta t}$).
- **Fixação**: 3 questões. Duas observações críticas:
  - A questão `tec_1407963` exige derivação de polinômio de 4º grau ($X = 5t^4 - 4t^3 + 2t^2 + 6t - 15$), exigindo cálculo diferencial ($v = dX/dt, a = dv/dt$), inadequada para concurso de nível médio/CFO BM. Deve ser descartada/substituída por questão de cinemática escalar algébrica.
  - A questão `tec_2627336` possui erro material no enunciado da banca ($s(x) = 80s + 10$ em vez de $s(t) = 80t + 10$), o que viola a diretriz de exclusão de enunciados viciados.
- **Sugestão de ação**: AJUSTES PONTUAIS (substituição das duas questões inadequadas da fixação, adição da intuição geométrica da reta tangente e dedução da velocidade média em trechos iguais).

### Movimento Retilíneo e Uniforme (MRU) — `fisica/movimento-retilineo-uniforme-mru`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Propriedades do MRU (velocidade escalar constante e não nula, aceleração nula, deslocamentos iguais em tempos iguais), função horária $s = s_0 + v t$, critérios de progressivo ($v > 0$) e retrógrado ($v < 0$) e encontro/ultrapassagem estão perfeitamente corretos.
- **Lacunas**:
  1. Ultrapassagem de corpos extensos: a fórmula $d_{total} = L_1 + L_2$ está correta, mas falta explicar a ultrapassagem completa de um trem por uma ponte/túnel ($d_{total} = L_{trem} + L_{ponte}$), que é uma das variantes mais repetidas em vestibulares e concursos.
  2. Não explora explicitamente a velocidade relativa para problemas de encontro ($v_{rel} = v_A + v_B$ para sentidos opostos; $v_{rel} = |v_A - v_B|$ para mesmo sentido), preferindo apenas o método de igualação de posições horárias ($s_A = s_B$).
- **Didática**: A seção é clara e fluida. O exemplo resolvido de duas viaturas em sentidos opostos é ótimo.
- **Como eu explicaria**:
  - Apresentaria a resolução pelo Método Duplo: 1) Método Analítico Tradicional ($s_A(t) = s_B(t)$); 2) Método do Referencial Relativo (imobiliza o móvel B e faz o móvel A se aproximar com velocidade relativa $v_{rel} = v_A + v_B$, calculando $t = \frac{\Delta s_{rel}}{v_{rel}}$ em uma única linha de conta). Ensinar o método relativo economiza até 80% do tempo de resolução na prova.
  - Referências: Halliday & Resnick Vol 1; Sears & Zemansky (Física I); OpenStax Physics (Uniform Motion).
- **Forma**: Impecável. Bons quadros de destaque e Mermaid.
- **Fixação**: 4 questões equilibradas e com comentários detalhados. Gabaritos exatos.
- **Sugestão de ação**: MANTER (com acréscimo opcional do método da velocidade relativa).

### MRUV: Conceito, Aceleração e Equação da Velocidade — `fisica/mruv-conceito-aceleracao-equacao-velocidade`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Aceleração escalar média ($a_m = \Delta v / \Delta t$), distinção entre movimento acelerado ($|v|$ aumenta, $v$ e $a$ com mesmo sinal) e retardado ($|v|$ diminui, $v$ e $a$ com sinais opostos) e equação da velocidade ($v = v_0 + a t$) apresentados com absoluto rigor.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O quadro `[!pegadinha]` sobre *"aceleração negativa não significa movimento retardado"* é excelente e desmonta uma das maiores causas de erro dos candidatos. A tabela cruzada combinando $v > 0 / v < 0$ com $a > 0 / a < 0$ é muito didática.
- **Como eu explicaria**: Manteria a abordagem atual, reforçando a regra mnemônica do produto dos sinais:
  - $v \cdot a > 0 \implies$ ACELERADO (força empurra a favor da marcha; ganha rapidez).
  - $v \cdot a < 0 \implies$ RETARDADO (força freia contra a marcha; perde rapidez).
  - $v = 0$ e $a \ne 0 \implies$ PONTO DE INVERSÃO DE SENTIDO.
  - Referências: OpenStax (Acceleration); UFRGS (Física Básica - Cinemática Unidimensional).
- **Forma**: Excelente. Equações e alertas bem destacados.
- **Fixação**: 3 questões precisas com comentários detalhados e gabaritos corretos.
- **Sugestão de ação**: MANTER.

### MRUV: Equação Horária do Espaço, Torricelli e Gráficos — `fisica/mruv-equacao-horaria-espaco-torricelli-graficos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Dedução gráfica da equação horária $s = s_0 + v_0 t + \frac{1}{2} a t^2$, Equação de Torricelli ($v^2 = v_0^2 + 2 a \Delta s$), propriedades da área do gráfico $v \times t$ e inclinação da reta tangente estão corretos.
- **Lacunas**:
  1. Não explica como identificar o instante de inversão de sentido a partir do gráfico $s \times t$ (o vértice da parábola, onde a reta tangente é horizontal e $v = 0$).
  2. Falta a propriedade da área no gráfico aceleração versus tempo ($a \times t$), cuja área sob a curva fornece a variação de velocidade ($\text{Área} = \Delta v$).
- **Didática**: Muito boa. A dedução de Torricelli por eliminação do tempo é clara.
- **Como eu explicaria**:
  - Ensinaria o "Mapeamento Visual de Gráficos":
    - Gráfico $s \times t$: concavidade para cima $\implies a > 0$; concavidade para baixo $\implies a < 0$; vértice $\implies v = 0$ (parada instantânea e inversão de sentido).
    - Gráfico $v \times t$: inclinação (tangente) $\implies a$; área sob a curva $\implies \Delta s$.
    - Gráfico $a \times t$: área sob a curva $\implies \Delta v$.
  - Regra prática do "Quando usar Torricelli": *"O enunciado não deu o tempo e não pediu o tempo? Use Torricelli!"*.
  - Referências: Khan Academy (Gráficos do MRUV); Halliday & Resnick (Cinemática Gráfica).
- **Forma**: Boa. Converter fórmulas para KaTeX.
- **Fixação**: 2 questões comentadas (aviso de validação: deve conter no mínimo 3 questões para 1594 palavras). Adicionar 1 questão focada em leitura de gráficos do MRUV.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar regra da área no gráfico $a \times t$, identificação do vértice da parábola e +1 questão na fixação).

### Queda livre e lançamentos verticais no vácuo — `fisica/queda-livre-lancamentos-verticais-vacuo`
- Nota: 3 · Prioridade: ALTA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum na teoria física. Equações para aceleração da gravidade constante ($g \approx 9,8\text{ ou } 10\text{ m/s}^2$), simetria temporal da subida e descida ($t_{subida} = t_{descida} = v_0/g$), altura máxima ($H_{max} = v_0^2 / (2g)$) e velocidade de impacto no solo estão corretos.
- **Lacunas**:
  1. A subseção "Como a banca cobra este assunto" tem menos de 100 palavras (aviso do validador).
  2. Não aborda a proporção dos números ímpares de Galileu para a queda livre a partir do repouso: as distâncias percorridas em intervalos de tempos sucessivos e iguais ($\Delta t$) obedecem à sequência $1d, 3d, 5d, 7d \dots$, permitindo resolver questões de queda livre sem fazer nenhuma equação quadrática.
- **Didática**: A explicação da convenção de sinais (eixo vertical orientado para cima vs orientado para baixo) é fundamental e está presente, mas falta um quadro comparativo lado a lado dos dois referenciais.
- **Como eu explicaria**:
  - Apresentaria o "Bizu de Galileu dos Ímpares": se um corpo cai do repouso sob gravidade constante, no 1º segundo ele cai $d = \frac{1}{2}g(1)^2 = 5\text{ m}$; no 2º segundo ele cai $3d = 15\text{ m}$ (total 20 m); no 3º segundo cai $5d = 25\text{ m}$ (total 45 m); no 4º segundo cai $7d = 35\text{ m}$ (total 80 m). Essa progressão $1, 3, 5, 7 \dots$ resolve de cabeça problemas em que a banca pergunta a distância percorrida no enésimo segundo de queda.
  - Referências: OpenStax (Free Fall); USP (Física Experimental - Queda Livre e Galileu).
- **Forma**: Bom uso de quadros de destaque.
- **Fixação**: Apenas 2 questões. Problema crítico: a questão `tec_3555318` trata do movimento acelerado de um CARRO em pista horizontal, e não de queda livre ou lançamento vertical! Essa questão foi classificada incorretamente nesta seção e deve ser substituída por uma questão autêntica de lançamento vertical/queda livre.
- **Sugestão de ação**: REESCREVER PARTE (expandir "Como a banca cobra", incluir a Lei dos Ímpares de Galileu, substituir a questão do carro na fixação por questão de queda livre e adicionar +1 questão).

### Lançamento horizontal no vácuo — `fisica/lancamento-horizontal-vacuo`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. O Princípio da Independência dos Movimentos Simultâneos de Galileu é perfeitamente respeitado: movimento horizontal uniforme com velocidade constante ($v_x = v_0, x = v_0 t$) e movimento vertical em queda livre uniformemente acelerada ($v_y = g t, y = \frac{1}{2} g t^2$).
- **Lacunas**:
  1. A subseção "Como a banca cobra este assunto" é excessivamente curta (< 100 palavras).
  2. Falta detalhar o cálculo do vetor velocidade resultante no instante de impacto no solo: $v_{final} = \sqrt{v_x^2 + v_y^2}$ e o ângulo de impacto $\tan \theta = v_y / v_x$, tópico frequente em questões operacionais (como lançamento de cargas de alívio por aeronaves do CBM).
- **Didática**: A ênfase no fato de que o tempo de queda depende unicamente da altura ($t_q = \sqrt{2H/g}$) e não da velocidade horizontal de disparo é exemplar.
- **Como eu explicaria**:
  - Usaria o célebre experimento mental do "Tiro simultâneo": se uma bala for disparada horizontalmente por um fuzil e, exatamente no mesmo milissegundo e na mesma altura, outra bala idêntica for abandonada em queda livre, ambas atingirão o solo horizontal rigorosamente juntas! Porque a gravidade só atua no eixo $y$, e o eixo $x$ não atrasa nem adianta a atração gravitacional.
  - Ilustraria o cálculo da velocidade vetorial de impacto formando o triângulo retângulo com $v_x$ e $v_y$.
  - Referências: OpenStax (Projectile Motion); Sears & Zemansky Vol 1; Khan Academy (Lançamento de Projéteis).
- **Forma**: Boa estrutura.
- **Fixação**: 2 questões (aviso no validador). As duas questões existentes comentam com clareza o princípio de Galileu e o pensamento histórico de Aristóteles. É necessário adicionar +1 questão para atingir a cota mínima de 3 questões.
- **Sugestão de ação**: AJUSTES PONTUAIS (ampliar subseção final, incluir cálculo do vetor velocidade de impacto e adicionar +1 questão na fixação).

### Lançamento oblíquo — `fisica/lancamento-obliquo`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. As equações de decomposição ($v_{0x} = v_0 \cos\theta, v_{0y} = v_0 \sen\theta$), tempo total de voo ($T = \frac{2 v_0 \sen\theta}{g}$), altura máxima ($H = \frac{v_0^2 \sen^2\theta}{2g}$) e alcance horizontal ($A = \frac{v_0^2 \sen(2\theta)}{g}$) estão corretas.
- **Lacunas**:
  1. As subseções "Uma ideia antiga e a ideia moderna" e "Como a banca cobra este assunto" estão com menos de 100 palavras cada (avisos de validação).
  2. Não explora a relação direta e prática entre o alcance horizontal e a altura máxima para um mesmo lançamento: $A = \frac{4 H}{\tan \theta}$, uma das fórmulas mais poderosas para provas objetivas de concurso militar.
- **Didática**: O quadro de alerta desmontando o mito de que "a velocidade é nula no ponto mais alto" é perfeito: no ponto de ápice, anula-se apenas a componente vertical ($v_y = 0$), permanecendo a componente horizontal intacta ($v = v_x = v_0 \cos\theta$) e a aceleração gravitacional $g$ inalterada para baixo.
- **Como eu explicaria**:
  - Apresentaria a "Equação da Altura vs Alcance": $A \cdot \tan\theta = 4 H_{max}$. Para o ângulo de alcance máximo ($\theta = 45^\circ, \tan 45^\circ = 1$), tem-se imediatamente que $A_{max} = 4 H_{max}$. Isso economiza 3 etapas algébricas na prova do CFO BM.
  - Reforçaria a propriedade dos ângulos complementares: disparos com mesma velocidade inicial em ângulos cuja soma seja $90^\circ$ (como $30^\circ$ e $60^\circ$, ou $20^\circ$ e $70^\circ$) caem exatamente na mesma distância horizontal, mudando apenas o tempo de voo e a altura máxima atingida.
  - Referências: OpenStax University Physics Vol 1 (Capítulo 4: *Motion in Two and Three Dimensions*); Halliday & Resnick (Lançamento de Projéteis).
- **Forma**: Boa estruturação gráfica e quadros.
- **Fixação**: 4 questões. Atenção: a questão `tec_1387526` trata de lançamento estritamente vertical, e não de lançamento oblíquo. Deve ser remanejada para a seção de lançamento vertical, trazendo para cá uma questão de alcance oblíquo ou altura máxima bidimensional.
- **Sugestão de ação**: AJUSTES PONTUAIS (expandir as duas subseções curtas, incluir a relação $A = 4H/\tan\theta$ e ajustar a questão de fixação descontextualizada).

### Cinemática vetorial, movimento relativo e referenciais — `fisica/cinematica-vetorial-movimento-relativo-referenciais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. As distinções entre vetor deslocamento $\Delta \vec{r}$ e distância escalar percorrida, vetor velocidade média e aceleração vetorial (decomposta em aceleração tangencial $a_t = dv/dt$, que altera o módulo da velocidade, e aceleração centrípeta $a_{cp} = v^2/R$, que altera a direção do vetor velocidade) estão física e matematicamente impecáveis.
- **Lacunas**:
  1. A subseção "Como a banca cobra este assunto" tem menos de 100 palavras (aviso do validador).
  2. Poderia apresentar a travessia de barco em rio não apenas no caso perpendicular de menor tempo ($t = L / v_{barco}$), mas também no caso de travessia pelo menor trajeto (trajetória perpendicular às margens, onde o barco precisa apontar rio acima formando um ângulo $\sen \alpha = v_{rio} / v_{barco}$).
- **Didática**: Seção fantástica, riquíssima em exemplos concretos: perseguição em rodovia, cruzamento ortogonal de avenidas, travessia de barco contra a correnteza e a clássica inclinação visual dos pingos de chuva vistos do interior de um carro em movimento.
- **Como eu explicaria**: Manteria rigorosamente a estrutura didática atual, agregando apenas o contraste dos dois problemas clássicos de travessia de barco:
  - Caso 1: Travessia no Menor Tempo: barco aponta a $90^\circ$ para a margem oposta. O tempo depende apenas da largura e da velocidade própria do barco: $t_{min} = \frac{L}{v_{barco}}$. A correnteza apenas o arrasta rio abaixo ($\Delta x = v_{rio} \cdot t_{min}$).
  - Caso 2: Travessia no Menor Trajeto: barco quer chegar ao ponto exatamente oposto da outra margem sem ser arrastado. Deve apontar rio acima com $\sen\theta = \frac{v_{rio}}{v_{barco}}$, e sua velocidade resultante será $v_{res} = \sqrt{v_{barco}^2 - v_{rio}^2}$.
  - Referências: OpenStax (Relative Velocity); IFSC (Cinemática Vetorial e Movimento Relativo); Halliday Vol 1.
- **Forma**: Excelente formato, diagramas e quadros elucidativos.
- **Fixação**: 3 questões comentadas passo a passo com exatidão analítica.
- **Sugestão de ação**: MANTER (com expansão da subseção final e adição do caso de menor trajeto de travessia).

### Movimento circular uniforme, força centrípeta e transmissão de movimentos — `fisica/movimento-circular-uniforme-forca-centripeta-transmissao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. Grandezas angulares (período $T$, frequência $f = 1/T$, velocidade angular $\omega = 2\pi/T = 2\pi f$), velocidade linear periférica ($v = \omega R$), aceleração centrípeta ($a_{cp} = v^2/R = \omega^2 R$) e as duas modalidades de transmissão mecânica (acoplamento por correia/engrenagem vs acoplamento coaxial por mesmo eixo) estão corretas.
- **Lacunas**:
  1. Há uma sobreposição conceitual de temas: a seção intitula-se e aborda "força centrípeta" ($F_{cp} = m v^2 / R$), mas a Dinâmica das Leis de Newton só é formalmente introduzida no tema seguinte. O ideal é manter o foco na Cinemática Circular ($a_{cp}$) e na Transmissão de Movimentos, deixando a resultante centrípeta dinâmica para a seção própria `forca-atrito-resultante-centripeta`.
  2. A subseção final "Como a banca cobra este assunto" tem menos de 100 palavras.
  3. O validador emite aviso para o excesso de quadros (8 quadros), que fragmenta ligeiramente o fluxo de leitura contínua.
- **Didática**: Excelente visualização mecânica das marchas da bicicleta (coroa nos pedais ligada à catraca na roda traseira) e dos ponteiros do relógio ($\omega_{segundos} = \frac{2\pi}{60}\text{ rad/s}, \omega_{minutos} = \frac{2\pi}{3600}\text{ rad/s}, \omega_{horas} = \frac{2\pi}{43200}\text{ rad/s}$).
- **Como eu explicaria**:
  - Para a transmissão mecânica, usaria a chave mnemônica:
    - Transmissão Periférica (correia, corrente, contato de engrenagens denteadas): *pontos da borda andam juntos na mesma fita*, logo $v_A = v_B \implies \omega_A R_A = \omega_B R_B \implies f_A R_A = f_B R_B$. Quanto menor o raio da engrenagem, mais rápido ela gira!
    - Transmissão Coaxial (mesmo eixo, polias coladas): *giram coladas dando uma volta juntas*, logo $\omega_A = \omega_B$ e $f_A = f_B$. O ponto mais externo tem maior raio, logo desenvolve maior velocidade linear ($v = \omega R$).
  - Referências: OpenStax (Uniform Circular Motion); Halliday & Resnick Vol 1; USP e-Física (Movimento Circular e Transmissão).
- **Forma**: Muito boa, converter expressões para KaTeX.
- **Fixação**: 4 questões com excelente variedade conceitual e numérica. Comentários claros.
- **Sugestão de ação**: AJUSTES PONTUAIS (suavizar a fragmentação dos 8 quadros, harmonizar o escopo da força centrípeta com o tema de dinâmica e expandir a subseção final).

## Dinâmica, energia e quantidade de movimento (fisica/dinamica)

### Força e as três leis de Newton — `fisica/forca-tres-leis-newton`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. A conceituação de força como interação entre dois corpos, a Primeira Lei (Inércia e referenciais inerciais), a Segunda Lei ($ec{F}_R = m ec{a}$) e a Terceira Lei (Ação e Reação) estão apresentadas com precisão física e conceitual.
- **Lacunas**:
  1. As subseções "Resumo das três leis" e "Como a banca cobra este assunto" possuem menos de 100 palavras cada (avisos de validação).
  2. Falta explicitar que o Princípio Fundamental da Dinâmica, em sua forma original newtoniana mais geral, define força como a derivada temporal da quantidade de movimento ($ec{F} = rac{dec{p}}{dt}$), o que permite compreender corpos de massa variável (como foguetes ou caminhões-tanque vazando).
- **Didática**: Excelente. O quadro `[!pegadinha]` desmistificando a ideia de que "a inércia é uma força que empurra os passageiros para a frente numa freada" é de alto valor pedagógico (a inércia é a tendência passiva da matéria de manter sua velocidade vetorial constante).
- **Como eu explicaria**:
  - Para a Terceira Lei de Newton (Ação e Reação), consolidaria o "Quarteto de Ouro do Par Ação-Reação":
    1. Mesma intensidade ($|F_{A 	o B}| = |F_{B 	o A}|$).
    2. Mesma direção (mesma reta suporte).
    3. Sentidos opostos.
    4. Aplicadas em CORPOS DISTINTOS e de MESMA NATUREZA (portanto, NUNCA se anulam mutuamente!).
  - Exemplo clássico da Terra e da Maçã: a força que a Terra atrai a maçã tem exatamente o mesmo módulo da força que a maçã atrai a Terra; a maçã acelera visivelmente porque tem massa ínfima, enquanto a aceleração da Terra é indetectável ($a_{Terra} = F / M_{Terra} pprox 0$).
  - Referências: OpenStax University Physics Vol 1 (Capítulo 5: *Newton's Laws of Motion*); Halliday & Resnick (Mecânica, Caps. 5).
- **Forma**: Muito boa, quadros bem estruturados.
- **Fixação**: 4 questões com gabaritos corretos e justificativas detalhadas.
- **Sugestão de ação**: MANTER (com expansão das duas subseções curtas).

### Peso, normal, tração e força elástica — `fisica/peso-normal-tracao-forca-elastica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. Peso ($ec{P} = mec{g}$), Normal ($ec{N}$ como força de sustentação e compressão perpendicular à superfície), Tração ($ec{T}$ em cabos ideais inextensíveis e sem massa) e Força Elástica (Lei de Hooke $F_{el} = k x$) estão rigorosamente corretos.
- **Lacunas**:
  1. Apenas 2 questões na fixação (aviso de validação; o mínimo exigido é 3 questões).
  2. Subseções curtas (< 100 palavras: "Força normal", "Força elástica", "Como a banca cobra este assunto").
  3. Não demonstra o funcionamento do dinamômetro ideal e da balança de mola em elevadores acelerados (peso aparente: subindo acelerado $N = m(g + a)$; descendo acelerado $N = m(g - a)$; em queda livre $N = 0$, estado de imponderabilidade).
- **Didática**: O alerta de que a força Normal NÃO é o par de ação e reação do Peso é fundamental. O diagrama de forças para blocos conectados é muito didático.
- **Como eu explicaria**:
  - Explicaria o "Peso Aparente no Elevador" com a intuição da balança sob os pés:
    - Elevador sobe acelerando ou desce freando ($a$ para cima): o piso tem que empurrar mais forte para cima $\implies N = m(g + a) > P$ (sensação de peso aumentado).
    - Elevador desce acelerando ou sobe freando ($a$ para baixo): o piso 'foge' debaixo dos pés $\implies N = m(g - a) < P$ (sensação de flutuação).
    - Cabos rompidos (queda livre, $a = g$): $N = m(g - g) = 0$ (imponderabilidade total, flutua como no espaço).
  - Referências: Khan Academy (Força Normal e Tração); OpenStax (Applications of Newton's Laws); Sears & Zemansky.
- **Forma**: Boa, padronizar notação vetorial em KaTeX.
- **Fixação**: 2 questões. Necessário adicionar 1 a 2 questões sobre Leis de Hooke ou blocos conectados.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar o tópico de peso aparente no elevador, expandir subseções curtas e +1 questão na fixação).

### Força de atrito e resultante centrípeta — `fisica/forca-atrito-resultante-centripeta`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 96)
- **Erros de conteúdo**: Nenhum. Atrito estático variável ($0 \le f_{at,e} \le \mu_e N$), atrito cinético constante ($f_{at,c} = \mu_c N$), independência da área de contato macroscópica, plano inclinado com atrito e dinâmica em trajetórias curvas (lombada convexa, depressão côncava e curva plana horizontal) estão explicados com maestria.
- **Lacunas**:
  1. A subseção "Como a banca cobra este assunto" possui menos de 100 palavras.
  2. Falta a análise da curva inclinada com sobrelevação (pistas inclinadas com ângulo $	heta$ que dispensam atrito: $	an	heta = rac{v^2}{R g}$).
- **Didática**: Uma das melhores seções do acervo. Quatro exemplos resolvidos com passo a passo numérico completo (bloco na horizontal, plano inclinado, distância de frenagem de veículo e carro em curva plana).
- **Como eu explicaria**:
  - Para a distância de frenagem com rodas travadas vs freios ABS:
    - Com ABS: as rodas continuam girando sem travar, atuando o coeficiente estático $\mu_e$, que é maior $\implies a = \mu_e g \implies d_{parada} = rac{v^2}{2 \mu_e g}$ (frenagem mais curta e controle de direção).
    - Sem ABS (rodas travadas): o pneu escorrega no asfalto, atuando o coeficiente cinético $\mu_c < \mu_e \implies d_{parada} = rac{v^2}{2 \mu_c g}$ (frenagem mais longa e perda de dirigibilidade). Contextualização perfeita para a atuação operacional do Corpo de Bombeiros no resgate veicular.
  - Referências: OpenStax (Friction and Drag); Halliday & Resnick Vol 1; USP e-Física (Atrito e Dinâmica Curvilínea).
- **Forma**: Impecável.
- **Fixação**: 3 questões comentadas com alto nível analítico.
- **Sugestão de ação**: MANTER (com expansão da subseção final e menção a curvas sobrelevadas).

### Trabalho de uma força e teorema da energia cinética — `fisica/trabalho-forca-teorema-energia-cinetica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Definição escalar de trabalho ($W = ec{F} \cdot ec{d} = F d \cos	heta$), classificação em motor ($W > 0$), resistente ($W < 0$) e nulo ($W = 0$), cálculo de trabalho pela área do gráfico $F 	imes d$, trabalho de forças conservativas (peso $W_P = \pm m g h$, elástica $W_{el} = \pm rac{1}{2} k x^2$) e o Teorema da Energia Cinética ($W_{total} = \Delta E_c$) estão corretos.
- **Lacunas**: A subseção "Como a banca cobra este assunto" tem menos de 100 palavras.
- **Didática**: A separação entre forças conservativas (cujo trabalho independe da trajetória e é nulo em circuito fechado) e não conservativas (como atrito) é clara e didática.
- **Como eu explicaria**:
  - Enfatizaria o poder supremo do Teorema da Energia Cinética (TEC): *"O TEC é a 'marreta' da Mecânica: ele resolve em duas linhas problemas de velocidade que exigiriam integração de acelerações variáveis ou sistemas complexos de cinemática e forças"*.
  - Mostrar que uma força centrípeta nunca realiza trabalho ($W_{cp} = 0$), pois atua sempre a $90^\circ$ do deslocamento instantâneo ($\cos 90^\circ = 0$), o que garante que ela muda apenas a direção do vetor velocidade, jamais o seu módulo ou a energia cinética da partícula.
  - Referências: OpenStax University Physics Vol 1 (Capítulo 7: *Work and Kinetic Energy*); Khan Academy (Trabalho e Energia).
- **Forma**: Muito boa. Converter expressões para KaTeX.
- **Fixação**: 3 questões muito bem comentadas com gabaritos corretos.
- **Sugestão de ação**: MANTER.

### Potência, rendimento e conservação da energia mecânica — `fisica/potencia-rendimento-conservacao-energia-mecanica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Potência mecânica média ($P = W/\Delta t$) e instantânea ($P = F v \cos	heta$), rendimento ($\eta = P_{util}/P_{total}$), energia mecânica total ($E_m = E_c + E_{pot}$), sistemas conservativos ($\Delta E_m = 0$) e dissipativos ($W_{diss} = E_{m,final} - E_{m,inicial} < 0$) estão perfeitos.
- **Lacunas**: A subseção "Como a banca cobra este assunto" tem menos de 100 palavras.
- **Didática**: Seção rica em exemplos resolvidos concretos: potência de motor de elevador com rendimento, conservação de energia em plano inclinado sem atrito e cálculo da energia térmica dissipada por atrito em rampa.
- **Como eu explicaria**:
  - Destacaria a pegadinha clássica da unidade de energia:
    - Watt (W) = taxa de fluxo de energia (1 J/s) $\implies$ POTÊNCIA.
    - Quilowatt-hora (kWh) = potência $	imes$ tempo = $(10^3	ext{ W}) 	imes (3600	ext{ s}) = 3,6 	imes 10^6	ext{ J} = 3,6	ext{ MJ} \implies$ ENERGIA!
    - Essa confusão é responsável por mais de 40% dos erros na prova de física quando se cobram contas de luz ou consumo de equipamentos.
  - Referências: OpenStax (Potential Energy and Conservation of Energy); Halliday & Resnick Vol 1.
- **Forma**: Impecável.
- **Fixação**: 3 questões aplicadas com comentários precisos.
- **Sugestão de ação**: MANTER.

### Impulso, Momento Linear e Sistemas Isolados — `fisica/impulso-momento-linear-sistemas-isolados`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum na teoria clássica. Vetor impulso de força constante e variável ($ec{I} = ec{F} \Delta t = 	ext{Área}$), vetor momento linear ($ec{p} = m ec{v}$), Teorema do Impulso ($ec{I}_R = \Delta ec{p}$) e conservação do momento linear em sistemas isolados ($ec{F}_{ext} = 0 \implies ec{p}_{total} = 	ext{constante}$) explicados com precisão.
- **Lacunas**:
  1. A relação $E_c = rac{p^2}{2m}$ é citada, mas faltou explorar sua utilidade prática na resolução de desintegrações e disparos (arma de fogo recuando ou núcleo emitindo partícula).
  2. A fixação contém uma questão inadequada para o edital do CFO BM: a questão `tec_3140997` trata do momento linear de um FÓTON da mecânica quântica com constante de Planck ($p = h/\lambda$), um desvio temático de física moderna em seção de mecânica clássica. Deve ser substituída por uma questão de recuo ou teorema do impulso.
- **Didática**: A analogia do airbag do automóvel com o Teorema do Impulso é brilhante: para uma mesma variação de momento linear ($\Delta p$), aumentar o tempo de impacto ($\Delta t$) reduz drasticamente a força média aplicada sobre o corpo do ocupante ($F_{media} = rac{\Delta p}{\Delta t}$), salvando vidas.
- **Como eu explicaria**:
  - Para o problema do recuo de canhões ou armas de fogo: antes do disparo, o sistema está em repouso ($ec{p}_{inicial} = 0$). Após o tiro, $ec{p}_{projetil} + ec{p}_{arma} = 0 \implies m_{p} ec{v}_p = - M_{arma} ec{v}_{recuo}$. Como a massa da arma é muito maior que a da bala, a velocidade de recuo é pequena, mas a energia cinética divide-se na proporção inversa das massas: o projétil leva quase toda a energia mecânica do disparo!
  - Referências: OpenStax (Linear Momentum and Collisions); Khan Academy (Momento Linear e Impulso).
- **Forma**: Muito boa. Padronizar notação vetorial em KaTeX.
- **Fixação**: 4 questões. Recomenda-se substituir a questão de momento de fótons (`tec_3140997`) por uma de colisão ou impulso clássico.
- **Sugestão de ação**: AJUSTES PONTUAIS (substituir questão de física quântica na fixação e aprofundar exemplo de recuo).

### Colisões Mecânicas e Centro de Massa — `fisica/colisoes-mecanicas-centro-massa`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Coeficiente de restituição de Newton ($e = rac{v_{afastamento}}{v_{aproximacao}}$), classificação dos choques (elástico $e = 1$, parcialmente elástico $0 < e < 1$, perfeitamente inelástico $e = 0$), cálculo da perda de energia mecânica e velocidade do Centro de Massa ($V_{CM} = rac{p_{total}}{M_{total}}$) tratados com perfeição.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O quadro de alerta destacando que *"mesmo em choques inelásticos com enorme perda de energia mecânica, o momento linear total SEMPRE se conserva"* é cirúrgico para evitar pegadinhas de bancas.
- **Como eu explicaria**:
  - Ensinaria o "Teorema das Alturas de Rebote": quando uma esfera cai de uma altura $H_0$ sob o solo e sobe até uma altura $H_1$, o coeficiente de restituição é simplesmente a raiz quadrada da razão das alturas: $e = \sqrt{rac{H_1}{H_0}}$. E após $n$ quiques, a altura atingida é $H_n = e^{2n} H_0$. Essa fórmula resolve em 10 segundos questões longas de conservação e choques.
  - No choque perfeitamente inelástico, enfatizar que os corpos saem grudados ($v_{final} = V_{CM}$), correspondendo à perda máxima admissível de energia cinética.
  - Referências: OpenStax (Collisions in Multiple Dimensions); Halliday & Resnick (Colisões); UFRGS Física Geral.
- **Forma**: Excelente formato, diagramas claros.
- **Fixação**: 3 questões comentadas de forma exemplar.
- **Sugestão de ação**: MANTER (com adição da fórmula rápida $e = \sqrt{H_1/H_0}$).

## Estática, gravitação e hidrostática (fisica/estatica-gravitacao-fluidos)

### Estática do Ponto Material e Associação de Roldanas — `fisica/estatica-ponto-material-associacao-roldanas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. As condições de equilíbrio translacional do ponto material ($\sum ec{F} = 0$), os métodos analítico (decomposição ortogonal $\sum F_x = 0, \sum F_y = 0$) e geométrico (polígono de forças fechado / Teorema de Lamy), a distinção funcional entre polia fixa (sem ganho de força, apenas direciona o cabo) e polia móvel (divide a força por 2) e a fórmula da talha exponencial ($F = rac{P}{2^n}$) estão rigorosamente exatas.
- **Lacunas**:
  1. Apenas 2 questões na fixação (aviso de validação; régua exige no mínimo 3 questões para 991 palavras).
  2. Não aborda a associação de roldanas do tipo cadernal paralelo (moitão), em que polias fixas e móveis são montadas em dois blocos paralelos, cuja força potente obedece à relação $F = rac{P}{2N}$ (sendo $N$ o número de polias móveis do bloco móvel), dispositivo muito comum em guindastes e viaturas de socorro do CBM.
  3. Falta explicitar que o ganho de força na talha exponencial cobra seu preço no deslocamento: para elevar a carga de uma altura $\Delta h$, a corda deve ser puxada em um comprimento $\Delta x = 2^n \cdot \Delta h$, em perfeito cumprimento ao princípio da conservação de energia/trabalho ($W_{potente} = W_{resistente}$).
- **Didática**: O exemplo resolvido com tração em cabo inclinado é muito claro. O quadro destacando que o expoente $n$ contabiliza estritamente as polias móveis evita um dos erros mais recorrentes em provas de concursos.
- **Como eu explicaria**:
  - Ensinaria o "Método do Corte das Cordas": em qualquer associação de roldanas (seja talha exponencial, moitão ou mista), basta traçar uma linha imaginária cortando todos os segmentos de corda que sustentam diretamente a carga móvel. Se houver $k$ fios subindo sustentando a carga, a força em cada fio é $T = rac{P}{k}$. Esse método visual resolve qualquer configuração sem necessidade de memorizar fórmulas de potências.
  - Referências: OpenStax University Physics Vol 1 (Capítulo 12: *Static Equilibrium and Elasticity*); Halliday & Resnick (Estática).
- **Forma**: Boa estrutura. Padronizar equações em KaTeX.
- **Fixação**: 2 questões comentadas com alto rigor analítico. Necessário incluir +1 questão de estática de ponto material ou associação mista de polias.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar o método do corte de cordas e cadernal paralelo, além de +1 questão na fixação).

### Estática do Corpo Extenso, Torque e Estabilidade — `fisica/estatica-corpo-extenso-torque-estabilidade`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. Definição vetorial de momento de uma força ($M = \pm F \cdot b = \pm F \cdot d \cdot \sen	heta$, em que $b$ é o braço de alavanca), condições completas de equilíbrio de corpo rígido ($\sum ec{F} = 0$ e $\sum ec{M} = 0$), binário de forças (torque puro resultante que independe do polo escolhido) e os três tipos de estabilidade (estável, instável e indiferente) explicados com precisão física.
- **Lacunas**:
  1. Apenas 2 questões na fixação (aviso de validação; o texto tem 1874 palavras e requer 3 a 10 questões).
  2. Falta classificar os três tipos fundamentais de alavancas simples: interfixa (ponto de apoio entre a força potente e a resistente, ex.: tesoura, alicate), inter-resistente (resistência no meio, sempre com vantagem mecânica > 1, ex.: carrinho de mão, quebra-nozes) e interpotente (força potente no meio, sempre com vantagem mecânica < 1 mas ganho em amplitude de movimento, ex.: pinça, antebraço humano).
- **Didática**: A seção é muito rica. O exemplo resolvido da barra horizontal apoiada com cálculo de reações normais em apoios é um dos tópicos mais frequentes em provas militares. A explicação da estabilidade com o boneco teimoso/joão-bobo é intuitiva.
- **Como eu explicaria**:
  - Para a escolha do polo de rotação nas equações de momento ($\sum M_P = 0$), ensinaria o "Bizu do Polo Estratégico": *"Escolha sempre como polo o ponto onde atua a força desconhecida mais 'feia' ou que você não quer calcular (como a reação na articulação ou em um dos suportes); assim, o braço dessa força é zero e ela é eliminada da equação de momentos!"*.
  - Incluiria a tabela ilustrada das alavancas (interfixa, inter-resistente e interpotente) com aplicações operacionais de alavancamento em salvamento veicular e corte de estruturas.
  - Referências: OpenStax (Equilibrium and Torque); Sears & Zemansky Vol 1; USP Física Geral I.
- **Forma**: Muito boa, excelente uso de Mermaid.
- **Fixação**: 2 questões excelentes. Adicionar 1 a 2 questões sobre equilíbrio de escadas apoiadas na parede ou alavancas inter-resistentes.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar tipos de alavancas, regra do polo estratégico e +1 questão na fixação).

### Gravitação Universal, Leis de Kepler e Dinâmica Orbital — `fisica/gravitacao-universal-leis-kepler-dinamica-orbital`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 91)
- **Erros de conteúdo**: Nenhum. Leis de Kepler (1ª: órbitas elípticas com o Sol em um dos focos; 2ª: velocidade areolar constante, maior rapidez no periélio e menor no afélio; 3ª: $T^2 / R^3 = 	ext{constante}$), Lei da Gravitação Universal de Newton ($F = G rac{M m}{d^2}$), cálculo do campo gravitacional na superfície e em altitude ($g(h) = g_0 \left(rac{R}{R+h}ight)^2$), velocidade orbital de satélites ($v = \sqrt{rac{G M}{r}}$), características de satélites geoestacionários e velocidade de escape ($v_{esc} = \sqrt{rac{2 G M}{R}} = \sqrt{2} \cdot v_{orb}$) explicados com extraordinário rigor.
- **Lacunas**:
  1. Na 2ª Lei de Kepler, seria muito enriquecedor mencionar que a constância da velocidade areolar decorre da conservação do momento angular orbital ($ec{L} = ec{r} 	imes ec{p} = 	ext{constante}$), visto que a força gravitacional é uma força estritamente central (aponta para o centro do Sol e produz torque nulo).
- **Didática**: A seção é primorosa. O quadro esclarecendo as quatro exigências inegociáveis para um satélite ser geoestacionário (período de 24 horas, órbita circular contida no plano do equador terrestre, girando no mesmo sentido de rotação da Terra de oeste para leste, e posicionado a aproximadamente 36.000 km de altitude) responde a dezenas de questões de provas de vestibulares militares.
- **Como eu explicaria**:
  - Manteria a abordagem atual, reforçando a relação numérica instantânea entre a velocidade orbital e a velocidade de escape: $v_{escape} = \sqrt{2} \cdot v_{orbital} pprox 1,414 \cdot v_{orbital}$. Ou seja, para escapar da órbita circular e ir ao infinito, um satélite precisa aumentar sua velocidade em cerca de 41,4% (ou duplicar sua energia cinética).
  - Referências: OpenStax University Physics Vol 1 (Capítulo 13: *Gravitation*); Halliday & Resnick (Gravitação); Khan Academy (Gravitação Universal e Satélites).
- **Forma**: Impecável. Fórmulas bem delineadas.
- **Fixação**: 3 questões comentadas de forma exemplar, cobrindo conservação de energia em órbita, terceira lei de Kepler e proporcionalidade de Newton.
- **Sugestão de ação**: MANTER (com nota sobre conservação do momento angular na 2ª Lei).

### Pressão, densidade e o teorema de Stevin — `fisica/pressao-densidade-teorema-stevin`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Conceitos de massa específica e densidade, pressão como força distribuída por área ($p = F/A$), Teorema Fundamental da Hidrostática de Stevin ($\Delta p = d \cdot g \cdot \Delta h$), vasos comunicantes, equilíbrio de líquidos imiscíveis em tubos em U ($d_1 h_1 = d_2 h_2$), pressão atmosférica e experiência barométrica de Torricelli ($1	ext{ atm} pprox 760	ext{ mmHg} pprox 10^5	ext{ Pa}$) estão perfeitos.
- **Lacunas**:
  1. A subseção "Como a banca cobra este assunto" tem menos de 100 palavras.
  2. Poderia destacar com mais ênfase a regra prática do mergulho: a cada 10 metros de profundidade em água doce, a pressão hidrostática aumenta aproximadamente $1	ext{ atm}$ ($10^5	ext{ Pa}$). Logo, a 20 m a pressão absoluta é de cerca de $3	ext{ atm}$ ($1	ext{ atm}$ do ar $+ 2	ext{ atm}$ da água).
- **Didática**: O quadro sobre o Paradoxo Hidrostático (a pressão no fundo de um recipiente depende unicamente da densidade do líquido e da profundidade vertical, sendo independente da área da base, do volume total de líquido e do formato geométrico das paredes) é um dos melhores pontos didáticos do acervo.
- **Como eu explicaria**:
  - Ensinaria o "Mantra dos Tubos em U": *"Líquidos que não se misturam em repouso: no mesmo líquido e na mesma linha horizontal, a pressão é idêntica!"*. Escolhe-se a interface horizontal de separação inferior e igualam-se as pressões das duas colunas: $p_0 + d_1 g h_1 = p_0 + d_2 g h_2 \implies d_1 h_1 = d_2 h_2$. Quanto menor a densidade, maior deve ser a altura da coluna líquida!
  - Referências: OpenStax (Fluid Statics - Stevin's Law); Halliday & Resnick Vol 2; Sears & Zemansky.
- **Forma**: Muito boa.
- **Fixação**: 3 questões aplicadas excelentes (pressão de infusão de soro, tubo em U e pressão absoluta em profundidade).
- **Sugestão de ação**: MANTER (com expansão da subseção final e inclusão da regra prática dos 10 metros por atmosfera).

### Teorema de Pascal e princípio de Arquimedes — `fisica/teorema-pascal-principio-arquimedes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 96)
- **Erros de conteúdo**: Nenhum. O Princípio de Pascal (transmissão integral de acréscimos de pressão em fluidos confinantes incompressíveis), prensa e macaco hidráulico ($rac{F_1}{A_1} = rac{F_2}{A_2}$), relação de deslocamento dos êmbolos ($A_1 \Delta x_1 = A_2 \Delta x_2$), Princípio de Arquimedes (Empuxo igual ao peso do fluido deslocado: $E = d_{fluido} V_{sub} g$), peso aparente ($P_{ap} = P - E$) e as condições de flutuação e afundamento estão irretocáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Notável a pegadinha esclarecendo que a prensa hidráulica não multiplica energia nem realiza trabalho de graça: ela troca força por deslocamento. Para erguer um veículo no êmbolo de área 100 vezes maior, o êmbolo menor precisa ser empurrado por uma distância 100 vezes maior!
- **Como eu explicaria**:
  - Para a flutuação de corpos, ensinaria a "Razão de Submersão de Icebergs e Balsas":
    - Em equilíbrio de flutuação, $E = P \implies d_{fluido} \cdot V_{submerso} \cdot g = d_{corpo} \cdot V_{total} \cdot g \implies rac{V_{submerso}}{V_{total}} = rac{d_{corpo}}{d_{fluido}}$.
    - Exemplo do gelo na água doce: se $d_{gelo} = 0,9	ext{ g/cm}^3$ e $d_{agua} = 1,0	ext{ g/cm}^3$, então $rac{V_{sub}}{V_{tot}} = rac{0,9}{1,0} = 90\%$. Logo, $90\%$ do iceberg fica submerso e apenas $10\%$ visível acima da lâmina d'água! Uma dedução visual imediata que resolve inúmeras questões de concurso.
  - Referências: OpenStax (Archimedes’ Principle and Buoyancy); Khan Academy (Empuxo e Princípio de Pascal); USP e-Física.
- **Forma**: Excelente. Quadros e exemplos claros.
- **Fixação**: 3 questões comentadas passo a passo com exatidão analítica.
- **Sugestão de ação**: MANTER (com acréscimo da dedução direta da fração submersa $rac{V_{sub}}{V_{tot}} = rac{d_{corpo}}{d_{fluido}}$).

## Termologia e termodinâmica (fisica/termologia)

### Termometria e calorimetria: escalas, calor sensível e latente — `fisica/termometria-calorimetria-escalas-calor-sensivel-latente`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. As relações de conversão entre escalas ($rac{C}{5} = rac{F-32}{9} = rac{K-273}{5}$), a equivalência das variações ($\Delta C = \Delta K = rac{\Delta F}{1,8}$), a distinção formal entre temperatura (agitação molecular) e calor (energia térmica em trânsito espontâneo por gradiente de temperatura), calor sensível ($Q = m c \Delta T$), capacidade térmica ($C = m c$), calor latente ($Q = m L$), potência térmica ($P = Q/\Delta t$) e curva de aquecimento com platôs de mudança de fase estão impecáveis.
- **Lacunas**:
  1. A subseção "Como a banca cobra este assunto" tem menos de 100 palavras.
  2. Falta alertar que, na mudança de estado físico (ebulição ou fusão de substâncias puras sob pressão constante), a temperatura permanece rigorosamente constante enquanto coexistirem as duas fases, pois o calor latente é absorvido para romper ligações intermoleculares e não para aumentar a energia cinética de vibração molecular.
- **Didática**: A desconstrução de frases cotidianas ("estou com frio", "o cobertor esquenta", "o gelo passa frio") no quadro de pegadinha é de alto impacto didático.
- **Como eu explicaria**:
  - Para as variações de temperatura entre Celsius e Fahrenheit, ensinaria a "Regra do 5 para 9":
    - Cada degrau de 5 °C corresponde a exatamente 9 °F de variação ($\Delta F = 1,8 \cdot \Delta C$).
    - Se a temperatura de um paciente sobe de 36 °C para 39 °C ($\Delta C = 3	ext{ °C}$), em Fahrenheit a elevação é de $3 	imes 1,8 = 5,4	ext{ °F}$, e não uma conversão de escala absoluta! Essa distinção entre temperatura pontual e variação térmica responde a 30% das questões de termometria.
  - Referências: OpenStax University Physics Vol 2 (Capítulo 1: *Temperature and Heat*); Halliday & Resnick (Termodinâmica, Cap. 18).
- **Forma**: Muito boa.
- **Fixação**: 3 questões comentadas de forma primorosa (potência e calor sensível, etapas de aquecimento do gelo e conceito de temperatura/calor).
- **Sugestão de ação**: MANTER (com expansão da subseção final e nota sobre constância térmica na mudança de fase).

### Equilíbrio térmico, calorímetros e dilatação térmica — `fisica/equilibrio-termico-calorimetros-dilatacao-termica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. Equilíbrio térmico em sistemas isolados ($\sum Q = 0$), capacidade térmica do calorímetro / equivalente em água, dilatação linear ($\Delta L = L_0 lpha \Delta T$), superficial ($\Delta A = A_0 eta \Delta T$, $eta = 2lpha$), volumétrica ($\Delta V = V_0 \gamma \Delta T$, $\gamma = 3lpha$), variação da densidade com a temperatura ($ho = rac{ho_0}{1 + \gamma \Delta T}$), dilatação aparente de líquidos ($\gamma_{real} = \gamma_{aparente} + \gamma_{recipiente}$) e a anomalia térmica da água entre 0 °C e 4 °C estão corretos.
- **Lacunas**:
  1. Apenas 2 questões na fixação (aviso de validação; texto possui 1601 palavras, exigindo no mínimo 3 questões).
  2. A subseção "Como a banca cobra este assunto" tem menos de 100 palavras.
  3. Não demonstra explicitamente o comportamento da lâmina bimetálica aquecida e resfriada (dispositivo de segurança contra incêndio e termostatos, em que o metal de maior coeficiente $lpha$ dilata mais no aquecimento curvando a lâmina para o lado oposto, e contrai mais no resfriamento).
- **Didática**: A explicação da dilatação de orifícios e placas furadas (a placa se dilata como se o buraco fosse preenchido pelo mesmo material, ou seja, o orifício SEMPRE se alarga com o aquecimento) desfaz um dos mitos mais enraizados nos candidatos.
- **Como eu explicaria**:
  - Apresentaria a lâmina bimetálica como exemplo direto da engenharia contra incêndio: dois metais soldados lado a lado (ex.: latão e aço). Ao esquentar pelo calor do fogo, o latão ($lpha_{latão} > lpha_{aço}$) quer crescer mais que o aço; como estão colados, a lâmina é forçada a encurvar-se para o lado do aço, fechando ou abrindo um circuito elétrico de alarme de emergência.
  - Para a dilatação da água entre 0 °C e 4 °C, desenharia mentalmente o lago no inverno: a 4 °C a água atinge sua densidade máxima e desce para o fundo; a água mais fria (0 a 3 °C) fica na superfície e congela a 0 °C, formando uma camada de gelo isolante que protege a água líquida a 4 °C no fundo, preservando a vida dos peixes.
  - Referências: OpenStax (Thermal Expansion); Halliday & Resnick Vol 2; Sears & Zemansky.
- **Forma**: Muito boa.
- **Fixação**: 2 questões. Adicionar 1 questão de dilatação aparente de líquidos ou trocas de calor com calorímetro real.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar lâmina bimetálica, expandir subseção final e +1 questão na fixação).

### Transmissão de calor: condução, convecção e irradiação — `fisica/transmissao-calor-conducao-conveccao-irradiacao`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Condução molecular (Lei de Fourier $\Phi = rac{k A \Delta T}{L}$, contato sólido, ausente no vácuo), convecção térmica por correntes de densidade em fluidos (líquidos e gases, impossível em sólidos e no vácuo) e irradiação por ondas eletromagnéticas (infravermelho, única que se propaga no vácuo) explicadas com clareza conceitual.
- **Lacunas**:
  1. Apenas 2 questões na fixação (aviso de validação; a régua exige no mínimo 3 questões).
  2. A subseção "Como a banca cobra este assunto" tem menos de 100 palavras.
  3. Faltou detalhar a física da garrafa térmica (Vaso de Dewar), uma das questões contextualizadas mais recorrentes de bancas como AOCP e Cebraspe: 1) vácuo entre paredes duplas de vidro bloqueia condução e convecção; 2) paredes espelhadas refletem ondas eletromagnéticas e bloqueiam irradiação; 3) tampa plástica com vedação impede convecção do ar.
- **Didática**: A distinção de que a sensação térmica de "frio" ao tocar no metal em relação à madeira ocorre pela diferença de condutibilidade térmica ($k_{metal} \gg k_{madeira}$) e não por diferença de temperatura é explicada com precisão.
- **Como eu explicaria**:
  - Explicaria a dinâmica das brisas litorâneas pelo calor específico da água vs terra ($c_{água} pprox 1,0 > c_{terra} pprox 0,2$):
    - Brisa Marítima (dia): a areia esquenta rápido; o ar quente sobe na terra criando baixa pressão; o ar fresco do mar sopra em direção à praia.
    - Brisa Terrestre (noite): a terra esfria rápido, mas a água do mar retém calor por mais tempo; o ar quente sobe sobre o mar; o vento sopra da terra para o mar.
  - Incluiria o esquema completo do Vaso de Dewar combatendo as três formas de propagação.
  - Referências: OpenStax (Heat Transfer Methods); Khan Academy (Condução, Convecção e Radiação); IFSC Física Básica.
- **Forma**: Boa estrutura.
- **Fixação**: 2 questões. Adicionar 1 questão sobre brisas marítimas ou garrafa térmica.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar garrafa térmica e brisas térmicas, expandir subseção final e +1 questão na fixação).

### Gases ideais: transformações, Avogadro e Clapeyron — `fisica/gases-ideais-transformacoes-avogadro-clapeyron`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. As variáveis de estado ($p, V, T$), transformações isotérmica (Lei de Boyle: $p_1 V_1 = p_2 V_2$), isobárica (Lei de Charles: $V_1/T_1 = V_2/T_2$) e isocórica (Lei de Gay-Lussac: $p_1/T_1 = p_2/T_2$), Equação Geral dos Gases ($rac{p_1 V_1}{T_1} = rac{p_2 V_2}{T_2}$), Lei de Avogadro e Equação de Clapeyron ($p V = n R T$) estão rigorosamente exatas.
- **Lacunas**:
  1. As subseções "Equação geral dos gases" e "Como a banca cobra este assunto" possuem menos de 100 palavras cada (avisos de validação).
  2. Falta a representação gráfica de todas as transformações nos três diagramas clássicos ($p 	imes V, p 	imes T, V 	imes T$), em especial a hipérbole equilátera da isotérmica e o feixe de isotérmicas mostrando que quanto mais afastada da origem, maior a temperatura ($T_2 > T_1$).
- **Didática**: O alerta de que a temperatura DEVE ser expressa em Kelvin em qualquer equação de gases é vital (o zero da escala de gases deve ser o zero absoluto).
- **Como eu explicaria**:
  - Para a Equação Geral ($rac{p_1 V_1}{T_1} = rac{p_2 V_2}{T_2}$), ensinaria a técnica do "Dedo Mágico":
    - Se a transformação for isotérmica (temperatura constante), coloque o dedo sobre o $T$: sobra $p_1 V_1 = p_2 V_2$ (Boyle).
    - Se for isobárica (pressão constante), coloque o dedo sobre o $p$: sobra $rac{V_1}{T_1} = rac{V_2}{T_2}$ (Charles).
    - Se for isocórica (volume constante), coloque o dedo sobre o $V$: sobra $rac{p_1}{T_1} = rac{p_2}{T_2}$ (Gay-Lussac).
    O aluno precisa memorizar apenas UMA única equação para cobrir todas as transformações!
  - Referências: OpenStax (The Ideal Gas Law); Halliday & Resnick Vol 2; Khan Academy (Gases Ideais).
- **Forma**: Boa. Converter fórmulas para KaTeX.
- **Fixação**: 3 questões bem estruturadas com gabaritos corretos.
- **Sugestão de ação**: AJUSTES PONTUAIS (expandir as duas subseções curtas e incluir diagramas de isotérmicas).

### Termodinâmica: leis, máquinas térmicas e ciclo de Carnot — `fisica/termodinamica-leis-maquinas-termicas-ciclo-carnot`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Trabalho termodinâmico ($W = p \Delta V$, área no diagrama $p 	imes V$, trabalho positivo na expansão e negativo na compressão; ciclo horário motor $W > 0$, ciclo anti-horário refrigerador $W < 0$), Primeira Lei ($\Delta U = Q - W$), energia interna do gás monoatômico função exclusiva da temperatura ($U = rac{3}{2} n R T$), Segunda Lei de Kelvin-Planck e Clausius, rendimento de máquinas térmicas ($\eta = rac{W}{Q_q} = 1 - rac{|Q_f|}{Q_q}$) e ciclo teórico de Carnot ($\eta_{Carnot} = 1 - rac{T_f}{T_q}$) explicados com alto rigor.
- **Lacunas**:
  1. As subseções "Trabalho e calor num gás" e "Como a banca cobra este assunto" possuem menos de 100 palavras cada (avisos de validação).
  2. Não detalha a transformação adiabática ($Q = 0 \implies \Delta U = - W$). Na expansão adiabática (como no spray de aerossol ou na abertura de um extintor de CO₂), o gás realiza trabalho às custas da sua própria energia interna, sofrendo resfriamento drástico ($\Delta U < 0 \implies \Delta T < 0$), fenômeno altamente relevante em ocorrências de incêndio e manuseio de extintores.
- **Didática**: Excelente desmontagem do mito da máquina térmica de 100% de rendimento (o calor não aproveitado descartado na fonte fria não é falha técnica de engenharia, mas uma exigência inexorável da Segunda Lei da Termodinâmica).
- **Como eu explicaria**:
  - Ilustraria a expansão adiabática com o extintor de CO₂ do Corpo de Bombeiros: ao acionar o difusor, o gás carbônico sob altíssima pressão expande-se violentamente contra a atmosfera em milissegundos sem tempo para trocar calor com o ambiente ($Q = 0$). Como ele empurra o ar externo ($W > 0$), sua energia interna desaba ($\Delta U = - W$), provocando queda brutal de temperatura que forma a "neve carbônica" a cerca de $-78	ext{ °C}$ (risco severo de queimadura por frio se o bombeiro segurar a haste metálica sem o punho isolante!).
  - Destacaria a fórmula de Carnot com temperaturas rigorosamente em KELVIN: $T(K) = T(^\circ C) + 273$.
  - Referências: OpenStax University Physics Vol 2 (Capítulos 3 e 4: *The First and Second Laws of Thermodynamics*); Halliday & Resnick Vol 2.
- **Forma**: Muito boa.
- **Fixação**: 3 questões comentadas com alto nível analítico.
- **Sugestão de ação**: AJUSTES PONTUAIS (adicionar transformação adiabática e o exemplo operacional do extintor de CO₂, além de expandir as subseções curtas).

## Oscilações e ondas (fisica/ondulatoria)

### Cinemática do Movimento Harmônico Simples — `fisica/cinematica-movimento-harmonico-simples`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 88)
- **Erros de conteúdo**: Nenhum. A correspondência entre o MCU e a projeção no MHS, a função horária da elongação ($x(t) = A \cos(\omega t + \phi_0)$), da velocidade ($v(t) = -\omega A \sen(\omega t + \phi_0)$) e da aceleração ($a(t) = -\omega^2 A \cos(\omega t + \phi_0) = -\omega^2 x(t)$), bem como a equação de Torricelli do MHS ($v^2 = \omega^2 (A^2 - x^2)$) estão descritas com absoluto rigor.
- **Lacunas**:
  1. Falta apresentar os gráficos temporais senoidais ($x \times t, v \times t, a \times t$) alinhados verticalmente para demonstrar graficamente as defasagens: a velocidade está adiantada de $\pi/2$ ($90^\circ$) em relação à posição, e a aceleração está em oposição de fase ($\pi$ ou $180^\circ$) com a elongação.
- **Didática**: Excelente. A comparação nos pontos notáveis é muito clara: nas extremidades ($x = \pm A$), a velocidade é nula e a aceleração é máxima; no ponto central de equilíbrio ($x = 0$), a velocidade é máxima ($v_{max} = \omega A$) e a aceleração é nula.
- **Como eu explicaria**:
  - Para fixar os pontos extremos vs ponto central, usaria a "Tabela do Equilíbrio e Extremos":
    - Passagem pela Origem ($x = 0$): mola relaxada, força elástica nula $\implies a = 0$; energia potencial nula $\implies$ velocidade MÁXIMA ($|v| = \omega A$) e energia cinética máxima.
    - Extremidades de Retorno ($x = \pm A$): mola esticada/comprimida ao máximo, força elástica máxima $\implies$ aceleração MÁXIMA ($|a| = \omega^2 A$); corpo para instantaneamente para inverter o movimento $\implies v = 0$.
  - Referências: OpenStax University Physics Vol 1 (Capítulo 15: *Oscillations*); Halliday & Resnick Vol 2; Khan Academy (MHS).
- **Forma**: Muito boa, excelente uso de tabelas e KaTeX.
- **Fixação**: 3 questões comentadas de forma exemplar.
- **Sugestão de ação**: MANTER (com acréscimo dos gráficos com defasagem de fase).

### Dinâmica e Energia do MHS: Pêndulo Simples e Sistema Massa-Mola — `fisica/dinamica-energia-mhs-pendulo-simples-sistema`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 89)
- **Erros de conteúdo**: Nenhum. A dedução do período do oscilador massa-mola horizontal ($T = 2\pi \sqrt{\frac{m}{k}}$), a conservação da energia mecânica ($E_m = \frac{1}{2} k x^2 + \frac{1}{2} m v^2 = \frac{1}{2} k A^2$), o período do pêndulo simples para pequenas oscilações ($T = 2\pi \sqrt{\frac{L}{g}}$) e o sistema massa-mola vertical (onde a gravidade apenas desloca a posição de equilíbrio sem alterar o período) estão irretocáveis.
- **Lacunas**:
  1. A seção não possui nenhum quadro `[!pegadinha]`. Por ser seção de importância ALTA, o manual editorial recomenda a inserção de pelo menos uma pegadinha de concurso.
- **Didática**: A demonstração de que nem a massa-mola nem o pêndulo simples dependem da amplitude $A$ para pequenas oscilações (isocronismo) é didaticamente impecável.
- **Como eu explicaria**:
  - Inseriria a pegadinha clássica do "Pêndulo na Lua e no Elevador":
    - O período do pêndulo depende exclusivamente do comprimento do fio e da gravidade ($T = 2\pi \sqrt{L/g}$). Na Lua, como a gravidade é 6 vezes menor, o período aumenta (o pêndulo oscila mais devagar, relógio atrasa!).
    - Em contrapartida, o oscilador massa-mola depende apenas da massa e da mola ($T = 2\pi \sqrt{m/k}$); levado para a Lua ou colocado em um elevador em queda livre, seu período NÃO sofre alteração alguma!
  - Para a energia, mostrar graficamente as duas parábolas invertidas no gráfico Energia versus Posição: no ponto $x = \pm A/\sqrt{2} \approx \pm 0,71 A$, a energia cinética é exatamente igual à potencial ($E_c = E_p = E_m / 2$).
  - Referências: OpenStax (Energy in SHM; The Simple Pendulum); Halliday & Resnick Vol 2.
- **Forma**: Boa, padronizar fórmulas em KaTeX.
- **Fixação**: 3 questões comentadas passo a passo.
- **Sugestão de ação**: MANTER (com inserção do quadro `[!pegadinha]` sobre pêndulo na Lua vs massa-mola).

### Pulsos e Ondas: Propagação, Relação de Taylor e Ondas Estacionárias — `fisica/pulsos-ondas-propagacao-relacao-taylor-ondas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. Definição de onda como perturbação que transporta exclusivamente energia e momento sem transportar matéria, equação fundamental da ondulatória ($v = \lambda f$), classificação quanto à natureza (mecânica vs eletromagnética) e direção de vibração (transversal vs longitudinal), Relação de Taylor para cordas tensionadas ($v = \sqrt{\frac{T}{\mu}}$, com $\mu = m/L$) e ondas estacionárias com frequências harmônicas em cordas presas nas duas extremidades ($f_n = n \frac{v}{2L}$) explicados com perfeição.
- **Lacunas**:
  1. Falta destacar a "Regra de Ouro da Mudança de Meio (Refração de Ondas)": ao passar de um meio para outro (ex.: luz do ar para a água, ou som do ar para o metal), a FREQUÊNCIA $f$ NUNCA muda (depende unicamente da fonte emissora); variam apenas a velocidade $v$ e o comprimento de onda $\lambda$, na mesma proporção ($v / \lambda = \text{constante}$).
- **Didática**: A analogia de torcedores fazendo "ola" no estádio de futebol para provar que a matéria apenas oscila no lugar enquanto a perturbação se propaga pelo espaço é um recurso didático de excelência.
- **Como eu explicaria**:
  - Para a densidade linear na Relação de Taylor, relacionar diretamente com as cordas de um violão ou contrabaixo: as cordas mais grossas (bordões de aço) têm maior densidade linear $\mu$, logo a velocidade da onda nelas é menor ($v = \sqrt{T/\mu}$); como o comprimento $L$ é o mesmo, a frequência emitida é menor ($f = v / 2L$), produzindo notas mais graves! Para afinar a corda (deixar mais aguda), aperta-se a tarraxa aumentando a tração $T$.
  - Referências: OpenStax University Physics Vol 1 (Capítulo 16: *Waves*); Halliday & Resnick Vol 2; Khan Academy (Ondas e Relação de Taylor).
- **Forma**: Impecável.
- **Fixação**: 3 questões comentadas com alto rigor analítico.
- **Sugestão de ação**: MANTER (com adição da regra da constância da frequência na refração).

### Ondas Sonoras: Qualidades, Fenômenos e Efeito Doppler — `fisica/ondas-sonoras-qualidades-fenomenos-efeito-doppler`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. Natureza mecânica e longitudinal das ondas sonoras em fluidos, ordem de velocidades ($v_{sólido} > v_{líquido} > v_{gás}$ devido à compressibilidade e coesão molecular), as três qualidades fisiológicas do som (Altura $\leftrightarrow$ frequência; Intensidade $\leftrightarrow$ amplitude e energia; Timbre $\leftrightarrow$ formato da onda e harmônicos), fenômenos acústicos (eco $\Delta t \ge 0,1\text{ s}$, reverberação, difração, batimentos e ressonância) e a formulação matemática do Efeito Doppler acústico ($f_{ap} = f_0 \frac{v \pm v_{obs}}{v \mp v_{fonte}}$) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O quadro `[!pegadinha]` desfazendo a confusão de que "abaixar o som" significa diminuir o volume é perfeito: na Física, som alto é agudo (alta frequência) e som baixo é grave (baixa frequência); volume alto ou baixo refere-se estritamente à INTENSIDADE (som forte ou fraco).
- **Como eu explicaria**:
  - Para a convenção de sinais do Efeito Doppler acústico ($f_{ap} = f_0 \frac{v \pm v_O}{v \mp v_F}$), ensinaria a regra infalível da "Orientação Observador $\to$ Fonte":
    - Adota-se como sentido positivo do referencial SEMPRE a trajetória que aponta DO OBSERVADOR PARA A FONTE ($O \to F$).
    - Se a velocidade do observador aponta para a fonte, ela é positiva ($+v_O$); se aponta contra, negativa.
    - Se a fonte anda no sentido de $O \to F$ (afastamento), $v_F$ é positiva; se anda contra (aproximação), é negativa.
    - Regra intuitiva de checagem imediata: *Aproximação SEMPRE aumenta a frequência (som mais agudo); Afastamento SEMPRE diminui a frequência (som mais grave)*.
  - Exemplo operacional com a sirene da viatura do CBM aproximando-se e afastando-se de um posto de atendimento.
  - Referências: OpenStax University Physics Vol 1 (Capítulo 17: *Sound*); Halliday & Resnick Vol 2; Khan Academy (Efeito Doppler).
- **Forma**: Impecável.
- **Fixação**: 3 questões comentadas de forma primorosa.
- **Sugestão de ação**: MANTER.

### Frequências Naturais, Tubos Sonoros e Óptica Ondulatória — `fisica/frequencias-naturais-tubos-sonoros-optica-ondulatoria`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Acústica de tubos sonoros abertos (ventres nas pontas, todos os harmônicos $f_n = n \frac{v}{2L}$) e fechados (nó no fundo e ventre na boca, apenas harmônicos ímpares $f_n = n \frac{v}{4L}$ com $n = 1, 3, 5 \dots$), o espectro eletromagnético completo, radar Doppler de trânsito, experimento de interferência de Young com fendas duplas e polarização da luz (Lei de Malus $I = I_0 \cos^2\theta$ e ângulo de polarização de Brewster $\tan\theta_B = n_2 / n_1$) estão apresentados com absoluto rigor científico.
- **Lacunas**:
  1. No experimento de Young, convém adicionar um esquema visual claro mostrando a diferença de caminho óptico $\Delta d = d \sen\theta \approx d \frac{y}{L}$ para deduzir passo a passo o espaçamento entre franjas claras $\Delta y = \frac{\lambda L}{d}$.
- **Didática**: Excelente a ênfase na polarização como o divisor de águas da ondulatória: o som NUNCA pode ser polarizado porque é onda longitudinal; a luz pode ser polarizada porque é onda TRANSVERSAL. Essa distinção teórica responde a dezenas de questões de vestibulares militares e policiais.
- **Como eu explicaria**:
  - Para a acústica dos tubos sonoros fechados, fixar o bizu do "Quarto de Onda":
    - O harmônico fundamental de um tubo fechado tem um nó no fundo e um ventre na boca; portanto, o comprimento do tubo abriga apenas um quarto de comprimento de onda ($L = \lambda_1 / 4 \implies \lambda_1 = 4L$).
    - Como só cabem nós na parede fechada e ventres na aberta, os próximos harmônicos devem adicionar nós-ventres aos pares, pulando de dois em dois quartos: $L = 3\lambda_3 / 4, 5\lambda_5 / 4 \dots$, daí a razão física de inexistirem harmônicos pares em tubos fechados!
  - Para os óculos polarizados, usar a metáfora da "Grade de Madeira": a grade só deixa passar a corda vibrando na vertical; se a vibração for na horizontal, a fresta bloqueia. O reflexo da luz na água ou asfalto é predominantemente polarizado horizontalmente; as lentes polarizadas possuem filtro vertical, cortando 100% desse brilho incômodo.
  - Referências: OpenStax University Physics Vol 3 (Capítulo 3: *Interference*; Capítulo 1: *The Nature of Light*); Halliday & Resnick Vol 4 (Óptica Ondulatória).
- **Forma**: Impecável.
- **Fixação**: 3 questões comentadas detalhadamente com gabaritos corretos.
- **Sugestão de ação**: MANTER.

## Óptica geométrica (fisica/optica)

### Óptica Geométrica: Espelhos, Refração, Lentes e Instrumentos — `fisica/optica-geometrica-espelhos-refracao-lentes-instrumentos`
- Nota: 4 · Prioridade: ALTA · Importância no edital: ALTA (nota 95)
- **Erros de conteúdo**: Nenhum. A abordagem da convenção de sinais de Gauss (objeto real $p > 0$, imagem real $p' > 0$, imagem virtual $p' < 0$; espelho côncavo e lente convergente $f > 0$; espelho convexo e lente divergente $f < 0$), leis da reflexão e refração (Snell-Descartes $n_1 \sen\theta_1 = n_2 \sen\theta_2$), condição de reflexão total ($\sen\theta_L = n_{menor}/n_{maior}$), dioptro plano, equação dos fabricantes de lentes, instrumentos ópticos (lupa, microscópio composto e telescópio) e correção dos defeitos da visão humana (miopia com lente divergente, hipermetropia e presbiopia com lente convergente, e astigmatismo com lente cilíndrica) estão fisicamente impecáveis.
- **Lacunas**:
  1. O problema mais grave desta seção é a Fixação: contém APENAS 3 questões para um conteúdo colossal de 6.455 palavras! O validador oficial exige de 8 a 10 questões (na razão de 1 a cada 800 palavras). Tópicos nucleares do edital — como formação de imagens em espelhos côncavos/convexos, reflexão total em fibras ópticas, refração em prismas e a correção óptica de miopia e hipermetropia — estão totalmente desprovidos de questões na fixação da seção.
  2. Excesso de quadros de destaque: a seção apresenta 28 quadros (aviso do validador: excesso fragmenta a leitura). Muitos quadros poderiam ser convertidos em texto expositivo com subtítulos normais.
  3. Divisão taxonômica: a seção agregou em um único arquivo de mais de 6.400 palavras o que tradicionalmente corresponde a 4 ou 5 capítulos de ensino médio (Princípios e Espelhos Planos, Espelhos Esféricos, Refração da Luz, Lentes Delgadas e Olho Humano/Instrumentos). Embora o material seja rico e muito bem redigido, sua densidade enciclopédica cansa o estudante. Sugere-se avaliar futuro desmembramento em 2 ou 3 seções independentes.
- **Didática**: A didática interna é primorosa: os raios notáveis são demonstrados com clareza, os 5 casos de formação de imagem no espelho côncavo e na lente convergente estão perfeitamente mapeados em tabelas comparativas, e o quadro desmistificando a "inversão esquerda-direita" do espelho plano (ele inverte na verdade a profundidade frente-trás) é de altíssimo nível conceitual.
- **Como eu explicaria**:
  - Para a formação de imagens em espelhos côncavos e lentes convergentes, ensinaria a "Regra da Caminhada do Objeto":
    1. Objeto longe (além do Centro/Ponto Antiprincipal): imagem é tímida (pequena, real e invertida, perto do foco).
    2. Objeto dá um passo e para em cima do Centro ($p = 2f$): imagem tem o mesmo tamanho ($p' = 2f$, real e invertida).
    3. Objeto aproxima-se mais (entre Centro e Foco): imagem cresce e foge para longe (real, invertida e maior).
    4. Objeto pisa no Foco ($p = f$): raios saem paralelos $\implies$ imagem imprópria (no infinito!).
    5. Objeto passa do Foco (entre Foco e Vértice/Lente): a imagem vira virtual, direita e ampliada (efeito espelho de maquiagem ou lupa!).
  - Para os defeitos da visão, fixaria a chave mnemônica:
    - **M**iopia $\to$ olho longo $\to$ imagem antes da retina $\to$ lente **D**ivergente ("M-D": Meu Dente).
    - **H**ipermetropia $\to$ olho curto $\to$ imagem atrás da retina $\to$ lente **C**onvergente ("H-C": Homem Corajoso).
    - Presbiopia ("vista cansada") $\to$ cansaço dos músculos ciliares e perda de flexibilidade do cristalino $\to$ lente convergente para perto.
    - Astigmatismo $\to$ curvatura irregular da córnea $\to$ lente cilíndrica.
  - Referências: OpenStax University Physics Vol 3 (Capítulo 2: *Geometric Optics and Image Formation*); Halliday, Resnick, Walker Vol 4; Khan Academy (Óptica Geométrica).
- **Forma**: Boa formatação conceitual, mas exige redução dos 28 quadros e conversão integral das fórmulas para KaTeX.
- **Fixação**: 3 questões. É imperativo expandir a bateria para 8 a 10 questões, contemplando espelhos côncavos, reflexão total e correção visual.
- **Sugestão de ação**: REESCREVER PARTE (expandir urgentemente a bateria de fixação de 3 para 8 a 10 questões, suavizar o excesso de quadros e padronizar KaTeX).

## Eletricidade e magnetismo (fisica/eletricidade-magnetismo)

### Carga Elétrica, Lei de Coulomb e Campo Elétrico — `fisica/carga-eletrica-lei-coulomb-campo-eletrico`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Quantização da carga elétrica ($Q = \pm n e$, com $e \approx 1,6 \times 10^{-19}\text{ C}$), princípios da conservação e atração/repulsão, processos de eletrização (atrito, contato e indução com aterramento), Lei de Coulomb ($F = k_0 \frac{|q_1 q_2|}{d^2}$), vetor campo elétrico ($\vec{E} = \vec{F}/q$), linhas de força e Campo Elétrico Uniforme (CEU, onde $U = E \cdot d$) estão apresentados com alto rigor técnico.
- **Lacunas**:
  1. No processo de eletrização por indução, convém explicitar passo a passo a sequência cronológica: 1) aproximação do indutor; 2) ligação do induzido à terra (escoamento de elétrons); 3) DESCONEXÃO do fio terra; 4) afastamento do indutor. Cortar a terra antes de afastar o indutor é a condição indispensável para o corpo reter a carga líquida de sinal oposto ao indutor.
- **Didática**: O quadro `[!pegadinha]` sobre o sentido da força elétrica ($\vec{F} = q \vec{E}$) é cirúrgico: se a carga de prova for positiva ($q > 0$), $\vec{F}$ tem a mesma direção e mesmo sentido de $\vec{E}$; se for negativa ($q < 0$), $\vec{F}$ aponta em sentido oposto ao campo elétrico.
- **Como eu explicaria**:
  - Para a eletrização por contato de esferas condutoras de raios diferentes: se as esferas têm raios $R_1$ e $R_2$, a carga não se divide igualmente! Após o contato, os potenciais se igualam ($V_1 = V_2$), logo a carga divide-se na proporção direta dos raios: $\frac{Q_1'}{R_1} = \frac{Q_2'}{R_2}$. A esfera maior retém mais carga. Só há divisão igualitária ($Q' = (Q_1+Q_2)/2$) quando as esferas são idênticas ($R_1 = R_2$).
  - Referências: OpenStax University Physics Vol 2 (Capítulos 5 e 6: *Electric Charges and Fields*); Halliday & Resnick Vol 3; Khan Academy (Eletrostática).
- **Forma**: Muito boa, excelente uso de Mermaid e KaTeX.
- **Fixação**: 3 questões comentadas de forma exemplar.
- **Sugestão de ação**: MANTER (com nota sobre esferas de raios desiguais).

### Trabalho, Energia e Potencial Eletrostático — `fisica/trabalho-energia-potencial-eletrostatico`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum. Energia potencial eletrostática escalar ($E_p = k_0 \frac{q_1 q_2}{d}$), potencial elétrico ($V = k_0 \frac{Q}{d}$), trabalho da força elétrica ($W_{A \to B} = q(V_A - V_B) = q U_{AB} = -\Delta E_p$), caráter conservativo do campo eletrostático, superfícies equipotenciais (sempre perpendiculares às linhas de campo, com trabalho nulo ao longo da superfície), condutores em equilíbrio eletrostático ($E_{interno} = 0$, potencial constante em todo o condutor $V_{int} = V_{sup}$, cargas na superfície externa) e Poder das Pontas explicados com maestria.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente contextualização no exemplo de resgate em acidente com linha de transmissão de alta tensão caída ao solo (Tensão de Passo: o gradiente radial de potencial no solo cria diferença de potencial perigosa entre os dois pés afastados do socorrista, justificando a técnica operacional de evacuação com passos arrastados juntos ou saltando com os dois pés unidos).
- **Como eu explicaria**:
  - Enfatizaria a "Regra do Movimento Espontâneo das Cargas Livres":
    - Cargas positivas ($q > 0$) movem-se espontaneamente no sentido das linhas de campo, ou seja, DO MAIOR PARA O MENOR POTENCIAL elétrico (reduzindo sua energia potencial).
    - Cargas negativas ($q < 0$, elétrons) movem-se espontaneamente contra as linhas de campo, ou seja, DO MENOR PARA O MAIOR POTENCIAL elétrico (também reduzindo sua energia potencial!).
    - Ambas buscam sempre minimizar sua energia potencial eletrostática espontânea ($\Delta E_p < 0$).
  - Demonstraria a Gaiola de Faraday com o veículo atingido por raio: os ocupantes ficam protegidos porque a carroceria metálica é uma casca condutora equipotencial cujo campo elétrico interno é nulo ($E_{int} = 0$), e a descarga elétrica escoa pela superfície externa até os pneus e a terra.
  - Referências: OpenStax (Electric Potential); Halliday & Resnick Vol 3; USP e-Física (Potencial e Condutores).
- **Forma**: Impecável.
- **Fixação**: 3 questões comentadas detalhadamente.
- **Sugestão de ação**: MANTER.

### Corrente Elétrica, Leis de Ohm e Associação de Resistores — `fisica/corrente-eletrica-leis-ohm-associacao-resistores`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 96)
- **Erros de conteúdo**: Nenhum. Intensidade de corrente ($i = \Delta Q / \Delta t$), velocidade de deriva dos elétrons, sentido real vs convencional, 1ª Lei de Ohm ($U = R i$), 2ª Lei de Ohm ($R = \rho \frac{L}{A}$), influência da temperatura na resistividade, potência elétrica e Efeito Joule ($P = U i = R i^2 = U^2 / R$) e associações em série ($i$ igual, $R_{eq} = \sum R$) e paralelo ($U$ igual, divisores de corrente, $\frac{1}{R_{eq}} = \sum \frac{1}{R}$) estão perfeitos.
- **Lacunas**:
  1. Falta apresentar o cálculo prático do consumo de energia elétrica em residências e quartéis: $E(kWh) = \frac{P(W) \cdot \Delta t(h)}{1000}$, fundamental para questões práticas de bancas examinadoras.
  2. Poderia destacar o efeito de um curto-circuito em ramo paralelo: um fio ideal de resistência nula conectado em paralelo a um resistor "engole" 100% da corrente ($i_{resistor} = 0$), anulando a diferença de potencial sobre o resistor associado.
- **Didática**: A explicação da divisão inversamente proporcional de corrente nos resistores em paralelo no quadro `[!pegadinha]` é clara: a corrente é "preguiçosa", preferindo sempre o caminho de menor resistência elétrica.
- **Como eu explicaria**:
  - Para o chuveiro elétrico na posição "Inverno" (mais quente) vs "Verão" (menos quente):
    - A tensão $U$ da tomada é fixa (ex.: 220 V).
    - Pela fórmula $P = \frac{U^2}{R}$, a potência é INVERSAMENTE proporcional à resistência!
    - Logo, para o chuveiro esquentar mais (posição Inverno $\to$ maior potência $P$), o seletor DIMINUI o comprimento do resistor (menor $R$); para esquentar menos (posição Verão), aumenta-se o comprimento do resistor (maior $R$). Uma das maiores pegadinhas em provas de física do cotidiano.
  - Referências: OpenStax (Current and Resistance); Halliday & Resnick Vol 3; Khan Academy (Circuitos e Leis de Ohm).
- **Forma**: Impecável.
- **Fixação**: 3 questões comentadas de forma exemplar.
- **Sugestão de ação**: MANTER (com nota sobre chuveiro elétrico e cálculo de consumo em kWh).

### Circuitos Elétricos, Geradores e Receptores Reais — `fisica/circuitos-eletricos-geradores-receptores-reais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 94)
- **Erros de conteúdo**: Nenhum. Equação do gerador real ($U = \mathcal{E} - r i$), corrente de curto-circuito ($i_{cc} = \mathcal{E} / r$), balanço de potências ($P_{total} = P_{util} + P_{dissipada}$), rendimento do gerador ($\eta = U / \mathcal{E}$), equação do receptor real ($U = \mathcal{E}' + r' i$), rendimento do receptor ($\eta' = \mathcal{E}' / U$) e a Lei de Pouillet para circuitos de malha simples ($i = \frac{\sum \mathcal{E} - \sum \mathcal{E}'}{\sum R_{total}}$) explicados com rigor analítico irretocável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O quadro `[!pegadinha]` ensinando a identificar sem erro se um dispositivo no esquema é gerador ou receptor pela polaridade da corrente é perfeito: se a corrente SAI pelo polo positivo (traço longo), é um GERADOR (está fornecendo energia ao circuito); se a corrente ENTRA pelo polo positivo, é um RECEPTOR (está absorvendo energia para recarregar ou operar motor).
- **Como eu explicaria**:
  - Para a potência máxima fornecida por um gerador real ao circuito externo, demonstraria o "Teorema da Máxima Transferência de Potência":
    - O gerador transfere potência externa máxima quando a resistência da carga externa for exatamente igual à sua resistência interna ($R_{externo} = r$).
    - Nessa condição ótima, a corrente é a metade da corrente de curto-circuito ($i = \frac{i_{cc}}{2} = \frac{\mathcal{E}}{2r}$), a tensão nos terminais é a metade da fem ($U = \mathcal{E} / 2$), a potência máxima útil é $P_{util,max} = \frac{\mathcal{E}^2}{4r}$, e o rendimento do gerador é de exatamente $50\%$.
  - Referências: OpenStax (Direct-Current Circuits); Halliday & Resnick Vol 3; Sears & Zemansky.
- **Forma**: Muito boa, diagramas claros.
- **Fixação**: 3 questões comentadas com alto padrão de detalhamento.
- **Sugestão de ação**: MANTER (com adição da condição de potência máxima útil $R = r$).

### Associações de Geradores e Capacitores Planos — `fisica/associacoes-geradores-capacitores-planos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: ALTA (nota 90)
- **Erros de conteúdo**: Nenhum. Associação de geradores em série ($\mathcal{E}_{eq} = \sum \mathcal{E}$, $r_{eq} = \sum r$) e em paralelo de geradores idênticos ($\mathcal{E}_{eq} = \mathcal{E}$, $r_{eq} = r / n$), capacitância de capacitor plano ($C = \varepsilon \frac{A}{d}$), energia armazenada ($E_p = \frac{Q U}{2} = \frac{C U^2}{2}$), e associação de capacitores em paralelo ($C_{eq} = \sum C$) e em série ($\frac{1}{C_{eq}} = \sum \frac{1}{C}$) estão corretos.
- **Lacunas**:
  1. Apenas 2 questões na fixação (aviso de validação; o texto possui 1155 palavras e requer 3 a 10 questões).
  2. Não aborda a inserção de dielétrico (material isolante com constante $k > 1$) entre as placas do capacitor:
     - Com capacitor conectado à bateria ($U = \text{constante}$): $C$ aumenta por um fator $k$ ($C' = k C$), a carga aumenta ($Q' = k Q$) e a energia armazenada aumenta.
     - Com capacitor isolado da bateria ($Q = \text{constante}$): $C$ aumenta por um fator $k$, mas a diferença de potencial diminui ($U' = U / k$) e o campo elétrico diminui ($E' = E / k$). Esse contraste é clássico em bancas de concursos.
- **Didática**: A contraposição entre as regras de capacitores e resistores é perfeita: o capacitor em paralelo soma capacitâncias (como resistores em série), e o capacitor em série usa o inverso da soma dos inversos (como resistores em paralelo).
- **Como eu explicaria**:
  - Explicaria a inserção de dielétrico com o desfibrilador cardíaco do Corpo de Bombeiros: o capacitor de alta voltagem armazena energia em milissegundos ($E = \frac{C U^2}{2}$) para descarregá-la em fração de segundo no tórax do paciente em parada cardiorrespiratória. A presença de um dielétrico de alta constante dielétrica permite reduzir o volume físico do aparelho e estocar energias de 200 a 360 joules com total portabilidade.
  - Referências: OpenStax (Capacitance and Dielectrics); Halliday & Resnick Vol 3; Khan Academy (Capacitores).
- **Forma**: Boa, padronizar fórmulas em KaTeX.
- **Fixação**: 2 questões. Adicionar 1 questão de capacitor com dielétrico ou geradores em paralelo.
- **Sugestão de ação**: AJUSTES PONTUAIS (acrescentar dielétricos nos dois regimes de conexão e +1 questão na fixação).

### Ímãs, Magnetismo Terrestre e Campo Magnético por Corrente — `fisica/imas-magnetismo-terrestre-campo-magnetico-corrente`
- Nota: 4 · Prioridade: ALTA · Importância no edital: ALTA (nota 93)
- **Erros de conteúdo**: Nenhum na matéria exposta. Propriedades de ímãs (polos norte e sul, atração/repulsão), inseparabilidade dos polos (inexistência de monopolos magnéticos isolados), campo geomagnético da Terra e bússolas (polo norte geográfico abriga o polo sul magnético da Terra), Experiência de Oersted (1820) e cálculo do campo de fio retilíneo longo ($B = \frac{\mu_0 i}{2\pi d}$) pela regra da mão direita estão impecáveis.
- **Lacunas**:
  1. Omissão da Força Magnética de Lorentz e Força sobre Fio com Corrente: a questão `tec_2562425` presente na fixação da própria seção cobra o raio da trajetória circular de uma carga elétrica lançada perpendicularmente em campo magnético uniforme ($R = \frac{m v}{|q| B}$)! No entanto, o texto da seção NÃO ensina a Força Magnética de Lorentz ($\vec{F}_m = q \vec{v} \times \vec{B} \implies F_m = |q| v B \sen\theta$), nem a Regra da Mão Esquerda (ou Espalmada), nem a Força Magnética sobre condutores retilíneos ($F_m = B i L \sen\theta$). Essa é uma lacuna grave de conteúdo teórico que impede o aluno de responder à questão sem material externo.
  2. Faltam as fórmulas do campo magnético no centro de espiras circulares ($B = \frac{\mu_0 i}{2 R}$) e no interior de solenoides/bobinas longas ($B = \mu_0 \frac{N}{L} i$).
- **Didática**: A explicação do funcionamento da bússola em relação aos polos magnéticos e geográficos da Terra é excelente e desfaz o erro conceitual histórico de dizer que "o norte geográfico é o norte magnético".
- **Como eu explicaria**:
  - Inseriria imediatamente o bloco teórico da Força Magnética sobre Cargas Móveis:
    - Regra da Mão Esquerda (FBI: Força no Polegar, Campo no Indicador, Corrente/Velocidade no Médio) ou Regra da Mão Direita Espalmada (polegar em $\vec{v}$, dedos em $\vec{B}$, empurrão da palma da mão para carga positiva e dorso para carga negativa).
    - Trajetória no Campo Uniforme:
      1. Se $\vec{v} \parallel \vec{B}$ ($\theta = 0^\circ$ ou $180^\circ$): $\sen\theta = 0 \implies F_m = 0 \implies$ Movimento Retilíneo Uniforme (MRU).
      2. Se $\vec{v} \perp \vec{B}$ ($\theta = 90^\circ$): a força magnética atua como resultante centrípeta pura ($F_m = F_{cp} \implies |q| v B = \frac{m v^2}{R}$), gerando Movimento Circular Uniforme (MCU) com raio $R = \frac{m v}{|q| B}$ e período $T = \frac{2\pi m}{|q| B}$ (independente da velocidade!).
      3. Se $\theta$ for oblíquo: Movimento Helicoidal Uniforme (MHU).
    - Essa fundamentação alinha perfeitamente a teoria com a questão da fixação e o edital militar.
  - Referências: OpenStax University Physics Vol 2 (Capítulos 11 e 12: *Magnetic Forces and Fields*); Halliday & Resnick Vol 3.
- **Forma**: Muito boa, converter expressões para KaTeX.
- **Fixação**: 3 questões.
- **Sugestão de ação**: REESCREVER PARTE (incluir urgentemente a Força Magnética de Lorentz sobre cargas móveis e sobre fios com corrente, além das fórmulas de campo em espiras e solenoides).

## Tópicos complementares de Física (fisica/topicos-complementares)

### Dinâmica Não Inercial, Clima, Eletricidade e Universo — `fisica/dinamica-nao-inercial-clima-eletricidade-universo`
- Nota: 5 · Prioridade: ALTA · Importância no edital: ALTA (nota 92)
- **Erros de conteúdo**: Nenhum. A abordagem dos 8 blocos temáticos integradores é de extraordinário rigor científico:
  1. Referenciais inerciais e não inerciais (forças inerciais fictícias: força centrífuga e aceleração de Coriolis; peso aparente em elevadores acelerados);
  2. Relação histórica entre força e movimento (de Aristóteles e a Teoria do Ímpeto de Buridan até as revoluções conceituais de Galileu e Newton);
  3. Marés oceânicas lunissolares (diferencial gravitacional $\propto 1/d^3$, marés de sizígia/vivas na lua cheia e nova vs quadratura/mortas nos quartos crescentes e minguantes) e variações climáticas astronômicas (Ciclos de Milankovitch: excentricidade orbital, inclinação do eixo e precessão dos equinócios);
  4. Origem e evolução do Universo (Big Bang, expansão métrica do espaço, Lei de Hubble $v = H_0 d$, radiação cósmica de fundo em micro-ondas a 2,7 K, matéria escura e energia escura);
  5. Poder das pontas e blindagem eletrostática (Gaiola de Faraday, para-raios de Benjamin Franklin e rigidez dielétrica do ar);
  6. Corrente contínua (CC) versus corrente alternada (CA): Guerra das Correntes (Edison vs Tesla/Westinghouse), transformadores elétricos baseados na indução de Faraday ($\frac{U_1}{U_2} = \frac{N_1}{N_2}$, que só operam em corrente alternada!) e valores eficazes ($U_{ef} = U_{max} / \sqrt{2}$);
  7. Medidores elétricos e símbolos de circuitos: amperímetro ideal ($R_A = 0$, ligado em série), voltímetro ideal ($R_V = \infty$, ligado em paralelo), galvanômetro com shunt, fusíveis e disjuntores termomagnéticos;
  8. Fenômenos climáticos e ciclo da água: distinção entre evaporação, ebulição e calefação; calor latente de condensação ($540\text{ cal/g}$) liberando energia que alimenta tempestades e ciclones; umidade relativa, ponto de orvalho e inversão térmica.
- **Lacunas**:
  1. Fixação extremamente defasada: a seção possui nada menos que 6.749 palavras (a mais extensa de toda a disciplina) e traz APENAS 3 questões na fixação! O validador oficial exige de 8 a 10 questões. Tópicos prioritários expressamente previstos no edital — como a Lei de Hubble/Cosmologia, o princípio do transformador elétrico em CA, o dimensionamento de amperímetros/voltímetros ideais e a termodinâmica das tempestades/ciclo da água — não possuem questões para testar o aluno.
  2. Sobrecarga enciclopédica: embora o texto seja fascinante, reunir 8 assuntos tão díspares em uma única seção sobrecarrega o estudante. Em futuras revisões de taxonomia, recomenda-se desmembrar ou redistribuir esses tópicos para suas respectivas seções-mãe (Eletrostática, Circuitos, Gravitação e Termologia).
- **Didática**: É o texto mais rico e contextualizado do acervo. As 6 pegadinhas de bancas são impecáveis:
  - Destruição da crença de que as marés decorrem da inclinação do eixo da Terra (a inclinação explica as estações do ano; as marés decorrem do gradiente gravitacional da Lua e do Sol);
  - Desmistificação do "centro do Big Bang" (o Big Bang não foi uma explosão no espaço que se expande a partir de um centro, mas a expansão do próprio tecido do espaço ocorrida simultaneamente em todos os lugares);
  - Esclarecimento de que bateria química (CC) não alimenta transformador;
  - Desmontagem do mito de que os ocupantes de um carro são protegidos do raio pela borracha dos pneus (a borracha é fina e não suporta a rigidez dielétrica de milhões de volts de um raio; a proteção decorre unicamente da carroceria metálica atuando como Gaiola de Faraday).
- **Como eu explicaria**:
  - Para os Medidores Elétricos (Amperímetro e Voltímetro), ensinaria a regra do "Observador Invisível":
    - O Amperímetro quer contar os elétrons que passam na rua: precisa entrar na fila (ligação em SÉRIE). Para não engarrafar o trânsito, seu pedágio tem que ser livre de resistência ($R_A = 0$, resistência interna nula!). Se ligado por engano em paralelo, vira um curto-circuito violento!
    - O Voltímetro quer ver a diferença de altura entre dois prédios: olha de fora sem entrar na fila (ligação em PARALELO). Para não desviar nenhum elétron da rua principal, sua porta deve estar completamente trancada ($R_V = \infty$, resistência interna infinita!). Se ligado por engano em série, ele bloqueia o circuito e a corrente zera.
  - Para a Lei de Hubble ($v = H_0 d$), usar a analogia do bolo de passas assando: ao crescer a massa do bolo no forno, duas passas vizinhas afastam-se a uma velocidade pequena; duas passas situadas em pontas opostas afastam-se a uma velocidade muito maior, provando que quanto maior a distância $d$, maior é a velocidade de recessão aparente $v$, sem que nenhuma passa seja o "centro" do bolo.
  - Referências: OpenStax University Physics Vol 2 e Vol 3; Halliday, Resnick, Walker (Gravitação, Eletromagnetismo e Física Moderna); Tipler & Llewellyn (Física Moderna).
- **Forma**: Muito boa, quadros temáticos bem dosados.
- **Fixação**: 3 questões. É mandatório expandir a fixação para 8 a 10 questões, incluindo medidores ideais, transformadores, Lei de Hubble e marés.
- **Sugestão de ação**: REESCREVER PARTE (ampliação urgente da fixação de 3 para 8 a 10 questões contemplando os tópicos orfãos de fixação).

## Entre seções

A análise transversal das 41 seções de Física revela uma estrutura curricular densa, coerente e com alto rigor conceitual. No entanto, o exame da progressão do conhecimento e da navegação do estudante aponta algumas oportunidades cruciais de articulação interdisciplinar e harmonia taxonômica:

1. **Sobreposição de Cinemática e Dinâmica no Movimento Circular:**
   - A seção `movimento-circular-uniforme-forca-centripeta-transmissao` (Tema 2 - Cinemática) introduz e calcula a "força centrípeta" ($F_{cp} = m v^2 / R$) antes mesmo de o estudante ter estudado as Três Leis de Newton e o conceito formal de Força (Tema 3 - Dinâmica). Na sequência, a seção `forca-atrito-resultante-centripeta` (Tema 3) retoma o mesmo assunto sob a ótica da Dinâmica em curvas.
   - *Recomendação didática:* Manter o foco da seção do Tema 2 estritamente na Cinemática Angular e na Transmissão de Movimentos (período, frequência, $\omega$, $v = \omega R$, $a_{cp} = v^2/R$ e polias/engrenagens), remetendo a aplicação da 2ª Lei de Newton e o diagrama de forças da Resultante Centrípeta integralmente para a seção de Dinâmica, evitando que o aluno confunda resultante centrípeta com uma "nova força da natureza".

2. **Conexão Eletrostática $	o$ Circuitos $	o$ Eletromagnetismo:**
   - A transição entre `trabalho-energia-potencial-eletrostatico` e `corrente-eletrica-leis-ohm-associacao-resistores` é suave, mas ganharia enorme clareza se houvesse uma ponte explícita entre a Diferença de Potencial Eletrostática ($U = V_A - V_B$) e a Força Eletromotriz ($\mathcal{E}$) dos geradores reais.
   - Na seção `imas-magnetismo-terrestre-campo-magnetico-corrente`, há uma lacuna entre o campo magnético gerado por corrente e as forças magnéticas: a fixação cobra a trajetória circular de cargas em campos magnéticos ($R = rac{mv}{qB}$), mas o texto não aborda a Força de Lorentz ($ec{F}_m = q ec{v} 	imes ec{B}$). Essa força deve ser formalizada nessa seção ou em seção correlata.

3. **As Mega-Seções Enciclopédicas:**
   - Duas seções do acervo concentram volumes desproporcionais de conteúdo: `optica-geometrica-espelhos-refracao-lentes-instrumentos` (6.455 palavras) e `dinamica-nao-inercial-clima-eletricidade-universo` (6.749 palavras).
   - Enquanto as demais 39 seções têm em média 1.500 a 2.000 palavras, essas duas agregam de 6 a 8 capítulos inteiros em um único documento. A consequência direta foi a asfixia das suas baterias de fixação (apenas 3 questões cada, quando a regra do acervo exige de 8 a 10 questões para esse volume).
   - *Recomendação pedagógica de longo prazo:* Em uma futura revisão taxonômica de `_temas.json`, recomenda-se desmembrar Óptica em: 1) *Óptica Geométrica: Fundamentos, Reflexão e Espelhos*; 2) *Refração da Luz, Lentes Delgadas e Olho Humano*. E redistribuir os Tópicos Complementares para suas respectivas áreas-mãe: Medidores e CC/CA para Circuitos; Poder das Pontas e Blindagem para Eletrostática; Ciclo da Água para Termologia; e Marés/Cosmologia para Gravitação.

4. **Padronização Tipográfica de Fórmulas Matemáticas:**
   - Algumas seções mais antigas (especialmente `grandezas-fisicas-dimensoes-unidades` e `estudo-vetores`) utilizam texto simples e caracteres unicode (`N = x·10ʸ`, `[G] = M^a · L^b · T^c`, `R² = A² + B²`) em vez do padrão KaTeX da plataforma (`$N = x \cdot 10^y$`). A conversão progressiva para LaTeX/KaTeX garante uniformidade visual nos PDFs gerados e nas interfaces web.

---

## Fontes consultadas

Para fundamentar as recomendações didáticas, a formulação das chaves mnemônicas e a verificação do rigor físico e conceitual de todas as 41 seções, foram consultadas as seguintes fontes de referência científica e pedagógica aberta:

1. **OpenStax University Physics (Rice University) — Volumes 1, 2 e 3:**
   - *Volume 1:* Mechanics, Waves, and Acoustics (Units, Vectors, Motion Along a Straight Line, Two- and Three-Dimensional Motion, Newton's Laws of Motion, Work and Kinetic Energy, Linear Momentum and Collisions, Fixed-Axis Rotation, Static Equilibrium, Gravitation, Fluid Mechanics, Oscillations, Waves, Sound). https://openstax.org/details/books/university-physics-volume-1
   - *Volume 2:* Thermodynamics, Electricity, and Magnetism (Temperature and Heat, The Kinetic Theory of Gases, The First and Second Laws of Thermodynamics, Electric Charges and Fields, Gauss's Law, Electric Potential, Capacitance, Current and Resistance, Direct-Current Circuits, Magnetic Forces and Fields, Sources of Magnetic Fields). https://openstax.org/details/books/university-physics-volume-2
   - *Volume 3:* Optics and Modern Physics (The Nature of Light, Geometric Optics and Image Formation, Interference, Diffraction, Relativity, Photons and Matter Waves). https://openstax.org/details/books/university-physics-volume-3

2. **Khan Academy — Física Avançada e Ensino Médio:**
   - Módulos de Cinemática Escalar e Vetorial, Dinâmica e Leis de Newton, Trabalho e Energia, Eletrostática, Eletrodinâmica, Ondulatória e Óptica Geométrica. https://pt.khanacademy.org/science/physics

3. **Materiais Didáticos Abertos Universitários Brasileiros:**
   - **IFSC / USP (e-Física):** Roteiros de Física Experimental e Teórica (Mecânica dos Fluidos, Calorimetria, Óptica Geométrica e Física Ondulatória). http://efisica.if.usp.br/
   - **UFRGS (Instituto de Física):** Textos de Apoio ao Professor de Física e Simulações Computacionais (Cinemática Relativa, Gravitação e Eletromagnetismo). https://www.if.ufrgs.br/
   - **BIPM (Bureau International des Poids et Mesures):** *The International System of Units (SI)*, 9ª edição oficial (2019). https://www.bipm.org/en/publications/si-brochure

4. **Tratados Clássicos de Física Geral (Padrão de Validação):**
   - HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. *Fundamentos de Física*, Volumes 1 a 4. 10. ed. Rio de Janeiro: LTC, 2016.
   - SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. *Física*, Volumes 1 a 4. 14. ed. São Paulo: Pearson, 2016.
   - TIPLER, Paul A.; MOSCA, Gene. *Física para Cientistas e Engenheiros*, Volumes 1 a 3. 6. ed. Rio de Janeiro: LTC, 2009.
