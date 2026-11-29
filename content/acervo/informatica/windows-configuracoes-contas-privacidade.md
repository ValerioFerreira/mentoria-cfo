---
id: "informatica/windows-configuracoes-contas-privacidade"
titulo: "Windows 11: entrada, backup, hora, acessibilidade, privacidade e atualização"
objetivo: "Configurar formas de entrada, cópia de preferências, idioma, acessibilidade, privacidade e atualizações do Windows 11."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "106-115"}]
edital: ["geral:6.3", "geral:4.1", "pcpe:1.3", "pcpe:3.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24"]
notas: "Título encurtado (o original da fila passa de 90 caracteres). Abaixo da faixa usual (50% da referência): o material-base repete cada tópico em prosa corrida e em quadros; os tópicos e itens de edital da ficha foram cobertos de forma enxuta."
---

No aplicativo **Configurações** do Windows 11, várias páginas cuidam de **quem** usa o computador e de **como** ele se adapta a essa pessoa: formas de entrada, cópia de preferências, hora e idioma, jogos, acessibilidade, privacidade, segurança e atualizações. As provas perguntam o nome do recurso de biometria, o caminho de um ajuste e a função de ferramentas como a Lupa e o Narrador.

> [!objetivos]
> - Diferenciar os métodos de entrada do Windows Hello e a senha.
> - Explicar o que o Backup do Windows guarda.
> - Localizar os ajustes de hora, idioma, jogos e acessibilidade.
> - Controlar permissões de privacidade e as atualizações do sistema.

## Opções de entrada

Em **Configurações > Contas > Opções de entrada**, o usuário escolhe como provar a identidade. O **Windows Hello** é o conjunto de recursos de entrada por **biometria** (características do corpo) ou por PIN. A tabela compara os métodos.

| Método | Como funciona | Exigência |
| --- | --- | --- |
| Reconhecimento facial | a câmera identifica o rosto | câmera compatível, com infravermelho |
| Impressão digital | toque no leitor | leitor biométrico |
| PIN | código ligado àquele aparelho | nenhum acessório |
| Chave de segurança | dispositivo físico, por USB ou NFC | chave compatível |
| Senha | segredo digitado, ligado à conta | nenhuma |

O **PIN** do Windows Hello vale somente no equipamento em que foi criado e não é a senha da conta Microsoft. Quem o descobrir não consegue, com ele, entrar na conta de outro lugar. Os dados biométricos ficam **no próprio dispositivo**, protegidos, e não são enviados à Microsoft como imagens. O PIN também serve como alternativa quando a câmera ou o leitor falham. Os métodos do Hello podem autenticar sites e aplicativos compatíveis por **chaves de acesso**.

A página reúne ainda ajustes complementares:

- exigir novamente a entrada quando o computador volta da suspensão;
- permitir apenas o Windows Hello nas contas Microsoft;
- **Bloqueio dinâmico**: bloquear o computador quando o celular emparelhado por Bluetooth se afasta;
- salvar os aplicativos abertos para reabri-los depois de reiniciar;
- mostrar ou ocultar o e-mail na tela de entrada.

Exemplo: a plantonista Gláucia emparelha o celular e liga o bloqueio dinâmico. Ao sair da sala com o aparelho no bolso, o computador bloqueia depois de um breve intervalo. Como a detecção não é imediata, ela continua usando **Windows + L** ao se levantar.

> [!pegadinha] PIN não é senha da conta
> O PIN é **local**, preso ao aparelho. A senha da conta Microsoft vale em qualquer lugar.

Convém não confundir os **métodos de entrada** com os **tipos de conta**. Uma conta local ou Microsoft diz **quem** é o usuário e onde ficam as credenciais. PIN, rosto, digital, chave e senha dizem **como** ele prova isso. Em um mesmo aparelho, a pessoa pode cadastrar vários métodos e escolher qual usar na tela de entrada. A biometria depende de equipamento próprio: sem câmera compatível ou leitor, a opção correspondente fica indisponível.

## Backup do Windows

O **Backup do Windows**, em **Configurações > Contas**, guarda na conta Microsoft informações que facilitam montar de novo o ambiente em outro computador ou após uma reinstalação. **Cópia de segurança** (*backup*) é uma cópia feita para recuperar dados em caso de perda.

| Componente | O que guarda |
| --- | --- |
| Pastas do OneDrive | arquivos de pastas como Área de Trabalho, Documentos e Imagens |
| Lembrar aplicativos | lista do que está instalado, para facilitar a reinstalação |
| Lembrar preferências | idioma, região, acessibilidade e personalização |
| Contas e credenciais | redes Wi-Fi e senhas salvas |

A cópia das pastas usa o **OneDrive**, o armazenamento em nuvem da Microsoft, e depende do espaço disponível na conta; o plano gratuito é pequeno. A lista de aplicativos não equivale a copiar os programas com seus dados. O recurso também **não é uma imagem do sistema**, que copia a unidade inteira.

O **Histórico de Arquivos**, ferramenta do Painel de Controle, faz cópias periódicas dos arquivos pessoais em unidade externa ou de rede e permite voltar a versões anteriores.

Exemplo: antes de trocar de notebook, o tesoureiro Plácido ativa o backup das pastas e das preferências. No novo aparelho, entra com a mesma conta e reencontra documentos, idioma e redes conhecidas. Alguns programas ele precisa instalar de novo.

> [!atencao] Backup depende de conta e de espaço
> O Backup do Windows exige **conta Microsoft** e internet, e os arquivos contam no limite do OneDrive.

## Hora e idioma

A categoria **Hora e idioma** tem quatro páginas principais.

| Página | Ajustes |
| --- | --- |
| Data e hora | hora automática ou manual, fuso horário, sincronização com servidor |
| Idioma e região | idioma de exibição, idiomas adicionais, país e formatos |
| Digitação | sugestões, correção automática, teclados |
| Fala | idioma de voz, vozes e microfone |

Os **formatos regionais** definem como aparecem datas, horas, números e moeda. É possível adicionar mais de um *layout* de teclado e alternar com **Windows + Barra de espaços**. Se a tecla de acento sai errada, quase sempre o *layout* ativo é outro.

Exemplo: o notebook de um intercambista mostra aspas no lugar do cê-cedilha. Ele tecla Windows + Barra de espaços e volta ao teclado em português do Brasil (ABNT2).

## Jogos

A categoria **Jogos** reúne:

- **Barra de Jogos** (*Xbox Game Bar*), uma sobreposição aberta por **Windows + G**, com medidores de desempenho, áudio e captura;
- **Capturas**, que define pasta, qualidade e duração das gravações;
- **Modo de Jogo**, que reduz atividades em segundo plano para priorizar o jogo.



A barra também grava a janela de outros programas, embora tenha sido pensada para jogos. A gravação registra um aplicativo por vez, e não a área de trabalho inteira. Em computadores administrados por uma organização, esses recursos podem estar desligados. Quem não joga pode desativar a abertura da barra na própria categoria.

Exemplo: o monitor Evandro quer mostrar a um colega como usar um programa. Ele abre a janela do programa, tecla Windows + G e grava a demonstração, que vai para a pasta de capturas dentro de Vídeos.

## Acessibilidade

A categoria **Acessibilidade**, aberta por **Windows + U**, reúne recursos para pessoas com limitações visuais, auditivas ou motoras, e úteis a qualquer um. Está dividida em visão, audição e interação.

| Grupo | Recursos |
| --- | --- |
| Visão | tamanho do texto, efeitos visuais, ponteiro, cursor de texto, Lupa, filtros de cor, temas de contraste, Narrador |
| Audição | áudio mono, aparelhos auditivos, legendas |
| Interação | fala, teclado, mouse, controle com os olhos |

### Lupa e Narrador

A **Lupa** amplia a tela inteira, uma lente em torno do ponteiro ou uma faixa ancorada. **Windows + sinal de mais** a liga e aproxima; **Windows + sinal de menos** afasta; **Windows + Esc** a fecha. Ela também permite inverter cores e ler texto em voz alta.

O **Narrador** é o leitor de tela do Windows: descreve em voz o que está na tela, para quem não enxerga ou enxerga pouco. É ligado ou desligado por **Windows + Ctrl + Enter**.

> [!pegadinha] Ampliar ou ler
> **Lupa** aumenta a imagem. **Narrador** lê em voz alta. Mudar o **tamanho do texto** aumenta as letras de forma permanente, sem lente.

### Teclado e outros recursos

Três auxílios de teclado são muito cobrados:

- **Teclas de aderência**: permitem digitar combinações pressionando uma tecla de cada vez;
- **Teclas de filtragem**: ignoram toques repetidos ou muito breves;
- **Teclas de alternância**: emitem som ao acionar Caps Lock, Num Lock ou Scroll Lock.

Há ainda o **teclado virtual** na tela, a **digitação por voz** (**Windows + H**), as **legendas ao vivo** e os **filtros de cor**, voltados ao daltonismo. Os **temas de contraste** aumentam a diferença entre texto e fundo.

Exemplo: o veterano Honório, com um braço imobilizado, liga as teclas de aderência. Ele aperta Ctrl, solta e depois aperta C, e o texto é copiado.

> [!bizu] Aderir, filtrar, alternar
> **Aderência** segura a tecla modificadora, **filtragem** descarta tremores e **alternância** avisa com som.

## Privacidade e segurança

Essa categoria controla a proteção do computador e o acesso a dados.

- **Segurança do Windows**: antivírus, firewall e proteção de contas e de aplicativos.
- **Localizar meu dispositivo**: com o recurso ativado e conta Microsoft, o aparelho envia a localização, consultável pela internet em caso de perda.
- **Permissões do Windows**: identificador de anúncios, reconhecimento de fala, personalização de escrita, **diagnóstico e comentários**, histórico de atividade e **permissões de pesquisa**.
- **Permissões de aplicativos**: localização, câmera, microfone, notificações, contatos, calendário, e-mail, mensagens e outras.

Cada permissão pode ser desligada para todos ou aplicativo por aplicativo. Há um nível mínimo de dados de diagnóstico obrigatório; o envio de dados opcionais é escolha do usuário.

Exemplo: depois de uma reunião, a relatora Antonieta percebe o ícone do microfone na barra de tarefas. Ela abre **Privacidade e segurança > Microfone** e retira o acesso do aplicativo que não deveria gravar.

> [!atencao] Permissão não é instalação
> Retirar a permissão de câmera de um programa não o desinstala: só impede o acesso ao recurso.

## Windows Update

O **Windows Update** busca e instala atualizações. As **de qualidade**, em geral mensais, corrigem falhas e vulnerabilidades. As **de recursos**, anuais, trazem novidades. Ele também pode distribuir drivers.

| Opção | Efeito |
| --- | --- |
| Verificar se há atualizações | consulta imediata |
| Obter as atualizações mais recentes | recebe novidades assim que liberadas |
| Pausar atualizações | adia por algumas semanas |
| Histórico de atualizações | lista o instalado e permite desinstalar alguns pacotes |
| Opções avançadas | horas ativas, reinicialização, atualizações opcionais, otimização de entrega |
| Programa Windows Insider | versões prévias para testes |

As **horas ativas** indicam o período de uso, no qual o sistema evita reiniciar sozinho. A pausa é temporária: encerrado o prazo, o computador precisa instalar o que ficou pendente. Em máquinas de uma organização, algumas opções podem estar bloqueadas por política.

> [!pegadinha] Pausar não é desativar
> A pausa tem **prazo**. Manter o sistema atualizado fecha falhas exploradas por invasores.

## Mapa da seção

A tabela associa o objetivo ao recurso.

| Objetivo | Recurso | Atalho ou caminho |
| --- | --- | --- |
| Entrar com o rosto | Windows Hello | Contas > Opções de entrada |
| Levar preferências a outro PC | Backup do Windows | Contas |
| Trocar o teclado | Idioma e região | Windows + Barra de espaços |
| Ampliar a tela | Lupa | Windows + sinal de mais |
| Ouvir a tela | Narrador | Windows + Ctrl + Enter |
| Ajustes de acessibilidade | Acessibilidade | Windows + U |
| Controlar câmera e microfone | Privacidade e segurança | permissões de aplicativos |
| Corrigir vulnerabilidades | Windows Update | Configurações |

### Para fixar
- O Windows Hello permite entrar por rosto, impressão digital ou PIN, e a biometria fica no dispositivo.
- O PIN vale apenas no aparelho em que foi criado e não substitui a senha da conta fora dele.
- O bloqueio dinâmico usa um aparelho Bluetooth emparelhado para bloquear o computador.
- O Backup do Windows usa a conta Microsoft e o OneDrive para guardar pastas, aplicativos lembrados e preferências.
- Windows + U abre a Acessibilidade, e Windows + sinal de mais liga a Lupa.
- O Narrador lê a tela em voz alta e é acionado por Windows + Ctrl + Enter.
- As permissões de câmera, microfone e localização podem ser definidas por aplicativo.
- No Windows Update, a pausa é temporária, e as horas ativas evitam reinicialização durante o uso.
