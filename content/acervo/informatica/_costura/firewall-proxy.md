# Matéria-prima da costura de informatica/firewall-proxy

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/a04/s04

A evolução das ameaças cibernéticas evidenciou as limitações dos filtros de pacotes estáticos convencionais. Analisar apenas portas lógicas e endereços IP de forma isolada mostrou-se insuficiente para conter ataques modernos que exploram protocolos legítimos. As organizações necessitam de ferramentas capazes de rastrear o contexto de cada conexão, intermediar requisições em nível de aplicação e inspecionar profundamente a carga útil dos dados.

A segurança perimetral contemporânea apoia-se em três pilares tecnológicos avançados: os filtros de estado de sessão (*stateful*), os servidores intermediários do tipo proxy e os Firewalls de Próxima Geração (NGFW). Este capítulo disseca os mecanismos de inspeção dinâmica de sessões ativas, analisa o papel do proxy na filtragem e armazenamento em cache, e detalha os recursos de inspeção profunda de pacotes e controle de aplicações dos NGFWs.

> [!objetivos]
> - Compreender a arquitetura e a operação dinâmica do Filtro de Estado de Sessão (*Stateful Packet Inspection*).
> - Analisar o funcionamento de servidores proxy na camada de aplicação, diferenciando suas atribuições de controle e cache das redes VPN.
> - Conhecer o papel dos Web Application Firewalls (WAF) na proteção de portais e sistemas corporativos web.
> - Dominar os conceitos fundamentais dos Firewalls de Próxima Geração (NGFW), incluindo inspeção profunda de pacotes (DPI) e controle de aplicações.
> - Contrastar as soluções corporativas NGFW com os dispositivos unificados do tipo UTM (*Unified Threat Management*).

### Mapa e Para fixar de informatica/a04/s04

## Mapa do capítulo

```mermaid Panorama Comparativo de Tecnologias Perimetrais
flowchart TD
    A["Evolução dos Mecanismos de Filtragem"] --> B["Filtro Stateful (Camadas 3 e 4)"]
    A --> C["Servidor Proxy (Camada 7)"]
    A --> D["NGFW: Próxima Geração (Multicamadas)"]

    B --> E["Tabela de Estados na Memória RAM"]
    B --> F["Portas Dinâmicas para Retorno Legítimo"]

    C --> G["Intermediação: Sem Conexão Direta"]
    C --> H["Cache Local: Economia de Banda"]
    C --> I["WAF: Proteção Específica para Servidores Web"]

    D --> J["DPI: Inspeção Profunda da Carga Útil"]
    D --> K["Controle Granular por Aplicação Real"]
    D --> L["IPS Integrado e Consciência de Usuário"]
```

| Tecnologia de Segurança | Camada OSI Predominante | Mecanismo Central de Proteção |
|---|---|---|
| **Filtro Stateful** | Camadas 3 e 4 (Rede / Transporte) | Tabela de estados de sessão ativa na memória RAM |
| **Servidor Proxy** | Camada 7 (Aplicação) | Intermediação de conexões, filtragem de URLs e cache local |
| **Web Application Firewall (WAF)** | Camada 7 (Aplicação HTTP/HTTPS) | Proteção de servidores web contra injeção SQL e XSS |
| **Firewall NGFW** | Multicamadas (Camadas 2 a 7 com DPI) | Inspeção profunda da carga útil, controle de apps e IPS nativo |
| **Plataforma UTM** | Multicamadas simplificada | Solução multifuncional serial para redes de menor porte |

### Para fixar

- O filtro de estado de sessão (*stateful*) combina dados de cabeçalho com uma Tabela de Estados de conexões ativas na RAM.
- No firewall stateful, respostas a solicitações legítimas iniciadas internamente são autorizadas dinamicamente.
- O filtro stateful descarta pacotes forjados externos que tentam simular respostas sem registro prévio de sessão.
- O servidor proxy atua na camada de aplicação como intermediário obrigatório, quebrando a comunicação direta entre nós.
- A função de cache do proxy entrega cópias locais de arquivos requisitados, poupando largura de banda da organização.
- O servidor proxy mascara o endereço IP do cliente, mas não implementa criptografia ponta a ponta nativa.
- O Web Application Firewall (WAF) protege aplicações web contra ataques sofisticados de injeção SQL e cross-site scripting (XSS).
- O NGFW realiza inspeção profunda de pacotes (DPI), analisando a carga útil e detectando malwares durante a transmissão.
- O NGFW identifica a aplicação real em execução independentemente da porta lógica utilizada na conexão.
- O NGFW integra prevenção de intrusões (IPS), controle baseado na identidade do usuário e correlação de ameaças em nuvem.
