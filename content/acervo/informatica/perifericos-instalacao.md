---
id: "informatica/perifericos-instalacao"
titulo: "Instalação e configuração de periféricos"
objetivo: ""
materias: ["informatica"]
base: [{"complemento": "inf-navegadores-cmd-perifericos.md", "parte": "3. Instalação e configuração de periféricos"}]
edital: ["geral:5.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-53"
fontes: ["KUROSE, James F.; ROSS, Keith W. Redes de Computadores e a Internet: Uma Abordagem Top-Down. 8. ed. São Paulo: Pearson, 2021. · Pearson · consultado em 2026-10-31", "TANENBAUM, Andrew S.; WETHERALL, David J. Redes de Computadores. 5. ed. São Paulo: Pearson, 2011. · Pearson · consultado em 2026-10-31"]
notas: ""
costura: "pendente"
origem: [{"trecho": "informatica/c01/s01", "partes": ["Instalação e Configuração de Periféricos"]}]
blocos: [{"titulo": "Instalação e Configuração de Periféricos", "trecho": "informatica/c01/s01"}]
---
[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]

## Instalação e Configuração de Periféricos

### O que é periférico e como se classifica

**Periférico** é todo dispositivo **externo à placa-mãe/CPU** que se comunica com o computador. Classificação clássica:

*Tabela 10: Descrição operacional.*
| Tipo | Função | Exemplos |
|---|---|---|
| **Entrada** | Enviam dados **para** o computador | Teclado, mouse, **scanner**, webcam, microfone, leitor de código de barras, leitor biométrico |
| **Saída** | Recebem dados **do** computador | **Monitor**, impressora, caixas de som, projetor, fone de ouvido |
| **Entrada e saída (mistos)** | Fazem os dois | **Tela sensível ao toque**, impressora **multifuncional**, **HD/SSD externo, pendrive** (armazenamento), placa de rede, *headset* (fone + microfone) |

> [!pegadinha] Classificação de Periféricos de Armazenamento
> Dispositivos de **armazenamento** (HD, SSD, pendrive) são periféricos de **entrada e saída**, porque o computador **lê e grava** neles. A **impressora** é só de **saída**; a **multifuncional** (imprime e digitaliza) é **mista**.

### Conexões mais comuns

*Tabela 11: Descrição operacional.*
| Conexão | Característica |
|---|---|
| **USB** | Padrão universal para teclado, mouse, impressora, pendrive, HD externo. Suporta ***hot plug*** (conectar com o computador ligado). Fornece **energia** e dados |
| **USB Type-C** | É o formato do **conector** (reversível), **não** uma velocidade. Pode transportar USB 3.x, USB4, vídeo e carga |
| **HDMI** | **Vídeo digital + áudio** em um só cabo (monitor, TV, projetor) |
| **DisplayPort** | **Vídeo digital + áudio**, comum em monitores de alto desempenho |
| **VGA** | Vídeo **analógico** (legado), sem áudio |
| **DVI** | Vídeo, digital (e/ou analógico, conforme o tipo), sem áudio |
| **Bluetooth** | Sem fio, curto alcance (fones, teclados, mouses). exige **pareamento** |
| **Wi-Fi / Ethernet (RJ-45)** | Redes sem fio e com cabo |
| **P2 (*jack* 3,5 mm)** | Áudio analógico (fone/microfone) |

**Velocidades de USB (taxa máxima teórica):**

*Tabela 12: Descrição operacional.*
| Padrão | Taxa |
|---|---|
| USB 2.0 | **480 Mbps** |
| USB 3.2 Gen 1 (antigo USB 3.0) | **5 Gbps** |
| USB 3.2 Gen 2 (antigo USB 3.1) | **10 Gbps** |
| USB 3.2 Gen 2×2 | **20 Gbps** |
| USB4 | até **40 Gbps** |

Os padrões são **compatíveis entre si** (um pendrive USB 3.0 funciona em porta USB 2.0), mas a velocidade fica limitada pelo **elo mais lento** (porta, cabo ou dispositivo).

### Controladores de Dispositivos e Plug and Play
```mermaid Ciclo de deteccao e instalacao Plug and Play
flowchart LR
    Conexao["Periférico Conectado na Porta USB"] --> Deteccao["Windows Detecta Sinal Elétrico (PnP)"]
    Deteccao --> Ident["Identificação do Hardware (Vendor ID / Product ID)"]
    Ident --> Driver{"Driver Disponível no Windows / Update?"}
    Driver -- Sim --> Instala["Instalação Automática e Liberação de Uso"]
    Driver -- Não --> Alerta["Triângulo Amarelo no Gerenciador de Dispositivos"]
```


- **Driver (controlador de dispositivo)** é o **software** que ensina o sistema operacional a **se comunicar com um hardware**. Sem o driver correto, o dispositivo pode não funcionar ou funcionar com recursos limitados.
- ***Plug and Play* (PnP)**: recurso que **detecta automaticamente** o dispositivo ao ser conectado e **instala/configura o driver** (da própria biblioteca do Windows ou via **Windows Update**), sem o usuário precisar configurar manualmente.
- **Driver genérico** funciona para o básico (ex.: mouse e teclado). Recursos especiais (teclas extras, alta resolução, impressora multifuncional) exigem o **driver do fabricante**.
- **Boas práticas:** baixar drivers **do site do fabricante** (evitar sites de terceiros: podem trazer *malware*); preferir drivers com **assinatura digital**.

### Gerenciador de Dispositivos

Ferramenta que **lista todo o hardware** e permite gerenciar drivers. Para abrir: clique com o botão direito no botão **Iniciar** (ou **Win + X**) > **Gerenciador de Dispositivos**; ou **Win + R** > `devmgmt.msc`.

*Tabela 13: Descrição operacional.*
| Sinal na lista | Significado |
|---|---|
| **Triângulo amarelo com "!"** | Dispositivo com **problema** (driver ausente ou com erro) |
| **Seta para baixo** no ícone | Dispositivo **desabilitado** |
| **"Outros dispositivos" / "Dispositivo desconhecido"** | Hardware **sem driver** instalado |

**Ações (botão direito no dispositivo > ou aba "Driver" em Propriedades):**

- **Atualizar driver:** busca automaticamente ou instala a partir de um arquivo;
- **Reverter driver:** volta para a **versão anterior** (útil quando uma atualização causou problema);
- **Desabilitar dispositivo:** desliga sem remover o driver;
- **Desinstalar dispositivo:** remove o driver. ao reiniciar, o PnP pode reinstalá-lo;
- **Verificar alterações de hardware:** força o sistema a procurar novos dispositivos.

### Configurações do Windows 11 para periféricos

*Tabela 14: Descrição operacional.*
| Periférico | Onde configurar (Configurações) |
|---|---|
| **Bluetooth e outros dispositivos** | **Bluetooth e dispositivos** > **Adicionar dispositivo** (pareamento) |
| **Impressoras e scanners** | **Bluetooth e dispositivos** > **Impressoras e scanners** |
| **Monitor** | **Sistema** > **Tela** (resolução, escala, orientação, vários monitores) |
| **Som** | **Sistema** > **Som** (dispositivo de saída/entrada padrão, volume) |
| **Mouse** | **Bluetooth e dispositivos** > **Mouse** (botão principal, velocidade do ponteiro) |
| **Teclado e idioma** | **Hora e idioma** > **Idioma e região** (layout, ex.: Português (Brasil) ABNT2) |
| **Solução de problemas** | **Sistema** > **Solução de problemas** |

**Vários monitores:** o atalho **Win + P** abre as opções de projeção: **Somente a tela do PC**, **Duplicar**, **Estender** (a área de trabalho ocupa as duas telas) e **Somente a segunda tela**.

### Impressoras

- **Instalar:** conectar por USB (o PnP instala) ou, em **rede**, adicionar pelo **nome/endereço IP** em Impressoras e scanners > **Adicionar dispositivo**.
- **Impressora padrão:** a que recebe os trabalhos quando o usuário **não escolhe** outra. O Windows 11 pode gerenciá-la automaticamente (usa a última impressora utilizada no local); essa opção pode ser desligada.
- **Fila de impressão:** lista os trabalhos aguardando. É possível **pausar, reiniciar e cancelar** trabalhos. Se a fila trava, reinicia-se o serviço **Spooler de Impressão** (`services.msc`).
- **Compartilhamento:** a impressora pode ser compartilhada para outros computadores da rede.
- **Imprimir em arquivo:** **Microsoft Print to PDF** é uma "impressora virtual" que gera um PDF.

### Remover dispositivos com segurança

Antes de retirar uma unidade externa, use **Remover Hardware com Segurança e Ejetar Mídia** (ícone na área de notificação) ou **Ejetar** no Explorador de Arquivos. No Windows moderno as unidades removíveis costumam usar a política de **Remoção rápida**, que reduz o risco de perda de dados. **mesmo assim**, ejetar corretamente é a prática correta e o que a banca considera certo, sobretudo se houver cópia em andamento.

### O dispositivo não funciona: roteiro de solução

1. Conferir **cabo e porta** (testar **outra porta USB** e outro cabo);
2. Conferir **energia** (ligado, pilhas, bateria);
3. **Reiniciar** o computador e o dispositivo;
4. No **Gerenciador de Dispositivos**, ver se há "!" e **atualizar** o driver (ou **reverter**, se o problema surgiu após uma atualização);
5. Rodar a **Solução de problemas** do Windows;
6. Verificar o **Windows Update** e o **site do fabricante**.

### Resumo rápido: periféricos

- **Entrada** (teclado, mouse, scanner) · **saída** (monitor, impressora) · **mistos** (touch, multifuncional, HD externo).
- **Driver** = software que permite ao SO usar o hardware · **Plug and Play** = detecção e instalação automáticas.
- **Gerenciador de Dispositivos** (`devmgmt.msc`): atualizar, **reverter**, desabilitar, desinstalar; "!" = problema.
- **USB 2.0** = 480 Mbps · **USB 3.x** = 5/10/20 Gbps · **USB4** = até 40 Gbps · **Type-C** = formato do conector.
- **HDMI/DisplayPort** = vídeo + áudio · **VGA** = analógico, sem áudio.
- **Win + P** = modos de projeção · Impressoras: **Configurações > Bluetooth e dispositivos > Impressoras e scanners**.

[COSTURA: ## Mapa da seção e ### Para fixar]
