# Matéria-prima da costura de informatica/navegadores

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/c01/s01

A rotina operacional e pericial nas instituições de segurança pública demanda agilidade no uso de programas navegadores, segurança na execução de comandos de rede via terminal e pleno entendimento da conexão de periféricos. Neste capítulo, você estudará o funcionamento detalhado dos navegadores modernos, dominará os comandos essenciais do Prompt de Comando do Windows 11 e compreenderá a gestão de hardware e controladores de dispositivos.

> [!objetivos]
> Ao concluir este capítulo, você será capaz de:
> - Dominar a navegação privativa, a gestão de cookies e os atalhos de teclado nos navegadores.
> - Aplicar operadores avançados de pesquisa em motores de busca na Internet.
> - Executar comandos do Prompt de Comando para manipulação de arquivos, diagnóstico de rede e gestão de processos.
> - Classificar periféricos em dispositivos de entrada, saída e mistos.
> - Compreender a instalação de drivers, a tecnologia Plug and Play e a administração no Gerenciador de Dispositivos.

### Mapa e Para fixar de informatica/c01/s01

## Mapa do capítulo

```mermaid Sintese operacional de navegadores linha de comando e perifericos
flowchart TD
    Operacao["Operação no Sistema"] --> Nav["Navegadores: Edge, Chrome e Firefox"]
    Nav --> Priv["Modo Privativo: Apaga Rastros Locais / Não Anônimo"]
    Nav --> Atalhos["Atalhos: Ctrl+Shift+N, Ctrl+H, Ctrl+J, Ctrl+Shift+Del"]
    
    Operacao --> CMD["Prompt de Comando (cmd.exe)"]
    CMD --> Pastas["Arquivos e Pastas: dir, cd, md, rd /s, copy, del"]
    CMD --> RedeCMD["Diagnóstico de Rede: ipconfig, ping, tracert, nslookup"]
    CMD --> Reparo["Reparo: sfc /scannow, chkdsk, tasklist, taskkill"]
    
    Operacao --> Perif["Periféricos e Hardware"]
    Perif --> Tipos["Classificação: Entrada, Saída e Mistos (Armazenamento)"]
    Perif --> Conex["Conexões: USB (Hot Plug), HDMI, DisplayPort, Bluetooth"]
    Perif --> PnP["Driver e Plug and Play (Gerenciador devmgmt.msc)"]
```

### Para fixar

- O modo privativo descarta histórico, cookies e formulários ao fechar as janelas, mas não torna o usuário anônimo na Internet.
- O atalho Ctrl + Shift + N abre a navegação privativa no Edge e no Chrome, enquanto o Firefox adota Ctrl + Shift + P.
- O Prompt de Comando executa instruções sem diferenciar maiúsculas de minúsculas, utilizando rd /s para exclusão de pastas com conteúdo.
- O comando DELTREE não existe no Windows moderno, sendo uma armadilha frequente em provas desatualizadas.
- Os comandos ipconfig, ping, tracert e nslookup diagnosticam configurações de IP, conectividade, saltos de rota e resolução de nomes DNS.
- Dispositivos de armazenamento como pen drives e discos rígidos externos são classificados formalmente como periféricos mistos (entrada e saída).
- O padrão USB suporta conexão com o computador em funcionamento (hot plug), fornecendo simultaneamente energia elétrica e transmissão de dados.
- O driver é o software que permite a comunicação entre o sistema operacional e o hardware, sendo gerenciado pelo console devmgmt.msc.
