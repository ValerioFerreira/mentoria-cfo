---
id: "informatica/nuvem-servicos-implantacao"
titulo: "Computação em nuvem: modelos de serviço e de implantação"
objetivo: "Distinguir IaaS, PaaS e SaaS e os quatro modelos de implantação, indicando quem controla o quê em cada um."
materias: ["informatica"]
base: [{"aula": "informatica/a13", "paginas": "19-32"}]
edital: ["geral:2.4", "pcpe:3.1", "pcpe:3.5"]
prerequisitos: ["informatica/nuvem-conceitos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-01"
fontes: ["The NIST Definition of Cloud Computing (SP 800-145) — https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf — consultado em 2026-11-22", "Shared Responsibility Model — https://aws.amazon.com/compliance/shared-responsibility-model/ — consultado em 2026-11-22"]
notas: ""
---

Na computação em nuvem, a pergunta central é: o que o cliente recebe pronto e o que ele ainda precisa cuidar? A resposta define os **modelos de serviço**: infraestrutura (IaaS), plataforma (PaaS) e software (SaaS). Já os **modelos de implantação** respondem a outra pergunta: quem pode usar aquela nuvem e onde ela fica? São quatro: pública, privada, híbrida e comunitária. Esses dois grupos de conceitos são siglas e nomes fáceis de trocar, e é aí que as questões atacam.

> [!objetivos]
> - Descrever IaaS, PaaS e SaaS e dar um exemplo de cada um.
> - Indicar, em cada modelo de serviço, o que o cliente gerencia e o que cabe ao provedor.
> - Distinguir nuvem pública, privada, híbrida e comunitária.
> - Reconhecer as siglas "como serviço" menos comuns e seus significados.

## Quem gerencia o quê

Uma solução de informática é feita de camadas empilhadas. Embaixo estão a rede, o armazenamento e os servidores físicos. Em cima da máquina física vem a virtualização, que a divide em máquinas virtuais. Depois chegam o sistema operacional, os programas intermediários (*middleware*), o ambiente de execução das linguagens, os dados e, por fim, a aplicação que o usuário abre.

Na infraestrutura própria (*on-premises*), a organização cuida de todas as camadas. Na nuvem, o provedor assume uma parte delas. O que muda de um modelo de serviço para outro é **até que altura** o provedor sobe.

A tabela mostra quem cuida de cada camada em cada situação. A divisão segue o desenho mais usado pelos manuais, e pode variar um pouco de um fabricante para outro.

| Camada | Própria | IaaS | PaaS | SaaS |
| --- | --- | --- | --- | --- |
| Rede, armazenamento, servidores | Cliente | Provedor | Provedor | Provedor |
| Virtualização | Cliente | Provedor | Provedor | Provedor |
| Sistema operacional | Cliente | Cliente | Provedor | Provedor |
| Middleware e ambiente de execução | Cliente | Cliente | Provedor | Provedor |
| Dados | Cliente | Cliente | Cliente | Cliente* |
| Aplicação | Cliente | Cliente | Cliente | Provedor |

Em SaaS, o asterisco indica que os dados continuam sendo do cliente, mesmo que o provedor guarde e proteja a infraestrutura onde eles estão. O cliente é quem decide o que colocar e com quem compartilhar.

> [!atencao] Quanto mais alto, menos trabalho
> A ordem de comodidade é IaaS, depois PaaS, depois SaaS. Do IaaS para o SaaS, aumenta a parte do provedor e diminui a do cliente. Em contrapartida, diminui também a liberdade de personalizar o ambiente.

## IaaS: infraestrutura como serviço

No **IaaS** (*Infrastructure as a Service*), o provedor entrega os blocos básicos da computação: capacidade de processamento, armazenamento e rede. O cliente não vê nem toca os equipamentos físicos. Em vez disso, ele recebe máquinas virtuais, instala o sistema operacional que quiser e roda nelas os programas que desejar.

O cliente controla o sistema operacional, o armazenamento virtual e as aplicações que instala. Pode ter controle limitado de alguns itens de rede, como as regras de firewall do servidor virtual. Ele **não** controla a infraestrutura física que sustenta tudo isso.

A grande vantagem é a liberdade de configuração. Quem precisa de pouco processamento e muita memória pede exatamente isso. Quem precisa de uma máquina potente por algumas horas contrata e depois encerra. O custo é maior responsabilidade: o cliente atualiza o sistema operacional, instala correções de segurança e administra o que roda na máquina.

São exemplos de IaaS as máquinas virtuais oferecidas por grandes provedores, como o Amazon EC2, as máquinas virtuais do Microsoft Azure e o Google Compute Engine.

> [!exemplo] Um trabalho de cálculo pesado
> Uma universidade precisa simular, por três dias, o comportamento de uma estrutura metálica. O computador do laboratório levaria semanas. A equipe aluga em um provedor um servidor virtual com muitos núcleos de processamento, instala o programa de simulação, roda o cálculo e encerra o contrato no quarto dia. A conta cobre apenas os dias de uso. Foi IaaS: a equipe escolheu a máquina, instalou o programa e cuidou da configuração.

> [!pegadinha] IaaS não é plataforma de desenvolvimento
> O texto "o cliente cria aplicações usando linguagens, bibliotecas, serviços e ferramentas suportados pelo fornecedor" descreve o **PaaS**, não o IaaS. No IaaS, o cliente recebe a máquina "vazia" e monta tudo.

## PaaS: plataforma como serviço

No **PaaS** (*Platform as a Service*), o provedor entrega um ambiente pronto para desenvolver, testar e executar aplicações. O cliente leva o seu código, ou usa programas que ele mesmo criou ou adquiriu, e o provedor cuida de tudo que está embaixo: rede, servidores, armazenamento, sistema operacional e ambiente de execução.

O cliente controla as aplicações que implanta e, possivelmente, algumas configurações do ambiente em que elas rodam. Ele não administra a infraestrutura nem o sistema operacional.

O PaaS é o modelo dos programadores. Montar um ambiente de desenvolvimento do zero exige instalar linguagens, bibliotecas, bancos de dados e ferramentas de teste. No PaaS, isso já vem pronto, e várias pessoas podem trabalhar juntas no mesmo projeto. A equipe se concentra no programa, não nos servidores.

São exemplos de PaaS o Google App Engine, o Microsoft Azure App Service e o Heroku.

> [!exemplo] Um aplicativo para a escala de plantão
> Uma equipe de tecnologia de uma instituição desenvolve um sistema para organizar a escala de plantão dos funcionários. Em vez de comprar servidores, contrata uma plataforma na nuvem. Ela escreve o código, publica o sistema e o provedor cuida dos servidores, do sistema operacional e das atualizações da infraestrutura. É PaaS.

## SaaS: software como serviço

No **SaaS** (*Software as a Service*), o provedor entrega o programa pronto para uso, funcionando na nuvem. O cliente o acessa por um navegador ou por um aplicativo, sem instalar nada de pesado e sem se preocupar com a infraestrutura. O provedor cuida de tudo: da rede à aplicação.

O cliente só faz ajustes de uso, como escolher idioma, criar usuários ou definir permissões. Ele não gerencia a infraestrutura, o sistema operacional nem o código da aplicação.

A maior parte dos serviços que as pessoas conhecem é SaaS: o e-mail em navegador, os editores de texto e de planilha online, os serviços de armazenamento de arquivos (como o Google Drive, o OneDrive e o iCloud), os sistemas de relacionamento com clientes, como o Salesforce, e as suítes de escritório por assinatura, como o Microsoft 365 em sua versão web.

Os serviços SaaS costumam ser **multi-inquilino**: o mesmo sistema atende muitos clientes ao mesmo tempo, com os dados de cada um separados.

> [!exemplo] E-mail da instituição
> Um setor deixa de manter um servidor próprio de e-mail e passa a usar o serviço de correio de um grande provedor, acessado pelo navegador. Os funcionários só abrem a caixa de entrada. Atualização, espaço em disco e segurança do servidor deixam de ser tarefa do setor. É SaaS.

> [!pegadinha] SaaS não instala nem programa
> Uma assertiva que diga que, no SaaS, o cliente gerencia o sistema operacional e implanta aplicações próprias sobre máquinas virtuais trocou o SaaS pelo IaaS. Outra, que diga que o cliente desenvolve o código e gerencia o ambiente de execução, trocou o SaaS pelo PaaS.

## Como os três se relacionam

Os modelos formam uma pilha. O IaaS fornece a infraestrutura básica. O PaaS é montado sobre ela e oferece ferramentas para desenvolver e executar programas. O SaaS é o resultado final: o programa pronto, que normalmente roda sobre uma plataforma e uma infraestrutura.

```mermaid Pilha dos modelos de serviço e quem os usa
flowchart TD
  A[Usuário final] -->|usa| S[SaaS: software pronto]
  D[Desenvolvedor] -->|constrói em| P[PaaS: plataforma]
  T[Equipe de TI] -->|configura| I[IaaS: infraestrutura]
  S -.roda sobre.-> P
  P -.roda sobre.-> I
```

O esquema mostra que cada modelo atende a um público: o usuário final usa o SaaS, o desenvolvedor trabalha no PaaS e a equipe de TI configura o IaaS. Um provedor **não precisa** oferecer os três modelos. Pode vender só um deles.

> [!bizu] A cozinha como analogia
> IaaS é alugar uma cozinha vazia e levar tudo. PaaS é alugar a cozinha com fogão, panelas e ingredientes: você só cozinha. SaaS é comprar a refeição pronta: você só come.

A tabela resume o que o cliente faz em cada modelo e traz exemplos.

| Modelo | O cliente recebe | Controla | Exemplos |
| --- | --- | --- | --- |
| IaaS | Máquinas, rede e armazenamento virtuais | Sistema operacional e aplicações | Amazon EC2, VMs do Azure |
| PaaS | Ambiente para criar e rodar aplicações | Suas aplicações e configurações | Google App Engine, Heroku |
| SaaS | Programa pronto em uso | Apenas ajustes de uso | E-mail web, Google Docs, Salesforce |

## Outros serviços "como serviço"

Os três modelos acima são os tradicionais e os mais cobrados. A nuvem, porém, oferece de tudo "como serviço". Esse padrão é chamado **XaaS** ("qualquer coisa como serviço"). Algumas siglas aparecem de vez em quando nas provas.

| Sigla | Significado | Ideia |
| --- | --- | --- |
| CaaS | Communication as a Service | Comunicação corporativa terceirizada: VoIP, mensagens, videoconferência |
| CaaS | Container as a Service | Ambiente gerenciado para rodar contêineres |
| DaaS | Data as a Service | Dados fornecidos sob demanda, de qualquer lugar |
| DaaS | Desktop as a Service | Área de trabalho virtual acessada pela rede |
| FaaS | Function as a Service | Executa trechos de código em resposta a eventos, sem gerenciar servidores |
| BDaaS | Big Data as a Service | Ferramentas e análises de grandes volumes de dados |
| TaaS | Testing as a Service | Testes de software feitos por um provedor |
| SECaaS | Security as a Service | Segurança, como antivírus e firewall, entregue pela nuvem |
| MaaS | Monitoring as a Service | Monitoramento de sistemas e redes |

Duas siglas têm mais de um sentido: CaaS e DaaS. O contexto da questão indica qual é. Se o enunciado fala de voz e videoconferência, é comunicação. Se fala de contêineres, é contêiner. Se fala de dados, é dado. Se fala de área de trabalho virtual, é desktop.

Desconfie das siglas inventadas. O examinador pode criar uma que não existe, como "Gold as a Service", só para testar se você reconhece os modelos reais. Se a sigla não é IaaS, PaaS, SaaS ou uma das variantes conhecidas, ela provavelmente é falsa.

## Modelos de implantação

Enquanto os modelos de serviço dizem *o que* é entregue, os de implantação dizem *para quem* e *onde* a nuvem existe. O NIST define quatro. A diferença está em quem é dono da infraestrutura, quem a administra e quem pode usá-la.

### Nuvem pública

A infraestrutura é aberta ao público em geral. Pertence a um provedor (uma empresa, uma universidade ou um órgão do governo) e fica nas instalações dele. Qualquer pessoa ou organização pode contratar o serviço, em geral por pagamento por uso. A infraestrutura é compartilhada entre muitos clientes, de forma isolada.

É o modelo mais popular, e seus exemplos mais conhecidos são a Amazon Web Services, o Microsoft Azure, o Google Cloud e a IBM Cloud. As vantagens são o baixo custo de entrada, a escala grande e a manutenção feita pelo provedor. As preocupações são a privacidade, o menor controle sobre o ambiente e o cumprimento de normas em setores muito regulados.

Pública **não** quer dizer gratuita nem restrita a órgãos públicos. Os provedores oferecem faixas gratuitas, mas depois cobram pelo que se usa.

> [!pegadinha] "Pública" não é "do governo"
> Uma afirmação que descreve a nuvem pública como projetada para órgãos públicos, de uso exclusivo da administração federal, estadual ou municipal, está errada. Isso descreve uma nuvem **privada** de governo. A pública é aberta a quem contratar.

### Nuvem privada

A infraestrutura é usada por uma **única organização**. Pode ser administrada pela própria organização, por um terceiro ou pelos dois em conjunto. Pode ficar dentro da organização ou fora dela, em um ambiente dedicado.

O acesso é restrito a quem for autorizado. A organização define como será a segurança, que ferramentas usar e como tratar os dados. O desempenho é mais previsível, porque os recursos não são divididos com outros clientes. Em compensação, o custo inicial e o de manutenção são altos, e a equipe técnica precisa ser capaz de operar o ambiente.

É a escolha típica de bancos, hospitais e órgãos públicos que lidam com dados sigilosos.

Atenção a um detalhe: privada não é, obrigatoriamente, interna. A nuvem privada pode estar fora do prédio da organização e ser operada por um terceiro. O que a define é o uso exclusivo por uma só organização, não o endereço do equipamento.

### Nuvem híbrida

É a composição de duas ou mais infraestruturas de nuvem distintas (privadas, comunitárias ou públicas). Cada uma continua sendo uma entidade própria, mas todas são unidas por tecnologia padronizada ou proprietária. Essa tecnologia permite **portabilidade** de dados e aplicações entre elas.

A ideia é aproveitar o melhor dos dois mundos. A organização mantém na nuvem privada o que é sensível, como cadastro de pessoal e dados sigilosos. Usa a nuvem pública para o que é menos crítico, ou para absorver picos de uso. Quando o ambiente próprio fica sem capacidade, o excesso de carga passa para a nuvem pública. Esse recurso se chama **estouro de nuvem** (*cloud bursting*).

A híbrida também ajuda uma organização a migrar aos poucos para a nuvem, sem desmontar tudo de uma vez. O ponto de atenção é a complexidade: é preciso integrar ambientes, alinhar políticas de segurança e monitorar tudo de forma centralizada.

> [!exemplo] Dados protegidos, site aberto
> Uma secretaria mantém o cadastro dos servidores em uma nuvem privada. O portal de notícias e o sistema de inscrição em eventos rodam numa nuvem pública, que recebe picos de acesso quando abre uma inscrição. Os dois ambientes trocam dados por meio de uma integração segura. A secretaria usa uma nuvem híbrida.

### Nuvem comunitária

A infraestrutura é compartilhada por organizações que têm **interesses em comum**, como missão, requisitos de segurança, política ou normas a cumprir. Pode pertencer a uma ou mais dessas organizações, a um terceiro ou a uma combinação deles. Pode ficar dentro ou fora das instalações.

O acesso é fechado à comunidade. Os custos são divididos entre os membros, o que a torna mais barata do que uma nuvem privada para cada um. Em compensação, exige boa governança, porque várias entidades precisam combinar regras e prioridades.

Imagine hospitais universitários que precisam seguir as mesmas normas de saúde e proteção de dados, ou tribunais que trocam informações entre si. Uma nuvem só deles faz sentido.

> [!pegadinha] Comunitária não é pública
> A frase "a nuvem comunitária é a infraestrutura provisionada para uso pelo público em geral" é falsa. Ela descreve a nuvem pública. A comunitária é restrita a um grupo com interesses comuns, e o acesso de quem não participa é barrado.

## Comparando os modelos de implantação

A tabela compara as quatro nuvens em cinco critérios que costumam aparecer nas provas.

| Critério | Pública | Privada | Híbrida | Comunitária |
| --- | --- | --- | --- | --- |
| Quem usa | Público em geral | Uma só organização | Combinação de ambientes | Organizações com interesses comuns |
| Quem opera | Provedor | Organização ou terceiro dedicado | Misto | Grupo, um membro ou terceiro |
| Custo | Baixo na entrada, por uso | Alto na entrada e na manutenção | Intermediário | Dividido entre os membros |
| Controle e segurança | Menor controle, boa segurança | Controle total | Varia conforme a parte usada | Regras definidas entre os membros |
| Capacidade de crescer | Muito grande | Restrita ao que a organização tem | Grande, graças à parte pública | Média |

Para guardar: **pública** é para qualquer um, **privada** é só para uma organização, **comunitária** é só para nós, com interesses iguais, e **híbrida** é a mistura de duas ou mais.

## Como escolher o modelo

Na vida real, a escolha não é só técnica. Três perguntas ajudam a decidir o modelo de implantação.

- **Que dados serão guardados?** Informações sigilosas ou sujeitas a regras rígidas pedem mais controle, e portanto nuvem privada, comunitária ou híbrida.
- **Quanto a demanda varia?** Quem tem picos grandes e imprevisíveis ganha muito com a escala da nuvem pública, ou com a híbrida e seu estouro de nuvem.
- **Quanto se pode investir?** A nuvem privada exige capital e equipe. A pública e a comunitária repartem esse custo.

O mesmo raciocínio vale para o modelo de serviço. Quem quer só usar um programa escolhe SaaS. Quem desenvolve sistemas próprios, sem querer cuidar de servidores, escolhe PaaS. Quem precisa de total liberdade para montar o ambiente escolhe IaaS.

## Mapa da seção

O esquema reúne os dois grupos de modelos e suas ligações com o que o cliente controla.

```mermaid Modelos de serviço e de implantação da nuvem
flowchart LR
  N[Nuvem] --> S[Modelos de serviço]
  N --> M[Modelos de implantação]
  S --> S1[IaaS: máquinas e rede]
  S --> S2[PaaS: plataforma de apps]
  S --> S3[SaaS: software pronto]
  M --> M1[Pública: qualquer um]
  M --> M2[Privada: uma organização]
  M --> M3[Híbrida: duas ou mais]
  M --> M4[Comunitária: interesses comuns]
```

### Para fixar

- IaaS entrega infraestrutura virtual; o cliente controla o sistema operacional e as aplicações que instala.
- PaaS entrega uma plataforma para desenvolver e executar aplicações; o cliente controla só as aplicações e algumas configurações.
- SaaS entrega o software pronto; o cliente só ajusta o uso e não gerencia infraestrutura nem sistema operacional.
- Cada modelo sobe uma camada: IaaS, PaaS e SaaS aumentam a parte do provedor e diminuem a do cliente.
- Um provedor de nuvem não precisa oferecer os três modelos de serviço.
- Nuvem pública é aberta a quem contratar e não se confunde com nuvem de órgão público.
- Nuvem privada serve a uma só organização e pode estar dentro ou fora dela.
- Nuvem híbrida junta duas ou mais nuvens com portabilidade entre elas; o estouro de nuvem (*cloud bursting*) é um exemplo de uso.
- Nuvem comunitária atende organizações com interesses comuns e é fechada a quem não participa.
