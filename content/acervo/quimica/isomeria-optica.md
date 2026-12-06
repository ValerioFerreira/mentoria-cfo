---
id: "quimica/isomeria-optica"
titulo: "Isomeria óptica"
objetivo: "Reconhecer moléculas quirais, contar estereoisômeros, atribuir R e S e explicar a atividade óptica."
materias: ["quimica"]
base: [{"aula": "quimica/a19", "paginas": "37-70"}]
edital: ["geral:3.2b"]
prerequisitos: ["quimica/isomeria-geometrica", "quimica/hibridizacao-carbono"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-19"
fontes: ["IUPAC, Recommendations 2013 (Blue Book), capítulo P-9, regras de sequência, descritores R e S — https://iupac.qmul.ac.uk/BlueBook/P9.html — consultado em 2026-11-25"]
notas: "SMILES e descritores R/S conferidos com RDKit. Energias de conformação e fatos sobre a talidomida são valores e informações de referência não reconferidos em fonte aberta. Erros da fonte: afirma que compostos meso não são aquirais (são aquirais); chama o exemplo meso de 1,2-bromobutano (o correto é 2,3-dibromobutano); atribui a um só enantiômero da talidomida o efeito terapêutico sem citar a interconversão no organismo; fala em empate de massa atômica nas prioridades (o critério é o número atômico). Aviso de cobertura abaixo de 0,6, quando houver, vem de referências bibliográficas e vocativos do material-base."
---

A sua mão direita é a imagem da esquerda no espelho, mas uma não se sobrepõe à outra. Muitas moléculas têm essa propriedade, e as duas formas podem agir de maneiras muito diferentes no organismo. A **isomeria óptica** estuda esses pares. Provas cobram carbono quiral, número de isômeros, nomes R e S e as propriedades dos enantiômeros.

> [!objetivos]
> - Identificar carbonos quirais e moléculas quirais.
> - Diferenciar enantiômeros, diastereoisômeros e compostos meso.
> - Calcular o número de estereoisômeros e de misturas racêmicas.
> - Atribuir R e S, inclusive na projeção de Fischer.
> - Explicar a atividade óptica e a análise conformacional.

## Desenhos em três dimensões

Para falar de arranjo no espaço, o papel precisa de convenções. A linha comum fica no plano da folha. A **cunha cheia** representa uma ligação que sai em direção ao observador. A **cunha tracejada** representa uma ligação que vai para trás. Um carbono saturado, de geometria tetraédrica, é desenhado com duas ligações no plano, uma cunha cheia e uma tracejada.

Para comparar duas moléculas, pode-se girar mentalmente uma delas sem romper ligações. Ao girar meia volta em torno do eixo vertical, o que estava para a frente passa para trás, e as cunhas trocam de tipo. Se, depois de qualquer giro, os grupos coincidirem um a um, as duas representações são a mesma substância. Se nunca coincidirem e uma for o reflexo da outra, são enantiômeros.

Um teste prático: **uma imagem especular** se constrói trocando as cunhas cheias por tracejadas em um carbono, sem mover os outros grupos. Com um só centro, isso produz o enantiômero. Com vários, é preciso inverter **todos** para obter o enantiômero; inverter só alguns gera um diastereoisômero.

## Quiralidade

### Carbono quiral

Um **carbono quiral**, ou **assimétrico** (marcado como C*), está ligado a **quatro grupos diferentes**. Por isso é sempre saturado, com quatro ligações simples. Comparam-se os **grupos inteiros**, não apenas o átomo ligado: um metil e um etil são diferentes, embora ambos comecem por carbono. Um carbono com dois H, um CH₃ repetido, uma dupla ou uma tripla nunca é quiral.

No 3-metil-hexano, o C3 liga-se a H, CH₃, C₂H₅ e C₃H₇: é quiral. No 3-metilpentano, o C3 tem dois grupos etil iguais: não é. Em anéis, os caminhos para um lado e para o outro precisam ser diferentes.

> [!resolvido] Onde está o carbono quiral
> **Enunciado:** há C* no 2-clorobutano e no 2-cloro-2-metilbutano?
>
> **Raciocínio:** no primeiro, C2 tem H, Cl, CH₃ e C₂H₅. No segundo, C2 tem dois metilas.
>
> **Resposta:** somente o 2-clorobutano.

Não elimine um carbono só porque dois vizinhos dele são carbonos: olhe cada cadeia até a primeira diferença.

### Molécula quiral e plano de simetria

Um objeto é **quiral** quando não se sobrepõe à imagem no espelho. Um objeto com **plano de simetria**, que o divide em metades espelhadas, é **aquiral**: um martelo é aquiral, uma luva é quiral. Uma molécula com **um** carbono quiral é sempre quiral. Com dois ou mais, pode ser quiral ou não, conforme exista simetria interna. Há ainda moléculas quirais sem carbono quiral, como certos alenos, em que a assimetria vem do arranjo do conjunto.

### Como procurar carbonos quirais em desenhos

Em fórmulas de linha, os hidrogênios ficam ocultos, e é preciso trazê-los de volta mentalmente. Um roteiro economiza tempo:

1. Descarte carbonos de CH₃ e de CH₂, que têm H repetidos.
2. Descarte carbonos de dupla ou tripla ligação, inclusive os da carbonila e os de anéis aromáticos.
3. Em cada carbono restante, escreva os quatro grupos ligados e compare.
4. Em anéis, caminhe pelos dois lados a partir do carbono: se a sequência de átomos for diferente em algum ponto, os lados contam como grupos diferentes.

Pense no ibuprofeno, anti-inflamatório cuja fórmula traz um anel benzênico, um grupo isobutil e, do outro lado, CH(CH₃)−COOH. Só o carbono desse último trecho é quiral: liga-se a H, CH₃, COOH e ao anel. O CH do isobutil tem dois metilas iguais.

```molecula Ibuprofeno com um único carbono quiral
{"smiles": "CC(C)Cc1ccc(cc1)[C@H](C)C(=O)O", "rotulo": "ibuprofeno"}
```

> [!resolvido] Carbono quiral em um anel
> **Enunciado:** no 3-metilciclo-hexeno, há carbono quiral?
>
> **Raciocínio:** o C3 liga-se a H e a CH₃. Os outros dois caminhos pelo anel diferem logo no primeiro átomo: de um lado há a dupla C=C, do outro, um CH₂. São quatro grupos diferentes.
>
> **Resposta:** sim, o C3.

Em contraste, no metilciclo-hexano, os dois caminhos pelo anel são idênticos, e não há carbono quiral.

## Enantiômeros, diastereoisômeros e meso

**Estereoisômeros** têm a mesma conectividade e arranjo espacial diferente. A isomeria óptica ocorre com moléculas quirais, e se usa a seguinte classificação.

| Relação | Definição | Propriedades físicas |
| --- | --- | --- |
| Enantiômeros | Imagens no espelho não sobreponíveis | Iguais, salvo a rotação da luz |
| Diastereoisômeros | Estereoisômeros que não são imagens | Diferentes |
| Meso | Tem C* mas é aquiral | Diferentes dos enantiômeros |

Os isômeros cis e trans de um alceno são **diastereoisômeros**: não são imagem um do outro.

Os dois enantiômeros do butan-2-ol são mostrados abaixo.

```molecula Enantiômeros do butan-2-ol
[{"smiles": "CC[C@H](C)O", "rotulo": "(S)-butan-2-ol"}, {"smiles": "CC[C@@H](C)O", "rotulo": "(R)-butan-2-ol"}]
```

### Composto meso

O **composto meso** tem dois ou mais carbonos quirais, mas possui **simetria interna**: uma metade é a imagem da outra, e a molécula é **aquiral** e opticamente inativa. O 2,3-dibromobutano tem três estereoisômeros: o par de enantiômeros (2R,3R) e (2S,3S) e a forma meso (2R,3S), que é idêntica à própria imagem. O ácido tartárico segue o mesmo padrão: um par e uma forma meso.

```molecula Estereoisômeros do 2,3-dibromobutano
[{"smiles": "C[C@H](Br)[C@@H](C)Br", "rotulo": "meso (2R,3S)"}, {"smiles": "C[C@H](Br)[C@H](C)Br", "rotulo": "(2S,3S)"}, {"smiles": "C[C@@H](Br)[C@@H](C)Br", "rotulo": "(2R,3R)"}]
```

### Como saber a relação entre duas moléculas

Compare primeiro a conectividade. Se for diferente, são isômeros planos. Se for igual, observe os centros quirais um a um:

| Relação entre as configurações | Tipo de par |
| --- | --- |
| Todos os centros invertidos | Enantiômeros (salvo forma meso) |
| Pelo menos um igual e outro invertido | Diastereoisômeros |
| Todos iguais | Mesma molécula |

Um par (2R,3R) e (2S,3S) é de enantiômeros; (2R,3R) e (2R,3S) são diastereoisômeros. Essa distinção importa porque os diastereoisômeros têm propriedades diferentes e podem ser separados por destilação ou cristalização. Enantiômeros, não: separá-los exige um ambiente quiral, como uma coluna especial ou a reação com um reagente quiral, que os converte em diastereoisômeros. Esse processo é a **resolução** da mistura racêmica.

> [!resolvido] Classificando um par
> **Enunciado:** que relação há entre (2R,3S)-2-bromo-3-clorobutano e (2S,3S)-2-bromo-3-clorobutano?
>
> **Raciocínio:** a conectividade é igual; o centro 2 está invertido e o 3 é o mesmo.
>
> **Resposta:** diastereoisômeros.

## Quantos estereoisômeros

Com **n** carbonos quirais **diferentes** e sem simetria interna:

    isômeros opticamente ativos = 2ⁿ
    pares de enantiômeros (misturas racêmicas) = 2ⁿ⁻¹

Para um C*, há dois isômeros ativos e um racêmico. Para dois diferentes, há quatro isômeros e dois racêmicos: RR e SS formam um par, RS e SR, outro. Cada molécula tem um enantiômero e dois diastereoisômeros entre os quatro.

> [!resolvido] Quatro carbonos quirais
> **Enunciado:** uma molécula tem quatro carbonos quirais distintos e nenhuma simetria. Quantos isômeros ativos e quantos racêmicos?
>
> **Raciocínio:** 2⁴ = 16 ativos e 2³ = 8 racêmicos.
>
> **Resposta:** 16 e 8.

Quando há **carbonos quirais equivalentes**, as fórmulas não valem diretamente: surgem formas meso, e o total diminui. No ácido tartárico, com dois C* equivalentes, há dois isômeros ativos (um par), um racêmico e um meso, que é inativo.

> [!pegadinha] Fórmula 2ⁿ com simetria
> Antes de aplicar 2ⁿ, verifique se os carbonos quirais têm os mesmos quatro grupos. Se tiverem, há compostos meso e menos isômeros.

Isomeria geométrica e óptica podem se somar. Em uma molécula com um carbono quiral e uma dupla com isomeria E-Z, os centros contam separadamente, e o total é de quatro estereoisômeros: R,E; R,Z; S,E e S,Z.

Numa reação de substituição, a contagem também aparece. A monocloração do 2-metilbutano pode trocar um H de qualquer um dos tipos de carbono. Surgem quatro produtos constitucionalmente diferentes, e os que passam a ter carbono quiral existem como par de enantiômeros, formados em quantidades iguais, ou seja, como racemato. Nenhum produto é opticamente ativo na mistura obtida, já que cada par se compensa.

## Atividade óptica

A luz comum vibra em muitas direções perpendiculares ao caminho. A **luz plano-polarizada** vibra em um único plano, obtido com um polarizador. Substâncias quirais **giram** esse plano; é a **atividade óptica**, medida no **polarímetro**.

- **Dextrógiro** (+): gira no sentido horário, para quem observa.
- **Levógiro** (−): gira no sentido anti-horário.

Dois enantiômeros giram o plano **no mesmo ângulo, em sentidos opostos**. Não há ligação entre o sinal (+/−) e a configuração R/S: o sinal é medido, e a configuração é um nome. Uma **mistura racêmica** (partes iguais dos dois) é **inativa**, porque as rotações se compensam. Um composto meso também é inativo, mas pela simetria da própria molécula.

A **rotação específica** [α] padroniza a medida, dividindo a rotação observada α pela concentração c (g/mL) e pelo comprimento l do tubo (dm): [α] = α / (l × c). Temperatura, comprimento de onda e solvente influenciam e são informados. A **pureza óptica** é a razão entre a rotação específica da amostra e a do enantiômero puro.

> [!resolvido] Calculando a rotação específica
> **Enunciado:** uma solução de concentração 0,10 g/mL, em tubo de 2,0 dm, gira o plano em +2,6°. Qual é [α]?
>
> **Raciocínio:** [α] = 2,6 / (2,0 × 0,10) = 2,6 / 0,20.
>
> **Resposta:** +13°.

> [!resolvido] Pureza óptica
> **Enunciado:** o enantiômero puro tem [α] = +20° e a amostra, +15°. Qual é a pureza óptica?
>
> **Raciocínio:** 15 / 20 = 0,75, isto é, excesso de 75% do isômero dextrógiro. Os outros 25% equivalem a uma mistura racêmica, de modo que há 87,5% do dextrógiro e 12,5% do levógiro.
>
> **Resposta:** 75%.

### Racemização e excesso de um enantiômero

Uma amostra pura pode se transformar, aos poucos, em mistura dos dois enantiômeros, quando alguma reação permite que o carbono quiral inverta sua disposição. Esse processo é a **racemização**: a rotação observada diminui até zero. Em laboratório e na indústria farmacêutica, controla-se temperatura e pH para evitá-lo.

Quando a mistura não é meio a meio, ela tem **excesso enantiomérico**, igual à diferença entre as porcentagens dos dois. Uma amostra com 90% de um e 10% do outro tem excesso de 80%, e a rotação medida é 80% da rotação do isômero puro. Os 20% restantes se comportam como racemato.

Há também quiralidade sem carbono assimétrico. Em um **aleno** como o penta-2,3-dieno, CH₃CH=C=CHCH₃, os grupos das duas pontas ficam em planos perpendiculares. A molécula não se sobrepõe à imagem no espelho, embora nenhum carbono tenha quatro ligantes diferentes.

### Importância biológica

Receptores e enzimas são quirais e distinguem enantiômeros: um pode ter aroma, sabor ou efeito diferente do outro. O caso mais lembrado é o da **talidomida**, vendida como mistura racêmica contra enjoo na gravidez. Um enantiômero está associado ao efeito sedativo e o outro, à malformação fetal. Como as duas formas se convertem uma na outra no organismo, separar o isômero "bom" não resolveria o problema. Propriedades como ponto de fusão, ebulição e solubilidade em meio não quiral são iguais entre enantiômeros.

## Como as bancas cruzam os conceitos

Questões de estereoquímica costumam combinar várias ideias em um só item. Pede-se, por exemplo, o número de centros quirais, depois o número de estereoisômeros e, por fim, se há composto meso. Resolva em ordem: marque os carbonos com quatro grupos diferentes, verifique se há centros equivalentes e só então use as fórmulas.

> [!resolvido] Item combinado sobre o 2,4-dimetil-hexano
> **Enunciado:** quantos carbonos quirais e quantos estereoisômeros tem o 2,4-dimetil-hexano?
>
> **Raciocínio:** o C2 tem dois metilas e não é quiral. O C4 liga-se a H, metil, etil e ao grupo isobutil: é quiral. Há um único centro.
>
> **Resposta:** um carbono quiral e dois estereoisômeros, um par de enantiômeros.

Já no 2-bromo-2-metilbutano, o carbono com o bromo tem dois grupos metila, e não há centro quiral: um só composto, sem atividade óptica. O 3-cloro-3-metil-hexano, ao contrário, tem no C3 quatro grupos distintos (cloro, metil, etil e propil) e é quiral.

## Configuração R e S

O sistema **CIP** (Cahn, Ingold e Prelog) descreve a disposição dos grupos em um C*.

1. **Priorize** os quatro grupos: maior número atômico, maior prioridade. Em empate, compare os átomos seguintes até a primeira diferença. Ligações múltiplas duplicam os átomos (em C=O, o carbono conta como ligado a dois oxigênios). Isótopo de maior massa ganha.
2. **Olhe** a molécula com o grupo de **menor prioridade** apontando para longe de você.
3. **Siga** os outros três, do maior ao menor: sentido **horário** é **R**; **anti-horário** é **S**.

O fluxograma resume o método.

```mermaid Roteiro para atribuir R ou S
flowchart TD
  A[Priorizar os quatro grupos] --> B[Menor prioridade para trás]
  B --> C{Sentido do 1 ao 3}
  C -->|horário| R[R]
  C -->|anti-horário| S[S]
```

> [!resolvido] Ordenando prioridades do ácido láctico
> **Enunciado:** no ácido 2-hidroxipropanoico, ordene os grupos do C2.
>
> **Raciocínio:** os vizinhos são O (OH), C (COOH), C (CH₃) e H. O oxigênio ganha. Entre os carbonos, o da carboxila tem (O, O, O) e o do metil (H, H, H).
>
> **Resposta:** OH > COOH > CH₃ > H.

Entre CHO e CH₂OH, o aldeído ganha: o carbono conta (O, O, H), contra (O, H, H) do álcool.

### Mais um exemplo completo

> [!resolvido] Configuração do 2-bromobutano
> **Enunciado:** no carbono quiral do 2-bromobutano, o Br aponta para a frente, o etil fica à direita, o metil à esquerda e o H para trás. Visto de frente, o Br está no alto. Qual é a configuração?
>
> **Raciocínio:** prioridades: Br > C₂H₅ > CH₃ > H. O H já está para trás. O caminho vai do Br (alto) ao etil (embaixo à direita) e ao metil (embaixo à esquerda): sentido horário.
>
> **Resposta:** R.

Quando o grupo de menor prioridade não está para trás, há dois caminhos: girar a molécula mentalmente ou ler o sentido como está e **inverter** o resultado caso o grupo 4 aponte para a frente. Se ele estiver no plano do papel, troque-o de lugar com o grupo que aponta para trás, determine o sentido e inverta uma vez, pois uma troca muda a configuração.

### Séries D e L

Em açúcares e aminoácidos, usa-se também a notação **D** e **L**, que compara a molécula com o gliceraldeído. Na projeção de Fischer, com a cadeia na vertical e o carbono mais oxidado no alto, nos açúcares o grupo do carbono quiral mais distante dele indica a série: OH à direita é **D**; à esquerda, **L**. Nos aminoácidos, olha-se o grupo −NH₂ do carbono alfa (vizinho do −COOH, que fica no alto): à direita é **D**; à esquerda, **L**. Os aminoácidos das proteínas são, em geral, **L**. Essas letras **não** informam o sentido da rotação da luz.

## Projeção de Fischer

Na **projeção de Fischer**, o carbono quiral é o cruzamento de duas linhas. As **horizontais** saem para **frente** do plano; as **verticais** vão para **trás**. Convenciona-se colocar a cadeia carbônica na vertical.

A figura mostra o gliceraldeído nas duas formas.

```svg Projeções de Fischer do gliceraldeído
<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="600" height="220" fill="#ffffff"/>
<line x1="150" y1="50" x2="150" y2="150" stroke="#0e1b2e" stroke-width="2"/>
<line x1="90" y1="100" x2="210" y2="100" stroke="#0e1b2e" stroke-width="2"/>
<text x="136" y="40" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">CHO</text>
<text x="124" y="170" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">CH₂OH</text>
<text x="65" y="105" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">H</text>
<text x="218" y="105" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">OH</text>
<text x="80" y="205" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">(R)-gliceraldeído</text>
<line x1="440" y1="50" x2="440" y2="150" stroke="#0e1b2e" stroke-width="2"/>
<line x1="380" y1="100" x2="500" y2="100" stroke="#0e1b2e" stroke-width="2"/>
<text x="426" y="40" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">CHO</text>
<text x="414" y="170" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">CH₂OH</text>
<text x="348" y="105" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">HO</text>
<text x="508" y="105" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">H</text>
<text x="370" y="205" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">(S)-gliceraldeído</text>
</svg>
```

Para ler R ou S em Fischer:

1. Ordene os grupos.
2. Percorra do 1 ao 3 e anote o sentido.
3. Se o grupo 4 está na **vertical** (para trás), o sentido lido vale. Se está na **horizontal** (para frente), **inverta**.

> [!resolvido] Lendo o gliceraldeído
> **Enunciado:** na primeira figura, o H está à esquerda e o OH à direita. Qual é a configuração?
>
> **Raciocínio:** OH > CHO > CH₂OH > H. Do OH (direita) ao CHO (alto) e ao CH₂OH (baixo), o caminho é anti-horário. O H está na horizontal: inverte-se.
>
> **Resposta:** R.

Girar a projeção **180°** no plano mantém a configuração; girar **90°** a inverte. **Trocar dois grupos** uma vez inverte R e S, e duas trocas restauram. Por isso, para comparar duas projeções, conte quantas trocas levam uma à outra: número par indica a mesma molécula; número ímpar, o enantiômero, quando há um único centro.

### Dois centros em Fischer

Com dois carbonos quirais, desenha-se a cadeia vertical e um cruzamento para cada centro. Quando os grupos são equivalentes, como nos dois OH do ácido tartárico, o composto **meso** aparece com os dois OH do **mesmo lado**: um plano horizontal no meio divide a figura em metades espelhadas. Os enantiômeros têm os OH em lados opostos.

```svg Fischer do ácido tartárico meso e de um enantiômero
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="600" height="260" fill="#ffffff"/>
<line x1="150" y1="40" x2="150" y2="190" stroke="#0e1b2e" stroke-width="2"/>
<line x1="95" y1="85" x2="205" y2="85" stroke="#0e1b2e" stroke-width="2"/>
<line x1="95" y1="145" x2="205" y2="145" stroke="#0e1b2e" stroke-width="2"/>
<text x="128" y="30" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">COOH</text>
<text x="128" y="212" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">COOH</text>
<text x="70" y="90" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">H</text>
<text x="212" y="90" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">OH</text>
<text x="70" y="150" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">H</text>
<text x="212" y="150" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">OH</text>
<line x1="60" y1="115" x2="240" y2="115" stroke="#059669" stroke-width="2" stroke-dasharray="6 4"/>
<text x="75" y="245" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">meso: há plano de simetria</text>
<line x1="440" y1="40" x2="440" y2="190" stroke="#0e1b2e" stroke-width="2"/>
<line x1="385" y1="85" x2="495" y2="85" stroke="#0e1b2e" stroke-width="2"/>
<line x1="385" y1="145" x2="495" y2="145" stroke="#0e1b2e" stroke-width="2"/>
<text x="418" y="30" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">COOH</text>
<text x="418" y="212" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">COOH</text>
<text x="360" y="90" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">H</text>
<text x="502" y="90" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">OH</text>
<text x="352" y="150" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#d4301f">HO</text>
<text x="502" y="150" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">H</text>
<text x="395" y="245" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">um dos enantiômeros</text>
</svg>
```

## Análise conformacional

**Conformações** são arranjos que se obtêm apenas **girando ligações simples**, sem romper ligações; não são isômeros isoláveis nas condições comuns. **Configurações** (como R e S) só mudam com quebra de ligação.

A **projeção de Newman** olha a molécula ao longo da ligação C−C: o carbono da frente é o ponto em que três ligações se encontram, e o de trás é um círculo.

No **etano**, a conformação **alternada** (estrelada) tem os H dos dois carbonos o mais afastados possível e é a de menor energia; a **eclipsada** (em coincidência) é a de maior energia, cerca de 12 kJ/mol acima, pela tensão de torção. No **butano**, olhando a ligação central:

| Conformação | Ângulo entre os metilas | Energia relativa |
| --- | --- | --- |
| Anti | 180° | Menor |
| Gauche | 60° | Um pouco maior |
| Eclipsada metil-H | 120° | Alta |
| Eclipsada metil-metil | 0° | Máxima |

A preferência vem da torção e da **repulsão entre grupos volumosos** (efeito estérico). Em moléculas com grupos grandes, a conformação mais estável tende a ser a anti, que os afasta ao máximo, desde que preserve a configuração de cada carbono.

> [!pegadinha] Rotação não cria enantiômero
> Girar uma ligação simples muda a conformação, mas não a configuração. Dois confômeros são a mesma substância.

### Ciclo-hexano

O anel de seis carbonos não é plano. A conformação de **cadeira** mantém ângulos próximos de 109,5° e deixa as ligações vizinhas alternadas, sem tensão significativa: é a mais estável. A conformação de **barco** tem ligações eclipsadas e hidrogênios muito próximos, e é menos estável. Entre elas há formas intermediárias, como a torcida. Em cada carbono da cadeira, uma posição aponta para cima ou para baixo (**axial**) e a outra para fora do anel (**equatorial**). Grupos volumosos preferem a posição **equatorial**, onde sofrem menos repulsão.

> [!resolvido] Escolhendo a conformação
> **Enunciado:** no metilciclo-hexano, qual posição do metil é mais estável?
>
> **Raciocínio:** na posição axial, o metil fica perto dos hidrogênios axiais do mesmo lado do anel; na equatorial, afasta-se.
>
> **Resposta:** a posição equatorial.

As energias envolvidas são pequenas, e à temperatura ambiente a rotação é muito rápida. Por isso, os confômeros não se separam: coexistem em proporções que favorecem os de menor energia. No butano líquido ou gasoso, a maior parte das moléculas está na forma anti, e uma parcela menor, nas formas gauche.

## Estabilidade de alcenos

Medindo o calor liberado na hidrogenação, vê-se que alcenos com mais grupos alquila na dupla são **mais estáveis**, e o isômero **trans** (E) costuma ser mais estável que o **cis** (Z), porque no cis os grupos se repelem. Maior calor liberado indica composto menos estável.

A explicação habitual é que os grupos alquila doam densidade eletrônica aos carbonos sp² da dupla e a estabilizam. Assim, a ordem usual de estabilidade vai do eteno ao alceno tetrassubstituído: sem substituintes, mono, di (com trans acima de cis), tri e tetra. O calor de hidrogenação só permite comparar alcenos que formam o mesmo alcano, como o but-1-eno, o cis-but-2-eno e o trans-but-2-eno, que dão butano.

## Roteiro de resolução

Diante de um desenho, siga sempre a mesma ordem. Primeiro, localize os carbonos saturados com quatro grupos diferentes e marque cada um. Segundo, verifique se há centros equivalentes ou um plano de simetria, o que indica forma meso. Terceiro, conte: com n centros distintos, 2ⁿ isômeros ativos e a metade desse número em racêmicos. Quarto, se o enunciado pedir R ou S, ordene prioridades, afaste o quarto grupo e leia o sentido. Por último, confira a pergunta sobre atividade óptica: molécula aquiral, forma meso e mistura racêmica não desviam a luz.

A maior parte dos erros vem de pular o segundo passo, aplicando 2ⁿ a moléculas simétricas, ou de confundir o sinal de rotação com a configuração. Também é comum esquecer os hidrogênios implícitos de um desenho de linha e marcar como quiral um carbono de CH₂.

## Mapa da seção

A tabela concentra o essencial.

| Conceito | Ideia-chave |
| --- | --- |
| Carbono quiral | Quatro grupos diferentes |
| Enantiômeros | Imagens não sobreponíveis, rotações opostas |
| Diastereoisômeros | Estereoisômeros que não são imagens |
| Meso | Quiralidade interna compensada; inativo |
| Contagem | 2ⁿ ativos e 2ⁿ⁻¹ racêmicos, sem simetria |
| R e S | Menor prioridade para trás; horário é R |
| Fischer | Horizontal para frente; se o 4º é horizontal, inverta |

### Para fixar

- Carbono quiral tem quatro ligantes diferentes e é sempre saturado.
- Enantiômeros têm as mesmas propriedades físicas, salvo o sentido da rotação da luz.
- Mistura racêmica e composto meso são opticamente inativos, por motivos diferentes.
- Sem simetria interna, há 2ⁿ isômeros ativos e 2ⁿ⁻¹ racêmicos.
- Sinal (+) ou (−) não se deduz da configuração R ou S.
- Em Fischer, giro de 180° mantém a configuração; de 90° ou uma troca de grupos inverte.
- Conformação alternada é mais estável que a eclipsada; no butano, a anti é a preferida.
