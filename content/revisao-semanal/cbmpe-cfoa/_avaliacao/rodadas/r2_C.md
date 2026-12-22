# Rodada 2 · Revisor C · debate dos achados de A e B

## Como conferi

Todas as verificações foram só de leitura:
- texto das 138 páginas extraído do `cfoa.pdf` e do `cfo-bm.pdf` (PyMuPDF);
- cache `pipeline/leis.py`: CF, CPM, CPPM e Lei PE 6.783/1974;
- `content/edital/cfoa/*.json`;
- `_orcamento.json` e `_reuso.json`;
- contagem dos `!cai` nos `.md`, incluídos os 16 temas REUSO lidos de `cbmpe-oficial/`;
- `design/revisao/revisao.css` e `template.html.j2`.

**Placar:** 33 achados (14 de A, 19 de B): **29 CONCORDO, 0 DISCORDO, 4 AJUSTO** (A9, A13, B1 e B7).

Duplicatas a fundir na consolidação:
- A6 = B2 = C21;
- B1 = C1;
- B4 = C7;
- B11 = C16;
- B12 = C5;
- B15 = C20.

---

## Revisor A

| # | Veredito | Motivo e fonte |
|---|---|---|
| A1 | **CONCORDO, vale nos dois PDFs** | O cache traz o art. 37, XVI, *b*, da CF com a redação da EC 138/2025 ("outro de qualquer natureza"). Ocorrências antigas: **CFOA pág. 102** ("um de professor com um técnico ou científico") e **CFO BM pág. 240** ("professor, técnico ou científico, saúde"). Os dois PDFs trazem a regra nova em outras páginas (CFOA 31 e 120; CFO BM 122 e 154), então o erro é também contradição interna. A fonte está certa: o acervo (`acumulacao-cargos-mandato-eletivo-*.md`) já traz a EC 138. O erro nasceu na redação dos dois temas `defesa-estado-ordem-social`. A correção de A serve. |
| A2 | CONCORDO | O edital do CFOA nomeia "peculato mediante aproveitamento do erro de outrem" e "concussão, excesso de exação e desvio". O cache confirma o art. 304 (reclusão de 2 a 7) e o art. 307 (reclusão de 2 a 12). Nenhum dos dois aparece nas págs. 50–51. Abandono de cargo (art. 330) e patrocínio indébito (art. 334) não estão nos 25 itens do edital (o item mais próximo é "inobservância de lei… violação de sigilo"). A troca proposta está certa. |
| A3 | CONCORDO | O cache diz: "O Tribunal de Justiça… é competente para processar e julgar os policiais-militares nos crimes…" (art. 44). Sem ressalva, isso contradiz a CF, art. 125, §§ 3º–5º, e as págs. 47, 70 e 98. |
| A4 | CONCORDO | Pelo cache, o § 1º do art. 74-N fala só das alíneas "a" e "c". A pág. 69 generaliza para "beneficiário da 1ª ordem". |
| A5 | CONCORDO | A Lei 5.836/1972 fala em pena "restrita de liberdade individual até 2 anos" aplicada na condenação transitada em julgado. Não é pena máxima cominada. A lei não está no cache: certeza média-alta. |
| A6 | CONCORDO (= B2 = C21) | O cache confirma o art. 48, § 2º: "Compete ao Comandante-Geral… julgar, em última instância". A pág. 130 manda "recurso em 10 dias ao Governador", e o decreto não está no cache. As duas "últimas instâncias" não podem conviver: harmonizar os temas e a seção do acervo (ver B2). |
| A7 | CONCORDO | Pela Lei 3.270/1885 (Saraiva-Cotegipe), eram libertados os de **60 anos** ou mais, obrigados a mais 3 anos de serviço, no máximo até os 65. Fato histórico. |
| A8 | CONCORDO | Pág. 74, l. 46–49: "não precisa ser o juiz: o encarregado do inquérito também ordena (CF, art. 5º, LXI)". Esse inciso só dispensa a ordem judicial na transgressão e no crime **propriamente** militar. O mapa ainda marca o ponto como PEGADINHA. |
| A9 | **AJUSTO** | A conclusão de A está certa, e os dados a reforçam. Em `_orcamento.json`, o tema `penas-acao-punibilidade` tem **incidência 0** e ocupa 0,65 pág. Não é caso isolado: ver **N1**, mais dois temas com incidência 0. Por isso não é só "decisão do dono": a regra do orçamento deu páginas a temas que o edital do CFOA não pede. Proponho tratar A9, a Nivelamento (C6) e o Controle de constitucionalidade (N1) juntos. |
| A10 | CONCORDO | Pelo cache, o art. 36, § 1º, exige "se o fato é punível como crime culposo". |
| A11 | CONCORDO | O art. 84, § 2º, na redação da Lei 14.688/2023, está no cache: pena até 4 anos, suspensão de 4 a 6 anos, maior de 70 anos ou por razão de saúde. |
| A12 | CONCORDO | Pelo cache, o art. 16-A, § 6º, do CPPM alcança o militar do art. 142 da CF em missão de GLO. |
| A13 | **AJUSTO** | A ADPF 334 julgou o art. 295, VII, do **CPP**. O art. 242, *h*, do CPPM não foi objeto da ação. Não há base para retirar o exemplo. Basta, se couber, "(no CPP, o STF derrubou a regra em 2023)". Prioridade mínima. |
| A14 | CONCORDO | Pela minha medição da rodada 1, a pág. 43 termina com 47% em branco e a 44 com 40%: cerca de 0,9 pág. perdida. É o mesmo mecanismo do C4: cartão `break-inside:avoid` empurrado inteiro. |

## Revisor B

| # | Veredito | Motivo e fonte |
|---|---|---|
| B1 | **AJUSTO** (= C1) | Licitações é só o caso mais visível. O orquestrador já o resolveu com dois cartões largos. A perda é **sistêmica e acontece nos dois PDFs**, e no CFOA ainda faltam: a raiz do mapa "Texto: leitura e coesão" (pág. 37/38, REUSO, logo também no CFO BM); a linha da tabela "CPM arts. 199–201" (págs. 49/50); "Peculato × peculato-furto" (Não confunda, págs. 51/52); "Plebiscito × referendo" (págs. 29/30, REUSO); e a linha "Tenentes podem ser relator ou escrivão" (págs. 129/130). No CFO BM: "Polígono × ogiva", "Titularidade × exercício", "Plebiscito" e "Comandante arts. 199–201". A conferência que B propõe só busca títulos de cartão e não pegaria nenhum desses casos. O build precisa conferir **cada `li`, `tr`, `p` e raiz de mapa** (o `chk.py` da rodada 1 faz isso em 2 s e acusa 16 casos por PDF). |
| B2 | CONCORDO | É a mesma questão do A6. Nota: o texto conferido é o da Lei 6.783/1974, estatuto da PM aplicado ao CBMPE. A seção do acervo que chama a tese do Comandante-Geral de "erro" precisa ir junto na correção. |
| B3 | CONCORDO | Pág. 6, l. 60–61: "O Judiciário nunca revoga… só anula por ilegalidade. Atua de ofício, quanto à legalidade e ao mérito." Pela gramática, o sujeito é o Judiciário. A correção de B serve. Por ser REUSO, vale para o CFO BM. |
| B4 | CONCORDO (= C7) | 47 cartões. A regra nova do validador é boa. |
| B5 | CONCORDO | Conferi o nepotismo nas págs. 5 (mapa), 6, 30, 102 e 119, além da 131. O edital de DC do CFOA tem só 7 itens, nenhum sobre os arts. 37–41. Isso se soma ao meu C3: além de repetir, a "desconcentração" muda de sentido entre Administração (págs. 111 e 114) e Direito (págs. 12 e 32). |
| B6 | CONCORDO | Os itens 3 e 4 do edital de DC do CFOA são "Dos militares dos Estados…" e "CE-PE arts. 100 a 105-B". Em `defesa-estado-ordem-social~6869c5.md`, l. 52, os militares dos Estados são só o fim do cartão das Forças Armadas. O cartão próprio também resolve A1 no mesmo lugar. |
| B7 | **AJUSTO** | Ver o quadro abaixo. Os números de B estão certos. A causa, porém, é dupla. |
| B8 | CONCORDO | Pág. 132: a desapropriação tem 3 linhas (l. 52–54) e o cartão 3 divide o espaço com ata e carona, que já estão na pág. 127. O edital pede intervenção no domínio econômico (monopólio, abastecimento, tabelamento) e a desapropriação com zona e retrocessão. |
| B9 | CONCORDO, números conferidos | Contei só os cartões (sem quadro, Não confunda e foco). **Temas novos: 90 de 209 (43,1%). REUSO: 58 de 172 (33,7%). Total: 148 de 381 (38,8%).** Por disciplina, a contagem bate com a de B (DH 8/15, LPE 22/43, Administração 15/30, RL 8/17). **25 dos 46 temas** passam de um terço; os piores são Controle e responsabilidade (3/3) e Improbidade (2/3). Os 149 "CAI MUITO" no texto do PDF incluem as marcas CAI dos mapas, por isso o número é maior. |
| B10 | CONCORDO | O título "Poder Judiciário e funções essenciais à Justiça" está confirmado, e o item do edital é só "Tribunais e Juízes Militares; Tribunais e Juízes dos Estados". |
| B11 | CONCORDO (= C16) | Decisão do dono, já pendente desde o CFO BM. |
| B12 | CONCORDO (= C5) | A frase "jurídicas, exatas…" é falsa no CFOA. A grade de marcação proposta resolve a meia página vazia. |
| B13 | CONCORDO | Pág. 5, l. 72: "Sofre restrições excepcionais…" logo depois de "Juridicidade amplia…". |
| B14 | CONCORDO | Pág. 8, l. 66–68: a lista ficou sem verbo. |
| B15 | CONCORDO (= C20) | A causa está no template: `.xhd .r{…white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:55%}` (`template.html.j2`, l. 21). Basta usar um `runner` curto (`data-runner`) por tema, sem mexer no CSS. |
| B16 | CONCORDO | A pág. 103 também aparece na minha medição da rodada 1 (eu a tinha marcado como "talvez impreciso"; a imagem de B confirma). O mecanismo é o mesmo do C4. |
| B17 | CONCORDO | |
| B18 | CONCORDO | Fica com o dono. O ganho é pequeno, mas o custo também. |
| B19 | CONCORDO | Pág. 131: o ramo "ESPÉCIES → CARTÃO 1" aponta para o conteúdo do quadro que vem depois do cartão 1. É o mesmo tipo do meu C11/C12 (ramo apontando para quadro). Uma regra no validador resolveria os três: ramo que aponta para quadro deve dizer "→ quadro". |

### B7 com conta própria (`_orcamento.json` × `EXAM_CONFIGS.CBMPE_CFOA`)

O "Esperado pela fórmula" usa o `peso` que o próprio orçamento calcula (55% questões + 45% conceitos), multiplicado por 112,5 págs.

| Matéria | Págs. | % das págs. | Questões | Esperado pela fórmula | Diferença | Págs. REUSO |
|---|---|---|---|---|---|---|
| Direito Administrativo | 29,5 | 26,2% | 15 | 23,4 | **+6,1** | 21,8 |
| Língua Portuguesa | 18,0 | 16,0% | 20 | 24,1 | **−6,1** | 15,05 |
| Direito Constitucional | 14,5 | 12,9% | 10 | 12,9 | +1,6 | 10,2 |
| Legislações PE | 13,0 | 11,6% | 15 | 15,4 | −2,4 | 0 |
| Direito Penal Militar | 10,0 | 8,9% | 10 | 12,6 | −2,6 | 0 |
| Administração | 9,5 | 8,4% | 10 | 11,5 | −2,0 | 0 |
| Direito Processual Penal Militar | 8,0 | 7,1% | 10 | 9,2 | −1,2 | 0 |
| Direitos Humanos | 5,0 | 4,4% | 5 | 4,6 | +0,4 | 0 |
| Raciocínio Lógico | 5,0 | 4,4% | 5 | 6,2 | −1,2 | 0 |

**Leitura:** a parcela "conceitos" da própria fórmula já dá a Direito Administrativo 23,4 págs. (ele tem 23,6% dos conceitos a cobrir). Mesmo sem o reaproveitamento, Administrativo ficaria acima do peso em questões. O reaproveitamento soma outras 6,1 págs. a Administrativo e tira 6,1 de Língua Portuguesa: o REUSO de LP prende o orçamento do CFO BM, que é menor.

**Conclusão:** a frase do "Como usar" ("na proporção do que ela vale na prova") é falsa nos dois sentidos. Proposta:
- trocar por "na proporção do que vale na prova e do que há para lembrar";
- e, se o dono aceitar o recorte por concurso, devolver cerca de 6 págs. a Língua Portuguesa e cerca de 2 a Legislações PE.

---

## Achado novo

**N1 · IMPORTANTE · três temas com incidência 0 no CFOA ocupam 1,65 pág.** (`_orcamento.json`, campo `incidencia` em `temas_orc`)

| Tema | Págs. | Situação no edital do CFOA |
|---|---|---|
| `lingua-portuguesa/nivelamento~572353` | 0,4 | Já levantado em C6 (redundante). |
| `direito-constitucional/controle-constitucionalidade~aac61b` | 0,6 | O edital de DC tem 7 itens, nenhum de controle de constitucionalidade. O leitor-teste aceitou o tema com registro (HISTORICO §22, l. 968). |
| `direito-penal-militar/penas-acao-punibilidade~6e9ae5` | 0,65 | A9. |

- **Proposta:** levar esse 1,65 pág. para Língua Portuguesa e Legislações PE, as duas matérias mais abaixo do peso (B7), ou para A2 e B6/B8.
- **Por que não basta apagar:** o tema de Controle pode ter entrado porque a seção `sumula-vinculante-meios-acesso-controle-difuso` cobre a SV 13 (nepotismo), que está no edital de Administrativo. Nesse caso, basta uma linha da SV 13 no tema de Agentes ou de Administração Pública.
- **Certeza:** alta nos números; a decisão de retirar é do dono.

---

## Hipótese da causa no Paged.js (C1): elementos que somem na quebra de página

Não alterei o motor. O que sustenta a hipótese, em `design/revisao/revisao.css`:

1. **Os casos têm o mesmo perfil.** Todo item perdido tem `break-inside:avoid` e está no pé da página, **dentro de um contêiner que pode se partir**:
   - o par de cartões estreitos: `.card{break-inside:avoid}` (l. 63) dentro de `.cards{display:grid;grid-template-columns:1fr 1fr}` (l. 62), contêiner sem regra de quebra;
   - as linhas de tabela e os itens de "Não confunda": `tr,li{break-inside:avoid}` (l. 106) dentro de `.quadro{break-inside:auto}` (l. 146) e de `.card.wide,.nc{break-inside:auto}` (l. 105);
   - a raiz do mapa: `.mapa{break-inside:avoid}` (l. 48), cujos ramos `.br` também formam um grid de 3 colunas (l. 50), vindo logo depois de `.tema-h{break-after:avoid}` (l. 42).
2. **Mecanismo provável.** O Paged.js acha o estouro e recua até o início do filho "avoid". Em seguida, extrai esse filho da página N, mas grava o *break token* no **nó seguinte** ao filho, e não nele. Na página N+1, a montagem começa depois do filho, que nunca é reposto: a página N fica com o espaço em branco (as págs. 126 e 130 terminam com cerca de 40% vazio) e o item some. Isso explica por que sempre some **um** item (ou o par inteiro, que no grid é uma única linha) e o resto continua.
   - O grid agrava o problema, porque os dois cartões lado a lado têm o mesmo topo: o estouro do da direita faz recuar até o da esquerda, e o token aponta para depois dos dois.
   - No mapa, os avoids em cadeia (`tema-h` com `break-after:avoid`, mais `.mapa` avoid, mais a regra `.disc-hd + .tema .mapa{break-before:avoid}`, l. 139) produzem o mesmo recuo, e quem se perde é a raiz.
3. **Fator secundário (menos provável).** O `afterPageLayout` de `template.html.j2` (l. 83–90) insere o `thead` repetido **depois** que o Paged.js calculou a página. Isso pode empurrar a última linha além da área útil e, se o teste de altura (`> bottom + 1`) falhar, a linha fica escondida. Vale confirmar se as duas linhas perdidas das tabelas (págs. 49/50 e 129/130) estavam em tabelas partidas.
4. **Como testar** (página mínima, sem tocar no PDF):
   - montar um HTML com um `.cards` de 2 cartões no pé da página e outro com um `li` avoid no pé de um `.nc`;
   - trocar `break-inside:avoid` por `auto` nesses filhos e ver se o item reaparece (partido);
   - trocar o grid `.cards` por blocos `inline-block` ou `float`.

   Seja qual for a causa, a defesa permanente é a conferência texto do HTML × texto do PDF no fim do build, que vale para os dois concursos.

---

## Notas finais

| Conteúdo | Didática | Layout |
|---|---|---|
| 7,5 | 7 | 5 |

- **Conteúdo cai 0,5 em relação à rodada 1** porque A2 a A8 se confirmaram na lei.
- **Didática sobe 0,5** porque B6 e B8 têm solução no mesmo espaço.
- **Layout continua em 5** porque a perda de texto ainda está aberta fora de Licitações.

**Top 3 depois do debate:**
1. Fechar o C1/B1 nos dois PDFs: os mapas, as linhas e os itens de "Não confunda" ainda pendentes, com conferência HTML × PDF no build.
2. Corrigir A1 (dois PDFs) e harmonizar a Justiça Militar estadual e o Conselho de Disciplina (A3, A5, A6/B2/C21).
3. Repartir as páginas de novo sem reescrever o CFO BM: tirar os temas com incidência 0 (N1, A9, C6), usar remissões no lugar das repetições (B5) e levar o espaço para Língua Portuguesa, Legislações PE, militares dos Estados (B6), desapropriação (B8) e arts. 304/307 (A2).
