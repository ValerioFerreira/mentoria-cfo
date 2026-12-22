# Rodada 1 · Revisor A · exatidão jurídica

Objeto: `material-pdf/revisao/cfoa.pdf` (138 páginas). Leitura integral das págs. 42–79 e 92–97. Amostragem em Direito Administrativo (págs. 80–91 e 118–132) e em Direito Constitucional (págs. 98–105).

## Como conferi

- **`check_citations.py --lista`** nos 21 `.md` jurídicos novos (Penal Militar, Processo Penal Militar, Direitos Humanos, Legislações PE, Administrativo, Constitucional): **0 artigo inexistente**.
- **Cache `leis.py`**: conferi um a um os números citados nas minhas páginas.
- **Lei 14.688/2023 (CPM)**, todos certos:
  - sursis de 3 a 5 anos (reclusão) e de 2 a 4 anos (detenção);
  - concurso formal (art. 79-A) e crime continuado (art. 80);
  - art. 9º sem o assemelhado e § 3º vetado;
  - art. 177, § 1º-A;
  - art. 290, §§ 4º e 5º;
  - art. 308 (2 a 12 anos);
  - art. 326, §§ 1º e 2º;
  - art. 204;
  - hediondos (Lei 8.072, art. 1º, VI).
- **Na internet (só leitura)**:
  - o art. 31-A (arrependimento posterior) foi mesmo **vetado** e o veto foi mantido (Agência Senado e MPM). O PDF está certo.
  - Lei 5.836/1972, art. 2º (ver A5).
- **Sem erro nas penas e prazos conferidos**:
  - CPM, arts. 1º a 54, 73 a 89, 99, 134, 149 a 204, 248 a 351 e 136 a 147;
  - CPPM, arts. 1º a 28, 156 a 169, 220 a 274, 302 a 383 e 451 a 457;
  - Lei 13.869/2019;
  - Lei 7.716/1989;
  - CP, arts. 337-E a 337-P;
  - Lei 11.817/2000, arts. 11, 28 a 30, 40 a 67 (inclusive a tabela de comportamento e as comissões CPRAD e CERAD);
  - Decreto 22.114/2000;
  - Decreto 50.014/2020, inteiro;
  - Lei 6.783/1974: arts. 5º, 16, 49 a 51, 62, 65, 66, 74-E, 74-H, 81 a 84, 117 e 122 a 126;
  - LC 470/2021: arts. 7º, 12, 13, 18, 43 a 49, 54, 60, 61, 63, 64 e 71;
  - LAI: arts. 11, 15, 24, 31 e 33;
  - Lei 13.314/2007;
  - Decreto 7.037/2009, arts. 2º, 3º e 5º.
- **Mudanças recentes, todas certas**:
  - Lei 14.133/2021: prazos do art. 55, 25% e 50%, PNCP, garantias, sanções;
  - Lei 8.429/1992: sanções do art. 12, afastamento de 90 dias, ANPC;
  - EC 136/2025: precatório até 1º de fevereiro;
  - EC 139/2026: art. 75;
  - EC 142/2026: art. 144.
- **Leis estaduais fora do cache**: Portaria SDS 395/2015, Provimento 21/2021, Lei 11.781/2000 e Decreto 3.639/1975 ficam como "verificar". Não repito as dúvidas do HISTORICO §22.

## Achados

### CRÍTICO

**A1 · CRÍTICO · pág. 102 · `direito-constitucional/defesa-estado-ordem-social~6869c5.md`, l. 52.** Vale também para o CFO BM: `cbmpe-oficial/direito-constitucional/defesa-estado-ordem-social.md`, l. 57.
- **Trecho:** "um de professor com um técnico ou científico".
- **Problema:** redação anterior à EC 138/2025. O art. 37, XVI, *b*, da CF hoje diz "um cargo de professor com outro **de qualquer natureza**".
- **Por que faz errar:** o aluno erra a assertiva "militar estadual pode acumular professor com cargo de qualquer natureza". O próprio PDF já traz a regra nova na pág. 120 (Agentes, REUSO), então os dois trechos se contradizem.
- **Correção (CFOA):** "(dois de professor, um de professor com outro de qualquer natureza, pela Emenda Constitucional 138/2025, e dois de saúde)".
- **Correção (CFO BM):** "(professor, professor com outro de qualquer natureza, saúde)".
- **Certeza:** alta. Fonte: `leis.py art cf 37` (inciso XVI, *b*, EC 138/2025).

### IMPORTANTE

**A2 · IMPORTANTE · págs. 50–51 · `direito-penal-militar/crimes-militares~a3c438.md`, cartão 9 (l. 134–141).** Omissão.
- **O que falta:** o **peculato mediante erro de outrem** (CPM, art. 304) e o **desvio** (CPM, art. 307).
- **Por que importa:** os dois estão nominalmente no edital do CFOA ("peculato mediante aproveitamento do erro de outrem"; "concussão, excesso de exação e desvio", em `content/edital/cfoa/direito-penal-militar.json`). Também estão na seção `crimes-funcionais-contra-administracao-militar`, que já faz parte do tema. O PDF não os menciona.
- **Linhas prontas para a tabela:**
  - "**Peculato mediante erro de outrem** (art. 304): apropriar-se do que recebeu, no cargo, por erro de outrem | reclusão 2 a 7"
  - "**Desvio** (art. 307): desviar o que recebeu indevidamente para recolher aos cofres públicos | reclusão 2 a 12"
- **De onde sai o espaço:** retirar a linha "Abandono de cargo (art. 330) / patrocínio indébito (art. 334)" (l. 141), que está fora do edital.
- **Certeza:** alta. Fonte: `leis.py art cpm 304` e `art cpm 307`.

**A3 · IMPORTANTE · pág. 67 · `legislacoes-pe/estatuto-carreira.md`, l. 84.**
- **Trecho:** "O Tribunal de Justiça de Pernambuco processa e julga os crimes militares (Lei 6.783/1974, art. 44)".
- **Problema:** o texto de 1974 está correto como citação, mas, sem ressalva, contradiz as págs. 47, 70 e 98. Pela CF (art. 125, §§ 3º a 5º), quem julga no 1º grau é o juiz de direito ou o Conselho de Justiça. O TJPE é a 2ª instância.
- **Correção:** "O art. 44 atribui ao Tribunal de Justiça os crimes militares; pela Constituição (art. 125, §§ 3º a 5º), julgam no 1º grau o juiz de direito e os Conselhos de Justiça, e o Tribunal de Justiça é o 2º grau (e decide a perda do posto)."
- **Certeza:** alta. Fonte: `leis.py art pe6783 44` e CF, art. 125.

**A4 · IMPORTANTE · pág. 69 · `legislacoes-pe/estatuto-carreira.md`, l. 124.**
- **Trecho:** "Habilitado beneficiário da 1ª ordem, ficam excluídas a 2ª e a 3ª".
- **Problema:** o art. 74-N, § 1º, exclui a 2ª e a 3ª ordens só quando a pensão é concedida aos beneficiários das alíneas *a* (cônjuge ou companheiro) e *c* (menor sob guarda ou tutela). O filho ou enteado (alínea *b*) não está nessa regra. É provavelmente uma falha da lei, mas questão literal cobra exatamente isso.
- **Correção:** "Concedida a pensão ao cônjuge ou companheiro ou ao menor sob guarda ou tutela (alíneas *a* e *c* da 1ª ordem), ficam excluídas a 2ª e a 3ª (art. 74-N, § 1º)."
- **Certeza:** alta quanto à letra da lei. Fonte: `leis.py art pe6783 74-N`.

**A5 · IMPORTANTE · pág. 129 · `direito-administrativo/processo-administrativo.md`, l. 21.**
- **Trecho:** "condenação transitada em julgado por crime doloso com pena máxima de até 2 anos".
- **Problema:** a Lei 5.836/1972, art. 2º, fala em condenado "a pena restritiva de liberdade individual **até 2 anos**". Conta a pena **aplicada**, não a pena máxima cominada. Acima de 2 anos, o caminho é o julgamento pelo tribunal (CF, art. 142, § 3º, VI e VII). Do jeito que está, o aluno lê como pena abstrata.
- **Correção:** "condenação transitada em julgado, por crime doloso, a pena de até 2 anos de prisão (acima disso, o oficial vai direto ao tribunal)".
- **Certeza:** alta. A lei está fora do cache; o texto foi conferido em fontes da web (inteiro teor do STM).

**A6 · IMPORTANTE · pág. 67 × pág. 130 · `estatuto-carreira.md`, l. 89 × `processo-administrativo.md`, l. 36.** Contradição sobre quem decide por último no Conselho de Disciplina.
- **Pág. 67:** "Comandante-Geral, em última instância", conforme a Lei 6.783/1974, art. 48, § 2º (conferido).
- **Pág. 130:** "recurso em 10 dias ao Governador", que vem do Decreto 3.639/1975, fora do cache.
- **Proposta:** verificar o decreto e escrever a mesma regra nos dois temas. Se o recurso ao Governador existir, acrescentar na pág. 67: "(o Decreto 3.639/1975 prevê recurso ao Governador)".
- **Certeza:** média. **Verificar.**

**A7 · IMPORTANTE · pág. 58 · `direitos-humanos/direitos-humanos-brasil.md`, l. 27.**
- **Trecho:** "Sexagenários (1885, libertou os maiores de 65)".
- **Problema:** a Lei 3.270/1885 libertava os escravizados com **60 anos** (daí o nome). Eles ficavam obrigados a mais 3 anos de serviço, até no máximo os 65.
- **Correção:** "Sexagenários (1885, libertou os de 60 anos ou mais, obrigados a servir mais 3 anos, até os 65)".
- **Certeza:** alta (fato histórico; fora do cache).

**A8 · IMPORTANTE · pág. 74 · `direito-processual-penal-militar/medidas-coisas-pessoas.md`, l. 34.** O mapa da pág. 74 marca o ponto como PEGADINHA, o que aumenta o risco.
- **Trecho:** "ordem escrita de autoridade competente, que não precisa ser o juiz: o encarregado do inquérito também ordena (CF, art. 5º, LXI)".
- **Problema:** o art. 5º, LXI, só dispensa a ordem judicial no flagrante, na transgressão militar e no **crime propriamente militar**. Do jeito que está, o aluno generaliza para qualquer crime militar.
- **Correção:** "...que só dispensa o juiz na transgressão militar e no crime propriamente militar (CF, art. 5º, LXI); nesses, o encarregado pode deter o indiciado (CPPM, art. 18)".
- **Certeza:** média-alta. Fonte: CF, art. 5º, LXI, e a doutrina majoritária sobre a recepção do art. 18 do CPPM.

**A9 · IMPORTANTE (decisão do dono) · págs. 46–47, 50 e 51 · `penas-acao-punibilidade~6e9ae5.md` e `crimes-militares~a3c438.md`, cartões 8 e 11.**
- **O problema:** cerca de 1,5 página trata de temas que **não constam** dos 25 itens do edital do CFOA (`content/edital/cfoa/direito-penal-militar.json`):
  - penas, sursis e livramento (tema inteiro, 0,65 pág.);
  - crimes contra o patrimônio e a incolumidade (o edital só tem a coisa achada);
  - segurança externa.
- **Ao mesmo tempo:** faltam itens nomeados no edital (A2).
- **O título promete o que não entrega:** "Penas, medidas de segurança, ação penal e extinção da punibilidade" não trata de medida de segurança, ação penal nem extinção.
- **Proposta:**
  - renomear para "Aplicação da pena, sursis, livramento e penas acessórias";
  - o dono decide se o espaço de segurança externa e incolumidade vai para A2 e para exemplos.
- **Certeza:** média. Pode haver motivo de incidência por trecho (`importance`) que eu não vi.

### MENOR

**A10 · MENOR · pág. 45 · `parte-geral-crime~f12e18.md`, l. 68.**
- **Trecho:** "se evitável, responde por culpa".
- **Correção:** "se evitável, responde por culpa, se houver forma culposa (art. 36, § 1º)".
- **Certeza:** alta (cache).

**A11 · MENOR · pág. 46 · `penas-acao-punibilidade~6e9ae5.md`, cartão 2.**
- **Problema:** falta o sursis especial que a Lei 14.688/2023 criou.
- **Texto pronto:** "Pena até 4 anos: sursis de 4 a 6 anos para maior de 70 anos ou por razão de saúde (art. 84, § 2º)."
- **Certeza:** alta (cache).

**A12 · MENOR · pág. 71 · `lei-policia-judiciaria-ipm.md`, cartão 7.**
- **Problema:** o art. 16-A do CPPM também alcança os militares das Forças Armadas em missão de GLO (§ 6º).
- **Correção:** acrescentar "e, em GLO, militar das Forças Armadas".
- **Certeza:** alta (cache).

**A13 · MENOR · pág. 74 · `medidas-coisas-pessoas.md`, cartão 2.**
- **Trecho:** "diplomados em curso superior" com prisão especial (CPPM, art. 242, *h*).
- **Problema:** o STF (ADPF 334, 2023) julgou inconstitucional a prisão especial do diplomado no CPP. A aplicação ao CPPM é discutível.
- **Proposta:** nota curta ou retirar o exemplo.
- **Certeza:** baixa. **Verificar.**

**A14 · MENOR · págs. 43–44 (layout).**
- **Problema:** o cartão 5 é longo, não se divide e foi empurrado. As págs. 43 e 44 terminam a cerca de 52% e 58% da altura: perto de 0,9 página em branco.
- **Correção:** encurtar o cartão 4 ou o 5, ou permitir a quebra.
- **Certeza:** alta (medição dos blocos de texto e imagem a 50 dpi).

### Confirmações das dúvidas já registradas

- **CPM, art. 31-A (arrependimento posterior):** vetado. O texto está certo.
- **Art. 9º, § 3º do CPM:** vetado (cache). O texto está certo.
- **Decreto 7.037/2009, art. 5º** (convite a aderir): confirmado. O texto está certo.

## Notas

| Conteúdo | Didática | Layout |
|---|---|---|
| 8,5 | 7,5 | 7 |

As penas e os prazos das páginas que li com atenção total batem com a lei quase sem exceção. O único erro que faz errar questão é a acumulação desatualizada (A1), que também está no PDF do CFO BM.

## As 3 melhorias que eu faria primeiro

1. **Corrigir A1 nos dois PDFs.** São duas linhas.
2. **Trocar matéria fora do edital por matéria do edital em Penal Militar (A2 e A9):** incluir os arts. 304 e 307, tirar os arts. 330 e 334 e renomear o tema de penas.
3. **Harmonizar a Justiça Militar estadual entre Legislações PE e Processo (A3, A5 e A6):** 1º grau × TJPE, quem decide por último no Conselho de Disciplina e a "pena até 2 anos" do Conselho de Justificação.
