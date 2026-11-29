---
id: "informatica/hardware-conceitos-bases"
titulo: "Hardware: conceitos, arquitetura e conversão de bases"
objetivo: "Distinguir hardware e software, explicar a arquitetura de Von Neumann e converter números entre as bases binária, octal, decimal e hexadecimal."
materias: ["informatica"]
base: [{"aula": "informatica/a14", "paginas": "3-13"}]
edital: []
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-06"
fontes: ["John von Neumann, First Draft of a Report on the EDVAC (1945) — https://web.mit.edu/sts.035/www/PDFs/edvac.pdf — consultado em 2026-11-24 (trechos de busca)", "NIST, Prefixes for binary multiples — https://physics.nist.gov/cuu/Units/binary.html — consultado em 2026-11-24 (trechos de busca)"]
notas: "Aviso de cobertura (0,54): os termos ausentes são sobretudo números e palavras dos exemplos do material-base, que não foram reaproveitados. Tamanho em 58% da referência, que inclui questões comentadas."
---

Computador é a máquina que recebe dados, processa esses dados segundo instruções e devolve resultados. Para funcionar, ele combina uma parte física e uma parte lógica, organizadas segundo um modelo criado na década de 1940 e usado até hoje.

Nas provas, o assunto aparece em três frentes: a diferença entre hardware e software, os componentes da arquitetura clássica e, com menor frequência, a conversão de números entre bases. São pontos de resposta rápida, desde que os conceitos estejam firmes.

> [!objetivos]
> - Distinguir hardware, software, firmware e peopleware.
> - Descrever o ciclo de entrada, processamento, saída e armazenamento.
> - Identificar os componentes da arquitetura de Von Neumann e o papel de cada um.
> - Converter números entre as bases binária, octal, decimal e hexadecimal.

## O que compõe um sistema computacional

**Sistema computacional** é o conjunto de partes que trabalham juntas para transformar dados em informação útil. **Dado** é o registro bruto, como uma lista de horários de chamadas. **Informação** é o dado já tratado e com significado, como o horário de pico das chamadas no mês.

Os termos a seguir separam esse conjunto conforme a natureza de cada parte.

| Termo | O que é | Exemplos |
| --- | --- | --- |
| Hardware | Parte física, que se pode tocar | Processador, memória, teclado, monitor, cabos |
| Software | Parte lógica: programas e instruções | Sistema operacional, editor de texto, navegador |
| Firmware | Programa gravado no próprio equipamento | BIOS ou UEFI, programa interno da impressora |
| Peopleware | Pessoas que usam ou operam o sistema | Usuário, técnico, programador, analista |

### Hardware

**Hardware** abrange todos os componentes físicos: os que ficam dentro do gabinete, como placa-mãe, processador, memória e disco, e os ligados por fora, como teclado, mouse, monitor e impressora. Um *pendrive*, uma placa de vídeo e o ventilador que resfria o processador também são hardware.

O termo vale para qualquer equipamento com processamento. Um celular, o painel de uma viatura e um monitor de sinais vitais têm hardware, mesmo sem a aparência de um computador de mesa.

### Software

**Software** é o conjunto de instruções que o hardware executa. Ele não tem forma física: o que se toca é o meio em que está guardado. Um disco com um instalador é hardware; o programa gravado nele é software.

Costuma-se dividir o software em dois grupos principais:

- **Software básico ou de sistema**: faz a máquina funcionar e administra os recursos. O sistema operacional (Windows, Linux, Android) é o principal exemplo.
- **Software aplicativo**: atende a uma tarefa do usuário, como redigir um relatório, calcular uma planilha ou navegar na *web*.

### Firmware e peopleware

**Firmware** é software gravado em memória não volátil do próprio dispositivo, isto é, em uma memória que não se apaga sem energia. Ele controla o funcionamento mais básico daquele equipamento. A BIOS da placa-mãe e o programa interno de um roteador são exemplos. Pode ser atualizado, mas não é trocado pelo usuário no dia a dia como um aplicativo comum.

**Peopleware** designa o elemento humano do sistema. Em algumas questões aparecem ainda termos de aparência semelhante, como *netware*, que se refere a recursos de rede e não à parte física.

> [!pegadinha] O programa dentro do equipamento
> O sistema operacional continua sendo **software**, mesmo instalado de fábrica. A BIOS também é software (um firmware), ainda que esteja gravada em um circuito da placa-mãe. O circuito é hardware; as instruções gravadas nele não são.

Um exemplo: a supervisora Júlia lista um notebook, uma impressora, um *pendrive*, o Windows, um editor de planilhas e um antivírus. São três itens de hardware (os três equipamentos) e três de software (os três programas).

## O ciclo de processamento

Todo uso do computador segue um ciclo com quatro etapas. Os dados entram, são processados, produzem uma saída e podem ser guardados para depois.

O fluxo abaixo mostra a ordem lógica das etapas e a ida e volta com o armazenamento.

```mermaid Ciclo de processamento de dados
flowchart LR
  E[Entrada] --> P[Processamento]
  P --> S[Saída]
  P <--> A[Armazenamento]
```

Cada etapa tem componentes típicos, resumidos na tabela seguinte.

| Etapa | O que acontece | Componente típico |
| --- | --- | --- |
| Entrada | Dados chegam ao computador | Teclado, mouse, scanner, microfone |
| Processamento | Instruções operam sobre os dados | Processador |
| Saída | Resultado é apresentado | Monitor, impressora, caixa de som |
| Armazenamento | Dados são guardados | Disco rígido, SSD, *pendrive* |

Os dispositivos que ligam o computador ao mundo externo são chamados de **periféricos**. Alguns só enviam dados, outros só recebem, e há os que fazem as duas coisas, como a tela sensível ao toque.

Em um registro de ocorrência, o agente Marcos digita o relato (entrada). O programa organiza os campos e calcula o tempo de atendimento (processamento). A tela mostra o formulário pronto (saída), e o arquivo é salvo no disco (armazenamento).

## Arquitetura de computadores

**Arquitetura de computadores** é a forma como os componentes são organizados e se comunicam. A referência clássica é a **arquitetura de Von Neumann**, descrita pelo matemático John von Neumann em um relatório de 1945 sobre o computador EDVAC.

A ideia central é o **programa armazenado**: as instruções ficam na mesma memória que os dados, ambos em forma binária. Antes disso, mudar a tarefa de certas máquinas exigia religar cabos e ajustar chaves. Com o programa na memória, basta carregar outro.

### Os componentes do modelo

O modelo é apresentado com cinco unidades. A figura mostra como elas se relacionam; as setas cheias indicam o caminho dos dados e as pontilhadas, os sinais de controle.

```svg Cinco unidades do modelo de Von Neumann
<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif">
<rect x="170" y="20" width="260" height="170" rx="10" fill="#f3f5f8" stroke="#0e1b2e"/>
<text x="300" y="42" text-anchor="middle" font-size="14" fill="#0e1b2e">Processador (CPU)</text>
<rect x="200" y="55" width="200" height="50" rx="6" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
<text x="300" y="85" text-anchor="middle" font-size="14" fill="#0e1b2e">Unidade de controle</text>
<rect x="200" y="122" width="200" height="50" rx="6" fill="#ffffff" stroke="#d4301f" stroke-width="2"/>
<text x="300" y="152" text-anchor="middle" font-size="14" fill="#0e1b2e">Unidade lógica e aritmética</text>
<rect x="200" y="250" width="200" height="55" rx="6" fill="#ffffff" stroke="#059669" stroke-width="2"/>
<text x="300" y="283" text-anchor="middle" font-size="14" fill="#0e1b2e">Memória</text>
<rect x="15" y="250" width="130" height="55" rx="6" fill="#ffffff" stroke="#0e1b2e"/>
<text x="80" y="283" text-anchor="middle" font-size="14" fill="#0e1b2e">Entrada</text>
<rect x="455" y="250" width="130" height="55" rx="6" fill="#ffffff" stroke="#0e1b2e"/>
<text x="520" y="283" text-anchor="middle" font-size="14" fill="#0e1b2e">Saída</text>
<path d="M145 277 L196 277" stroke="#0e1b2e" stroke-width="2" fill="none"/>
<path d="M196 277 L186 272 L186 282 Z" fill="#0e1b2e"/>
<path d="M400 277 L451 277" stroke="#0e1b2e" stroke-width="2" fill="none"/>
<path d="M451 277 L441 272 L441 282 Z" fill="#0e1b2e"/>
<path d="M300 195 L300 246" stroke="#0e1b2e" stroke-width="2" fill="none"/>
<path d="M300 246 L295 236 L305 236 Z" fill="#0e1b2e"/>
<path d="M300 195 L295 205 L305 205 Z" fill="#0e1b2e"/>
<path d="M200 80 L80 80 L80 246" stroke="#5b6778" stroke-width="2" stroke-dasharray="6 4" fill="none"/>
<path d="M400 80 L520 80 L520 246" stroke="#5b6778" stroke-width="2" stroke-dasharray="6 4" fill="none"/>
<text x="90" y="72" font-size="12" fill="#5b6778">controle</text>
<text x="452" y="72" font-size="12" fill="#5b6778">controle</text>
</svg>
```

O quadro abaixo diz o que cada unidade faz.

| Unidade | Função |
| --- | --- |
| Unidade de controle (UC) | Busca e interpreta instruções e coordena os demais componentes |
| Unidade lógica e aritmética (ULA) | Executa cálculos e comparações lógicas |
| Memória | Guarda instruções e dados em uso |
| Entrada | Leva dados do meio externo para o computador |
| Saída | Leva resultados do computador para o meio externo |

A unidade de controle e a ULA, junto com pequenas áreas internas de armazenamento chamadas **registradores**, formam a **CPU** (unidade central de processamento), o processador. Por isso alguns autores resumem o modelo em três blocos: processador, memória e entrada/saída. As duas formas descrevem a mesma organização.

> [!pegadinha] Unidade que não existe
> Questões listam os componentes e inserem um intruso, como "unidade criptográfica", "unidade de rede" ou "unidade de impressão". No modelo clássico há controle, lógica e aritmética, memória, entrada e saída.

### Barramentos

As unidades trocam sinais por meio de **barramentos**, conjuntos de vias elétricas compartilhadas. Em uma divisão didática, há três tipos:

- **barramento de dados**: transporta o conteúdo que está sendo lido ou gravado;
- **barramento de endereços**: indica a posição de memória ou o dispositivo desejado;
- **barramento de controle**: leva os sinais de comando, como "ler" ou "escrever".

### Gargalo e arquitetura Harvard

Como instruções e dados ficam na mesma memória e usam o mesmo caminho até o processador, um precisa esperar o outro. Essa limitação é chamada de **gargalo de Von Neumann**. O processador é muito mais rápido que a memória principal e acaba ocioso enquanto aguarda.

A **arquitetura Harvard** separa a memória de instruções da memória de dados, com caminhos próprios, o que permite acessar as duas ao mesmo tempo. Ela é comum em microcontroladores e processadores de sinais. Os processadores atuais dos computadores costumam misturar as duas ideias: a memória principal é única, mas a memória *cache* mais próxima do núcleo é dividida em uma parte para instruções e outra para dados.

A comparação a seguir resume as diferenças.

| Aspecto | Von Neumann | Harvard |
| --- | --- | --- |
| Memória | Única para dados e instruções | Separadas |
| Caminho até o processador | Compartilhado | Um para cada tipo |
| Acesso simultâneo | Não | Sim |
| Uso típico | Computadores de uso geral | Microcontroladores e sinais digitais |

Um atalho: Von Neumann guarda dados e instruções juntos; Harvard os guarda em lugares separados.

## Sistemas de numeração

Os circuitos digitais distinguem com segurança dois estados, representados por 0 e 1. Por isso o computador trabalha na **base binária**. Cada algarismo binário é um **bit**, a menor unidade de informação.

A **base** de um sistema é a quantidade de algarismos diferentes que ele usa. Nenhuma base tem um algarismo único para o próprio valor da base: depois do último símbolo, abre-se uma nova posição.

| Base | Nome | Algarismos |
| --- | --- | --- |
| 2 | Binária | 0 e 1 |
| 8 | Octal | 0 a 7 |
| 10 | Decimal | 0 a 9 |
| 16 | Hexadecimal | 0 a 9 e A a F |

Na base hexadecimal, as letras completam os algarismos: A vale 10, B vale 11, C vale 12, D vale 13, E vale 14 e F vale 15. Octal e hexadecimal servem para escrever números binários longos de forma compacta, como em endereços de memória e códigos de cores.

A tabela de correspondência vale a pena conhecer até o número 15.

| Decimal | Binário | Octal | Hexadecimal |
| --- | --- | --- | --- |
| 0 | 0000 | 0 | 0 |
| 1 | 0001 | 1 | 1 |
| 2 | 0010 | 2 | 2 |
| 5 | 0101 | 5 | 5 |
| 7 | 0111 | 7 | 7 |
| 8 | 1000 | 10 | 8 |
| 9 | 1001 | 11 | 9 |
| 10 | 1010 | 12 | A |
| 12 | 1100 | 14 | C |
| 15 | 1111 | 17 | F |

Para indicar a base, escreve-se um índice ao lado do número: 101₂ é binário e vale cinco, enquanto 101₁₀ é cento e um.

## Conversão entre bases

Os sistemas usados em informática são **posicionais**: o valor de um algarismo depende do lugar que ocupa. No número decimal 358, o 3 vale trezentos porque está na terceira posição:

    358 = 3·10² + 5·10¹ + 8·10⁰ = 300 + 50 + 8

As posições são contadas da direita para a esquerda, começando em zero. Esse número da posição é o **expoente** da potência. No somatório, cada dígito multiplica a base elevada ao seu expoente. A mesma regra vale para qualquer base; muda apenas o número elevado à potência.

O binário 1111111, por exemplo, tem sete dígitos iguais a 1, com expoentes de 0 a 6. A soma 64 + 32 + 16 + 8 + 4 + 2 + 1 é igual a 127, um a menos que a potência seguinte, 128. Esse é um macete útil: uma sequência só de uns vale a próxima potência de 2 menos um.

### De qualquer base para a decimal

Multiplique cada algarismo pela potência da base correspondente à posição e some tudo. Em binário, basta somar as potências de 2 que estão sob um algarismo 1: 1, 2, 4, 8, 16, 32, 64, 128, 256.

> [!resolvido] Binário para decimal
> Converter 1101101₂.
> Pesos, da esquerda para a direita: 64, 32, 16, 8, 4, 2, 1.
> Somam-se os pesos onde há 1: 64 + 32 + 8 + 4 + 1 = **109**.

> [!resolvido] Octal e hexadecimal para decimal
> Octal: 347₈ = 3·8² + 4·8¹ + 7·8⁰ = 192 + 32 + 7 = **231**.
> Hexadecimal: 2F3₁₆ = 2·16² + 15·16¹ + 3·16⁰ = 512 + 240 + 3 = **755**.

### Da decimal para outra base

Divida o número pela base desejada e anote o resto. Repita a divisão com o quociente até ele chegar a zero. O resultado são os restos lidos **do último para o primeiro**.

> [!resolvido] Decimal para binário por divisões
> Converter 77.
> 77 ÷ 2 = 38, resto 1; 38 ÷ 2 = 19, resto 0; 19 ÷ 2 = 9, resto 1; 9 ÷ 2 = 4, resto 1.
> 4 ÷ 2 = 2, resto 0; 2 ÷ 2 = 1, resto 0; 1 ÷ 2 = 0, resto 1.
> Lendo os restos de trás para frente: **1001101₂**. Conferência: 64 + 8 + 4 + 1 = 77.

Para a base binária há um atalho por subtração. Pegue a maior potência de 2 que cabe no número, subtraia e repita com o que sobrar. Coloque 1 nas potências usadas e 0 nas demais. Assim se converte rapidamente o decimal 200, como mostra o exercício.

> [!resolvido] Decimal para binário por potências
> Converter 200.
> 200 − 128 = 72; 72 − 64 = 8; 8 − 8 = 0.
> Foram usados 128, 64 e 8. Na sequência 128, 64, 32, 16, 8, 4, 2, 1, fica **11001000₂**.

> [!resolvido] Decimal para octal e hexadecimal
> Octal de 500: 500 ÷ 8 = 62, resto 4; 62 ÷ 8 = 7, resto 6; 7 ÷ 8 = 0, resto 7. Resultado: **764₈**.
> Hexadecimal de 940: 940 ÷ 16 = 58, resto 12 (C); 58 ÷ 16 = 3, resto 10 (A); 3 ÷ 16 = 0, resto 3. Resultado: **3AC₁₆**.

### Atalho entre binário, octal e hexadecimal

Como 8 = 2³, cada algarismo octal corresponde a **três** bits. Como 16 = 2⁴, cada algarismo hexadecimal corresponde a **quatro** bits. Basta agrupar da direita para a esquerda e completar o último grupo com zeros à esquerda.

> [!resolvido] Conversão por grupos de bits
> Converter 101110110₂.
> Grupos de três: 101 · 110 · 110, que valem 5, 6 e 6. Resultado: **566₈**.
> Grupos de quatro: 0001 · 0111 · 0110, que valem 1, 7 e 6. Resultado: **176₁₆**.
> No sentido inverso, A9₁₆ vira 1010 · 1001, ou **10101001₂**.

O roteiro abaixo ajuda a escolher o método conforme as bases de partida e de chegada.

```mermaid Escolha do método de conversão
flowchart TD
  I[Ver as bases] --> D{Chegada decimal?}
  D -->|Sim| S[Somar potências]
  D -->|Não| O{Partida decimal?}
  O -->|Sim| R[Dividir e ler restos]
  O -->|Não| G[Agrupar bits]
```

### Quantos valores cabem em n bits

Com **n** bits formam-se 2ⁿ combinações diferentes. Começando em zero, o maior número sem sinal é 2ⁿ − 1.

    4 bits: 2⁴ = 16 combinações (0 a 15)
    8 bits: 2⁸ = 256 combinações (0 a 255)

> [!atencao] Combinações e maior valor
> Oito bits permitem **256** valores, mas o maior deles é **255**, porque a contagem começa no zero. Cada bit acrescentado dobra a quantidade de combinações.

> [!pegadinha] Mais base, menos algarismos
> Quanto maior a base, menos algarismos são necessários para o mesmo valor. O decimal 15 exige quatro algarismos em binário (1111), dois em octal (17) e um em hexadecimal (F). Uma alternativa que afirme o contrário está errada.

## Mapa da seção

O quadro reúne os conceitos e as regras de conversão.

| Tema | Regra principal |
| --- | --- |
| Hardware e software | Parte física e parte lógica |
| Firmware | Software gravado no dispositivo |
| Von Neumann | Programa e dados na mesma memória |
| Unidades do modelo | Controle, ULA, memória, entrada e saída |
| Harvard | Memórias separadas de dados e instruções |
| Para decimal | Soma de algarismo vezes potência da base |
| De decimal | Divisões sucessivas, restos de trás para frente |
| Binário, octal, hexadecimal | Grupos de 3 ou de 4 bits |

### Para fixar

- Hardware é a parte física; software é o conjunto de programas e instruções.
- Sistema operacional é software; BIOS é firmware, um software gravado na placa.
- O modelo de Von Neumann usa programa armazenado, com dados e instruções na mesma memória.
- Suas unidades são controle, lógica e aritmética, memória, entrada e saída.
- A CPU reúne unidade de controle, ULA e registradores.
- A base binária usa 0 e 1; a hexadecimal usa 0 a 9 e A a F.
- Na conversão de decimal para outra base, os restos são lidos do último para o primeiro.
- Um algarismo octal equivale a três bits e um hexadecimal, a quatro bits.
- Com n bits há 2ⁿ combinações, e o maior valor sem sinal é 2ⁿ − 1.
