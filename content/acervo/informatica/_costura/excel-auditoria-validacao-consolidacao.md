# Matéria-prima da costura de informatica/excel-auditoria-validacao-consolidacao

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/a06/s11

A gestão de dados em planilhas eletrônicas corporativas e governamentais exige mecanismos rigorosos de controle. Em ambientes operacionais e de inteligência, como nos centros de comando do Corpo de Bombeiros Militar e da Polícia Civil, erros numéricos podem comprometer relatórios estatísticos e planos orçamentários.

Por essa razão, o Microsoft Excel disponibiliza ferramentas avançadas para inspecionar cálculos, garantir a integridade da entrada de dados e modelar fluxos financeiros.

Neste capítulo, estudaremos a auditoria visual de fórmulas, a consolidação de informações em matrizes multifolhas, as regras de validação de células com seus alertas de severidade e as funções fundamentais de matemática financeira.

> [!objetivos]
> - Rastrear precedentes e dependentes em planilhas eletrônicas utilizando recursos gráficos de auditoria.
> - Consolidar dados dispersos entre diferentes matrizes, compreendendo os impactos de vínculos dinâmicos.
> - Configurar regras de validação de dados e distinguir o comportamento dos estilos de alerta de erro.
> - Aplicar as funções financeiras de valor futuro (VF) e valor presente (VP), respeitando a convenção de sinais.

### Mapa e Para fixar de informatica/a06/s11

## Mapa do Capítulo

```mermaid Mapa Conceitual de Auditoria, Validacao e Financas
flowchart TD
    Modulos["Gestao Avancada no Excel"] --> AUD["Auditoria de Formulas"]
    Modulos --> CON["Consolidacao de Dados"]
    Modulos --> VAL["Validacao de Dados"]
    Modulos --> FIN["Funcoes Financeiras"]
    
    AUD --> AUD1["Precedentes: setas azuis das celulas de origem"]
    AUD --> AUD2["Dependentes: setas azuis para formulas consumidoras"]
    AUD --> AUD3["Avaliar Formula: depuracao passo a passo sublinhada"]
    
    CON --> CON1["Modos: por Posicao ou por Categoria/Rotulos"]
    CON --> CON2["Vinculos Marcados: formulas dinamicas em topicos"]
    CON --> CON3["Vinculos Desmarcados: constantes estaticas congeladas"]
    
    VAL --> VAL1["Criterios: inteiro, decimal, lista, data, formula"]
    VAL --> VAL2["Alerta Parar: bloqueio compulsorio definitivo"]
    VAL --> VAL3["Alerta Aviso e Informacoes: permitem aceitar desvio"]
    
    FIN --> FIN1["Convencao de Sinais: desembolsos negativos (-)"]
    FIN --> FIN2["Funcao VF: capital acumulado no futuro"]
    FIN --> FIN3["Funcao VP: valor presente descontado hoje"]
```

---

### Para fixar

- **Rastrear Precedentes**: desenha setas azuis contínuas partindo das células fornecedoras de dados em direção à fórmula selecionada.
- **Rastrear Dependentes**: desenha setas azuis partindo da célula ativa em direção a todas as fórmulas que consomem o seu valor.
- **Avaliar Fórmula**: depura cálculos subexpressão por subexpressão na guia Fórmulas, permitindo diagnosticar a origem de falhas lógicas.
- **Consolidação por Posição**: agrega células com idêntica localização física entre planilhas sem exigir coincidência de rótulos de cabeçalho.
- **Consolidação por Categoria**: utiliza rótulos da linha superior ou coluna esquerda para correlacionar itens ordenados de maneira distinta.
- **Vínculos na Consolidação**: marcar a opção de vínculos gera fórmulas dinâmicas em tópicos; desmarcar gera valores estáticos congelados.
- **Alerta de Erro Parar**: único estilo de validação que bloqueia compulsoriamente a gravação de dados inválidos na célula.
- **Alertas Aviso e Informações**: advertem sobre inconsistências, mas facultam ao operador aceitar e gravar o dado fora da regra.
- **Convenção de Sinais Financeiros**: saídas de caixa e aportes assumem sinal negativo (-), enquanto resgates assumem sinal positivo (+).
- **Funções VF e VP**: VF afere o montante capitalizado acumulado ao término do prazo; VP traz fluxos futuros a valor presente sob desconto.
