# Auditoria dos PDFs do CFHP BM e do CFHP PM (21/12/2026)

Três auditores independentes leram os dois PDFs montados em 21/12 (BM: 156 págs. no arquivo, 134 lidas; PM: 116 no arquivo, 99,3 lidas), cada um com uma lente:

- **A, exatidão jurídica e factual:** 0 crítico, 2 importantes, 7 menores;
- **B, didática, adequação ao soldado e cobertura do edital:** 2 críticos, 9 importantes, 10 menores;
- **C, layout e exatas:** 0 crítico, 4 importantes, 8 menores. Nenhum erro de conta, e todas as remissões "→ cartão N" conferem.

Os relatórios completos ficaram no rascunho da sessão. Abaixo, o que foi aplicado e o que não foi.

## Aplicado

### Conteúdo (nas pastas de origem; os temas reaproveitados mudam em todos os PDFs que os usam)
- **A1 / B-C2 (História):** "dela vêm a bandeira do estado e a Data Magna (6 de março)" saiu da Convenção de Beberibe (1821) e foi para a Revolução de 1817.
- **A3, A4 (História):** o Quilombo do Catucá fica nas matas entre o Recife e Goiana, no início do século XIX, e seu líder era Malunguinho. Vicente de Paula foi preso por volta de 1850, em Fernando de Noronha.
- **A2 (Constitucional, `defesa-estado-ordem-social` do CFO BM):** nos Estados, a perda do posto é decidida pelo tribunal do art. 125, § 4º; em Pernambuco, o Tribunal de Justiça.
- **A9 (mesmo tema):** cabe habeas corpus para conferir a legalidade da punição disciplinar, não o mérito (STF).
- **A5, A6 (ECA e leis penais):**
  - "rol ampliado pela Lei 15.487/2026";
  - a tabela de crimes do ECA diz que eles são hediondos.
- **B-I9 (ECA):** o cartão 4 foi dividido em dois ("Liberar ou apresentar ao promotor" e "Garantias e internação provisória").
- **A7 (leis penais):** novo "Não confunda". Descumprir medida protetiva dá reclusão de 2 a 5 anos na Maria da Penha e detenção de 3 meses a 2 anos na Lei Henry Borel.
- **A8 (Maria da Penha):** entraram o aumento de pena do art. 24-A, § 4º (Lei 15.383/2026) e a janela de 12 meses do art. 16-A.
- **B-C1 + B-I2 (Constitucional dos Soldados):** tema novo `cbmpe-soldado/direito-constitucional/principios-fundamentais`, com os arts. 1º a 4º. Ele substitui a teoria da Constituição, que está fora do edital, e serve aos dois Soldados.
- **B-I3 (Constitucional dos Soldados):** variante `defesa-estado-seguranca`, sem a ordem social, que também está fora do edital.
- **B-I1 (Matemática do BM):** variante enxuta de `matematica/estatistica-descritiva`, com 3,3 págs. no lugar de 6,65.
- **B-I4 (DH e Legislação Extravagante do PM):**
  - seis variantes sem o conteúdo fora do edital do Soldado PM;
  - tema novo `historia-pe/linha-do-tempo` (2,55 págs.);
  - tema novo `raciocinio-logico/exercicios-resolvidos` (11 questões resolvidas, 2,0 págs.).
- **B-I7 (DH):** a "paz" aparece como 5ª geração em Bonavides e como 3ª em Vasak, no tema de origem do CFOA.
- **B-I5, B-I6 (Atualidades):**
  - entraram a crise hídrica, o quadro "Conflitos e crises" e a linha "Situação em dezembro de 2026";
  - as datas estão escritas por extenso.
- **B-M6 (Atualidades):** a Maria da Penha foi enxugada para não repetir o tema de Constitucional.
- **B-M4 (Língua Portuguesa):** a regra da crase foi acertada no nivelamento ("indefinidos sem artigo").
- **B-M7 (História):**
  - a Transnordestina "em obras, deve ligar";
  - a retomada do ramal de Suape em novembro de 2026 saiu, porque só havia a manchete como fonte;
  - o maracatu na UNESCO em 2/12/2026 foi confirmado.
- **B-M8 (História):** o Sítio de Pai Adão é "um dos terreiros mais antigos (tombado)".
- **B-M9 (Estatística):** "Como aparece no enunciado" (neutralidade).
- **C-M6 (Windows):** a nota de md/mkdir foi para a linha certa do quadro.
- **B-M5 (Informática):** os temas seguem em pares: Word → Writer → Excel → Calc → Apresentações.

### Motor (`build_revisao.py`, `template.html.j2`, `revisao.css`)
- **C-I1, C-I2 / B-M1:** o motor detecta o título de quadro, de cartão largo ou de tabela que fica órfão no pé da página, e o bloco passa a ser indivisível.
- **C-I3:** o lado direito do cabeçalho corrido volta a mostrar o tema (`curto`).
- **C-I4:** a fita listrada não cobre mais os títulos longos da faixa de disciplina.
- **C-M1 / B-M2:** o quadro de apoio vai para o pé do roteiro quando sobraria sozinho numa página.
- **C-M3 / B-M3:** no sumário, o dia fica junto da disciplina e do primeiro tema ("parte X de Y").

## Não aplicado
- **B-I8:** a Informática do BM é maior que o Português. O peso das páginas vem do material de cada assunto. Encurtar exigiria variantes novas de 9 temas, o que fica para outra rodada, se o dono quiser.
- **C-M5:** os subscritos com sublinhado cru nas fórmulas são só cosméticos, e o texto é legível.
- **C-M2, C-M7:** as páginas curtas no meio e no fim do dia vêm do desenho: o dia não quebra no meio de um tema.
- **C-M4, B-M10:** o rodapé segue a primeira disciplina da página. Trocar a regra mudaria os cinco PDFs.
- **QR do Pix:** o auditor C não conseguiu decodificar a imagem. É preciso conferir com um celular antes de distribuir.

## Leitor-teste dos temas novos (nota sem as questões fora do tema)
- `principios-fundamentais`: 94%, 0 dúvida.
- `historia-pe/linha-do-tempo`: 90%, 0 dúvida (2ª rodada).
- **Atualidades mundo, 79%, e Brasil, 46%: aceitos com registro.**
  - O banco tem poucas questões de fatos recentes, e as erradas tratam de fatos fora do texto.
  - Não houve resposta errada a questão respondível, nem dúvida.
  - Fatos consolidados sem segunda fonte: Rota da Seda, TPP, Brexit, Primavera Árabe.
- `raciocinio-logico/exercicios-resolvidos`: **sem leitor-teste**. O tema não tem questões próprias, porque as de Raciocínio Lógico do banco já são usadas pelos outros três temas; ele é feito de exercícios resolvidos passo a passo.
- `principios-fundamentais`, `defesa-estado-seguranca` e a variante de estatística passaram só pela medida e pelo validador depois dos últimos ajustes.

## Efeito nos outros PDFs
As correções em temas de origem do CFO BM (Constitucional, Português, Estatística, Windows), do CFOA BM (DH) e do CFO PM (leis penais) só chegam a esses PDFs quando eles forem remontados. **O CFO PM no R2 está desatualizado.** Remontar e reenviar ao R2 depende do OK do dono.

O CFO BM também não tem um tema de princípios fundamentais (arts. 1º a 4º). Vale avaliar se o tema novo do CFHP entra nele.
