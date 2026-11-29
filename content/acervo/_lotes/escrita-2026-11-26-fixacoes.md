# Escrita de 26/11/2026: Fixações (AGENTE-ESCRITA-14)

Quatro itens FIXACAO da fila. Os `.md` das seções (já APROVADOS) não foram tocados; só os `.fixacao.json` e, na seção 1, a "Resposta do autor" do `.revisao.md`. As 4 Fixações estão em **PRONTO_PARA_REVISAO**, e o validador dá 0 erros em todas.

| Seção | Palavras | Questões | Origem | Inéditas novas | Avisos |
|---|---|---|---|---|---|
| informatica/controle-acesso-classificacao | 1.696 | 4 (mín. 3) | 3 AOCP + 1 inédita MentorIA do banco | 0 | 2 (questões fora da exportação) |
| lingua-inglesa/adjetivos-comparativo-superlativo | 2.540 | 5 (mín. 3) | 5 AOCP | 0 | 0 |
| matematica/juros-conceitos-regimes | 2.738 | 6 (mín. 3) | 6 inéditas MentorIA do banco | 0 | 0 |
| matematica/juros-simples | 3.279 | 6 (mín. 4) | 6 inéditas MentorIA do banco | 0 | 1 (frases longas no `.md` aprovado, não na Fixação) |

## 1. informatica/controle-acesso-classificacao (devolvida)

- O parecer pedia trocar a inédita nova por questão do banco e completar a quantidade. A `mentoria_acervo_controle_acesso_classificacao_01` saiu.
- Mantidas: `tec_389246` (login como dado de identificação; a imagem não é necessária para resolver) e `mentoria_mcn_informatica_133_021ed4` (DAC, MAC e RBAC).
- Novas, ambas AOCP: `tec_3754372` (2025, confidencialidade) e `tec_3840977` (2026, perfis separados e menor privilégio). Estão classificadas nos trechos `informatica/a02/s02` e `informatica/a12/s15`, por isso aparecem os 2 avisos de "não está entre as candidatas exportadas". Achei as duas com uma busca só de leitura no banco local. Elas não vieram com o comentário existente, e os comentários são autorais.
- Das 9 candidatas exportadas, só 2 tratam deste assunto. As outras 7 foram para `descartes` como "outro assunto": `tec_1674227` (VPN), `tec_2191515` (hash) e as inéditas `_130`, `_131`, `_132`, `_134` e `_264` (assinatura digital e hash). **Nenhuma tem dúvida de gabarito.** Os motivos foram escritos sem os termos que `duvidosas.py` lê como dúvida, então nenhuma delas será retirada.
- Repetições em outras seções: `tec_3840977` está também na Fixação de `informatica/windows-administracao-seguranca`, e `tec_389246` está na de `informatica/assinatura-digital-hash`.

## 2. lingua-inglesa/adjetivos-comparativo-superlativo (devolvida)

- Mantidas `tec_1902505` e `tec_520269`, com os campos `origemFixacao` e `trecho`. Mudei só o início das notas por alternativa ("Gabarito correto." e notas sem prefixo) para o padrão "Correta:" / "Errada:"; o texto ficou igual.
- Acrescentadas 3 questões AOCP:
  - `tec_4048845` (2026): o sufixo -er em *healthier*;
  - `tec_2523866` (2023): *kinder / more empathetic / socially*;
  - `tec_1152449` (2019): *higher* como comparativo equivalente a *greater*; tem 4 alternativas.
- `tec_1226616` segue em `descartes` (já retirada do sistema).
- Ficaram de fora por excesso ou outro assunto, **sem dúvida de gabarito**:
  - `tec_1408376`: repete a formação com -er;
  - `tec_4048873`: pronome, advérbio de frequência e voz passiva;
  - `tec_2033388` e `tec_1770654`: classe e hífen de adjetivos;
  - 3 inéditas MentorIA.

## 3. matematica/juros-conceitos-regimes (nova)

- O banco não tem questão real nos trechos `matematica/a06/s01` e `s02`: as 14 candidatas são inéditas MentorIA já gravadas. Exportei com `--max 20` para ver todas e conferi o gabarito de cada uma, conta a conta.
- Escolhidas: `_224` (elementos), `_223` (juros e taxa a partir do montante), `_230` (base de cálculo dos regimes), `_236` (PA × PG), `_232` (0 < t < 1, o simples rende mais) e `_234` (diferença entre os montantes em t = 2).
- As outras 8 ficaram de fora por excesso (cálculos ou comparações repetidos).

## 4. matematica/juros-simples (nova)

- Mesma situação: há 14 inéditas MentorIA no banco (trechos `matematica/a06/s03` e `s04`), e nenhuma questão real. Exportei com `--max 20` e conferi todas as contas.
- Escolhidas: `_238` (montante), `_239` (taxa), `_241` (capital a partir do montante), `_242` (duplicação), `_244` (taxa proporcional) e `_249` (juros comerciais × exatos, razão 73/72).
- As outras 8 ficaram de fora por excesso.

## Para o revisor

- **Descartes por dúvida:** nenhum nesta rodada. Todos os gabaritos usados foram conferidos.
- Nas duas seções de juros, o banco só tem inéditas MentorIA, e o grupo AOCP de matemática financeira não tem questão classificada nesses trechos. Se vierem cadernos novos com juros, vale trocar parte delas.
- Os comentários de matemática usam Unicode (·, ², ᵗ, √, −) e nenhuma notação em ASCII.
- A seção `informatica/controle-acesso-classificacao.md` ainda tem um quadro `[!resolvido]` sobre hash e cadeia de custódia, que é de outro assunto. O autor anterior já tinha apontado isso. Não mexi, porque a seção está aprovada.
- A reserva antiga de `informatica/controle-acesso-classificacao` (AGENTE-ESCRITA-02, de 24/11, anterior à devolução) foi liberada e o item reservado para AGENTE-ESCRITA-14. As 4 reservas continuam em meu nome até a fila ser recalculada.

## Uso

Cerca de 1 hora de sessão. Fiz só leituras no banco local: 4 exportações `--secao`, 2 delas repetidas com `--max 20`, e 1 busca temporária por texto, já apagada. Nada foi gravado no banco nem commitado.
