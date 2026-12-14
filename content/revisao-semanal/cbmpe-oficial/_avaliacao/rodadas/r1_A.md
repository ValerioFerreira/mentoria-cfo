# Revisor A: rodada 1

**Parte lida inteira:** págs. 1 a 92 (capa, Como usar, roteiro, sumário; Dir. Administrativo p1; Estatística p1; Biologia p1; Química p1; Dir. Constitucional p1 e p2; Matemática p1; Legislações PE p1; Física p1; início de Inglês).
**Lente transversal:** exatidão jurídica no PDF inteiro.

**Como conferi:**
- `check_citations.py` nos 24 `.md` de `direito-*` e `legislacoes-pe`: 0 artigo inexistente. Só há o aviso "CPM art. 21 revogado", e o texto já o trata como revogado.
- Na minha parte, conferi contra o cache (`leis.py`) **todos** os prazos, quóruns e idades dos temas jurídicos. Fontes: CF arts. 7, 15, 37, 100 e 101; Lei PE 11.817 arts. 10, 11, 28 a 30, 40, 42, 46, 47, 49, 51 a 58, 61, 63, 67, 68, 75 e 128; Decreto 50.014 arts. 1 a 3, 6, 7, 9 e 10.
- Fora da minha parte, conferi por amostragem: CPM arts. 84, 89 e 125 (págs. 190–192); Estatuto PE arts. 62, 83, 84 e 90 (págs. 268–269); e os números de 8.112, 9.784 e 14.133 nas págs. 166–176 e 240–252.

**Resultado da lente:** nenhum número de prazo, quórum ou idade diverge da lei. Isso inclui as alterações recentes, que conferem com o cache:
- EC 136/2025: precatório apresentado até 1º de fevereiro;
- EC 138/2025: professor com cargo de qualquer natureza;
- EC 141/2026: jornada de 40 h;
- EC 142/2026: art. 15, III-A;
- LC PE 460/2021: reserva aos 67 anos (oficial) e 63 (praça).

Os achados abaixo são de omissão, imprecisão ou layout. Na minha parte, fiz também as contas de todos os exemplos numéricos de Estatística, Matemática, Química e Física, e todas fecham.

---

## IMPORTANTE

**A1. Omissão: o repouso semanal de 2 dias (EC 141/2026) não aparece.** Pág. 53, cartão 12 (Direitos dos trabalhadores), linha "Jornada".
- Trecho: "8 horas por dia e 40 por semana (XIII, Emenda Constitucional 141/2026; transição…"
- Problema: a EC 141/2026 mudou também o inciso XV, que passa a prever repouso semanal remunerado de 2 dias, um deles de preferência no domingo, a partir de 16/12/2026. Ela incluiu ainda o § 2º do art. 7º, que admite compensação para 2 dias na média do mês. O cache da CF traz no XV a anotação "Vide EC 141/2026 (Vigência)" e o novo § 2º. O próprio acervo do projeto já registra a mudança (`content/acervo/direito-constitucional/direitos-trabalhadores-trinta-quatro-incisos-art.md`, l. 112). "Repouso semanal" não aparece em nenhuma página do PDF. É novidade às vésperas da prova, e por isso tem boa chance de cair.
- Correção: na linha "Jornada", acrescentar "repouso semanal remunerado de 2 dias, um preferencialmente aos domingos (XV, EC 141/2026, desde 16/12/2026)".
- Ajuste secundário: no mapa da pág. 49, "8 horas por dia e 40 por semana" passaria a ser "8 h/dia e 40 h/semana (42 h na transição até 15/12/2027)". Na data da prova (28/02/2027) ainda valem 42 h.
- Certeza: alta para a omissão. Média para a redação exata da EC (não li o texto da emenda, só o cache e o acervo).

**A2. O título do tema promete o "Código de Ética", mas o tema não trata dele.** Págs. 4 (sumário), 62 (título) e cabeçalhos corridos das págs. 62–69.
- Trecho: "Código Disciplinar e Código de Ética dos militares de Pernambuco".
- Problema: o mapa (título interno "Código Disciplinar dos militares de Pernambuco") e os 21 cartões tratam só da Lei 11.817/2000 e do Decreto 50.014/2020. O Código de Ética (Decreto PE 22.114/2000, que existe no cache como `ped22114`) não aparece. Também não está em `content/edital/legislacoes-pe.json`. O aluno vai procurar um conteúdo que não está lá.
- Correção:
  - se o edital não cobra o Código de Ética, renomear para "Código Disciplinar dos militares de Pernambuco e Decreto 50.014/2020";
  - se cobra, falta o conteúdo, e isso seria uma omissão grave.
- Certeza: alta quanto ao descompasso. Verificar no edital se o Decreto 22.114 é cobrado.

**A3. Cartões densos demais em Direito Administrativo.** Págs. 8–9 (cartões 8, 9 e 12 de Princípios) e pág. 11 (cartão 3, Órgãos).
- Trecho: "9 ESPECIALIDADE E SEGURANÇA JURÍDICA… Também são princípios: hierarquia (delegar…"
- Problema: o cartão 9 junta 8 assuntos: especialidade, segurança jurídica, boa-fé, verba alimentar, intranscendência, Súmula 615, RE 581.488 / ADPF 975 e outros quatro princípios. O cartão 12 também passa de 200 palavras e mistura fontes, praxe e sistemas. Isso contraria a regra de "um conceito completo por cartão" e é ruim para a releitura semanal.
- Correção: dividir o cartão 9 em "Especialidade e segurança jurídica" e "Intranscendência e outros princípios"; tirar os julgados de rodapé (RE 581.488, ADPF 975) ou mandá-los para o "Não confunda".
- Certeza: média (é juízo didático).

## MENOR

**A4. Idade de ministro do STF dita de forma imprecisa e diferente do resto do texto.** Pág. 88, cartão 8 (Composição dos tribunais).
- Trecho: "11 ministros, brasileiros natos, de 35 a 70 anos".
- Problema: o art. 101 (EC 122/2022, conferido no cache) diz "mais de 35 e menos de 70 anos". A mesma tabela usa "de mais de 35 a menos de 70" para o TST, e a pág. 84 usa "mais de 35 e menos de 70" para o TCU. "De 35 a 70" sugere limites fechados, e a AOCP costuma trocar exatamente esse detalhe.
- Correção: "mais de 35 e menos de 70 anos".
- Certeza: alta.

**A5. A tabela dos arts. 23 e 24 perde o cabeçalho na quebra de página.** Pág. 47 (continuação da tabela da pág. 46).
- Trecho: "saúde, assistência pública e proteção da pessoa com deficiência | previdência social…"
- Problema: a tabela de duas colunas (art. 23 executa × art. 24 legisla) continua na pág. 47 sem repetir o cabeçalho, e o aluno perde a referência de qual coluna é qual. O mesmo ocorre na tabela de medidas administrativas, que vai da pág. 64 para a 65, e nos incisos do art. 37, das págs. 80 para a 81.
- Correção: repetir o `thead` na quebra (no CSS do motor) ou evitar a quebra.
- Certeza: alta.

**A6. A faixa listrada cobre o texto na abertura de Língua Inglesa.** Pág. 90, cabeçalho da disciplina.
- Trecho: "…a outra opção é Língua Espanhola."
- Problema: a fita vermelha e branca do canto se sobrepõe à palavra final "Espanhola." (conferido em zoom a 150 dpi). É provável que o mesmo aconteça na abertura de Espanhol, se o subtítulo tiver o mesmo tamanho.
- Correção: limitar a largura do subtítulo, deixando a área da fita livre, ou quebrar a linha.
- Certeza: alta.

**A7. Cabeçalho corrido com a disciplina errada na página em que começa uma disciplina nova.**
- Problema: o cabeçalho e o rodapé da página mostram a disciplina anterior, embora o bloco "DIA X · PARTE…" da nova disciplina esteja na própria página:
  - pág. 14: Estatística começa, e o cabeçalho diz "Direito Administrativo · Organização administrativa";
  - pág. 23: Biologia, sob "Estatística";
  - pág. 32: Química, sob "Biologia";
  - pág. 69: Física, sob "Legislações PE";
  - pág. 90: Inglês, sob "Direito Constitucional".
- Pelo mesmo motivo, os temas que começam no meio da página levam no cabeçalho o tema anterior: págs. 25, 34, 36, 45, 56, 61 e 74.
- Correção: o cabeçalho deveria refletir o último tema iniciado na página, ou o tema que ocupa a maior parte dela.
- Certeza: alta.

**A8. Frase truncada sobre o enchimento capilar.** Pág. 31, cartão 2 (Derme, hipoderme e anexos).
- Trecho: "Unhas: lâminas de queratina dura sobre a ponta do dedo; apertar a ponta do dedo e soltar; a cor deve voltar…"
- Problema: as duas ideias estão coladas por ponto e vírgula, sem verbo de ligação, e a leitura fica truncada.
- Correção: "Unhas: lâminas de queratina dura sobre a ponta do dedo. Teste de enchimento capilar: aperte a ponta do dedo e solte; a cor deve voltar em menos de 2 segundos…"
- Certeza: alta.

**A9. Numeração mista na lista do cartão 5 de Histologia.** Pág. 27, cartão 5 (Do zigoto ao embrião).
- Trecho: "1. Clivagem: … 2) Mórula: … 3) Blastocisto"
- Problema: a lista começa com "1." e segue com "2)". É provável que o renderizador tenha transformado o "1." em lista Markdown.
- Correção: usar "1)" no início.
- Certeza: alta.

**A10. O mapa da cláusula de barreira dá a regra final sem a transição.** Pág. 49, mapa "Políticos e partidos".
- Trecho: "barreira: 3% ou 15 deputados"
- Problema: o cartão 17 (pág. 54) explica a transição corretamente. Mas o mapa, que da 2ª semana em diante é o que se relê primeiro, apresenta como atual uma regra que só vale a partir de 2030. A eleição de 2026 aplicou 2,5% ou 13 deputados.
- Correção: "barreira: 2,5% ou 13 (2026) → 3% ou 15 (2030)".
- Certeza: alta.

**A11. Falta uma remissão sobre habeas corpus e punição disciplinar militar.** Pág. 52, cartão 10 (Remédios), linha "Habeas corpus".
- Trecho: "não cabe contra multa ou punição sem risco de prisão"
- Problema: para um concurso de bombeiro militar, a vedação do art. 142, § 2º (não cabe habeas corpus contra punição disciplinar militar, salvo quanto à legalidade) é das mais cobradas. Ela aparece só na pág. 139 (Defesa do Estado), e não na tabela dos remédios.
- Correção: acrescentar "nem quanto ao mérito de punição disciplinar militar (art. 142, § 2º; cabe quanto à legalidade)".
- Certeza: média, pois o conteúdo existe em outro tema e a mudança é só de lugar.

---

## Sem achado (para a 2ª rodada)

- **Legislações PE parte 1 (págs. 62–69):** confere com a Lei 11.817 e o Decreto 50.014 em todos os números:
  - prazos de 2, 4, 5 e 15 dias úteis;
  - 72 h de prisão sem publicação em boletim e 30 dias de teto para detenção e prisão;
  - tabela do comportamento (6, 4, 2, 2 e 1 anos);
  - cancelamento em 6 anos (prisão) e 4 anos (detenção);
  - dispensa total de 8 dias por vez e 16 por ano;
  - CPRAD (incisos VII a IX) e CERAD (incisos II a IV);
  - medidas alternativa e cumulativa do art. 6º do decreto.
- **Direito Constitucional partes 1 e 2:** todos os quóruns e prazos conferem, entre eles 308/49, 342, 45 dias, 60+60 dias, 15 dias úteis, 48 h e 30 dias, 120 dias, os percentuais do art. 29-A e as idades 35/30/21/18.
- **Estatística, Matemática, Química e Física:** refiz todas as contas dos exemplos, e todas estão corretas.

---

## Impressão geral (até 10 linhas)

**Conteúdo: 9/10.**
- Na parte que li, a exatidão é muito alta: não achei erro de fato, número ou fórmula.
- As leis citadas conferem com o cache, inclusive as emendas de 2025–2026.
- Perde um ponto pela omissão do repouso semanal (EC 141/2026) e pelo título que promete o Código de Ética.

**Didática: 7,5/10.**
- Mapas com ramos e números de cartão, "Não confunda" bem escolhidos e exemplos resolvidos em todas as exatas.
- Mas vários cartões jurídicos passam de 200 palavras e juntam assuntos demais, o que pesa na releitura semanal.
- Os mapas às vezes simplificam a ponto de enganar (cláusula de barreira, jornada).

**Layout: 8/10.**
- Visual limpo e hierarquia clara (selos, quadros, cores).
- Perde pela tabela sem cabeçalho na quebra, pelo cabeçalho corrido da disciplina errada nas transições, pela faixa sobre o subtítulo na pág. 90 e por espaços vazios desiguais entre cartões de duas colunas (ex.: pág. 6).
