# Rodada 1 · Revisor B (didática e uso real)

PDF avaliado: `material-pdf/revisao/cfoa.pdf` (138 págs., montagem de 16/12/2026 00:41).
Leitura com atenção total: págs. 1–12, 24–32, 80–91, 98–106 e 118–132. Lente "didática e uso real" aplicada ao PDF inteiro.

**Conferências automáticas feitas (só leitura, scripts no scratchpad):**
- Todo título de cartão e de quadro dos 46 `.md` foi procurado no texto do PDF: **faltam 2** (B1). O resto está lá.
- Ramos do mapa × cartões existentes: 0 ramo apontando para cartão inexistente e 0 cartão sem ramo, nos 46 temas.
- Itens de "Não confunda" repetidos entre temas: 4 iguais e 2 com a ordem invertida (B5).
- Selo "Cai muito" contado por tema e por disciplina (B9).
- Lei 6.783/1974, art. 48, e CF, arts. 75, 125 e 144 conferidos no cache.

---

## CRÍTICO

### B1. Os cartões 3 e 4 de Licitações não saíram no PDF (págs. 126–127)
- **Arquivo:** `cbmpe-cfoa/direito-administrativo/licitacoes-contratos.md`, linhas 52–56 ("Disputa, julgamento e habilitação" e "Impugnação e recursos !decorar").
- **O que acontece:** a pág. 126 termina no cartão 2 com cerca de 40% da página em branco, e a 127 começa no cartão 5. O mapa da pág. 124 manda o aluno para os "→ cartões 1–4".
- **O que se perde:** modos de disputa, garantia de proposta de 1%, inexequibilidade em obras (75% e 85%), ordem de desempate, habilitação só do vencedor, formalismo moderado, impugnação e recurso em 3 dias úteis, intenção imediata sob pena de preclusão, efeito suspensivo e linhas de defesa. São alguns dos prazos que mais caem na Lei 14.133/2021.
- **Causa provável:** os dois cartões são estreitos e o motor os monta num par (`<div class="cards">`, `render_theme` em `build_revisao.py`). O par não coube no pé da pág. 126, e o Paged.js o descartou em vez de passá-lo para a 127. O leitor-teste lê o `.md` e por isso não percebeu (licitações aprovado com 97,5%).
- **Correção:**
  1. Montar os cartões 3 e 4 como `!wide`, ou permitir que o par quebre de página.
  2. Pôr no build uma conferência "todo `id` de cartão do HTML aparece no texto do PDF" (o script que usei é uma busca simples dos títulos em caixa alta). Sem ela, o erro pode voltar em qualquer remontagem, inclusive no CFO BM.
- **Certeza:** alta (texto extraído das 138 páginas e imagem da pág. 126 a 60 dpi).

---

## IMPORTANTE

### B2. Conselho de Disciplina: quem julga em última instância muda de uma página para a outra (págs. 67, 69 × 130)
- **Onde:**
  - Legislações PE › Estatuto, quadro da pág. 67 ("Comandante-Geral, em última instância") e "Não confunda" da pág. 69 ("decisão final do Comandante-Geral");
  - Direito Administrativo › Processo administrativo, quadro da pág. 130 ("Após decidir: recurso em 10 dias ao Governador").
- **O problema:** o aluno lê as duas coisas em dias diferentes e não sabe qual vale. A seção do acervo `conselho-disciplina-conselho-justificacao.md` chega a afirmar que "atribuir esse julgamento ao Comandante-Geral é erro". Mas a Lei 6.783/1974, art. 48, § 2º (cache), diz: "Compete ao Comandante-Geral [...] julgar, em última instância, os processos oriundos dos Conselhos de Disciplina".
- **Correção proposta** (pág. 130, linha "Após decidir", coluna Disciplina): "solução do Comandante-Geral, que julga em última instância (Lei 6.783/1974, art. 48, § 2º)". Se o recurso ao Governador do Decreto 3.639/1975 for mantido, o texto precisa explicar a relação entre os dois e não pode afirmar duas "últimas instâncias".
- **Certeza:** a contradição é certa (alta); qual regra prevalece fica em média (a lei está no cache; o decreto não). **Verificar** o Decreto 3.639/1975, art. 15, e corrigir também a seção do acervo.

### B3. "Atua de ofício, quanto à legalidade e ao mérito" parece falar do Judiciário (pág. 6) · REUSO
- **Onde:** Noções e princípios, cartão 7 (`cbmpe-oficial/direito-administrativo/fundamentos-principios.md`, linha 52).
- **Trecho:** "O Judiciário nunca revoga ato de outro Poder: só anula por ilegalidade. Atua de ofício, quanto à legalidade e ao mérito."
- **O problema:** o sujeito gramatical da segunda frase é o Judiciário. O aluno cansado guarda "o Judiciário atua de ofício e no mérito", o oposto da regra.
- **Correção:** "A autotutela atua de ofício, quanto à legalidade e ao mérito. O Judiciário, só quando provocado, anula por ilegalidade e nunca revoga ato de outro Poder."
- **Certeza:** alta (leitura da frase; a regra está nos cartões 2 e 6 de Atos).

### B4. Numeração em dobro nos 47 cartões de Administração e Raciocínio Lógico (págs. 106–117 e 133–138)
- **Arquivos:** os 4 `.md` de `administracao/` e os 3 de `raciocinio-logico/`. Os títulos foram escritos como "### 1. Taylor e Ford…", e o motor numera de novo.
- **Como aparece:** "1 1. TAYLOR E FORD", "8 8. FALÁCIAS INFORMAIS", "2 2. ARRANJO × COMBINAÇÃO". O defeito está em todos os cartões das duas matérias e passa descuido.
- **Correção:** tirar o "N. " do início dos títulos. Acrescentar ao `validate_revisao.py` um ERRO para título de cartão que comece por número seguido de ponto.
- **Certeza:** alta (texto do PDF e grep nos `.md`).

### B5. Repetição entre Administrativo e Constitucional · REUSO na maior parte
O CFOA lê Direito Administrativo e Constitucional em 5 dos 7 dias, então a repetição pesa mais aqui do que no CFO BM. Contagem no PDF:

| Assunto | Onde aparece | Vezes |
|---|---|---|
| Nepotismo (SV 13) | págs. 6, 30, 102, 119 e 131 | 5 |
| Quadro de remédios ou ações de controle | págs. 27, 82 e 91 | 3 quadros |
| Delegação e avocação (CE-NO-RE, Súmula 510) | págs. 7, 80, 84 e 130; os cartões das págs. 80 e 84 são quase iguais | 4 |
| Acumulação do militar estadual (art. 42, § 3º) | págs. 32, 102, 104 e 120 | 4 |
| Concurso, teto, estabilidade, greve e previdência | DC Administração Pública (págs. 30–32) × DA Agentes públicos (págs. 118–121) | 2 temas inteiros |
| Descentralização × desconcentração; sentidos da Administração; regime jurídico | DC, cartão 1 (pág. 30) × DA, págs. 5, 8 e 9 | 2 |
| Itens de "Não confunda" | Descentralização × desconcentração (págs. 12 e 32); Tutela × autotutela (págs. 9 e 132); Reajuste × revisão (págs. 90 e 129); Função de confiança × cargo em comissão (págs. 32 e 124); Conselho de Justificação × Disciplina (págs. 69 e 130) | 5 pares |

**O que muda no CFOA:** o edital do CFOA em Constitucional não pede os arts. 37 a 41. Esses artigos estão no edital de Administrativo (item "Cargo, emprego e função: normas constitucionais…"). Assim, o tema "Administração Pública na Constituição" (2,45 págs.) é quase todo repetição de Agentes públicos.

**Correção de baixo custo, válida para os dois PDFs:** remissão interna no lugar da segunda ocorrência.
- Atos, cartão 4 (pág. 84), vira uma linha: "Delegação e avocação: ver Poderes, cartão 3".
- O quadro "Ações de controle judicial" (pág. 91) vira "ver Direitos e garantias, cartão 10".
- O "Não confunda" repetido sai da segunda ocorrência.

Ganho estimado: 0,5 a 0,8 pág., que vai para B6 e B8. Retirar "Administração Pública na Constituição" só do CFOA exigiria tirar o tema do reaproveitamento (**decisão do dono**, ver B7).

**Certeza:** alta (contagem no texto do PDF; os itens do edital vêm de `content/edital/cfoa/direito-constitucional.json` e `direito-administrativo.json`).

### B6. "Militares dos Estados", o item mais próprio do CFOA, não tem cartão próprio
- **O edital pede:** CFOA, Constitucional 2.1 (art. 42 da CF) e 2.2 (CE-PE, arts. 100 a 105-B).
- **O que o PDF tem:** o assunto aparece só em fragmentos, em quatro temas de três dias diferentes:
  - fim do cartão 8 de Administração Pública (pág. 32);
  - fim do cartão 5 de Defesa do Estado (pág. 102);
  - cartão 2 da CE-PE (pág. 104);
  - fim do cartão 5 de Agentes públicos (pág. 120).
- **Por que importa:** um praça que estuda para oficial pergunta primeiro "onde está a minha carreira na Constituição?" e não acha um lugar só.
- **Correção:** abrir em Defesa do Estado (tema novo do CFOA, sem REUSO) um cartão "Militares dos Estados (CF, art. 42, e CE-PE, arts. 100 a 105-B)". Ele reuniria:
  - patentes;
  - cargo civil permanente × temporário;
  - acumulação com prevalência militar;
  - sindicato, greve e filiação partidária;
  - habeas corpus disciplinar;
  - perda do posto;
  - Justiça Militar estadual.

  Nos outros temas ficaria a remissão.
- **Espaço:** cerca de 0,3 pág., tirada de B5 ou do enxugamento da parte do Judiciário que vai além do edital (B10). Sem isso, precisaria de OK do dono.
- **Certeza:** alta (edital estruturado e texto do PDF).

### B7. As páginas não seguem o peso na prova, porque o reaproveitamento prende os temas do CFO BM
- **Os números** (`_orcamento.json` × `EXAM_CONFIGS`):

| Matéria | Páginas | Parcela do caderno | Questões na prova |
|---|---|---|---|
| Direito Administrativo | 29,5 | 26% | 15 |
| Língua Portuguesa | 18 | 16% | 20 |
| Legislações PE | 13 | 11,6% | 15 |

- **A causa:** os 7 temas reaproveitados de Administrativo somam 21,8 págs., e os 3 de Constitucional somam 10,2. Os orçamentos vêm do CFO BM e não da incidência do CFOA:
  - CE-PE: 2,35 págs. com incidência 0,36, e cerca de 70% do texto (Assembleia, veto, TCE, Governador, municípios, Noronha, orçamento, datas) fora dos arts. 100 a 105-B que o edital do CFOA pede;
  - Agentes públicos: 4,95 págs. com incidência 0,89, com o detalhe federal da Lei 8.112 (quadro de licenças, vantagens, competência para punir);
  - Organização administrativa: 3,55 págs. com incidência 0,92, com o quadro da Lei 13.303 (36 meses, 10 anos, comitê de auditoria) e o terceiro setor, que o edital do CFOA não cita;
  - na outra ponta, Intervenção ocupa 0,5 pág. com incidência 1,76 (B8).
- **Contradição com o caderno:** o "Como usar" promete que "cada matéria tem páginas na proporção do que ela vale na prova".
- **Proposta (decisão do dono):** permitir no reaproveitamento um recorte por concurso, isto é, uma lista de cartões a omitir no CFOA (o motor já lê o tema pelo id). Isso libera de 3 a 5 págs. para Língua Portuguesa e Legislações PE sem reescrever o CFO BM. Alternativa: aceitar e ajustar a frase do "Como usar" ("…na proporção do que ela vale e do que há para lembrar; Direito Administrativo tem mais, porque reúne…").
- **Certeza:** alta nos números; a decisão é de produto.

### B8. "Intervenção do Estado na propriedade" não trata de intervenção na propriedade (pág. 132) · REUSO
- **O que o tema traz:**
  - cartão 1: repete jurisdição una, tutela, presunção e mérito, que já estão nas págs. 8, 9 e 84;
  - cartão 3: dá metade do espaço ao registro de preços e à carona, que estão na pág. 127, no mesmo dia;
  - a desapropriação fica com 3 linhas;
  - o "Não confunda" repete o da pág. 9.
- **O que falta:** a seção do acervo (`sistemas-administrativos-intervencao-estatal-desapropriacao-compras.md`) tem modalidades constitucionais, fases e caducidade, desapropriação por zona, tredestinação e retrocessão, controle de abastecimento e tabelamento. O edital do CFOA pede todos esses assuntos de forma expressa (DA, itens de intervenção e desapropriação). A incidência do tema no CFOA é de 1,76, a 4ª maior da matéria.
- **Correção, no mesmo espaço:**
  - o cartão 1 vira "Desapropriação: modalidades e procedimento" (comum com indenização prévia e em dinheiro; sancionatórias em títulos; confisco no art. 243; caducidade de 5 e 2 anos);
  - o cartão 3 vira "Zona, indireta, tredestinação e retrocessão";
  - o registro de preços sai, porque já está em Licitações, cartão 6;
  - renomear para "Intervenção na economia e desapropriação".
- **Alcance:** vale também para o CFO BM, que tem o mesmo tema.
- **Certeza:** alta (texto do PDF e da seção).

### B9. Selo "Cai muito" acima de um terço nos temas novos
- **A contagem:** nos 30 temas novos, 90 de 209 cartões (43%) têm o selo; nos reaproveitados, 34%. Por disciplina:

| Disciplina | Cartões com selo |
|---|---|
| Direitos Humanos | 53% |
| Legislações PE | 51% |
| Administração | 50% |
| Raciocínio Lógico | 47% |

- **Temas com o selo em quase tudo:** Controle e responsabilidade, 3 de 3; Improbidade, 2 de 3.
- **Por que importa:** no CFO BM se decidiu no máximo um terço por tema, recalculado pelo leitor-teste (avaliação de 14/12). Com metade dos cartões marcados, o selo deixa de orientar a releitura da 2ª semana, que o "Como usar" manda fazer pelo mapa e pelo "Não confunda".
- **Correção:** rodar nos temas do CFOA o mesmo script de recálculo usado no CFO BM.
- **Certeza:** alta (contagem dos `!cai` nos `.md`).

### B10. O tema do Judiciário anuncia "funções essenciais à Justiça" e não tem nenhum cartão sobre elas (págs. 98–100)
- **Onde:** os 4 cartões são sobre Justiça Militar e Eleitoral, estrutura, CNJ e STF/STJ, e Justiça Federal, do Trabalho e precatórios. Ministério Público, Advocacia Pública e Defensoria só aparecem na CE-PE (pág. 105).
- **O que o edital pede:** só "Tribunais e Juízes Militares; Tribunais e Juízes dos Estados". O cartão 1 cobre bem esse item. O quadro STF/STJ, o CNJ, a Justiça do Trabalho e os precatórios (cerca de 1,2 pág.) vêm da incidência e dos +0,3 pág. dados pelo dono.
- **Correção mínima:** renomear o tema para "Poder Judiciário e Justiça Militar". A divergência entre edital e incidência é **decisão do dono**, como foi no CFO BM.
- **Certeza:** alta.

---

## MENOR

| # | Pág. | Arquivo | Trecho | Proposta | Certeza |
|---|---|---|---|---|---|
| B11 | 2, 85 | template do "Como usar"; `atos-administrativos.md` (REUSO) | "o que a banca cobra"; "REGRA QUE A BANCA COBRA" | O CFOA não tem banca definida, e o aluno estranha. Usar "o que mais cai nas provas", "detalhe que as provas costumam trocar" e "REGRA QUE MAIS CAI". (Em "o juiz não refaz notas da banca", pág. 31, e "não substitui a banca", pág. 119, a palavra é a banca do concurso público e está certa.) | alta; decisão do dono, já levantada no CFO BM |
| B12 | 3 | `revisao_roteiro.py` | "misturam matérias de naturezas diferentes (jurídicas, exatas, gestão e linguagens)" | É falso nos dias 3, 4 e 5 (duas jurídicas) e o CFOA não tem exatas. Usar "Cada dia junta duas matérias, de preferência de naturezas diferentes; o Direito, que é a maior parte do edital, aparece em quase todos." A metade inferior da página está vazia: caberia uma grade "semana × dia" para o aluno marcar o que leu, que é barata e ajuda na releitura semanal. | alta |
| B13 | 5 | `fundamentos-principios.md`, l. 40 (REUSO) | "Sofre restrições excepcionais previstas na Constituição" | O sujeito parece ser a juridicidade. Usar "A legalidade sofre restrições excepcionais…". | alta |
| B14 | 8 | `fundamentos-principios.md`, l. 67 (REUSO) | "…sem inovar; decreto autônomo (…), súmula vinculante e decisão do STF…" | A lista ficou sem verbo. Usar "Também são fontes primárias o decreto autônomo (…), a súmula vinculante e a decisão do STF em controle concentrado (efeito para todos)." | alta |
| B15 | 42–79 e outras (19 cabeçalhos) | motor | "DECLARAÇÃO UNIVERSAL, CEDAW E CONVENÇÃO SOBRE OS DIREITOS DAS PESSO…" | O cabeçalho corrido trunca os títulos longos dos temas novos (DH, DPPM). Usar o título curto do mapa, como já se decidiu no CFO BM. | alta |
| B16 | 103, 124 | motor | — | Na pág. 103, o mapa da CE-PE fica no meio da página, cerca de 40% fica em branco e os cartões vão para a 104. Na pág. 124, o mapa de Licitações fica no pé e os cartões vão para a 125. Aplicar a regra mapa + primeiro cartão juntos. | alta (imagens a 60 dpi) |
| B17 | 129 | `processo-administrativo.md` | "Processo administrativo e Lei 9.784/1999" | 5 dos 6 cartões tratam dos Conselhos e da Lei PE 11.781. Usar "Processo administrativo: conselhos militares e Leis 11.781/2000 e 9.784/1999". O aluno que procura a Lei 11.781 e a improbidade em "Legislações PE" (onde o edital do CFOA as põe) não as acha pelo sumário: o título deixaria isso claro. | alta |
| B18 | 1 | template da capa | "MAPAS E RESUMOS DO EDITAL" | A capa é igual à do CFO BM; só "9 disciplinas · 46 temas" distingue os dois. Listar as 9 disciplinas na capa diferencia os PDFs sem citar concurso. | média; decisão do dono |
| B19 | 131 | `improbidade.md` | mapa "ESPÉCIES → CARTÃO 1" | As espécies estão no quadro que vem depois do cartão 1. Usar "→ quadro" ou numerar como cartão. | alta |

---

## Didática e uso real: visão do produto

**Funciona bem**
- Os mapas: em todos os 46 temas, cada ramo aponta para um cartão que existe e todo cartão tem ramo.
- O "Não confunda" dos temas novos pega confusões reais, como:
  - oficial × praça desertor;
  - recusa × proibição de depor;
  - válido × verdadeiro;
  - negação do "todo";
  - integrar × ser ligada à SDS.
- O roteiro dá a página de início de cada parte, e o "Como usar" já avisa que a 1ª semana é mais lenta.
- Os dias têm entre 16 e 18 páginas lidas, e o tempo de 52 a 58 min é realista para quem já conhece o assunto.

**Pesa contra**
- **Direito Administrativo domina o caderno.** Aparece nos dias 1, 5 e 7, e o dia 7 abre com 15 páginas seguidas de Administrativo (págs. 118–132). Para quem lê depois do serviço, é a parte mais cansativa, e a mais repetida (B5, B7).
- **Repetição.** Para um aluno que relê toda semana, ver a mesma regra 4 ou 5 vezes não é revisão espaçada: é tempo que falta para Língua Portuguesa (20 questões) e Legislações PE (15).
- **A carreira militar estadual está espalhada** (B6), justamente no público que mais se interessa por ela.

---

## Notas (0 a 10)

| Critério | Nota | Justificativa |
|---|---|---|
| Conteúdo | 8,0 | Prazos, quóruns e números conferidos na minha parte estão certos. Pesam contra o B1 (conteúdo que some), a contradição do B2 e a frase do B3. |
| Didática | 6,5 | Mapas e "Não confunda" bons. Repetição alta, peso de páginas desalinhado da prova, selo inflado nos temas novos e militares estaduais sem lugar próprio. |
| Layout | 6,0 | Perda de cartões no motor, numeração em dobro em duas matérias, 19 cabeçalhos truncados e 2 páginas com mapa separado dos cartões. |

## As 3 melhorias que eu faria primeiro

1. **B1, e a conferência no build:** restaurar os cartões 3 e 4 de Licitações. Pôr a checagem "todo cartão do HTML está no PDF" para isso não voltar, aqui nem no CFO BM.
2. **B5 + B6 + B8 como um pacote:**
   - trocar as repetições por remissões internas (Atos 4, Controle › ações, Intervenção 1 e 3, "Não confunda" duplicados);
   - usar o espaço num cartão "Militares dos Estados" e na desapropriação, que o edital do CFOA pede e o PDF quase não tem.

   O orçamento não muda e o CFO BM também ganha.
3. **Ajustes rápidos de acabamento:** recalcular o selo "Cai muito" (B9) para um terço, tirar a numeração dupla (B4), corrigir a frase "atua de ofício" (B3) e resolver qual instância vale no Conselho de Disciplina (B2).

Nenhum arquivo do projeto foi alterado além deste relatório.
