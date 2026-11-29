# Informática — verificação dos achados (rodada 2, 29/11/2026)

## Resumo

- 20 achados ERRO: 14 CONFIRMADOS, 5 PARCIAIS, 0 FALSOS, 1 NÃO CONFIRMADO (writer-arquivo-editar, virou DUVIDA). 1 erro novo confirmado (vírus de macro em `.docx`).
- Links: 26 seções tratadas, 18 endereços inexistentes (5 do cartilha.cert.br, 1 do Planalto e 12 da Microsoft escondidos atrás do 403). Todos trocados por fonte aberta, salvo 1 citação removida (seguranca-conceitos-controles); afirmações sem fonte foram para Dúvidas.
- Erros confirmados mais graves: PNSI pelo Decreto 9.637/2018 revogado; rede Tor com nó de saída antes de serviço .onion; WireGuard como VPN SSL/TLS na porta TCP 443; "bytes inteligíveis" para tráfego cifrado; nomes de função inexistentes ou errados no Excel (TEXTJUNTAR, FILTRAR).
- Pendências: `tec_2775243` com comentário sobre PDF e alternativa sobre vídeo, gabarito suspeito (avaliar retirada); frases espúrias sobre títulos cortados podem atender a algum validador de cobertura (não conferido antes de remover); Alt + G, teclas E e C no PowerPoint, ponto e vírgula no Word e atalhos em português do PowerPoint sem confirmação; livro da Cartilha grande demais para abrir; `achados.csv` consolidado e Visão geral do relatório não foram atualizados.

## Vereditos

## `informatica/assinatura-digital-hash` — CONFIRMADO
- Achado: frase espúria na linha 26 diz que a assinatura digital é chamada em manuais de "ssinatura Digital"
- Prova: sem link: o próprio arquivo (linha 26) e o título truncado herdado em content/segments (capitular cortada na extração). Não é nome de nada; é artefato levado ao texto do aluno.
- Correção sugerida:
  - `assinatura-digital-hash.md`: "A assinatura digital (referenciada historicamente em manuais sob a expressão ssinatura Digital por supressão de capitular) é um mecanismo" → "A assinatura digital é um mecanismo"

## `informatica/autenticacao` — PARCIAL
- Achado: frase espúria sobre "UTENTICIDADE" (linha 26) e comentário da alternativa B de tec_508384, que o auditor diz contrariar o NIST
- Prova: https://pages.nist.gov/800-63-3/sp800-63b.html — procede a frase UTENTICIDADE (artefato visível no próprio arquivo). O NIST não trata de substituições de caracteres; o apêndice sobre complexidade só diz que regras de composição geram escolhas previsíveis (ex.: Password1!). Não há contradição direta, apenas redação exagerada no comentário. A 800-63-3 foi substituída pela 800-63-4 em 01/08/2025.
- Correção sugerida:
  - `autenticacao.md`: "A autenticidade (termo frequentemente referenciado em catálogos e provas como UTENTICIDADE em decorrência de cortes tipográficos em títulos capitulares) é a propriedade" → "A autenticidade é a propriedade"
  - `autenticacao.fixacao.json`: "Incorreta pois realizar substituições leet melhora a entropia perante listas de palavras comuns." → "Incorreta porque substituir caracteres é prática admitida, ao contrário de usar sequências de teclado. Trocas óbvias, como @ no lugar de a, acrescentam pouca proteção."

## `informatica/excel-formulas-referencias` — CONFIRMADO
- Achado: referência externa a arquivo fechado escrita com barra normal (C:/...), quando o Excel no Windows usa barra invertida
- Prova: https://support.microsoft.com/pt-br/excel/create-workbook-links — o exemplo oficial é ='C:\Reports\[SourceWorkbook.xlsx]Sheet1'!$A$1.
- Correção sugerida:
  - `excel-formulas-referencias.md`: "Sintaxe: `='Unidade:/Pasta/[NomeDoArquivo.xlsx]NomeDaPlanilha'!Coordenada`" → "Sintaxe: `='Unidade:\Pasta\[NomeDoArquivo.xlsx]NomeDaPlanilha'!Coordenada`"
  - `excel-formulas-referencias.md`: "Exemplo: `='C:/Comando/Relatorios/[EfetivoGeral.xlsx]Operacional'!C15`" → "Exemplo: `='C:\Comando\Relatorios\[EfetivoGeral.xlsx]Operacional'!C15`"
  - `excel-formulas-referencias.md`: "| Outro arquivo fechado no disco | `'C:/Caminho/[Arquivo.xlsx]Aba'!Coordenada` | `='D:/Bases/[Reserva.xlsx]Armas'!A1` |" → "| Outro arquivo fechado no disco | `'C:\Caminho\[Arquivo.xlsx]Aba'!Coordenada` | `='D:\Bases\[Reserva.xlsx]Armas'!A1` |"

## `informatica/excel-versoes` — PARCIAL
- Achado: nomes de função TEXTJUNTAR e FILTRAR e atalho Alt + G para a caixa Diga-me
- Prova: https://support.microsoft.com/pt-br/excel/functions/textjoin-function (nome oficial UNIRTEXTO) e https://support.microsoft.com/pt-br/excel/functions/filter-function (nome oficial FILTRO): procedem. Alt + G não está comprovadamente errado: https://support.microsoft.com/pt-br/accessibility/access/keyboard-shortcuts-for-access e https://olhardigital.com.br/noticia/conheca-todos-atalhos-de-teclado-para-o-excel/66075 registram Alt+G em português, enquanto https://support.microsoft.com/pt-br/accessibility/excel/keyboard-shortcuts-in-excel traz Alt+Q. Fica como dúvida, sem alterar o atalho.
- Correção sugerida:
  - `excel-versoes.md`: "Inclusão das funções TEXTJUNTAR (que une" → "Inclusão das funções UNIRTEXTO (que une"
  - `excel-versoes.md`: "| **FILTRAR** | Filtra intervalos dinamicamente |" → "| **FILTRO** | Filtra intervalos dinamicamente |"
  - `excel-versoes.md`: "V2019["Excel 2019: MÁXIMOSES, TEXTJUNTAR, Mapas 2D"]" → "V2019["Excel 2019: MÁXIMOSES, UNIRTEXTO, Mapas 2D"]"
  - `excel-versoes.md`: "| **Funções Condicionais** | Excel 2019 | MÁXIMOSES, MÍNIMOSES, TEXTJUNTAR e mapas 2D |" → "| **Funções Condicionais** | Excel 2019 | MÁXIMOSES, MÍNIMOSES, UNIRTEXTO e mapas 2D |"
  - `excel-versoes.md`: "| **Matrizes Dinâmicas** | Excel 2021 | PROCX, FILTRAR, ÚNICO," → "| **Matrizes Dinâmicas** | Excel 2021 | PROCX, FILTRO, ÚNICO,"
  - `excel-versoes.md`: "O Excel 2019 trouxe funções modernas como MÁXIMOSES, MÍNIMOSES, TEXTJUNTAR e" → "O Excel 2019 trouxe funções modernas como MÁXIMOSES, MÍNIMOSES, UNIRTEXTO e"
  - `excel-versoes.md`: "introduziu as funções PROCX, CORRESPX, FILTRAR e ÚNICO." → "introduziu as funções PROCX, CORRESPX, FILTRO e ÚNICO."

## `informatica/extranet-vpn` — CONFIRMADO
- Achado: WireGuard classificado como VPN SSL/TLS que usa a porta TCP 443
- Prova: https://www.wireguard.com/protocol/ — todos os pacotes vão por UDP e o aperto de mãos usa o framework Noise (Noise_IK), não TLS.
- Correção sugerida:
  - `extranet-vpn.md`: "As VPNs baseadas em SSL/TLS (como OpenVPN e WireGuard) operam" → "As VPNs baseadas em SSL/TLS (como o OpenVPN; o WireGuard não entra nesse grupo, pois usa protocolo próprio baseado em Noise, somente sobre UDP) operam"

## `informatica/extranet-vpn` — CONFIRMADO
- Achado: em Confidencialidade, o invasor que captura o tráfego cifrado "lerá apenas bytes inteligíveis"
- Prova: https://datatracker.ietf.org/doc/html/rfc4301 — o IPsec oferece confidencialidade por cifragem; o próprio item abre dizendo que os pacotes são cifrados, logo o capturado é ininteligível.
- Correção sugerida:
  - `extranet-vpn.md`: "lerá apenas bytes inteligíveis." → "lerá apenas bytes ininteligíveis."

## `informatica/seguranca-conceitos-controles` — CONFIRMADO
- Achado: Decreto 9.637/2018 apresentado como norma vigente da PNSI
- Prova: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12572.htm — o Decreto 12.572, de 4/8/2025, em vigor na publicação, institui a nova PNSI e o art. 12, I, revoga o Decreto 9.637. O art. 2º atual define a abrangência em dados, ativos e processos, ambiente físico e eletrônico e pessoas.
- Correção sugerida:
  - `seguranca-conceitos-controles.md`: ""Decreto Federal nº 9.637, de 26 de dezembro de 2018 - Política Nacional de Segurança da Informação (PNSI)."" → ""Decreto Federal nº 12.572, de 4 de agosto de 2025 - Política Nacional de Segurança da Informação (PNSI).""
  - `seguranca-conceitos-controles.md`: "segundo a família ISO/IEC 27000 e o Decreto nº 9.637" → "segundo a família ISO/IEC 27000 e o Decreto nº 12.572/2025"
  - `seguranca-conceitos-controles.md`: "No âmbito da administração pública federal e estadual, o Decreto nº 9.637 institui formalmente a Política Nacional de Segurança da Informação (PNSI). O diploma normativo estabelece que a segurança da informação abrange a segurança cibernética em redes abertas, a defesa cibernética das infraestruturas críticas, a segurança física de instalações operacionais e a proteção perene de dados organizacionais." → "No âmbito da administração pública federal, o Decreto nº 12.572/2025 institui a Política Nacional de Segurança da Informação (PNSI) e revoga o Decreto nº 9.637/2018. Segundo o art. 2º, a segurança da informação abrange a segurança dos dados, dos ativos de informação e dos processos organizacionais, do ambiente físico e eletrônico que os contém e do pessoal envolvido no ciclo de vida da informação."
  - `seguranca-conceitos-controles.md`: "(Família ISO 27000 e Decreto 9.637)" → "(Família ISO 27000 e Decreto 12.572/2025)"
  - `seguranca-conceitos-controles.md`: "O Decreto nº 9.637 institui a PNSI, abrangendo segurança cibernética, defesa cibernética e proteção física de dados." → "O Decreto nº 12.572/2025 institui a PNSI (e revogou o 9.637/2018), abrangendo dados, ativos e processos, ambiente físico e eletrônico e pessoas."

## `informatica/seguranca-conceitos-controles` — CONFIRMADO
- Achado: frase espúria diz que a disciplina é grafada em materiais históricos como "EGURANÇA DA NFORMAÇÃO"
- Prova: sem link: o campo notas do próprio arquivo reconhece que o termo é truncamento de OCR; mesmo assim a linha 28 o apresenta como grafia real.
- Correção sugerida:
  - `seguranca-conceitos-controles.md`: "A disciplina de Segurança da Informação, grafada em materiais de referência histórica e registros de digitalização como EGURANÇA DA NFORMAÇÃO, vai" → "A disciplina de Segurança da Informação vai"

## `informatica/web-deep-dark-iot-acesso` — CONFIRMADO
- Achado: diagrama da rede Tor leva o nó de saída a um servidor .onion
- Prova: https://community.torproject.org/onion-services/overview/ — a ligação com um serviço onion passa por 6 relays e um ponto de encontro, cifrada de ponta a ponta, sem sair da rede Tor.
- Correção sugerida:
  - `web-deep-dark-iot-acesso.md`: "NoSaida -->|Tráfego Aberto ou Oculto| Servidor["Servidor de Destino (.onion)"]" → "NoSaida -->|Tráfego fora do Tor| Servidor["Site comum da internet"]; Cliente -->|6 relays, sem nó de saída| Onion["Serviço .onion, via ponto de encontro"]  (as duas ligações em linhas separadas no Mermaid)"

## `informatica/impress-interface` — PARCIAL
- Achado: cinco "abas" no topo incluindo Folheto, e comentário de tec_2775243 que "inventa" tabelas dinâmicas
- Prova: https://books.libreoffice.org/pt-br/IG70/IG7001-Introdu%C3%A7%C3%A3oaoImpress.html — quatro exibições têm abas (Normal, Estrutura de tópicos, Notas, Organizador de slides) e a visão mestre de folhetos não tem aba; https://help.libreoffice.org/7.6/pt-BR/text/simpress/main0103.html — o menu Exibir do 7.6 lista Folheto e Slide mestre. Procede o ponto das abas. NÃO procede o das tabelas dinâmicas: a própria alternativa C da questão real cita tabelas dinâmicas. Achado novo na mesma questão: o gabarito D fala em exportar para VÍDEO, e o comentário (geral e da letra D) fala em PDF; como o Impress 7 não é conhecido por exportar vídeo, o gabarito também é suspeito (avaliar retirada pelo axioma de questão duvidosa; não conferido em fonte oficial).
- Correção sugerida:
  - `impress-interface.md`: "Na parte superior da Área de Trabalho, o operador encontra abas que alternam entre cinco modos de exibição fundamentais:" → "O Impress trabalha com cinco modos de exibição fundamentais. Normal, Estrutura de tópicos, Notas e Organizador de slides têm abas no topo da Área de Trabalho; o Folheto não tem aba e é acessado pelo menu Exibir:"
  - `impress-interface.fixacao.json`: ""comentario": "O LibreOffice Impress é um software maduro e completo que dispõe de recurso nativo para exportação direta de apresentações em formato PDF no menu Arquivo ou pelo ícone da barra padrão. Logo, a assertiva que afirma que a ferramenta não oferece a opção de exportar para PDF é flagrantemente incorreta."" → "(retirar tec_2775243 da Fixação: comentário trata de PDF, a alternativa D trata de vídeo, e o gabarito é duvidoso)"

## `informatica/impress-menus-atalhos` — PARCIAL
- Achado: caminho "Exibir > Mestre > Slide Mestre" e afirmação de que B e W são iguais no Impress e no PowerPoint
- Prova: https://help.libreoffice.org/7.6/pt-BR/text/simpress/01/03150100.html — o caminho oficial é "Exibir - Slide mestre": procede. https://help.libreoffice.org/7.6/pt-BR/text/simpress/04/01020000.html e https://support.microsoft.com/pt-br/accessibility/powerpoint/use-keyboard-shortcuts-to-deliver-powerpoint-presentations — as duas documentações oficiais dão B ou ponto (tela preta) e W ou vírgula (tela branca); a alegada troca para E e C no PowerPoint em português não foi confirmada em fonte oficial (a página da Microsoft avisa que segue o teclado dos EUA). Essa metade não procede como está.
- Correção sugerida:
  - `impress-menus-atalhos.md`: "acesso ao caminho *Mestre > Slide Mestre*." → "acesso ao comando *Slide mestre*."
  - `impress-menus-atalhos.md`: "Acessado pelo caminho **Exibir > Mestre > Slide Mestre**, o Slide Mestre" → "Acessado pelo caminho **Exibir > Slide mestre**, o Slide Mestre"

## `informatica/powerpoint-apresentacao-revisao-exibir` — PARCIAL
- Achado: resíduo "(ONCEITOS VANÇADOS)" no título e omissão das teclas E e C na projeção
- Prova: https://support.microsoft.com/pt-br/accessibility/powerpoint/use-keyboard-shortcuts-to-deliver-powerpoint-presentations — procede o resíduo no título (visível no próprio arquivo, linhas 15 e 124). A página oficial em pt-BR lista só B ou ponto (tela preta) e W ou vírgula (tela branca), exatamente como a seção; E e C não foram confirmadas em fonte oficial.
- Correção sugerida:
  - `powerpoint-apresentacao-revisao-exibir.md`: "## O Slide Mestre e conceitos avançados de padronização (ONCEITOS VANÇADOS)" → "## O Slide Mestre e conceitos avançados de padronização"
  - `powerpoint-apresentacao-revisao-exibir.md`: ""titulo": "O Slide Mestre e conceitos avançados de padronização (ONCEITOS VANÇADOS)"" → ""titulo": "O Slide Mestre e conceitos avançados de padronização""

## `informatica/powerpoint-arquivo-pagina-inicial` — CONFIRMADO
- Achado: resíduo "(AIXA DE)" no título da primeira parte
- Prova: sem link: o próprio arquivo (linhas 15 e 28); é pedaço de cabeçalho cortado na extração.
- Correção sugerida:
  - `powerpoint-arquivo-pagina-inicial.md`: "## A Faixa de Opções e o modo Backstage da Guia Arquivo (AIXA DE)" → "## A Faixa de Opções e o modo Backstage da Guia Arquivo"
  - `powerpoint-arquivo-pagina-inicial.md`: ""titulo": "A Faixa de Opções e o modo Backstage da Guia Arquivo (AIXA DE)"" → ""titulo": "A Faixa de Opções e o modo Backstage da Guia Arquivo""

## `informatica/powerpoint-interface` — CONFIRMADO
- Achado: resíduo "(NTERFACE)" no título da primeira parte
- Prova: sem link: o próprio arquivo (linhas 15 e 28); é pedaço de cabeçalho cortado na extração.
- Correção sugerida:
  - `powerpoint-interface.md`: "## Barra de Título e Barra de Ferramentas de Acesso Rápido (NTERFACE)" → "## Barra de Título e Barra de Ferramentas de Acesso Rápido"
  - `powerpoint-interface.md`: ""titulo": "Barra de Título e Barra de Ferramentas de Acesso Rápido (NTERFACE)"" → ""titulo": "Barra de Título e Barra de Ferramentas de Acesso Rápido""

## `informatica/powerpoint-versoes` — CONFIRMADO
- Achado: resíduo "(ICROSOFT OWER)" no título e no diagrama final e Office Mix descrito sem informar a descontinuação
- Prova: https://learn.microsoft.com/en-us/answers/questions/4946104/how-do-i-install-office-mix-the-plugin-for-powerpo?forum=msoffice-all — resposta de moderador voluntário (MVP) no fórum oficial: o suplemento Office Mix deixou de estar disponível em 1/1/2018 (não localizei o aviso original da Microsoft). O resíduo é visível no próprio arquivo.
- Correção sugerida:
  - `powerpoint-versoes.md`: "## Visão geral e fundamentos: Microsoft PowerPoint (ICROSOFT OWER)" → "## Visão geral e fundamentos: Microsoft PowerPoint"
  - `powerpoint-versoes.md`: ""titulo": "Visão geral e fundamentos: Microsoft PowerPoint (ICROSOFT OWER)"" → ""titulo": "Visão geral e fundamentos: Microsoft PowerPoint""
  - `powerpoint-versoes.md`: "A["Microsoft PowerPoint (ICROSOFT OWER)"]" → "A["Microsoft PowerPoint"]"
  - `powerpoint-versoes.md`: "Pelo PowerPoint 2013, o usuário também podia iniciar" → "O suplemento foi descontinuado em 2018. Pelo PowerPoint 2013, o usuário também podia iniciar"

## `informatica/word-interface` — CONFIRMADO
- Achado: texto diz que versões e interface são chamadas de "ovidades Word 201" (linha 30) e "nterface gráfica" (linha 63)
- Prova: sem link: o próprio arquivo; são cabeçalhos cortados na extração apresentados ao aluno como nomes usados em ementas.
- Correção sugerida:
  - `word-interface.md`: "(como o Office 2019 e 2021, referenciadas em ementas pelo tópico de novidades e por vezes truncadas como ovidades Word 201)" → "(como o Office 2019 e 2021)"
  - `word-interface.md`: "a interface visual do programa (mencionada em sumários técnicos pela expressão interface ou nterface gráfica)." → "a interface visual do programa."

## `informatica/word-recursos-avancados-atalhos` — CONFIRMADO
- Achado: abertura (linha 19) diz que os conceitos avançados são grafados em apostilas como "ONCEITOS VANÇADOS"
- Prova: sem link: o próprio arquivo; é cabeçalho cortado na extração apresentado como grafia real.
- Correção sugerida:
  - `word-recursos-avancados-atalhos.md`: " (designados em ementas tradicionais pela seção de conceitos avançados e grafados em certas apostilas como ONCEITOS VANÇADOS)" → ""

## `informatica/writer-arquivo-editar` — NÃO CONFIRMADO
- Achado: quadro [!pegadinha] diz que o Word aceita estritamente vírgula nas páginas avulsas
- Prova: https://support.microsoft.com/pt-br/word/print-a-document-in-word — a página oficial só cita vírgulas (ex.: 3, 4-6) e nada diz sobre rejeitar ponto e vírgula; não há prova para afirmar nem para negar o comportamento no Word em português. Procede apenas a contradição interna com word-guia-arquivo (linha 125), que aceita os dois separadores no Word.
- Correção sugerida:
  - `writer-arquivo-editar.md`: "Ponto e vírgula na impressão do Writer: Diferentemente do Word, que aceita estritamente a vírgula para páginas avulsas, o LibreOffice Writer aceita" → "Ponto e vírgula na impressão do Writer: o LibreOffice Writer aceita"

## `informatica/writer-estilo-tabela-ferramentas` — CONFIRMADO
- Achado: menu grafado "Estilo" (singular); no Writer o menu é "Estilos"
- Prova: https://help.libreoffice.org/7.6/pt-BR/text/swriter/main0100.html — a barra de menus do Writer 7.6 em pt-BR lista "Estilos".
- Correção sugerida:
  - `writer-estilo-tabela-ferramentas.md`: "Menu Estilo" → "Menu Estilos"

## `informatica/writer-interface` — CONFIRMADO
- Achado: menu grafado "Estilo" e licença apresentada só como LGPLv3+
- Prova: https://help.libreoffice.org/7.6/pt-BR/text/swriter/main0100.html — o menu é "Estilos"; https://www.libreoffice.org/about-us/licenses/ — o LibreOffice é disponibilizado sob a Mozilla Public License v2.0.
- Correção sugerida:
  - `writer-interface.md`: "| **Estilo** | Gestão de estilos padronizados |" → "| **Estilos** | Gestão de estilos padronizados |"
  - `writer-interface.md`: "menus fixos **Estilo**, **Tabela**" → "menus fixos **Estilos**, **Tabela**"
  - `writer-interface.md`: "(destaque para Estilo, Tabela e Formulário)" → "(destaque para Estilos, Tabela e Formulário)"
  - `writer-interface.md`: "Formatar, Estilo, Tabela, Formulário" → "Formatar, Estilos, Tabela, Formulário"
  - `writer-interface.md`: "distribuído sob a licença livre GNU Lesser General Public License (LGPLv3+)" → "distribuído sob a licença livre Mozilla Public License v2.0 (MPL 2.0)"
  - `writer-interface.md`: "sob a licença livre LGPLv3+." → "sob a licença livre MPL 2.0."

## Links

- informatica/protocolos-aplicacao-email-dns: https://cartilha.cert.br/mecanismos/ → https://datatracker.ietf.org/doc/html/rfc5321 e https://datatracker.ietf.org/doc/html/rfc7208 (MX no envio SMTP e SPF publicado em TXT passam a se apoiar nas RFCs; DKIM não foi conferido em fonte própria)
- informatica/internet-intranet: https://cartilha.cert.br/mecanismos/ → https://cartilha.cert.br/fasciculos/redes/fasciculo-redes.pdf e https://datatracker.ietf.org/doc/html/rfc9110#section-3.7 (firewall e proxy; filtragem de URL e cache no proxy são doutrina sem link)
- informatica/seguranca-conceitos-controles: https://cartilha.cert.br/mecanismos/ → removido (a classificação de controles e de risco ficou sem link conferido)
- informatica/seguranca-principios: https://cartilha.cert.br/ataques/ → https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.199.pdf (só a tríade CID tem fonte; as quatro categorias de Stallings foram para Dúvidas)
- informatica/certificado-digital-icp: https://www.planalto.gov.br/ccivil_03/mpv/2200-2.htm → https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm (endereço corrigido; o bloco dizia que o ITI é vinculado à Casa Civil, o que não procede)
- informatica/malwares-conceitos-virus: https://cartilha.cert.br/malware/ → https://cartilha.cert.br/fasciculos/codigos-maliciosos/fasciculo-codigos-maliciosos.pdf, https://support.microsoft.com/en-us/office/vba/open-xml-formats-and-file-name-extensions e https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked (definições gerais, formatos sem macro e bloqueio por Mark of the Web; achado novo na linha 226)
- informatica/worm-bot-trojan-spyware-rootkit: https://cartilha.cert.br/malware/ → https://cartilha.cert.br/fasciculos/codigos-maliciosos/fasciculo-codigos-maliciosos.pdf (fascículo aberto confirma RAT, backdoor, rootkit, worm e spyware)
- informatica/ransomware-keylogger-outros: https://cartilha.cert.br/malware/ → https://cartilha.cert.br/fasciculos/codigos-maliciosos/fasciculo-codigos-maliciosos.pdf (keylogger, screenlogger, adware e pedido de resgate também para não vazar dados; sniffer e exploit sem confirmação)
- informatica/ataques-forca-bruta-dos-spoofing: https://cartilha.cert.br/ataques/ → https://cert.br/docs/ddos/ e https://datatracker.ietf.org/doc/html/rfc4987 (DRDoS, falsificação de IP e SYN flood confirmados; força bruta e e-mail spoofing sem fonte)
- informatica/phishing-engenharia-social: https://cartilha.cert.br/golpes/ → https://cartilha.cert.br/fasciculos/golpes-evite-fraudes/fasciculo-golpes-evite-fraudes.pdf (phishing e QR Code confirmados; pharming foi para Dúvidas)
- informatica/golpes-mitm-sql-injection: https://cartilha.cert.br/golpes/ → https://cartilha.cert.br/fasciculos/boatos/fasciculo-boatos.pdf (só boatos/hoax confirmados; furto de identidade e antecipação de recursos foram para Dúvidas)
- informatica/antimalware: https://cartilha.cert.br/mecanismos/ → https://cartilha.cert.br/fasciculos/codigos-maliciosos/fasciculo-codigos-maliciosos.pdf (só a definição de antivírus, atualização e firewall confirmados)
- informatica/backup: https://cartilha.cert.br/backup/ → https://cartilha.cert.br/fasciculos/backup/fasciculo-backup.pdf (criptografia, desconexão e teste das cópias confirmados; 3-2-1 não consta)
- informatica/word-versoes: .../como-abrir-pdfs-no-word-0081dcfb-... (inventado) → https://support.microsoft.com/pt-br/office/como-abrir-pdfs-no-word-1d1d2acc-afa0-46ef-891d-b76bcd83d9c8 (cópia convertida do PDF confirmada; suporte a .odt não consta desta página)
- informatica/word-interface: .../personalizar-a-faixa-de-opções-do-office-00f96a3c-... (inventado) → https://support.microsoft.com/pt-br/office/personalizar-a-faixa-de-op%C3%A7%C3%B5es-do-office-00f24ca7-6021-48d3-9514-a31a460ecb31 e https://support.microsoft.com/pt-br/office/mostrar-a-guia-desenvolvedor-e1192344-5e56-4d45-931b-e5fd9bea2d45 (regras da guia Arquivo e guia Desenvolvedor confirmadas)
- informatica/word-guia-arquivo: .../proteger-um-documento-do-word-com-uma-senha-76a2a09c-... (inventado) → https://support.microsoft.com/pt-br/word/protect-a-word-document-with-a-password e https://support.microsoft.com/pt-br/word/print-a-document-in-word (senha e intervalo simples confirmados; p1s2, Agrupado e perda definitiva foram para Dúvidas)
- informatica/word-pagina-inicial: .../word/usar-o-pincel-de-formatação-f3e29461-... (inventado) → https://support.microsoft.com/pt-br/word/use-the-format-painter (pincel confirmado; Sombreamento x Realce foi para Dúvidas)
- informatica/word-inserir-design: .../inserir-uma-marca-d-água-a363aee2-... (inventado) → https://support.microsoft.com/pt-br/office/inserir-uma-marca-d-%C3%A1gua-f90f26a5-2101-4a75-bbfe-f27ef05002de e https://support.microsoft.com/pt-br/office/inserir-uma-marca-d-%C3%A1gua-em-apenas-uma-p%C3%A1gina-7b84b344-e92b-486e-9c92-466a21a39de8 (método oficial para uma página trocado; camada de cabeçalho foi para Dúvidas)
- informatica/word-layout-referencias-correspondencias: .../inserir-uma-quebra-de-seção-eec65e19-... (inventado) → https://support.microsoft.com/pt-br/office/inserir-uma-quebra-de-se%C3%A7%C3%A3o-eef20fd8-e38c-4ba6-a027-e503bdf8375c (quatro tipos de quebra confirmados)
- informatica/word-layout-referencias-correspondencias: .../usar-mala-direta-...-f488ed5b-... (inventado) → https://support.microsoft.com/pt-br/word/use-mail-merge-in-word-to-send-bulk-email-messages (Iniciar Mala Direta e Concluir e Mesclar confirmados para e-mail)
- informatica/word-revisao-exibir: .../controlar-alterações-no-word-197ba630-0f5f-4a8e-9a33-... (inventado) → https://support.microsoft.com/pt-br/office/controlar-altera%C3%A7%C3%B5es-no-word-197ba630-0f5f-4a8e-9a77-3712475e806a (modos de marcação confirmados; Bloquear Controle foi para Dúvidas)
- informatica/word-recursos-avancados-atalhos: .../word/usar-uma-fórmula-em-uma-tabela-do-word-cbd0596e-... (inventado) → https://support.microsoft.com/pt-br/word/use-a-formula-in-a-word-table (argumentos ABOVE, LEFT, BELOW, RIGHT e atualização por F9 confirmados)
- informatica/powerpoint-versoes: .../usar-atalhos-...-criar-...-powerpoint-efe673a5-... (inventado) → https://learn.microsoft.com/en-us/answers/questions/4946104/how-do-i-install-office-mix-the-plugin-for-powerpo?forum=msoffice-all (só a descontinuação do Office Mix tem fonte (resposta de moderador); Gravar e Treinador foram para Dúvidas)
- informatica/powerpoint-interface: .../personalizar-a-faixa-...-00f96a3c-... e .../efe673a5-... (inventados) → https://support.microsoft.com/pt-br/office/personalizar-a-faixa-de-op%C3%A7%C3%B5es-do-office-00f24ca7-6021-48d3-9514-a31a460ecb31 e https://support.microsoft.com/pt-br/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations (regra da guia Arquivo confirmada; faixas de zoom removidas)
- informatica/powerpoint-arquivo-pagina-inicial: .../efe673a5-... (inventado) → https://support.microsoft.com/pt-br/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations (Ctrl+M e Ctrl+D confirmados; o auditor dizia que todos os atalhos conferiam, o que a página real não sustenta)
- informatica/powerpoint-inserir-design-animacoes: .../efe673a5-... (inventado) → https://support.microsoft.com/pt-br/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations (página real não trata de Álbum de Fotografias nem de Cabeçalho e Rodapé; afirmações foram para Dúvidas)
- informatica/powerpoint-apresentacao-revisao-exibir: .../personalizar-um-slide-mestre-784439cf-... (inventado) → https://support.microsoft.com/pt-br/office/o-que-%C3%A9-um-slide-mestre-b9abb2a0-7aef-4257-a14e-4329c904da54 (herança do slide mestre confirmada)
- informatica/powerpoint-apresentacao-revisao-exibir: .../veicular-...-gdf62479-... (inventado) → https://support.microsoft.com/pt-br/accessibility/powerpoint/use-keyboard-shortcuts-to-deliver-powerpoint-presentations (B/ponto e W/vírgula confirmados; E e C não)

## Achado novo da verificação

## `informatica/malwares-conceitos-virus` — CONFIRMADO (achado novo)
- Achado: linha 226 diz que o vírus de macro infecta ".docx com macro ativada"
- Prova: https://support.microsoft.com/en-us/office/vba/open-xml-formats-and-file-name-extensions — arquivos .docx, .xlsx e .pptx não podem conter macros VBA; só os terminados em "m".
- Correção sugerida:
  - `malwares-conceitos-virus.md`: "infectam documentos (.doc, .docx com macro ativada, .xls)" → "infectam documentos (.doc, .docm, .xls, .xlsm)"
