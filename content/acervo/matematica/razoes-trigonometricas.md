---
id: "matematica/razoes-trigonometricas"
titulo: "Razões trigonométricas no triângulo retângulo"
objetivo: "Medir ângulos em graus e radianos e calcular lados e ângulos de triângulos retângulos com seno, cosseno e tangente."
materias: ["matematica"]
base: [{"aula": "matematica/a17", "paginas": "8-20"}]
edital: ["geral:2.4", "geral:2.11"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-ESCRITA-14"
fontes: ["OpenStax, Algebra and Trigonometry 2e, seções 7.1 (Angles) e 7.2 (Right Triangle Trigonometry) — https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-1-angles e https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry — consultado em 2026-11-25"]
notas: ""
---
A trigonometria do triângulo retângulo liga a medida de um ângulo ao comprimento dos lados. Com ela se calcula a altura que uma escada alcança, a distância até um prédio ou a extensão de uma rampa sem medir tudo diretamente. As provas pedem a conversão entre graus e radianos, a escolha da razão certa e os valores dos ângulos de 30°, 45° e 60°.

> [!objetivos]
> - Classificar ângulos e converter medidas entre graus e radianos.
> - Identificar hipotenusa, cateto oposto e cateto adjacente em relação a um ângulo.
> - Calcular seno, cosseno e tangente e usar essas razões para achar lados.
> - Reproduzir e aplicar os valores dos ângulos de 30°, 45° e 60°.

## Ângulos e suas medidas

Um **ângulo** é a abertura formada por duas semirretas de mesma origem. A origem é o vértice e as semirretas são os lados. A medida do ângulo não depende do comprimento desenhado dos lados: depende apenas da abertura.

A unidade mais usada no dia a dia é o **grau**. Uma volta completa tem 360°, de modo que 1° é a 360ª parte da volta. A tabela abaixo reúne as classificações por medida.

| Classificação | Medida |
| --- | --- |
| Agudo | entre 0° e 90° |
| Reto | 90° |
| Obtuso | entre 90° e 180° |
| Raso (meia volta) | 180° |
| Volta completa | 360° |

Dois ângulos são **complementares** quando somam 90° e **suplementares** quando somam 180°. O complemento de 35° é 55°, e o suplemento de 35° é 145°. Dois ângulos **opostos pelo vértice**, formados por duas retas que se cruzam, têm a mesma medida. Já os ângulos vizinhos sobre uma mesma reta somam 180°.

Em paralelas cortadas por uma transversal, os ângulos correspondentes têm a mesma medida, assim como os alternos internos. Essa propriedade aparece quando um problema fala em ângulo de depressão, como se verá adiante.

### Radiano

O **radiano** (rad) é a unidade de ângulo do Sistema Internacional. Um radiano é o ângulo central que, numa circunferência, determina um arco de comprimento igual ao raio. De modo geral, a medida em radianos é o comprimento do arco dividido pelo raio:

    θ = s / r        e, portanto,        s = r·θ

Como a circunferência inteira mede 2πr, a volta completa vale 2πr / r = **2π rad**. Daí sai a equivalência que resolve qualquer conversão:

    180° = π rad

Para passar de graus a radianos, multiplique por π/180. Para voltar, multiplique por 180/π. Um ângulo escrito sem símbolo de grau, como "um ângulo de π/3" ou "um ângulo de 2", está em radianos. Um radiano vale cerca de 57,3°.

> [!resolvido] Converter nos dois sentidos
> **Enunciado:** exprima 135° em radianos e 7π/5 rad em graus.
> **Raciocínio:** use a razão π/180 para sair dos graus: 135·π/180. Simplificando por 45, fica 3π/4. No outro sentido, troque π por 180°: 7·180°/5 = 7·36°.
> **Resposta:** 135° = 3π/4 rad e 7π/5 rad = 252°.

> [!resolvido] Comprimento de um arco
> **Enunciado:** o braço de uma plataforma de resgate, com 20 m, gira 72° em torno da base. Qual é o comprimento do arco percorrido pela ponta, em função de π?
> **Raciocínio:** a fórmula s = r·θ exige o ângulo em radianos: 72·π/180 = 2π/5. Então s = 20 · 2π/5.
> **Resposta:** 8π m, cerca de 25,1 m.

## Triângulo retângulo e as três razões

O **triângulo retângulo** tem um ângulo de 90°. O lado oposto a ele é a **hipotenusa**, sempre o maior lado. Os outros dois são os **catetos**. Como os três ângulos de um triângulo somam 180°, os dois ângulos agudos são complementares.

O nome de cada cateto depende do ângulo observado. O **cateto oposto** a um ângulo agudo α é o que não toca o vértice de α. O **cateto adjacente** é o que forma o ângulo junto com a hipotenusa. A figura abaixo marca os três lados em relação a α.

```svg Lados do triângulo retângulo em relação ao ângulo α
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
  <polygon points="80,210 480,210 480,40" fill="#f3f5f8" stroke="#0e1b2e" stroke-width="2"/>
  <rect x="456" y="186" width="24" height="24" fill="none" stroke="#0e1b2e" stroke-width="1.5"/>
  <path d="M 150 210 A 70 70 0 0 0 144.4 182.6" fill="none" stroke="#d4301f" stroke-width="2.5"/>
  <text x="163" y="197" font-family="Public Sans, Arial, sans-serif" font-size="16" fill="#d4301f">α</text>
  <text x="280" y="235" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#2563eb">cateto adjacente a α</text>
  <text x="490" y="130" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#059669">cateto oposto</text>
  <text x="250" y="105" text-anchor="middle" font-family="Public Sans, Arial, sans-serif" font-size="15" fill="#0e1b2e">hipotenusa</text>
</svg>
```

O **teorema de Pitágoras** liga os três lados: o quadrado da hipotenusa é a soma dos quadrados dos catetos, a² = b² + c². Vale decorar os ternos 3, 4, 5; 5, 12, 13; e 8, 15, 17, além de seus múltiplos.

### Seno, cosseno e tangente

Para um ângulo agudo α, definem-se três razões:

    sen α = cateto oposto / hipotenusa
    cos α = cateto adjacente / hipotenusa
    tg α  = cateto oposto / cateto adjacente

Essas razões **dependem só do ângulo**, e não do tamanho do triângulo. Dois triângulos retângulos com o mesmo ângulo agudo são semelhantes: um é a ampliação do outro. Os lados crescem na mesma proporção e o quociente entre eles não muda. Um triângulo de lados 3, 4, 5 e outro de lados 30, 40, 50 têm o mesmo seno, 0,6, para o ângulo oposto ao menor cateto.

Como a hipotenusa é o maior lado, seno e cosseno de ângulo agudo ficam entre 0 e 1. A tangente pode passar de 1: isso ocorre quando o cateto oposto supera o adjacente, isto é, quando α é maior que 45°.

Dividindo o seno pelo cosseno, a hipotenusa se cancela:

    tg α = sen α / cos α

Do teorema de Pitágoras, dividido por a², sai a **relação fundamental**: sen² α + cos² α = 1. Aqui sen² α significa (sen α)².

> [!resolvido] Achar as três razões a partir de dois lados
> **Enunciado:** num triângulo retângulo, a hipotenusa mede 17 cm e um cateto mede 8 cm. Calcule seno, cosseno e tangente do ângulo α oposto a esse cateto.
> **Raciocínio:** o outro cateto é √(17² − 8²) = √(289 − 64) = √225 = 15 cm. Em relação a α, o oposto é 8 e o adjacente é 15.
> **Resposta:** sen α = 8/17, cos α = 15/17 e tg α = 8/15.

> [!resolvido] Partir de uma razão para achar as outras
> **Enunciado:** α é agudo e cos α = 0,28. Calcule sen α e tg α.
> **Raciocínio:** pela relação fundamental, sen² α = 1 − 0,28² = 1 − 0,0784 = 0,9216. A raiz é 0,96 (positiva, porque α é agudo). A tangente é 0,96 / 0,28 = 24/7.
> **Resposta:** sen α = 0,96 e tg α = 24/7.

### Ângulos complementares

O cateto oposto a um ângulo agudo é o adjacente ao outro. Por isso, o seno de um ângulo é igual ao cosseno do complemento:

    sen α = cos (90° − α)        cos α = sen (90° − α)

Assim, sen 20° = cos 70°. As tangentes de ângulos complementares são inversas: tg α · tg (90° − α) = 1.

## Calcular lados e ângulos

Isolando os catetos nas definições, obtêm-se duas fórmulas de uso constante. Com hipotenusa a e ângulo α:

    cateto oposto    = a · sen α
    cateto adjacente = a · cos α

Se o dado conhecido é um cateto, a tangente liga um cateto ao outro: oposto = adjacente · tg α. A escolha da razão segue um roteiro simples.

```mermaid Como escolher a razão trigonométrica
flowchart TD
  A[Marque o ângulo] --> B[Nomeie o lado conhecido]
  B --> C[Nomeie o lado pedido]
  C --> D{Envolve a hipotenusa?}
  D -->|Oposto| E[Use seno]
  D -->|Adjacente| F[Use cosseno]
  D -->|Não envolve| G[Use tangente]
```

Quando o pedido é o **ângulo**, calcule a razão com os lados e reconheça o valor numa tabela. Se tg α = 1, então α = 45°.

### Ângulo de elevação, de depressão e inclinação

O **ângulo de elevação** é medido da horizontal para cima, até a linha de visão. O **ângulo de depressão** é medido da horizontal para baixo. Pelos ângulos alternos internos, o ângulo de depressão visto do alto é igual ao de elevação visto de baixo.

A **inclinação em porcentagem** de uma rampa é a razão entre a subida e o avanço horizontal, ou seja, a tangente do ângulo. Uma rampa de 8% sobe 8 cm a cada 100 cm na horizontal. Ela não faz um ângulo de 8°.

> [!pegadinha] Rampa e hipotenusa
> "Percorreu 200 m sobre a rampa" dá a **hipotenusa**: a altura é 200·sen α. "Afastou-se 200 m na horizontal" dá o **cateto adjacente**: a altura é 200·tg α. Ler o trecho percorrido como distância horizontal é o erro mais comum.

## Ângulos notáveis

Os valores de 30°, 45° e 60° vêm de duas figuras. Para **45°**, corte um quadrado de lado 1 pela diagonal. O triângulo obtido tem catetos 1 e 1 e hipotenusa √2. Logo, sen 45° = cos 45° = 1/√2 = √2/2 e tg 45° = 1.

Para **30° e 60°**, divida ao meio um triângulo equilátero de lado 2 pela altura. Cada metade tem hipotenusa 2, um cateto 1 (metade da base) e o outro igual a √(2² − 1²) = √3. O ângulo oposto ao cateto 1 mede 30°, e o oposto ao cateto √3 mede 60°.

A tabela abaixo reúne os valores, com os extremos 0° e 90°, que não formam triângulo e são obtidos como casos-limite.

| Ângulo | Seno | Cosseno | Tangente |
| --- | --- | --- | --- |
| 0° (0) | 0 | 1 | 0 |
| 30° (π/6) | 1/2 | √3/2 | √3/3 |
| 45° (π/4) | √2/2 | √2/2 | 1 |
| 60° (π/3) | √3/2 | 1/2 | √3 |
| 90° (π/2) | 1 | 0 | não existe |

A tangente de 90° não existe porque exigiria dividir por cos 90° = 0.

> [!bizu] Contagem 1, 2, 3
> Para os senos de 30°, 45° e 60°, escreva √1/2, √2/2 e √3/2. Os cossenos são os mesmos valores em ordem contrária.

> [!resolvido] Altura com duas observações
> **Enunciado:** em terreno plano, um servidor vê o topo de uma torre sob ângulo de elevação de 30°. Depois de caminhar 40 m em direção à torre, passa a vê-lo sob 60°. Desconsidere a altura do observador e calcule a altura h da torre.
> **Raciocínio:** seja x a distância final até a base. No segundo ponto, tg 60° = h/x, logo h = x·√3. No primeiro, tg 30° = h/(x + 40), logo h = (x + 40)·√3/3. Igualando: 3x = x + 40, e x = 20. Então h = 20√3.
> **Resposta:** h = 20√3 m, cerca de 34,6 m.

Outro caso frequente é a escada apoiada na parede. A escada é a hipotenusa, a altura alcançada é o cateto oposto ao ângulo com o solo e o afastamento do pé é o cateto adjacente. Uma escada de 6 m, a 60° do solo, alcança 6·√3/2 = 3√3 m e tem o pé a 6·1/2 = 3 m da parede.

> [!atencao] Calculadora e unidades
> Quando a questão fornece valores aproximados, como sen 37° = 0,60, use exatamente os dados do enunciado. Antes de operar, confira se as medidas de comprimento estão na mesma unidade.

## Mapa da seção

A tabela resume o que usar em cada situação.

| Quero | Ferramenta |
| --- | --- |
| Trocar graus por radianos | multiplicar por π/180 |
| Comprimento de arco | s = r·θ, com θ em radianos |
| Cateto oposto, com a hipotenusa | a·sen α |
| Cateto adjacente, com a hipotenusa | a·cos α |
| Relacionar os catetos | tg α |
| Passar de seno a cosseno | sen² α + cos² α = 1 |

### Para fixar

- Meia volta mede 180°, que equivalem a π radianos.
- A hipotenusa é o lado oposto ao ângulo reto e é o maior lado.
- Seno é oposto sobre hipotenusa, cosseno é adjacente sobre hipotenusa e tangente é oposto sobre adjacente.
- As razões dependem do ângulo, e não do tamanho do triângulo.
- O seno de um ângulo agudo é igual ao cosseno do seu complemento.
- Vale sen² α + cos² α = 1 e tg α = sen α / cos α.
- Os senos de 30°, 45° e 60° são 1/2, √2/2 e √3/2.
- Inclinação em porcentagem é tangente, não medida em graus.
