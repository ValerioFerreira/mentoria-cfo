---
id: "fisica/forca-tres-leis-newton"
titulo: "Força e as três leis de Newton"
objetivo: "Reconhecer um par ação e reação e distinguir suas características."
materias: ["fisica"]
base: [{"aula": "fisica/a05", "paginas": "3-13"}]
edital: ["geral:2.2", "geral:2.5", "geral:2.9"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-38"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a05/s01: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s². Dados fictícios. A relação histórica entre força e movimento (Aristóteles, Galileu e Newton) é tratada de modo introdutório e sem datas precisas."
costura: "nenhuma"
origem: [{"trecho": "fisica/a05/s01", "partes": "todas"}]
blocos: [{"titulo": "O que é força", "trecho": "fisica/a05/s01"}, {"titulo": "Primeira lei: a lei da inércia", "trecho": "fisica/a05/s01"}, {"titulo": "Segunda lei: o princípio fundamental da dinâmica", "trecho": "fisica/a05/s01"}, {"titulo": "Terceira lei: ação e reação", "trecho": "fisica/a05/s01"}, {"titulo": "Resumo das três leis", "trecho": "fisica/a05/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a05/s01"}]
---
A Cinemática descreve como um corpo se move; a **Dinâmica** explica **por que** ele se move assim. A causa do movimento, ou melhor, da mudança no movimento, é a **força**. Esta seção define força, conta como a ideia de movimento mudou de Aristóteles a Newton e apresenta as três leis que sustentam toda a mecânica clássica: a lei da inércia, o princípio fundamental da dinâmica e a lei da ação e reação. São leis de enunciado curto e aplicação ampla, e por isso aparecem em prova tanto como pergunta conceitual quanto como base de cálculo.

> [!objetivos]
> - Definir força e identificar sua unidade, o newton.
> - Explicar a relação histórica entre força e movimento e o conceito de inércia.
> - Aplicar a segunda lei, F = m·a, e reconhecer os estados de equilíbrio.
> - Reconhecer um par ação e reação e distinguir suas características.

## O que é força

**Força** é o agente físico capaz de **acelerar** um corpo, isto é, de mudar o módulo, a direção ou o sentido de sua velocidade, ou de deformá-lo. Como tem módulo, direção e sentido, é uma **grandeza vetorial**. A unidade no Sistema Internacional é o **newton (N)**, em homenagem a Sir Isaac Newton:

    1 N = 1 kg · m/s²

Isto é, 1 N é a força que imprime a aceleração de 1 m/s² a um corpo de 1 kg. Existe ainda o **quilograma-força (kgf)**, que é o peso de uma massa de 1 kg na superfície da Terra e vale cerca de 9,8 N, ou 10 N quando se adota g = 10 m/s². A unidade será útil no capítulo da força peso.

### Uma ideia que mudou

Aristóteles defendia que um corpo só se mantém em movimento enquanto uma força o empurra: tirada a força, o corpo para. Era uma ideia natural, porque na experiência cotidiana tudo para por causa do atrito. Galileu mostrou que, sem atrito, um corpo em movimento continuaria se movendo para sempre, e que a força é necessária não para **manter** o movimento, mas para **mudá-lo**. Newton organizou essas ideias em três leis. Por isso a relação correta entre força e movimento é entre força e **aceleração**, e não entre força e velocidade.

## Primeira lei: a lei da inércia

Enunciado: **todo corpo tende a permanecer em repouso ou em movimento retilíneo uniforme, a menos que uma força externa o obrigue a mudar esse estado.**

A **inércia** é essa tendência de manter o estado de movimento. Há dois casos:

- **Inércia de repouso:** o corpo parado tende a continuar parado.
- **Inércia de movimento:** o corpo em movimento tende a continuar com a mesma velocidade, na mesma direção e no mesmo sentido.

Exemplos clássicos: quando o ônibus freia, os passageiros são projetados para a frente, porque seus corpos tendem a manter a velocidade que tinham, até que o corrimão, o banco ou o chão os faça parar. Em uma colisão de trânsito acontece o mesmo, e é por isso que o cinto de segurança é necessário. Quem encaixa um martelo no cabo batendo o cabo no chão usa a inércia: o cabo para de repente, e a cabeça de ferro continua descendo e se encaixa.

> [!pegadinha]
> Dizer que a inércia é uma força, ou que ela "empurra" os passageiros do ônibus para a frente. A inércia é uma **propriedade** dos corpos, e não uma força. Os passageiros vão para a frente porque nenhuma força os freia no mesmo instante em que o ônibus é freado.

## Segunda lei: o princípio fundamental da dinâmica

A **força resultante** sobre um corpo é proporcional à aceleração que ele adquire. A constante de proporcionalidade é a massa, que mede a inércia do corpo:

    F_R = m · a

A força resultante e a aceleração têm a **mesma direção** e o **mesmo sentido**. Para obter a força em newtons, a massa deve estar em quilogramas e a aceleração em m/s². Dois fatos práticos decorrem da fórmula. Para uma mesma força, o corpo de maior massa adquire menor aceleração: é por isso que um carrinho de supermercado cheio é mais difícil de empurrar que um vazio. E, para uma mesma massa, quanto maior a força, maior a aceleração.

> [!resolvido] Força resultante e aceleração
> **Enunciado.** Um bloco de 5 kg, sobre uma superfície sem atrito, recebe uma força de 30 N para a direita e outra de 10 N para a esquerda. Calcule a força resultante e a aceleração do bloco.
>
> **Raciocínio.** Forças na mesma reta somam-se com sinal. A segunda lei dá a aceleração.
>
> **Conta.** F_R = 30 − 10 = 20 N para a direita. a = F_R/m = 20/5 = 4 m/s².
>
> **Resposta.** A força resultante é de 20 N para a direita e a aceleração é de 4 m/s², também para a direita.

### Os dois estados de equilíbrio

Quando a força resultante é **nula**, o corpo está em equilíbrio. Há dois tipos:

| Equilíbrio | Força resultante | Estado do corpo |
| --- | --- | --- |
| Estático | Nula | Em repouso |
| Dinâmico | Nula | Em movimento retilíneo uniforme |

Uma consequência importante: um corpo pode estar em movimento mesmo sem força resultante. Um carro em linha reta a velocidade constante, por exemplo, está em equilíbrio dinâmico: o motor equilibra o atrito e a resistência do ar. A ideia de que "para haver movimento é preciso haver força" é uma herança da física de Aristóteles.

> [!bizu]
> Para a prova, a pergunta-chave é sempre: **a velocidade está mudando?** Se está (módulo, direção ou sentido), há aceleração e, portanto, força resultante. Se não está, a resultante é nula, quer o corpo esteja parado, quer se mova em linha reta com velocidade constante.

## Terceira lei: ação e reação

Enunciado: **a toda ação corresponde uma reação, de mesmo módulo e mesma direção, mas de sentido oposto, aplicada em corpo diferente.**

Para que duas forças formem um par ação e reação, devem valer todas estas condições ao mesmo tempo:

| Condição | O que significa |
| --- | --- |
| Mesmo módulo | As intensidades são iguais |
| Mesma direção | Atuam na mesma reta |
| Sentidos opostos | Um é o contrário do outro |
| Corpos diferentes | Cada força atua em um dos dois corpos |

Além disso, as duas forças são da mesma natureza (se uma é de contato, a outra também) e surgem e desaparecem **simultaneamente**. Quando uma bola atinge a cabeça de um jogador, a bola aplica uma força na cabeça, e a cabeça aplica na bola uma força de mesmo módulo e sentido oposto. Se você empurra a parede, a parede empurra você com a mesma força. Se o cavalo puxa a carroça, a carroça puxa o cavalo para trás com a mesma intensidade.

> [!atencao] Ação e reação não se anulam
> Como as duas forças atuam em corpos diferentes, elas **não se anulam**. Somar forças para achar a resultante vale apenas para forças aplicadas no **mesmo** corpo. E o peso de um objeto sobre uma mesa e a força normal da mesa sobre ele **não** são um par ação e reação, porque atuam no mesmo corpo e têm naturezas diferentes. A reação do peso da Terra sobre o objeto é a atração do objeto sobre a Terra.

```svg Normal e peso no bloco: forças que não formam par ação e reação
<svg viewBox="0 0 560 220" xmlns="http://www.w3.org/2000/svg">
  <rect x="150" y="150" width="260" height="30" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <rect x="240" y="90" width="80" height="60" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="280" y1="120" x2="280" y2="40" stroke="#2563eb" stroke-width="3"/>
  <polygon points="274,48 280,32 286,48" fill="#2563eb"/>
  <line x1="280" y1="120" x2="280" y2="190" stroke="#d4301f" stroke-width="3"/>
  <polygon points="274,182 280,198 286,182" fill="#d4301f"/>
  <text x="292" y="50" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">normal (da mesa no bloco)</text>
  <text x="292" y="205" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">peso (da Terra no bloco)</text>
  <text x="10" y="20" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">Normal e peso atuam no mesmo corpo: não são ação e reação</text>
</svg>
```

## Resumo das três leis

| Lei | Nome | Ideia |
| --- | --- | --- |
| Primeira | Inércia | Sem resultante, o corpo mantém o repouso ou o MRU |
| Segunda | Princípio fundamental | F_R = m·a, na mesma direção e sentido da aceleração |
| Terceira | Ação e reação | Forças iguais e opostas em corpos diferentes |

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Inércia:** situações do cotidiano (freada do ônibus, toalha puxada de uma mesa) para identificar qual lei explica o fenômeno.
- **Segunda lei:** cálculo da aceleração ou da força resultante com uma ou mais forças em uma reta.
- **Equilíbrio:** perguntar se um corpo em movimento retilíneo uniforme tem resultante nula.
- **Ação e reação:** reconhecer se duas forças formam um par; é comum a pegadinha do peso e da normal.
- **Unidades:** equivalência entre newton, quilograma-força e kg·m/s².

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Força | Grandeza vetorial; unidade N | 1 N = 1 kg·m/s² |
| Inércia | Tendência de manter repouso ou MRU | Não é uma força |
| Segunda lei | F_R = m·a | F_R e a têm mesmo sentido |
| Equilíbrio | F_R = 0 | Estático (repouso) ou dinâmico (MRU) |
| Ação e reação | Forças iguais e opostas | Em corpos diferentes; não se anulam |

### Para fixar

- Força é grandeza vetorial, e sua unidade é o newton (1 N = 1 kg·m/s²).
- A força muda o movimento (produz aceleração), e não é necessária para manter a velocidade.
- A primeira lei diz que, sem força resultante, o corpo mantém o repouso ou o MRU.
- A inércia é propriedade dos corpos, e a massa a mede.
- A segunda lei é F_R = m·a, com resultante e aceleração de mesmo sentido.
- Resultante nula significa equilíbrio estático ou dinâmico.
- Ação e reação têm mesmo módulo, mesma direção, sentidos opostos e atuam em corpos diferentes.
- Ação e reação não se anulam; peso e normal não são ação e reação.
