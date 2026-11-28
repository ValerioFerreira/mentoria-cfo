# Química — auditoria didática (2026-11-27)

## Visão geral
- seções lidas: 77/77 · nota média: 4.62 · seções com erro de conteúdo conceitual: 0 · com descompasso em fixação: 0 · com lacunas/ajustes: 28 · seções nota 5: 48 · nota 4: 29 · nota 3: 0
- A disciplina de Química no acervo MentorIA conta com 77 seções de conhecimento organizadas em 14 grandes temas rigorosamente alinhados ao edital do CFO BM e dos principais vestibulares militares e civis do país: Matéria e Misturas, Estrutura Atômica, Tabela Periódica, Ligações Químicas e Forças Intermoleculares, Funções Inorgânicas, Reações e Cálculos Químicos, Soluções, Termoquímica e Cinética, Equilíbrio Químico, Eletroquímica, Radioatividade, Química Orgânica (Fundamentos, Funções e Isomeria), Reações Orgânicas e Química Aplicada (Polímeros, Siderurgia, Fogo e Produtos Perigosos).
- Os pontos fortes do acervo são expressivos:
  1. Rigor conceitual e fidelidade técnica de altíssimo nível (zero erros conceituais graves ou equações quimicamente inválidas nos textos-base);
  2. Baterias de fixação robustas, totalizando 284 questões (média de 3,7 questões por seção), todas com comentários detalhados e dissecando rigorosamente as alternativas incorretas e corretas;
  3. Excelente aderência contextual às atribuições operacionais do Corpo de Bombeiros Militar nas seções de Química Aplicada (fogo/combustão, toxicidade de fumaças, extintores, neutralização de vazamentos químicos e fichas FDS/FISPQ);
  4. Organização curricular lógica, partindo da estrutura atômica e molecular microscópica até as transformações macroscópicas, equilíbrios e processos industriais.
- Principais oportunidades de intervenção e prioridades identificadas na auditoria:
  1. **Padronização Tipográfica KaTeX em Fórmulas e Reações Químicas (FORMA):** Diversas seções recorrem intensamente a caracteres subscritos/sobrescritos Unicode (`H₂O`, `CO₂`, `SO₄²⁻`, `CH₃COOH`, `C₂H₆`) e setas de texto simples (`->`), em vez da formatação matemática KaTeX (`$H_2O$`, `$\text{SO}_4^{2-}$`, `$\text{CH}_3\text{COOH}$`, $\longrightarrow$). A uniformização visual para KaTeX/LaTeX é fundamental para a integridade tipográfica e legibilidade em dispositivos móveis e PDFs gerados.
  2. **Reforço de Questões em Seções Extensas (FIXACAO):** Seções extensas como `distribuicao-eletronica` (4.179 palavras), `estrutura-atomica-isotopos` (3.975 palavras) e `forcas-intermoleculares` (3.544 palavras) possuem 3 questões e podem receber +1 questão para respeitar plenamente a densidade regulamentar de fixação (1 questão a cada 800 palavras).
  3. **Aprofundamento Didático em Métodos Algorítmicos (DIDATICA):** Sistematização de métodos passo a passo nos temas de cálculo quantitativo (método da linha dupla espelhada na estequiometria, método do inventário iônico na hidrólise e tabela IER no equilíbrio químico).
  4. **Atualizações de Nomenclatura e Terminologia IUPAC:** Reforço pedagógico da numeração dos grupos de 1 a 18 da Tabela Periódica (contrastando com a antiga notação A/B), menção à substituição do termo 'semimetais/metaloides' e as recomendações de nomenclatura orgânica sistemática da IUPAC.

## Matéria, substâncias e misturas (quimica/materia-e-misturas)

### Matéria, substâncias e misturas — `quimica/materia-substancias-misturas`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A distinção conceitual entre matéria, corpo e objeto, a caracterização de substâncias puras (simples e compostas), o conceito de alotropia (formas alotrópicas do oxigênio e do carbono), a classificação de misturas (homogêneas e heterogêneas) e a determinação do número de fases em sistemas multifásicos estão corretos.
- **Lacunas**:
  1. A abordagem de dispersões coloidais e suspensões é excessivamente sintética, não destacando o Efeito Tyndall (espalhamento da luz em coloides) que é o principal teste macroscópico cobrado em bancas para diferenciar uma solução verdadeira de uma mistura coloidal.
  2. Falta um esquema de contagem de fases para sistemas fechados complexos contendo equilíbrio líquido-vapor ou gases miscíveis (enfatizando que misturas gasosas constituem invariavelmente uma única fase homogênea).
- **Didática**: Boa clareza expositiva, mas muito discursiva. Ganharia considerável impacto se integrasse representações submicroscópicas (esferas de Dalton representando átomos e moléculas) para que o candidato visualize concretamente a diferença entre uma mistura de gases simples ($N_2 + O_2$) e um gás composto ($NO_2$).
- **Como eu explicaria**:
  - Utilizaria o "Triângulo de Johnstone" do ensino de química: interligar o nível macroscópico (o que se observa no béquer), o nível microscópico/particulado (as bolinhas e moléculas) e o nível simbólico (as fórmulas químicas).
  - Explicaria a contagem de fases com a regra do "Passeio do Laser": aponte um apontador laser vermelho para o frasco. Se o raio atravessar invisível, é solução homogênea verdadeira ($< 1\text{ nm}$); se o trajeto do feixe brilhar iluminado na lateral (Efeito Tyndall), é dispersão coloidal ($1-1000\text{ nm}$); se as partículas forem visíveis a olho nu e precipitarem com o tempo, é suspensão heterogênea ($> 1000\text{ nm}$).
  - Referências: OpenStax Chemistry 2e (Capítulo 1: Essential Ideas - Seção 1.2 *Phases and Classification of Matter*; Seção 11.5 *Colloids*); IUPAC Gold Book (*allotrope*, *colloid*); Johnstone, A. H. (*Teaching of Chemistry - logical or psychological?*).
- **Forma**: Regular. Emprego recorrente de índices subscritos em formato texto/Unicode (`O₂`, `O₃`, `H₂O`, `NaCl`) no lugar da sintaxe matemática padronizada em KaTeX (`$O_2$`, `$O_3$`, `$H_2O$`, `$\text{NaCl}$`). Recomenda-se a migração para LaTeX.
- **Fixação**: Contém 4 questões, sendo 3 de múltipla escolha e 1 do Cebraspe em formato Certo/Errado (`tec_792351`). Todas as alternativas e justificativas conceituais foram redigidas com alto rigor técnico.
- **Sugestão de ação**: AJUSTES PONTUAIS (conversão para KaTeX e inserção do Efeito Tyndall).

### Fenômenos Físicos e Químicos — `quimica/fenomenos-fisicos-quimicos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. As definições de fenômeno físico (conservação da identidade molecular da matéria) e fenômeno químico (rearranjo de átomos com quebra e formação de novas ligações químicas), acompanhadas dos indícios macroscópicos (mudança de cor, liberação de gases, formação de precipitado, efeito térmico e emissão de luz) estão impecáveis.
- **Lacunas**: Não menciona brevemente as transformações nucleares, que completariam a visão das transformações da matéria e permitiriam contrastar a ordem de magnitude de energia liberada (física: $10^{-1}$ a $10^1\text{ kJ/mol}$; química: $10^2$ a $10^3\text{ kJ/mol}$; nuclear: $10^8\text{ kJ/mol}$).
- **Didática**: Muito boa. Os exemplos operacionais voltados para a rotina de bombeiros (evaporação da água no resfriamento vs combustão de materiais) conferem excelente ancoragem prática.
- **Como eu explicaria**:
  - Ensinaria a distinção microscópica fundamental: "No fenômeno físico, mexemos apenas nas ligações intermoleculares (as moléculas continuam as mesmas, só mudam de distância ou arranjo); no fenômeno químico, quebramos ligações intramoleculares covalentes ou iônicas, transformando as substâncias em novas espécies".
  - Desmistificaria a clássica pegadinha de concurso: "Mudar de cor nem sempre é fenômeno químico" (ex.: adicionar corante alimentar na água ou dissolver refresco em pó é fenômeno puramente físico de dispersão, enquanto a oxidação de ferro ou viragem de indicador ácido-base por reação de transferência de prótons é fenômeno químico).
  - Referências: Khan Academy (Propriedades físicas e químicas da matéria); OpenStax Chemistry 2e (Capítulo 1, Seção 1.3 *Physical and Chemical Properties*).
- **Forma**: Ótima. Diagramação clara e mapa conceitual em Mermaid bem estruturado. Converter pequenos índices Unicode para KaTeX.
- **Fixação**: 3 questões comentadas linha a linha, cobrindo aspectos conceituais e indícios experimentais de precipitação.
- **Sugestão de ação**: MANTER.

### Estados Físicos e Mudanças de Estado — `quimica/estados-fisicos-mudancas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 49)
- **Erros de conteúdo**: Nenhum. O modelo cinético-molecular dos estados fundamentais (sólido, líquido, gasoso), a termodinâmica das transições de fase (processos endotérmicos e exotérmicos), calor sensível versus calor latente, a anomalia volumétrica da água na solidificação, as modalidades de vaporização (evaporação, ebulição, calefação), a distinção física entre gás e vapor pela temperatura crítica ($T_c$), curvas de aquecimento de substâncias puras e misturas azeotrópicas/eutéticas e diagramas de fase estão perfeitamente explanados.
- **Lacunas**: Poderia incluir uma menção contextual ao plasma como quarto estado fundamental da matéria, haja vista sua relevância física em arcos voltaicos, raios atmosféricos e chamas de altíssima temperatura com as quais bombeiros militares lidam em emergências.
- **Didática**: Exemplar. A contextualização ecológica e operacional da anomalia da água (o gelo flutua preservando a vida subaquática e trinca encanamentos e blocos de motores no frio extremo) é didaticamente impecável.
- **Como eu explicaria**:
  - Apresentaria a matéria como um permanente "Cabo de Guerra Intermolecular": de um lado puxa a Energia Cinética Térmica ($k_B T$), que promove a agitação e desordem; do outro puxam as Forças Intermoleculares ($E_{pot}$), que promovem atração e coesão. No sólido, as forças vencem totalmente; no líquido, empatam dinamicamente; no gás, a agitação térmica vence com folga.
  - Para a curva de aquecimento, explicaria o patamar isotérmico da mudança de fase pela conservação de energia: "Durante a fusão ou ebulição, todo o calor fornecido é latente ($Q = m L$), sendo consumido para romper as forças intermoleculares ($\Delta E_{pot} > 0$), sem alterar a velocidade média das moléculas ($\Delta E_c = 0$), motivo pelo qual a temperatura permanece estritamente congelada".
  - Referências: OpenStax Chemistry 2e (Capítulo 10: *Liquids and Solids* - Seção 10.3 *Phase Transitions* e Seção 10.4 *Phase Diagrams*); Atkins, P., Jones, L. (*Princípios de Química*).
- **Forma**: Excelente estruturação com blocos de destaque e Mermaid. Padronizar algumas unidades em notação KaTeX ($^\circ\text{C}$, $\text{atm}$, $\text{kJ/mol}$).
- **Fixação**: 5 questões de concursos militares e vestibulares de ponta, analisando detalhadamente todas as opções e equívocos de bancas.
- **Sugestão de ação**: MANTER.

### Propriedades dos Materiais e Critérios de Pureza — `quimica/propriedades-materiais-pureza`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 10)
- **Erros de conteúdo**: Nenhum. Propriedades gerais versus específicas, grandezas intensivas versus extensivas, definição física e metrológica de densidade ($d = m/V$), método de determinação de volume por deslocamento em proveta e os critérios de pureza (constância dos pontos de fusão e ebulição e patamares térmicos nítidos) estão corretos.
- **Lacunas**: Não explora a dependência da densidade com a temperatura nos líquidos e gases (dilatação volumétrica usual onde $T \uparrow \implies V \uparrow \implies d \downarrow$), excetuando a anomalia da água na faixa de 0 a 4 °C.
- **Didática**: Muito boa. O uso do densímetro pelo princípio de Arquimedes e a resolução prática de problemas de densidade em callouts `[!resolvido]` e `[!pegadinha]` facilitam a apreensão do conteúdo.
- **Como eu explicaria**:
  - Utilizaria o mnemônico do "Triângulo da Densidade": tapando com o dedo a massa $m$ obtém-se $d \cdot V$; tapando $d$ obtém-se $m/V$; tapando $V$ obtém-se $m/d$.
  - Ensinaria o critério de pureza pela metáfora da "Identidade Digital": uma única propriedade intensiva isolada (como a densidade) não garante pureza absoluta (ex.: uma solução aquosa salina pode mimetizar a densidade de um óleo puro); apenas a tríade de propriedades invariantes (ponto de fusão constante + ponto de ebulição constante + densidade definida) sela a pureza da amostra.
  - Referências: OpenStax Chemistry 2e (Capítulo 1: *Essential Ideas* - Seção 1.4 *Measurements* e 1.6 *Mathematical Treatment of Measurement Results*); IUPAC Compendium of Analytical Nomenclature.
- **Forma**: Ótima clareza e uso correto de destaques pedagógicos.
- **Fixação**: 3 questões resolvidas passo a passo, incluindo o julgamento correto de item Cebraspe (`tec_736545`).
- **Sugestão de ação**: MANTER.

### Separação de Misturas — `quimica/separacao-misturas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 48)
- **Erros de conteúdo**: Nenhum. Classificação abrangente dos métodos mecânicos e físicos de separação: catação, tamisação/peneiração, levigação, separação magnética, flotação, dissolução fracionada, sublimação, sedimentação, decantação (com funil de bromo/separação), centrifugação, filtração simples e a vácuo, evaporação, destilação simples, destilação fracionada com coluna de Vigreux, liquefação fracionada, cromatografia e extração por solvente.
- **Lacunas**: Não detalha analiticamente o papel da centrifugação como força centrípeta aparente ($a_c = \omega^2 r$) que substitui a fraca aceleração da gravidade $g$, explicando a aceleração na sedimentação de coloides.
- **Didática**: Excelente estruturação por tipo de mistura (sólido-sólido, sólido-líquido, líquido-líquido homogêneo e heterogêneo).
- **Como eu explicaria**:
  - Apresentaria o "Algoritmo de Decisão de Separação em 3 Perguntas":
    1) O sistema é homogêneo ou heterogêneo?
    2) Quais são os estados físicos dos componentes envolvidos?
    3) Qual propriedade física difere drasticamente entre eles (tamanho de partícula $\rightarrow$ tamisação/filtração; densidade $\rightarrow$ decantação/flotação; solubilidade $\rightarrow$ dissolução fracionada/extração; ponto de ebulição $\rightarrow$ destilação)?
  - No tratamento de água para consumo, enfatizaria a sequência mnemônica dos quartéis: Coagulação (sulfato de alumínio) $\rightarrow$ Floculação $\rightarrow$ Decantação $\rightarrow$ Filtração (areia/antracito) $\rightarrow$ Desinfecção (cloração) e Fluoretação.
  - Referências: OpenStax Chemistry 2e (Capítulo 1 e 11); USP e-Aulas (Química Geral Experimental - Técnicas de Separação); Russell, J. B. (*Química Geral*).
- **Forma**: Ótima. Diagrama Mermaid ilustrativo e boa formatação.
- **Fixação**: 4 questões com cálculos estequiométricos de rendimento gravimétrico em filtração e análise de misturas complexas.
- **Sugestão de ação**: MANTER.

## Estrutura atômica (quimica/estrutura-atomica)

### Modelos Atômicos de Dalton a Rutherford — `quimica/modelos-atomicos-dalton-rutherford`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A sequência histórica da evolução atômica (atomismo grego, modelo corpuscular e leis ponderais de Dalton, raios catódicos e modelo de Thomson, raios canais de Goldstein e a descoberta do próton, partículas alfa e o experimento de espalhamento de Rutherford, modelo planetário e descoberta do nêutron por Chadwick) está descrita com precisão factual impecável.
- **Lacunas**: Não explicita a ordem de magnitude espacial comparativa entre o núcleo atômico e a eletrosfera (fator de escala de $10^4$ a $10^5$, ou $1\\text{ fm}$ vs $100\\text{ pm}$), que dá substância física à célebre afirmação de que a matéria é um imenso vazio.
- **Didática**: Excelente concatenação lógica. O texto apresenta cada modelo como resposta epistemológica necessária às limitações experimentais do modelo precedente.
- **Como eu explicaria**:
  - Utilizaria o roteiro pedagógico da "Tríade Causal da Ciência":
    1) O Fato Experimental Inexplicável;
    2) A Ruptura Conceitual;
    3) O Modelo Emergente e sua Limitação.
  - Para o experimento de Rutherford, usaria a clássica analogia do estádio do Maracanã: o estádio inteiro representa o volume da eletrosfera; uma formiga ou semente de uva no centro do gramado representa o núcleo massivo com carga positiva. Se dispararmos projéteis de canhão (partículas alfa), a imensa maioria atravessa as arquibancadas vazias sem desvio, mas qualquer tiro que acertar a semente ricocheteia violentamente para trás.
  - Referências: OpenStax Chemistry 2e (Capítulo 2: *Atoms, Molecules, and Ions* - Seção 2.2 *Evolution of Atomic Theory*); USP e-Aulas (Evolução dos Modelos Atômicos).
- **Forma**: Impecável. Figuras conceituais e Mermaid bem alinhados.
- **Fixação**: 3 questões clássicas de bancas militares e vestibulares, comentando a interpretação das partículas alfa e a identificação do número atômico.
- **Sugestão de ação**: MANTER.

### Modelo de Bohr e Subníveis de Energia — `quimica/modelo-de-bohr-subniveis`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. Os postulados de Bohr (quantização de órbitas circulares estacionárias, momento angular quantizado, emissão e absorção de fótons por saltos quânticos $\Delta E = h \cdot f$), o princípio físico do teste de chama para identificação de cátions metálicos, as contribuições de Sommerfeld (órbitas elípticas e subníveis $s, p, d, f$) e a transição para a mecânica quântica ondulatória (De Broglie, Princípio da Incerteza de Heisenberg e o orbital como região de máxima probabilidade de Schrödinger) estão impecáveis.
- **Lacunas**: Poderia apresentar de forma explícita a equação de Planck-Einstein que relaciona comprimento de onda e frequência ($\Delta E = \frac{h \cdot c}{\lambda}$), cobrada frequentemente em cálculos literais de espectrometria atômica.
- **Didática**: Muito boa. A conexão entre a física atômica dos saltos eletrônicos e o teste de chama utilizado em fogos de artifício e perícias de incêndio confere alto apelo didático.
- **Como eu explicaria**:
  - Ensinaria o modelo de Bohr pela metáfora do "Elevador Quântico": o elétron mora em um edifício onde o elevador só para nos andares numerados ($n=1, 2, 3...$), sendo fisicamente impossível parar no vão entre dois andares. Para subir ao andar superior, o passageiro precisa pagar a tarifa exata da passagem (absorver um fóton de energia $\Delta E$); ao descer de volta ao andar térreo mais estável, o elevador devolve a energia em forma de luz (emissão de um fóton).
  - Alerta supremo contra pegadinha de concurso: "O teste de chama NÃO emite luz quando o elétron é excitado pelo fogo! O fogo apenas fornece calor para o elétron subir; a luz visível colorida só é emitida no RETORNO espontâneo do elétron excitado para o seu nível fundamental de menor energia".
  - Referências: OpenStax Chemistry 2e (Capítulo 6: *Electronic Structure and Periodic Properties of Elements* - Seção 6.2 *The Bohr Model*); Khan Academy Química (Espectros atômicos e modelo de Bohr).
- **Forma**: Boa estruturação. Padronizar expressões físicas em KaTeX ($\Delta E = h \nu$).
- **Fixação**: 3 questões com análise pormenorizada de cada item, abordando orbitais por nível quântico principal ($n^2$) e modelos atômicos.
- **Sugestão de ação**: MANTER.

### Estrutura Atômica e Isótopos — `quimica/estrutura-atomica-isotopos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. As definições de número atômico ($Z$), número de massa ($A = Z + N$), espécies iônicas (cátions e ânions), relações atômicas (isótopos, isóbaros, isótonos e isoeletrônicos), cálculo de massa atômica média ponderada pela abundância isotópica natural e comparações de raio em séries isoeletrônicas estão perfeitamente corretos.
- **Lacunas**: A seção conta com 3.975 palavras e possui apenas 3 questões na fixação, gerando aviso do validador (a densidade regulamentar estipula 4 a 5 questões para esta extensão teórica).
- **Didática**: Muito boa clareza operacional na resolução guiada de problemas.
- **Como eu explicaria**:
  - Ensinaria as semelhanças nucleares pelo mnemônico visual das letras maiúsculas no meio da palavra:
    - Isóto**P**os: mesmo número de **P**rótons ($Z$ igual, $A$ diferente);
    - Isób**A**ros: mesmo número de massa **A** ($A$ igual, $Z$ diferente);
    - Isóto**N**os: mesmo número de **N**êutrons ($N = A - Z$ igual);
    - Isoe**LE**trônicos: mesmo número de **E**létrons.
  - Para a comparação de raios em espécies isoeletrônicas (como $O^{2-}, F^-, Na^+, Mg^{2+}, Al^{3+}$, todas com 10 elétrons), ensinaria a "Regra do Puxão Nuclear": todas as espécies têm a mesma nuvem de 10 elétrons; quem tiver o maior número de prótons no núcleo ($Al^{3+}$ com 13 prótons) puxa os elétrons com mais força para o centro, esmagando a nuvem e gerando o menor raio atômico/iônico: $Al^{3+} < Mg^{2+} < Na^+ < F^- < O^{2-}$.
  - Referências: OpenStax Chemistry 2e (Capítulo 2: *Atoms, Molecules, and Ions* - Seção 2.3 *Chemical Formulas*); Atkins & Jones (*Princípios de Química*).
- **Forma**: Regular. Uso expressivo de índices Unicode (`Fe²⁺`, `O²⁻`, `¹²C`) no lugar da sintaxe matemática padronizada KaTeX (`$\\text{Fe}^{2+}$`, `$O^{2-}$`, `${}^{12}C$`). Converter para KaTeX.
- **Fixação**: 3 questões comentadas linha a linha. Necessário adicionar 1 a 2 questões para suprir a régua editorial de densidade de exercícios.
- **Sugestão de ação**: AJUSTES PONTUAIS (+1 questão na fixação e conversão KaTeX).

### Distribuição Eletrônica — `quimica/distribuicao-eletronica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. O Diagrama de Linus Pauling e o princípio de Aufbau, a diferença crucial entre ordem energética e ordem geométrica (camada de valência mais externa), a distribuição eletrônica em íons (removendo elétrons primeiramente da camada mais externa e não do subnível mais energético!), as anomalias da família do cromo e cobre ($d^4 \rightarrow d^5$ e $d^9 \rightarrow d^{10}$), os 4 números quânticos ($n, l, m_l, m_s$), o Princípio da Exclusão de Pauli, a Regra de Hund e o magnetismo atômico (paramagnetismo vs diamagnetismo) estão apresentados com rigor de nível superior.
- **Lacunas**: Seção densa com 4.179 palavras e apenas 3 questões na fixação (aviso do validador, que sugere de 4 a 5 questões para cobrir números quânticos, íons e paramagnetismo conjuntamente).
- **Didática**: Excelente tratamento conceitual das anomalias de estabilidade por semipreenchimento e preenchimento total de orbitais $d$.
- **Como eu explicaria**:
  - Ensinaria a "Regra dos Dois Passos para Íons":
    - Passo 1: Faça SEMPRE a distribuição eletrônica do átomo neutro de partida pelo diagrama de Pauling;
    - Passo 2: Se for um cátion, retire os elétrons da última camada da casa (camada geométrica mais externa, maior valor de $n$), NUNCA do subnível mais energético interno! Exemplo: $Fe$ ($[Ar] 4s^2 3d^6$) $\rightarrow Fe^{2+}$ perde os 2 elétrons da camada 4s, ficando $[Ar] 3d^6$, e NÃO $[Ar] 4s^2 3d^4$.
  - Para a Regra de Hund, utilizaria a "Analogia dos Passageiros no Ônibus": quando passageiros entram num ônibus vazio, todo mundo prefere sentar sozinho numa poltrona com janelinha (orbitais degenerados ocupados com um único elétron e spins paralelos); somente quando não há mais poltronas individuais vazias é que alguém se senta ao lado de outro passageiro (emparelhamento com spins opostos).
  - Referências: OpenStax Chemistry 2e (Capítulo 6: *Electronic Structure and Periodic Properties of Elements* - Seção 6.3 e 6.4 *Electronic Structure of Atoms*); Brown, LeMay, Bursten (*Química: A Ciência Central*).
- **Forma**: Boa estruturação. Padronizar configurações eletrônicas em KaTeX ($1s^2 2s^2 2p^6$).
- **Fixação**: 3 questões bem comentadas. Adicionar 1 questão focada na dedução dos quatro números quânticos do elétron de diferenciação.
- **Sugestão de ação**: AJUSTES PONTUAIS (+1 questão na fixação e conversão KaTeX).

## Tabela periódica (quimica/tabela-periodica)

### Tabela Periódica — `quimica/tabela-periodica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A gênese histórica da classificação periódica (as tríades de Döbereiner, o parafuso telúrico de Chancourtois, a lei das oitavas de Newlands, a tabela periódica por massas atômicas de Mendeleev e a Lei Periódica moderna baseada em número atômico de Moseley), a estrutura em períodos (camadas quânticas $n=1$ a $7$) e grupos/famílias 1 a 18 da IUPAC, blocos $s, p, d, f$, a localização de elementos a partir da configuração eletrônica e a classificação geral (metais, ametais, gases nobres e lantanídeos/actinídeos) estão impecáveis.
- **Lacunas**: Deve explicitar a nota técnica da IUPAC que desaconselhou formalmente o uso do termo "semimetais/metaloides", reclassificando elementos como silício, germânio, arsênio e antimônio conforme o comportamento químico predominante, ressaltando simultaneamente que bancas militares e estaduais tradicionais ainda continuam utilizando a terminologia antiga.
- **Didática**: Muito boa. A correlação direta entre o elétron de diferenciação e o bloco da tabela facilita o entendimento da arquitetura periódica.
- **Como eu explicaria**:
  - Ensinaria o "GPS da Tabela Periódica":
    1) Período (Linha horizontal): é dado diretamente pelo maior número quântico principal $n$ da distribuição (número de camadas ocupadas);
    2) Família (Coluna vertical):
       - Se terminou em $s$ ou $p$ (elementos representativos): o grupo é a soma dos elétrons da última camada;
       - Se terminou em $d$ (transição externa): Grupo = elétrons de $s + d$;
       - Se terminou em $f$ (transição interna): pertence invariavelmente ao Grupo 3 (3º período B), na 6ª linha (lantanídeos) ou 7ª linha (actinídeos).
  - Referências: IUPAC Periodic Table of the Elements (Recomendações e atualizações); OpenStax Chemistry 2e (Capítulo 6: Seção 6.5 *Periodic Variations in Element Properties*); Atkins (*Princípios de Química*).
- **Forma**: Presença de setas ASCII (`->`) no texto explicativo que devem ser substituídas por KaTeX ($\longrightarrow$).
- **Fixação**: 3 questões comentadas cobrindo período, cerne de gás nobre e características dos metais alcalinoterrosos.
- **Sugestão de ação**: AJUSTES PONTUAIS (conversão KaTeX e esclarecimento formal sobre semimetais na IUPAC).

### Propriedades Periódicas — `quimica/propriedades-periodicas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. Variação periódica do raio atômico, contração do raio iônico em cátions e expansão em ânions, energia de ionização e o salto exponencial ao atingir a camada de cerne de gás nobre, afinidade eletrônica, eletronegatividade (escala de Pauling), eletropositividade, densidade atômica e pontos de fusão e ebulição (destacando anomalias no carbono diamante/grafite e tungstênio) estão explicados com rigor conceitual irrepreensível.
- **Lacunas**: Poderia apresentar a fórmula de Slater para a Carga Nuclear Efetiva ($Z_{ef} = Z - S$, onde $S$ é a constante de blindagem dos elétrons internos) em um callout complementar, fundamentando analiticamente por que o raio atômico decresce ao longo do mesmo período da esquerda para a direita.
- **Didática**: Altíssimo nível. A explicação da energia reticular nos compostos iônicos e sua vinculação à lei de Coulomb e raio iônico é excelente.
- **Como eu explicaria**:
  - Ensinaria todas as propriedades periódicas a partir de uma "Árvore de Decisão em Dois Níveis":
    - Nível 1: Quantas camadas o átomo tem? (descendo no grupo, mais camadas $n \\implies$ raio aumenta drasticamente, elétrons ficam mais soltos e a energia de ionização despenca);
    - Nível 2: Se o número de camadas é o mesmo (mesmo período), quem tem mais prótons no núcleo? ($Z_{ef}$ aumenta para a direita $\\implies$ atração nuclear mais forte esmaga a eletrosfera para o centro, reduzindo o raio e aumentando a energia de ionização e a eletronegatividade).
  - Para a energia de ionização sucessiva, ensinaria o método do "Degrau Gigante": fornecida uma sequência $EI_1 = 738, EI_2 = 1450, EI_3 = 7730\\text{ kJ/mol}$, o salto de $500\\%$ entre $EI_2$ e $EI_3$ revela imediatamente que o átomo possuía 2 elétrons na camada de valência (Grupo 2, como o magnésio), pois o 3º elétron precisou ser arrancado da camada interna completa de gás nobre.
  - Referências: OpenStax Chemistry 2e (Capítulo 6: Seção 6.5); Brown, LeMay, Bursten (*Química: A Ciência Central*); Khan Academy (Tendências periódicas).
- **Forma**: Padronizar setas de reações e fórmulas para KaTeX.
- **Fixação**: 3 questões ricas dissecando raio iônico, energia reticular e variações de ionização.
- **Sugestão de ação**: MANTER.

## Ligações químicas e forças intermoleculares (quimica/ligacoes-quimicas)

### Ligação Iônica — `quimica/ligacao-ionica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. As regras do octeto e do dueto, a escala de eletronegatividade e o critério de Pauling ($\Delta EN \ge 1,7$), o mecanismo de transferência efetiva de elétrons com formação de cátions e ânions, a formulação por neutralidade de cargas ($A_y B_x$), o arranjo em retículo cristalino tridimensional, a energia reticular (proporcional ao produto das cargas e inversamente proporcional à distância internuclear segundo a Lei de Coulomb) e as propriedades físicas macroscópicas (sólidos duros, quebradiços, altos pontos de fusão/ebulição e condução de corrente apenas quando fundidos ou em solução aquosa) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Muito clara.
- **Como eu explicaria**:
  - Explicaria a quebra mecânica dos sólidos iônicos com um diagrama de planos cristalinos: "Ao aplicar uma pancada mecânica com um martelo, uma camada de íons desliza ligeiramente em relação à camada inferior. Esse deslocamento microscópico coloca íons de mesma carga frente a frente ($+ \\leftrightarrow +$ e $- \\leftrightarrow -$), provocando uma força repulsiva eletrostática instantânea que estilhaça o cristal em planos de clivagem retos (fratura frágil)".
  - Explicaria a condução elétrica pelo critério dos portadores móveis: "Para conduzir corrente, precisamos de portadores de carga com liberdade de translação. No cristal sólido, os íons estão rigidamente travados no retículo por atração eletrostática; ao fundir (líquido) ou dissolver em água (solvatação), os íons ganham liberdade de movimento para migrar em direção aos polos elétricos".
  - Referências: OpenStax Chemistry 2e (Capítulo 7: *Chemical Bonding and Molecular Geometry* - Seção 7.1 *Ionic Bonding*); Atkins (*Princípios de Química*).
- **Forma**: Padronizar expressões iônicas em KaTeX.
- **Fixação**: 3 questões bem estruturadas, incluindo análise energética reticular e estequiometria iônica.
- **Sugestão de ação**: MANTER.

### Ligação Covalente e Estruturas de Lewis — `quimica/ligacao-covalente-lewis`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. O compartilhamento de pares eletrônicos entre átomos de ametais e hidrogênio, a caracterização de ligações simples, duplas e triplas ($\sigma$ e $\pi$), a modernização conceitual da antiga ligação coordenada/dativa (que é estruturalmente idêntica a uma ligação covalente simples comum), o método sistemático de 5 passos para desenho de estruturas de Lewis (contagem de elétrons de valência, esqueleto com ligações simples, preenchimento de octetos periféricos, alocação no átomo central e cálculo de carga formal: $CF = V - N - B/2$) e as exceções ao octeto (incompleto como $BeCl_2$ e $BF_3$, radicais livres e expansão de octeto como $PCl_5$ e $SF_6$) estão explicados com rigor impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O método da carga formal para decidir entre estruturas de ressonância equivalentes é de alto nível e essencial para provas militares.
- **Como eu explicaria**:
  - Ensinaria o "Roteiro dos 5 Passos de Lewis à Prova de Falhas":
    1) Some os elétrons de valência de todos os átomos (adicione carga se for ânion, subtraia se for cátion);
    2) Coloque o átomo menos eletronegativo no centro (nunca o hidrogênio);
    3) Ligue os átomos periféricos ao central por traços simples (cada traço gasta 2 elétrons);
    4) Complete o octeto de todos os ligantes periféricos com pares de elétrons isolados;
    5) Sobraram elétrons? Coloque-os como pares isolados no átomo central. Faltou elétron para o octeto central? Converta pares isolados periféricos em ligações duplas ou triplas.
  - Referências: OpenStax Chemistry 2e (Capítulo 7: Seção 7.2 *Covalent Bonding* e Seção 7.3 *Lewis Symbols and Structures*); IUPAC Gold Book (*covalent bond*, *formal charge*).
- **Forma**: Converter representações com índices e traços simples para diagramas KaTeX e fórmulas formatadas.
- **Fixação**: 3 questões comentando octeto incompleto e características de ligações.
- **Sugestão de ação**: MANTER.

### Geometria Molecular e Polaridade — `quimica/geometria-polaridade`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. Teoria de Repulsão dos Pares Eletrônicos da Camada de Valência (RPECV / VSEPR), classificação das geometrias moleculares (linear, angular, trigonal plana, piramidal, tetraédrica, bipirâmide trigonal, gangorra, forma de T, octaédrica e quadrado planar), soma vetorial dos momentos de dipolo de ligação e cálculo do momento dipolar resultante ($\vec{\mu}_R$) para determinação de moléculas polares e apolares estão impecáveis.
- **Lacunas**: Poderia destacar formalmente a hibridização do átomo central correlacionada a cada geometria (linear = $sp$, trigonal plana = $sp^2$, tetraédrica = $sp^3$, bipirâmide trigonal = $sp^3d$, octaédrica = $sp^3d^2$), preparando o terreno para a química orgânica.
- **Didática**: Muito boa. As tabelas relacionando o número de nuvens ligantes e pares isolados facilitam a visualização tridimensional.
- **Como eu explicaria**:
  - Ensinaria a distinção crucial entre Geometria Eletrônica e Geometria Molecular: "As nuvens eletrônicas sempre se repelem buscando a máxima distância angular. Mas na hora de nomear a molécula, os pares de elétrons isolados ficam invisíveis! Na amônia ($NH_3$) e na água ($H_2O$), o arranjo das nuvens é tetraédrico (4 nuvens); porém, como os elétrons livres exercem repulsão mais forte e não aparecem na foto dos núcleos atômicos, o $NH_3$ vira uma pirâmide e a água vira angular".
  - Na polaridade, a "Regra da Simetria Vetorial": se o átomo central estiver cercado por ligantes idênticos e NÃO possuir pares de elétrons isolados sobrando, a molécula é perfeitamente simétrica e os vetores de atração se anulam obrigatoriamente ($\vec{\mu}_R = \vec{0}$, apolar, como $CO_2, BF_3, CH_4, PCl_5, SF_6$). Se sobrar par de elétrons no centro com ligantes polares, ela é invariavelmente POLAR.
  - Referências: OpenStax Chemistry 2e (Capítulo 7: Seção 7.6 *Molecular Structure and Polarity*); Khan Academy (Geometria molecular VSEPR).
- **Forma**: Presença expressiva de mais de 160 ocorrências de fórmulas moleculares em texto puro ou com índices Unicode (`H₂O`, `NH₃`, `CO₂`, `CH₄`). Converter sistematicamente para KaTeX.
- **Fixação**: 3 questões comentadas de forma exemplar quanto ao cancelamento de dipolos vetoriais.
- **Sugestão de ação**: AJUSTES PONTUAIS (conversão maciça para KaTeX).

### Forças Intermoleculares — `quimica/forcas-intermoleculares`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. As três modalidades fundamentais de forças de Van der Waals (dispersão de London / dipolo induzido-dipolo induzido, dipolo permanente-dipolo permanente e ligações de hidrogênio), interações íon-dipolo na solvatação aquosa, hierarquia de intensidade das forças, anomalia dos pontos de ebulição dos hidretos moleculares dos grupos 15, 16 e 17 ($HF, H_2O, NH_3$), e influência da geometria molecular/área superficial em isômeros de cadeia (ramificado versus linear) estão corretos.
- **Lacunas**: Seção densa de 3.544 palavras com 3 questões na fixação (aviso do validador sugerindo 4 questões para cobrir plenamente solvatação e anomalias de ebulição).
- **Didática**: Muito clara. O contraste de pontos de ebulição entre isômeros de função (etanol vs éter dimetílico) é perfeito para fixar a força das ligações de hidrogênio.
- **Como eu explicaria**:
  - Ensinaria o mnemônico do "Super Ímã FON": a ligação de hidrogênio é a rainha das forças intermoleculares neutras. Ela exige hidrogênio covalentemente preso a Flúor, Oxigênio ou Nitrogênio interagindo com o par de elétrons de outro FON.
  - Para as forças de London em moléculas apolares, a analogia da "Piscina de Bolinhas": em uma fração infinitesimal de segundo, as nuvens eletrônicas em movimento caótico podem acumular mais elétrons em um lado da molécula, criando um dipolo instantâneo que induz o vizinho a polarizar. Quanto maior a molécula (maior massa molar e mais elétrons), mais polarizável e "mole" é essa nuvem, gerando dipolos induzidos mais fortes (explicando por que $F_2$ e $Cl_2$ são gases, $Br_2$ é líquido e $I_2$ é sólido nas CNTP!).
  - Referências: OpenStax Chemistry 2e (Capítulo 10: *Liquids and Solids* - Seção 10.1 *Intermolecular Forces*); Atkins (*Princípios de Química*).
- **Forma**: Padronizar as fórmulas químicas para KaTeX.
- **Fixação**: 3 questões comentadas detalhadamente. Adicionar +1 questão para suprir o mínimo regulamentar.
- **Sugestão de ação**: AJUSTES PONTUAIS (+1 questão e conversão KaTeX).

### Ligação Metálica — `quimica/ligacao-metalica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. O modelo do "mar de elétrons" (ou gás eletrônico deslocalizado), arranjo cristalino compacto de cátions metálicos, distinção entre substâncias metálicas puras e ligas metálicas (intersticiais como o aço $Fe-C$ e substitucionais como o latão $Cu-Zn$ e bronze $Cu-Sn$) e explicação microscópica das propriedades físicas dos metais (condutibilidade elétrica e térmica, brilho metálico, maleabilidade, ductilidade, densidade e altos pontos de fusão) estão perfeitamente explanados.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Muito boa. O contraste entre a maleabilidade dos metais e a fragilidade quebradiça dos sólidos iônicos é muito bem articulado.
- **Como eu explicaria**:
  - Utilizaria a metáfora do "Colchão Fluido de Elétrons": quando um ferreiro martela uma barra de ferro em brasa, os cátions metálicos deslizam uns sobre os outros, mas não se separam nem se estilhaçam porque o "mar de elétrons" é completamente fluido e deslocalizado, ajustando-se instantaneamente para preencher os vazios e manter a cola eletrostática coesa em qualquer deformação geométrica (maleabilidade e ductilidade).
  - Na condução térmica e elétrica: os elétrons livres funcionam como uma esteira expressa de transmissão de energia; ao aplicar uma ddp ou calor em uma extremidade, os elétrons livres colidem em cadeia transportando carga e vibração com velocidade ordens de grandeza superior à condução em isolantes.
  - Referências: OpenStax Chemistry 2e (Capítulo 10: Seção 10.5 *The Solid State of Matter*); Callister, W. D. (*Ciência e Engenharia de Materiais*).
- **Forma**: Muito boa. Diagramação clara.
- **Fixação**: 3 questões comentadas de forma primorosa sobre o modelo do mar de elétrons e ligas metálicas.
- **Sugestão de ação**: MANTER.

## Funções inorgânicas (quimica/funcoes-inorganicas)

### Número de Oxidação — `quimica/numero-de-oxidacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 42)
- **Erros de conteúdo**: Nenhum. A definição rigorosa de Nox (carga real em compostos iônicos e carga elétrica aparente/hipotética em compostos covalentes caso a ligação fosse 100% iônica), as regras fixas de atribuição (substância simples = 0; metais alcalinos = +1, alcalinoterrosos = +2; $Ag = +1, Zn = +2, Al = +3$; flúor = -1; hidrogênio = +1 na maioria e -1 em hidretos metálicos; oxigênio = -2 na maioria, -1 em peróxidos, -1/2 em superóxidos e +2 em $OF_2$), o cálculo algébrico em espécies neutras e íons poliatômicos e a identificação de semirreações de oxidação e redução com agentes oxidante e redutor estão impecáveis.
- **Lacunas**: Poderia demonstrar graficamente o método estrutural de determinação de Nox em fórmulas de Lewis (atribuindo os elétrons compartilhados ligação por ligação ao átomo mais eletronegativo), que é a base indispensável para a determinação de Nox em compostos orgânicos.
- **Didática**: Muito boa clareza no cálculo por equações de 1º grau.
- **Como eu explicaria**:
  - Ensinaria o mnemônico definitivo para não confundir os papéis redox: "QUEM SOFRE OXIDAÇÃO É O AGENTE REDUTOR; QUEM SOFRE REDUÇÃO É O AGENTE OXIDANTE" (o agente sempre promove a ação no OUTRO elemento).
  - Utilizaria a analogia financeira do Nox: "O elétron é como uma dívida monetária (carga negativa). Se você perde um elétron (perde uma dívida), seu saldo sobe (Nox aumenta $\\rightarrow$ oxidação). Se você ganha um elétron (adquire uma dívida), seu saldo despenca (Nox diminui $\\rightarrow$ redução)".
  - Referências: OpenStax Chemistry 2e (Capítulo 4: *Stoichiometry of Chemical Reactions* - Seção 4.2 *Redox Reactions*); IUPAC Gold Book (*oxidation number*).
- **Forma**: Padronizar as fórmulas químicas com subscritos em KaTeX.
- **Fixação**: 5 questões excelentes, incluindo 2 itens Cebraspe Certo/Errado (`tec_736550` e `tec_736552`) comentados com precisão.
- **Sugestão de ação**: MANTER.

### Teorias Ácido-Base — `quimica/teorias-acido-base`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. As três teorias fundamentais da acidez e basicidade (Arrhenius baseada na dissociação em meio aquoso liberando $H^+ / H_3O^+$ ou $OH^-$; Brønsted-Lowry baseada na transferência e aceitação de prótons $H^+$ com caracterização de pares conjugados ácido-base; Lewis baseada no par eletrônico como receptor/ácido ou doador/base) estão explicadas com rigor absoluto.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente. A identificação de pares conjugados na reação da amônia com ácido fluorídrico e a reação do $CO_2$ com a água sob a ótica de Lewis são muito didáticas.
- **Como eu explicaria**:
  - Utilizaria o "Diagrama de Conjuntos de Venn das Teorias":
    - Círculo menor: Arrhenius (estritamente meio aquoso e dependente de $H^+$ e $OH^-$);
    - Círculo intermediário: Brønsted-Lowry (engloba todos os de Arrhenius e expande para qualquer solvente ou fase gasosa, bastando haver troca de próton $H^+$);
    - Círculo maior envolvente: Lewis (engloba todos os anteriores e reações sem hidrogênio, como a coordenação de complexos metálicos e a ação de $BF_3$ e $AlCl_3$).
  - Regra de ouro dos pares conjugados: "Quanto mais forte for o ácido, mais fraca e estável será a sua base conjugada correspondente".
  - Referências: OpenStax Chemistry 2e (Capítulo 14: *Acid-Base Equilibria* - Seção 14.1 *Brønsted-Lowry Acids and Bases* e Seção 15.2 *Lewis Acids and Bases*); Khan Academy.
- **Forma**: Boa estruturação.
- **Fixação**: 3 questões comentando as três teorias com elevado rigor conceitual.
- **Sugestão de ação**: MANTER.

### Ácidos Inorgânicos — `quimica/acidos-inorganicos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. Classificação quanto à presença de oxigênio (hidrácidos e oxiácidos), quanto ao número de hidrogênios ionizáveis (ressaltando o caso clássico de pegadinha do $H_3PO_3$ diprótico e $H_3PO_2$ monoprótico, cujos hidrogênios ligados diretamente ao fósforo não se ionizam), força ácida (grau de ionização $\alpha$, ordem dos hidrácidos $HI > HBr > HCl \gg HF$ e regra empírica de Pauling para oxiácidos $H_a EO_b$: $m = b - a$), volatilidade e nomenclatura oficial IUPAC (hidrácidos com sufixo -ídrico e oxiácidos com per...ico, ico, oso, hipo...oso) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A inclusão dos fosfitos e hipofosfitos com suas respectivas estruturas moleculares evita a pegadinha mais letal de bancas examinadoras sobre o número de hidrogênios ionizáveis.
- **Como eu explicaria**:
  - Ensinaria a nomenclatura dos oxiácidos pela "Família dos 5 Ácidos Padrão" (todos terminados em -ICO):
    - $HClO_3$ (clór**ico**), $H_2SO_4$ (sulfúr**ico**), $HNO_3$ (nítr**ico**), $H_3PO_4$ (fosfór**ico**), $H_2CO_3$ (carbôn**ico**);
    - A partir do padrão: $+1$ oxigênio = **PER**...**ICO**; $-1$ oxigênio = ...**OSO**; $-2$ oxigênios = **HIPO**...**OSO**.
  - Para a força dos hidrácidos, a explicação do raio atômico: descendo no grupo 17 ($HF \ll HCl < HBr < HI$), o raio do halogênio cresce, a ligação $H-X$ fica mais longa e fraca, permitindo que a água arranque o $H^+$ com muito mais facilidade (aumentando a força ácida).
  - Referências: OpenStax Chemistry 2e (Capítulo 14); Atkins & Jones (*Princípios de Química*).
- **Forma**: Padronizar fórmulas em KaTeX.
- **Fixação**: 3 questões comentadas, incluindo 2 itens Cebraspe Certo/Errado (`tec_792284` e `tec_792270`).
- **Sugestão de ação**: MANTER.

### Bases Inorgânicas — `quimica/bases-inorganicas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. Definição segundo Arrhenius, nomenclatura sistemática (hidróxido de... com sufixos -oso/-ico ou algarismos romanos para metais com nox variável), classificação quanto ao número de hidroxilas, solubilidade e força (metais alcalinos e alcalinoterrosos formando bases fortes e solúveis, excetuando a baixa solubilidade de $Mg(OH)_2$ e o caráter anfótero de $Be(OH)_2$, e o hidróxido de amônio $NH_4OH$ como base solúvel e fraca), principais bases no cotidiano e na indústria ($NaOH, Ca(OH)_2, Mg(OH)_2, NH_4OH$) e a ação de indicadores ácido-base (fenolftaleína, tornassol) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Muito boa correlação prática com a cal hidratada na construção civil e o leite de magnésia como antiácido estomacal.
- **Como eu explicaria**:
  - Destacaria a clássica "Tríade da Cal", que confunde candidatos em provas de bombeiros e peritos:
    1) Calcário: $CaCO_3$ (sal insolúvel presente no mármore e conchas);
    2) Cal virgem / cal viva: $CaO$ (óxido básico obtido por pirólise do calcário);
    3) Cal hidratada / cal extinta / cal apagada: $Ca(OH)_2$ (base formada pela reação vigorosamente exotérmica da cal viva com a água).
  - Para as propriedades de força e solubilidade, a exceção do $NH_4OH$: "Todas as bases de metais alcalinos são fortes e solúveis; todas as bases dos demais metais são fracas e praticamente insolúveis; a única base que é solúvel e FRACA é o hidróxido de amônio".
  - Referências: OpenStax Chemistry 2e (Capítulo 4 e 14); Khan Academy.
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões comentando correção de pH de solo com calcário e propriedades das bases.
- **Sugestão de ação**: MANTER.

### Sais Inorgânicos — `quimica/sais-inorganicos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. Conceituação de sal como produto de neutralização ácido-base, tipos de sal (normais/neutros, hidrogenossais/ácidos, hidroxissais/básicos e sais duplos/mistos), regras de nomenclatura a partir do ácido formador (ídrico $\rightarrow$ eto, ico $\rightarrow$ ato, oso $\rightarrow$ ito), caráter ácido-base de soluções salinas por hidrólise, regras gerais de solubilidade em água e as condições fundamentais para ocorrência de reações de dupla troca (formação de precipitado insolúvel, gás volátil ou eletrólito fraco/água) estão plenamente corretos.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente uso da regra mnemônica tradicional para sufixos de sais ("mosquito teimoso te mato te pico te meto no bico do pato").
- **Como eu explicaria**:
  - Ensinaria as condições de ocorrência de dupla troca pela "Regra da Saída do Baile": na reação $AB(aq) + CD(aq) \rightarrow AD + CB$, se todos os íons continuarem completamente solúveis e dissociados na água, nenhuma transformação química real ocorreu (houve apenas uma mistura mecânica de íons espectadores). Para que a reação avance espontaneamente, pelo menos um dos produtos gerados precisa sair da solução aquosa:
    1) Saindo por baixo: formação de sólido insolúvel precipitado ($AgCl, BaSO_4, CaCO_3$);
    2) Saindo por cima: desprendimento de gás volátil ($CO_2, SO_2, H_2S$);
    3) Unindo-se fortemente: formação de molécula covalente pouco ionizada ($H_2O, CH_3COOH$).
  - Referências: OpenStax Chemistry 2e (Capítulo 4: Seção 4.2 *Precipitation Reactions*); Brown, LeMay, Bursten (*Química: A Ciência Central*).
- **Forma**: Converter fórmulas moleculares e iônicas para KaTeX.
- **Fixação**: 3 questões comentando hidrogenossais de ácidos polipróticos e reações de liberação de gases.
- **Sugestão de ação**: MANTER.

### Óxidos — `quimica/oxidos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A definição formal de óxidos (compostos binários onde o oxigênio é o elemento mais eletronegativo, excluindo $OF_2$ e $O_2F_2$), a classificação sistemática em óxidos básicos (metais com Nox +1 e +2 reagindo com água gerando base e com ácido gerando sal e água), óxidos ácidos/anidridos (ametais ou metais com altos Nox $+5, +6, +7$ reagindo com água gerando oxiácidos e com base gerando sal e água), óxidos anfóteros ($Al_2O_3, ZnO$), óxidos neutros ($CO, NO, N_2O$), peróxidos e superóxidos, óxidos duplos/mistos ($Fe_3O_4$) e os fenômenos ambientais da chuva ácida ($SO_2, SO_3, NO_2$) estão expostos com clareza e fidelidade técnica impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Muito rica a contextualização das emanações gasosas em incêndios florestais e urbanos (geração de $CO$ tóxico e $CO_2$ asfixiante).
- **Como eu explicaria**:
  - Ensinaria o filtro seletivo dos óxidos neutros pelo mnemônico "C-O-N-O-N2O": memorize apenas esses três ($CO, NO, N_2O$). Eles são neutros/indiferentes: não reagem com água, não reagem com ácidos e não reagem com bases em condições ambientes!
  - Todos os demais óxidos do concurso seguem a regra da eletronegatividade:
    - Metal com Nox baixo (+1, +2) = Óxido Básico (forma hidróxido com água);
    - Ametal ou metal com Nox alto (+5, +6, +7, como $CrO_3, Mn_2O_7$) = Óxido Ácido/Anidrido (forma ácido com água);
    - $Al_2O_3$ e $ZnO$ = Óxidos Anfóteros (reagem com ácidos fortes e bases fortes).
  - Referências: OpenStax Chemistry 2e (Capítulo 4 e 18); Khan Academy.
- **Forma**: Padronizar reações em KaTeX.
- **Fixação**: 3 questões bem estruturadas sobre óxidos anfóteros, chuva ácida e neutralização de óxidos básicos.
- **Sugestão de ação**: MANTER.

## Reações e cálculos químicos (quimica/reacoes-e-calculos)

### Classificação das Reações Químicas — `quimica/classificacao-reacoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. As quatro categorias clássicas de reações inorgânicas (síntese/adição, análise/decomposição — térmica/pirólise, elétrica/eletrólise, luminosa/fotólise —, simples troca/deslocamento e dupla troca/metátese), a fila de reatividade eletroquímica dos metais e dos ametais e o reconhecimento transversal de reações de oxirredução estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O quadro comparativo de reatividade metálica ($K > Ba > Ca > Na > Mg > Al > Zn > Fe > Ni > Pb > H > Cu > Hg > Ag > Pt > Au$) e a condição de deslocamento de hidrogênio em ácidos por metais situados antes do $H$ na fila é excelente.
- **Como eu explicaria**:
  - Ensinaria o deslocamento simples pela "Regra do Assalto Químico": o metal mais reativo (mais eletropositivo, que quer perder elétrons com mais voracidade) ataca o cátion do metal menos reativo que está confortavelmente acomodado no sal aquoso, expulsando-o para a forma metálica elementar insolúvel. Se jogarmos ferro metálico em solução de sulfato de cobre ($CuSO_4$), o ferro expulsa o cobre ($Fe + CuSO_4 \rightarrow FeSO_4 + Cu$). Mas se jogarmos uma moeda de prata em solução de sulfato de ferro, nada acontece, pois a prata é nobre e menos reativa que o ferro.
  - Referências: OpenStax Chemistry 2e (Capítulo 4: Seção 4.2 *Classifying Chemical Reactions*); Khan Academy.
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas, dissecando decomposição, simples troca e precipitados de dupla troca.
- **Sugestão de ação**: MANTER.

### Balanceamento por Tentativas e Método Algébrico — `quimica/balanceamento-tentativas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A fundamentação física na conservação das massas de Lavoisier e na conservação do número de átomos de cada elemento, a proibição absoluta de alterar os índices numéricos das fórmulas químicas, a leitura correta de parênteses estequiométricos, o método prático das tentativas regido pela ordem mnemônica MACHO (Metais $\rightarrow$ Ametais $\rightarrow$ Carbono $\rightarrow$ Hidrogênio $\rightarrow$ Oxigênio) e o manejo de coeficientes fracionários com eliminação posterior por multiplicação estão plenamente explicados.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A regra do MACHO é dissecada com múltiplos exemplos progressivos, desde reações simples até compostos poliatômicos complexos.
- **Como eu explicaria**:
  - Utilizaria a metáfora do "Inventário de Caixas Fechadas": os índices das fórmulas químicas representam a composição interna da caixa (se você mudar o índice de $H_2O$ para $H_2O_2$, você trocou água potável por água oxigenada venenosa!). Os coeficientes estequiométricos representam quantos pacotes inteiros você coloca na prateleira.
  - Justificaria por que o Oxigênio fica invariavelmente por último na regra MACHO: o oxigênio é o átomo mais disperso na maioria das reações químicas (aparece em múltiplos reagentes e produtos simultaneamente). Ao ajustar metais, ametais, carbono e hidrogênio primeiro, o oxigênio fecha o balanço espontaneamente na última etapa sem esforço algébrico.
  - Referências: OpenStax Chemistry 2e (Capítulo 4: Seção 4.1 *Writing and Balancing Chemical Equations*); Khan Academy (Balanceamento de equações).
- **Forma**: Presença de mais de 200 fórmulas com subscritos em Unicode. Recomenda-se a conversão gradual para KaTeX.
- **Fixação**: 5 questões ricas cobrindo coeficientes fracionários, compostos iônicos e termólise de nitratos.
- **Sugestão de ação**: MANTER.

### Balanceamento de Reações de Oxirredução — `quimica/balanceamento-redox`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 42)
- **Erros de conteúdo**: Nenhum. O método clássico da variação do número de oxidação ($\Delta Nox = \text{variação de Nox} \times \text{maior atomicidade}$ do elemento na fórmula), a inversão dos $\Delta Nox$ como coeficientes estequiométricos cruzados, o balanceamento de espécies que desempenham dupla função na reação (como o $HNO_3$ atuando simultaneamente como agente oxidante e ácido salificante em reações com metais), e o Método do Íon-Elétron (semirreações em meio ácido com adição de $H^+$ e $H_2O$, e em meio básico com adição de $OH^-$ e $H_2O$) estão desenvolvidos com profundidade e rigor metodológico irretocáveis.
- **Lacunas**: Nenhuma relevante (seção exemplar com 5.335 palavras).
- **Didática**: Extraordinária clareza na distinção entre o balanceamento de equações moleculares completas e equações iônicas líquidas.
- **Como eu explicaria**:
  - Estruturaria o roteiro operacional do Método Íon-Elétron (fundamental para provas do CFO BM e vestibulares militares) no algoritmo infalível de 6 passos:
    1) Separe as semirreações de oxidação e de redução;
    2) Balanceie os elementos que mudam de Nox;
    3) Balanceie os átomos de oxigênio adicionando moléculas de $H_2O$ no lado deficitário;
    4) Balanceie os átomos de hidrogênio adicionando íons $H^+$ (em meio ácido);
    5) Balanceie as cargas elétricas adicionando elétrons ($e^-$) no lado de maior carga positiva;
    6) Multiplique as duas equações para igualar os elétrons cedidos e recebidos, e some-as cancelando os elétrons.
    (Se o meio for básico, adicione o mesmo número de íons $OH^-$ em ambos os lados para neutralizar os $H^+$ em moléculas de água).
  - Referências: OpenStax Chemistry 2e (Capítulo 17: *Electrochemistry* - Seção 17.1 *Balancing Oxidation-Reduction Reactions*); Skoog (*Fundamentos de Química Analítica*).
- **Forma**: Regular. Mais de 350 fórmulas em texto puro ou Unicode. Necessário converter sistematicamente para KaTeX.
- **Fixação**: 6 questões de concursos de alto nível, dissecando detalhadamente a reação redox do bafômetro com dicromato de potássio, reações com permanganato e semirreações iônicas.
- **Sugestão de ação**: MANTER.

### Massa Atômica, Massa Molar e Leis Ponderais — `quimica/massa-atomica-leis-ponderais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A definição metrológica da unidade de massa atômica ($1\\text{ u} = 1/12$ da massa do átomo de $^{12}C$), a distinção entre massa atômica isotópica e massa atômica média dos elementos (média ponderada pela abundância natural), massa molecular e massa fórmula, densidade relativa de gases ($d_A / d_B = M_A / M_B$) e as Leis Ponderais clássicas (Lei da Conservação das Massas de Lavoisier, Lei das Proporções Definidas de Proust, Lei das Proporções Múltiplas de Dalton e Lei Volumétrica de Gay-Lussac) estão explicadas com clareza e precisão histórica.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Muito boa. A correlação entre a lei das proporções múltiplas de Dalton e a existência de diferentes óxidos de um mesmo elemento ($CO$ e $CO_2$) é apresentada com clareza.
- **Como eu explicaria**:
  - Utilizaria a "Analogia da Receita de Bolo Químico":
    - Lavoisier: Se você misturar 500 g de farinha, 300 g de açúcar e 200 g de ovos numa tigela fechada, o bolo assado terá rigorosamente 1.000 g (a massa não se cria nem se destrói);
    - Proust: Se para 1 bolo a receita exige 2 xícaras de farinha para 1 xícara de açúcar (proporção 2:1), para fazer 3 bolos você gastará exatamente 6 xícaras de farinha e 3 de açúcar; se colocar 4 xícaras de açúcar, 1 xícara sobrará intocada no fundo da tigela (reagente em excesso);
    - Dalton: Fixando a massa de carbono em 12 g, ele pode se unir a 16 g de oxigênio para formar $CO$ ou a 32 g de oxigênio para formar $CO_2$. A razão entre as massas de oxigênio é $16/32 = 1/2$, uma fração de números inteiros e pequenos.
  - Referências: OpenStax Chemistry 2e (Capítulo 2: Seção 2.1 *Early Ideas in Atomic Theory*); Khan Academy.
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões comentadas linha a linha, cobrindo conservação de massa, proporções múltiplas e difusão gasosa de Graham.
- **Sugestão de ação**: MANTER.

### Mol, Massa Molar e Volume Molar — `quimica/mol-massa-molar-volume-molar`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A definição moderna do mol segundo a revisão do Sistema Internacional da IUPAC (2019: número exato de $6,02214076 \times 10^{23}$ entidades elementares), a Constante de Avogadro ($N_A$), a massa molar ($M$, em $\\text{g/mol}$) como ponte quantitativa entre o mundo microscópico e a balança macroscópica, o cálculo da quantidade de matéria ($n = m / M$), o volume molar dos gases ideais nas CNTP ($22,7\\text{ L/mol}$ a $0^\\circ\\text{C}$ e $1\\text{ bar}$ segundo a IUPAC moderna, e o clássico $22,4\\text{ L/mol}$ a $1\\text{ atm}$ amplamente cobrado em certames) estão perfeitamente elucidados.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A visualização do mol como o grande elo de conversão entre massa, partículas e volume é didaticamente impecável.
- **Como eu explicaria**:
  - Ensinaria o "Trevo de 4 Folhas do Mol": o Mol ($n$) é a praça central de rotatória obrigatória de toda a química. É expressamente proibido transitar de Gramas direto para Litros ou de Moléculas para Gramas sem passar pelo centro do Mol:
    - De Gramas $\\leftrightarrow$ Mol: divide ou multiplica pela Massa Molar ($M$ em g/mol);
    - De Entidades (átomos/moléculas) $\\leftrightarrow$ Mol: divide ou multiplica por $6,02 \\times 10^{23}$;
    - De Volume gasoso nas CNTP $\\leftrightarrow$ Mol: divide ou multiplica por $22,4\\text{ L/mol}$.
  - Usaria a metáfora da "Dúzia do Químico": assim como 1 dúzia significa invariavelmente 12 unidades (seja de ovos ou de elefantes, com massas totalmente discrepantes), 1 mol significa invariavelmente $6,02 \\times 10^{23}$ entidades (seja 1 mol de $H_2$ com 2 g ou 1 mol de $U$ com 238 g).
  - Referências: IUPAC (*Brief Guide to the Fundamental Scales of Chemistry and SI Units*); OpenStax Chemistry 2e (Capítulo 3: *Composition of Substances and Solutions* - Seção 3.1 *Formula Mass and the Mole Concept*).
- **Forma**: Padronizar notação científica e unidades em KaTeX.
- **Fixação**: 3 questões comentadas analisando volume molar, densidade e conversão de ordens de grandeza.
- **Sugestão de ação**: MANTER.

### Gases Ideais — `quimica/gases-ideais`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 10)
- **Erros de conteúdo**: Nenhum. As variáveis de estado termodinâmicas ($P, V, T$ em Kelvin), a equação geral dos gases para massa constante ($\frac{P_1 V_1}{T_1} = \frac{P_2 V_2}{T_2}$), as transformações particulares (isotérmica de Boyle-Mariotte, isobárica de Charles e isocórica de Gay-Lussac), a Equação de Estado de Clapeyron ($P V = n R T$), a dedução da densidade absoluta de um gás ($P M = d R T$), misturas gasosas e a Lei de Dalton das pressões parciais ($P_i = X_i P_{total}$) estão expostas com clareza cristalina.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A síntese dos comportamentos gasosos e a dedução da densidade são excelentes para resolução rápida de provas.
- **Como eu explicaria**:
  - Ensinaria as transformações particulares pela técnica da "Variável Ocultada":
    - Cobriu a Temperatura (Isotérmica): $P \\cdot V = \\text{cte}$ (espremer o êmbolo da seringa $\\rightarrow$ diminui o volume, a pressão sobe);
    - Cobriu a Pressão (Isobárica): $V / T = \\text{cte}$ (aquecer um balão $\\rightarrow$ o gás expande o volume);
    - Cobriu o Volume (Isocórica/Isométrica): $P / T = \\text{cte}$ (panela de pressão aquecida $\\rightarrow$ a pressão interna sobe proporcionalmente à temperatura absoluta).
  - Para a densidade gasosa, o mnemônico militar tradicional para a dedução da fórmula $P M = d R T$: *"Por Menor Densidade, Respire Tranquilo"*, demonstrando que o ar quente menos denso sobe, acumulando fumaça e gases tóxicos no teto em incêndios confinados (princípio basilar de sobrevivência e combate a incêndios do Corpo de Bombeiros).
  - Referências: OpenStax Chemistry 2e (Capítulo 9: *Gases* - Seção 9.2 *Relating Pressure, Volume, Amount, and Temperature: The Ideal Gas Law*); Halliday & Resnick (*Física 2 - Termodinâmica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões comentando aplicação direta de Clapeyron, estequiometria com gases e lei de Dalton.
- **Sugestão de ação**: MANTER.

### Estequiometria — `quimica/estequiometria`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. O significado físico dos coeficientes estequiométricos como proporção molar imutável, o roteiro sistemático de resolução em 4 etapas (equação balanceada, identificação dos dados e incógnitas, montagem da linha teórica e linha real, e resolução da regra de três), e todas as modalidades clássicas de relações estequiométricas (mol-mol, massa-massa, massa-volume de gás, massa-número de moléculas e volume-volume nas mesmas condições de pressão e temperatura segundo a hipótese de Avogadro) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente clareza na regra de três estruturada.
- **Como eu explicaria**:
  - Ensinaria o "Método da Dupla Linha com Unidades Espelhadas":
    - Linha 1 (Teoria da Equação Química): Coeficiente balanceado $\\times$ Unidade padrão correspondente (se o enunciado pediu massa, use a Massa Molar em gramas; se pediu volume de gás nas CNTP, use 22,4 L; se pediu moléculas, use $6,02 \\times 10^{23}$; se pediu mols, use o próprio coeficiente);
    - Linha 2 (Dados Reais do Enunciado): valor numérico fornecido e a incógnita $X$ posicionada exatamente embaixo da substância procurada.
    - Regra de Ouro: "A unidade da Linha 1 DEVE ser rigorosamente idêntica à unidade da Linha 2 na mesma coluna vertical! Grama embaixo de grama, litro embaixo de litro, mol embaixo de mol". Isso blinda o candidato contra qualquer erro de conversão dimensional.
  - Referências: OpenStax Chemistry 2e (Capítulo 4: Seção 4.3 *Reaction Stoichiometry*); Khan Academy (Cálculos estequiométricos).
- **Forma**: Padronizar reações químicas para KaTeX.
- **Fixação**: 4 questões com cálculos completos envolvendo massas molares, número de Avogadro e combustão orgânica.
- **Sugestão de ação**: MANTER.

### Rendimento, Pureza e Excesso — `quimica/rendimento-pureza-excesso`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. A identificação matemática rigorosa do reagente limitante e do reagente em excesso (dividindo o número de mols fornecido pelo respectivo coeficiente estequiométrico: o menor quociente define o limitante absoluto que comanda todo o cálculo!), o cálculo de pureza de matérias-primas e reagentes industriais (a fração impura não reage, sendo descontada antes do cálculo estequiométrico), o rendimento real versus rendimento teórico ($\eta < 100\%$, sendo aplicado sobre os produtos teóricos ao final do processo), e reações químicas em sequência/consecutivas estão desenvolvidos com perfeição metodológica.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Tema nuclear com altíssima incidência em certames militares, abordado com profundidade e rigor analítico exemplares.
- **Como eu explicaria**:
  - Ensinaria a analogia do "Cachorro-Quente do Químico": se você dispõe de 10 pães e apenas 6 salsichas, quantos cachorros-quentes completos pode preparar? Exatamente 6! A salsicha acabou primeiro e determinou a quantidade máxima de produto gerado (ela é o reagente limitante); os 4 pães que sobraram constituem o reagente em excesso.
  - O "Roteiro Cronológico da Pureza e do Rendimento":
    1) Pureza se calcula no COMEÇO: a impureza é estéril, desconte a impureza antes de entrar na estequiometria da reação;
    2) O reagente limitante dita a regra de três no MEIO do processo;
    3) Rendimento se calcula no FINAL: a reação real nunca atinge 100% de rendimento na prática por perdas mecânicas ou reações paralelas; calcule o produto teórico máximo a 100% e aplique o rendimento real percentual como último passo.
  - Referências: OpenStax Chemistry 2e (Capítulo 4: Seção 4.4 *Reaction Yields*); Atkins & Jones (*Princípios de Química*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões ricas envolvendo pureza gravimétrica de magnésio, precipitação quantitativa de fosfato e titulação com reagente comercial impuro.
- **Sugestão de ação**: MANTER.

### Determinação de Fórmulas Químicas — `quimica/formula-molecular`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. Os três níveis de formulação química (fórmula centesimal/percentual, fórmula mínima/empírica e fórmula molecular), o método analítico de conversão dos dados elementares obtidos em combustão orgânica ($CO_2$ e $H_2O$) para a proporção estequiométrica em mols de átomos, a simplificação pelo menor valor para obtenção de inteiros e a relação matemática entre a massa molar molecular e a massa da fórmula mínima ($k = M_{\text{molecular}} / M_{\text{mínima}}$) estão corretos.
- **Lacunas**: O aviso do validador aponta 8 quadros de destaque na seção, fragmentando excessivamente o fluxo de leitura contínua do texto, recomendando condensar blocos explicativos afins.
- **Didática**: Muito boa clareza no método algorítmico da tabela de 4 passos.
- **Como eu explicaria**:
  - Apresentaria a "Tabela de 4 Passos da Análise Elementar":
    - Passo 1: Suponha uma amostra de exatamente 100 g (as porcentagens viram massas em gramas);
    - Passo 2: Converta a massa de cada elemento em quantidade de matéria ($n = m / M_A$);
    - Passo 3: Divida todos os números de mols obtidos pelo MENOR valor encontrado (se algum valor terminar em fração decimal como $,5$ ou $,33$, multiplique todos por 2 ou 3 para obter inteiros); essa é a Fórmula Mínima;
    - Passo 4: Calcule a massa da fórmula mínima e divida a massa molar real do composto (dada no enunciado) pela massa mínima. Multiplique os índices pelo fator inteiro $k$ para obter a Fórmula Molecular definitiva.
  - Referências: OpenStax Chemistry 2e (Capítulo 3: Seção 3.2 *Determining Empirical and Molecular Formulas*); Khan Academy.
- **Forma**: Condensar o número excessivo de callouts e padronizar fórmulas em KaTeX.
- **Fixação**: 4 questões com deduções detalhadas de fórmulas mínimas e moleculares de hidrocarbonetos e óxidos metálicos.
- **Sugestão de ação**: AJUSTES PONTUAIS (condensação de callouts e conversão KaTeX).

## Soluções (quimica/solucoes)

### Dispersões e Solubilidade — `quimica/dispersoes-solubilidade`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A classificação sistemática das dispersões pela escala dimensional das partículas dispersas (soluções verdadeiras $< 1\text{ nm}$, coloides de $1\text{ a }1000\text{ nm}$ e suspensões $> 1000\text{ nm}$), o processo termodinâmico de dissolução (solvatação e balanço entre energia reticular e entalpia de hidratação), o conceito de coeficiente de solubilidade ($C_s$), curvas de solubilidade endotérmicas e exotérmicas (comportamento anômalo do sulfato de cério), soluções insaturadas, saturadas (com e sem precipitado/corpo de chão) e supersaturadas, e a Lei de Henry para a solubilidade de gases em líquidos ($S_g = k_H \cdot P_g$) estão expostos com clareza impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A conexão com o cotidiano e com fenômenos biológicos (como a doença da descompressão em mergulhadores e a oxigenação de rios com a temperatura) é muito enriquecedora.
- **Como eu explicaria**:
  - Ensinaria a Lei de Henry e a solubilidade de gases pela analogia do "Refrigerante Gelado versus Quente":
    - Pressão: a garrafa fechada está sob alta pressão de $CO_2$, forçando as moléculas de gás a entrarem na fase líquida ($S_g \propto P_g$); ao abrir a tampa, a pressão despenca e o gás escapa em borbulhamento intenso;
    - Temperatura: a dissolução de gases em líquidos é um processo invariavelmente exotérmico ($\Delta H_{\text{diss}} < 0$). Pelo Princípio de Le Chatelier, fornecer calor desloca o equilíbrio no sentido de expulsar o gás para a atmosfera. Refrigerante quente perde o gás muito mais depressa; águas termais ou aquecidas por poluição térmica contêm pouco oxigênio dissolvido, provocando asfixia de peixes.
  - Referências: OpenStax Chemistry 2e (Capítulo 11: *Solutions and Colloids* - Seção 11.2 *Electrolytes* e Seção 11.3 *Solubility*); Atkins & Jones (*Princípios de Química*).
- **Forma**: Padronizar expressões em KaTeX.
- **Fixação**: 3 questões ricas cobrindo suspensões, solubilidade de gases e solubilidade molar.
- **Sugestão de ação**: MANTER.

### Concentração de Soluções — `quimica/concentracao-solucoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. As definições e relações matemáticas de concentração comum ($C = m_1 / V$ em g/L), densidade da solução ($d = m / V$ em g/mL ou g/L), concentração em quantidade de matéria / molaridade ($M = n_1 / V = \frac{m_1}{M_1 \cdot V}$ em mol/L), concentração iônica em eletrólitos fortes dissociados, título em massa ($T = m_1 / m$), porcentagem em massa, partes por milhão (ppm: $1\text{ mg/kg}$ ou $1\text{ mg/L}$ em solução aquosa diluída), partes por bilhão (ppb), molalidade ($W = n_1 / m_2$ em mol/kg de solvente), fração molar ($X_1$) e a fórmula unificada de interconversão ($C = 1000 \cdot d \cdot T = M \cdot M_1$, para $d$ em g/mL) estão corretas.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente a distinção contundente entre concentração comum (massa de soluto por volume de solução) e densidade (massa total da solução por volume de solução).
- **Como eu explicaria**:
  - Ensinaria o contraste "Soluto versus Mistura Total":
    - Concentração Comum ($C$): responde "quantos gramas de sal existem dissolvidos em cada litro de água salgada?";
    - Densidade ($d$): responde "quanto pesa na balança um litro inteiro dessa água salgada (sal + água somados)?".
  - A "Fórmula do Relacionamento Completo": $C = 10 \cdot d \cdot P = M \cdot M_1$ (onde $P$ é a porcentagem e $d$ em g/mL).
  - Justificaria por que a físico-química usa a Molalidade ($W$, mol/kg de solvente) em propriedades coligativas em vez da Molaridade ($M$, mol/L): a massa de solvente é invariável com a temperatura, enquanto o volume da solução dilata ou contrai com o aquecimento, alterando a molaridade!
  - Referências: OpenStax Chemistry 2e (Capítulo 3: Seção 3.3 *Molarity*; Capítulo 11: Seção 11.4 *Colligative Properties*); Khan Academy.
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões com cálculos precisos de molaridade, concentração iônica de eletrólitos e título em massa.
- **Sugestão de ação**: MANTER.

### Diluição e Mistura de Soluções — `quimica/diluicao-mistura-solucoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. O processo de diluição por acréscimo de solvente puro com conservação da quantidade de soluto ($C_1 V_1 = C_2 V_2$ ou $M_1 V_1 = M_2 V_2$, onde $V_2 = V_1 + V_{\text{água}}$), o fator de diluição ($f = V_2 / V_1 = C_1 / C_2$), o processo inverso de concentração por evaporação de solvente, a mistura de soluções contendo o mesmo soluto ($C_1 V_1 + C_2 V_2 = C_f V_f$), a mistura de soluções de solutos diferentes sem reação química (onde cada soluto se dilui no volume final acumulado) e misturas com reação química estequiométrica (neutralização ácido-base, cálculo de excesso e pH final) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Altíssima aplicabilidade prática em manipulação laboratorial e cálculo de doses de agentes desinfetantes e espumígenos para combate a incêndios.
- **Como eu explicaria**:
  - Utilizaria o "Princípio do Pó de Suco Inalterado": quando você prepara um suco concentrado de groselha e depois adiciona 1 litro de água para diluir, o sabor fica mais suave (a concentração caiu), o volume total aumentou, mas a quantidade de pó de groselha (massa ou número de mols de soluto) não mudou nem um único miligrama! Logo, $n_{\text{inicial}} = n_{\text{final}} \implies M_1 V_1 = M_2 V_2$.
  - Para misturas com reação química, o "Método Contábil dos Mols":
    1) Calcule o número de mols de cada reagente: $n = M \cdot V$ (com $V$ em litros);
    2) Monte o balanço da reação como se fosse um inventário de estoque;
    3) Identifique quem acabou (limitante) e quem sobrou (excesso);
    4) Divida os mols que sobraram pelo Volume Total Final ($V_1 + V_2$) para encontrar a concentração resultante.
  - Referências: OpenStax Chemistry 2e (Capítulo 4: Seção 4.3 e 4.4); Khan Academy (Diluição de soluções).
- **Forma**: Padronizar reações em KaTeX.
- **Fixação**: 3 questões comentadas linha a linha, cobrindo cálculo a partir de reagentes comerciais e fator de diluição.
- **Sugestão de ação**: MANTER.

### Preparo de Soluções e Vidraria de Laboratório — `quimica/preparo-solucoes-vidraria`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A distinção entre vidraria volumétrica de alta precisão (balão volumétrico, pipeta volumétrica, bureta) e vidraria graduada/uso geral (proveta, béquer, erlenmeyer), as técnicas de leitura correta de menisco (côncavo para soluções aquosas na tangente inferior e convexo para mercúrio), calibração de vidraria para temperatura de referência ($20^\circ\text{C}$), classes A e B de tolerância volumétrica, uso da balança analítica ($0,0001\text{ g}$) e semianalítica, montagens de filtração a vácuo com funil de Büchner e frasco de Kitasato, e o protocolo obrigatório de segurança na diluição de ácidos concentrados (regra *"Ácido na Água, Nunca Água no Ácido"*) estão irrepreensíveis.
- **Lacunas**: Nenhuma relevante (seção ampla e operacional de 4.023 palavras).
- **Didática**: Perfeita a ênfase nas boas práticas laboratoriais e na mitigação de acidentes graves com respingos de ácidos.
- **Como eu explicaria**:
  - Explicaria a regra de ouro de segurança laboratorial pela termodinâmica da dissolução: "Por que nunca devemos adicionar água sobre o ácido sulfúrico concentrado? A dissolução do ácido é um processo violentamente exotérmico ($\Delta H_{\text{diss}} \ll 0$). Se você pingar uma gota de água sobre uma massa de ácido concentrado, o calor liberado instantaneamente ferve a gota d'água ($100^\circ\text{C}$), que entra em ebulição explosiva, projetando uma névoa corrosiva de ácido nos olhos e na pele do operador. Ao jogar lentamente o ácido sobre a massa de água pelas paredes do béquer sob agitação, o imenso calor é absorvido com segurança pela alta capacidade térmica específica da água líquida".
  - Referências: Skoog, D. A., West, D. M., Holler, F. J., Crouch, S. R. (*Fundamentos de Química Analítica*); USP e-Aulas (Técnicas de Laboratório e Segurança Química).
- **Forma**: Excelente estruturação com quadros de procedimentos.
- **Fixação**: 4 questões práticas abordando precisão de balanças, calibração térmica de vidraria e filtração a vácuo.
- **Sugestão de ação**: MANTER.

### Titulação e Padronização — `quimica/titulacao-padronizacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A metodologia da volumetria de neutralização ácido-base, distinção entre ponto de equivalência (estequiométrico: $n_{H^+} = n_{OH^-}$) e ponto final visual (mudança de coloração do indicador), erro de titulação, curvas de titulação ($pH \times V_{\text{titulante}}$) destacando o salto brusco de pH na zona de equivalência, seleção correta de indicadores pela faixa de viragem, padrões primários (biftalato de potássio para padronização de $NaOH$ e carbonato de sódio para $HCl$), titulação de retorno (back titration) e argentometria pelo Método de Mohr (precipitação fracionada de $AgCl$ branco e indicador de cromato de potássio formando $Ag_2CrO_4$ vermelho-tijolo) estão perfeitos.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Altíssimo rigor e riqueza conceitual.
- **Como eu explicaria**:
  - Ensinaria a "Equação Universal da Titulação Ácido-Base":
    $$a \cdot M_{\text{ácido}} \cdot V_{\text{ácido}} = b \cdot M_{\text{base}} \cdot V_{\text{base}}$$
    onde $a$ representa o número de hidrogênios ionizáveis do ácido (ex.: $a=2$ para $H_2SO_4$) e $b$ representa o número de hidroxilas da base (ex.: $b=2$ para $Ca(OH)_2$).
  - Para a escolha do indicador ácido-base: a zona de transição de cor do indicador ($pKa \pm 1$) deve estar contida dentro da região vertical de salto de pH da curva de titulação.
  - No Método de Mohr: explicar a precipitação fracionada pelos produtos de solubilidade: o cloreto precipita primeiro como $AgCl$ ($K_{ps} \approx 1,8 \times 10^{-10}$); somente quando todo o cloreto da amostra tiver sido consumido é que a primeira gota excedente de $Ag^+$ reage com o cromato para formar o precipitado avermelhado de $Ag_2CrO_4$, sinalizando o fim exato da titulação.
  - Referências: Skoog (*Fundamentos de Química Analítica* - Capítulos 13 e 14); OpenStax Chemistry 2e (Capítulo 14: Seção 14.7 *Acid-Base Titrations*).
- **Forma**: Padronizar equações químicas em KaTeX.
- **Fixação**: 4 questões comentadas cobrindo neutralização estequiométrica, argentometria e erro de titulação.
- **Sugestão de ação**: MANTER.

## Termoquímica e cinética química (quimica/termoquimica-cinetica)

### Termoquímica e Variação de Entalpia — `quimica/termoquimica-entalpia`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. Conceitos de sistema termodinâmico (aberto, fechado, isolado), calor, trabalho e energia interna, a Primeira Lei da Termodinâmica ($\Delta U = q + w$), a definição de entalpia ($H = U + P V$ e $\Delta H = q_p$ a pressão constante), reações exotérmicas ($\Delta H < 0$, liberação de calor para as vizinhanças) e endotérmicas ($\Delta H > 0$, absorção de calor do meio), calorimetria a pressão constante ($q = m c \Delta T$) e a volume constante com bomba calorimétrica ($q = C \Delta T$), convenção do estado padrão ($25^\circ\text{C}$ e $1\text{ atm}$, com entalpia de formação $\Delta H_f^\circ = 0$ para substâncias simples em sua forma alotrópica mais estável), cálculo da entalpia da reação via entalpias de formação ($\Delta H_{\text{reação}}^\circ = \sum \Delta H_f^\circ(\text{produtos}) - \sum \Delta H_f^\circ(\text{reagentes})$) e calor de combustão estão explicados com rigor termodinâmico irrepreensível.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Perfeita a distinção entre a convenção de $\Delta H_f^\circ = 0$ para substâncias simples estáveis e o valor não-nulo para alótropos metaestáveis (como diamante, ozônio ou fósforo branco).
- **Como eu explicaria**:
  - Utilizaria o gráfico da "Montanha-Russa Entálpica":
    - Reação Exotérmica: os reagentes começam no topo da montanha com alta energia potencial química; ao reagirem, descem a ladeira para produtos estáveis no vale, e o excesso de energia acumulada é ejetado para o ambiente em forma de calor ($\Delta H = H_{\text{final}} - H_{\text{inicial}} < 0$, o termômetro do béquer esquenta!);
    - Reação Endotérmica: os reagentes começam no vale e precisam absorver energia térmica das vizinhanças para subir a colina dos produtos ($\Delta H > 0$, o termômetro do béquer esfria!).
  - Para a convenção $\Delta H_f^\circ = 0$: usaria a metáfora do "Nível do Mar": é impossível medir a entalpia absoluta $H$ de uma molécula isolada; convencionamos o nível do mar (altitude zero) na forma mais estável da natureza ($C_{\text{grafite}} = 0, O_{2(g)} = 0$) para medirmos a altitude relativa de todas as outras substâncias.
  - Referências: OpenStax Chemistry 2e (Capítulo 5: *Thermochemistry* - Seção 5.1 *Energy Basics* e Seção 5.3 *Enthalpy*); Atkins & de Paula (*Físico-Química*).
- **Forma**: Padronizar equações termoquímicas em KaTeX com estados físicos subscritos.
- **Fixação**: 4 questões excelentes analisando calorimetria de combustão, entalpia específica e cálculos de formação.
- **Sugestão de ação**: MANTER.

### Lei de Hess e Energia de Ligação — `quimica/lei-de-hess-energia-ligacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A Lei de Hess fundamentada no caráter de função de estado da entalpia (a variação total de entalpia depende exclusivamente dos estados inicial e final, sendo independente das etapas intermediárias percorridas), as regras operacionais de manipulação de equações termoquímicas (inverter a equação inverte o sinal de $\Delta H$; multiplicar coeficientes multiplica o $\Delta H$; somar equações soma os respectivos $\Delta H$), e a determinação de $\Delta H$ por Energias de Ligação no estado gasoso (quebra de ligações nos reagentes é SEMPRE um processo endotérmico com $\Delta H > 0$; formação de ligações nos produtos é SEMPRE um processo exotérmico com $\Delta H < 0$: $\Delta H = \sum \Delta H_{\text{rompidas}} - \sum \Delta H_{\text{formadas}}$) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O alerta explícito sobre a inversão de sinal no cálculo por energias de ligação (Reagentes menos Produtos) comparado às entalpias de formação (Produtos menos Reagentes) é crucial para evitar o erro mais comum em provas.
- **Como eu explicaria**:
  - Ensinaria o "Mecanismo das Peças de Lego":
    - Reagentes: imagine que as moléculas dos reagentes são castelos de Lego prontos. Para construir coisas novas, você tem que gastar energia com as mãos para desmontar todas as pecinhas (quebrar ligações $\implies$ exige energia $\implies \Delta H > 0$, positivo);
    - Produtos: com as pecinhas soltas, você encaixa os novos castelos; cada encaixe estabiliza os átomos e ejeta energia para fora (formar ligações $\implies$ libera energia $\implies \Delta H < 0$, negativo).
    - Por isso a fórmula é: $\Delta H = \text{Energia gasta para quebrar} - \text{Energia devolvida na formação}$.
  - Referências: OpenStax Chemistry 2e (Capítulo 5: Seção 5.3; Capítulo 9: Seção 9.4 *Bond Strengths*); Khan Academy (Lei de Hess e energias de ligação).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões comentadas passo a passo, dissecando Lei de Hess na combustão de carboidratos e balanço de energias de ligação.
- **Sugestão de ação**: MANTER.

### Velocidade das Reações e Lei Cinética — `quimica/velocidade-ordem-reacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. O conceito de velocidade média de consumo e formação ($\Delta [X] / \Delta t$), a relação proporcional estequiométrica com os coeficientes da equação ($v = -\frac{1}{a} \frac{\Delta [A]}{\Delta t} = \frac{1}{c} \frac{\Delta [C]}{\Delta t}$), a Equação de Velocidade de Guldberg-Waage ($v = k [A]^x [B]^y$), a determinação experimental das ordens de reação $x$ e $y$ a partir de matrizes de concentração inicial versus taxa de reação, a ordem global da reação ($n = x + y$), o conceito de reação elementar (onde as ordens coincidem com a molecularidade e os coeficientes estequiométricos) e as unidades da constante de velocidade $k$ para diferentes ordens estão explicados com rigor analítico perfeito.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A metodologia de isolamento de variáveis nas tabelas experimentais é excelente.
- **Como eu explicaria**:
  - Ensinaria o "Método do Fator de Proporção em Tabelas Cinéticas":
    - Escolha dois experimentos onde a concentração de $B$ seja mantida rigorosamente congelada e a concentração de $A$ dobre ($\times 2$):
      - Se a velocidade não mudar ($\times 1 = 2^0$): a ordem em relação a $A$ é ZERO ($x = 0$);
      - Se a velocidade dobrar ($\times 2 = 2^1$): a ordem é UM ($x = 1$);
      - Se a velocidade quadruplicar ($\times 4 = 2^2$): a ordem é DOIS ($x = 2$);
      - Se a velocidade octuplicar ($\times 8 = 2^3$): a ordem é TRÊS ($x = 3$).
    - Repita o procedimento isolando $B$. Ao final, a Equação de Velocidade está montada em segundos sem resolver sistemas lineares cansativos.
  - Referências: OpenStax Chemistry 2e (Capítulo 12: *Kinetics* - Seção 12.1 *Chemical Reaction Rates* e Seção 12.3 *Rate Laws*); Atkins (*Físico-Química*).
- **Forma**: Padronizar expressões de velocidade em KaTeX.
- **Fixação**: 3 questões clássicas analisando taxas estequiométricas relativas e equações cinéticas.
- **Sugestão de ação**: MANTER.

### Energia de Ativação e Fatores Cinéticos — `quimica/energia-ativacao-fatores`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A Teoria das Colisões (colisões efetivas exigindo orientação espacial favorável e energia cinética mínima igual ou superior à Energia de Ativação $E_a$), o Complexo Ativado (estado de transição metaestável de máxima energia potencial com ligações simultaneamente rompidas e formadas), os fatores que alteram a velocidade da reação (natureza dos reagentes, estado físico, superfície de contato em sólidos, concentração em soluções, pressão em fases gasosas e temperatura via Equação de Arrhenius: $k = A e^{-E_a / RT}$), o mecanismo de ação de catalisadores (criação de rota reacional alternativa com menor energia de ativação, sem alterar o $\Delta H$ da reação nem o equilíbrio termodinâmico final) e inibidores químicos estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A conexão com o combate a incêndios (onde a fragmentação de sólidos como serragem ou farinha gera superfícies de contato gigantescas capazes de causar explosões violentas de poeira) é de altíssimo valor pedagógico e profissional para o Corpo de Bombeiros.
- **Como eu explicaria**:
  - Utilizaria a metáfora do "Túnel na Cordilheira": a barreira de energia de ativação da reação química é como uma montanha rochosa imensa que os carros (reagentes) têm que escalar. O catalisador químico não aplaina a montanha nem altera a altitude da cidade de saída (reagentes) ou da cidade de chegada (produtos) — portanto, a variação de altitude ($\Delta H$) continua rigorosamente a mesma! O catalisador age cavando um túnel na base da montanha ($E_a$ menor), permitindo que muito mais carros atravessem para o outro lado por segundo.
  - Alerta supremo contra pegadinha de concurso: "Catalisador é consumido na reação?" Ele participa ativamente das etapas intermediárias da rota (formando complexos intermediários), mas é integralmente regenerado na última etapa elementar, saindo da reação com massa e estrutura química 100% preservadas.
  - Referências: OpenStax Chemistry 2e (Capítulo 12: Seção 12.5 *Collision Theory* e Seção 12.6 *Reaction Mechanisms*); USP e-Aulas (Cinética Química e Catálise).
- **Forma**: Padronizar gráficos e equações em KaTeX.
- **Fixação**: 4 questões dissecando ordem global zero, catálise homogênea/heterogênea e molecularidade de etapas elementares.
- **Sugestão de ação**: MANTER.

## Equilíbrio químico (quimica/equilibrio-quimico)

### Constante de Equilíbrio — `quimica/constante-equilibrio`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. A natureza do equilíbrio químico como estado dinâmico ($v_{\text{direta}} = v_{\text{inversa}} > 0$), as expressões matemáticas das constantes de equilíbrio em termos de concentrações molares ($K_c$) e de pressões parciais ($K_p$), a exclusão estrita de sólidos puros e solventes líquidos puros da expressão da constante (por apresentarem concentrações/densidades invariantes), a relação termodinâmica fundamental $K_p = K_c (R T)^{\Delta n_g}$, as regras de manipulação algébrica de constantes (inversão $\rightarrow 1/K$; multiplicação por $n \rightarrow K^n$; soma de reações $\rightarrow K_1 \cdot K_2$), o Quociente de Reação ($Q$) como critério preditivo de avanço espontâneo e o método da Tabela IER (Início, Reagiu/Formou, Equilíbrio) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A tabela IER é extremamente pedagógica e capacita o aluno a resolver qualquer problema estequiométrico de equilíbrio sem se perder nas incógnitas.
- **Como eu explicaria**:
  - Utilizaria a metáfora do "Elevador com Portas Abertas nos Dois Lados": o equilíbrio químico não é estático (a reação não morreu!). Pessoas entram por uma porta e saem pela outra com a mesma velocidade ($v_{\text{dir}} = v_{\text{inv}}$), de modo que o número total de pessoas dentro do elevador permanece absolutamente constante aos olhos de quem olha de fora.
  - Para o Quociente de Reação $Q$: pense em $Q$ como uma "fotografia instantânea do momento" e $K$ como a "meta de equilíbrio termodinâmico".
    - Se $Q < K$: a foto mostra menos produtos do que a meta $\implies$ o sistema deve avançar para a DIREITA para formar produtos;
    - Se $Q = K$: a foto coincide com a meta $\implies$ o sistema já está em EQUILÍBRIO;
    - Se $Q > K$: a foto mostra excesso de produtos $\implies$ o sistema deve retroceder para a ESQUERDA para consumir produtos.
  - Referências: OpenStax Chemistry 2e (Capítulo 13: *Fundamental Equilibrium Concepts* - Seção 13.1 *Chemical Equilibria* e Seção 13.2 *Equilibrium Constants*); Atkins (*Princípios de Química*).
- **Forma**: Padronizar expressões de constantes em KaTeX.
- **Fixação**: 3 questões ricas dissecando tabela de equilíbrio, expressão de $K_p$ e relação cinética entre constantes elementares.
- **Sugestão de ação**: MANTER.

### Deslocamento de Equilíbrio — `quimica/deslocamento-equilibrio`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. O Princípio de Le Chatelier ("quando um sistema em equilíbrio sofre uma perturbação externa, ele se ajusta no sentido de atenuar o efeito dessa perturbação"):
  - Efeito da concentração (adição desloca para o lado oposto; retirada desloca para o mesmo lado);
  - Efeito da pressão total / volume em sistemas gasosos (aumento de pressão / compressão de volume desloca no sentido do menor número de mols gasosos; diminuição de pressão desloca no sentido do maior número de mols gasosos; se $\Delta n_g = 0$, a pressão não desloca o equilíbrio);
  - Efeito da adição de gás inerte (a volume constante não altera as pressões parciais dos gases reagentes, não havendo deslocamento; a pressão constante expande o volume e desloca para o lado de mais mols gasosos);
  - Efeito da temperatura: É A ÚNICA VARIÁVEL QUE ALTERA O VALOR NUMÉRICO DA CONSTANTE $K$ (aquecimento favorece a reação endotérmica; resfriamento favorece a reação exotérmica);
  - Efeito do catalisador: NÃO DESLOCA O EQUILÍBRIO, NÃO ALTERA O VALOR DE $K$ E NÃO ALTERA O RENDIMENTO FINAL, apenas reduz o tempo necessário para o sistema atingir o estado de equilíbrio.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A análise contextualizada do Processo Haber-Bosch de síntese da amônia ($N_2 + 3 H_2 \rightleftharpoons 2 NH_3$, $\Delta H < 0$), equilibrando alta pressão, temperatura moderada de compromisso e catalisador de ferro, é brilhante.
- **Como eu explicaria**:
  - Ensinaria o Princípio de Le Chatelier pela "Lei da Teimosia da Natureza": a natureza em equilíbrio é essencialmente teimosa. Se você coloca mais calor (esquenta o sistema), a natureza se desloca no sentido que consome o calor indesejado (endotérmico); se você espreme o frasco (aumenta a pressão), a natureza se encolhe para o lado que ocupa menos volume (lado com menor contagem de mols gasosos).
  - Alerta enfático contra a pegadinha clássica: "O catalisador aumenta o rendimento da reação?" NUNCA! O catalisador abaixa a montanha de ativação de forma idêntica nos dois sentidos ($v_{\text{dir}}$ e $v_{\text{inv}}$ sobem no mesmo fator), fazendo a reação atingir o equilíbrio muito mais rápido, mas deixando a proporção final de reagentes e produtos rigorosamente inalterada.
  - Referências: OpenStax Chemistry 2e (Capítulo 13: Seção 13.3 *Shifting Equilibria: Le Châtelier’s Principle*); Khan Academy.
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões comentadas linha a linha, analisando variações de volume, temperatura e equilíbrio cromato/dicromato.
- **Sugestão de ação**: MANTER.

### Equilíbrio Iônico e Produto de Solubilidade — `quimica/equilibrio-ionico-kps`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. O equilíbrio heterogêneo de dissolução/precipitação de sais e hidróxidos pouco solúveis, a constante do Produto de Solubilidade ($K_{ps} = [A^{y+}]^x [B^{x-}]^y$), as relações matemáticas rigorosas entre a solubilidade molar $S$ (em mol/L) e $K_{ps}$ (para sais do tipo $AB \implies K_{ps} = S^2$; tipo $AB_2 \implies K_{ps} = 4S^3$; tipo $AB_3 \implies K_{ps} = 27S^4$; tipo $A_2B_3 \implies K_{ps} = 108S^5$), a previsão quantitativa de precipitação via Produto Iônico $Q_{ps}$ ($Q_{ps} < K_{ps}$ insaturada, $Q_{ps} = K_{ps}$ saturada, $Q_{ps} > K_{ps}$ formação de precipitado) e o Efeito do Íon Comum (que reduz a solubilidade do sal pouco solúvel por deslocamento de Le Chatelier) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente o rigor na dedução algébrica das fórmulas de $S$ a partir das concentrações iônicas elevadas aos seus coeficientes estequiométricos.
- **Como eu explicaria**:
  - Ensinaria o cuidado supremo com a armadilha da "Comparação Cega de $K_{ps}$": só é permitido comparar diretamente a solubilidade molar de dois sais pelo valor bruto de seus $K_{ps}$ se os dois sais possuírem rigorosamente a MESMA estequiometria (ex.: $AgCl$ e $AgBr$, ambos do tipo 1:1, onde $K_{ps} = S^2$). Se um sal for 1:1 ($AgCl$, $K_{ps} = 1,8 \times 10^{-10} \implies S = \sqrt{K_{ps}} \approx 1,3 \times 10^{-5}\text{ M}$) e o outro for 1:2 ($Ag_2CrO_4$, $K_{ps} = 1,1 \times 10^{-12}$), o segundo tem $K_{ps}$ menor, mas como sua fórmula é $K_{ps} = 4S^3$, sua solubilidade molar é $S = \sqrt[3]{K_{ps}/4} \approx 6,5 \times 10^{-5}\text{ M}$, sendo QUASE CINCO VEZES MAIS SOLÚVEL que o $AgCl$!
  - Para o Efeito do Íon Comum: dissolver $AgCl$ em água pura dá uma certa solubilidade; dissolvê-lo em água salgada cheia de íons $Cl^-$ faz o equilíbrio recuar instantaneamente para o sólido, precipitando quase toda a prata.
  - Referências: OpenStax Chemistry 2e (Capítulo 15: *Equilibria of Other Reaction Classes* - Seção 15.1 *Precipitation and Dissolution*); Skoog (*Fundamentos de Química Analítica*).
- **Forma**: Padronizar expoentes e raízes em KaTeX.
- **Fixação**: 3 questões comentadas dissecando cálculo de $K_{ps}$, efeito de íon comum e solubilidade relativa.
- **Sugestão de ação**: MANTER.

### pH, pOH e Equilíbrio da Água — `quimica/ph-poh`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: ALTA (nota 80)
- **Erros de conteúdo**: Nenhum. A autoionização da água (autoprotólise: $2 H_2O \rightleftharpoons H_3O^+ + OH^-$), o produto iônico $K_w = [H_3O^+][OH^-] = 1,0 \times 10^{-14}$ a $25^\circ\text{C}$, as definições matemáticas de Sørensen para $pH = -\log_{10}[H_3O^+]$ e $pOH = -\log_{10}[OH^-]$, a relação fundamental $pH + pOH = 14$ (a $25^\circ\text{C}$), cálculo de pH para ácidos e bases fortes (dissociação total), cálculo de pH para ácidos e bases fracos via constante de acidez $K_a$ e a aproximação clássica de Ostwald $[H^+] \approx \sqrt{K_a \cdot C_0}$ (válida quando o grau de ionização $\alpha < 5\%$) estão explicados com maestria.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Perfeita a abordagem dos cálculos logarítmicos e a explicação de quando a aproximação simplificada falha e exige equação do 2º grau.
- **Como eu explicaria**:
  - Ensinaria a "Intuição da Régua Logarítmica":
    - Cada salto de 1 unidade na escala de pH corresponde a multiplicar ou dividir a concentração de íons $H^+$ por DEZ! Uma água com pH 4 é $10 \times$ mais ácida que pH 5, $100 \times$ mais ácida que pH 6, e $1000 \times$ mais ácida que a água neutra pH 7.
    - Técnica mental rápida para concursos sem calculadora: se $[H^+] = a \times 10^{-b}\text{ M}$, o pH é simplesmente:
      $$pH = b - \log_{10}(a)$$
      Exemplo: $[H^+] = 2 \times 10^{-5}\text{ M} \implies pH = 5 - \log(2) = 5 - 0,30 = 4,70$.
  - O Alerta Térmico da Neutralidade: "A água neutra SEMPRE tem $[H^+] = [OH^-]$, mas o pH só vale 7 a $25^\circ\text{C}$! Como a autoionização da água é endotérmica, a $60^\circ\text{C}$ o $K_w$ sobe para $10^{-13}$, de modo que a água neutra a essa temperatura tem $pH = 6,5$ (e ela continua neutra e potável, pois as concentrações dos dois íons continuam rigorosamente iguais!)".
  - Referências: OpenStax Chemistry 2e (Capítulo 14: Seção 14.2 *pH and pOH* e Seção 14.3 *Relative Strengths of Acids and Bases*); Khan Academy.
- **Forma**: Padronizar notações logarítmicas em KaTeX.
- **Fixação**: 3 questões comentadas cobrindo cálculos de ácidos polipróticos fortes, bases tripróticas e porcentagem de ionização.
- **Sugestão de ação**: MANTER.

### Hidrólise Salina, Solução Tampão e Lei de Ostwald — `quimica/hidrolise-tampao-ostwald`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A Lei de Diluição de Ostwald ($K_a = \frac{\alpha^2 C_0}{1 - \alpha} \approx \alpha^2 C_0$, demonstrando que a diluição da solução eleva o grau de ionização $\alpha$), o fenômeno da hidrólise salina (reação de cátions ou ânions derivados de eletrólitos fracos com as moléculas de água):
  - Sal de ácido forte + base forte ($NaCl$): não hidrolisa, solução neutra ($pH = 7$);
  - Sal de ácido forte + base fraca ($NH_4Cl$): hidrólise do cátion gerando $H_3O^+$, solução ácida ($pH < 7$);
  - Sal de ácido fraco + base forte ($CH_3COONa$): hidrólise do ânion gerando $OH^-$, solução básica ($pH > 7$);
  - Sal de ácido fraco + base fraca ($NH_4CN$): ambos hidrolisam, e o pH final depende da relação de magnitudes entre $K_a$ e $K_b$;
  - Solução Tampão: constituição (ácido fraco + sal de sua base conjugada, ou base fraca + sal de seu ácido conjugado), mecanismo de resistência a variações de pH por ação do princípio de Le Chatelier, Equação de Henderson-Hasselbalch ($pH = pKa + \log\frac{[\text{base}]}{[\text{ácido}]}$), capacidade tamponante e o tampão fisiológico bicarbonato/ácido carbônico no sangue humano ($pH \approx 7,40$) estão descritos com precisão absoluta.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A conexão com o tamponamento sanguíneo e os quadros de acidose e alcalose metabólica/respiratória é de altíssima relevância operacional para socorristas e oficiais bombeiros.
- **Como eu explicaria**:
  - Ensinaria a "Regra de Ouro da Hidrólise": QUEM HIDROLISA É SEMPRE A PARTE FRACA! O íon que veio de um composto forte é estável e fica quieto solvatado em água. Se o sal veio de um ácido fraco (como o acetato de sódio), o ânion $CH_3COO^-$ é uma base conjugada relativamente forte: ele ataca a água, rouba um próton $H^+$ e liberta íons $OH^-$ na solução, tornando o meio alcalino.
  - Para o tampão sanguíneo em ocorrências de resgate: quando uma vítima de trauma ou soterramento entra em hipoventilação (respira devagar ou não respira), o $CO_2$ acumula no sangue: $CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-$. O acúmulo de $CO_2$ empurra o equilíbrio para a direita, gerando excesso de íons $H^+$ e causando acidose respiratória aguda grave.
  - Referências: OpenStax Chemistry 2e (Capítulo 14: Seção 14.4 *Hydrolysis of Salts* e Seção 14.6 *Buffers*); Guyton & Hall (*Tratado de Fisiologia Médica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 3 questões comentadas analisando constituição de tampão benzoato, pares conjugados e equilíbrio de titulação.
- **Sugestão de ação**: MANTER.

## Eletroquímica (quimica/eletroquimica)

### Células Galvânicas (Pilhas) — `quimica/pilhas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. O funcionamento de células galvânicas/voltaicas como geradores de corrente contínua a partir de reações espontâneas de oxirredução ($\Delta G^\circ = -n F E^\circ < 0$), a Pilha de Daniell ($Zn / Zn^{2+} // Cu^{2+} / Cu$), caracterização dos eletrodos:
  - Ânodo: oxidação, polo negativo, sofre corrosão e perda de massa, fonte de elétrons;
  - Cátodo: redução, polo positivo, sofre deposição metálica e ganho de massa;
  - Sentido dos elétrons pelo circuito metálico externo: sempre do ânodo para o cátodo;
  - Função da ponte salina: fechamento do circuito interno e manutenção da neutralidade elétrica das meias-células (migração de ânions para o ânodo e cátions para o cátodo);
  - Potenciais Padrão de Redução ($E^\circ$) referenciados ao Eletrodo Padrão de Hidrogênio ($0,00\text{ V}$), cálculo da força eletromotriz ($\Delta E^\circ = E^\circ_{\text{maior}} - E^\circ_{\text{menor}} = E^\circ_{\text{cátodo}} - E^\circ_{\text{ânodo}} > 0$) e introdução à Equação de Nernst para meias-células em concentrações não-padrão estão expostos com rigor impecável.
- **Lacunas**: Nenhuma relevante (seção extensa de 4.154 palavras).
- **Didática**: O uso de mnemônicos tradicionais (CRAO e AN OX / RED CAT) e a dissecção mecânica da ponte salina são didaticamente brilhantes.
- **Como eu explicaria**:
  - Ensinaria o mnemônico duplo das letras:
    1) Regra das Letras Iguais: VOGAL com VOGAL e CONSOANTE com CONSOANTE:
       - **Â**nodo = **O**xidação (ambas vogais; perde elétrons, corrói a lâmina);
       - **C**átodo = **R**edução (ambas consoantes; ganha elétrons, engrossa a lâmina);
    2) Na Pilha espontânea: quem tem MAIOR Potencial de Redução ($E^\circ_{\text{red}}$) REDUZ obrigatoriamente (ele tem mais força para puxar elétrons); o de menor potencial é forçado a OXIDAR.
  - Para a Ponte Salina, a "Analogia do Congestionamento Elétrico": sem a ponte salina, a solução do ânodo acumularia excesso de íons positivos ($Zn^{2+}$) e a do cátodo acumularia excesso de ânions negativos ($SO_4^{2-}$). Esse desequilíbrio eletrostático criaria uma barreira repulsiva que travaria o fluxo de elétrons pelo fio em uma fração de segundo! A ponte salina atua como um sistema de alívio de tráfego, despejando ânions no ânodo e cátions no cátodo para manter as duas cubas eletricamente neutras.
  - Referências: OpenStax Chemistry 2e (Capítulo 17: *Electrochemistry* - Seção 17.2 *Galvanic Cells* e Seção 17.3 *Electrode and Cell Potentials*); Atkins & Jones (*Princípios de Química*).
- **Forma**: Padronizar potenciais e semirreações em KaTeX.
- **Fixação**: 5 questões ricas cobrindo cálculo de ddp, ponte salina, espontaneidade e Equação de Nernst.
- **Sugestão de ação**: MANTER.

### Células Eletrolíticas (Eletrólise) — `quimica/eletrolise`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A caracterização da eletrólise como processo não-espontâneo forçado por uma fonte externa de energia elétrica contínua ($\Delta G > 0$), a inversão dos polos em relação à pilha (o cátodo continua sendo REDUÇÃO, mas é o polo negativo conectado ao polo negativo da fonte; o ânodo continua sendo OXIDAÇÃO, mas é o polo positivo conectado ao polo positivo da fonte):
  - Eletrólise Ígnea: realizada em substâncias iônicas puras fundidas a altas temperaturas sem água ($NaCl_{(l)} \rightarrow Na_{(l)} + \frac{1}{2} Cl_{2(g)}$), destacando a produção industrial de sódio e alumínio metálico (Processo Hall-Héroult);
  - Eletrólise Aquosa: competição termodinâmica e cinética de descarga entre os íons do soluto e os íons provenientes da autoionização da água ($H^+$ e $OH^-$):
    - Fila de prioridade de descarga de cátions: $H^+$ descarrega ANTES dos metais alcalinos, alcalinoterrosos e alumínio; os demais metais descarregam antes do $H^+$;
    - Fila de prioridade de descarga de ânions: ânions não-oxigenados (exceto $F^-$) descarregam ANTES do $OH^-$; ânions oxigenados e $F^-$ não descarregam, quem descarrega é o $OH^-$ liberando gás oxigênio ($O_2$);
  - Leis Quantitativas de Faraday: cálculo da carga elétrica total ($Q = i \cdot t$), relação fundamental do Faraday ($1\text{ mol de } e^- = 1\text{ Faraday} = 96.500\text{ C}$) e cálculo estequiométrico da massa depositada ou volume de gás desprendido nos eletrodos ($m = \frac{M \cdot i \cdot t}{n \cdot F}$) estão expostos com absoluta exatidão.
- **Lacunas**: Nenhuma relevante.
- **Didática**: As tabelas de preferência de descarga em meio aquoso e o método de resolução de Faraday por regras de três diretas são muito claros.
- **Como eu explicaria**:
  - Ensinaria a Fila de Descarga pela regra dos "Metais Rebeldes e Ânions Preguiçosos":
    - No Cátodo (quem quer elétron): Metais das famílias 1A, 2A e $Al^{3+}$ adoram a forma oxidada e se recusam a pegar elétrons na presença de água $\implies$ quem é obrigado a descarregar é o $H^+$ da água, formando borbulhamento de gás hidrogênio ($2 H^+ + 2e^- \rightarrow H_2$); todos os outros metais comuns ($Cu^{2+}, Ag^+, Ni^{2+}, Au^{3+}$) ganham da água e descarregam na forma de metal sólido brilhante grudado no eletrodo (galvanoplastia/eletrodeposição);
    - No Ânodo (quem quer largar elétron): Ânions oxigenados ($SO_4^{2-}, NO_3^-$) e o flúor ($F^-$) seguram seus elétrons com extrema avidez $\implies$ quem descarrega no lugar deles é o $OH^-$ da água, formando gás oxigênio ($4 OH^- \rightarrow O_2 + 2 H_2O + 4e^-$); ânions sem oxigênio ($Cl^-, Br^-, I^-$) descarregam facilmente formando halogênios elementares ($Cl_2, Br_2, I_2$).
  - Na quantificação de Faraday: transformar a fórmula mecânica numa regra de três intuitiva de duas etapas:
    1) $Q = i \cdot t$ (corrente em Ampères multiplicada pelo tempo SEMPRE em segundos);
    2) $96.500\text{ C}$ produzem 1 mol de elétrons. O resto é estequiometria clássica da semirreação balanceada.
  - Referências: OpenStax Chemistry 2e (Capítulo 17: Seção 17.7 *Electrolysis*); Skoog (*Fundamentos de Química Analítica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 5 questões cobrindo eletrólise ígnea, prioridade de descarga aquosa e cálculos estequiométricos de Faraday.
- **Sugestão de ação**: MANTER.

### Corrosão e Métodos de Proteção — `quimica/corrosao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A caracterização da corrosão metálica como um processo eletroquímico espontâneo (mecanismo da gota d'água agindo como micropilha galvânica: ferro metálico atuando como ânodo oxidando a $Fe^{2+}$, e o oxigênio dissolvido em contato com a borda da gota atuando como cátodo reduzindo a $OH^-$; precipitação de $Fe(OH)_2$ seguida de oxidação posterior a óxido de ferro(III) hidratado / ferrugem: $Fe_2O_3 \cdot x H_2O$), os fatores ambientais catalisadores (umidade, oxigênio, eletrólitos dissolvidos como água salina do mar, acidez de chuva ácida e contato galvânico com metais nobres como cobre), fenômeno de passivação protetora (formação de filme contínuo e impermeável de óxido em metais como alumínio com $Al_2O_3$ e aço inox com óxido de cromo) e as modalidades de proteção anticorrosiva:
  - Revestimentos de barreira física (tintas epóxi, polímeros, graxas e esmaltes);
  - Proteção anódica / passivação induzida;
  - Proteção catódica por metal de sacrifício / anodo galvânico (uso de blocos de zinco ou magnésio eletricamente acoplados ao casco de navios, tanques subterrâneos e viaturas);
  - Proteção catódica por corrente impressa (aplicação de ddp contínua externa forçando o ferro a operar permanentemente como cátodo da célula) estão explicados com clareza e fidelidade técnica impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Altíssima relevância operacional para bombeiros e peritos militares no diagnóstico de fadiga estrutural, corrosão sob tensão em escadas mecânicas, embarcações e hidrantes.
- **Como eu explicaria**:
  - Utilizaria a metáfora do "Guarda-Costas Químico": o ânodo de sacrifício (zinco ou magnésio) atua como o guarda-costas dedicado que leva o tiro no lugar do presidente (o ferro). Como o zinco possui menor potencial de redução (maior potencial de oxidação) do que o ferro, o zinco oxida preferencialmente e injeta elétrons continuamente no ferro, impedindo que o ferro perca seus próprios elétrons, mesmo se a pintura externa for profundamente riscada (galvanização a quente).
  - O contraste fatal da lata de folha de flandres (ferro revestido por estanho): enquanto a camada de estanho estiver perfeitamente intacta, ela protege o ferro mecanicamente como barreira. Porém, como o estanho é mais nobre que o ferro ($E^\circ_{\text{red}}$ do $Sn$ é maior que o do $Fe$), no momento em que a lata sofre um risco ou amassado expondo o ferro ao ar e à umidade, forma-se um par galvânico onde o ferro vira o ânodo e corrói MUITO MAIS DEPRESSA do que se estivesse sozinho!
  - Referências: OpenStax Chemistry 2e (Capítulo 17: Seção 17.6 *Corrosion*); Gentil, V. (*Corrosão*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas dissecando galvanização com zinco, mecanismo eletroquímico da ferrugem e passivação do alumínio.
- **Sugestão de ação**: MANTER.

## Radioatividade (quimica/radioatividade)

### Emissões Radioativas e Leis Nucleares — `quimica/emissoes-radioativas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A estabilidade nuclear fundamentada na razão nêutron/próton ($N/Z$) e no cinturão de estabilidade, a distinção entre reações químicas (restritas à eletrosfera com conservação dos elementos) e fenômenos nucleares (transformação da estrutura do núcleo com transmutação de elementos), a caracterização das três emissões clássicas:
  - Partícula Alfa ($\alpha = {}_2^4 He$): núcleo de hélio duplamente ionizado formado por 2 prótons e 2 nêutrons; 1ª Lei de Soddy da radioatividade: ${}_Z^A X \rightarrow {}_{Z-2}^{A-4} Y + {}_2^4 \alpha$;
  - Partícula Beta ($\beta^- = {}_{-1}^0 e$): elétron ejetado do núcleo em altíssima velocidade resultante da desintegração de um nêutron instável (${}_0^1 n \rightarrow {}_1^1 p + {}_{-1}^0 \beta + \bar{\nu}_e$); 2ª Lei de Soddy-Fajans-Russell: ${}_Z^A X \rightarrow {}_{Z+1}^A Y + {}_{-1}^0 \beta$;
  - Radiação Gama ($\gamma$): onda eletromagnética de frequência extrema e comprimento de onda subnanométrico emitida na desexcitação energética do núcleo, sem massa e sem carga;
  - Comparação física rigorosa de poder de penetração ($\gamma > \beta > \alpha$: alfa é blindada por folha de papel ou pela camada de células mortas da epiderme; beta exige milímetros de alumínio ou acrílico; gama exige dezenas de centímetros de chumbo ou concreto denso) versus poder de ionização ($\alpha \gg \beta > \gamma$) e o princípio de funcionamento do detector Geiger-Müller estão descritos com precisão absoluta.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente o esclarecimento sobre a emissão de elétrons a partir do núcleo atômico pela conversão do nêutron, que é a maior dúvida de estudantes em química nuclear.
- **Como eu explicaria**:
  - Utilizaria a metáfora dos "Três Projéteis Balísticos":
    - Partícula Alfa é uma carreta blindada pesadíssima (${}_2^4 \alpha$, massa 4 e carga $+2$): esbarra em qualquer molécula que encontra pela frente e ioniza violentamente os tecidos biológicos (altíssimo perigo se inalada ou ingerida!), mas para no primeiro obstáculo físico (uma simples folha de papel ou a pele);
    - Partícula Beta é uma motocicleta veloz (${}_{-1}^0 \beta$, elétron leve): penetra alguns milímetros na pele humana, sendo barrada por uma chapa fina de metal;
    - Radiação Gama é um raio laser puro (fótons eletromagnéticos): viaja à velocidade da luz, quase não esbarra nas moléculas (baixo poder de ionização direta), mas atravessa quase tudo, exigindo paredes maciças de chumbo para atenuação.
  - Referências: OpenStax Chemistry 2e (Capítulo 21: *Nuclear Chemistry* - Seção 21.1 *Nuclear Structure and Stability* e Seção 21.2 *Nuclear Equations*); Halliday & Resnick (*Física 4 - Física Nuclear*).
- **Forma**: Padronizar representações de isótopos e partículas em KaTeX (${}_Z^A X$).
- **Fixação**: 4 questões comentadas de forma exemplar analisando transmutação alfa, radiação gama e tubo Geiger.
- **Sugestão de ação**: MANTER.

### Cinética Radioativa e Datação — `quimica/meia-vida-datacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A cinética de decaimento nuclear regida por lei exponencial de primeira ordem ($N(t) = N_0 e^{-\lambda t}$), a constante de desintegração radioativa ($\lambda$), a definição formal de período de semidesintegração / meia-vida ($t_{1/2} = \frac{\ln 2}{\lambda} \approx \frac{0,693}{\lambda}$), a relação discreta por potências de base 2 ($N = \frac{N_0}{2^x}$, onde $x = t / t_{1/2}$ representa o número de meias-vidas decorridas), o conceito de vida média ($\tau = 1 / \lambda$), a grandeza física da atividade radioativa ($A = \lambda N$, expressa em Becquerel Bq e Curie Ci), a datação radiométrica por Carbono-14 ($t_{1/2} = 5.730\text{ anos}$, ciclo bioquímico em organismos vivos e limite cronológico prático de aplicação até ~50.000 anos) e métodos de datação geológica (Urânio-Chumbo e Potássio-Argônio) estão explicados com rigor metodológico irretocável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A facilidade operatória no cálculo do número de meias-vidas sem recorrer a logaritmos avançados é excelente para certames de nível médio.
- **Como eu explicaria**:
  - Ensinaria o "Esquema da Escada das Frações de Meia-Vida":
    - Tempo 0: $100\%$ ($1$ inteiro);
    - $1 \times t_{1/2}$: $50\%$ ($1/2$);
    - $2 \times t_{1/2}$: $25\%$ ($1/4$);
    - $3 \times t_{1/2}$: $12,5\%$ ($1/8$);
    - $4 \times t_{1/2}$: $6,25\%$ ($1/16$);
    - $5 \times t_{1/2}$: $3,125\%$ ($1/32$).
    - Roteiro de Ouro para Concursos: quando o problema disser que a amostra residual é de $6,25\%$, identifique imediatamente que $6,25\% = 1/16 = (1/2)^4$. Logo, decorreram-se exatamente 4 meias-vidas ($x = 4$). Se cada meia-vida dura 30 anos, o tempo total transcorrido é $4 \times 30 = 120\text{ anos}$. O cálculo sai de cabeça em 15 segundos!
  - Para a datação por Carbono-14: o organismo vivo assimila $C-14$ continuamente pela fotossíntese/alimentação, mantendo a proporção isotópica constante em relação ao $C-12$. Na morte, o ser vivo cessa a ingestão; o $C-14$ remanescente no fóssil começa a decair sem reposição, atuando como um relógio atômico fóssil inviolável.
  - Referências: OpenStax Chemistry 2e (Capítulo 21: Seção 21.3 *Radioactive Decay*); Khan Academy (Meia-vida e decaimento radioativo).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões ricas cobrindo decaimento exponencial de atividade, porcentagens residuais e balanço de partículas alfa em séries radioativas.
- **Sugestão de ação**: MANTER.

### Transmutação, Fissão e Fusão Nuclear — `quimica/transmutacao-fissao-fusao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A transmutação artificial pioneira de Rutherford (1919: bombardeamento do $^{14}N$ com partículas alfa originando $^{17}O$ e próton), síntese de radioisótopos artificiais por Irène Curie e Frédéric Joliot, distinção entre elementos cisurânicos ($Z \le 92$) e transurânicos ($Z > 92$), emissão de pósitrons ($\beta^+$) e aniquilação par elétron-pósitron gerando radiação gama, o fenômeno da Fissão Nuclear de núcleos pesados fissuráveis ($^{235}U$ por nêutrons térmicos lentos liberando subprodutos como $^{141}Ba$, $^{92}Kr$, nêutrons secundários e imensa energia), reação em cadeia, massa crítica, anatomia de reatores nucleares (moderadores de nêutrons, barras absorvedoras de controle de cádmio/boro e fluido de refrigeração), o processo de Fusão Nuclear de núcleos leves de hidrogênio (deutério + trítio originando hélio e nêutron com liberação de $17,6\text{ MeV}$) e a equivalência massa-energia de Einstein ($E = \Delta m \cdot c^2$ baseada no defeito de massa e na curva de energia de ligação por núcleon) estão descritos com primor enciclopédico.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A contextualização da matriz energética nuclear e a segurança operacional de contenção de reatores são exemplares.
- **Como eu explicaria**:
  - Ensinaria a lógica unificadora da física nuclear pelo "Gráfico do Vale da Estabilidade do Ferro-56":
    - O Ferro-56 ($^{56}Fe$) é o núcleo mais compactado e estável de toda a criação cósmica (ele reside no fundo do vale de energia);
    - Para núcleos mais pesados que o ferro (como o Urânio-235), os prótons em excesso se repelem violentamente por força eletrostática; ao quebrar esse núcleo gigante em pedaços menores (FISSÃO), o sistema desce a ladeira em direção ao ferro, convertendo o defeito de massa em calor colossal;
    - Para núcleos mais leves que o ferro (como os isótopos de Hidrogênio), uní-los vencendo a repulsão inicial gera uma atração nuclear forte avassaladora (FUSÃO), liberando ordens de magnitude mais energia por grama do que a fissão. É essa a fornalha que alimenta o Sol e as estrelas.
  - Referências: OpenStax Chemistry 2e (Capítulo 21: Seção 21.4 *Transmutation and Nuclear Energy*); Tipler & Llewellyn (*Física Moderna*).
- **Forma**: Padronizar equações nucleares em KaTeX.
- **Fixação**: 4 questões comentadas cobrindo fusão de hidrogênio, balanço de massa e carga em reações de fissão, barras de controle em reatores e transmutação artificial.
- **Sugestão de ação**: MANTER.

### Proteção Radiológica e Efeitos Biológicos — `quimica/protecao-radiologica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A interação da radiação ionizante com a matéria viva (ionização direta e indireta por radiólise da água com geração de radicais livres altamente reativos $OH^\bullet$, quebra de fitas de DNA e danos cromossômicos), a distinção biológica entre efeitos determinísticos/tissulares (com limiar de dose, gravidade proporcional à dose absorvida, ex.: queimadura radiológica, eritema, esterilidade, síndrome aguda da radiação) e efeitos estocásticos/probabilísticos (sem limiar de dose, probabilidade de ocorrência proporcional à dose, ex.: câncer e mutações genéticas hereditárias), as grandezas dosimétricas (Dose Absorvida em Gray Gy e Dose Equivalente em Sievert Sv ponderada pelo fator de qualidade $W_R$), os princípios fundamentais de radioproteção da ICRP e CNEN (Justificação, Otimização pelo princípio ALARA — *As Low As Reasonably Achievable* — e Limites Individuais de Dose), a Tríade Operacional de Proteção (Tempo mínimo, Distância máxima segundo a lei do inverso do quadrado da distância $I \propto 1/d^2$ e Blindagem apropriada com chumbo/concreto) e a distinção cirúrgica entre Contaminação Radioativa e Irradiação estão expostas com precisão impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Tema de relevância máxima para a formação operacional de Oficiais do Corpo de Bombeiros Militar no gerenciamento de emergências QBRN (Química, Biológica, Radiológica e Nuclear), como a resposta a incidentes com fontes órfãs ou acidentes como o do Césio-137 em Goiânia.
- **Como eu explicaria**:
  - Utilizaria a metáfora do "Fogo versus Brasa no Bolso":
    - Irradiação: é como sentar-se na frente de uma fogueira quente. Você recebe a radiação térmica à distância; se você se afastar da fogueira, a exposição cessa instantaneamente e você NÃO fica emitindo calor nem é radioativo!
    - Contaminação: é como se fuligem ou brasas da fogueira caíssem dentro do seu bolso ou fossem inaladas. Agora você carrega o material emissor junto ao seu corpo e continuará sendo irradiado internamente até passar por um processo rigoroso de descontaminação física (descarte de EPIs e lavagem copiosa).
  - A Lei do Inverso do Quadrado da Distância ($I \propto 1/d^2$): dar 3 passos para trás diminui a taxa de dose recebida em NOVE VEZES ($3^2 = 9$). Em ocorrências radiológicas militares, a distância é a ferramenta de proteção mais barata, eficaz e imediata.
  - Referências: CNEN (Norma NN 3.01: *Diretrizes Básicas de Proteção Radiológica*); IAEA (*Safety Standards Series*); Hall, E. J. (*Radiobiology for the Radiologist*).
- **Forma**: Padronizar grandezas em KaTeX.
- **Fixação**: 3 questões comentadas analisando decaimento alfa de radioisótopos emissores e propriedades atômicas de actinídeos.
- **Sugestão de ação**: MANTER.

## Química orgânica: fundamentos, funções e isomeria (quimica/quimica-organica)

### Introdução à Química Orgânica e Postulados de Kekulé — `quimica/introducao-quimica-organica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A evolução histórica da química orgânica (queda da Teoria da Força Vital de Berzelius a partir da síntese da ureia por Wöhler em 1828), a demarcação entre compostos inorgânicos com carbono ($CO, CO_2, HCN, H_2CO_3, CaCO_3$) e a química dos hidrocarbonetos e derivados, os postulados basilares de Kekulé (tetravalência constante do carbono, equivalência das 4 valências simples e capacidade de formar cadeias carbônicas estáveis) e os diferentes modos de representação estrutural (fórmula molecular, estrutural plana, condensada e fórmula em linhas/bastão) estão explicados com rigor impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente a decodificação da fórmula em bastão (cada vértice e extremidade representa um átomo de carbono saturado com a quantidade necessária de hidrogênios subentendidos para completar 4 ligações).
- **Como eu explicaria**:
  - Ensinaria a "Regra do Quatro de Kekulé": em química orgânica, o carbono é o arquiteto tetravalente da vida. Conte sempre 4 traços saindo de cada carbono (quatro simples, uma dupla e duas simples, duas duplas, ou uma tripla e uma simples). Se na fórmula em linhas um carbono só tem 2 traços desenhados, ele esconde obrigatoriamente $4 - 2 = 2$ hidrogênios invisíveis.
  - Para a queda da Força Vital: destacar que a síntese de Wöhler demonstrou que a química do mundo vivo e do mundo mineral é regida pelas mesmíssimas leis da física e da termodinâmica, desmistificando o vitalismo metafísico.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: *Organic Chemistry* - Seção 20.1 *Hydrocarbons*); Solomons, T. W. G., Fryhle, C. B. (*Química Orgânica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas dissecando tetravalência, fórmulas de bastão, síntese de Wöhler e tipos de fórmulas.
- **Sugestão de ação**: MANTER.

### Hibridização do Carbono e Ligações Sigma e Pi — `quimica/hibridizacao-carbono`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A necessidade conceitual da hibridização de orbitais atômicos para justificar a tetravalência do carbono no estado fundamental ($1s^2 2s^2 2p^2$), a promoção eletrônica para o estado excitado, a mistura linear de orbitais originando os híbridos:
  - Hibridização $sp^3$: 4 orbitais híbridos equivalentes com arranjo tetraédrico (ângulos de $109^\circ 28'$), apenas ligações $\sigma$, 25% de caráter $s$;
  - Hibridização $sp^2$: 3 orbitais híbridos em arranjo trigonal plano (ângulos de $120^\circ$) e 1 orbital $p$ puro perpendicular formando 1 ligação $\pi$, 33,3% de caráter $s$;
  - Hibridização $sp$: 2 orbitais híbridos em arranjo linear (ângulos de $180^\circ$) e 2 orbitais $p$ puros formando 2 ligações $\pi$, 50% de caráter $s$;
  - A caracterização de ligações frontais $\sigma$ (fortes e cilíndricas) e laterais $\pi$ (mais fracas e expostas à adição eletrofílica), bem como a extensão da hibridização para nitrogênio ($sp^3$ piramidal com par isolado) e oxigênio ($sp^3$ angular com dois pares isolados) estão explicadas com rigor absoluto.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Muito didático o método da contagem de nuvens eletrônicas para identificação instantânea da hibridização.
- **Como eu explicaria**:
  - Ensinaria o "Mnemônico dos Dedos da Hibridização":
    - Carbono só com ligações simples: faz 4 direções $\implies sp^3$ (tetraédrico, $109^\circ 28'$);
    - Carbono com 1 ligação dupla: faz 3 direções $\implies sp^2$ (trigonal plano, $120^\circ$);
    - Carbono com 1 ligação tripla (ou duas duplas acumuladas): faz 2 direções $\implies sp$ (linear, $180^\circ$).
  - Na força da ligação: "A ligação simples é sempre $\sigma$ (frontal, forte, permite rotação livre no espaço); a ligação dupla tem uma $\sigma$ e uma $\pi$ lateral; a tripla tem uma $\sigma$ e duas $\pi$. A ligação $\pi$ não tem rotação livre (trava a geometria no plano) e seus elétrons ficam expostos fora do eixo internuclear, sendo o alvo perfeito para ataques de reagentes eletrófilos".
  - Referências: OpenStax Chemistry 2e (Capítulo 8: *Advanced Theories of Covalent Bonding* - Seção 8.2 *Hybrid Atomic Orbitals*); Vollhardt & Schore (*Química Orgânica*).
- **Forma**: Padronizar expressões e ângulos em KaTeX.
- **Fixação**: 4 questões dissecando tipos de sobreposição de orbitais, propadieno acumulado, amônia e porcentagem de caráter $s$.
- **Sugestão de ação**: MANTER.

### Classificação de Cadeias Carbônicas — `quimica/classificacao-cadeias`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A classificação individual dos átomos de carbono na estrutura (primário: ligado a no máximo 1 outro carbono; secundário: ligado a 2; terciário: ligado a 3; quaternário: ligado a 4 carbonos), e a taxonomia completa das cadeias carbônicas:
  - Quanto ao fechamento: aberta/acíclica/alifática versus fechada/cíclica (e cadeias mistas);
  - Quanto à disposição dos átomos: normal/reta versus ramificada (presença de carbonos terciários ou quaternários na cadeia principal);
  - Quanto à saturação: saturada (apenas ligações simples entre carbonos) versus insaturada (presença de dupla ou tripla ligação ENTRE carbonos);
  - Quanto à natureza dos átomos: homogênea versus heterogênea (presença de heteroátomo como $O, N, S, P$ covalentemente intercalado entre átomos de carbono);
  - Quanto ao caráter aromático: aromática (anéis benzênicos obedecendo à Regra de Hückel $4n+2$) versus alicíclica/não-aromática estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Muito bom o alerta contra a pegadinha clássica da carbonila ($C=O$ não torna a cadeia insaturada, pois a insaturação deve estar entre carbonos!).
- **Como eu explicaria**:
  - Ensinaria o "Checklist das 4 Perguntas da Cadeia":
    1) É aberta ou fechada?
    2) Tem carbono saindo para fora do caminho principal? (se tiver ramificação com carbono terciário/quaternário $\implies$ ramificada; se for uma linha contínua só com carbonos primários e secundários $\implies$ normal);
    3) Tem dupla ou tripla ENTRE carbonos? (cuidado: uma ligação $C=O$ ou $C \equiv N$ NÃO torna a cadeia insaturada!);
    4) Tem algum intruso ($O, N, S$) no MEIO de dois carbonos? (se o oxigênio estiver na ponta como $-OH$, a cadeia continua HOMOGÊNEA; ele só é heteroátomo se estiver imprensado entre dois carbonos, como no éter $-C-O-C-$).
  - Referências: OpenStax Chemistry 2e (Capítulo 20); Solomons (*Química Orgânica*).
- **Forma**: Padronizar representações em KaTeX.
- **Fixação**: 3 questões comentando identificação de carbonos primários a quaternários, insaturação e heteroátomos.
- **Sugestão de ação**: MANTER.

### Hidrocarbonetos: Classificação e Propriedades Gerais — `quimica/hidrocarbonetos-classificacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A definição de hidrocarbonetos como compostos exclusivamente binários formados por carbono e hidrogênio, as famílias fundamentais (alcanos/parafinas, alcenos/olefinas, alcinos, alcadienos/dienos, cicloalcanos e cicloalcenos), as fórmulas gerais ($C_n H_{2n+2}$ para alcanos, $C_n H_{2n}$ para alcenos e cicloalcanos, $C_n H_{2n-2}$ para alcinos e alcadienos), o conceito de Grau de Insaturação / Índice de Deficiência de Hidrogênio ($IDH = C + 1 - H/2$) e a caracterização dos hidrocarbonetos aromáticos (benzeno, naftaleno, antraceno) com a Regra de Aromaticidade de Hückel ($4n+2$ elétrons $\pi$ deslocalizados em anel planar) estão explicados com rigor absoluto.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O uso do IDH é um atalho matemático brilhante para provas avançadas de química.
- **Como eu explicaria**:
  - Ensinaria a "Lógica do Desconto de Hidrogênios": o alcano linear saturado ($C_n H_{2n+2}$) é a casa cheia de hidrogênios (capacidade máxima). A partir dele:
    - Fechou um anel cíclico? Perca 2 hidrogênios ($C_n H_{2n}$);
    - Formou uma ligação dupla? Perca 2 hidrogênios ($C_n H_{2n}$);
    - Formou uma ligação tripla? Perca 4 hidrogênios ($C_n H_{2n-2}$);
    - Formou um anel aromático benzênico? Pede 1 anel + 3 duplas = perda de 8 hidrogênios!
  - Para a Regra de Hückel ($4n+2$): o anel benzênico possui 6 elétrons $\pi$ ($n=1$), sendo extraordinariamente estável devido à ressonância cíclica aromática.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.1); IUPAC Gold Book (*hydrocarbons*, *aromaticity*).
- **Forma**: Padronizar fórmulas gerais em KaTeX.
- **Fixação**: 4 questões comentando hidrocarbonetos de petróleo, fórmulas gerais e equivalência de insaturações.
- **Sugestão de ação**: MANTER.

### Nomenclatura Sistemática de Hidrocarbonetos — `quimica/nomenclatura-hidrocarbonetos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. O sistema oficial de nomenclatura da IUPAC baseado no esquema tripartite:
  - Prefixo (número de carbonos na cadeia principal: met, et, prop, but, pent, hex, hept, oct, non, dec);
  - Infixo/Intermediário (tipo de ligação: an para saturada, en para dupla, in para tripla, dien para duas duplas);
  - Sufixo (função química: -o para hidrocarbonetos);
  - Regras sistemáticas de escolha da cadeia principal (maior número de carbonos contendo obrigatoriamente as insaturações; em caso de empate, a mais ramificada), numeração da cadeia (regra dos menores números priorizando insaturações sobre ramificações), nomenclatura e ordem alfabética de grupos substituintes/radicais (metil, etil, propil, isopropil, butil, sec-butil, isobutil, terc-butil, vinil, fenil e benzil) e posições no anel benzênico (orto/1,2, meta/1,3, para/1,4) estão perfeitamente corretos.
- **Lacunas**: A seção precisa reforçar a atualização oficial da IUPAC quanto ao posicionamento do número localizador imediatamente antes do infixo (ex.: *but-2-eno* em vez da nomenclatura antiga *2-buteno*, e *pentan-2-ol* em vez de *2-pentanol*), alertando que as bancas militares cobram ambas as formas indistintamente.
- **Didática**: Excelente o mapeamento visual dos radicais de 3 e 4 carbonos (isopropil, sec-butil e terc-butil), que são as maiores pedras de tropeço dos candidatos.
- **Como eu explicaria**:
  - Ensinaria o "Mapeamento dos Radicais de 4 Carbonos (Os Quatro Butis)":
    - **Butil** (normal): traço ligado na ponta de uma cadeia reta de 4 carbonos;
    - **Sec-Butil**: traço ligado no carbono secundário de uma cadeia reta;
    - **Isobutil**: cadeia em formato de Y (isopropil na ponta), mas ligada pelo carbono primário da haste;
    - **Terc-Butil**: carbono central ligado a 3 grupos metila (como uma pata de galinha), ligado à cadeia principal pelo carbono terciário.
  - Na ordem de escrita: radicais entram sempre em estrita ordem alfabética, ignorando prefixos multiplicadores (*di, tri, tetra*) e prefixos com hífen (*sec-, terc-*), mas considerando *iso*!
  - Referências: IUPAC Blue Book (*Nomenclature of Organic Chemistry*); OpenStax Chemistry 2e (Capítulo 20: Seção 20.1).
- **Forma**: Mais de 190 fórmulas com caracteres Unicode no texto. Converter sistematicamente para KaTeX.
- **Fixação**: 5 questões cobrindo cadeia principal mais longa, numeração por menores números e posições orto/meta/para.
- **Sugestão de ação**: AJUSTES PONTUAIS (conversão KaTeX e atualização terminológica IUPAC).

### Propriedades Físicas dos Hidrocarbonetos — `quimica/propriedades-hidrocarbonetos`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A natureza apolar predominante dos hidrocarbonetos (baixa diferença de eletronegatividade entre carbono e hidrogênio, $\Delta EN \approx 0,4$), as forças intermoleculares do tipo dispersão de London (dipolo induzido-dipolo induzido), a imiscibilidade em água (lipofilicidade / hidrofobicidade: *"semelhante dissolve semelhante"*), a densidade menor que a da água líquida (flutuam na superfície em vazamentos de combustíveis), o estado físico nas CNTP (alcanos de 1 a 4 carbonos gasosos; de 5 a 17 carbonos líquidos; acima de 18 carbonos sólidos parafinosos) e a influência da massa molar (maior cadeia $\implies$ maior ponto de ebulição) e das ramificações (isômeros mais ramificados possuem menor área de contato superficial, interações de London mais fracas e menor ponto de ebulição) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A conexão operacional com sinistros de derramamento de combustível em corpos d'água (a gasolina e o óleo diesel flutuam espalhando vapores inflamáveis a sotavento) é de extrema pertinência para o bombeiro militar.
- **Como eu explicaria**:
  - Ensinaria as tendências de ebulição por duas regras estritas:
    - Regra 1: "Cadeia maior ganha de cadeia menor" (mais carbonos $\implies$ nuvem eletrônica mais pesada e polarizável $\implies$ forças de London mais intensas $\implies$ ponto de ebulição mais alto);
    - Regra 2: "Entre isômeros com a mesma massa, a cadeia reta ganha da ramificada". A cadeia linear é como duas tiras de velcro esticadas (grande área de contato); a cadeia ramificada se enrola numa esfera compacta como uma bola de tênis (contato pontual mínimo). Por isso o pentano linear ferve a $36^\circ\text{C}$ e o neopentano (2,2-dimetilpropano) ferve a meros $9,5^\circ\text{C}$ (já é um gás no calor!).
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.1); Solomons (*Química Orgânica*).
- **Forma**: Padronizar fórmulas em KaTeX.
- **Fixação**: 4 questões comentadas analisando pontos de ebulição de alcanos, viscosidade e densidade relativa em água.
- **Sugestão de ação**: MANTER.

### Funções Orgânicas Oxigenadas, Nitrogenadas e Halogenadas — `quimica/funcoes-organicas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A identificação dos grupos funcionais das famílias oxigenadas (álcool: $-OH$ em carbono saturado; enol: $-OH$ em carbono insaturado com dupla; fenol: $-OH$ diretamente no anel aromático; éter: $-O-$ heteroátomo; aldeído: $-CHO$ carbonila terminal; cetona: $-CO-$ carbonila secundária entre carbonos; ácido carboxílico: $-COOH$ carboxila; éster: $-COO-$ carboxilato de alquila; anidrido acílico), nitrogenadas (aminas primárias, secundárias e terciárias; amidas com carbonila conjugada $-CONH_2$; nitrilas $-C \equiv N$; nitrocompostos $-NO_2$) e derivados halogenados (haletos orgânicos e haletos de acila) estão descritos com total precisão taxonômica.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O contraste direto entre álcool, enol e fenol evita a confusão taxonômica mais recorrente em exames vestibulares.
- **Como eu explicaria**:
  - Ensinaria o "Mapeamento das 3 Hidroxilas":
    1) Hidroxila em carbono saturado ($sp^3$) = **ÁLCOOL** (comportamento quase neutro em água, sofre desidratação e oxidação);
    2) Hidroxila em carbono com ligação dupla ($sp^2$ acíclico) = **ENOL** (instável, entra em tautomeria ceto-enólica convertendo-se em aldeído ou cetona);
    3) Hidroxila diretamente presa a um anel benzênico = **FENOL** (ácido fraco, ioniza liberando $H^+$ devido à estabilização por ressonância do ânion fenolato).
  - A diferença crucial entre amina e amida: "A amina é derivada da amônia ($NH_3$), tendo nitrogênio ligado a carbonos saturados ou aromáticos (caráter básico); a amida tem o nitrogênio colado diretamente numa carbonila $C=O$, perdendo a basicidade e tornando-se neutra".
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.2 *Alcohols and Ethers*, Seção 20.3 *Aldehydes, Ketones, Carboxylic Acids, and Esters*, Seção 20.4 *Amines and Amides*); IUPAC Gold Book.
- **Forma**: Padronizar representações em KaTeX.
- **Fixação**: 4 questões ricas cobrindo identificação funcional em moléculas farmacológicas complexas e diferenciação álcool/fenol/éter.
- **Sugestão de ação**: MANTER.

### Nomenclatura Sistemática das Funções Orgânicas — `quimica/nomenclatura-funcoes`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A aplicação sistemática das regras IUPAC para compostos funcionalizados:
  - Sufixos funcionais: -ol (álcool), -al (aldeído), -ona (cetona), ácido ...-oico (ácido carboxílico), -oato de ...-ila (éster), -amina (amina), -amida (amida), -nitrila (nitrila);
  - Hierarquia de prioridade na escolha da cadeia principal e numeração dos carbonos: Ácido Carboxílico > Éster > Amida > Nitrila > Aldeído > Cetona > Álcool > Amina > Insaturações (Dupla > Tripla) > Ramificações/Haletos;
  - Regra de numeração pela extremidade mais próxima do grupo funcional prioritário;
  - Nomenclatura de polifunções utilizando prefixos como substituintes (hidroxi, amino, oxo) estão explicadas com rigor exemplar.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A tabela de hierarquia de funções prioritárias da IUPAC é um diferencial indispensável para resolver questões de alta complexidade.
- **Como eu explicaria**:
  - Ensinaria o mnemônico da "Pirâmide de Poder da IUPAC":
    "O Chefe supremo é sempre o Ácido Carboxílico (terminou em carboxila, a numeração começa compulsoriamente no carbono 1 dele). Depois vêm os derivados com 3 ligações a heteroátomos (éster, amida, nitrila); em seguida as carbonilas simples (aldeído na ponta, cetona no meio); depois as hidroxilas e aminas (álcool, amina); e lá no chão da pirâmide estão as insaturações e ramificações".
  - Se uma molécula tiver um grupo carboxila e um grupo álcool na mesma cadeia, o carboxila é o rei (o nome termina em *-oico*) e o álcool vira um mero radical plebeu chamado *hidroxi-* (ex.: ácido 2-hidroxipropanoico / ácido lático).
  - Referências: IUPAC (*Blue Book: Rules for the Nomenclature of Organic Chemistry*); OpenStax Chemistry 2e (Capítulo 20).
- **Forma**: Padronizar nomenclaturas e estruturas em KaTeX.
- **Fixação**: 4 questões comentadas dissecando ésteres, ácidos dicarboxílicos, cetonas e aminas.
- **Sugestão de ação**: MANTER.

### Propriedades Físicas dos Compostos Orgânicos — `quimica/propriedades-compostos-organicos`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A correlação direta entre grupos funcionais, polaridade molecular e forças intermoleculares resultantes, a hierarquia de pontos de ebulição para compostos de massa molar comparável:
  $$\text{Ácido Carboxílico} > \text{Álcool} > \text{Amina} > \text{Cetona/Aldeído} > \text{Éter/Éster} > \text{Hidrocarboneto}$$
  a formação de dímeros em ácidos carboxílicos por pontes de hidrogênio duplas, solubilidade em água regida pelo balanço hidrofílico/lipofílico (a "regra dos 4 carbonos": álcoois e ácidos monocarboxílicos com até 4 carbonos são infinitamente miscíveis em água; à medida que a cadeia carbônica apolar cresce, a solubilidade em água cai drasticamente) e comportamento de tensoativos/sabões e micelas estão explicados com rigor analítico.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente o contraste térmico entre etanol ($PE \approx 78^\circ\text{C}$) e ácido acético ($PE \approx 118^\circ\text{C}$) fundamentado nos dímeros estáveis com duas pontes de hidrogênio.
- **Como eu explicaria**:
  - Ensinaria a "Balança Anfipática da Solubilidade": imagine a molécula orgânica em uma balança. De um lado da balança está a cabeça polar hidrofílica ($-OH, -COOH, -NH_2$), que ama a água e quer dissolver; do outro lado está a cauda apolar hidrofóbica (a cadeia carbônica de hidrocarboneto), que detesta a água e quer se isolar. Se a cauda tem 1 a 3 carbonos (como etanol ou vinagre), a cabeça polar vence com facilidade e a substância é totalmente miscível em água. Se a cauda tem 10, 12 ou 18 carbonos (como o ácido esteárico ou o colesterol), a cauda gordurosa esmaga a cabeça polar e a substância torna-se insolúvel em água, agindo como sabão formador de micelas.
  - Referências: OpenStax Chemistry 2e (Capítulo 20); Solomons (*Química Orgânica*).
- **Forma**: Padronizar unidades e fórmulas em KaTeX.
- **Fixação**: 4 questões comentadas analisando pontos de ebulição, ligações de hidrogênio e solubilidade comparada.
- **Sugestão de ação**: MANTER.

### Isomeria Plana (Constitucional) — `quimica/isomeria-plana`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A definição formal de isomeria (mesma fórmula molecular e diferentes fórmulas estruturais e propriedades físico-químicas), e as 5 modalidades clássicas de isomeria plana/constitucional:
  - Isomeria de Cadeia / Núcleo: mesma função e mesma posição de insaturação/heteroátomo, diferindo na estrutura da cadeia carbônica (aberta vs fechada, normal vs ramificada);
  - Isomeria de Posição: mesma função e mesma cadeia, diferindo na localização de uma insaturação, ramificação ou grupo funcional;
  - Isomeria de Função: substâncias com a mesma fórmula molecular pertencentes a funções químicas distintas (pares clássicos: álcool e éter; aldeído e cetona; ácido carboxílico e éster);
  - Isomeria de Compensação / Metameria: caso especial de posição diferindo na localização do heteroátomo na cadeia carbônica (em éteres, ésteres, aminas secundárias e tioéteres);
  - Tautomeria / Isomeria Dinâmica: caso especial de isomeria de função em equilíbrio dinâmico com migração de um próton e alternância de ligação dupla (tautomeria aldo-enólica e ceto-enólica) estão descritos com clareza impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Excelente o esclarecimento sobre a metameria como modalidade específica de posição do heteroátomo e a dinâmica da tautomeria.
- **Como eu explicaria**:
  - Ensinaria o "Checklist da Eliminação Rápida em Isomeria Plana":
    1) As funções químicas são diferentes? Se SIM, verifique se estão em equilíbrio dinâmico (se envolver enol $\rightleftharpoons$ aldeído/cetona $\implies$ **TAUTOMERIA**; se forem compostos estáveis isolados como álcool/éter $\implies$ **FUNÇÃO**);
    2) As funções são iguais? O esqueleto da cadeia mudou (uma é normal e a outra é ramificada, ou uma é aberta e a outra é cíclica)? Se SIM $\implies$ **CADEIA**;
    3) O esqueleto é idêntico? Mudou a posição de um heteroátomo intercalado entre carbonos? Se SIM $\implies$ **METAMERIA**;
    4) Se mudou apenas o número localizador de onde está pendurada a hidroxila, a dupla ligação ou a metila $\implies$ **POSIÇÃO**.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.1); Khan Academy (Isomeria constitucional).
- **Forma**: Padronizar equações de equilíbrio tautomérico em KaTeX.
- **Fixação**: 3 questões comentadas analisando pares isoméricos clássicos de combustíveis e solventes.
- **Sugestão de ação**: MANTER.

### Isomeria Geométrica (Cis-Trans / E-Z) — `quimica/isomeria-geometrica`
- Nota: 4 · Prioridade: MÉDIA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. As condições fundamentais para ocorrência de estereoisometria geométrica:
  - Em compostos de cadeia aberta: presença de ligação dupla que impeça a rotação livre em torno do eixo internuclear, e cada carbono da dupla deve possuir dois ligantes diferentes entre si ($R_1 \ne R_2$ e $R_3 \ne R_4$);
  - Em compostos cíclicos: presença de pelo menos dois carbonos do anel com ligantes diferentes entre si (isomeria cis-trans em anéis);
  - A nomenclatura clássica Cis (ligantes idênticos ou de maior relevância no mesmo lado do plano de referência) versus Trans (em lados opostos);
  - O sistema oficial e moderno $E-Z$ da IUPAC baseado nas Regras de Prioridade de Cahn-Ingold-Prelog (CIP: prioridade ditada pelo maior número atômico $Z$ do átomo diretamente ligado ao carbono da dupla): $Z$ (*zusammen*, juntos/mesmo lado) e $E$ (*entgegen*, opostos);
  - As discrepâncias nas propriedades físicas: isômeros *cis* possuem momento dipolar resultante não-nulo ($\vec{\mu}_R > 0$, polares, com maior ponto de ebulição), enquanto isômeros *trans* lineares simétricos possuem $\vec{\mu}_R = 0$ (apolares, menor ponto de ebulição, mas melhor empacotamento cristalino e maior ponto de fusão) estão perfeitamente elucidados.
- **Lacunas**: Deve incluir a distinção biológica e nutricional de gorduras saturadas, insaturadas *cis* (óleos vegetais fluidos com cadeia dobrada) e gorduras *trans* hidrogenadas industrialmente (cadeia retificada rígida que empacota e entope artérias), tema com altíssima recorrência interdisciplinar.
- **Didática**: Muito boa clareza no método CIP de Cahn-Ingold-Prelog.
- **Como eu explicaria**:
  - Ensinaria o mnemônico do sistema $E-Z$:
    - **Z**: de *Zusammen* (alemão para "juntos") $\rightarrow$ mnemônico sonoro: *"Z-ame side"* (no meZmo lado da dupla);
    - **E**: de *Entgegen* (alemão para "opostos") $\rightarrow$ mnemônico sonoro: *"E-nemigos"* (em lados opostos).
  - Regra de prioridade CIP: "Olhe apenas para o carbono da esquerda: compare o número atômico $Z$ dos dois átomos colados nele. Quem tiver maior $Z$ ganha a medalha de ouro (#1). Agora olhe para o carbono da direita e repita. Se as duas medalhas de ouro estiverem no mesmo semiplano $\implies Z$; se estiverem cruzadas $\implies E$".
  - Referências: IUPAC (*Basic Terminology of Stereochemistry*); OpenStax Chemistry 2e (Capítulo 20); Solomons (*Química Orgânica*).
- **Forma**: Padronizar representações geométricas em KaTeX.
- **Fixação**: 3 questões comentadas dissecando condições necessárias de isomeria geométrica em alcenos.
- **Sugestão de ação**: AJUSTES PONTUAIS (conversão KaTeX e inserção do impacto fisiológico das gorduras trans).

### Isomeria Óptica — `quimica/isomeria-optica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A quiralidade molecular (assimetria espacial com imagem especular não sobreponível), o átomo de carbono quiral / assimétrico ($C^*$, hibridizado em $sp^3$ ligado a 4 grupos substituintes diferentes entre si), a interação com a luz polarizada em polarímetro de Biot, a atividade óptica (isômero dextrogiro $d$ / $+$ que desvia o plano de vibração da luz para a direita e levogiro $l$ / $-$ que desvia para a esquerda), enantiômeros / antípodas ópticos (imagens especulares com propriedades físicas aquirais idênticas como PF, PE e densidade, mas desvios ópticos rigorosamente opostos em módulo e reatividades biológicas antagônicas), diastereoisômeros (estereoisômeros que não são imagens especulares e possuem propriedades físicas distintas), mistura racêmica / racemato (mistura equimolar $50\%$ dextrogiro e $50\%$ levogiro, opticamente inativa por compensação externa), compostos meso (molécula com planos internos de simetria e carbonos quirais compensados internamente, opticamente inativa) e a regra de van 't Hoff para cálculo do número máximo de estereoisômeros ($2^n$ isômeros opticamente ativos e $2^{n-1}$ misturas racêmicas, para $n$ carbonos quirais diferentes) estão explicados com rigor enciclopédico.
- **Lacunas**: Nenhuma relevante (seção exemplar com 4.103 palavras).
- **Didática**: A analogia das mãos direita e esquerda (quiralidade do grego *cheir* = mão) e a citação do caso histórico trágico da talidomida (onde o enantiômero $(R)$ é sedativo seguro e o enantiômero $(S)$ é teratogênico grave) enriquecem extraordinariamente a compreensão do papel biológico da quiralidade.
- **Como eu explicaria**:
  - Ensinaria o "Teste da Luva da Quiralidade": suas mãos direita e esquerda são imagens perfeitas no espelho, mas é absolutamente impossível sobrepô-las com as palmas viradas para baixo (o polegar direito aponta para um lado e o esquerdo para o outro). Tente calçar uma luva da mão direita na mão esquerda: não entra! Os receptores biológicos do nosso corpo (enzimas, receptores olfativos e sinapses) são feitos de proteínas quirais (luvas assimétricas). Se o enantiômero certo encaixar, produz o efeito terapêutico; o enantiômero invertido não encaixa ou pode encaixar em outro receptor provocando toxicidade severa.
  - Para a contagem matemática: com $n$ carbonos quirais dissimétricos:
    $$N_{\text{ativos}} = 2^n \quad \text{e} \quad N_{\text{racêmicos}} = \frac{2^n}{2} = 2^{n-1}$$
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.1); IUPAC Gold Book (*chirality*, *enantiomer*); Solomons (*Química Orgânica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões de alto nível comentando identificação de carbonos quirais, misturas racêmicas e diastereoisômeros.
- **Sugestão de ação**: MANTER.

### Acidez e Basicidade de Compostos Orgânicos — `quimica/acidez-basicidade-organica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A hierarquia universal de acidez nos compostos orgânicos:
  $$\text{Ácido Carboxílico} > \text{Fenol} > \text{Água} > \text{Álcool} > \text{Alcino Terminal} > \text{Amoníaco} > \text{Hidrocarboneto}$$
  a fundamentação eletrônica da estabilização da base conjugada (o ânion carboxilato estabilizado por ressonância entre dois oxigênios eletronegativos idênticos; o ânion fenolato estabilizado por deslocalização da carga negativa no anel aromático; e o ânion alcóxido desestabilizado pela ausência de ressonância), o Efeito Indutivo em ácidos carboxílicos (efeito elétron-atraente $-I$ de halogênios que dispersa a carga negativa e dispara a acidez, como no ácido tricloroacético versus ácido acético, e efeito da distância), o Efeito Mesomérico/Ressonância ($\pm M$) e a escala de basicidade das aminas:
  - Em fase gasosa: Amina terciária > secundária > primária > amônia (devido ao efeito indutivo elétron-doador $+I$ dos grupos alquila estabilizando o cátion amônio);
  - Em solução aquosa: Amina secundária > amina primária > amina terciária > amônia $\gg$ amina aromática (balanço de compromisso entre o efeito doador $+I$ e o impedimento estérico à hidratação/solvatação aquosa); o caráter extremamente fraco das arilaminas (anilina) por deslocalização do par de elétrons do nitrogênio no anel benzênico estão tratados com rigor de nível superior.
- **Lacunas**: Nenhuma relevante (seção monumental de 3.837 palavras).
- **Didática**: A dissecção da anomalia de basicidade das aminas alifáticas em meio aquoso (secundária > primária > terciária) é um dos tópicos mais difíceis e foi explicada com absoluta clareza.
- **Como eu explicaria**:
  - Ensinaria o "Princípio da Felicidade da Carga Negativa": um ácido só é forte se a sua base conjugada resultante for estável ("feliz") para carregar a carga negativa que sobrou:
    - No ácido acético, a carga negativa fica dividida democraticamente entre dois átomos de oxigênio por ressonância;
    - No ácido tricloroacético, três átomos de cloro vorazes puxam elétrons por efeito indutivo ($-I$), espalhando a carga negativa por toda a molécula $\implies$ base conjugada ultraestável $\implies$ ácido forte como mineral!
    - No etanol, a carga fica confinada em um único oxigênio sem ressonância, e a cadeia etila ainda empurra elétrons por $+I$, tornando o alcóxido instável $\implies$ ácido infinitamente mais fraco que a água.
  - Referências: OpenStax Chemistry 2e (Capítulo 14 e 20); Vollhardt & Schore (*Química Orgânica*); Solomons (*Química Orgânica*).
- **Forma**: Padronizar equilíbrios ácido-base e $K_a$ em KaTeX.
- **Fixação**: 4 questões aprofundadas cobrindo acidez comparada de derivados clorados, fenol versus álcoois e basicidade de aminas.
- **Sugestão de ação**: MANTER.

## Reações orgânicas (quimica/reacoes-organicas)

### Classificação das Reações Orgânicas e Intermediários — `quimica/classificacao-reacoes-organicas`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. As modalidades de cisão de ligações covalentes (homolítica com geração de radicais livres com elétron desemparelhado versus heterolítica com geração de carbocátions e carbânions), a definição e caracterização eletrônica de reagentes eletrófilos ($E^+$, ácidos de Lewis receptores de elétrons) e nucleófilos ($Nu^-$, bases de Lewis doadoras de pares de elétrons), os quatro grandes tipos de reações orgânicas (adição, eliminação, substituição e oxirredução), intermediários reacionais e perfis de energia potencial de coordenadas de reação estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A analogia das espécies eletrófilas e nucleófilas fundamentada em atrações de cargas e polaridades facilita a retenção de mecanismos reacionais.
- **Como eu explicaria**:
  - Ensinaria os dois atores principais do teatro da química orgânica:
    - **Eletrófilo** ("Amante de elétrons"): é uma espécie com deficiência de carga (positiva ou octeto incompleto) que ataca regiões com alta densidade eletrônica (como ligações duplas $\pi$ ou anéis aromáticos);
    - **Nucleófilo** ("Amante de núcleos"): é uma espécie rica em elétrons (com carga negativa ou pares de elétrons não-ligantes) que ataca centros atômicos com carga positiva ou carbono com polarização $\delta^+$ (como o carbono da carbonila $C=O$ ou de haletos de alquila).
  - Para as cisões de ligação: a homolítica é o "divórcio amigável 50/50" (cada carbono fica com seu elétron original gerando radicais); a heterolítica é o "golpe do baú" (o átomo mais eletronegativo arranca os dois elétrons da ligação sozinho, gerando íons).
  - Referências: OpenStax Chemistry 2e (Capítulo 20); Solomons, T. W. G. (*Química Orgânica*); Vollhardt & Schore (*Química Orgânica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas dissecando eletrófilos/nucleófilos, carbocátions e cisões homolíticas.
- **Sugestão de ação**: MANTER.

### Reações de Adição — `quimica/reacoes-adicao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A adição eletrofílica em alcenos e alcinos (hidrogenação catalítica heterogênea com $Ni/Pt$, halogenação com descoloração característica da água de bromo $Br_2$, hidro-halogenação com $HX$ e hidratação ácida), a Regra de Markovnikov (o hidrogênio liga-se preferencialmente ao carbono da dupla que já contém maior número de hidrogênios, via formação do carbocátion mais estável: terciário > secundário > primário), o Efeito Kharasch / Adição Anti-Markovnikov (adição exclusiva de $HBr$ na presença de peróxidos via mecanismo radicalar), e adições nucleofílicas em carbonilas de aldeídos e cetonas (formação de cianidrinas e hemiacetais) estão desenvolvidos com precisão cirúrgica.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A justificativa mecanicista da Regra de Markovnikov através da estabilidade comparada de carbocátions secundários versus primários desmistifica a memorização cega.
- **Como eu explicaria**:
  - Ensinaria o mnemônico tradicional da Regra de Markovnikov: "Quem mais tem, mais recebe! O átomo de hidrogênio é adicionado ao carbono da ligação dupla que JÁ TEM mais hidrogênios colados nele".
  - A explicação científica por trás da regra: ao atacar a dupla ligação, o próton $H^+$ se junta ao carbono da ponta para deixar a carga positiva no carbono mais interno e ramificado. Quanto mais grupos alquila vizinhos cercarem o carbocátion, mais esses grupos empurram elétrons por efeito indutivo ($+I$) e hiperconjugação, estabilizando a carga positiva.
  - No teste analítico do bromo: o bromo líquido dissolvido em $CCl_4$ é castanho-avermelhado escuro. Ao gotejá-lo num frasco com alceno insaturado, a cor some instantaneamente (descoloração do bromo), provando a presença de ligação dupla por adição de $Br_2$.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.1); Khan Academy (Reações de adição em alcenos).
- **Forma**: Padronizar mecanismos e setas em KaTeX.
- **Fixação**: 5 questões ricas dissecando hidratação de alcenos, regra de Markovnikov e halogenação.
- **Sugestão de ação**: MANTER.

### Reações de Eliminação — `quimica/reacoes-eliminacao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A reação de eliminação como rota de síntese de insaturações (alcenos e alcinos), a desidratação de álcoois catalisada por ácido sulfúrico (intramolecular a $170^\circ\text{C}$ formando alcenos versus intermolecular a $140^\circ\text{C}$ formando éteres simétricos), a desidro-halogenação de haletos orgânicos por bases fortes em meio alcoólico ($KOH$ em etanol), a Regra de Saytzeff / Zaitsev (a eliminação do hidrogênio ocorre preferencialmente a partir do carbono vizinho MENOS hidrogenado, originando o alceno mais substituído e termodinamicamente mais estável) e os mecanismos $E1$ e $E2$ estão expostos com clareza impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: O contraste contundente entre as temperaturas da desidratação intramolecular e intermolecular do etanol evita uma das pegadinhas mais clássicas de bancas examinadoras.
- **Como eu explicaria**:
  - Ensinaria a Regra de Saytzeff pelo mnemônico do "Cobrador de Impostos Implacável": Saytzeff é o inverso de Markovnikov. Na hora de arrancar o hidrogênio da molécula para formar a ligação dupla, ele cobra o imposto do carbono mais pobre (o carbono que já tem MENOS hidrogênios ligados a ele).
  - A justificativa termodinâmica: o alceno mais substituído (com mais grupos alquila presos aos carbonos da dupla) é mais estável devido à maior dispersão de elétrons por hiperconjugação.
  - Para a desidratação do etanol:
    - Alta temperatura ($170^\circ\text{C}$): energia térmica violenta quebra a molécula internamente, arrancando $H$ e $OH$ da mesma molécula para formar eteno ($CH_2=CH_2$) e água;
    - Temperatura branda ($140^\circ\text{C}$): energia suficiente apenas para juntar duas moléculas de álcool, formando éter dietílico ($CH_3CH_2-O-CH_2CH_3$) e água.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.2); Solomons (*Química Orgânica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas cobrindo desidratação de álcoois, regra de Saytzeff e formação de alcenos.
- **Sugestão de ação**: MANTER.

### Reações de Substituição — `quimica/reacoes-substituicao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. As três grandes classes de reações de substituição orgânica:
  - Substituição Radicalar em alcanos ($S_R$): halogenação fotoquímica sob luz UV ou calor, com ordem de facilidade de ataque: carbono terciário > secundário > primário (ressaltando que o bromo é altamente regiosseletivo atacando quase exclusivamente carbonos terciários, enquanto o cloro é agressivo e estatístico);
  - Substituição Nucleofílica Alifática: mecanismos $S_N1$ (duas etapas via carbocátion planar, cinética de 1ª ordem, racemização parcial, favorecida em substratos terciários em solventes polares próticos) versus $S_N2$ (etapa única concertada com ataque nucleofílico pela retaguarda, cinética de 2ª ordem, inversão de configuração espacial de Walden, favorecida em substratos primários);
  - Substituição Eletrofílica Aromática ($S_EAr$ no anel benzênico): halogenação ($FeCl_3/FeBr_3$), nitração ácida ($HNO_3 + H_2SO_4$, geração do íon nitrônio $NO_2^+$), sulfonação ($H_2SO_4$ fumegante), alquilação e acilação de Friedel-Crafts ($AlCl_3$);
  - Teoria da Orientação e Dirigência dos Substituintes no anel aromático: grupos ativantes orto/para-dirigentes (possuem par de elétrons livres como $-OH, -NH_2, -OCH_3$ ou efeito $+I$ como grupos alquila) versus grupos desativantes meta-dirigentes (possuem carga positiva ou insaturação ligada a heteroátomo como $-NO_2, -SO_3H, -COOH, -CHO, -CN$), e a anomalia dos halogênios (desativantes fracos por efeito $-I$, mas orientadores orto/para por efeito de ressonância $+M$) estão descritos com rigor enciclopédico (seção robusta de 4.827 palavras).
- **Lacunas**: Nenhuma relevante.
- **Didática**: A dissecção da orientação no benzeno monossubstituído é das mais completas da literatura didática nacional.
- **Como eu explicaria**:
  - Ensinaria a "Regra do Vizinho Conectado ao Anel":
    - Se o átomo colado diretamente no anel só tiver ligações simples e/ou tiver elétrons sobrando (como o oxigênio do fenol ou o nitrogênio da anilina) $\implies$ ele doa elétrons por ressonância, turbina o anel (ativante) e convida o eletrófilo para entrar nas posições **ORTO** e **PARA**;
    - Se o átomo colado diretamente no anel estiver fazendo ligação dupla ou tripla com alguém mais eletronegativo que ele (como no nitrobenzeno $-N=O$, onde o nitrogênio tem dupla com oxigênio) $\implies$ ele suga elétrons para fora do anel, deixa as posições orto e para muito positivas e força o eletrófilo a entrar na posição **META**.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.1); Vollhardt & Schore (*Química Orgânica*).
- **Forma**: Padronizar anéis aromáticos e mecanismos em KaTeX.
- **Fixação**: 5 questões cobrindo halogenação de alcanos, mecanismos $S_N1/S_N2$ e dirigência aromática.
- **Sugestão de ação**: MANTER.

### Oxidação e Redução em Compostos Orgânicos — `quimica/oxidacao-reducao-organica`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. As modalidades fundamentais de oxidação de alcenos:
  - Oxidação Branda (Reativo de Baeyer: $KMnO_4$ em meio neutro/básico a frio, originando dióis vicinais/glicóis com retenção da cadeia carbônica);
  - Ozonólise ($O_3$ seguido de hidrólise na presença de zinco metálico que atua como redutor protetor impedindo que o $H_2O_2$ oxide aldeídos a ácidos carboxílicos, clivando a dupla ligação em carbonilas);
  - Oxidação Enérgica ($KMnO_4$ ou $K_2Cr_2O_7$ em meio ácido concentrado a quente: quebra completa da ligação dupla com carbonos terminais sem radicais virando $CO_2 + H_2O$, carbonos monossubstituídos virando ácidos carboxílicos e carbonos dissubstituídos virando cetonas);
  - Oxidação progressiva de álcoois (álcool primário oxidando a aldeído e depois a ácido carboxílico; álcool secundário oxidando estritamente a cetona; álcool terciário resistente à oxidação por ausência de hidrogênio no carbono alfa);
  - Testes químicos de bancada (Reativo de Tollens / Espelho de Prata e Reativo de Fehling / precipitado vermelho de $Cu_2O$ positivos apenas para aldeídos) e reações de redução com hidretos metálicos ($LiAlH_4$ e $NaBH_4$) estão explicados com rigor impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A tabela de produtos da oxidação enérgica de alcenos é a melhor ferramenta mnemônica para provas.
- **Como eu explicaria**:
  - Ensinaria a "Regra da Tesoura Molecular na Oxidação Enérgica":
    Corte a ligação dupla no meio com uma tesoura e veja quantos hidrogênios sobraram colados em cada carbono da dupla:
    - Se o carbono tinha 2 hidrogênios ($=CH_2$, ponta de cadeia) $\implies$ oxida até o limite máximo, gerando **$CO_2$ e $H_2O$**;
    - Se o carbono tinha 1 hidrogênio e 1 radical ($=CH-R$) $\implies$ oxida até **Ácido Carboxílico** ($R-COOH$);
    - Se o carbono não tinha nenhum hidrogênio ($=C(R)_2$) $\implies$ para na **Cetona** ($R-CO-R$).
  - Na oxidação de álcoois: para oxidar, o carbono precisa perder um hidrogênio junto com a hidroxila. Como o álcool terciário tem a hidroxila presa a um carbono que só faz ligações com outros carbonos (sem nenhum hidrogênio livre), ele simplesmente NÃO OXIDA em condições normais.
  - No bafômetro: a mudança de cor do alaranjado do dicromato ($Cr_2O_7^{2-}$, $Cr^{+6}$) para o verde do sulfato de cromo(III) ($Cr^{3+}$) denuncia a oxidação do etanol a ácido acético.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.2 e 20.3); Khan Academy.
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas analisando oxidação de álcoois primários e secundários, ozonólise e teste do bafômetro.
- **Sugestão de ação**: MANTER.

### Esterificação, Reativos de Grignard e Biodiesel — `quimica/esterificacao-grignard-biodiesel`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A Reação de Esterificação de Fischer (equilíbrio dinâmico reversível entre ácido carboxílico e álcool catalisado por ácido inorgânico forte, gerando éster e água; elucidação mecânica por traçador isotópico com $^{18}O$ comprovando que o oxigênio do éster provém do álcool e o grupo $-OH$ que forma a água provém do ácido carboxílico), hidrólise de ésteres (hidrólise ácida reversível versus hidrólise básica irreversível / saponificação de gorduras originando sabões e glicerol), síntese industrial do Biodiesel por Transesterificação de triglicerídeos com álcoois de cadeia curta (metanol ou etanol) em catálise básica, e a síntese por Reagentes de Grignard ($R-MgX$, compostos organometálicos contendo carbono com caráter nucleofílico acentuado que atacam carbonilas gerando álcoois após hidrólise ácida) estão expostos com clareza impecável.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A conexão ecológica e industrial da síntese do biodiesel no Brasil (matriz energética renovável) e a produção de sabão por saponificação de gorduras residuais são de alto valor pedagógico.
- **Como eu explicaria**:
  - Ensinaria a Reação de Esterificação pelo mnemônico: *"Ácido dá o OH, Álcool dá o H, juntou deu Éster e Água pra sobrar"*.
  - Para o Biodiesel: os óleos vegetais e gorduras animais são moléculas gigantescas e viscosas chamadas triglicerídeos (três cadeias longas de ácidos graxos amarradas num esqueleto de glicerol). O motor a diesel não queima bem esse óleo viscoso puro. A transesterificação com metanol/etanol atua como uma guilhotina química: ela quebra o glicerol fora (que vira glicerina pura para cosméticos) e solta as três cadeias na forma de ésteres metílicos ou etílicos fluídos, que queimam perfeitamente nos motores a diesel sem entupir os bicos injetores.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.3); Solomons (*Química Orgânica*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas cobrindo esterificação de Fischer, saponificação e síntese de biodiesel.
- **Sugestão de ação**: MANTER.

## Química aplicada (quimica/quimica-aplicada)

### Petróleo e Combustíveis — `quimica/petroleo-combustiveis`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: MEDIA (nota 37)
- **Erros de conteúdo**: Nenhum. A origem fóssil do petróleo a partir da sedimentação de fitoplâncton marinho sob alta pressão e anaerobiose, as etapas de separação física por destilação fracionada em torres atmosféricas e a vácuo, as frações de corte por faixa de ebulição (GLP $C_3-C_4$, éter de petróleo, gasolina $C_5-C_{10}$, querosene $C_{11}-C_{12}$, óleo diesel $C_{13}-C_{18}$, óleos lubrificantes, parafinas e resíduo asfáltico), processos de conversão química (craqueamento térmico e catalítico para converter frações pesadas em gasolina, e isomerização/reforma catalítica para produzir hidrocarbonetos ramificados e aromáticos), índice de octanagem da gasolina (resistência à detonação espontânea referenciada à escala onde 2,2,4-trimetilpentano/isooctano vale 100 e n-heptano vale 0), papel do etanol anidro como antidetonante ecológico e oxigenador no Brasil, combustíveis gasosos (GNV: predominantemente metano $CH_4$, e GLP: propano/butano) e poder calorífico comparado estão plenamente desenvolvidos (seção ampla de 5.164 palavras).
- **Lacunas**: Nenhuma relevante.
- **Didática**: A correlação entre a densidade dos gases (metano mais leve que o ar vs GLP mais denso que o ar) e os procedimentos de ventilação tática em vazamentos é de valor inestimável para bombeiros.
- **Como eu explicaria**:
  - Ensinaria o comportamento operacional dos gases em emergências de bombeiros:
    - O **GNV** (Gás Natural Veicular / Metano, $M = 16\text{ g/mol}$) é mais leve que o ar ($M_{\text{ar}} \approx 29\text{ g/mol}$): em caso de vazamento, ele sobe e se dissipa na atmosfera se o ambiente for ventilado no teto;
    - O **GLP** (Gás de Cozinha / Propano e Butano, $M \approx 44\text{ a }58\text{ g/mol}$) é quase DUAS VEZES mais pesado que o ar: em caso de vazamento, ele flui como um líquido invisível pelo chão, acumulando-se em ralos, bueiros e subsolos, criando uma armadilha explosiva invisível ao nível dos pés.
  - No índice de octanagem: "Octanagem não mede o poder explosivo da gasolina! Mede exatamente o contrário: a capacidade do combustível de NÃO explodir antes da hora sob compressão no pistão (resistência à detonação prematura / batida de pino)".
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.1); Speight, J. G. (*The Chemistry and Technology of Petroleum*).
- **Forma**: Padronizar reações de combustão e craqueamento em KaTeX.
- **Fixação**: 6 questões comentadas analisando craqueamento térmico, densidade relativa de gases e hidrocarbonetos de combustível.
- **Sugestão de ação**: MANTER.

### Polímeros Sintéticos e Naturais — `quimica/polimeros`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A classificação quanto à reação de síntese (polímeros de adição como PE, PP, PVC, PS e Teflon versus polímeros de condensação como poliésteres/PET, poliamidas/Nylon-6,6 e Kevlar com eliminação de pequenas moléculas de água), elastômeros e vulcanização da borracha (criação de pontes dissulfeto transversais com enxofre aumentando a elasticidade e resistência mecânica), a distinção estrutural entre termoplásticos (cadeias lineares ou ramificadas que fundem reversivelmente com o calor, permitindo reciclagem mecânica) e termofixos/terrorrígidos (redes tridimensionais com ligações cruzadas permanentes que degradam e carbonizam sem fundir, como baquelite e resina epóxi) e a toxicidade dos produtos de pirólise em incêndios urbanos (liberação de gás clorídrico $HCl$ na queima do PVC e cianeto de hidrogênio $HCN$ na queima de espumas de poliuretano e acrílicos) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A ênfase na toxicidade de fumaças plásticas e no colapso de termoplásticos em incêndios urbanos confere alto teor de contextualização profissional para o CFO BM.
- **Como eu explicaria**:
  - Ensinaria o comportamento térmico dos plásticos pela analogia da "Macarronada versus Bolo Assado":
    - **Termoplástico** (como polietileno e garrafa PET) é como um prato de espaguete cozido com fios soltos: ao aquecer, os fios deslizam facilmente uns sobre os outros e a massa amolece e funde; ao esfriar, endurece de novo, podendo ser remodelada inúmeras vezes (reciclável);
    - **Termofixo** (como a baquelite da tomada elétrica ou o capacete de bombeiro) é como uma massa de bolo assada no forno: as reações químicas criaram ligações cruzadas tridimensionais irreversíveis; se você aquecer o bolo pronto, ele não volta a virar líquido, ele queima e vira carvão.
  - Em incêndios urbanos: alertar que em locais com forros de PVC ou queima de fios elétricos, o $PVC$ libera gás cloreto de hidrogênio ($HCl$), que ao entrar em contato com o suor ou umidade das vias aéreas vira ácido clorídrico concentrado, queimando os pulmões da vítima em segundos.
  - Referências: OpenStax Chemistry 2e (Capítulo 20: Seção 20.5 *Polymers*); Callister (*Ciência e Engenharia de Materiais*).
- **Forma**: Padronizar fórmulas poliméricas em KaTeX.
- **Fixação**: 4 questões comentadas dissecando condensação fenólica, poliamidas, termoplásticos e gases de queima do PVC.
- **Sugestão de ação**: MANTER.

### Siderurgia e Metalurgia do Ferro — `quimica/siderurgia`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. Os principais minérios de ferro (hematita $Fe_2O_3$, magnetita $Fe_3O_4$), o funcionamento termoquímico do alto-forno siderúrgico:
  - Papel do coque: queima gerando calor e o agente redutor gasoso ($C + O_2 \rightarrow CO_2$; $CO_2 + C \rightarrow 2 CO$);
  - Redução escalonada dos óxidos de ferro pelo monóxido de carbono:
    $$3 Fe_2O_3 + CO \rightarrow 2 Fe_3O_4 + CO_2$$
    $$Fe_3O_4 + CO \rightarrow 3 FeO + CO_2$$
    $$FeO + CO \rightarrow Fe + CO_2$$
  - Papel do calcário ($CaCO_3$) como fundente: decomposição térmica em cal viva ($CaO$) que reage com as impurezas de sílica da ganga formando silicato de cálcio / escória líquida menos densa que flutua ($CaO + SiO_2 \rightarrow CaSiO_3$);
  - Produtos siderúrgicos: ferro-gusa (produto do alto-forno com alto teor de carbono, $3,5\text{ a }4,5\%$, duro, frágil e quebradiço) versus aço doce/comum (obtido no convertedor de oxigênio soprando $O_2$ para queimar o excesso de carbono, reduzindo o teor a $0,05-2,0\%$ com maior tenacidade e maleabilidade) e o comportamento do aço estrutural em incêndios (perda catastrófica de 50% da resistência mecânica ao atingir $\approx 550^\circ\text{C}$, provocando colapso de vigas e lajes) estão impecáveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A integração entre a química da redução do minério e a vulnerabilidade estrutural das edificações com armadura de aço sob fogo direto é brilhante para a engenharia de segurança contra incêndio do Corpo de Bombeiros.
- **Como eu explicaria**:
  - Ensinaria o papel do Calcário pela metáfora da "Faxina da Sílica": a hematita vem misturada com terra e areia (sílica, $SiO_2$, ponto de fusão altíssimo de $1700^\circ\text{C}$). Se nada for feito, a areia entope o alto-forno. O calcário entra como o detergente químico: ele se decompõe em $CaO$ (óxido básico) que reage com a $SiO_2$ (óxido ácido) em uma clássica reação ácido-base formando a escória líquida ($CaSiO_3$). Como a escória tem densidade menor que o ferro fundido líquido, ela flui por cima e é escoada separadamente.
  - Para a segurança contra incêndio: vigas de aço não precisam derreter ($PF \approx 1500^\circ\text{C}$) para derrubar um edifício! A meros $550^\circ\text{C}$ (temperatura atingida em 5 a 10 minutos de incêndio generalizado), o aço perde metade da sua resistência elástica e verga como borracha mole, derrubando o prédio. Por isso toda estrutura de aço exige revestimento térmico passivo (tinta intumescente ou argamassa projetada).
  - Referências: OpenStax Chemistry 2e (Capítulo 18: Seção 18.2 *Occurrence and Preparation of the Representative Metals*); Callister (*Ciência e Engenharia de Materiais*).
- **Forma**: Padronizar equações em KaTeX.
- **Fixação**: 4 questões comentadas cobrindo alto-forno, fundente de calcário, cálculo estequiométrico de redução e teores de carbono do ferro-gusa.
- **Sugestão de ação**: MANTER.

### Fogo, Combustão e Dinâmica do Incêndio — `quimica/fogo-combustao`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. A caracterização da combustão como reação exotérmica de oxirredução com transferência rápida de elétrons em fase gasosa, o Triângulo do Fogo (Combustível, Comburente e Calor/Energia de Ativação) e o Tetraedro do Fogo moderno (incorporação da Reação em Cadeia mantida por radicais livres intermediários $H^\bullet, OH^\bullet, O^\bullet$), combustão completa (excesso de $O_2$, gerando $CO_2$ e $H_2O$) versus combustão incompleta (escassez de $O_2$, gerando $CO$ e fuligem/carbono elementar), as classes normatizadas de incêndio (Classe A: sólidos fibrosos; Classe B: líquidos inflamáveis; Classe C: equipamentos elétricos energizados; Classe D: metais pirofóricos; Classe K: gorduras e óleos de cozinha), os métodos operacionais de extinção (resfriamento, abafamento, isolamento do combustível e quebra química da reação em cadeia por pó químico), e as três temperaturas críticas que definem o risco de inflamabilidade de substâncias:
  - Ponto de Fulgor (*flash point*): menor temperatura na qual o líquido emite vapores inflamáveis suficientes para lampejar momentaneamente se houver uma fonte externa de ignição;
  - Ponto de Combustão (*fire point*): menor temperatura na qual os vapores inflamáveis sustentam a queima contínua por pelo menos 5 segundos;
  - Ponto de Ignição / Autoignição: temperatura na qual os vapores inflamam espontaneamente em contato com o ar, SEM a necessidade de centelha ou chama piloto externa estão irrepreensíveis.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Seção central da matriz de conhecimento da carreira de Oficial Bombeiro Militar, desenvolvida com autoridade técnica absoluta.
- **Como eu explicaria**:
  - Ensinaria o "Tetraedro da Extinção": cada método de combate ao fogo ataca cirurgicamente uma das quatro faces do tetraedro:
    1) Jateamento de Água $\implies$ ataca o CALOR por **Resfriamento** (aproveita o colossal calor latente de vaporização da água);
    2) Tampa da panela ou gás $CO_2 \implies$ ataca o COMBURENTE por **Abafamento** (reduz a concentração de $O_2$ no ar para menos de 14%);
    3) Fechar a válvula do registro de gás $\implies$ ataca o COMBUSTÍVEL por **Isolamento**;
    4) Extintor de Pó Químico Seco (PQS) $\implies$ ataca a **Reação em Cadeia**: as partículas de bicarbonato liberam radicais que neutralizam os radicais livres da chama na fase gasosa, extinguindo o fogo sem resfriar.
  - Para as temperaturas: a analogia do fósforo:
    - Ponto de Fulgor: acende um fósforo perto, dá um "flash" rápido e apaga;
    - Ponto de Combustão: acende o fósforo, o fogo pega e não apaga mais;
    - Temperatura de Autoignição: NÃO precisa de fósforo! Basta jogar o vapor dentro de um forno quente que ele pega fogo sozinho pelo calor ambiente.
  - Referências: NFPA (*Fire Protection Handbook*); Corpo de Bombeiros Militar (Manuais de Fundamentos do Combate a Incêndios); OpenStax Chemistry 2e (Capítulo 5).
- **Forma**: Padronizar equações e unidades em KaTeX.
- **Fixação**: 4 questões comentadas de forma exemplar analisando combustão incompleta, capacidade calorífica de resfriamento da água e incêndios classe D.
- **Sugestão de ação**: MANTER.

### Produtos Perigosos e Ficha com Dados de Segurança — `quimica/produtos-perigosos-fds`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. As 9 classes de Produtos Perigosos da Resolução ANTT / ONU (Classe 1: Explosivos, Classe 2: Gases, Classe 3: Líquidos Inflamáveis, Classe 4: Sólidos Inflamáveis e Pirofóricos, Classe 5: Substâncias Oxidantes e Peróxidos Orgânicos, Classe 6: Tóxicos e Infectantes, Classe 7: Material Radioativo, Classe 8: Corrosivos, Classe 9: Substâncias Perigosas Diversas), a sinalização de veículos transportadores (Painel de Segurança laranja retangular contendo o Número de Risco com 2 ou 3 dígitos na parte superior — onde a repetição de dígitos denota intensidade de risco e o prefixo 'X' proíbe terminantemente o uso de água no combate — e o Número ONU de 4 dígitos na parte inferior, acompanhado do Rótulo de Risco em formato de losango), o Diamante de Hommel (NFPA 704 com seus 4 quadrantes graduados de 0 a 4: Azul para Saúde, Vermelho para Inflamabilidade, Amarelo para Reatividade/Instabilidade e Branco para Riscos Especiais como 'W' cortado ou 'OX'), a Ficha com Dados de Segurança (FDS / antiga FISPQ estruturada nas 16 seções padronizadas pelo GHS e ABNT NBR 14725, com ênfase nas Seções 4 primeiros socorros, 5 combate a incêndios e 6 controle de vazamentos) e incompatibilidades químicas de armazenamento (como a mistura acidental fatal de hipoclorito de sódio com ácidos liberando gás cloro tóxico $Cl_2$) estão expostos com absoluta exatidão normativa.
- **Lacunas**: Nenhuma relevante.
- **Didática**: Seção de referência operacional imediata para o primeiro interventor do Corpo de Bombeiros em ocorrências de transporte rodoviário de cargas perigosas.
- **Como eu explicaria**:
  - Ensinaria a "Decodificação Tática do Painel Laranja":
    - Ao chegar com a viatura a uma colisão envolvendo caminhão-tanque, o oficial de operações olha o painel laranja à distância segura com binóculo antes de se aproximar:
      - O número de cima é o **Número de Risco**: dígito 3 significa inflamável; dígito duplicado 33 significa altamente inflamável; se tiver um **X** na frente (ex.: **X338**), significa: *"PERIGO MORTAL: O PRODUTO REAGE VIOLENTAMENTE COM ÁGUA! Proibido jogar água nas chamas ou no vazamento!"*;
      - O número de quatro dígitos embaixo é o **Número ONU**: digitando esse código no Manual de Emergências Químicas (ou no app da ABIQUIM), o bombeiro tem imediatamente a distância mínima de isolamento, o antídoto e o tipo de extintor apropriado.
  - Para o Diamante de Hommel: o mnemônico de cores: Sangue é vermelho (Fogo); Céu é azul (Saúde/Ar que respira); Sol é amarelo (Reatividade/Explosão).
  - Referências: ONU (*Orange Book: Recommendations on the Transport of Dangerous Goods*); ANTT (Resolução nº 5.998/2022); ABNT NBR 14725:2023 (GHS e Ficha com Dados de Segurança - FDS); ABIQUIM (*Manual de Autoproteção - Produtos Perigosos*).
- **Forma**: Padronizar representações e tabelas normativas.
- **Fixação**: 5 questões comentadas dissecando temperatura de autoignição, limite de ponto de fulgor para líquidos inflamáveis ($60^\circ\text{C}$), reação de hipoclorito com ácido e Diamante de Hommel.
- **Sugestão de ação**: MANTER.

### Tratamento de Água e Química Ambiental — `quimica/agua-tratamento`
- Nota: 5 · Prioridade: BAIXA · Importância no edital: BASE (nota 20)
- **Erros de conteúdo**: Nenhum. As propriedades físico-químicas anômalas da água (elevadíssimo calor específico $1\text{ cal/g}^\circ\text{C}$ e calor latente de vaporização $\approx 540\text{ cal/g}$, conferindo à água o título de agente extintor mais eficaz do combate a incêndios para resfriamento de materiais sólidos), as etapas sequenciais completas do tratamento convencional em Estações de Tratamento de Água (ETA):
  1) Coagulação: adição de sulfato de alumínio $Al_2(SO_4)_3$ e cal virgem/hidratada para correção de pH, hidrólise gerando o precipitado gelatinoso de hidróxido de alumínio $Al(OH)_3$ que desestabiliza as cargas elétricas das partículas coloidais de argila;
  2) Floculação: agitação mecânica lenta promovendo choques que aglutinam os microflocos em flocos maiores e mais pesados;
  3) Decantação: sedimentação por gravidade dos flocos no fundo dos decantadores;
  4) Filtração: passagem por leitos granulares de cascalho, areia e carvão antracito retendo partículas residuais;
  5) Desinfecção: cloração com gás cloro ou hipoclorito gerando ácido hipocloroso ($HClO$), o agente biocida bactericida ativo;
  6) Fluoretação (prevenção de cáries dentárias com ácido fluossilícico);
  7) Correção final de pH (para evitar corrosão ou incrustação na rede de distribuição);
  - Caracterização de dureza da água (presença de cátions bivalentes $Ca^{2+}$ e $Mg^{2+}$ que formam precipitados insolúveis com sabões impedindo a espumação e geram incrustações de calcário em caldeiras e tubulações) estão perfeitamente elucidados.
- **Lacunas**: Nenhuma relevante.
- **Didática**: A articulação entre a química dos coloides da água e a sua aplicação prática na engenharia sanitária e nas linhas de mangueira de combate a incêndio é excelente.
- **Como eu explicaria**:
  - Ensinaria o Tratamento de Água pela história da "Captura da Argila": a argila que suja a água é formada por coloides com cargas elétricas superficiais negativas que se repelem mutuamente e nunca sedimentam sozinhas. Ao jogar o sulfato de alumínio e a cal, forma-se o hidróxido de alumínio gelatinoso, cheio de cargas positivas ($Al^{3+}$) que neutralizam a repulsão da argila (Coagulação). Agitando devagar, os flocos grudam uns nos outros formando pedras gelatinosas pesadas (Floculação) que afundam para o fundo do tanque (Decantação). O que sobra de sujeira microscópica é retido pelo filtro de areia e carvão (Filtração), e as bactérias invisíveis são eliminadas pelo cloro oxidante (Desinfecção).
  - No combate a incêndios: por que a água é imbatível no resfriamento? Porque para evaporar 1 litro de água líquida a $100^\circ\text{C}$, ela engole mais de $540\text{ kcal}$ de calor do incêndio! Além disso, ao vaporizar, a água expande seu volume cerca de 1.700 vezes, atuando secundariamente como gás de abafamento que empurra o ar para fora da sala.
  - Referências: OpenStax Chemistry 2e (Capítulo 11); CETESB (*Tratamento e Controle de Qualidade da Água*); Richter, C. A. (*Água: Métodos e Processos de Tratamento*).
- **Forma**: Padronizar equações químicas de hidrólise e cloração em KaTeX.
- **Fixação**: 3 questões comentadas cobrindo coagulação com sulfato de alumínio, pontes de hidrogênio e polaridade da molécula de água.
- **Sugestão de ação**: MANTER.

## Entre seções

A análise transversal integrada das 77 seções de conhecimento que constituem o acervo de Química revela uma matriz pedagógica de excepcional densidade teórica, alinhamento normativo irrepreensível e alta coerência científica. O encadeamento conceitual progride de forma harmoniosa desde os blocos fundamentais da matéria e arquitetura subatômica até os equilíbrios moleculares e as complexas reações orgânicas e aplicações industriais.

Entretanto, a auditoria detalhada de navegação curricular e transição didática identificou oportunidades estratégicas de amarração interdisciplinar que podem elevar substancialmente a retenção e o rendimento do candidato:

1. **Articulação da Ligação Covalente com a Hibridização do Carbono:**
   - As seções `ligacao-covalente-lewis` e `geometria-polaridade` (Tema 4 - Ligações Químicas) introduzem a Teoria de Repulsão dos Pares Eletrônicos (VSEPR) e a polaridade molecular. Ao ingressar no Tema 12 (Química Orgânica), a seção `hibridizacao-carbono` reintroduz a geometria tetraédrica, trigonal plana e linear sob a perspectiva de orbitais híbridos ($sp^3, sp^2, sp$).
   - *Recomendação didática:* Inserir um callout de ponte no fechamento de `geometria-polaridade` sinalizando expressamente: *"A geometria tetraédrica do metano ($CH_4$, $109^\circ 28'$) que você estudou aqui por repulsão de nuvens será explicada quanticamente pela hibridização $sp^3$ do carbono na seção de Química Orgânica"*, costurando a ponte entre a química inorgânica e a orgânica.

2. **Conexão entre Termoquímica, Cinética e Equilíbrio Químico:**
   - O estudante percorre sequencialmente `termoquimica-entalpia` e `lei-de-hess-energia-ligacao` (Tema 8), onde aprende que $\Delta H$ depende apenas dos estados inicial e final, avança para `velocidade-ordem-reacao` e `energia-ativacao-fatores` (cinética), e em seguida entra em `deslocamento-equilibrio` (Tema 9).
   - *Recomendação didática:* Enfatizar explicitamente na seção `deslocamento-equilibrio` a convergência das duas disciplinas anteriores: o equilíbrio é o casamento dinâmico entre a velocidade direta e a velocidade inversa ($v_{\text{dir}} = v_{\text{inv}}$, Cinética), enquanto o sentido do deslocamento com a temperatura é governado pelo sinal do $\Delta H$ endotérmico ou exotérmico (Termoquímica). Essa unificação afasta a impressão fragmentada de que o equilíbrio é um assunto isolado.

3. **Padronização Sistêmica da Tipografia KaTeX em Fórmulas Moleculares:**
   - Identificou-se uma assimetria tipográfica transversal: enquanto várias seções de cálculos estequiométricos e cinética recorrem com maestria à notação matemática LaTeX (`$P V = n R T$`, `$\Delta H < 0$`), as seções de química descritiva e nomenclatura orgânica (`geometria-polaridade`, `numero-de-oxidacao`, `balanceamento-tentativas`, `nomenclatura-hidrocarbonetos`) recorrem intensamente a caracteres subscritos e sobrescritos Unicode (`H₂O`, `CO₂`, `SO₄²⁻`, `CH₃COOH`).
   - *Recomendação editorial:* Executar uma varredura de padronização tipográfica convertendo todos os caracteres Unicode para a sintaxe matemática formal KaTeX (`$H_2O$`, `$\text{SO}_4^{2-}$`, `$\text{CH}_3\text{COOH}$`), garantindo fidelidade de renderização em telas de alta resolução, motores de busca e exportações para PDF impresso.

4. **Equilíbrio da Densidade de Questões nas Seções Extensas:**
   - Seções de grande envergadura teórica (>3.000 palavras), como `distribuicao-eletronica` (4.179 palavras), `estrutura-atomica-isotopos` (3.975 palavras) e `forcas-intermoleculares` (3.544 palavras), contam atualmente com 3 questões em seus arquivos de fixação. Embora as 3 questões existentes sejam de alto nível e com resoluções analíticas minuciosas, a adição de +1 questão por seção garantirá o cumprimento rigoroso da régua regulamentar do acervo (1 questão a cada 800 palavras de texto-base).

## Fontes consultadas

- **OpenStax College — Chemistry 2e (Flowers, P., Theopold, K., Langley, R., Robinson, W. R.):** Referência internacional de acesso aberto para estrutura atômica, estequiometria, equilíbrio químico, cinética, termodinâmica, eletroquímica e introdução à química orgânica.
- **Khan Academy — Química Geral e Química Orgânica:** Referência didática para analogias conceituais, visualizações microscópicas particuladas e resolução algorítmica de balanceamento e cálculos de soluções.
- **IUPAC (International Union of Pure and Applied Chemistry):**
  - *Compendium of Chemical Terminology (Gold Book);*
  - *Nomenclature of Organic Chemistry: IUPAC Recommendations and Preferred Names (Blue Book);*
  - *Redefinition of the SI Base Units (2019) e Periodic Table of the Elements.*
- **Universidade de São Paulo (USP) — e-Aulas e Roteiros de Laboratório:** Práticas de laboratório de Química Geral, técnicas de titulação, vidrarias volumétricas e operações unitárias de separação de misturas.
- **Universidade Estadual de Campinas (Unicamp) & Universidade Federal de Minas Gerais (UFMG):** Materiais didáticos abertos de Cinética Química, Equilíbrio Iônico e Termoquímica.
- **Atkins, P., Jones, L., Laverman, L.:** *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente* (7ª ed.).
- **Brown, T. L., LeMay, H. E., Bursten, B. E., Murphy, C. J., Woodward, P. M.:** *Química: A Ciência Central* (13ª ed.).
- **Skoog, D. A., West, D. M., Holler, F. J., Crouch, S. R.:** *Fundamentos de Química Analítica* (9ª ed.).
- **Solomons, T. W. G., Fryhle, C. B., Snyder, S. A.:** *Química Orgânica* (Vols. 1 e 2, 12ª ed.).
- **Vollhardt, K. P. C., Schore, N. E.:** *Química Orgânica: Estrutura e Função* (6ª ed.).
- **Gentil, V.:** *Corrosão* (6ª ed., LTC).
- **Callister, W. D., Rethwisch, D. G.:** *Ciência e Engenharia de Materiais: Uma Introdução* (9ª ed.).
- **Comissão Nacional de Energia Nuclear (CNEN):** *Norma CNEN NN 3.01 — Diretrizes Básicas de Proteção Radiológica*.
- **Agência Nacional de Transportes Terrestres (ANTT):** *Resolução nº 5.998/2022 — Regulamento para o Transporte Terrestre de Produtos Perigosos*.
- **Associação Brasileira de Normas Técnicas (ABNT):** *ABNT NBR 14725:2023 — Produtos químicos: Informações sobre segurança, saúde e meio ambiente (FDS / GHS)*.
- **National Fire Protection Association (NFPA):** *NFPA Fire Protection Handbook* e *NFPA 704 (Standard System for the Identification of the Hazards of Materials for Emergency Response)*.
- **Corpos de Bombeiros Militares (CBM):** *Manuais Técnicos Profissionais de Fundamentos do Combate a Incêndios e Atendimento a Emergências com Produtos Perigosos*.
