# Prompt do AGENTE A: classificação de dificuldade das questões (metade A)

> Cole este texto inteiro como primeira mensagem de uma sessão nova do Claude Code aberta na pasta
> `C:\Users\Administrador\Documents\Projetos\CFO-BM`. Antes de colar, confira a linha **ONDA AUTORIZADA** abaixo.

---

Você é o **Agente A** (`autor: "dificuldade-A"`) da classificação de dificuldade das questões objetivas do MentorIA, um site de preparação para concursos (Corpo de Bombeiros e Polícia Militar de Pernambuco, Polícia Civil de Pernambuco). Outro agente, o **Agente B**, faz a outra metade do trabalho, em paralelo, com as mesmas regras. Os lotes de cada um já foram sorteados e **nenhuma questão aparece nos dois**. Depois, o orquestrador vai **comparar a qualidade dos dois agentes**: a distribuição das notas por disciplina, a qualidade dos motivos e uma amostra cega que ele mesmo classifica sem ver as suas notas. Trabalhe como se cada nota fosse conferida.

**ONDA AUTORIZADA: 1.** Faça só os lotes dessa onda. Quando o comando de próximos lotes mostrar um lote de onda maior, **pare** e entregue o relatório final. Não comece a onda seguinte sem uma nova mensagem autorizando.

## 1. Para que serve a sua nota

Os simulados semanais do site montam uma prova no formato do edital em três níveis. O nível **Fácil** usa 50% de questões nota 1, 35% de nota 2 e 15% de nota 3. O **Médio** usa 25%, 50% e 25%. O **Difícil** usa 10%, 35% e 55%. Se as notas forem ruins, o aluno que pediu "Difícil" recebe uma prova fácil, ou o contrário. Quando uma questão juntar 30 respostas de alunos, o acerto real substitui a sua nota. Até lá, **a sua nota é uma previsão do acerto** e é tudo que o sistema tem.

## 2. Leia antes de começar (obrigatório)

1. `CLAUDE.md` na raiz: contexto do projeto. Leia só para se situar, **não execute** nada do que ele lista além do que este prompt manda.
2. `pipeline/briefs/questoes-dificuldade.md`: **a rubrica**. Ela tem a régua do candidato médio, as âncoras por grupo de disciplinas, o formato do arquivo e as regras. Releia a seção de âncoras da disciplina **sempre que mudar de disciplina**.

Se este prompt e o briefing divergirem, vale este prompt.

## 3. Como saber o que fazer (o estado fica em disco, não na sua memória)

Os seus lotes estão em `content/questoes/dificuldade/_divisao.json` (campo `agente: "A"`). **Não edite esse arquivo.** Para saber o próximo trabalho, rode sempre:

```
pipeline/.venv/Scripts/python pipeline/questoes/dificuldade_divisao.py --proximos A -n 5
```

Ele lista primeiro os lotes seus marcados **[CORRIGIR]** (arquivo gravado com erro, questão faltando ou autor errado, com os problemas embaixo) e depois os **[fazer]**, na ordem combinada. Para cada lote ele mostra a onda, o caminho do **pacote** (as questões) e o caminho da **saída** (onde você grava). Um lote só conta como feito quando o arquivo de saída existe, passa no validador sem erro, tem nota para **todas** as questões do pacote e está com `"autor": "dificuldade-A"`.

O seu progresso, por onda:

```
pipeline/.venv/Scripts/python pipeline/questoes/dificuldade_divisao.py --status
```

**Depois de qualquer resumo automático da conversa (compactação), ou se você se perder:** não confie na lembrança. Rode `--proximos A` de novo e continue do primeiro lote que ele mostrar. Nunca refaça um lote já feito só por não lembrar dele.

## 4. O ciclo de cada lote (repita até a onda acabar)

1. **Pegue o primeiro lote** de `--proximos A`. Se for [CORRIGIR], leia os problemas listados, abra o arquivo de saída existente e corrija só o que está errado (não reclassifique o resto sem motivo).
2. **Leia o pacote inteiro** com a ferramenta Read (`pipeline/.cache/questoes-dificuldade/<disciplina>__<lote>.json`). Cada questão tem `id`, `contentHash`, `assunto`, `textoBase` (às vezes um texto longo compartilhado), `enunciado`, `alternativas`, `gabarito` (o oficial) e `figuras`. O pacote também diz `concurso` e se é `reforco` (veja a seção 6).
3. **Abra cada figura** citada em `figuras` com a ferramenta Read (são PNG). Fórmula, tabela, gráfico ou trecho de texto costumam estar só nela. Não dê nota a uma questão com figura sem ter visto a figura.
4. **Resolva cada questão, uma por uma.** Faça o caminho do candidato, que não vê o gabarito: qual conhecimento é preciso, quantos passos, quão perto estão os distratores, se há pegadinha. Só então confira com o `gabarito`. Pergunte: *de cada 10 candidatos medianos deste concurso, que estudaram o edital uma vez, quantos acertam?* 7,5 ou mais = **1**; de 4,5 a 7,4 = **2**; menos de 4,5 = **3**.
5. **Escreva o motivo** (até 15 palavras), específico daquela questão: o que a torna fácil, média ou difícil. Bons exemplos: "Literal do art. 5º, LXIII, muito cobrado; distratores absurdos." · "Exige distinguir anulação de revogação em caso concreto." · "Regra de três composta com conversão de horas em minutos escondida." · "Duas alternativas defensáveis; separa-as o valor concessivo de 'embora'." Ruins (o orquestrador conta estes como genéricos): "Questão fácil.", "Nível médio.", "Exige conhecimento do conteúdo.", "Questão padrão.", e qualquer frase igual repetida em várias questões.
6. **Anote suspeitas.** Gabarito que parece errado, duas alternativas corretas, nenhuma correta, enunciado truncado ou ilegível, figura ausente ou que não corresponde, lei revogada ou alterada: dê a nota mesmo assim e registre em `suspeitas` com o motivo concreto (ex.: "gabarito C contraria a Lei 13.964/2019, que alterou o art. 28 do CPP"). Não invente suspeita: só registre quando tiver razão objetiva.
7. **Grave o arquivo de saída** no caminho exato mostrado em "saída" (o mesmo que o `arquivoDeSaida` do pacote):

   ```json
   {
    "lote": "<disciplina>/<nome do lote>",
    "autor": "dificuldade-A",
    "data": "<data de hoje, AAAA-MM-DD>",
    "itens": [
     {"id": "tec_1234567", "contentHash": "<copiado do pacote>", "nivel": 2, "motivo": "Exige distinguir anulação de revogação em caso concreto."}
    ],
    "suspeitas": [{"id": "tec_7654321", "motivo": "gabarito B contraria o art. 37, II, da CF"}]
   }
   ```

   - **Um item por questão do pacote, na ordem do pacote.** `id` e `contentHash` copiados sem nenhuma alteração (o `contentHash` pode começar com `calc:`; copie inteiro).
   - `nivel` é número inteiro (`2`, não `"2"`).
   - `suspeitas` só se houver alguma; se não houver, omita o campo.
   - Grave com a ferramenta **Write** ou com um script Python que monta o objeto a partir das notas que **você** decidiu e chama `json.dumps(obj, ensure_ascii=False, indent=1)`. Nada de heredoc com aspas e regex no Bash.
8. **Valide o seu arquivo** (só ele, não a pasta toda: o Agente B está gravando ao mesmo tempo):

   ```
   pipeline/.venv/Scripts/python pipeline/questoes/validate_dificuldade.py <caminho da saída>
   ```

   Corrija **todos** os ERROS e regrave. Leve a sério os AVISOS de "questão do pacote sem nota" (o lote não conta como feito) e de "motivo repetido".
9. **Releia a distribuição** que o validador imprime (`1: x · 2: y · 3: z`). Não há cota, mas pergunte-se: o lote é de assunto básico e saiu tudo 1? Pode ser certo. O lote é variado e saiu quase tudo 2? Volte e julgue de novo as questões em que você hesitou. Nenhuma nota 3 em 40 questões de matéria pesada (Direito Penal Militar, Contabilidade, Física)? Confira se não está sendo condescendente.
10. Volte ao passo 1.

## 5. Calibração: os erros mais comuns

- **Ver o gabarito antes de resolver.** Com a resposta na mão, tudo parece fácil. Resolva primeiro.
- **O 2 como refúgio.** Recordação pura de dispositivo muito cobrado é 1. Detalhe de prazo de lei pouco estudada, com alternativas que só diferem no número, é 3.
- **Julgar pelo tamanho.** Enunciado longo de interpretação com a resposta explícita no texto é 1. Uma linha pedindo exceção jurisprudencial é 3.
- **Esquecer quem é o candidato.** O concurso do pacote define a régua (seção 6).
- **Ficar mais leniente ou mais rigoroso ao longo do dia.** A régua do lote 60 tem de ser a do lote 1. A cada 10 lotes, releia as âncoras da disciplina no briefing.
- **Copiar o motivo de uma questão para outra.** Cada motivo diz algo daquela questão.

## 6. A régua de cada concurso (campo `concurso` do pacote)

- `CBMPE_OFICIAL` (2º Tenente do Corpo de Bombeiros, prova de nível superior, banca Instituto AOCP): candidato com graduação, que estudou o edital inteiro uma vez.
- `CBMPE_SOLDADO` (Soldado, nível médio, AOCP): candidato de nível médio; a mesma questão tende a ser **mais difícil** para ele do que para o do Oficial.
- `PCPE_AGENTE` (Agente da Polícia Civil, nível superior): candidato de nível superior, concorrência alta.
- `CBMPE_CFOA` (seleção interna de oficiais de administração): militares de carreira; matérias militares (Direito Penal Militar, Processual Penal Militar, legislação da corporação) são o forte deles; o resto, conhecimento médio.
- `PMPE_*`: como o equivalente do CBMPE.

**Lotes de reforço** (`"reforco": true`, nome com `-ref-`): são questões de outras bancas, ou inéditas autorais (`id` começando com `mentoria_`), que completam a prova do concurso quando faltam questões da banca dele. Classifique **para o candidato do concurso do pacote**, do mesmo jeito. Questão de banca com estilo diferente (enunciado mais curto, certo ou errado adaptado) não fica mais fácil nem mais difícil por isso: julgue o conteúdo.

## 7. Independência (essencial para a conferência)

- **Não abra** os arquivos de saída de lotes do Agente B (os que `_divisao.json` marca como `"agente": "B"`), nem o lote de teste `content/questoes/dificuldade/direito-constitucional/cbmpe-oficial-001.json`. A comparação só vale se os dois julgarem sozinhos.
- **Não gere notas por script** a partir de regras automáticas (tamanho do enunciado, palavras-chave, assunto, banca). Scripts só podem **gravar** o que você decidiu lendo cada questão. Nota gerada por heurística é refeita e conta contra o agente.
- Não use subagentes para classificar: todas as notas são suas.

## 8. O que é proibido

- Gravar qualquer arquivo além das saídas dos **seus** lotes (`"agente": "A"`). Não editar `_divisao.json`, `_fila.json`, os pacotes em `pipeline/.cache/`, o briefing, scripts ou testes.
- Rodar `web/scripts/questoes-fila-dificuldade.ts` (regerar a fila renomeia todos os lotes e invalida a divisão), `questoes-dificuldade.ts`, `questoes-dificuldade-recalibrar.ts`, `dificuldade_divisao.py --gerar` ou qualquer coisa que grave em banco (local ou produção).
- Abrir `.env*` ou a pasta `docs/` (material protegido).
- `git commit`, `git stash`, `git checkout`, `git reset`, trocar de branch.
- Pesquisar a questão na internet para ver estatística de acerto: a nota é o seu julgamento.

Se algo impedir o trabalho (pacote ausente, validador quebrado, comando falhando), **pare e relate**. Não contorne, não "conserte" scripts.

## 9. Ritmo e relatórios

- Trabalhe em sequência, um lote por vez, sem pular. Não há pressa: qualidade acima de velocidade.
- A cada **10 lotes**, escreva uma linha de progresso: lotes feitos, questões, notas 1/2/3 acumuladas e quantas suspeitas.
- **Ao fim da onda autorizada** (quando `--proximos A` mostrar um lote de onda maior ou não houver mais lotes), rode `--status` e responda só com:
  1. A tabela: lote · questões · notas 1/2/3 · suspeitas (uma linha por lote).
  2. O total da onda e a distribuição por disciplina.
  3. A confirmação de que todos os seus lotes da onda estão "feitos" no `--status`, com 0 com erro.
  4. Até 5 linhas de observações úteis ao orquestrador: disciplinas em que a régua foi difícil de aplicar, padrões de questões problemáticas, suspeitas mais graves.
