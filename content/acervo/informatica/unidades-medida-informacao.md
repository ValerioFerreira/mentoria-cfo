---
id: "informatica/unidades-medida-informacao"
titulo: "Unidades de medida da informação"
objetivo: "Converter bits, bytes e seus múltiplos e distinguir as unidades de armazenamento das unidades de velocidade de transmissão."
materias: ["informatica"]
base: [{"aula": "informatica/a14", "paginas": "14-18"}]
edital: ["geral:5.3"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-06"
fontes: ["NIST, Prefixes for binary multiples — https://physics.nist.gov/cuu/Units/binary.html — consultado em 2026-11-24 (trechos de busca)", "Unicode Consortium, FAQ UTF-8, UTF-16, UTF-32 & BOM — https://unicode.org/faq/utf_bom.html — consultado em 2026-11-24 (trechos de busca)"]
notas: "A seção ensina a convenção das provas (KB = 1.024 bytes; prefixos decimais para bits por segundo) e registra a distinção oficial entre kB e KiB."
---

Toda informação guardada ou transmitida por um computador tem um tamanho, medido em bits, bytes e múltiplos. Essas unidades aparecem na capacidade de um disco, no peso de um arquivo e na velocidade da internet.

É um dos pontos mais cobrados de organização de computadores. As questões pedem conversões simples, a ordem de grandeza das unidades e a diferença entre a letra **B** maiúscula e a letra **b** minúscula.

> [!objetivos]
> - Definir bit, byte e a codificação de caracteres.
> - Ordenar os múltiplos do byte e converter valores entre eles.
> - Diferenciar prefixos decimais e binários.
> - Calcular o tempo de transferência de um arquivo.

## Bit, byte e caracteres

### O bit

O **bit** (do inglês *binary digit*, dígito binário) é a menor unidade de informação. Ele assume apenas um de dois valores, 0 ou 1. Nos circuitos, esses valores correspondem a dois estados físicos bem separados, como níveis diferentes de tensão (voltagem) ou orientações magnéticas. Usar apenas dois estados torna os circuitos mais simples e confiáveis.

Um bit sozinho diz muito pouco: sim ou não, ligado ou desligado. Para representar letras e números, os bits são agrupados. Com **n** bits formam-se 2ⁿ combinações.

A tabela mostra como a quantidade de combinações cresce com o número de bits.

| Bits | Combinações | Observação |
| --- | --- | --- |
| 1 | 2 | Um único estado: 0 ou 1 |
| 2 | 4 | 00, 01, 10 e 11 |
| 4 | 16 | Meio byte, chamado *nibble* |
| 8 | 256 | Um byte |
| 16 | 65.536 | Dois bytes |

### O byte

O **byte** é um conjunto ordenado de **8 bits**. É a unidade de referência para medir memórias e arquivos. Em redes, o conjunto de oito bits também é chamado de **octeto**.

Um grupo maior de bits que o processador trata de uma só vez é a **palavra**, cujo tamanho varia com a arquitetura, como 32 ou 64 bits. A palavra não tem tamanho fixo, enquanto o byte, nos computadores atuais, tem oito bits.

### Como um caractere vira bits

O computador só armazena números binários. Para guardar texto, usa uma **tabela de codificação**, que associa cada caractere a um número.

- **ASCII**: padrão clássico que define 128 códigos com 7 bits, entre caracteres visíveis (letras sem acento, algarismos, pontuação) e códigos de controle. Na prática, cada um ocupa um byte.
- **Tabelas estendidas de 8 bits**: aproveitam os 256 valores do byte e acrescentam letras acentuadas, variando conforme o idioma.
- **Unicode**: catálogo que dá um número a caracteres de praticamente todas as escritas, além de símbolos.
- **UTF-8**: forma mais comum de gravar o Unicode, que usa de **1 a 4 bytes** por caractere. Os caracteres do ASCII continuam ocupando um byte.

Veja um caso. A palavra "viatura", seguida de um espaço e do número 7, tem nove caracteres. Em um arquivo de texto simples com um byte por caractere, ocupa 9 bytes. Letras acentuadas gravadas em UTF-8 usam dois bytes cada e aumentam o tamanho.

> [!pegadinha] Um caractere nem sempre é um byte
> A regra "um caractere ocupa um byte" vale para ASCII e para tabelas de 8 bits, e é a resposta usual quando a questão não fala em codificação. Em UTF-8, caracteres acentuados e símbolos ocupam mais de um byte.

## Os múltiplos e a conversão

### A escada das unidades

Para quantidades grandes, usam-se prefixos. Na convenção mais cobrada em provas, cada degrau do byte vale **1.024** vezes o anterior, porque 1.024 = 2¹⁰.

A tabela relaciona cada unidade ao degrau anterior e à potência de 2 correspondente.

| Unidade | Sigla | Equivale a | Em bytes |
| --- | --- | --- | --- |
| Quilobyte | KB | 1.024 bytes | 2¹⁰ |
| Megabyte | MB | 1.024 KB | 2²⁰ |
| Gigabyte | GB | 1.024 MB | 2³⁰ |
| Terabyte | TB | 1.024 GB | 2⁴⁰ |
| Petabyte | PB | 1.024 TB | 2⁵⁰ |
| Exabyte | EB | 1.024 PB | 2⁶⁰ |
| Zettabyte | ZB | 1.024 EB | 2⁷⁰ |
| Yottabyte | YB | 1.024 ZB | 2⁸⁰ |

A ordem crescente é byte, KB, MB, GB, TB, PB, EB, ZB e YB. Alguns valores aparecem com frequência: 1 MB tem 1.048.576 bytes e 1 GB tem 1.073.741.824 bytes.

Para memorizar a sequência **K, M, G, T, P** (quilo ou *kilo*, mega, giga, tera e peta), use uma frase curta de sua escolha, como "Kombi Muito Grande Transporta Pranchas". O byte fica antes de todos.

### Subir ou descer a escada

A regra de conversão depende do sentido:

- para ir a uma unidade **menor** (por exemplo, de GB para MB), **multiplica-se** por 1.024 a cada degrau;
- para ir a uma unidade **maior** (por exemplo, de KB para MB), **divide-se** por 1.024 a cada degrau.

O esquema representa os dois sentidos.

```mermaid Sentido das conversões entre múltiplos
flowchart LR
  T[TB] -->|vezes 1024| G[GB]
  G -->|vezes 1024| M[MB]
  M -->|vezes 1024| K[KB]
  K -->|vezes 1024| B[Bytes]
```

Para o caminho inverso, siga as setas ao contrário e divida.

> [!resolvido] De gigabytes para quilobytes
> Quantos KB há em 5 GB?
> De GB para MB: 5 × 1.024 = 5.120 MB.
> De MB para KB: 5.120 × 1.024 = **5.242.880 KB**.

Do mesmo modo se chega a bits. Em 3 KB há 3 × 1.024 = 3.072 bytes; como cada byte tem 8 bits, são 24.576 bits.

> [!resolvido] Quantos arquivos cabem
> Um *pendrive* de 32 GB receberá fotos de 4 MB cada.
> Capacidade em MB: 32 × 1.024 = 32.768 MB. Dividindo por 4: **8.192 fotos**.
> O cálculo é teórico: na prática, o sistema de arquivos ocupa parte do espaço.

### Prefixos decimais e prefixos binários

No Sistema Internacional de Unidades, **quilo** significa 1.000, **mega** significa um milhão e **giga**, um bilhão. A informática passou a usar os mesmos nomes para potências de 2, o que gera ambiguidade. Para resolvê-la, a Comissão Eletrotécnica Internacional (IEC) criou os prefixos binários.

A comparação abaixo mostra os dois conjuntos.

| Decimal (SI) | Valor | Binário (IEC) | Valor |
| --- | --- | --- | --- |
| kB (*kilobyte*) | 1.000 bytes | KiB (*kibibyte*) | 1.024 bytes |
| MB | 1.000.000 bytes | MiB (mebibyte) | 1.048.576 bytes |
| GB | 10⁹ bytes | GiB (gibibyte) | 2³⁰ bytes |
| TB | 10¹² bytes | TiB (tebibyte) | 2⁴⁰ bytes |

Na prática, convivem dois usos:

- o **Windows** calcula com 1.024, mas escreve KB, MB e GB;
- os **fabricantes de discos** costumam anunciar a capacidade em unidades decimais.

Por isso um disco vendido como 1 TB, com 10¹² bytes, aparece no Windows com cerca de 931 GB. Nada se perdeu: a mesma quantidade de bytes foi dividida por um número maior.

> [!atencao] Qual valor usar na prova
> Salvo indicação em contrário, use **1.024** entre os múltiplos do byte. Se o enunciado mencionar o Sistema Internacional, prefixos decimais ou KiB, siga a definição pedida. Afirmações de que 1 KB vale "sempre e em qualquer contexto" 1.000 bytes estão erradas.

## Armazenamento e velocidade de transmissão

### B maiúsculo e b minúsculo

A sigla **B** indica byte, e **b** indica bit. A diferença é de oito vezes. Os equipamentos de **armazenamento** são medidos em bytes: memória de 16 GB, SSD de 480 GB. As **taxas de transmissão** costumam ser medidas em bits por segundo (bps ou b/s): rede de 1 Gbps, conexão de 300 Mbps.

Nas taxas de transmissão, os prefixos são decimais: 1 kbps (um *kilobit* por segundo) vale 1.000 bits por segundo, 1 Mbps (*megabit*) vale 1.000.000 e 1 Gbps (*gigabit*) vale um bilhão. Muitas questões de provas também tratam 1 Kb como 1.000 bits.

O quadro resume onde cada unidade aparece.

| Situação | Unidade usual | Exemplo |
| --- | --- | --- |
| Capacidade de memória RAM | GB | 8 GB |
| Capacidade de disco | GB ou TB | 2 TB |
| Tamanho de arquivo | KB, MB ou GB | 750 KB |
| Velocidade de internet ou rede | Mbps ou Gbps | 500 Mbps |
| Taxa de cópia exibida pelo sistema | MB/s | 120 MB/s |

> [!pegadinha] A internet de 200 "megas"
> Um plano de 200 Mbps não baixa 200 megabytes por segundo. Dividindo por 8, a taxa máxima é de cerca de **25 MB/s**, antes das perdas normais da rede.

Quando a questão informa apenas "mega" ou "giga", olhe o contexto. Capacidade de armazenamento é dada em bytes; velocidade de enlace de rede é dada em bits por segundo.

### Tempo de transferência

O tempo é o tamanho dividido pela taxa, com as duas grandezas na **mesma base**: ou tudo em bits, ou tudo em bytes.

    tempo = tamanho do arquivo / taxa de transmissão

> [!resolvido] Tempo para baixar um vídeo
> Um vídeo de 600 MB será baixado a 200 Mbps, em condição ideal.
> Converte-se o tamanho para bits: 600 × 8 = 4.800 megabits.
> Divide-se pela taxa: 4.800 / 200 = **24 segundos**.
> A conta é aproximada, pois trata o megabyte e o megabit com o mesmo fator, como se faz nesse tipo de questão.

A sequência abaixo vale para qualquer problema desse tipo.

```mermaid Passos para calcular o tempo de transferência
flowchart TD
  A[Ler tamanho e taxa] --> B[Passar bytes para bits]
  B --> C[Igualar os prefixos]
  C --> D[Dividir tamanho pela taxa]
```

### Unidades que não medem informação

Alguns números do computador não indicam quantidade de dados. A frequência de um processador é medida em **hertz** (GHz), que conta ciclos por segundo. A taxa de atualização de um monitor também usa hertz. A resolução de impressoras e digitalizadores usa **dpi**, pontos por polegada. Uma alternativa que ofereça GHz como medida de capacidade de memória está errada.

## Mapa da seção

A tabela reúne as relações que mais caem.

| Relação | Valor |
| --- | --- |
| Menor unidade | Bit (0 ou 1) |
| 1 byte | 8 bits |
| 1 KB | 1.024 bytes |
| 1 MB | 1.024 KB |
| 1 GB | 1.024 MB |
| 1 TB | 1.024 GB |
| Armazenamento | Bytes (B) |
| Taxa de rede | Bits por segundo (bps) |
| Prefixo binário oficial | KiB, MiB, GiB |

### Para fixar

- O bit é a menor unidade de informação e assume o valor 0 ou 1.
- Um byte reúne 8 bits e representa um caractere nas codificações de 8 bits.
- A ordem crescente é KB, MB, GB, TB, PB, EB, ZB e YB.
- Para descer um degrau, multiplique por 1.024; para subir, divida por 1.024.
- B maiúsculo é byte; b minúsculo é bit.
- Redes são medidas em bits por segundo; arquivos e memórias, em bytes.
- Para obter MB/s a partir de Mbps, divida por 8.
- Os prefixos KiB, MiB e GiB indicam sempre potências de 2.
