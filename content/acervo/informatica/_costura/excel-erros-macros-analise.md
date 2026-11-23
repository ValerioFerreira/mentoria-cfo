# Matéria-prima da costura de informatica/excel-erros-macros-analise

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/a06/s12

O domínio avançado do Microsoft Excel engloba cálculos financeiros de amortização e retorno, interpretação precisa de códigos de erro de fórmulas, automação de rotinas via macros e programação VBA, além de integração de repositórios externos via ODBC e técnicas analíticas para auditoria e higienização de matrizes numéricas.

Em instituições de segurança pública e defesa social, como a Polícia Civil e o Corpo de Bombeiros Militar, analistas lidam diariamente com auditorias de compras, orçamentos plurianuais e bases de dados investigativas com milhares de registros. 

Nesses cenários, saber interpretar um código de erro, parametrizar funções financeiras de empréstimos, criar rotinas automatizadas e higienizar massas brutas de dados separa o operador comum do especialista técnico.

> [!objetivos]
> - Aplicar as funções financeiras TAXA, NPER e PGTO, compreendendo a equivalência temporal e a convenção de fluxo de caixa.
> - Diagnosticar com exatidão a causa de cada código de erro retornado pelo Excel e aplicar os métodos de resolução.
> - Compreender o funcionamento de macros gravadas, o ambiente de desenvolvimento VBA e o formato de arquivo `.xlsm`.
> - Explorar a conectividade externa via ODBC e as práticas de higienização e análise exploratória de dados (AED).

### Mapa e Para fixar de informatica/a06/s12

## Mapa do Capítulo

```mermaid Mapa Conceitual de Financas Avancadas, Erros e Macros
flowchart TD
    Avancado["Topicos Avancados do Excel"] --> FIN["Funcoes Financeiras"]
    Avancado --> ERR["Diagnostico de Erros"]
    Avancado --> MAC["Macros e VBA"]
    Avancado --> INT["Conectividade e Higienizacao"]
    
    FIN --> FIN1["TAXA: juros periodicos com pgto e vp"]
    FIN --> FIN2["NPER: quantidade de prazos e periodos"]
    FIN --> FIN3["PGTO: prestacao constante amortizada"]
    
    ERR --> ERR1["#####: largura insuficiente ou hora negativa"]
    ERR --> ERR2["#DIV/0!: divisao por zero ou celula vazia"]
    ERR --> ERR3["#REF!: referencia de coordenada excluida"]
    ERR --> ERR4["#NOME?: funcao digitada errada ou sem aspas"]
    
    MAC --> MAC1["Guia Desenvolvedor e Editor VBE: Alt + F11"]
    MAC --> MAC2["Formato Obrigatorio: extensao .xlsm"]
    MAC --> MAC3["Linguagem VBA: rotinas Sub e Funcoes"]
    
    INT --> INT1["ODBC: integracao via drivers com bancos externos"]
    INT --> INT2["Higienizacao: remover duplicatas e celulas vazias"]
    INT --> INT3["AED: estatistica descritiva e boxplots"]
```

---

### Para fixar

- **Função TAXA**: afere a taxa de juros periódica de anuidades constantes a partir do número de períodos, do pagamento e do valor presente.
- **Função NPER**: calcula a quantidade de períodos exigida para saldar uma obrigação ou atingir determinado saldo financeiro futuro.
- **Função PGTO**: determina o valor constante da prestação de um financiamento ou empréstimo sob taxa de juros inalterada.
- **Erro `#####`**: sinaliza largura física de coluna insuficiente para numerais formatados ou resultado de subtração cronológica com horário negativo.
- **Erro `#DIV/0!`**: manifesta-se perante divisões algébricas por zero ou por células totalmente vazias, solúvel com `=SEERRO()`.
- **Erro `#REF!`**: denuncia a exclusão definitiva de uma coluna, linha ou intervalo de células que participava como argumento de cálculo.
- **Erro `#NOME?`**: ocorre quando o programa não identifica um nome grafado, seja por erro ortográfico na função ou omissão de aspas em textos.
- **Extensão `.xlsm`**: padrão mandatório para salvar pastas de trabalho contendo rotinas de macro; o formato `.xlsx` descarta o código VBA.
- **Ambiente VBE**: editor de código em Visual Basic acessível pelo atalho de teclado `Alt + F11` a partir da guia Desenvolvedor.
- **Conexão ODBC e AED**: tecnologia baseada em drivers para importar dados dinâmicos de bancos externos, apoiando a higienização e análise exploratória.
