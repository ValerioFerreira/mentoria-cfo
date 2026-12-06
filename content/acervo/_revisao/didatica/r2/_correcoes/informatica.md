# Informática — correções pós-auditoria (r2)

## `informatica/extranet-vpn`
- CORRIGIDO [ALTA] WireGuard listado entre as VPNs SSL/TLS (porta TCP 443) — prova: https://www.wireguard.com/protocol/ (verificação fase A) — WireGuard retirado do grupo SSL/TLS, com a ressalva de que usa protocolo próprio (Noise) só sobre UDP.
- CORRIGIDO [ALTA] Confidencialidade: invasor leria "bytes inteligíveis" — prova: https://datatracker.ietf.org/doc/html/rfc4301 (fase A) — "ininteligíveis".

## `informatica/seguranca-conceitos-controles`
- CORRIGIDO [ALTA] Decreto 9.637/2018 tratado como norma vigente da PNSI — prova: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12572.htm (fase A; art. 12, I, revoga o 9.637) — fontes, objetivo, texto (abrangência pelo art. 2º do novo decreto), diagrama e "Para fixar" passam ao Decreto 12.572/2025; quadro [!atencao] com a regra anterior.
- CORRIGIDO [ALTA] Frase espúria "grafada ... como EGURANÇA DA NFORMAÇÃO" (artefato de extração) — prova: o próprio arquivo (campo notas) — frase removida; validador sem mudança (0 erros).

## `informatica/assinatura-digital-hash`
- CORRIGIDO [ALTA] Frase espúria sobre "ssinatura Digital" (capitular cortada na extração) — prova: o próprio arquivo (fase A) — parêntese removido; validador continua com 0 erros e sem aviso de cobertura.

## `informatica/autenticacao`
- CORRIGIDO [ALTA] Frase espúria sobre "UTENTICIDADE" (capitular cortada) — prova: o próprio arquivo (fase A) — parêntese removido; validador com 0 erros.
- PARCIAL [ALTA] Comentário da alternativa B de tec_508384 ("substituições leet melhoram a entropia") — prova: https://pages.nist.gov/800-63-3/sp800-63b.html (fase A: o NIST não contradiz diretamente; só diz que regras de composição levam a escolhas previsíveis) — redação exagerada trocada por nota neutra (substituir caracteres é admitido, mas trocas óbvias acrescentam pouca proteção).

## `informatica/excel-formulas-referencias`
- CORRIGIDO [ALTA] Referência externa a pasta fechada escrita com barra normal (C:/...) — prova: https://support.microsoft.com/pt-br/excel/create-workbook-links (fase A; exemplo oficial ='C:\Reports\[SourceWorkbook.xlsx]Sheet1'!$A$1) — sintaxe, exemplo e linha da tabela passam a usar barra invertida.

## `informatica/excel-versoes`
- CORRIGIDO [ALTA] Funções com nome errado: TEXTJUNTAR e FILTRAR — prova: https://support.microsoft.com/pt-br/excel/functions/textjoin-function e https://support.microsoft.com/pt-br/excel/functions/filter-function (fase A; nomes oficiais UNIRTEXTO e FILTRO) — trocados no texto, na tabela, no diagrama, no quadro-resumo e no "Para fixar" (7 ocorrências).
- DUVIDA [MEDIA] Atalho Alt + G da caixa Diga-me — a verificação achou Alt+G em página pt-BR do Access e Alt+Q na lista de atalhos do Excel; sem página oficial aberta para o Excel em português, o atalho ficou como está.

## `informatica/impress-menus-atalhos`
- CORRIGIDO [ALTA] Caminho "Exibir > Mestre > Slide Mestre" — prova: https://help.libreoffice.org/7.6/pt-BR/text/simpress/01/03150100.html (fase A; caminho oficial "Exibir - Slide mestre") — corrigido na lista do menu Exibir e no parágrafo do Slide Mestre.
- FALSO [MEDIA] B/ponto e W/vírgula "idênticos" no Impress e no PowerPoint (troca para E e C no PowerPoint em português) — prova: https://help.libreoffice.org/7.6/pt-BR/text/simpress/04/01020000.html e página de atalhos de apresentação do PowerPoint (fase A) — as duas documentações oficiais dão B/ponto e W/vírgula; E e C sem fonte, texto mantido.
- Questão retirada: tec_2775243 (em `impress-interface.fixacao.json`, por ordem do coordenador) — comentário trata de PDF, a alternativa D de vídeo, gabarito suspeito; vai para `descartes` com o motivo da regra de 26/11/2026. impress-interface ficou com 2 questões (aviso do validador, 0 erros).

## `informatica/malwares-conceitos-virus`
- CORRIGIDO [ALTA] Vírus de macro infectaria ".docx com macro ativada" — prova: https://support.microsoft.com/en-us/office/vba/open-xml-formats-and-file-name-extensions (fase A; .docx, .xlsx e .pptx não guardam macros VBA, só os formatos terminados em "m") — lista passa a ".doc, .docm, .xls, .xlsm" (também na outra ocorrência, sobre os hospedeiros do vírus).

## `informatica/powerpoint-apresentacao-revisao-exibir`
- CORRIGIDO [ALTA] Resíduo de extração "(ONCEITOS VANÇADOS)" no título da quarta parte e nos metadados — prova: o próprio arquivo (fase A) — resíduo removido do título e do bloco.
- DUVIDA [MEDIA] Omissão das teclas E e C (tela preta/branca no PowerPoint em português) — a página oficial pt-BR de atalhos de apresentação (fase A) só traz B/ponto e W/vírgula, como a seção; E e C sem fonte, texto mantido.

## `informatica/powerpoint-arquivo-pagina-inicial`
- CORRIGIDO [ALTA] Resíduo de extração "(AIXA DE)" no título da primeira parte — prova: o próprio arquivo (fase A) — removido do título e do bloco.

## `informatica/powerpoint-interface`
- CORRIGIDO [ALTA] Resíduo de extração "(NTERFACE)" no título da primeira parte — prova: o próprio arquivo (fase A) — removido do título e do bloco.
- DUVIDA [BAIXA] Falta da faixa de zoom 10%–400% e do botão "Ajustar slide à janela atual" — omissão, não erro; a fase A removeu a fonte dessas faixas por não confirmá-la; texto mantido.

## `informatica/powerpoint-versoes`
- CORRIGIDO [ALTA] Resíduo "(ICROSOFT OWER)" no título e no diagrama final; Office Mix sem a descontinuação — prova: https://learn.microsoft.com/en-us/answers/questions/4946104/how-do-i-install-office-mix-the-plugin-for-powerpo?forum=msoffice-all (fase A; resposta de moderador MVP no fórum oficial: indisponível desde 1/1/2018; aviso original da Microsoft não localizado) — resíduo removido (título, bloco, diagrama) e acrescentado "O suplemento foi descontinuado em 2018."
- DUVIDA [BAIXA] Falta citar a guia Gravar e o Treinador do Apresentador — omissão; sem fonte aberta (support.microsoft.com bloqueia robôs); texto mantido.

## `informatica/web-deep-dark-iot-acesso`
- CORRIGIDO [ALTA] Diagrama do Tor levava o nó de saída a um servidor .onion — prova: https://community.torproject.org/onion-services/overview/ (fase A; serviço onion é alcançado por 6 relays e ponto de encontro, sem sair da rede) — nó de saída passa a apontar para "Site comum da internet" e nova ligação do cliente ao serviço .onion "via ponto de encontro, sem nó de saída".

## `informatica/word-interface`
- CORRIGIDO [ALTA] Frases espúrias apresentando cabeçalhos cortados ("ovidades Word 201", "nterface gráfica") como nomes usados em ementas — prova: o próprio arquivo (fase A) — os dois parênteses removidos; validador com 0 erros.
