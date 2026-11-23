---
id: "informatica/excel-funcoes-financeiras"
titulo: "Excel: funções financeiras"
objetivo: ""
materias: ["informatica"]
base: [{"aula": "informatica/a06", "paginas": "163-169"}]
edital: ["geral:7.2", "pcpe:2.2"]
prerequisitos: []
status: "DEVOLVIDO"
autor: "AGENTE-MATC-71"
fontes: ["Microsoft. Funções do Excel (por categoria) — https://support.microsoft.com/pt-br/office/funções-do-excel-por-categoria-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb — consultado em 2026-11-02"]
notas: ""
costura: "pendente"
origem: [{"trecho": "informatica/a06/s11", "partes": ["Fundamentos da Matemática Financeira no Microsoft Excel", "Função Valor Futuro: VF", "Função Valor Presente: VP"]}, {"trecho": "informatica/a06/s12", "partes": ["Funções Financeiras Avançadas: TAXA, NPER e PGTO"]}]
blocos: [{"titulo": "Fundamentos da Matemática Financeira no Microsoft Excel", "trecho": "informatica/a06/s11"}, {"titulo": "Função Valor Futuro: VF", "trecho": "informatica/a06/s11"}, {"titulo": "Função Valor Presente: VP", "trecho": "informatica/a06/s11"}, {"titulo": "Funções Financeiras Avançadas: TAXA, NPER e PGTO", "trecho": "informatica/a06/s12"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## Fundamentos da Matemática Financeira no Microsoft Excel

O Microsoft Excel disponibiliza um pacote robusto de funções financeiras projetadas para cálculos de engenharia econômica, análise de investimentos e crédito consignado. 

Para operar essas fórmulas com exatidão em provas de concurso, é necessário compreender a convenção universal de sinais do fluxo de caixa e a padronização de seus argumentos.

### A Convenção de Sinais do Fluxo de Caixa

As funções financeiras do Excel baseiam-se no princípio contábil da partida dobrada e no equilíbrio dos fluxos monetários:

- **Valores Negativos (`-`)**: representam **saídas de caixa**, desembolsos, depósitos efetuados em contas de poupança ou investimentos iniciais aplicados.
- **Valores Positivos (`+`)**: representam **entradas de caixa**, recebimentos, resgates de capital ou montantes sacados ao final de um período.

Se um investidor realiza depósitos mensais de `500 reais` em um fundo de investimento, o valor do pagamento periódico (`pgto`) deve ser inserido como `-500`. Dessa forma, o saldo final resgatado (`vf`) retornará com sinal positivo, indicando um direito financeiro adquirido.

```mermaid Convencao de Sinais Financeiros no Excel
flowchart LR
    A["Desembolso / Investimento"] -->|Sinal Negativo - | B["Planilha Excel"]
    B -->|Sinal Positivo + | C["Resgate / Recebimento"]
```

### Padronização dos Argumentos Financeiros

As fórmulas de valor temporal do dinheiro compartilham uma estrutura homogênea de parâmetros:

- **Taxa**: taxa de juros incidente por período unitário de capitalização (ex.: `0,5%` ao mês ou `8%` ao ano).
- **Nper**: número total de períodos da transação financeira (ex.: `60` meses ou `5` anos).
- **Pgto**: valor do pagamento constante efetuado a cada período ao longo de toda a vigência. Não pode sofrer variações de valor no modelo de anuidade uniforme.
- **Vp**: valor presente monetário, equivalente ao capital inicial ou valor financiado hoje.
- **Vf**: valor futuro monetário, correspondente ao montante acumulado ou saldo residual após o último pagamento.
- **Tipo**: indicador do momento exato do vencimento do fluxo financeiro:
  - `0` ou omitido: pagamentos **postecipados** (ocorrem no final de cada período).
  - `1`: pagamentos **antecipados** (ocorrem no início de cada período).

> [!bizu]
> Regra de ouro da matemática financeira: a **taxa** e o **número de períodos (nper)** devem estar rigorosamente expressos na mesma base cronológica. Se os aportes forem mensais e a taxa informada for anual, você deve dividir a taxa anual por 12 na fórmula (ex.: `6%/12`). Caso contrário, o cálculo produzirá distorções graves.

---

## Função Valor Futuro: VF

A função **VF** (Valor Futuro) calcula o montante financeiro total acumulado ao término de uma operação, considerando pagamentos constantes e uma taxa de juros homogênea.

### Sintaxe Oficial de VF

A sintaxe canônica da função organiza-se na seguinte estrutura: `=VF(taxa; nper; pgto; [vp]; [tipo])`.

- `taxa`: taxa de juros por período (obrigatória).
- `nper`: número total de períodos da operação (obrigatório).
- `pgto`: pagamento realizado em cada período (obrigatório se `vp` for omitido).
- `vp`: valor presente aplicado inicialmente (opcional; se omitido, assume o valor `0`).
- `tipo`: momento dos desembolsos, sendo `0` para final do período e `1` para início (opcional; se omitido, assume `0`).

Se o usuário omitir o argumento `pgto`, ele deverá obrigatoriamente fornecer o argumento `vp`, indicando uma aplicação única que renderá juros compostos sem novos depósitos mensais.

| Argumento | Natureza | Descrição Operacional | Padrão se Omitido |
|---|---|---|---|
| taxa | Obrigatório | Taxa de juros do período | Nenhum |
| nper | Obrigatório | Número total de períodos da anuidade | Nenhum |
| pgto | Condicional | Depósito fixo periódico | Exige inserção de `vp` |
| vp | Opcional | Valor presente ou capital inicial de partida | Zero (0) |
| tipo | Opcional | 0 para postecipado; 1 para antecipado | Zero (0) |

### Estudo de Caso Prático: VF(0,5%; 60; -500; 0; 0)

Considere a expressão consagrada em provas: `=VF(0,5%; 60; -500; 0; 0)`.

Vamos dissecar cada parâmetro fornecido pelo cálculo:

1. **Taxa = `0,5%` (ou `0,005`)**: representa a rentabilidade percentual auferida ao mês.
2. **Nper = `60`**: indica que a operação financeira durará 60 meses (5 anos consecutivos).
3. **Pgto = `-500`**: expressa um desembolso mensal constante de 500 reais saindo do bolso do investidor. O sinal negativo é essencial para a higidez contábil da expressão.
4. **Vp = `0`**: o investidor parte de uma conta com saldo zerado, sem aplicação inicial anterior.
5. **Tipo = `0`**: os depósitos ocorrem no final de cada mês (regime postecipado).

Ao executar o cálculo segundo a fórmula de anuidade capitalizada:
VF = Pgto * ((1 + i)^n - 1) / i
VF = 500 * ((1 + 0,005)^60 - 1) / 0,005 = 500 * (1,34885015 - 1) / 0,005 = 500 * 69,77003 = 34.885,02 reais.

O Excel retorna o valor positivo aproximado de **34.885,02 reais**. Observe que o valor total nominal desembolsado foi de 30.000 reais (60 depósitos de 500 reais). O valor excedente de 4.885,02 reais decorre da capitalização contínua dos juros compostos de 0,5% ao mês sobre o saldo acumulado.

> [!exemplo]
> Em uma questão onde os parâmetros estejam distribuídos nas células:
> - `B2`: Taxa anual de juros (`6%`)
> - `B3`: Quantidade de meses (`60`)
> - `B4`: Depósito mensal (`-500`)
> 
> A fórmula para depósitos no início de cada mês (antecipados) e sem valor presente inicial será escrita no Excel como `=VF(B2/12; B3; B4; ; 1)`.
> Observe o uso do ponto e vírgula consecutivo (`;;`) para indicar a omissão deliberada do argumento opcional `vp`.

---

## Função Valor Presente: VP

A função **VP** (Valor Presente) atua de maneira inversa ao valor futuro. Ela afere o montante financeiro inicial correspondente a uma sucessão de entradas ou saídas de caixa futuras sob taxa pré-fixada.

### Sintaxe Oficial de VP

A construção da função obedece ao seguinte formato: `=VP(taxa; nper; pgto; [vf]; [tipo])`.

- `taxa`: taxa de desconto ou juros por período (obrigatória).
- `nper`: quantidade de períodos da operação (obrigatório).
- `pgto`: pagamento regular recebido ou pago por período (obrigatório se `vf` for omitido).
- `vf`: saldo futuro ou montante desejado após os pagamentos (opcional; se omitido, assume `0`).
- `tipo`: define se os pagamentos vencem no fim (`0`) ou no início (`1`) do período (opcional; padrão `0`).

Se o usuário desejar apurar quanto deve investir hoje em cota única para resgatar um montante específico no futuro sem depósitos mensais, basta omitir o `pgto` e fornecer o `vf` desejado.

```mermaid Relacao Temporal entre VP e VF
flowchart LR
    A["Valor Presente (VP)<br>Momento Zero"] -->|Capitalizacao composta com juros| B["Valor Futuro (VF)<br>Momento Final"]
    B -->|Desconto financeiro a taxa fixa| A
```

### Estudo de Caso Prático: VP(0,08; 5; 1000)

Examine a seguinte aplicação da função: `=VP(0,08; 5; 1000)`.

Neste exemplo, o usuário deseja descobrir qual quantia financeira equivale a uma série de 5 recebimentos anuais constantes de 1.000 reais, descontados a uma taxa de 8% ao ano.

Análise dos argumentos informados:
- **Taxa = `0,08` (ou `8%`)**: juros anuais de desconto.
- **Nper = `5`**: 5 anos de duração.
- **Pgto = `1000`**: recebimento anual de 1.000 reais (sinal positivo indica dinheiro entrando no caixa do recebedor).
- **Vf e Tipo**: omitidos, assumindo respectivamente `0` e regime postecipado (`0`).

Pela formulação matemática de amortização financeira:
VP = -Pgto * (1 - (1 + i)^(-n)) / i
VP = -1000 * (1 - (1 + 0,08)^(-5)) / 0,08 = -1000 * (1 - 0,680583) / 0,08 = -1000 * 3,99271 = -3.992,71 reais.

O Excel retorna o resultado **-3.992,71 reais**. 

Por que o resultado é negativo? Porque para adquirir o direito de receber cinco parcelas positivas de 1.000 reais no futuro, o investidor precisa realizar um **desembolso financeiro de 3.992,71 reais hoje**. O sinal negativo atesta a saída necessária de capital no momento presente.

> [!pegadinha]
> Fique atento às divergências de arredondamento em enunciados teóricos. O valor analítico exato da função `=VP(0,08; 5; 1000)` é **-3.992,71 reais**. Caso uma alternativa traga `-3.993,00 reais` por arredondamento para o inteiro mais próximo, analise as outras opções para verificar se a questão exigiu truncamento ou precisão centesimal.

| Comparativo de Parâmetros | Função `=VF( )` | Função `=VP( )` |
|---|---|---|
| Pergunta fundamental | "Quanto acumularei ao final deste plano?" | "Quanto vale hoje esta série de recebimentos?" |
| Aporte constante | Argumento `pgto` | Argumento `pgto` |
| Capital inicial | Informado no argumento `vp` | É o próprio valor retornado pela fórmula |
| Montante final | É o próprio valor retornado pela fórmula | Informado no argumento `vf` |
| Padrão do argumento tipo | 0 (postecipado, no fim do período) | 0 (postecipado, no fim do período) |

---

## Funções Financeiras Avançadas: TAXA, NPER e PGTO

Além do valor futuro (VF) e do valor presente (VP), o Microsoft Excel oferece três funções financeiras consagradas em rotinas corporativas e bancas examinadoras: **TAXA**, **NPER** e **PGTO**. 

Todas operam sob o modelo de anuidades uniformes, no qual pagamentos periódicos sucessivos mantêm valor constante sob incidência de juros compostos.

```mermaid Funcoes Financeiras de Anuidade no Excel
flowchart TD
    F["Calculos de Anuidade no Excel"] --> T["Funcao TAXA: juros periodicos"]
    F --> N["Funcao NPER: quantidade de periodos"]
    F --> P["Funcao PGTO: valor da parcela uniforme"]
    F --> V1["Funcao VF: montante acumulado futuro"]
    F --> V2["Funcao VP: valor presente descontado"]
```

### Função TAXA

A função **TAXA** calcula a taxa de juros auferida ou cobrada por período unitário a partir de uma série homogênea de pagamentos, do prazo de vigência e do valor presente ou futuro da transação.

A sua sintaxe oficial obedece à estrutura: `=TAXA(nper; pgto; vp; [vf]; [tipo]; [estimativa])`.

- `nper`: quantidade total de períodos de pagamento da operação (obrigatório).
- `pgto`: valor fixo do desembolso ou recebimento por período (obrigatório).
- `vp`: valor presente da operação ou quantia financiada (obrigatório se `vf` for omitido).
- `vf`: saldo monetário final pretendido após o último período (opcional; padrão zero).
- `tipo`: momento dos vencimentos, sendo `0` para final de período (postecipado) e `1` para início (antecipado; padrão zero).
- `estimativa`: taxa percentual inicial de partida para os cálculos iterativos do software (opcional; se omitida, o Excel adota `10%`).

```mermaid Argumentos da Funcao TAXA
flowchart LR
    A["=TAXA(nper; pgto; vp; [vf]; [tipo]; [estimativa])"] --> B["nper: 12 meses"]
    A --> C["pgto: -1000 reais"]
    A --> D["vp: 10000 reais"]
    A --> E["Resultado: ~ 3,00% ao mes"]
```

Considere o caso prático consagrado em provas: `=TAXA(12; -1000; 10000)`.

Examinando os parâmetros:
1. `nper = 12`: doze parcelas mensais.
2. `pgto = -1000`: saída mensal de mil reais (sinal negativo).
3. `vp = 10000`: recebimento inicial de dez mil reais (sinal positivo).
4. `vf`, `tipo` e `estimativa`: omitidos, assumindo `0`, postecipado (`0`) e estimativa de `10%`.

O software realiza iterações matemáticas internas e apura uma taxa periódica de aproximadamente **3,00% ao mês**. Se os sinais de `pgto` e `vp` tivessem o mesmo sentido (ambos positivos ou ambos negativos), o Excel não conseguiria balancear o fluxo de caixa e retornaria o erro `#NÚM!`.

> [!bizu]
> Atenção aos sinais na função TAXA: se você informar o pagamento (`pgto`) e o valor presente (`vp`) com o mesmo sinal algébrico, o cálculo entrará em conflito conceitual, pois não há operação financeira real sem contrapartida de entrada e saída de capital. O resultado será invariavelmente o erro `#NÚM!`.

### Função NPER

A função **NPER** afere a quantidade de períodos de tempo necessários para saldar um financiamento ou para atingir determinada meta financeira de poupança mediante contribuições periódicas fixas.

A sintaxe oficial organiza-se da seguinte forma: `=NPER(taxa; pgto; vp; [vf]; [tipo])`.

- `taxa`: taxa de juros por período unitário (obrigatória).
- `pgto`: pagamento periódico constante da anuidade (obrigatório).
- `vp`: valor presente do fluxo de capital (obrigatório se `vf` for omitido).
- `vf`: montante acumulado ou saldo final desejado (opcional; padrão zero).
- `tipo`: define regime postecipado (`0`) ou antecipado (`1`).

Examine a seguinte expressão prática: `=NPER(6%/12; -500; 0; 50000)`.

Analisando os argumentos:
1. `taxa = 6%/12`: taxa de 6% ao ano convertida para mensal (0,5% ao mês).
2. `pgto = -500`: aporte mensal negativo de quinhentos reais.
3. `vp = 0`: ausência de capital inicial.
4. `vf = 50000`: meta final de cinquenta mil reais.

O Excel processa a equação de juros compostos e retorna aproximadamente **81 períodos**. Ou seja, serão necessários cerca de 81 meses (seis anos e nove meses) de aportes regulares para atingir o montante pretendido de cinquenta mil reais.

> [!atencao]
> A homogeneidade cronológica entre taxa e prazos é mandatória. Se os depósitos forem mensais e a taxa for fornecida anualmente sem conversão direta na fórmula (por exemplo, digitando `=NPER(6%; -500; 0; 50000)`), o Excel considerará que cada período equivale a um ano inteiro com aportes anuais de quinhentos reais, gerando um resultado completamente distorcido.

### Função PGTO

A função **PGTO** calcula o valor exato da parcela monetária uniforme requerida para amortizar um empréstimo ou capitalizar um fundo, considerando pagamentos periódicos constantes sob taxa de juros inalterada.

A sua sintaxe canônica apresenta os seguintes parâmetros: `=PGTO(taxa; nper; vp; [vf]; [tipo])`.

- `taxa`: taxa de juros incidente por período (obrigatória).
- `nper`: quantidade total de pagamentos do contrato (obrigatório).
- `vp`: valor presente ou capital tomado emprestado (obrigatório).
- `vf`: saldo financeiro remanescente ao término do último vencimento (opcional; padrão zero).
- `tipo`: vencimento ao fim (`0`) ou no início (`1`) do período (opcional; padrão zero).

A prestação calculada por `=PGTO()` compreende exclusivamente a parcela de amortização do capital somada à incidência dos juros contratuais. Taxas de administração bancária, prêmios de seguro e tributos fiscais (como o IOF) não fazem parte do cálculo nativo da função.

> [!exemplo]
> Suponha que uma corporação militar financie a aquisição de equipamentos de comunicação no valor presente de 50.000 reais, a ser amortizado em 60 parcelas mensais com incidência de taxa de juros de 8% ao ano. A fórmula no Excel será redigida como:
> `=PGTO(8%/12; 60; -50000)`
> O resultado retornará uma parcela positiva de aproximadamente 1.013,82 reais por mês. Se o valor financiado fosse inserido como `50000` positivo, a parcela retornaria com valor negativo de `-1.013,82 reais`, indicando o desembolso mensal devido pelo órgão pagador.

| Função Financeira | Objetivo Principal | Parâmetro Procurado | Retorno Típico |
|---|---|---|---|
| `=TAXA()` | Estimar a taxa periódica de juros | Taxa percentual por ciclo | Percentual (ex.: 3,00%) |
| `=NPER()` | Calcular a quantidade de parcelas | Número de períodos | Número inteiro/decimal (ex.: 81) |
| `=PGTO()` | Calcular o valor da prestação fixa | Pagamento periódico | Valor monetário (ex.: 1.013,82 reais) |
| `=VF()` | Projetar o saldo financeiro futuro | Montante acumulado | Valor monetário (ex.: 34.885,02 reais) |
| `=VP()` | Determinar o capital presente à vista | Valor presente equivalente | Valor monetário (ex.: -3.992,71 reais) |

---

[COSTURA: ## Mapa da seção e ### Para fixar]
