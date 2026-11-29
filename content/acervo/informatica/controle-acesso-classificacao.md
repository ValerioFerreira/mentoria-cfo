---
id: "informatica/controle-acesso-classificacao"
titulo: "Controle de acesso e classificação da informação"
objetivo: "Distinguir identificação, autenticação e autorização e classificar a informação conforme o grau de sigilo."
materias: ["informatica"]
base: [{"aula": "informatica/a02", "paginas": "52-55"}]
edital: ["geral:3.6", "pcpe:3.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-57"
fontes: ["ISO/IEC 27001: Tecnologia da Informação - Sistemas de Gestão da Segurança da Informação. ABNT, 2013.", "NIST FIPS PUB 180-4: Secure Hash Standard (SHS).", "Stallings, William. Criptografia e Segurança de Redes: Princípios e Práticas. 6ª Edição."]
notas: ""
costura: "feita"
origem: [{"trecho": "informatica/a02/s05", "partes": ["Controle de Acesso: A Tríade Canônica", "Modelos Fundamentais de Controle de Acesso", "Classificação de Dados e Governança Corporativa"]}]
blocos: [{"titulo": "Controle de Acesso: A Tríade Canônica", "trecho": "informatica/a02/s05"}, {"titulo": "Modelos Fundamentais de Controle de Acesso", "trecho": "informatica/a02/s05"}, {"titulo": "Classificação de Dados e Governança Corporativa", "trecho": "informatica/a02/s05"}]
---
Depois de saber quem é o usuário, o sistema precisa decidir o que ele pode fazer. Esse é o controle de acesso, que se apoia em três etapas e em modelos de concessão de permissões. A classificação da informação completa o quadro, porque define quanto cada dado precisa ser protegido. As provas costumam trocar a ordem das etapas e o nome dos modelos.

> [!objetivos]
> - Ordenar e diferenciar identificação, autenticação e autorização.
> - Reconhecer os modelos de controle de acesso discricionário, obrigatório e por papéis.
> - Relacionar os níveis de classificação aos controles de proteção.
## Controle de Acesso: A Tríade Canônica

O controle de acesso é o conjunto estruturado de políticas, mecanismos e barreiras lógicas destinadas a assegurar que somente usuários identificados e autenticados acessem exclusivamente os recursos para os quais possuem permissão expressa.

A doutrina consagra a divisão do controle de acesso em três fases consecutivas: identificação, autenticação e autorização. Compreender a fronteira técnica entre esses três momentos é vital para solucionar questões de prova.

```mermaid A tríade sucessiva do controle de acesso lógico
flowchart LR
    ID[1. IDENTIFICAÇÃO] -->|Nome, CPF ou Matrícula| AUT[2. AUTENTICAÇÃO]
    AUT -->|Senha, Token ou Biometria| AUTORIZ[3. AUTORIZAÇÃO]
    AUTORIZ -->|Matriz de Privilégios e Papéis| ACESSO[Concessão de Acesso ao Recurso]
```

### A Fronteira entre Identificação, Autenticação e Autorização

- **Identificação**: é a fase inicial na qual a entidade declara formalmente quem ela afirma ser perante o sistema computacional. Trata-se de uma alegação unilateral de identidade pública, desprovida de comprovação de veracidade. Exemplos: digitar o login, digitar o CPF ou apresentar a matrícula funcional do agente.
- **Autenticação**: é a etapa probatória subsequente. O sistema desafia a entidade a comprovar que ela realmente é o titular da identidade declarada. Apoia-se na verificação de segredos compartilhados, dispositivos físicos de posse ou leituras biométricas. Exemplos: digitação da senha alfanumérica, aproximação do crachá com microchip ou validação de impressão digital.
- **Autorização**: ocorre exclusivamente após a homologação bem-sucedida da autenticação. Consiste na determinação dos privilégios, direitos e limites operacionais conferidos àquele usuário específico dentro do ambiente de rede. O sistema define quais diretórios o policial pode visualizar, quais planilhas ele pode editar e quais relatórios estão bloqueados.

| Dimensão Técnica | Identificação | Autenticação | Autorização |
|---|---|---|---|
| Pergunta Fundamental | "Quem é você?" | "Você prova que é você mesmo?" | "O que você tem permissão para fazer?" |
| Dado Fornecido | Nome de usuário, matrícula, e-mail | Senha, código OTP, leitura biométrica | Consulta a perfis de acesso e políticas |
| Momento Lógico | Primeiro estágio da sessão | Segundo estágio (validação) | Terceiro estágio (pós-login aprovado) |
| Atores Envolvidos | Usuário declarando identidade | Mecanismo checando credenciais | Sistema aplicando regras de privilégio |

> [!exemplo]
> Exemplo prático de autorização em segurança pública:
> Considere um policial civil plantonista que acessa a intranet institucional. Na primeira tela, ele digita sua matrícula funcional (Identificação). Em seguida, insere seu smartcard na leitora e digita o PIN secreto (Autenticação Forte). O sistema confirma a identidade do agente.
> A partir desse instante entra em ação a **Autorização**: a política institucional concede ao plantonista permissão para registrar novos boletins de ocorrência e consultar ordens de serviço da sua própria delegacia. Contudo, se o agente tentar acessar os relatórios confidenciais da Divisão de Homicídios ou tentar excluir registros periciais do Instituto de Criminalística, o sistema bloqueará a requisição por ausência de autorização formal, aplicando o princípio do menor privilégio.

> [!pegadinha] Autenticar não é autorizar
> Digitar a senha correta prova a identidade, mas não dá acesso a tudo. Quem define o que o usuário pode abrir é a autorização. Uma assertiva que trate as duas etapas como sinônimas está errada.

## Modelos Fundamentais de Controle de Acesso

A literatura e as normas internacionais destacam três modelos estruturais clássicos para o gerenciamento de direitos de acesso em sistemas operacionais e bancos de dados:

1. **DAC (Discretionary Access Control - Controle de Acesso Discricionário)**: o proprietário do arquivo ou recurso detém autonomia absoluta para conceder ou revogar permissões a outros usuários. É o modelo padrão de sistemas operacionais desktop comuns (como Windows e Linux em ambiente de usuário doméstico), no qual quem cria uma pasta decide quem pode lê-la ou alterá-la. Apresenta alta flexibilidade, mas baixa governança corporativa.
2. **MAC (Mandatory Access Control - Controle de Acesso Obrigatório)**: o acesso é determinado rigidamente pelas políticas do sistema, sem qualquer discricionariedade do usuário comum. Cada recurso recebe um rótulo de segurança (por exemplo: Confidencial, Secreto) e cada operador recebe um nível de credenciamento (clearance). Um usuário só acessa o recurso se sua credencial for igual ou superior ao rótulo do dado. É o padrão utilizado em forças armadas e órgãos de inteligência (implementado em padrões como SELinux e modelos Bell-LaPadula).
3. **RBAC (Role-Based Access Control - Controle de Acesso Baseado em Papéis ou Funções)**: as permissões de acesso são associadas aos cargos funcionais ou papéis desempenhados pelos colaboradores dentro da organização, e não aos indivíduos isolados. Cria-se o papel de "Escrivão", o papel de "Perito Criminal" e o papel de "Delegado". Os usuários são alocados aos papéis conforme suas funções laborais. É o modelo mais adotado na administração pública moderna por simplificar a gestão de pessoal e a rotatividade de servidores.

## Classificação de Dados e Governança Corporativa

A classificação de dados é o procedimento metodológico de identificar, rotular e categorizar os ativos de informação de acordo com sua sensibilidade, relevância estratégica e potencial de dano em caso de vazamento ou destruição não autorizada.

Essa classificação é preconizada por normas internacionais de governança, como a ABNT NBR ISO/IEC 27001, e por leis de proteção de dados, como a Lei Geral de Proteção de Dados Pessoais (LGPD - Lei nº 13.709/2018).

O objetivo central da classificação é dosar de maneira proporcional e racional os investimentos em segurança: seria inviável aplicar barreiras caras e criptografia quântica em arquivos de circulação pública, assim como seria imprudente armazenar investigações sigilosas em pastas compartilhadas sem senhas.

```mermaid Pirâmide de sensibilidade na classificação de dados
flowchart TD
    P1[NÍVEL 4: RESTRITO / ULTRASSECRETO - Dano Crítico e Irreparável] --> P2[NÍVEL 3: CONFIDENCIAL - Dano Grave Operacional e Financeiro]
    P2 --> P3[NÍVEL 2: INTERNO - Prejuízo Moderado à Rotina Administrativa]
    P3 --> P4[NÍVEL 1: PÚBLICO - Circulação Livre e Sem Restrições]
```

### A Escala Canônica de Classificação de Dados

No contexto corporativo e governamental, a literatura padroniza quatro níveis sucessivos de classificação de dados:

- **Nível 1: Público**: informações cuja divulgação é livre e autorizada a qualquer cidadão ou colaborador externo, sem ocasionar nenhum prejuízo à instituição. A prioridade de segurança foca na preservação da integridade e disponibilidade das páginas. Exemplos: editais de concurso publicados no Diário Oficial, notícias no portal institucional e comunicados de utilidade pública da Defesa Civil.
- **Nível 2: Interno**: dados destinados exclusivamente ao corpo funcional e colaboradores da entidade. O vazamento acidental dessas informações gera impacto operacional moderado, sem acarretar danos patrimoniais severos nem quebra de sigilo legal. Exemplos: manuais de procedimentos internos, escalas de plantão ordinárias, listas de ramais telefônicos e atas de reuniões operacionais.
- **Nível 3: Confidencial**: ativos que abrigam dados pessoais sensíveis, registros comerciais ou documentos cuja divulgação indevida causaria prejuízos financeiros substanciais, litígios judiciais ou arranhões severos à reputação institucional. O acesso requer autenticação rigorosa e políticas de necessidade de conhecer (need-to-know). Exemplos: prontuários médicos de policiais acidentados, dados contábeis de compras governamentais e depoimentos colhidos em inquéritos policiais.
- **Nível 4: Restrito (ou Ultrassecreto)**: o nível mais elevado de proteção na hierarquia institucional. Engloba dados críticos cuja quebra de sigilo causaria prejuízos irreparáveis, perigo iminente à segurança nacional ou risco concreto à integridade física de agentes infiltrados e informantes da lei. Demanda segregação física de servidores, chaves criptográficas em módulos HSM (Hardware Security Module) e auditoria contínua de acessos. Exemplos: planos de operações táticas especiais contra o crime organizado, códigos-fonte de sistemas de interceptação telefônica e identidades de testemunhas protegidas.

> [!exemplo]
> Exemplo prático de classificação de dados em órgãos de segurança:
> Em um comando regional da polícia, uma equipe lida com diferentes documentos em uma mesma manhã:
> 1. O cardápio semanal do refeitório do setor: classificado como **Interno**, pois não interessa ao público externo, mas sua visualização inadvertida não traz prejuízos operacionais.
> 2. O balanço de ocorrências atendidas no último feriado: classificado como **Público**, encaminhado à assessoria de imprensa para divulgação social.
> 3. Os laudos toxicológicos de suspeitos sob custódia: classificados como **Confidencial**, guardados em pastas protegidas por senhas para atender às normas da LGPD.
> 4. As rotas de deslocamento e pontos de parada de comboio transportando armamento pesado: classificadas como **Restrito / Secreto**, pois qualquer vazamento coloca em risco a vida das equipes e o patrimônio público.

| Nível de Classificação | Severidade do Dano em Vazamento | Exemplos Típicos na Segurança | Controles de Segurança Recomendados |
|---|---|---|---|
| Público | Inexistente; o dado é aberto | Editais, notícias e notas à imprensa | Integridade de publicação e servidores anti-DDoS |
| Interno | Baixo ou moderado; atrito operacional | Escalas de serviço, circulares internas | Login e senha corporativos, antivírus local |
| Confidencial | Elevado; multas legais e processos | Dados pessoais sensíveis e inquéritos | Criptografia em repouso, MFA e trilhas de log |
| Restrito / Secreto | Catastrófico ou irreversível | Operações de inteligência e informantes | HSM criptográfico, salas-cofre e credenciamento MAC |

> [!resolvido]
> Questão de Concurso: Um perito digital apreendeu um disco rígido durante diligência policial. Ele gerou o hash SHA-256 da mídia e arquivou o código. Posteriormente, produziu uma cópia bit a bit e calculou novo hash, constatando códigos divergentes. Qual o impacto técnico e jurídico desse evento para o processo criminal?
> **Resolução Passo a Passo**:
> 1. O algoritmo SHA-256 é estritamente determinístico: a mesma entrada gera invariavelmente a mesma sequência de 64 dígitos hexadecimais na saída.
> 2. A divergência entre o hash do disco apreendido e o hash da cópia clonada demonstra que houve alteração de bits em algum momento da extração (seja por falha do software forense, leitura corrompida por defeito físico ou manipulação indevida).
> 3. Pelo efeito avalanche, mesmo a alteração de um único byte modifica o código hash final.
> **Conclusão**: O evento comprova a quebra da integridade na cadeia de custódia da evidência digital. A cópia produzida perde sua idoneidade probatória perante a justiça, impossibilitando que seja utilizada como elemento de prova contra o réu.

## Mapa da seção

A tabela resume as três etapas do controle de acesso.

| Etapa | Pergunta | Exemplo |
| --- | --- | --- |
| Identificação | Quem você diz ser? | Informar o nome de usuário |
| Autenticação | Prove que é você | Digitar a senha ou usar a digital |
| Autorização | O que você pode fazer? | Acesso de leitura a uma pasta |

### Para fixar

- A ordem do controle de acesso é identificação, autenticação e autorização.
- Identificar é declarar quem é; autenticar é provar; autorizar é definir permissões.
- No controle discricionário, o dono do recurso decide quem acessa.
- No controle obrigatório, o sistema decide com base em rótulos de sigilo.
- No controle por papéis, as permissões dependem da função exercida.
- A classificação da informação define o nível de proteção de cada dado.