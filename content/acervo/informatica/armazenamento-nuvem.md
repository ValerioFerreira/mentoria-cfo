---
id: "informatica/armazenamento-nuvem"
titulo: "Armazenamento em nuvem"
objetivo: "Comparar os principais serviços de armazenamento em nuvem e diferenciar sincronização de cópia de segurança."
materias: ["informatica"]
base: [{"aula": "informatica/a13", "paginas": "33-40"}]
edital: ["geral:2.4", "geral:4.4", "pcpe:3.5"]
prerequisitos: ["informatica/nuvem-conceitos"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-01"
fontes: ["Buy more Google storage — https://support.google.com/drive/answer/2375123 — consultado em 2026-11-22", "Planos do Dropbox — https://www.dropbox.com/plans — consultado em 2026-11-22", "OneDrive: armazenamento em nuvem grátis e planos — https://www.microsoft.com/pt-br/microsoft-365/onedrive/free-online-cloud-storage — consultado em 2026-11-22", "Valores e planos do iCloud+ — https://support.apple.com/pt-br/108047 — consultado em 2026-11-22", "The NIST Definition of Cloud Computing (SP 800-145) — https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf — consultado em 2026-11-22"]
notas: "Os limites gratuitos e os planos pagos mudam com o tempo; os valores da seção foram conferidos nas páginas oficiais em 22/11/2026. Dropbox: a página oficial lista o plano Plus com 2.000 GB (2 TB)."
---

O armazenamento em nuvem é o uso mais comum da computação em nuvem entre as pessoas. Em vez de guardar os arquivos só no disco do computador ou num pendrive, o usuário os envia para servidores de um provedor e os acessa de qualquer aparelho conectado. Serviços como Google Drive, Dropbox, OneDrive e iCloud fazem isso. Esta seção mostra como o armazenamento em nuvem funciona, o que ele oferece de vantagem e de risco, e como cada serviço se diferencia.

> [!objetivos]
> - Explicar o que é armazenamento em nuvem e como ele se compara aos dispositivos locais.
> - Diferenciar sincronização de cópia de segurança.
> - Citar o espaço gratuito, a integração e os planos dos quatro serviços mais cobrados.
> - Reconhecer o papel do Azure e de outros serviços corporativos de nuvem.

## O que é armazenamento em nuvem

Armazenamento em nuvem é o serviço que guarda arquivos e dados em servidores remotos, ligados à internet e mantidos por um provedor. O usuário entra na conta, por navegador ou aplicativo, e envia, abre, edita, organiza e apaga os arquivos como faria em uma pasta comum. O acesso é controlado por nome de usuário e senha.

Do ponto de vista da computação em nuvem, ele é um serviço pronto, ou seja, um caso de **SaaS**. Ele não depende de a nuvem ser pública ou privada. Existem serviços de armazenamento em nuvem pública, como os citados nesta seção, e também em nuvens privadas de empresas e de órgãos públicos.

> [!pegadinha] Armazenamento "só em nuvem privada"
> Uma assertiva afirma que o armazenamento em nuvem está ligado apenas à nuvem privada, e que a nuvem pública não pede autenticação nem permite guardar arquivos. É falsa. Nas duas é possível guardar arquivos, e as duas exigem autenticação e autorização.

Para entender o ganho, compare o armazenamento local, nos dispositivos do próprio usuário, com o armazenamento em nuvem.

| Critério | Local (HD, SSD, pendrive) | Nuvem |
| --- | --- | --- |
| Onde ficam os arquivos | No equipamento do usuário | Nos servidores do provedor |
| Acesso | No aparelho ou perto dele | De qualquer lugar com internet |
| Capacidade | Limitada ao que se comprou | Ampliável com um plano maior |
| Perda ou roubo do aparelho | Dados perdidos, se não há cópia | Dados preservados na conta |
| Dependência da internet | Nenhuma | Alta, para enviar e baixar |
| Custo | Compra do equipamento | Plano grátis ou assinatura |

## Vantagens e riscos

A principal vantagem é a **acessibilidade**. Um projeto começado no computador do trabalho continua no celular, no caminho de casa, e termina no notebook, sem pendrive e sem enviar versões por e-mail. Equipes distantes editam o mesmo arquivo ao mesmo tempo.

A segunda é a **escalabilidade**. Os serviços oferecem um plano gratuito com poucos gigabytes e planos pagos com muito mais espaço. O usuário só amplia o espaço quando precisa, sem comprar discos novos.

A terceira é a **segurança e a redundância**. Os grandes provedores guardam cópias dos arquivos em mais de um centro de dados. Se um deles tem problema, os dados seguem em outro lugar. Usam criptografia na transferência e no armazenamento, verificação em duas etapas e controles de acesso.

Os riscos e limites são estes:

- o serviço depende de uma conexão estável com a internet;
- o usuário entrega dados a um terceiro, o que exige atenção à privacidade e às leis de proteção de dados, como a Lei Geral de Proteção de Dados Pessoais (Lei 13.709/2018);
- planos grandes geram custo recorrente;
- quem perde o acesso à conta, por senha esquecida ou por golpe, pode perder o acesso aos arquivos.

## Sincronização não é backup

Quase todos os serviços funcionam com uma **pasta sincronizada**. O usuário instala o aplicativo, e uma pasta do computador passa a ser espelhada na nuvem e nos outros aparelhos da mesma conta. O que muda de um lado muda dos outros.

```mermaid Sincronização espelha a pasta entre aparelhos e nuvem
flowchart LR
  A[Computador] <-->|sincroniza| N[(Nuvem)]
  N <-->|sincroniza| B[Celular]
  N <-->|sincroniza| C[Notebook]
```

Esse espelhamento é uma comodidade, mas não é, por si só, uma cópia de segurança. Se o usuário apaga um arquivo no celular, a exclusão se propaga para os outros aparelhos. Se um programa malicioso criptografa os arquivos do computador, a versão alterada pode ser enviada para a nuvem.

Por isso, os serviços oferecem **lixeira** e **histórico de versões**. Eles permitem recuperar arquivos apagados e voltar a uma versão anterior por um tempo. Mesmo assim, quem quer segurança de verdade mantém mais de uma cópia, em mais de um lugar. Uma regra conhecida é a dos três: manter três cópias dos dados, em dois tipos de mídia diferentes, com uma delas fora do local principal. A nuvem costuma cumprir o papel da cópia externa.

> [!atencao] Nuvem protege, mas não dispensa cuidado
> A nuvem é um bom destino para cópias de segurança, e também é chamada, de forma simplificada, de "backup online". Mas nem toda sincronização é backup. Arquivo apagado ou corrompido pode ser propagado.

## Compartilhamento e permissões

Uma força do armazenamento em nuvem é o compartilhamento. Em vez de mandar o arquivo anexado, o usuário envia um **link** ou convida pessoas pelo e-mail. Ele escolhe o que cada uma pode fazer.

- **Visualizar**: ler o arquivo, sem alterar.
- **Comentar**: deixar observações, sem mudar o conteúdo.
- **Editar**: alterar o conteúdo, inclusive ao mesmo tempo que outras pessoas.

Alguns serviços permitem proteger o link com senha e definir uma data de validade, além de revogar o acesso a qualquer momento. Isso reduz o risco de um arquivo sigiloso ficar aberto para sempre.

> [!exemplo] Escala compartilhada
> A chefe de uma seção cria a planilha da escala do mês no serviço de armazenamento e compartilha o arquivo com a equipe. Dois supervisores recebem permissão de **edição**. Os demais, de **visualização**. Quando o mês termina, ela remove o acesso de todos. Ninguém precisou receber o arquivo anexado a um e-mail.

## Os principais serviços

Os quatro serviços mais cobrados são o Google Drive, o Dropbox, o OneDrive e o iCloud. Todos têm plano gratuito, integração com outros programas e planos pagos. A tabela abaixo compara o essencial. Os números mudam com o tempo; os valores foram conferidos nas páginas oficiais em novembro de 2026.

| Serviço | Empresa | Espaço gratuito | Integração principal |
| --- | --- | --- | --- |
| Google Drive | Google | 15 GB, divididos com Gmail e Fotos | Gmail, Documentos Google, Android |
| Dropbox | Dropbox | 2 GB | Sincronização entre aparelhos, apps de terceiros |
| OneDrive | Microsoft | 5 GB | Windows e Microsoft 365 |
| iCloud | Apple | 5 GB | iPhone, iPad, Mac e apps da Apple |

### Google Drive

O Google Drive é o serviço de armazenamento do Google, lançado em 2012. Funciona no navegador e em aplicativos para Windows, macOS, Android e iOS. Os arquivos podem ser organizados em pastas e compartilhados com permissão de visualizar, comentar ou editar.

O espaço gratuito é de **15 GB por conta Google**, e esse total é **dividido** entre o Drive, o Gmail e o Google Fotos. Quem precisa de mais contrata os planos do Google One, que começam em 100 GB. Para organizações, existe o Google Workspace, com recursos de administração.

O Drive se integra aos editores online do Google: Documentos, Planilhas, Apresentações e Formulários. Dá para criar e editar arquivos no navegador, sem instalar nada. Ele também guarda versões antigas e permite recuperar arquivos excluídos.

### Dropbox

O Dropbox, criado em 2007, popularizou a sincronização simples: o arquivo salvo numa pasta aparece automaticamente em todos os aparelhos ligados à mesma conta. O plano gratuito oferece **2 GB**, o menor entre os quatro. Os planos pagos para uso pessoal partem de 2 TB (o Plus), e há planos para equipes e empresas.

O serviço protege os arquivos com criptografia e verificação em duas etapas, mantém histórico de versões e permite criar links protegidos por senha e com prazo de validade.

### OneDrive

O OneDrive é o serviço de armazenamento da Microsoft, que já se chamou SkyDrive. Em versões recentes do Windows, ele vem integrado ao sistema. A pasta do OneDrive aparece no Explorador de Arquivos e envia o que está nela para a nuvem de forma automática.

O espaço gratuito é de **5 GB**. Quem assina o Microsoft 365 recebe mais: 100 GB no plano básico, 1 TB no plano Personal e 2 TB no plano Family, compartilhados entre os membros da família. O serviço integra-se ao Word, ao Excel, ao PowerPoint e ao Outlook, e permite que várias pessoas editem o mesmo documento ao mesmo tempo. Também oferece o **Cofre Pessoal**, uma área protegida por uma verificação de identidade extra, para documentos sensíveis.

> [!pegadinha] Quem fornece o quê
> Troque as empresas e a frase fica errada: OneDrive é da Microsoft, iCloud é da Apple, Google Drive é do Google, Dropbox é da Dropbox. Questões simples de associação aparecem com frequência. Outra pegadinha é dizer que um dos serviços oferece espaço "ilimitado" ou "gratuito sem limite". Todos os planos gratuitos têm limite.

### iCloud

O iCloud é o serviço da Apple. Ele se integra ao iPhone, ao iPad, ao Mac e aos aplicativos da empresa, e sincroniza fotos, contatos, calendários, notas e backups dos aparelhos. O espaço gratuito é de **5 GB**, que costuma acabar rápido quando se ativa o backup do celular e se guardam fotos e vídeos.

Os planos pagos se chamam **iCloud+** e começam em 50 GB, depois 200 GB e 2 TB, com opções maiores. O iCloud também pode ser acessado por navegador e por um programa para Windows, mas rende mais quando todos os aparelhos são da Apple. A Apple oferece criptografia de ponta a ponta para vários dados, em especial com a proteção avançada ativada.

## Serviços corporativos e o Azure

O armazenamento pessoal é só uma parte do mercado. As empresas usam serviços de **armazenamento de objetos** em grandes plataformas, como o Amazon S3, o Azure Blob Storage e o Google Cloud Storage. Esses serviços se integram a rotinas de backup, recuperação de desastres, análise de dados e inteligência artificial.

O **Microsoft Azure** é a plataforma de computação em nuvem da Microsoft, ao lado da Amazon Web Services e do Google Cloud. Funciona com cobrança por uso e oferece serviços de IaaS e PaaS: máquinas virtuais, bancos de dados e armazenamento, entre outros. Pode ser usado em nuvem pública, privada ou híbrida. As máquinas virtuais do Azure rodam tanto o Windows Server quanto diversas distribuições do Linux.

> [!atencao] Azure não é OneDrive
> O OneDrive é um serviço de armazenamento para o usuário. O Azure é uma plataforma completa de nuvem, voltada a empresas e desenvolvedores. Uma questão que fale em sistema operacional, banco de dados e armazenamento "integrados" numa plataforma da Microsoft está falando do Azure.

## Mapa da seção

O esquema resume o que a seção tratou: o conceito, os serviços e a distinção entre sincronização e cópia de segurança.

```mermaid Armazenamento em nuvem em uma vista
flowchart TD
  A[Armazenamento em nuvem] --> B[Vantagens]
  A --> C[Cuidados]
  A --> D[Serviços pessoais]
  A --> E[Serviços corporativos]
  B --> B1[Acesso de qualquer lugar]
  B --> B2[Espaço ampliável]
  B --> B3[Redundância e criptografia]
  C --> C1[Depende da internet]
  C --> C2[Sincronização não é backup]
  D --> D1[Google Drive 15 GB]
  D --> D2[Dropbox 2 GB]
  D --> D3[OneDrive 5 GB]
  D --> D4[iCloud 5 GB]
  E --> E1[Azure, S3, Google Cloud Storage]
```

### Para fixar

- Armazenamento em nuvem guarda arquivos em servidores do provedor, acessados pela internet com usuário e senha; é um serviço SaaS.
- Ele existe em nuvem pública e em nuvem privada.
- Sincronização espelha alterações, inclusive exclusões; não substitui a cópia de segurança.
- Lixeira e histórico de versões ajudam a recuperar arquivos apagados ou alterados.
- Google Drive: 15 GB gratuitos, divididos com Gmail e Fotos; planos pagos pelo Google One.
- Dropbox: 2 GB gratuitos, o menor entre os quatro, e ênfase na sincronização.
- OneDrive (Microsoft): 5 GB gratuitos, integrado ao Windows e ao Microsoft 365, com Cofre Pessoal.
- iCloud (Apple): 5 GB gratuitos, integrado aos aparelhos Apple, com planos pagos iCloud+.
- O Azure é uma plataforma de nuvem (IaaS e PaaS) da Microsoft, não um serviço de armazenamento pessoal.
