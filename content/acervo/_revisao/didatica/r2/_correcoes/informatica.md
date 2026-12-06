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

## `informatica/word-recursos-avancados-atalhos`
- CORRIGIDO [ALTA] Abertura apresentava o cabeçalho cortado "ONCEITOS VANÇADOS" como grafia usada em apostilas — prova: o próprio arquivo (fase A) — parêntese removido.

## `informatica/impress-interface`
- PARCIAL [MEDIA] "Abas" para cinco modos, incluindo Folheto; comentário de tec_2775243 — prova: https://books.libreoffice.org/pt-br/IG70/IG7001-Introdu%C3%A7%C3%A3oaoImpress.html (fase A) — frase refeita: quatro modos têm aba, o Folheto vem do menu Exibir. tec_2775243 já estava em `descartes` (retirada por gabarito duvidoso); a parte "tabelas dinâmicas" não procede (fase A).

## `informatica/writer-interface`
- CORRIGIDO [MEDIA] Menu "Estilo" no singular e licença só LGPLv3+ — prova: https://help.libreoffice.org/7.6/pt-BR/text/swriter/main0100.html e https://www.libreoffice.org/about-us/licenses/ (fase A) — "Estilos" na tabela, no quadro, no diagrama e no Para fixar; licença MPL 2.0 no texto e no Para fixar.

## `informatica/writer-estilo-tabela-ferramentas`
- CORRIGIDO [BAIXA] Menu "Estilo" no singular — prova: https://help.libreoffice.org/7.6/pt-BR/text/swriter/main0100.html (fase A) — "Menu Estilos" em todas as ocorrências (título da seção, bloco, texto, diagrama, tabela, questão contextualizada).

## `informatica/writer-arquivo-editar`
- PARCIAL [MEDIA] Quadro dizia que o Word aceita só vírgula nas páginas avulsas (contradiz word-guia-arquivo) — prova: https://support.microsoft.com/pt-br/word/print-a-document-in-word (fase A; só cita vírgulas, não nega o ponto e vírgula) — retirada a comparação sem prova com o Word; mantida a regra do Writer.

## `informatica/perifericos-instalacao`
- CORRIGIDO [ALTA] USB4 limitado a 40 Gbps — prova: https://www.usb.org/usb4 (até 80 Gbps com cabos certificados) — tabela e Mapa da seção: 40 Gbps, ou 80 Gbps na versão 2.0.
- CORRIGIDO [MEDIA] "Desinstalar dispositivo remove o driver" — prova: https://learn.microsoft.com/en-us/windows-hardware/drivers/install/using-device-manager-to-uninstall-devices-and-driver-packages (o pacote só sai se marcada "Delete the driver software for this device") — item reescrito.
- CORRIGIDO [pedido do coordenador] Legendas "Tabela N: Descrição operacional" visíveis ao aluno — removidas as 5.

## `informatica/windows-area-trabalho`
- CORRIGIDO [ALTA] Barra de tarefas do Windows 11 "só embaixo" — prova: https://learn.microsoft.com/en-us/windows-insider/release-notes/release-preview-24h2-25h2/build-26100-9267-26200-9267 (14/08/2026, liberação gradual: embaixo, em cima, esquerda, direita) — texto ensina a escolha atual e quadro [!atencao] com a regra anterior (2021–2026).

## `informatica/windows-introducao`
- CORRIGIDO [MEDIA] Sensor de Armazenamento como novidade do Windows 11 — prova: https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-storage (políticas do Storage Sense desde o Windows 10 1903) — acrescentado que já existia no Windows 10.

## `informatica/windows-utilitarios`
- CORRIGIDO [MEDIA] Bloco de Notas "continua sem negrito" — prova: https://blogs.windows.com/windows-insider/2025/05/30/text-formatting-in-notepad-begin-rolling-out-to-windows-insiders/ (negrito, itálico, links, listas e títulos; pode ser desligado) — texto atualizado e quadro [!atencao] com a regra anterior.

## Retomada das dúvidas (06/12/2026)
- RESOLVIDO-MANTIDO `informatica/autenticacao` (linha 16): o NIST SP 800-63B-4 não fala de "leet" nem de substituição de caracteres; "desencoraja modificações triviais de senhas fracas da lista" e proíbe regras de composição — prova: https://pages.nist.gov/800-63-4/sp800-63b.html — nota da alternativa B mantida. Observação ao dono: o comentário geral de tec_508384 diz que senha robusta "exige a combinação diversificada de caracteres", o que o NIST não exige (SHALL NOT impose composition rules); não mexido por ser a premissa da questão da banca.
- RESOLVIDO-CORRIGIDO `informatica/excel-versoes` (linha 23): a página oficial pt-BR de atalhos do Excel dá "Alt+Q e inserir o termo de pesquisa"; Alt+G aparece na página pt-BR do Access — prova: https://support.microsoft.com/pt-br/office/atalhos-de-teclado-no-excel-1798d9d5-842a-42b8-9c99-9b7213f0040f — texto: "Alt + Q (em algumas versões em português, Alt + G)"; tabela e Para fixar: "Diga-me (Alt + Q)"; nó do diagrama sem o atalho.
- RESOLVIDO-MANTIDO `informatica/powerpoint-apresentacao-revisao-exibir` (linha 35): a página oficial pt-BR traz só B/ponto (tela preta) e W/vírgula (tela branca); E e C não aparecem — prova: https://support.microsoft.com/pt-BR/Accessibility/powerpoint/use-keyboard-shortcuts-to-deliver-powerpoint-presentations — sem mudança. Achado novo para o dono: a mesma página pt-BR dá Ctrl+C para "alterar o ponteiro para uma caneta" (Ctrl+P só no macOS, ⌘+P), e a seção diz Ctrl + P (linhas 149, 156, 181, 191); não mexido, pois pode ser localização da página.
