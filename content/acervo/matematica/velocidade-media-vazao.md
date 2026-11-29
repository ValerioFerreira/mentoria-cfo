---
id: "matematica/velocidade-media-vazao"
titulo: "Velocidade média e vazão"
objetivo: "Calcular velocidade média e vazão, converter km/h em m/s e resolver problemas de encontro e de reservatórios."
materias: ["matematica"]
base: [{"aula": "matematica/a03", "paginas": "53-65"}]
edital: ["geral:1.5", "geral:1.8"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-79"
fontes: ["Inmetro. Sistema Internacional de Unidades (SI). Tradução da 9ª edição do BIPM (gov.br/inmetro).", "Iezzi, Gelson et al. Fundamentos de Matemática Elementar. São Paulo: Atual."]
notas: ""
costura: "feita"
origem: [{"trecho": "matematica/a03/s05", "partes": ["Velocidade média e conversão entre unidades cinemáticas", "Modelagem de perseguições e travessia de túneis", "Vazão volumétrica e trabalho conjunto", "Reservatórios com enchimento e esvaziamento concorrente", "Resoluções guiadas de problemas contextualizados"]}]
blocos: [{"titulo": "Velocidade média e conversão entre unidades cinemáticas", "trecho": "matematica/a03/s05"}, {"titulo": "Modelagem de perseguições e travessia de túneis", "trecho": "matematica/a03/s05"}, {"titulo": "Vazão volumétrica e trabalho conjunto", "trecho": "matematica/a03/s05"}, {"titulo": "Reservatórios com enchimento e esvaziamento concorrente", "trecho": "matematica/a03/s05"}, {"titulo": "Resoluções guiadas de problemas contextualizados", "trecho": "matematica/a03/s05"}]
---
Velocidade média e vazão são razões entre duas grandezas: distância por tempo e volume por tempo. As duas aparecem em problemas de deslocamento de viaturas, de encontro entre veículos e de enchimento de tanques. A atenção principal está nas unidades e no fato de que, em trabalho conjunto, somam-se as vazões, e não os tempos.

> [!objetivos]
> - Calcular velocidade média e converter entre km/h e m/s.
> - Resolver problemas de perseguição, encontro e travessia.
> - Calcular vazão e o tempo de enchimento ou esvaziamento.
> - Combinar torneiras e ralos que funcionam ao mesmo tempo.
## Velocidade média e conversão entre unidades cinemáticas

A velocidade média (v_m) expressa a razão entre a distância percorrida (Δs) e o tempo transcorrido (Δt): v_m = Δs / Δt.

No deslocamento tático de viaturas e nos laudos periciais de trânsito, as grandezas são expressas habitualmente em km/h ou no padrão fundamental de m/s. Sabendo que 1 km = 1.000 m e 1 h = 3.600 s:
1 km/h = 1.000 m / 3.600 s = 1 m / 3,6 s.
Regras práticas de conversão:
- De km/h para m/s: divide-se o valor numérico por 3,6.
- De m/s para km/h: multiplica-se o valor numérico por 3,6.

```mermaid Conversão de unidades de velocidade
flowchart LR
    kmh["km/h"] -- "÷ 3,6" --> ms["m/s"]
    ms -- "× 3,6" --> kmh
```

Exemplos práticos de cinemática:
- 72 km/h divididos por 3,6 resultam em 20 m/s.
- Uma viatura que percorre 144 km em 2 horas mantém velocidade média de 72 km/h (20 m/s).
- Um percurso de 50 km completado em 30 minutos (0,5 h) atinge 100 km/h.
- Um deslocamento de 200 metros completado em 25 segundos resulta em 8 m/s (28,8 km/h).

| Velocidade em km/h | Operação | Velocidade em m/s | Tempo para 100 metros |
| :--- | :--- | :--- | :--- |
| 36 km/h | ÷ 3,6 | 10 m/s | 10 segundos |
| 72 km/h | ÷ 3,6 | 20 m/s | 5 segundos |
| 108 km/h | ÷ 3,6 | 30 m/s | 3,33 segundos |

Em circuitos fechados, calcula-se a extensão linear da volta. Se uma viatura a 100 km/h por 2 horas cumpre 45 voltas em pista, a distância total é 200 km, e cada volta mede 200 / 45 = 40/9 km. A 180 km/h durante 2 horas percorrem-se 360 km, cumprindo 360 / (40/9) = 81 voltas completas.

## Modelagem de perseguições e travessia de túneis

Em problemas de perseguição no mesmo sentido com velocidades constantes, o tempo até o encontro é idêntico para os dois móveis. Considere o exemplo clássico da perseguição na savana: um tigre a 30 m/s persegue um javali a 10 m/s que partiu com vantagem inicial de 1000 metros. A presa javali percorre distância x e o predador tigre percorre 1000 + x no mesmo tempo t:
x / 10 = (1000 + x) / 30.
Multiplicando em cruz: 30x = 10 · (1000 + x), o que resulta em 30x = 10.000 + 10x, logo 20x = 10.000 e x = 500 metros. O javali percorre 500 metros e o tigre percorre 1.500 metros até o alcance, que ocorre após 50 segundos de corrida ininterrupta.

Na travessia completa de túneis ou pontes por veículos de comprimento L que cruzam obstáculo de comprimento C, a dianteira percorre a distância total C + L.

> [!atencao]
> A travessia completa só se consuma quando a traseira do veículo ultrapassa totalmente a saída do obstáculo. A distância percorrida pela dianteira é igual ao comprimento do túnel somado ao comprimento do próprio móvel (C + L).

Se um trem de comprimento L com velocidade v constante atravessa um túnel de 85 m em 5 s e outro de 160 m em 8 s:
v = (L + 85) / 5 e v = (L + 160) / 8.
Igualando as expressões de velocidade: 8 · (L + 85) = 5 · (L + 160), gerando 8L + 680 = 5L + 800, logo 3L = 120 e L = 40 metros. A velocidade da composição resulta em v = (40 + 85) / 5 = 25 m/s.

## Vazão volumétrica e trabalho conjunto

A vazão volumétrica (Q) mede o volume de fluido (V) transferido por unidade de tempo (t): Q = V / t. Quando duas fontes abastecem o mesmo reservatório simultaneamente para encher sua capacidade, somam-se as suas vazões individuais.

```mermaid Trabalho conjunto de vazões
flowchart LR
    A["Fonte 1: Q₁ = V / t₁"] --> C["Vazão conjunta: Q_total = Q₁ + Q₂"]
    B["Fonte 2: Q₂ = V / t₂"] --> C
    C --> D["Tempo conjunto: t_total = V / Q_total"]
```

Se a torneira A enche um tanque em 4 horas (vazão V/4) e a torneira B enche em 6 horas (vazão V/6), operando juntas a vazão combinada será:
Q_total = V/4 + V/6 = 5V / 12 por hora.
O tempo para atingir a capacidade integral V será:
t = V / (5V / 12) = 12 / 5 horas = 2,4 horas (2h24min).

| Fontes em operação | Tempos individuais | Equação de vazões | Tempo conjunto apurado |
| :--- | :--- | :--- | :--- |
| Duas torneiras (A e B) | 4 h e 6 h | 1/4 + 1/6 = 5/12 | 12/5 h = 2h24min |
| Duas bombas (P e S) | 2 h e 3 h | 1/2 + 1/3 = 5/6 | 6/5 h = 1h12min |
| Três adutoras | 6 h, 10 h e 15 h | 1/6 + 1/10 + 1/15 = 1/3 | 3 horas |
| Torneira e dreno de fundo | Enche em 3 h e drena em 5 h | 1/3 - 1/5 = 2/15 | 15/2 h = 7h30min |

Para três torneiras em que duas levam 9 h e 12 h para encher e o conjunto completo leva 4 h:
1/9 + 1/12 + 1/t = 1/4.
1/t = 1/4 - 1/9 - 1/12 = 2/36 = 1/18, logo t = 18 horas para a terceira torneira operando isolada.

## Reservatórios com enchimento e esvaziamento concorrente

A dinâmica de reservatórios conectados exige o equacionamento da variação temporal do volume estocado. Quando um recipiente sofre alimentação e esgotamento concorrentes, a taxa horária de acúmulo de líquido equivale à diferença algébrica entre a taxa de alimentação (vazao1) e a taxa de descarga (vazao2). O volume acumulado em função do tempo t resulta da expressão V(t) = V₀ + (vazao1 - vazao2) · t, onde V₀ expressa o volume inicial já existente no reservatório.

Em problemas de dois reservatórios que mudam de nível simultaneamente, avalia-se o instante em que os volumes se tornam iguais. Considere dois tanques idênticos de 900 litros. O primeiro recipiente encontra-se inicialmente com carga total de 900 litros e passa a ter o volume retirado1 pela válvula de descarga à taxa vazao1 = 10 L/h. O segundo recipiente está totalmente vazio e recebe água por vazao2 = 15 L/h, correspondendo ao volume inserido ao longo do tempo.

Equacionando os volumes de cada recipiente após t horas:
- Volume no primeiro recipiente: V₁(t) = 900 - 10t (com 10t correspondendo ao total retirado1).
- Volume no segundo recipiente: V₂(t) = 15t (com 15t representando o total inserido).
Para determinar o momento em que os volumes dos dois compartimentos se igualam, monta-se a igualdade V₁(t) = V₂(t):
900 - 10t = 15t
25t = 900
t = 900 / 25 = 36 horas.

Após 36 horas contínuas de operação, cada recipiente conterá exatamente 15 · 36 = 540 litros de água. O volume retirado1 do primeiro foi de 360 litros (10 · 36), enquanto o volume inserido no segundo totalizou 540 litros. Se um terceiro recipiente recebesse uma taxa inserido2 de 20 L/h partindo de 180 litros iniciais, sua curva seria V₃(t) = 180 + 20t, permitindo cruzar níveis em instantes determinados com facilidade.

> [!pegadinha]
> Verifique sempre se a vazão de entrada supera a de saída antes de calcular tempos para encher um recipiente. Caso a saída seja maior em um tanque vazio, o reservatório permanecerá sem acúmulo de líquido.

## Resoluções guiadas de problemas contextualizados

Acompanhe a aplicação das técnicas em problema contextualizado do serviço de servidores.

> [!resolvido]
> **Questão contextualizada:** Durante a contenção de incêndio florestal, um caminhão auto bomba tanque com reservatório de 15.000 litros atua alimentando duas linhas de mangueira simultâneas: a primeira descarrega 250 litros por minuto e a segunda descarrega 150 litros por minuto. Simultaneamente, uma carreta tanque de apoio reabastece a viatura de combate à taxa contínua de 100 litros por minuto. Estando o tanque da viatura inicialmente cheio, em quantos minutos o reservatório se esgotará por completo?
>
> **Resolução passo a passo:**
> 1. *Vazão total de saída (consumo de água):*
>    Q_saida = 250 L/min + 150 L/min = 400 litros por minuto.
> 2. *Vazão de entrada (reabastecimento contínuo):*
>    Q_entrada = 100 litros por minuto.
> 3. *Vazão líquida de esvaziamento:*
>    Q_liquida = Q_saida - Q_entrada = 400 - 100 = 300 litros por minuto.
> 4. *Tempo até o esgotamento total:*
>    Tempo = Volume inicial / Q_liquida = 15.000 / 300 = 50 minutos.
>
> Resposta: O reservatório da viatura de combate levará exatamente 50 minutos para se esgotar por completo.

> [!exemplo]
> Quando bombas secundárias entram em operação após o início da ocorrência, parcele o cálculo em etapas cronológicas distintas, deduzindo o saldo da primeira etapa antes de somar as novas vazões.

## Mapa da seção

A tabela reúne as fórmulas.

| Situação | Fórmula | Observação |
| --- | --- | --- |
| Velocidade média | v = distância ÷ tempo | km/h ÷ 3,6 = m/s |
| Encontro em sentidos opostos | somam-se as velocidades | tempo = distância ÷ soma |
| Perseguição no mesmo sentido | subtraem-se as velocidades | tempo = vantagem ÷ diferença |
| Travessia de túnel ou ponte | distância = túnel + comprimento do veículo | o veículo precisa sair inteiro |
| Vazão | Q = volume ÷ tempo | L/s, m³/h |
| Fontes juntas | somam-se as vazões | ralos entram com sinal negativo |

### Para fixar

- Velocidade média é a distância total dividida pelo tempo total.
- Para passar de km/h para m/s, divide-se por 3,6; para o inverso, multiplica-se por 3,6.
- A velocidade média não é a média das velocidades quando os tempos são diferentes.
- Veículos em sentidos opostos se aproximam com a soma das velocidades.
- Para atravessar um túnel, o trem percorre o túnel mais o próprio comprimento.
- Em trabalho conjunto, somam-se as vazões, e não os tempos.