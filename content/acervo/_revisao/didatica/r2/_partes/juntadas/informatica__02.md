### Memória principal: RAM, cache e ROM — `informatica/memorias`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 48 da ficha)
- **Lido**: "O controlador administra essa operação e distribui as gravações entre os blocos" (Flash no dia a dia); "é por isso que reiniciar o aparelho limpa estados temporários" (Buffers e memória de dispositivos)
- **Erros de conteúdo**: Nenhum: os 64 KB de 16 linhas, os 7,8 ns de tempo médio, os 25,6 GB/s do DDR4-3200, a distinção entre DRAM e SRAM e a ordem PROM, EPROM, EEPROM e flash estão corretos.
- **Dúvidas**: Nenhuma quanto às tensões nominais das cinco gerações DDR e às faixas, que a tabela apresenta como típicas e não como limites do padrão.
- **Lacunas**: Em `### Quanto instalar e como conferir` a ferramenta de diagnóstico aparece só pelo nome, sem o comando que a abre; em `### Frequência e latência` não há um par de módulos comparado por taxa e CL, de modo que o aluno não sabe decidir quando os dois números apontam em sentidos opostos.
- **Didática**: A ordem classificação, RAM, cache, ROM e virtual funciona. O peso está na repetição entre seções do tema: cache em níveis volta do texto do processador, CMOS do texto da placa-mãe e flash e SSD voltam no armazenamento; um lembrete de uma frase em cada caso encurtaria a leitura sem perder cobertura.
- **Como eu explicaria**: Em `### Frequência e latência`, resolveria a latência real em nanossegundos para dois módulos: ciclos CL divididos pelo clock, que é metade da taxa em MT/s. Um DDR4-3200 CL16 dá 10 ns e um DDR4-2400 CL12 também dá 10 ns, mas o primeiro transfere mais por segundo. O exemplo transforma duas siglas soltas em uma conta de uma linha.
- **Forma**: Figura da pirâmide legível e texto sem menção a órgão; os traços de ambiente de trabalho são o quadro "Pausa no plantão", a "seção administrativa" e os personagens com função, como "a agente Renata", e o título do quadro pode virar "Pausa no expediente".
- **Fixação**: As 5 notas por alternativa conferem com cada enunciado; não há questão sobre PROM, EPROM e EEPROM, memória virtual ou gerações DDR, embora o banco da seção ofereça `tec_348387` e `tec_3141712`.
- **Fontes**: sem pesquisa: importância média e contas verificáveis pelo próprio texto, limite de uso curto
- **Sugestão de ação**: MANTER

### Memória secundária e dispositivos de armazenamento — `informatica/armazenamento-secundario`
- Nota: 4 · Prioridade: BAIXA · Importância no edital: MÉDIA (nota 48 da ficha)
- **Lido**: "Como não existe fração de disco, arredonda-se para cima" (ROM, R e RW); "o disco virtual não é um aparelho" (Como resolver questões de comparação)
- **Erros de conteúdo**: Nenhum: as quatro faixas e sistemas de arquivos dos cartões SD batem com a SD Association, e a latência de 4,17 ms, os 7,8 MB/s do leitor 52x e os três DVDs para 12 GB fecham.
- **Dúvidas**: Nenhuma sobre capacidades de CD, DVD e Blu-ray, o limite de 4 GB por arquivo no FAT32 e os níveis RAID 0, 1 e 5.
- **Lacunas**: Em `### CD, DVD e Blu-ray` a segunda face do DVD é citada sem números, e o aluno fica sem referência se uma alternativa trouxer os valores de face dupla; em `### Redundância e armazenamento remoto` falta um exemplo numérico de capacidade útil em RAID 0, 1 e 5 com discos iguais.
- **Didática**: Na figura do prato, duas retas do centro à borda destacam uma fatia inteira, enquanto a tabela define setor como divisão de uma trilha; o aluno pode achar que o setor atravessa todas as trilhas. A pirâmide é descrita em `## Hierarquia de memórias` com tabela própria, repetindo a seção de memória principal.
- **Como eu explicaria**: Redesenharia a figura preenchendo apenas o pedaço de uma trilha entre as duas retas, com o rótulo "setor" nesse arco, o anel inteiro marcado como "trilha" e um segundo prato menor ao lado para mostrar o cilindro, que hoje existe só na tabela. Com os três nomes visíveis, o parágrafo sobre tempo de busca e latência passa a apontar para o desenho.
- **Forma**: "o setor de documentação de um setor", em `### Fita magnética`, é resto de substituição automática e precisa virar "o setor de documentação de uma empresa"; o quadro sobre "A seção de perícia" tem cor profissional e aceita um acervo de museu ou de escola.
- **Fixação**: Em `tec_3262174` o comentário diz que a primeira afirmação é "verdadeira para o gabarito", fórmula que soa como ressalva ao aluno e deve virar justificativa direta; as outras 4 conferem, e faltam hierarquia, sistemas de arquivos, RAID e cartões.
- **Fontes**: https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/ — faixas e sistemas de arquivos SD
- **Sugestão de ação**: AJUSTES PONTUAIS

