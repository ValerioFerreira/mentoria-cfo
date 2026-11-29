---
id: "informatica/windows-painel-controle"
titulo: "Windows 11: Painel de Controle"
objetivo: "Localizar no Painel de Controle do Windows 11 as ferramentas de cada categoria e diferenciá-lo do aplicativo Configurações."
materias: ["informatica"]
base: [{"aula": "informatica/a12", "paginas": "62-73"}]
edital: ["geral:6.4", "geral:5.5", "pcpe:1.3"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-05"
fontes: ["Atalhos de teclado no Windows — https://support.microsoft.com/pt-br/windows/atalhos-de-teclado-no-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec — consultado em 2026-11-24"]
notas: "Itens que hoje redirecionam para Configurações estão sinalizados no texto; não conferidos em máquina."
---

O **Painel de Controle** é a ferramenta clássica de ajustes do Windows. No Windows 11, ele convive com o aplicativo **Configurações**, mais novo, e ainda concentra opções técnicas. As questões pedem a **categoria** em que se encontra um recurso, como impressoras, programas, *firewall* ou formatos de data.

> [!objetivos]
> - Abrir o Painel de Controle e escolher o modo de exibição.
> - Diferenciá-lo do aplicativo Configurações.
> - Associar cada ferramenta à categoria correta.
> - Instalar e ajustar periféricos pelas opções de *hardware*.

## Conceito e acesso

O Painel reúne **itens** (miniaplicativos) que alteram o funcionamento do sistema: rede, segurança, dispositivos, contas, programas e região. A Microsoft vem transferindo funções para **Configurações**, e muitos links antigos hoje abrem a página nova. Mesmo assim, o Painel continua presente e é muito usado por técnicos.

Para abri-lo:

- digite **Painel de Controle** na pesquisa do menu Iniciar;
- tecle **Windows + R**, digite `control` e confirme;
- procure-o nas ferramentas do sistema ou crie um atalho na área de trabalho, pelas configurações de ícones.

No canto superior, a opção **Exibir por** alterna entre **Categoria**, **Ícones grandes** e **Ícones pequenos**. Nos modos de ícones, todos os itens aparecem em uma lista única. Há também uma **caixa de pesquisa** própria.

A tabela compara os dois ambientes.

| Aspecto | Painel de Controle | Configurações |
| --- | --- | --- |
| Origem | versões antigas do Windows | surgiu no Windows 8 |
| Aparência | janelas clássicas | interface moderna, adaptada ao toque |
| Atalho comum | `control` em Executar | Windows + I |
| Papel atual | ajustes antigos e técnicos | principal para o dia a dia |

> [!pegadinha] Os dois coexistem
> No Windows 11, o Painel de Controle **não foi removido**. Desconfie de afirmativa que o declare inexistente.

Na exibição por categoria, são oito grupos, mostrados no esquema.

```mermaid Categorias do Painel de Controle
mindmap
  root((Painel de Controle))
    Sistema e Segurança
    Rede e Internet
    Hardware e Sons
    Programas
    Contas de Usuário
    Aparência e Personalização
    Relógio e Região
    Facilidade de Acesso
```

## Sistema e Segurança

É a categoria mais ampla, voltada à saúde e à proteção da máquina.

| Item | Função |
| --- | --- |
| Segurança e Manutenção | alertas sobre proteção, cópias e falhas; acesso ao Controle de Conta de Usuário |
| Windows Defender Firewall | filtrar o tráfego de rede e liberar aplicativos |
| Sistema | dados do computador; em versões atuais, leva à página Sobre |
| Opções de Energia | planos de energia e ação dos botões |
| Histórico de Arquivos | cópias periódicas de arquivos pessoais |
| Backup e Restauração (Windows 7) | cópias e imagem do sistema, no modelo antigo |
| Criptografia de Unidade de Disco BitLocker | proteger unidades por criptografia |
| Espaços de Armazenamento | combinar discos em um volume, com opção de redundância |
| Pastas de Trabalho | sincronizar arquivos de uma organização |
| Ferramentas do Windows | utilitários administrativos |

Os **planos de energia** definem quando a tela se apaga, quando o computador suspende e o que fazem o botão de ligar e a tampa. É ali, em "Escolher a função dos botões de energia", que se pode incluir a **hibernação** no menu de desligamento.

Entre as **Ferramentas do Windows** estão o Visualizador de Eventos, o Agendador de Tarefas, o Gerenciamento do Computador e utilitários de disco, com atalhos como o de **liberar espaço em disco** (Limpeza de Disco) e o de desfragmentar unidades.

Exemplo: a escriturária Doroteia quer cópias automáticas dos documentos num disco externo. No Painel, ela entra em **Sistema e Segurança > Histórico de Arquivos** e ativa o recurso.

> [!atencao] BitLocker e Histórico
> **BitLocker** cifra a unidade contra acesso indevido. **Histórico de Arquivos** copia arquivos para recuperá-los. Um protege contra intrusos; o outro, contra perda.

## Rede e Internet

| Item | Função |
| --- | --- |
| Central de Rede e Compartilhamento | ver a conexão ativa, configurar redes e o compartilhamento de arquivos e impressoras |
| Opções da Internet | ajustes herdados do Internet Explorer: página inicial, histórico, cookies, segurança e *proxy* |

As **Opções da Internet** continuam no sistema por causa de aplicações antigas e de ajustes de rede que alguns programas aproveitam, embora o navegador Internet Explorer esteja desativado. Na Central de Rede, o link para alterar as configurações do adaptador abre a lista de placas de rede, onde se editam propriedades como o endereço **IP** e o **DNS**.

O **compartilhamento** permite que outros computadores da rede acessem pastas e impressoras. Na Central, as opções avançadas ligam ou desligam a **descoberta de rede** e o compartilhamento de arquivos conforme o perfil. Em rede pública, o recomendável é mantê-los desligados.

Exemplo: dois computadores da mesma sala precisam usar uma única impressora. O responsável liga o compartilhamento no perfil de rede privada e libera o aparelho para a vizinha de mesa.

## Hardware e Sons

Aqui ficam os periféricos, isto é, os aparelhos ligados ao computador.

| Item | Função |
| --- | --- |
| Dispositivos e Impressoras | ver aparelhos e impressoras, definir a padrão |
| Gerenciador de Dispositivos | estado do *hardware* e dos drivers |
| Reprodução Automática | ação ao inserir CD, pendrive ou cartão |
| Som | dispositivos de reprodução e gravação, sons de eventos |
| Opções de Energia | os mesmos planos da categoria anterior |

Em versões recentes, o item de dispositivos e impressoras pode abrir a página correspondente das Configurações.

Para **instalar um periférico**, o caminho usual é conectá-lo: o Windows tenta reconhecê-lo (**Plug and Play**) e instala o **driver**, programa que faz a comunicação com o aparelho. Se isso falhar, usa-se o instalador do fabricante ou o assistente de adição de dispositivo ou impressora. No Gerenciador de Dispositivos, pode-se **atualizar, reverter, desabilitar** ou **desinstalar** o driver. Em **Som**, escolhe-se qual saída e qual microfone serão o padrão.

Exemplo: o auxiliar Leônidas liga uma impressora nova por USB. O Windows a reconhece, e ele a define como padrão em Dispositivos e Impressoras.

> [!pegadinha] Impressora é Hardware
> Impressoras ficam em **Hardware e Sons**. A categoria **Programas** trata de *software*.

## Programas

| Item | Função |
| --- | --- |
| Programas e Recursos | **desinstalar, alterar ou reparar** programas; ver atualizações instaladas |
| Ativar ou desativar recursos do Windows | ligar componentes como .NET Framework, Hyper-V ou Área Restrita |
| Programas Padrão | escolher o que abre cada tipo de arquivo ou protocolo |

A mesma área dá acesso a opções de **compatibilidade** para programas feitos para versões antigas. Os recursos disponíveis dependem da edição: o Hyper-V, por exemplo, não aparece na Home.

Excluir a pasta de um programa não o desinstala. O desinstalador remove arquivos e registros de forma correta.

Em **Programas e Recursos**, a lista mostra nome, editor, data de instalação e tamanho. O usuário seleciona o item e escolhe a ação oferecida pelo instalador. Nem todo programa permite reparo. Aplicativos obtidos pela Microsoft Store costumam ser removidos pela página de aplicativos das Configurações.

Exemplo: após uma falha, o suporte seleciona o pacote de escritório e escolhe **Alterar** ou reparar, sem apagar os documentos criados.

## Contas de Usuário

| Item | Função |
| --- | --- |
| Contas de Usuário | mudar o nome e o tipo (administrador ou padrão), gerenciar outras contas, ajustar o controle de conta |
| Gerenciador de Credenciais | ver e remover senhas salvas, em **credenciais da Web** e **credenciais do Windows** |
| Email (Microsoft Outlook) | perfis e contas do Outlook, quando instalado |

O **tipo** da conta decide o alcance das ações: **administrador** muda o sistema; **padrão** cuida do próprio perfil. A criação de novas contas, no Windows 11, leva à área de contas do aplicativo Configurações.

O **Gerenciador de Credenciais** serve para conferir ou apagar uma senha antiga guardada, por exemplo a de uma pasta de rede cuja senha mudou. Sem remover a credencial velha, o sistema pode continuar tentando usá-la e recusar o acesso. As credenciais salvas pelo navegador seguem também as opções do próprio navegador.

Em computadores de uma organização, parte dessas opções pode estar bloqueada pelo administrador.

## Aparência e Personalização

| Item | Função |
| --- | --- |
| Barra de Tarefas e Navegação | comportamento da barra |
| Central de Facilidade de Acesso | recursos de acessibilidade |
| Opções do Explorador de Arquivos | clique simples ou duplo, itens ocultos, extensões |
| Fontes | ver, instalar e excluir fontes |

Nas **Opções do Explorador de Arquivos**, a guia de modo de exibição controla a exibição de **arquivos ocultos** e a ocultação de **extensões conhecidas**. A guia geral define em que local o Explorador abre.

Ajustes como plano de fundo, cores, resolução e protetor de tela são hoje feitos principalmente em **Configurações** (Personalização e Sistema). O protetor de tela ainda abre uma janela clássica.

Essa categoria perdeu espaço para a página **Personalização** das Configurações, mas ainda é citada em prova pelos itens acima. Mostrar as **extensões** ajuda a reconhecer um arquivo executável disfarçado de documento. As alterações nas opções de pasta valem para o usuário atual. O botão que restaura os padrões desfaz os ajustes de exibição.

Exemplo: para localizar uma pasta oculta, a secretária marca a exibição de arquivos ocultos nas Opções do Explorador de Arquivos e, ao terminar, volta ao padrão.

## Relógio e Região

| Item | Função |
| --- | --- |
| Data e Hora | data, hora, fuso, sincronização com servidor da internet e relógios adicionais |
| Região | formatos de data, hora, números e moeda |

Mudar a **região** altera como os valores são **exibidos**, afetando programas que seguem o padrão do sistema, como planilhas. Não traduz o sistema.

Exemplo: se uma planilha mostra a data no formato mês/dia/ano, o ajuste está em **Região**, escolhendo o formato do Brasil.

> [!bizu] Quando ou como
> **Data e Hora** define **que horas são**. **Região** define **como escrever** datas e valores.

Em **Data e Hora**, a sincronização automática com um servidor mantém o relógio certo, o que importa para registros de sistema, certificados de sites e agendamentos. Acrescentar relógios de outros fusos ajuda quem se comunica com pessoas de outras regiões. Em **Região**, o botão de configurações adicionais permite definir o símbolo da moeda, o separador decimal e o formato curto da data. Alterar esses padrões pode mudar a forma como uma planilha interpreta o que é digitado.

## Facilidade de Acesso

A **Central de Facilidade de Acesso** reúne auxílios para limitações visuais, auditivas ou motoras: **Narrador** (leitor de tela), **Lupa**, **Teclado Virtual**, alto contraste e ajustes de mouse e teclado, como as **teclas de aderência**. O **Reconhecimento de Fala** permite configurar o microfone e treinar comandos de voz. Nas Configurações, o nome equivalente é **Acessibilidade**, aberta por **Windows + U**.

> [!atencao] Nome antigo e nome novo
> No Painel aparece **Facilidade de Acesso**; no aplicativo Configurações, **Acessibilidade**.

Cada recurso atende a uma necessidade. O **Narrador** lê em voz alta o conteúdo da tela. A **Lupa** amplia uma área. O **Teclado Virtual** permite digitar com o mouse ou o toque. As **teclas de aderência** facilitam combinações para quem não consegue segurar duas teclas. O alto contraste destaca texto e fundo.

Exemplo: um colega com baixa visão passa a usar a Lupa e o alto contraste. Ambos podem ser ligados sem instalar programa algum.

## Mapa da seção

A tabela resume a localização.

| Procurando | Categoria |
| --- | --- |
| Firewall, energia, BitLocker, backup | Sistema e Segurança |
| Compartilhamento e *proxy* | Rede e Internet |
| Impressoras, som, drivers | Hardware e Sons |
| Desinstalar e programas padrão | Programas |
| Senhas salvas e tipo de conta | Contas de Usuário |
| Itens ocultos e fontes | Aparência e Personalização |
| Fuso e formato de moeda | Relógio e Região |
| Narrador e Lupa | Facilidade de Acesso |

### Para fixar
- O Painel de Controle continua no Windows 11 ao lado do aplicativo Configurações.
- O comando control, na caixa Executar, abre o Painel de Controle.
- A exibição pode ser por categoria, ícones grandes ou ícones pequenos.
- Firewall, opções de energia, BitLocker e Histórico de Arquivos estão em Sistema e Segurança.
- Impressoras, som e drivers estão em Hardware e Sons.
- A desinstalação de programas é feita em Programas e Recursos.
- O Gerenciador de Credenciais guarda credenciais da Web e do Windows.
- Região define os formatos de data, número e moeda, e Data e Hora define o relógio e o fuso.
