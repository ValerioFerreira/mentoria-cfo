# Matéria-prima da costura de informatica/assinatura-digital-hash

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/a02/s05

A formalização de atos administrativos eletrônicos e a preservação de provas digitais dependem diretamente de mecanismos criptográficos avançados. Nas corporações policiais e no corpo de bombeiros militar, laudos periciais e termos de depoimento demandam garantia inequívoca de autoria e integridade. Este capítulo analisa o funcionamento da assinatura digital, disseca as propriedades matemáticas das funções de dispersão (hash), diferencia as etapas do controle de acesso e apresenta a taxonomia corporativa da classificação de dados.

> [!objetivos]
> - Compreender a arquitetura técnica da assinatura digital e seus efeitos jurídicos.
> - Dominar as propriedades das funções hash criptográficas e comparar MD5, SHA-1 e SHA-256.
> - Compreender a aplicação do hash na cadeia de custódia da perícia forense digital.
> - Diferenciar rigorosamente as fases de identificação, autenticação e autorização no controle de acesso.
> - Categorizar os ativos de informação segundo a régua canônica de classificação de dados.

### Mapa e Para fixar de informatica/a02/s05

## Mapa do capítulo

```mermaid Síntese de assinaturas, hashes e controles
flowchart TD
    SEG[Proteção Documental e Acesso] --> ASSIN[Assinatura Digital]
    SEG --> HASH[Funções Hash]
    SEG --> ACESSO[Controle de Acesso]
    SEG --> CLASSD[Classificação de Dados]
    
    ASSIN --> A1[Hash cifrado com Chave Privada do Emissor]
    ASSIN --> A2[Garante Autenticidade, Integridade e Não Repúdio]
    ASSIN --> A3[NÃO garante confidencialidade]
    
    HASH --> H1[Tamanho Fixo e Unidirecional]
    HASH --> H2[Efeito Avalanche e Resistência a Colisões]
    HASH --> H3[Algoritmos: MD5/SHA-1 Quebrados; SHA-256 Seguro]
    HASH --> H4[Uso em Senhas com Sal e Cadeia de Custódia Forense]
    
    ACESSO --> C1[Identificação: Declara quem é]
    ACESSO --> C2[Autenticação: Prova quem é]
    ACESSO --> C3[Autorização: Delimita permissões]
    ACESSO --> C4[Modelos: DAC, MAC e RBAC Baseado em Papéis]
    
    CLASSD --> D1[Níveis: Público, Interno, Confidencial e Restrito]
    CLASSD --> D2[Proporcionalidade de controles ao risco]
```

### Para fixar

- A assinatura digital é obtida pela cifragem do resumo hash do arquivo com a chave privada exclusiva do emissor.
- A assinatura digital garante autenticidade, integridade e irretratabilidade (não repúdio), mas não garante confidencialidade.
- A verificação da assinatura utiliza a chave pública do emissor e compara o hash recebido com o hash recalculado.
- As funções hash convertem entradas de qualquer tamanho em saídas de comprimento fixo, sendo determinísticas e unidirecionais.
- O efeito avalanche garante que a alteração de um único bit na entrada modifique completamente o resumo de saída.
- Os algoritmos MD5 (128 bits) e SHA-1 (160 bits) são obsoletos e vulneráveis a colisões; o SHA-256 (família SHA-2) é o padrão seguro em produção.
- O armazenamento seguro de senhas utiliza hash combinado com sal aleatório para neutralizar ataques de tabelas pré-computadas.
- Na perícia forense, o hash atesta a idoneidade da cadeia de custódia e prova que a imagem espelhada é clone idêntico da mídia bruta.
- O controle de acesso compõe-se de identificação (declaração), autenticação (comprovação) e autorização (delimitação de privilégios).
- A classificação de dados organiza as informações em Público, Interno, Confidencial e Restrito, dosando os controles ao risco.
