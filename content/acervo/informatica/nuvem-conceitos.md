---
id: "informatica/nuvem-conceitos"
titulo: "Computação em nuvem: conceito e características essenciais"
objetivo: "Definir computação em nuvem e distinguir suas cinco características essenciais, as vantagens e os cuidados do modelo."
materias: ["informatica"]
base: [{"aula": "informatica/a13", "paginas": "6-18"}]
edital: ["geral:2.4", "pcpe:3.1", "pcpe:3.5"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-01"
fontes: ["The NIST Definition of Cloud Computing (SP 800-145) — https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf — consultado em 2026-11-22", "Shared Responsibility Model — https://aws.amazon.com/compliance/shared-responsibility-model/ — consultado em 2026-11-22"]
notas: ""
---

Quando alguém diz que um arquivo está "na nuvem", ele não está num ponto do céu. Está em computadores de um centro de dados, ligados à internet e mantidos por uma empresa especializada. A computação em nuvem é o modelo que permite alugar poder de processamento, espaço de armazenamento, programas e outros recursos de informática, usando apenas a rede. É um dos temas mais cobrados em informática, porque mistura conceito, vocabulário em inglês e comparações fáceis de embaralhar.

> [!objetivos]
> - Explicar o que é computação em nuvem e por que o nome é uma metáfora.
> - Citar as vantagens do modelo e os cuidados que ele exige.
> - Reconhecer as cinco características essenciais definidas pelo NIST.
> - Distinguir escalabilidade de elasticidade e autosserviço de elasticidade.

## Por que se fala em nuvem

Durante décadas, os desenhos de redes de computadores usaram uma figura de nuvem para representar o que não interessava detalhar. Primeiro, a nuvem escondia a rede telefônica. Depois, passou a representar a internet inteira, com seus servidores, cabos e centros de dados. O desenhista só precisava mostrar que a informação entra de um lado e sai do outro.

Dessa figura nasceu a expressão. A palavra **nuvem** é uma metáfora para a internet: um lugar que o usuário não vê nem precisa conhecer. Isso não significa que os dados flutuam. Eles estão gravados em discos de servidores reais, em prédios reais, em cidades que o cliente muitas vezes nem sabe quais são.

> [!atencao] Metáfora, não lugar
> Nuvem é uma figura de linguagem para a internet e para a infraestrutura escondida atrás dela. Qualquer afirmação que trate a nuvem como um local físico único, ou como algo que dispensa servidores, está errada.

## O que é computação em nuvem

O Instituto Nacional de Padrões e Tecnologia dos Estados Unidos (NIST) publicou, em 2011, a definição mais usada no mundo. Ela é a base das provas. Em linguagem simples: a computação em nuvem é um modelo que dá acesso, pela rede, a um conjunto compartilhado de recursos de computação configuráveis. Esses recursos podem ser redes, servidores, armazenamento, aplicações e serviços. Eles são liberados de forma rápida, com pouco esforço de gestão e sem conversa com o fornecedor a cada pedido.

Outras definições dizem a mesma coisa com palavras diferentes. Todas combinam estas ideias:

- os recursos ficam em servidores, físicos ou virtuais, espalhados em vários lugares do mundo;
- o acesso é feito pela internet, de qualquer lugar, em qualquer aparelho;
- o cliente usa o recurso sob demanda, sem comprá-lo nem instalá-lo;
- o preço acompanha o uso, como numa conta de água ou de luz.

Um **servidor virtual** é um computador simulado por software dentro de uma máquina física. Um mesmo equipamento pode abrigar várias máquinas virtuais, cada uma isolada das outras. Essa técnica, chamada virtualização, é o que permite repartir os recursos entre muitos clientes.

> [!exemplo] Da sala de servidores ao serviço contratado
> Uma secretaria estadual mantinha, no subsolo, uma sala com servidores, ar-condicionado, geradores e dois técnicos de plantão. Ao migrar o sistema de protocolo para a nuvem, a secretaria desativou a sala. Passou a pagar uma fatura mensal pelo que o sistema consome. A manutenção do equipamento virou problema do provedor.

A tabela abaixo compara o modelo tradicional, em que a organização mantém a própria infraestrutura (*on-premises*, ou "nas instalações"), com o modelo em nuvem.

| Aspecto | Infraestrutura própria | Nuvem |
| --- | --- | --- |
| Compra de equipamentos | Feita antes, com valor alto | Não existe |
| Pagamento | Investimento inicial e custos fixos | Por uso medido |
| Manutenção e energia | Da organização | Do provedor |
| Aumentar a capacidade | Compra, instalação e espera | Pedido ou ajuste automático |
| Onde fica o equipamento | Dentro da organização | Em centros de dados do provedor |

## A nuvem no dia a dia

Muita gente usa a nuvem sem perceber. Quase tudo que se faz pelo navegador, sem instalar programa, vem de servidores remotos. Entre os serviços mais comuns estão o correio eletrônico, a agenda, os editores de texto e de planilha, o armazenamento de arquivos, a edição de fotos, as reuniões por vídeo e os serviços de música e filme por transmissão.

Os arquivos de um aluno que abre o editor de texto no celular, pela manhã, e termina o trabalho no notebook, à noite, estão no mesmo lugar: no servidor do provedor. Os dois aparelhos apenas mostram a mesma cópia. É por isso que a nuvem se tornou a base do trabalho remoto, do ensino a distância e da telemedicina.

> [!pegadinha] O que não é serviço de nuvem
> Backup **local**, feito em um pendrive ou em um disco externo ligado ao próprio computador, não depende da nuvem. Se a questão pedir o item que não corresponde a um serviço oferecido pela nuvem, procure o que fica restrito ao equipamento do usuário.

Estar na nuvem também não quer dizer ser gratuito. Os grandes provedores costumam liberar faixas de uso grátis, com limite, para atrair clientes e permitir testes. Passado o limite, entra a cobrança por uso. O mesmo vale para os serviços de armazenamento pessoal: o plano básico é grátis, e o espaço maior é pago.

## Vantagens e cuidados

A vantagem mais lembrada é a **redução de custos**. A organização troca um gasto grande no início, com compra de máquinas, por uma despesa contínua e proporcional ao uso. Ela também deixa de gastar com a sala de servidores, a energia, o resfriamento e a equipe que cuida disso.

O mesmo vale para o cidadão comum. Um programa de escritório comprado em disco funcionava em um computador, só no sistema para o qual foi feito, e ficava velho a cada versão nova. A mesma suíte, contratada por assinatura, abre no navegador, em qualquer sistema, e se mantém atualizada sem custo extra de instalação.

As principais vantagens são:

- redução de custos com equipamentos, energia, espaço e pessoal;
- transferência da manutenção, das atualizações e das cópias de segurança para o provedor;
- acesso de qualquer lugar e de qualquer aparelho, o que favorece o trabalho remoto;
- capacidade que cresce ou diminui conforme a necessidade;
- uso melhor dos recursos, pois o que um cliente não usa serve a outro.

Há ainda ganhos menos óbvios. O provedor mantém centros de dados com geradores, resfriamento, vigilância e cópias dos dados em mais de um lugar. Se um prédio falha, outro assume o serviço. Para uma organização pequena, montar essa estrutura sozinha seria caro demais. A nuvem também facilita experimentar: uma equipe cria um ambiente de teste em minutos, usa por alguns dias e o apaga, pagando só pelo período.

O modelo também tem pontos de atenção. A organização depende de uma conexão estável com a internet. Ela entrega dados a um terceiro e precisa conferir se o provedor cumpre a legislação de proteção de dados, como a Lei Geral de Proteção de Dados Pessoais (Lei 13.709/2018). Ela também pode ficar presa ao fornecedor, porque mudar de provedor dá trabalho. E perde parte do controle sobre onde e como o ambiente funciona.

> [!pegadinha] Quem cuida de quê
> Item típico de prova diz que, na nuvem, "cabe ao usuário" atualizar a aplicação, fazer o backup e manter a infraestrutura. Em regra, essas tarefas são do provedor. Já o uso correto do serviço, a escolha de senhas e o cuidado com o que se compartilha continuam sendo do cliente.

Para dividir bem o que é de quem, os grandes provedores falam em **responsabilidade compartilhada**. O provedor responde pela segurança *da* nuvem: prédios, equipamentos, rede e a camada que ele opera. O cliente responde pela segurança *na* nuvem: seus dados, suas contas, suas permissões e as configurações que ele mesmo faz. Quanto mais pronto o serviço, maior a parte do provedor.

## As cinco características essenciais

O NIST divide o assunto em três blocos. O primeiro reúne **cinco características essenciais**. Os outros dois descrevem os **modelos de serviço** (são três) e os **modelos de implantação** (são quatro). Esta seção trata das características. Para um serviço ser considerado de computação em nuvem, ele deve reunir as cinco.

```mermaid Visão geral do conceito de nuvem segundo o NIST
mindmap
  root((Computação em nuvem))
    Cinco características
      Autosserviço sob demanda
      Amplo acesso à rede
      Agrupamento de recursos
      Elasticidade rápida
      Serviço mensurado
    Três modelos de serviço
      IaaS
      PaaS
      SaaS
    Quatro modelos de implantação
      Pública
      Privada
      Comunitária
      Híbrida
```

O esquema acima mostra onde estão as cinco características dentro do todo. Os modelos de serviço e de implantação têm uma seção própria.

> [!bizu] Frase para guardar as cinco
> "O cliente se **serve** sozinho (autosserviço), **de qualquer lugar** (amplo acesso), numa **piscina comum** (agrupamento), que **estica e encolhe** (elasticidade) e é **medida** para cobrar (serviço mensurado)."

### Autosserviço sob demanda

O consumidor pode obter recursos por conta própria, como tempo de servidor e espaço de armazenamento, sem precisar falar com uma pessoa do provedor a cada vez. Basta usar um portal na internet ou uma interface de programação, chamada **API**. Em poucos cliques, ele cria um servidor virtual, amplia o espaço ou liga um banco de dados.

No modelo antigo, o técnico abria um chamado, esperava aprovação e aguardava dias até receber o servidor. Na nuvem, o pedido é automático. Pense numa máquina de venda de bebidas: o cliente escolhe, paga e recebe, sem atendente.

> [!exemplo] Mais espaço em dois cliques
> Marcos, funcionário da reserva, guardava as fotos da família em um serviço de armazenamento com 50 GB. Ao encher o espaço, entrou na conta, escolheu o plano de 200 GB e confirmou o pagamento. Em segundos, o espaço aumentou. Ninguém do provedor precisou falar com ele. Isso é autosserviço.

### Amplo acesso à rede

Os recursos estão disponíveis pela rede e são acessados por mecanismos padronizados. Esses mecanismos funcionam com vários tipos de aparelho: celular, tablet, notebook e computador de mesa. O nome em português varia nas provas. Aparecem "amplo acesso à rede", "acesso por banda larga" e "acesso ubíquo". É sempre a mesma característica.

O acesso se apoia em protocolos abertos, como o HTTP e o HTTPS. Por isso, o aluno que estuda no ônibus pelo celular e o que revisa em casa pelo notebook veem o mesmo serviço. O recurso não fica preso a um aparelho nem a um programa instalado nele.

### Agrupamento de recursos

O provedor reúne seus recursos físicos e virtuais, como servidores, memória, discos e largura de banda, numa grande reserva comum. Dessa reserva, ele atende vários clientes ao mesmo tempo. Cada cliente recebe uma parte, que pode mudar conforme a demanda. Esse arranjo se chama **multi-inquilino** (*multi-tenant*).

A imagem útil é a de um prédio de apartamentos. A estrutura é comum: fundação, elevador, caixa-d'água. Mas cada morador tem a sua porta, com privacidade e segurança. Na nuvem, o isolamento entre clientes é feito por virtualização, por controle de acesso e por criptografia.

Outro traço do agrupamento é a **independência de localização**. Em geral, o cliente não sabe onde exatamente está o servidor que usa. Ele pode, no máximo, escolher a região, como o país ou o centro de dados.

> [!atencao] Compartilhar não é misturar
> No agrupamento, vários clientes dividem a mesma infraestrutura física, mas os dados de um não ficam visíveis para o outro. Afirmar que a nuvem "proíbe" dividir equipamento entre clientes, ou que ela "mistura" os dados deles, está errado.

### Elasticidade rápida

Os recursos podem ser ampliados e reduzidos depressa, às vezes de modo automático, na medida da demanda. Para o cliente, a capacidade parece ilimitada: ele pode pedir a quantidade que quiser, na hora que quiser.

A elasticidade lembra um cinto de elástico. Ele estica quando a barriga cresce e encolhe quando ela diminui, sem trocar de peça. Um site de venda de ingressos, por exemplo, recebe poucas visitas na maior parte do ano. Quando abre a venda de um grande show, o movimento explode. A nuvem põe mais servidores no ar durante o pico e os retira quando o movimento cai. O cliente paga só pelo que usou.

O gráfico a seguir mostra a ideia. A capacidade fixa de um servidor próprio sobra na maior parte do tempo e falta no pico. A capacidade elástica acompanha a demanda.

```grafico Demanda e capacidade ao longo de um dia
{"tipo": "linhas", "titulo": "Demanda e capacidade ao longo de um dia", "eixoX": "Hora do dia", "eixoY": "Capacidade necessária (unidades)", "series": [{"rotulo": "Demanda real", "x": [0, 4, 8, 12, 16, 20, 24], "y": [10, 8, 30, 60, 90, 40, 12]}, {"rotulo": "Capacidade fixa", "x": [0, 4, 8, 12, 16, 20, 24], "y": [70, 70, 70, 70, 70, 70, 70]}, {"rotulo": "Capacidade elástica", "x": [0, 4, 8, 12, 16, 20, 24], "y": [15, 12, 35, 65, 95, 45, 16]}]}
```

### Serviço mensurado

Os sistemas de nuvem medem, controlam e informam o uso dos recursos de forma automática. A medição pode ser por espaço ocupado, tempo de processamento, tráfego de rede ou número de contas ativas. Provedor e cliente enxergam o consumo, o que dá transparência e permite cobrar só o que foi usado (modelo de pagamento por uso, ou *pay-as-you-go*).

A analogia é o hidrômetro: a conta de água vem do que o medidor registrou. Na nuvem, o cliente acompanha o consumo em painéis, ajusta o que não precisa e evita desperdício. O provedor também usa as medições para distribuir carga entre servidores e planejar a capacidade.

> [!pegadinha] "Sem medição"
> Uma assertiva que descreva a nuvem como um sistema que apenas executa o que foi pedido, sem medição nem controle do serviço, contradiz a característica de serviço mensurado. A medição é uma das cinco características essenciais.

## Escalabilidade e elasticidade

Os dois termos parecem iguais e são trocados de propósito nas questões. Os dois falam de ajustar a capacidade à demanda. A diferença está no prazo, no planejamento e em quem decide.

**Escalabilidade** é a capacidade de um sistema crescer (ou diminuir) para dar conta de uma demanda maior no longo prazo. É planejada. Pode ser **vertical**, quando se reforça a máquina existente, com mais memória ou processador. Pode ser **horizontal**, quando se acrescentam mais máquinas ao conjunto.

**Elasticidade** é a capacidade de alocar e liberar recursos de forma dinâmica, quase sempre automática, para responder a oscilações súbitas e imprevisíveis. É rápida e acompanha a variação nos dois sentidos.

| Critério | Escalabilidade | Elasticidade |
| --- | --- | --- |
| Ideia central | Crescer para atender uma demanda maior | Ajustar-se às variações da demanda |
| Prazo | Médio ou longo | Imediato |
| Decisão | Planejada pela equipe | Automática, por regras e medições |
| Formas | Vertical e horizontal | Ampliar e reduzir recursos |
| Exemplo | Reforçar os servidores antes da liquidação de fim de ano | Criar servidores na hora do pico e desligá-los depois |

> [!exemplo] Dois jeitos de se preparar
> Uma loja virtual sabe que vai vender mais em novembro. A equipe de TI contrata, com semanas de antecedência, servidores maiores. Isso é escalar. No dia da promoção relâmpago, o tráfego dispara sem aviso, e o sistema cria máquinas extras sozinho. Isso é elasticidade.

## Autosserviço e elasticidade

Outra confusão comum envolve o autosserviço sob demanda e a elasticidade rápida. Em ambos, os recursos mudam sem burocracia. O que as separa é quem dá a partida.

No **autosserviço**, o usuário decide e pede o recurso, por portal ou API, sem falar com ninguém do provedor. Na **elasticidade**, o sistema percebe a variação de carga e ajusta a infraestrutura sozinho, por regras e medições. As duas funcionam juntas: o cliente pode pedir o que quiser quando quiser, e a nuvem acompanha as oscilações sem intervenção.

> [!bizu] Quem aperta o botão
> Autosserviço: o **usuário** aperta o botão. Elasticidade: o **sistema** aperta o botão.

## Como as características se completam

Cada característica resolve um problema e depende das outras. O agrupamento de recursos permite que o provedor tenha uma grande reserva e a reparta entre muitos clientes. Essa reserva comum torna possível a elasticidade, porque sempre há capacidade sobrando em algum lugar para quem precisar dela. O serviço mensurado transforma o uso de cada cliente em números, e é isso que viabiliza a cobrança proporcional. O autosserviço dá ao cliente o controle desse processo, e o amplo acesso à rede coloca o controle ao alcance de qualquer aparelho.

Um caso concreto ajuda a ver o conjunto. O comando de um setor contrata um sistema de registro de ocorrências na nuvem. O supervisor de plantão acessa o sistema pelo tablet da viatura, em qualquer ponto do estado (amplo acesso). Num fim de semana de feriado prolongado, o número de registros triplica e o sistema acompanha o ritmo sem travar (elasticidade). O provedor atende outras instituições na mesma estrutura, mas cada uma enxerga só os próprios dados (agrupamento). O setor de TI cria um novo usuário por conta própria, sem chamar ninguém (autosserviço). No fim do mês, a fatura mostra quantos registros e quanto espaço foram usados (serviço mensurado).

> [!atencao] Todas são essenciais
> Quando a questão disser que um serviço de nuvem "pode dispensar" alguma das cinco características, desconfie. Pelo conceito do NIST, as cinco estão presentes em um serviço de nuvem completo. Se a assertiva troca uma delas por outra coisa, como "armazenamento local" ou "contrato com atendimento presencial", ela é falsa.

## Resumo das características

A tabela abaixo reúne as cinco características com a palavra-chave de cada uma, para consulta rápida na revisão. Os nomes em inglês também aparecem nas provas.

| Característica | Em inglês | Palavra-chave |
| --- | --- | --- |
| Autosserviço sob demanda | On-demand self-service | Pedir sem falar com o provedor |
| Amplo acesso à rede | Broad network access | Qualquer aparelho, qualquer lugar |
| Agrupamento de recursos | Resource pooling | Reserva comum, multi-inquilino |
| Elasticidade rápida | Rapid elasticity | Esticar e encolher na hora |
| Serviço mensurado | Measured service | Medir para cobrar o uso |

Na hora de responder, vale cruzar o que o enunciado descreve com a palavra-chave: "sem interação humana" aponta para o autosserviço, "vários dispositivos" para o amplo acesso, "compartilhar infraestrutura" para o agrupamento, "ampliar e reduzir rapidamente" para a elasticidade e "monitorar, controlar e relatar o uso" para o serviço mensurado.

## Mapa da seção

O esquema reúne o que a seção ensinou: o conceito, as vantagens, os cuidados e as cinco características.

```mermaid Do conceito de nuvem às cinco características
flowchart TD
  A[Computação em nuvem] --> B[Recursos pela rede]
  A --> C[Pagamento por uso]
  A --> D[Cuidados]
  D --> D1[Depende da internet]
  D --> D2[Proteção de dados]
  D --> D3[Dependência do provedor]
  A --> E[Cinco características]
  E --> E1[Autosserviço]
  E --> E2[Amplo acesso]
  E --> E3[Agrupamento]
  E --> E4[Elasticidade]
  E --> E5[Serviço mensurado]
```

### Para fixar

- Nuvem é metáfora para a internet: os dados ficam em servidores reais, em centros de dados.
- O NIST define a nuvem com cinco características essenciais, três modelos de serviço e quatro de implantação.
- As cinco características são autosserviço sob demanda, amplo acesso à rede, agrupamento de recursos, elasticidade rápida e serviço mensurado.
- A principal vantagem é a redução de custos, com o pagamento proporcional ao uso e a manutenção a cargo do provedor.
- No agrupamento de recursos, vários clientes dividem a infraestrutura, mas de forma isolada (multi-inquilino).
- Escalabilidade é crescimento planejado a prazo longo; elasticidade é ajuste rápido e automático à oscilação.
- No autosserviço, o usuário pede o recurso; na elasticidade, o sistema ajusta sozinho.
- Atualização, backup e manutenção da infraestrutura são, em regra, tarefas do provedor.
