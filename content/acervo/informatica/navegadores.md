---
id: "informatica/navegadores"
titulo: "Navegadores: uso prático"
objetivo: "Usar os recursos do navegador, como guias, favoritos, navegação privativa e limpeza de dados, e os operadores de busca."
materias: ["informatica"]
base: [{"complemento": "inf-navegadores-cmd-perifericos.md", "parte": "1. Navegadores: uso prático"}, {"aula": "informatica/a12", "paginas": "168-169"}]
edital: ["geral:2.2", "pcpe:3.3"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-53"
fontes: ["KUROSE, James F.; ROSS, Keith W. Redes de Computadores e a Internet: Uma Abordagem Top-Down. 8. ed. São Paulo: Pearson, 2021. · Pearson · consultado em 2026-10-31", "TANENBAUM, Andrew S.; WETHERALL, David J. Redes de Computadores. 5. ed. São Paulo: Pearson, 2011. · Pearson · consultado em 2026-10-31"]
notas: ""
costura: "feita"
origem: [{"trecho": "informatica/c01/s01", "partes": ["Navegadores: Uso Prático e Operações Diárias"]}]
blocos: [{"titulo": "Estrutura e Interface do Navegador", "trecho": "informatica/c01/s01"}, {"titulo": "Cookies, cache e histórico: o que cada um é", "trecho": "informatica/c01/s01"}, {"titulo": "Navegação Privativa e Proteção Local", "trecho": "informatica/c01/s01"}, {"titulo": "Limpar dados de navegação", "trecho": "informatica/c01/s01"}, {"titulo": "Segurança no navegador", "trecho": "informatica/c01/s01"}, {"titulo": "Atalhos de teclado essenciais (Edge, Chrome e, em sua maioria, Firefox)", "trecho": "informatica/c01/s01"}, {"titulo": "Ferramentas de busca: operadores do Google", "trecho": "informatica/c01/s01"}]
---
O navegador é o programa que abre páginas da web e serve de porta para boa parte dos serviços do dia a dia. As provas perguntam o que fazem cookies, cache e histórico, o que a navegação privativa realmente apaga, quais atalhos executam cada tarefa e como refinar uma pesquisa com operadores.

> [!objetivos]
> - Reconhecer as partes da interface e os recursos de guias e favoritos.
> - Diferenciar cookies, cache e histórico e saber como limpá-los.
> - Explicar o que a navegação privativa protege e o que não protege.
> - Usar atalhos de teclado e operadores de busca.
## Estrutura e Interface do Navegador
```mermaid Ciclo de requisicao e renderizacao de navegadores
flowchart LR
    URL_Bar["Barra de Endereços (URL digitada)"] --> DNS["Resolução de Nomes DNS"]
    DNS --> Conexao["Conexão TCP / TLS ao Servidor Web"]
    Conexao --> Render["Renderização de HTML, CSS e Scripts"]
    Render --> Tela["Exibição da Página ao Usuário"]
```


**Navegador (*browser*)** é o programa que **solicita, recebe e exibe** páginas da web (HTML, CSS, JavaScript), usando principalmente o protocolo **HTTP/HTTPS**. Os mais cobrados são **Microsoft Edge** (o navegador padrão do Windows 11), **Google Chrome** e **Mozilla Firefox**.

Partes da janela (nomes variam um pouco, mas a ideia é a mesma):

- **Barra de endereços:** digita-se a **URL** ou um termo de busca (nos três navegadores modernos, a barra de endereços também **pesquisa**);
- **Guias (abas):** várias páginas na mesma janela;
- **Favoritos** (no Chrome e no Firefox: **Marcadores**): endereços salvos;
- **Histórico:** lista das páginas visitadas;
- **Downloads:** lista dos arquivos baixados;
- **Menu de configurações** (três pontos ou três linhas), **extensões**, **perfil e sincronização**.

> [!pegadinha] Nomenclatura entre Navegadores
> no **Edge** e no **Internet Explorer** falava-se em **Favoritos**; no **Chrome** e no **Firefox**, em **Marcadores**. O **Internet Explorer** foi aposentado em junho de 2022; o Edge possui um **modo Internet Explorer** (modo IE) para sites antigos.

## Cookies, cache e histórico: o que cada um é

*Tabela 1: Descrição operacional.*
| Item | O que é | Para que serve |
|---|---|---|
| **Cookies** | Pequenos **arquivos de texto** que os sites gravam no seu computador | Manter **login**, itens do carrinho, preferências. também **rastreamento** e publicidade |
| **Cache** | **Cópia local** de partes das páginas (imagens, scripts, estilos) | **Acelerar** o carregamento de páginas já visitadas |
| **Histórico de navegação** | **Lista** de endereços visitados (com data e hora) | Voltar a páginas visitadas |
| **Histórico de downloads** | Lista de arquivos baixados | Reabrir ou localizar arquivos |
| **Dados de formulário e senhas** | Informações salvas para **inserção automática** | Praticidade |

**Tipos de cookies:**

- **De sessão:** apagados quando o navegador é fechado. **persistentes:** ficam salvos até uma data de validade;
- **Primários (*first-party*):** criados pelo **site que você visita**. **de terceiros (*third-party*):** criados por **outro domínio** incorporado na página (anúncios, botões de redes sociais), usados para rastrear a navegação entre sites.

> [!pegadinha] Armadilhas Clássicas sobre Cookies e Cache
>
> - **Cookie não é vírus** nem programa executável: é um **arquivo de dados**. Mas pode ser usado para **monitorar hábitos** (privacidade).
> - **Limpar o cache** pode resolver páginas "desatualizadas" ou com erro de exibição; **apagar cookies** faz você **sair das contas** (*logout*).
> - O **cache** não guarda senhas; senhas ficam no **gerenciador de senhas** do navegador.

## Navegação Privativa e Proteção Local
```mermaid Fluxo de processamento e dados em modo privativo
flowchart TD
    Inicio["Abertura da Janela Privativa (Ctrl + Shift + N)"] --> Sessao["Navegação com Gravação Temporária na Memória RAM"]
    Sessao --> Fim["Fechamento de Todas as Janelas Privativas"]
    Fim --> Descarte["Descarte Automático de Histórico, Cookies e Formulários"]
    Fim --> Mantidos["Arquivos Baixados e Favoritos Permanecem Gravados no Disco"]
```


*Tabela 2: Descrição operacional.*
| Navegador | Nome do modo | Atalho (Windows) |
|---|---|---|
| **Microsoft Edge** | **InPrivate** | **Ctrl + Shift + N** |
| **Google Chrome** | **Anônima** | **Ctrl + Shift + N** |
| **Mozilla Firefox** | **Janela privativa** | **Ctrl + Shift + P** |

**O que o modo privativo FAZ:** ao **fechar todas as janelas privativas**, o navegador **descarta** o **histórico de navegação**, os **cookies e dados de sites** e os **dados de formulário** daquela sessão.

**O que o modo privativo NÃO FAZ (cai muito):**

- **Não torna o usuário anônimo na internet:** o **provedor de internet (ISP)**, o **empregador/rede da instituição** e os **sites visitados** continuam podendo ver o acesso;
- **Não apaga** os **arquivos baixados** (continuam na pasta Downloads) nem os **favoritos/marcadores** criados na sessão;
- **Não protege** contra **vírus, *phishing*** ou *keyloggers* instalados no computador;
- As **extensões** ficam, por padrão, **desativadas** (o usuário pode permiti-las).

## Limpar dados de navegação

Atalho: **Ctrl + Shift + Delete** abre, nos três navegadores, a janela para **limpar dados de navegação** (histórico, cookies, cache, senhas, dados de formulário), com **intervalo de tempo** à escolha (última hora, 24 horas, todo o período). Os itens são marcados individualmente: limpar o **cache** não obriga a limpar as **senhas**.

## Segurança no navegador

- **HTTPS e cadeado:** o ícone ao lado do endereço indica conexão **criptografada** (TLS) entre navegador e site. **Atenção:** HTTPS garante que o tráfego é cifrado e que o site tem um certificado; **não garante** que o site seja honesto. Páginas de *phishing* também podem usar HTTPS.
- **Certificado digital** do site: ao clicar no cadeado, é possível ver quem o emitiu.
- **Bloqueador de pop-ups** e **permissões por site** (localização, câmera, microfone, notificações): configuráveis por site.
- **Proteção contra sites maliciosos:** no Edge, o **Microsoft Defender SmartScreen**; no Chrome, a **Navegação segura (*Safe Browsing*)**.
- **Prevenção de rastreamento do Edge:** níveis **Básico, Equilibrado e Estrito**. quanto mais rigoroso, mais rastreadores são bloqueados (e maior a chance de alguns sites **não funcionarem** bem).
- **Atualizações:** manter o navegador **atualizado** corrige falhas de segurança. **Extensões** só de fontes confiáveis.
- **Sincronização:** ao entrar com uma conta (Microsoft no Edge; Google no Chrome), favoritos, senhas, histórico e configurações podem ser **sincronizados** entre dispositivos.

## Atalhos de teclado essenciais (Edge, Chrome e, em sua maioria, Firefox)

*Tabela 3: Descrição operacional.*
| Ação | Atalho |
|---|---|
| Nova guia | **Ctrl + T** |
| Fechar guia | **Ctrl + W** (ou **Ctrl + F4**) |
| **Reabrir** a última guia fechada | **Ctrl + Shift + T** |
| Próxima guia / guia anterior | **Ctrl + Tab** / **Ctrl + Shift + Tab** |
| Ir para a guia nº 1 a 8 | **Ctrl + 1** … **Ctrl + 8** (a **Ctrl + 9** vai para a **última**) |
| Nova janela | **Ctrl + N** |
| Nova janela privativa | **Ctrl + Shift + N** (Edge e Chrome) · **Ctrl + Shift + P** (Firefox) |
| Selecionar a **barra de endereços** | **Ctrl + L**, **Alt + D** ou **F6** |
| Atualizar a página | **F5** ou **Ctrl + R** |
| Atualizar **ignorando o cache** | **Ctrl + F5** ou **Ctrl + Shift + R** |
| Interromper o carregamento | **Esc** |
| Voltar / avançar | **Alt + ←** / **Alt + →** |
| Página inicial | **Alt + Home** |
| **Histórico** | **Ctrl + H** |
| **Downloads** | **Ctrl + J** |
| **Adicionar aos favoritos** | **Ctrl + D** |
| Gerenciador de favoritos | **Ctrl + Shift + O** |
| Mostrar/ocultar barra de favoritos | **Ctrl + Shift + B** (Edge e Chrome) |
| **Limpar dados de navegação** | **Ctrl + Shift + Delete** |
| **Localizar** na página | **Ctrl + F** |
| Imprimir | **Ctrl + P** |
| Salvar a página | **Ctrl + S** |
| Aumentar / diminuir / restaurar o **zoom** | **Ctrl + +** / **Ctrl + −** / **Ctrl + 0** |
| **Tela cheia** | **F11** |
| Ferramentas do desenvolvedor | **F12** |
| Código-fonte da página | **Ctrl + U** |

> [!bizu] Mnemônicos de Atalhos
> *H* de **H**istórico (Ctrl + **H**). o *J* fica ao lado do H no teclado, e é o atalho dos **downloads** (Ctrl + **J**). *T* de **T**ab (guia): Ctrl + T abre; com **Shift**, Ctrl + **Shift** + T **reabre** a última fechada. *N* de **N**ova janela: Ctrl + N; com **Shift**, a janela **privativa**.

## Ferramentas de busca: operadores do Google

*Tabela 4: Descrição operacional.*
| Operador | Efeito | Exemplo |
|---|---|---|
| **" "** (aspas) | **Frase exata** | "lei orgânica nacional" |
| **−** (sinal de menos) | **Exclui** um termo | funcionário −carnaval |
| **OR** (ou barra vertical) | Um termo **ou** outro | edital OR retificação |
| **\*** | Curinga para uma palavra desconhecida | "o melhor \* do mundo" |
| **site:** | Restringe a pesquisa a um **site** ou domínio | site:gov.br concurso |
| **filetype:** | Restringe ao **tipo de arquivo** | edital filetype:pdf |
| **intitle:** | Termo no **título** da página | intitle:edital |
| **inurl:** | Termo no **endereço** | inurl:concurso |
| **..** | **Intervalo numérico** | notebook 2000..3000 |
| **before: / after:** | Resultados **antes/depois** de uma data | edital after:2026 |

Sem operador, a pesquisa já une os termos com **E** (AND) implícito. O Google **ignora** maiúsculas/minúsculas e, na maioria dos casos, acentos; operadores antigos como **+** e **~** foram **descontinuados**.



> [!exemplo]
> Um perito criminal precisa buscar apenas editais em formato PDF publicados em portais governamentais após o ano de 2025. Ele utiliza a sintaxe avançada: `site:pe.gov.br filetype:pdf edital after:2025`. Essa consulta filtra exatamente os documentos pretendidos sem ruído de páginas de notícias.

## Mapa da seção

A tabela reúne os pontos mais cobrados.

| Recurso | O que é ou faz | Atalho ou forma |
| --- | --- | --- |
| Cookie | Pequeno arquivo de dados de um site | Limpo em Ctrl + Shift + Del |
| Cache | Cópia local para carregar mais rápido | Ctrl + F5 recarrega sem ele |
| Histórico | Lista de páginas visitadas | Ctrl + H |
| Navegação privativa | Não guarda histórico nem cookies ao fechar | Ctrl + Shift + N (Edge, Chrome) ou Ctrl + Shift + P (Firefox) |
| Reabrir guia | Recupera a última guia fechada | Ctrl + Shift + T |
| Busca exata | Procura a expressão inteira | Aspas |

### Para fixar

- No Edge, os sites salvos são favoritos; no Chrome e no Firefox, marcadores.
- Cookie é um arquivo de dados, e não um vírus; cache é cópia local; histórico é a lista de visitas.
- A navegação privativa apaga histórico, cookies e formulários ao fechar, mas não apaga downloads nem torna o usuário anônimo.
- Ctrl + Shift + T reabre a última guia fechada, e Ctrl + Shift + Del limpa os dados de navegação.
- Na busca, aspas pedem a expressão exata, o sinal de menos exclui uma palavra e site: restringe a um domínio.