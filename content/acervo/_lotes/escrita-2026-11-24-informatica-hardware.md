# Relatório de escrita — Informática · Hardware

Autor: AGENTE-ESCRITA-06 · Data: 2026-11-24 · Tema: `informatica/hardware` (8 itens: 7 NOVA e 1 FIXACAO)

## Seções

| Seção | Status | Palavras / referência | Visuais | Quadros | Cobertura | Importância | Validador |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hardware-conceitos-bases | PRONTO_PARA_REVISAO | 2.351 / 4.030 (58%) | 10 | 10 | 0,54 | MEDIA (48) | 0 erro, 1 aviso |
| unidades-medida-informacao | PRONTO_PARA_REVISAO | 1.632 / 1.920 (85%) | 7 | 6 | 0,62 | MEDIA (52) | 0 erro, 0 aviso |
| perifericos-entrada-saida | PRONTO_PARA_REVISAO | 4.260 / 8.510 (50%) | 12 | 16 | 0,70 | MEDIA (59) | 0 erro, 0 aviso |
| perifericos-instalacao | só a Fixação (RASCUNHO) | 1.041 / 1.350 (77%) | 6 | 1 | sem medida | ALTA (99) | **9 erros** |
| placa-mae-bios-barramentos | PRONTO_PARA_REVISAO | 3.722 / 7.440 (50%) | 14 | 14 | 0,70 | ALTA (69) | 0 erro, 0 aviso |
| processador | PRONTO_PARA_REVISAO | 3.023 / 6.010 (50%) | 9 | 11 | 0,62 | MEDIA (59) | 0 erro, 0 aviso |
| memorias | PRONTO_PARA_REVISAO | 3.733 / 7.460 (50%) | 11 | 14 | 0,66 | MEDIA (48) | 0 erro, 0 aviso |
| armazenamento-secundario | PRONTO_PARA_REVISAO | 3.262 / 6.270 (52%) | 12 | 12 | 0,63 | MEDIA (48) | 0 erro, 0 aviso |

`check_citations.py`: 0 artigos inexistentes nas oito.

Várias seções ficaram no limite inferior da faixa usual (50%). O texto-fonte tem muitas questões comentadas, anedotas e repetições, que entram na referência.

Aviso restante: cobertura 0,54 em hardware-conceitos-bases. Os termos ausentes são, na maioria, números e palavras dos exemplos do material-base, que não foram reaproveitados.

## PENDÊNCIAS para o revisor

1. **perifericos-instalacao não passa no validador.** A fila a trata como FIXACAO (status APROVADO), então o `.md` não foi tocado.
   - 8 erros do `.md`: `objetivo` vazio; marcas `[COSTURA: ...]`; abertura com 11 palavras; falta o quadro de objetivos; a última parte não é "Mapa da seção"; só 1 parte de conteúdo; Mapa sem tabela ou esquema; 1 quadro de destaque (mínimo 2).
   - 1 erro da Fixação: "3 inéditas havendo 173 questões no banco". As candidatas dessa exportação são quase todas de navegadores; não encontrei nenhuma sobre instalação de periféricos, e o validador não aceita questão de fora das candidatas. Há questões úteis em outras seções (`tec_2647480`, driver; `tec_2017769`, Plug and Play; `tec_1226308`, drivers).
   - Decisão pedida: devolver como CORRECAO e reclassificar as questões do trecho `informatica/c01/s01` (ou marcar a Fixação como migrada).
   - Ao corrigir o texto: USB4 já tem versão de 80 Gbps (a tabela diz "até 40"); a definição de periférico como dispositivo "externo à placa-mãe/CPU" difere da seção perifericos-entrada-saida, que admite periféricos internos; há legendas "Tabela N: Descrição operacional." sem sentido.
2. **Repetições entre seções:** classificação de periféricos (perifericos-entrada-saida e perifericos-instalacao); drivers, Plug and Play e Gerenciador de Dispositivos (perifericos-instalacao e a parte "Instalar e configurar componentes" de placa-mae-bios-barramentos, que cobre o item de edital 5.5 indicado na ficha); memória virtual e hierarquia (memorias e armazenamento-secundario, como no material-base); CMOS e BIOS (placa-mãe e memórias, de forma breve). Barramentos antigos ficaram em tabela, pois o mapa do edital os considera de incidência baixíssima.
3. **ABNT × ABNT2:** ensinei a marca cobrada em prova (a tecla AltGr no ABNT2; as duas têm Ç). Abri apenas os resultados de busca das páginas de layout da Microsoft, sem comparar tecla a tecla.
4. **Sem `_temas.json` a mudar:** não proponho dividir nem juntar seções.

## Fixação

| Seção | Questões | Banco por banca | Inéditas novas |
| --- | --- | --- | --- |
| hardware-conceitos-bases | 4 | 3 AOCP + 1 Quadrix | 0 |
| unidades-medida-informacao | 5 | 4 AOCP + 1 Cebraspe | 0 |
| perifericos-entrada-saida | 7 | 7 AOCP | 0 |
| perifericos-instalacao | 3 | 0 | 3 |
| placa-mae-bios-barramentos | 5 | 5 AOCP | 0 |
| processador | 5 | 5 AOCP | 0 |
| memorias | 5 | 5 AOCP | 0 |
| armazenamento-secundario | 5 | 5 AOCP | 0 |

Para ter candidatas suficientes, exportei com `--max` igual ao total do banco de cada trecho.

Descartes registrados:

- `tec_555813` (hardware): o gabarito aceita "decodificação" para armazenar caracteres.
- `tec_2921046` (armazenamento): o gabarito dá a memória flash como ideal para dados críticos de longo prazo.
- `tec_347367` (armazenamento): o gabarito trata SATA como tipo de disco rígido.

## Erros e desatualizações do material-base

- Intel 4004 atribuído à IBM, com clock de 108 kHz (é da Intel; a frequência usual citada é de cerca de 740 kHz, que não incluí no texto).
- Palavra de 32 e 64 bits explicada como "números de até 2³² bytes".
- PCI Express 4.0 apresentado como a versão mais recente (há 5.0 e 6.0 publicadas).
- USB com três tipos de transferência (falta o de controle).
- Memória RAM sem DDR5.
- Monitor LED descrito como se os LEDs formassem a imagem; em geral é um LCD com luz de fundo de LEDs.
- AGP citado como o barramento usual de placa de vídeo (substituído pelo PCI Express).
- KB e Kb ensinados como regra fixa, sem a distinção entre kB e KiB.

## Fontes oficiais consultadas

NIST (prefixos binários); relatório do EDVAC (cópia no MIT); Unicode Consortium; Microsoft Learn (layouts de teclado, UEFI no Windows 11, arquivo de paginação, sistemas de arquivos); USB-IF; PCI-SIG; JEDEC; Intel; Arm; SD Association.

**Todas foram lidas só por trechos de resultado de busca**, não pela página inteira.

## Limites da autorrevisão

- **Não fiz as três releituras integrais** dos textos. Revisei durante a redação, com as saídas do validador, e conferi pontualmente contas, gabaritos e alguns dados.
- **Boa parte dos números técnicos vem do meu conhecimento, sem conferência em fonte oficial nesta rodada:** tensões e taxas DDR; tabela de taxas por geração do PCI Express; versões e taxas USB, limite de 127 dispositivos e comprimento de cabo; barramentos ISA, EISA, VLB, PCI, AGP, IDE, SATA, SCSI e SAS; capacidades de CD, DVD, Blu-ray e a velocidade 1x do CD; tempos de acesso da hierarquia; tecnologias de impressora e monitor; atalhos e caminhos do Windows (Win + P, `msinfo32`, ferramentas de memória e de desfragmentação). O revisor deve priorizar esses pontos nas seções placa-mãe (importância ALTA), memórias e armazenamento.
- As três inéditas de perifericos-instalacao não tiveram conferência em página oficial além do trecho de busca sobre reverter driver.
