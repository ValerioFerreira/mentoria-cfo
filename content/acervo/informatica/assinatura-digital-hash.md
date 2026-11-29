---
id: "informatica/assinatura-digital-hash"
titulo: "Assinatura digital e funções hash"
objetivo: "Explicar como a assinatura digital e as funções hash garantem autoria e integridade de documentos e provas digitais."
materias: ["informatica"]
base: [{"aula": "informatica/a02", "paginas": "44-51"}]
edital: ["geral:3.5", "pcpe:3.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-57"
fontes: ["ISO/IEC 27001: Tecnologia da Informação - Sistemas de Gestão da Segurança da Informação. ABNT, 2013.", "NIST FIPS PUB 180-4: Secure Hash Standard (SHS).", "Stallings, William. Criptografia e Segurança de Redes: Princípios e Práticas. 6ª Edição."]
notas: ""
costura: "feita"
origem: [{"trecho": "informatica/a02/s05", "partes": ["Assinatura Digital e a Proteção Documental", "Algoritmos de Hash (Funções de Resumo Criptográfico)", "Comparativo dos Principais Algoritmos de Hash", "O Papel do Hash na Perícia Forense Digital: A Cadeia de Custódia"]}]
blocos: [{"titulo": "Assinatura Digital e a Proteção Documental", "trecho": "informatica/a02/s05"}, {"titulo": "Algoritmos de Hash (Funções de Resumo Criptográfico)", "trecho": "informatica/a02/s05"}, {"titulo": "Comparativo dos Principais Algoritmos de Hash", "trecho": "informatica/a02/s05"}, {"titulo": "O Papel do Hash na Perícia Forense Digital: A Cadeia de Custódia", "trecho": "informatica/a02/s05"}]
---
Um laudo enviado por meio eletrônico precisa provar duas coisas: quem o assinou e que ninguém o alterou no caminho. A assinatura digital e as funções hash resolvem esses dois problemas com criptografia. Nas provas, as perguntas giram em torno de qual chave assina, qual chave verifica, que princípios a assinatura garante e por que algoritmos antigos de hash deixaram de ser seguros.

> [!objetivos]
> - Descrever as etapas de criação e de verificação da assinatura digital.
> - Distinguir os princípios que a assinatura garante daquele que ela não garante.
> - Reconhecer as propriedades de uma função hash e comparar MD5, SHA-1 e SHA-256.
> - Explicar o papel do hash na cadeia de custódia de provas digitais.
## Assinatura Digital e a Proteção Documental

A assinatura digital (referenciada historicamente em manuais sob a expressão ssinatura Digital por supressão de capitular) é um mecanismo criptográfico que associa uma entidade a um documento digital. Essa tecnologia confere aos arquivos eletrônicos a mesma validade jurídica e probatória de uma assinatura de próprio punho em papel físico.

Em termos práticos, a assinatura manual sobre o papel apresenta vulnerabilidades notórias. Ela pode ser imitada por falsários habilidosos e o papel pode sofrer raspagens ou extravios físicos. Já a assinatura digital apoia-se em relações matemáticas intransponíveis, tornando qualquer alteração posterior no documento imediatamente detectável.

A assinatura digital fundamenta-se na combinação indissociável de duas tecnologias distintas:
1. Uma **função hash criptográfica** (resumo da mensagem).
2. O algoritmo de **criptografia assimétrica** de chaves públicas.

```mermaid Dinâmica da geração e verificação da assinatura digital
flowchart TD
    subgraph Emissão [Etapa 1: O Emissor Assina o Arquivo]
        DOC1[Documento Original em Texto Claro] --> HASH1[Função Hash: Gera Resumo Digital]
        HASH1 --> CIFRA[Cifra com a Chave Privada do Emissor]
        CIFRA --> ASSINATURA[Assinatura Digital Criada]
    end
    
    subgraph Recepção [Etapa 2: O Destinatário Valida a Assinatura]
        DOC1 --> HASH2[Recalcula Hash do Documento Recebido]
        ASSINATURA --> DECIFRA[Decifra com a Chave Pública do Emissor]
        DECIFRA --> HASH_ORIG[Hash Original Recuperado]
        HASH2 --> COMPARA{Os dois Hashes são idênticos?}
        HASH_ORIG --> COMPARA
        COMPARA -->|Sim| VALIDO[Válido: Autêntico, Íntegro e Não Repudiável]
        COMPARA -->|Não| INVALIDO[Inválido: Documento Adulterado ou Falsificado]
    end
```

### O que a Assinatura Digital Garante?

A aplicação da assinatura digital sobre um documento eletrônico assegura simultaneamente três propriedades basilares da segurança da informação:

- **Autenticidade**: comprova com certeza técnica quem gerou e assinou o arquivo. Como a assinatura foi concebida por meio da chave privada do signatário, somente o titular legítimo daquela chave exclusiva poderia tê-la produzido.
- **Integridade**: atesta que o arquivo não sofreu nenhuma modificação, supressão, acréscimo ou corrupção de dados desde o instante exato em que foi assinado. Se um invasor alterar um único espaço ou ponto no texto original, o cálculo do novo hash falhará.
- **Irretratabilidade (Não Repúdio)**: impede que o signatário negue judicialmente a autoria do documento perante tribunais ou órgãos fiscalizadores. A associação da chave privada exclusiva à integridade do conteúdo gera presunção jurídica plena de veracidade.

> [!pegadinha]
> A assinatura digital **NÃO garante confidencialidade**! O documento original continua trafegando em texto perfeitamente claro e legível para qualquer pessoa que abra o arquivo. Caso a organização deseje manter sigilo sobre o teor do documento, é mandatório aplicar uma camada adicional de cifragem simétrica ou assimétrica sobre o arquivo assinado.

| Propriedade de Segurança | Assegurada pela Assinatura Digital? | Justificativa Técnica |
|---|---|---|
| Autenticidade | Sim | Garantida pelo uso da chave privada exclusiva do signatário |
| Integridade | Sim | Garantida pela comparação rigorosa do resumo hash do arquivo |
| Irretratabilidade | Sim | Autenticidade aliada à integridade impede a negação do ato |
| Confidencialidade | **NÃO** | O arquivo original permanece legível; não é encriptado pela assinatura |

## Algoritmos de Hash (Funções de Resumo Criptográfico)

A função hash, frequentemente denominada na literatura técnica como função de resumo, função de dispersão criptográfica ou função módulo, é um algoritmo matemático puramente determinístico. Esse algoritmo recebe como entrada uma quantidade arbitrária de dados e a converte em uma sequência alfanumérica de comprimento fixo.

A analogia clássica para visualizar uma função de resumo reside na operação de resto de divisão inteira. Ao dividir qualquer número por 10, o resto será invariavelmente um único dígito decimal de 0 a 9. O número original pode ter cinco dígitos ou cem dígitos, mas o resto terá sempre o mesmo tamanho. As funções de dispersão modernas atuam como operadores matemáticos complexos que geram resumos digitais únicos para cada bloco de dados.

```mermaid Comportamento fundamental da função hash
flowchart LR
    ENT1[Palavra curta: 'sol'] --> HASH[Algoritmo Hash SHA-256]
    ENT2[Livro inteiro de 500 páginas] --> HASH
    ENT3[Arquivo de vídeo de 10 Gigabytes] --> HASH
    HASH --> SAI[Saída padronizada de EXATAMENTE 256 bits]
```

### Propriedades Matemáticas Essenciais das Funções Hash

Para que um algoritmo de hash seja qualificado como criptograficamente seguro, ele deve satisfazer a cinco propriedades mandatórias:

1. **Comprimento de Saída Fixo**: a saída gerada possui sempre a mesma quantidade exata de bits, independentemente do volume do arquivo de entrada. O algoritmo SHA-256 produzirá rigorosamente 256 bits (32 bytes em representação hexadecimal de 64 caracteres), seja para a palavra "sim", seja para o banco de dados completo do Instituto de Identificação.
2. **Unidirecionalidade (One-Way)**: é trivial e rápido calcular o hash a partir do dado original. No entanto, é computacionalmente impossível fazer o caminho inverso, isto é, reconstituir o texto original partindo exclusivamente do código hash conhecido.
3. **Determinismo Absoluto**: a mesma entrada fornecida ao mesmo algoritmo sempre gerará rigorosamente a mesma sequência de saída, em qualquer computador do planeta.
4. **Efeito Avalanche**: a alteração microscópica de um único bit ou caractere no arquivo original altera completamente a saída gerada. Uma vírgula removida em um processo criminal de 500 páginas modifica mais de 50% dos caracteres hexadecimais do código hash final.
5. **Resistência a Colisões**: deve ser computacionalmente inviável encontrar duas entradas diferentes que produzam exatamente o mesmo código de hash na saída.

> [!bizu]
> Guarde o conceito técnico de colisão: ocorre colisão criptográfica quando duas entradas distintas produzem a mesma saída hash. Como o conjunto de entradas possíveis é infinito e o conjunto de saídas é finito (por exemplo, 2 elevado a 256 combinações no SHA-256), colisões existem no plano teórico pelo Princípio da Casa dos Pombos. Contudo, em cifras modernas, o espaço combinatório é tão gigantesco que encontrar colisões por tentativa prática é impossível.

| Propriedade Técnica | Definição Operacional | Importância Prática |
|---|---|---|
| Comprimento Fixo | Saída com tamanho padronizado em bits | Viabiliza armazenamento padronizado de resumos |
| Unidirecionalidade | Sentido único: entrada gera hash, hash não volta | Permite guardar resumos de senhas sem expor texto puro |
| Determinismo | Mesma entrada gera rigorosamente o mesmo resultado | Permite conferir integridade em diferentes sistemas |
| Efeito Avalanche | Variação mínima na entrada altera a saída por completo | Denuncia qualquer adulteração sutil de documentos |
| Resistência Fraca | Dado x, é inviável achar y diferente tal que hash(x) = hash(y) | Protege contra substituição de documento assinado |
| Resistência Forte | É inviável achar qualquer par arbitrário x e y com hash igual | Protege contra forjamento prévio de arquivos pelo autor |

### Aplicação das Funções Hash no Armazenamento de Senhas

As diretrizes modernas de engenharia de software proíbem categoricamente o armazenamento de senhas em texto puro dentro de bancos de dados corporativos. Se o servidor for invadido, todas as senhas dos policiais seriam imediatamente expostas aos criminosos.

Para solucionar essa fragilidade, os sistemas operacionais armazenam apenas o hash criptográfico das senhas:

1. Durante o cadastro do usuário, o sistema calcula o hash da senha digitada e grava exclusivamente o resumo na tabela.
2. No momento do login, o usuário digita sua credencial. O sistema calcula o hash da senha fornecida na hora e compara o resultado com o resumo previamente guardado no banco.
3. Se os dois códigos coincidirem perfeitamente, o acesso é liberado com sucesso.

Para evitar que invasores utilizem tabelas pré-computadas de senhas comuns (as chamadas tabelas rainbow tables), os desenvolvedores combinam o hash com o mecanismo de salgamento (salt). O sal consiste em uma sequência aleatória de caracteres concatenada à senha antes do cálculo do resumo, tornando cada hash único mesmo entre usuários que tenham escolhido a mesma senha.

```mermaid Armazenamento seguro de senhas com função hash e sal
flowchart TD
    SENHA[Senha do Usuário: 'P@trolha2026'] --> CONCAT[Concatenação com Sal Aleatório]
    SALT[Sal Criptográfico Único: 'x7K9#mQ'] --> CONCAT
    CONCAT --> HASH[Função Hash SHA-256]
    HASH --> DB[(Banco de Dados: Sal + Hash)]
```

## Comparativo dos Principais Algoritmos de Hash

A evolução histórica dos algoritmos de dispersão reflete a constante superação de cifras perante o avanço da criptoanálise matemática.

### O Algoritmo MD5 (Message Digest 5)

Projetado por Ronald Rivest em 1991 para substituir o MD4, o MD5 opera gerando saídas de tamanho fixo de 128 bits (16 bytes, representados por 32 dígitos hexadecimais).

Durante muitos anos, o MD5 foi a cifra de resumo mais popular da indústria, sendo empregado em checagens de download e autenticação de mensagens. Contudo, em 2004, pesquisadores demonstraram falhas estruturais graves no algoritmo, viabilizando a geração prática de colisões completas em computadores convencionais em fração de segundos.

Em razão dessas vulnerabilidades cabais, o MD5 é classificado pelas normas internacionais como criptograficamente quebrado. Seu uso é expressamente proibido em assinaturas digitais, certificados eletrônicos e controle de senhas. Ele sobrevive apenas como soma de verificação simples (checksum) para detecção de corrupções acidentais em downloads de arquivos não críticos.

### A Família SHA (Secure Hash Algorithm)

Concebida pelo National Institute of Standards and Technology (NIST) em parceria com a National Security Agency (NSA), a família SHA engloba quatro gerações sucessivas de algoritmos:

- **SHA-0**: versão embrionária publicada em 1993, rapidamente recolhida pela NSA devido a uma falha primária de projeto.
- **SHA-1**: lançado em 1995 com saída de 160 bits (20 bytes, 40 caracteres hexadecimais). Tornou-se o padrão obrigatório na internet por mais de duas décadas. Contudo, fragilidades teóricas acumularam-se até que, em 2017, engenheiros do Google e do instituto CWI Amsterdam divulgaram o ataque SHAttered, gerando dois arquivos em formato PDF com teores visuais distintos que produziam exatamente o mesmo hash SHA-1. O SHA-1 é considerado obsoleto e encontra-se banido de navegadores modernos e sistemas de certificação digital.
- **SHA-2**: família de algoritmos modernos e altamente seguros lançada em 2001. Compreende variantes dimensionadas pelo tamanho de saída: SHA-224, SHA-256, SHA-384 e SHA-512 bits. O **SHA-256** é o algoritmo de maior relevância prática no mundo hoje. Ele opera sobre blocos de 512 bits e produz um resumo inexpugnável de 256 bits (64 dígitos hexadecimais). É o motor matemático da rede Bitcoin, dos certificados ICP-Brasil e das conexões bancárias HTTPS.
- **SHA-3**: padrão mais recente ratificado pelo NIST em 2015 (FIPS PUB 202), baseado no algoritmo Keccak. Diferente das famílias MD5, SHA-1 e SHA-2 (que utilizam a arquitetura estrutural de Merkle-Damgård), o SHA-3 apoia-se em uma construção matemática inovadora denominada construção esponja (sponge construction). Oferece saídas de 224, 256, 384 e 512 bits com altíssima resiliência contra ataques de extensão de comprimento.

| Algoritmo de Hash | Tamanho do Resumo | Caracteres Hexa | Ano de Criação | Status de Segurança Atual |
|---|---|---|---|---|
| MD5 | 128 bits (16 bytes) | 32 dígitos | 1991 | **Quebrado e Inseguro**; colisões práticas comprovadas |
| SHA-1 | 160 bits (20 bytes) | 40 dígitos | 1995 | **Obsoleto e Descontinuado**; vulnerável ao ataque SHAttered |
| SHA-256 (SHA-2) | 256 bits (32 bytes) | 64 dígitos | 2001 | **Altamente Seguro**; padrão mundial em produção ativa |
| SHA-512 (SHA-2) | 512 bits (64 bytes) | 128 dígitos | 2001 | **Altamente Seguro**; máxima solidez para sistemas críticos |
| SHA-3 (Keccak) | 256 a 512 bits | Variável | 2015 | **Altamente Seguro**; arquitetura esponja de vanguarda |

> [!atencao]
> As bancas examinadoras gostam de explorar o tamanho das saídas dos algoritmos em bits e bytes. Memorize a correspondência fundamental:
> - MD5: 128 bits = 16 bytes = 32 caracteres hexadecimais.
> - SHA-1: 160 bits = 20 bytes = 40 caracteres hexadecimais.
> - SHA-256: 256 bits = 32 bytes = 64 caracteres hexadecimais.
> - SHA-512: 512 bits = 64 bytes = 128 caracteres hexadecimais.

## O Papel do Hash na Perícia Forense Digital: A Cadeia de Custódia

A atuação das polícias judiciárias e dos órgãos de perícia oficial assenta-se no instituto processual da cadeia de custódia das provas materiais. A cadeia de custódia abrange a cronologia documentada de coleta, custódia, análise e apresentação dos elementos probatórios em juízo, garantindo que o vestígio periciado não foi adulterado, contaminado ou substituído.

No ambiente computacional, as evidências digitais são voláteis e suscetíveis a manipulações imperceptíveis. A simples inicialização de um computador apreendido altera registros de data e arquivos de paginação do sistema operacional, contaminando a prova.

Para conferir idoneidade incontestável à prova forense, o perito utiliza a função hash em três etapas cruciais:

1. **Geração do Hash da Evidência Bruta**: imediatamente após a apreensão e isolamento físico do dispositivo (disco rígido, pendrive ou aparelho celular), o perito conecta a mídia a um bloqueador de gravação de hardware e extrai o código hash SHA-256 de todo o disco físico. O código gerado é lavrado formalmente no termo de apreensão.
2. **Duplicação Forense (Cópia Bit a Bit)**: peritos jamais trabalham diretamente sobre a mídia original apreendida. Eles realizam uma clonagem espelhada exata de todos os setores do disco, gerando uma imagem forense bit a bit. Em seguida, calcula-se o hash da cópia produzida. Se o hash da imagem coincidir perfeitamente com o hash do dispositivo original, fica tecnicamente comprovado que a cópia é um clone exato do original.
3. **Validação Perante o Poder Judiciário**: durante o julgamento criminal, as defesas técnicas podem auditar a prova. Ao recalcularem o hash da imagem sob análise pericial, a confirmação do mesmo código afasta qualquer alegação de enxertia ou modificação fraudulenta de provas pelos peritos policiais.

> [!bizu]
> Em computação forense, lembre-se:
> - Hashes rigorosamente iguais provam a identidade e integridade de duas mídias distintas.
> - A alteração de um único bit no disco durante a manipulação altera o código hash final, anulando a validade jurídica da evidência periciada.

## Mapa da seção

A tabela reúne o papel de cada elemento.

| Elemento | O que faz | Ponto cobrado |
| --- | --- | --- |
| Hash | Resume a mensagem em tamanho fixo, sem volta | Muda por completo com um bit alterado |
| Assinatura | Hash cifrado com a chave privada do emissor | Garante autenticidade, integridade e não repúdio |
| Verificação | Usa a chave pública do emissor | Compara o hash recebido com o recalculado |
| MD5 e SHA-1 | Algoritmos antigos | Vulneráveis a colisões |
| SHA-256 | Família SHA-2 | Padrão seguro atual |
| Cadeia de custódia | Hash da mídia e da cópia | Prova que a cópia é idêntica |

### Para fixar

- A assinatura digital cifra o resumo hash do documento com a chave privada do emissor.
- Quem verifica usa a chave pública do emissor e compara o hash recebido com o recalculado.
- A assinatura garante autenticidade, integridade e não repúdio, mas não garante confidencialidade.
- O hash tem tamanho fixo, é determinístico e não permite reconstruir a mensagem.
- Alterar um único bit da entrada muda completamente o hash, o chamado efeito avalanche.
- MD5 e SHA-1 são considerados inseguros por colisões; SHA-256 é o padrão atual.
- Na perícia, hashes iguais da mídia original e da cópia provam que a cópia é idêntica.