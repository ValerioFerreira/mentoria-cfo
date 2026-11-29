---
id: "fisica/teorema-pascal-principio-arquimedes"
titulo: "Teorema de Pascal e princípio de Arquimedes"
objetivo: "Prever se um corpo afunda, flutua ou fica em equilíbrio no interior do líquido."
materias: ["fisica"]
base: [{"aula": "fisica/a10", "paginas": "12-21"}]
edital: ["geral:2.19"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-42"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a10/s02: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s² e densidade da água de 1000 kg/m³. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a10/s02", "partes": "todas"}]
blocos: [{"titulo": "Teorema de Pascal", "trecho": "fisica/a10/s02"}, {"titulo": "Princípio de Arquimedes", "trecho": "fisica/a10/s02"}, {"titulo": "Flutuação: afunda ou flutua?", "trecho": "fisica/a10/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a10/s02"}]
---
Duas ideias dominam a hidrostática depois de Stevin: a **pressão se transmite** por todo o fluido (Pascal) e **todo corpo mergulhado recebe uma força para cima** (Arquimedes). A primeira explica o macaco hidráulico e os freios do carro; a segunda, por que o navio flutua, o balão sobe e a pedra afunda.

> [!objetivos]
> - Enunciar e aplicar o teorema de Pascal à prensa hidráulica.
> - Enunciar o princípio de Arquimedes e calcular o empuxo.
> - Distinguir peso real, empuxo e peso aparente.
> - Prever se um corpo afunda, flutua ou fica em equilíbrio no interior do líquido.

## Teorema de Pascal

Enunciado: **a variação de pressão aplicada a um ponto de um fluido incompressível em equilíbrio transmite-se integralmente a todos os pontos do fluido e às paredes do recipiente.**

A aplicação clássica é a **prensa hidráulica**: dois cilindros, um estreito (área A₁) e outro largo (área A₂), ligados por um líquido. Uma força F₁ no êmbolo estreito cria uma pressão p = F₁/A₁, que chega ao êmbolo largo e produz ali uma força F₂ = p·A₂. Como a pressão é a mesma:

    F₁ / A₁ = F₂ / A₂

A força é **multiplicada** na razão entre as áreas. Em compensação, o líquido é incompressível: o volume deslocado é o mesmo nos dois lados, e por isso o êmbolo estreito percorre uma distância **maior**, na mesma razão. O **trabalho** é o mesmo nos dois lados, o que significa que a prensa multiplica a força sem criar energia.

> [!resolvido] Macaco hidráulico
> **Enunciado.** O êmbolo menor de um macaco hidráulico tem 20 cm² e o maior, 400 cm². Que força deve ser aplicada no êmbolo menor para equilibrar uma carga de 2000 N no maior? E quanto sobe a carga se o êmbolo menor desce 40 cm?
>
> **Raciocínio.** A pressão é a mesma nos dois êmbolos. O volume deslocado também.
>
> **Conta.** F₁ = F₂ · A₁/A₂ = 2000 · 20/400 = 100 N. A razão das áreas é 20; logo a carga sobe 40/20 = 2 cm.
>
> **Resposta.** São necessários 100 N, e a carga sobe 2 cm.

> [!pegadinha]
> Concluir que a prensa hidráulica "ganha energia" ou "ganha trabalho". Ela só troca **força por deslocamento**: o que se ganha em força perde-se em distância. Também não é a **força** que é igual nos dois êmbolos, e sim a **pressão**.

O enunciado leva o nome do francês Blaise Pascal. A razão A₂/A₁ é a **vantagem mecânica** da prensa: com ela, uma pessoa consegue levantar um carro pesado numa oficina, empurrando um pistão pequeno. O mesmo princípio funciona no freio a disco do automóvel, em que a força do pedal passa pelo fluido de freio, dentro de tubos, até chegar às rodas, e nas cadeiras de dentista e nas direções assistidas. O fluido precisa estar sem bolhas de ar, porque o ar é compressível e absorveria parte do incremento de pressão.

## Princípio de Arquimedes

Enunciado: **todo corpo total ou parcialmente mergulhado em um fluido em equilíbrio recebe uma força vertical, para cima, cujo módulo é igual ao peso do fluido deslocado por ele.**

Essa força é o **empuxo**. Como o peso do fluido deslocado é massa vezes g, e a massa é a densidade vezes o volume deslocado:

    E = d_líquido · V_deslocado · g

O empuxo existe porque a pressão na parte de baixo do corpo é maior que na de cima (Stevin), e a diferença de forças resulta numa força para cima. Dois pontos são essenciais:

- O empuxo depende da **densidade do líquido**, do **volume submerso** e de g. Não depende do material, nem do peso, nem da profundidade em que o corpo está.
- O volume que importa é o **volume do fluido deslocado**, isto é, a parte do corpo que está dentro do líquido.

### Peso aparente

Quando o corpo está totalmente submerso e preso a um dinamômetro (ou segurado por uma corda), a leitura é menor que o peso real, porque o empuxo ajuda a sustentá-lo:

    P_aparente = P − E

> [!resolvido] Bloco na água
> **Enunciado.** Um bloco maciço de 2 L, pesando 50 N no ar, é totalmente mergulhado na água (d = 1000 kg/m³, g = 10 m/s²). Calcule o empuxo e o peso aparente.
>
> **Raciocínio.** O volume deslocado é igual ao volume do bloco, 2 L = 0,002 m³.
>
> **Conta.** E = 1000 · 0,002 · 10 = 20 N. P_aparente = 50 − 20 = 30 N.
>
> **Resposta.** O empuxo é de 20 N, e o dinamômetro marca 30 N.

## Flutuação: afunda ou flutua?

A condição de flutuação depende da comparação entre o peso e o empuxo máximo (corpo totalmente submerso), o que equivale a comparar densidades:

| Situação | Comparação | Resultado |
| --- | --- | --- |
| Corpo mais denso que o líquido | d_corpo > d_líquido | Afunda (P > E) |
| Corpo com a mesma densidade | d_corpo = d_líquido | Fica em equilíbrio no interior |
| Corpo menos denso que o líquido | d_corpo < d_líquido | Flutua, parcialmente submerso |

Quando o corpo flutua em repouso, o empuxo é igual ao peso, e a fração submersa é a razão entre as densidades:

    V_submerso / V_corpo = d_corpo / d_líquido

Um bloco de madeira de 600 kg/m³ flutua na água com 60% do volume submerso. O gelo, de cerca de 900 kg/m³, fica com 90% submerso, razão pela qual a maior parte de um iceberg não aparece.

```svg Corpo flutuando: empuxo igual ao peso
<svg viewBox="0 0 560 220" xmlns="http://www.w3.org/2000/svg">
  <rect x="100" y="110" width="360" height="100" fill="none" stroke="#2563eb" stroke-width="2"/>
  <rect x="230" y="70" width="100" height="90" fill="none" stroke="#0e1b2e" stroke-width="2"/>
  <line x1="280" y1="115" x2="280" y2="30" stroke="#2563eb" stroke-width="3"/>
  <polygon points="274,40 280,24 286,40" fill="#2563eb"/>
  <line x1="280" y1="115" x2="280" y2="190" stroke="#d4301f" stroke-width="3"/>
  <polygon points="274,182 280,198 286,182" fill="#d4301f"/>
  <text x="292" y="45" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">empuxo E</text>
  <text x="292" y="185" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">peso P</text>
  <text x="10" y="20" font-family="Public Sans, Arial, sans-serif" font-size="13" fill="#0e1b2e">Em repouso na superfície: E = P</text>
</svg>
```

Quando o corpo está inteiro imerso e solto, a posição dele no interior do líquido é de equilíbrio apenas se as densidades forem iguais; qualquer diferença o faz subir ou descer. Já o corpo que flutua se mantém em equilíbrio estável na superfície, porque, se afundar um pouco mais, o empuxo cresce e o devolve à posição inicial. Um navio de aço flutua porque é um casco oco: a densidade **média** do conjunto (aço, ar e carga) é menor que a da água. Um submarino altera sua densidade média enchendo ou esvaziando tanques de lastro com água: com o tanque cheio, afunda; vazio, sobe.

> [!atencao] Empuxo e peso são forças diferentes
> O empuxo atua **no corpo**, de baixo para cima, e é o peso do fluido deslocado, não o peso do corpo. Em um corpo que flutua, os dois têm o mesmo módulo, mas isso é consequência do equilíbrio, e não uma identidade. Em um corpo que afunda, o empuxo é menor que o peso.

> [!bizu]
> Para qualquer questão de Arquimedes, comece pela pergunta: **qual é o volume de líquido deslocado?** Se o corpo está totalmente submerso, é o volume do corpo. Se flutua, é a parte submersa, e o empuxo é igual ao peso.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Prensa hidráulica:** força necessária no êmbolo menor, razão entre as áreas e o deslocamento dos êmbolos.
- **Empuxo:** cálculo de E com o volume deslocado, muitas vezes com dados em litros ou cm³ que exigem conversão.
- **Peso aparente:** leitura de um dinamômetro com o corpo mergulhado.
- **Flutuação:** que fração do corpo fica submersa, ou o que ocorre quando o corpo passa da água doce para a água salgada, mais densa, onde o empuxo máximo é maior e o corpo submerge menos.
- **Conceito:** afirmar que o empuxo depende da profundidade ou do material do corpo, o que é falso.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Pascal | F₁/A₁ = F₂/A₂ | Iguala a pressão, e não a força |
| Prensa | Multiplica a força | Deslocamento inversamente proporcional |
| Arquimedes | E = d_líq · V_desl · g | Volume deslocado, e não do corpo inteiro |
| Peso aparente | P − E | Só com o corpo submerso e sustentado |
| Flutuação | Fração = d_corpo/d_líq | Em equilíbrio, E = P |

### Para fixar

- A pressão aplicada a um fluido incompressível se transmite integralmente a todos os pontos.
- Na prensa hidráulica, F₁/A₁ = F₂/A₂, e a força se multiplica na razão das áreas.
- A prensa não multiplica trabalho: o êmbolo menor percorre distância maior.
- O empuxo é uma força vertical, para cima, igual ao peso do fluido deslocado.
- E = d_líquido · V_deslocado · g, sem depender da profundidade nem do material.
- O peso aparente de um corpo submerso é P − E.
- O corpo menos denso que o líquido flutua, e a fração submersa é d_corpo/d_líquido.
- Em equilíbrio na superfície, o empuxo é igual ao peso.
