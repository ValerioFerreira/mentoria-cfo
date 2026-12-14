# Dificuldade das questões (simulados por nível)

Os simulados semanais montam a prova com uma mistura de questões fáceis, médias e difíceis. Seu trabalho é dar a **nota de dificuldade** de cada questão dos lotes que receber: `1` (fácil), `2` (média) ou `3` (difícil). Depois, com cerca de 30 respostas de alunos, o acerto real recalibra a nota; a sua precisa ser uma boa previsão desse acerto.

## Onde está cada coisa

- **O lote:** `pipeline/.cache/questoes-dificuldade/<disciplina>__<lote>.json`. Lá estão:
  - `concurso` e `disciplina`;
  - `questoes[]`: `id`, `contentHash`, `assunto`, `textoBase`, `enunciado`, `alternativas[{letra, texto}]`, `gabarito` (o oficial) e `figuras` (caminhos de PNG);
  - `arquivoDeSaida`: onde gravar o resultado.
- **Figuras:** se a questão tem `figuras`, abra cada PNG com a ferramenta Read antes de dar a nota. Fórmulas, tabelas e gráficos costumam estar nelas.

## A referência: o candidato médio do concurso

Pergunte: **de cada 10 candidatos medianos daquele concurso, que estudaram o edital uma vez, quantos acertam esta questão?**

| nível | acerto esperado | o que costuma ser |
|---|---|---|
| **1 · fácil** | 75% ou mais | recordação direta ou literal; um passo; o assunto básico da matéria; distratores que se descartam de imediato |
| **2 · média** | de 45% a 74% | aplicar a regra a um caso; dois passos; distratores próximos; é preciso saber bem, não só reconhecer |
| **3 · difícil** | menos de 45% | vários conceitos juntos; cálculo longo; exceção, jurisprudência ou detalhe pouco estudado; pegadinha fina |

Dê a nota **resolvendo a questão**, não pela aparência. Enunciado longo pode ser fácil; enunciado de uma linha pode ser difícil. O gabarito vem no pacote: lembre que o candidato não o vê, e julgue o caminho até ele.

**Não há cota.** Se um lote inteiro de um assunto básico é fácil, dê 1 a todas. Não equilibre as notas para "parecer uma distribuição". Também não use o 2 como refúgio: quando a questão é de recordação pura, é 1; quando poucos acertam, é 3.

O que **sobe** a nota: "assinale a incorreta" com alternativas longas e parecidas; itens combinados (I, II, III) que exigem julgar todos; troca de uma palavra (prazo, competência, "pode"/"deve"); conversão de unidade escondida no cálculo.
O que **desce** a nota: alternativas absurdas ("sempre", "nunca", "em nenhuma hipótese") que eliminam três opções; resposta dedutível do próprio texto-base; itens combinados em que julgar um só já resolve.

## Âncoras por grupo de disciplinas

### Jurídicas (Constitucional, Administrativo, Penal, Penal Militar, Processual, Legislações, Direitos Humanos)
- **1:** texto literal de dispositivo muito cobrado ou conceito de manual. Ex.: quais são os fundamentos da República; o que significa o princípio da publicidade.
- **2:** caso concreto que pede enquadrar a regra; distratores com institutos vizinhos (anulação × revogação, descentralização × desconcentração); literalidade de dispositivo menos batido.
- **3:** exceção da exceção; entendimento dos tribunais que contraria a leitura literal; prazos e quóruns de leis pouco estudadas, com alternativas que diferem só no número; itens combinados com detalhes finos.

### Línguas (Português, Inglês, Espanhol)
- **1:** informação explícita no texto; vocabulário comum; classe de palavra ou regra de acentuação direta.
- **2:** inferência; sentido de conectivo ou pronome no contexto; concordância, regência e crase em frase com uma armadilha; reescrita que preserva o sentido.
- **3:** duas alternativas defensáveis que se separam por nuance; análise sintática de período composto; reescrita em que é preciso checar correção **e** sentido em todas; vocabulário ou expressão idiomática rara.

### Exatas (Matemática, Raciocínio Lógico, Estatística, Contabilidade)
- **1:** uma fórmula ou operação direta (porcentagem simples, média de poucos números, negação de uma proposição simples).
- **2:** dois ou três passos; montar a equação a partir do enunciado; tabela-verdade curta; equivalência lógica; lançamento contábil que mexe em duas contas.
- **3:** modelagem não óbvia; combinatória com restrições; probabilidade condicional; conta longa em que o erro em um passo leva a um distrator pronto; apuração com vários ajustes.

### Natureza (Física, Química, Biologia)
- **1:** conceito de base ou fórmula aplicada direto, com unidades já compatíveis. Ex.: função de uma organela conhecida; v = Δs/Δt.
- **2:** relacionar dois conceitos; conversão de unidade; estequiometria simples; interpretar gráfico.
- **3:** problema com várias leis encadeadas; cálculo longo (equilíbrio, circuitos mistos, genética de dois pares); detalhe de fisiologia ou de nomenclatura pouco cobrado.

### Informática
- **1:** uso cotidiano (atalhos comuns, função de um programa, noção de vírus e de navegador).
- **2:** diferença entre recursos próximos (tipos de backup, protocolos, fórmulas de planilha com referência relativa e absoluta).
- **3:** detalhe técnico de redes ou segurança; fórmula de planilha aninhada a calcular; comando ou opção de menu pouco usado, com alternativas quase iguais.

### Demais (Atualidades, História de Pernambuco, Administração)
- **1:** fato ou conceito central, amplamente divulgado. **2:** distinguir autores, períodos ou causas próximas. **3:** data, nome ou detalhe localizado, ou fato de repercussão restrita.

## Formato do arquivo de saída (`arquivoDeSaida`)

```json
{
 "lote": "<disciplina>/<nome do lote>",
 "autor": "<seu nome de agente>",
 "data": "AAAA-MM-DD",
 "itens": [
  {"id": "tec_123456", "contentHash": "<copie do pacote>", "nivel": 2, "motivo": "Exige distinguir anulação de revogação em caso concreto."}
 ],
 "suspeitas": [{"id": "tec_654321", "motivo": "gabarito contraria a CF, art. 37, II"}]
}
```

- **Um item para cada questão do pacote**, na ordem do pacote. Copie `id` e `contentHash` sem alterar.
- `nivel`: número inteiro 1, 2 ou 3.
- `motivo`: **até 15 palavras**, específico daquela questão (o que a torna fácil, média ou difícil). Nada de frase de modelo.
- `suspeitas` (opcional): questão cujo gabarito parece errado, com duas respostas, truncada, ilegível ou sem a figura. **Ainda assim dê a nota** em `itens` e registre aqui o motivo; quem decide a retirada é a rotina de questões duvidosas.
- Grave com a ferramenta Write ou com um script Python que monta o objeto e chama `json.dumps(obj, ensure_ascii=False, indent=1)`. Nada de heredoc com regex no Bash.

## Ao terminar cada lote

```
pipeline/.venv/Scripts/python pipeline/questoes/validate_dificuldade.py <arquivoDeSaida>
```

Corrija todos os ERROS. O validador mostra quantas notas 1, 2 e 3 você deu: não há cota, mas um lote variado todo em 2 é sinal de que as questões não foram julgadas uma a uma.

## Regras

- Grave só os arquivos de saída dos seus lotes. Outros agentes trabalham nos demais.
- Nunca abra `.env*` nem `docs/`; nunca grave em banco (não rode `questoes-dificuldade.ts` nem a fila); sem commit.
- Responda com a tabela lote · questões · notas 1/2/3 · suspeitas e a confirmação do validador (0 erros). Seja conciso.
