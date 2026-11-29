---
id: "matematica/escalas"
titulo: "Escalas"
objetivo: "Usar a escala numérica para converter medidas do desenho em medidas reais, inclusive de área e de volume."
materias: ["matematica"]
base: [{"aula": "matematica/a03", "paginas": "51-52"}]
edital: ["geral:1.5", "geral:2.2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-79"
fontes: ["Iezzi, Gelson et al. Fundamentos de Matemática Elementar. São Paulo: Atual."]
notas: ""
costura: "feita"
origem: [{"trecho": "matematica/a03/s05", "partes": ["Escala numérica e proporcionalidade geométrica", "Escalas de área e de volume"]}]
blocos: [{"titulo": "Escala numérica e proporcionalidade geométrica", "trecho": "matematica/a03/s05"}, {"titulo": "Escalas de área e de volume", "trecho": "matematica/a03/s05"}]
---
Mapas, plantas e maquetes representam objetos grandes em tamanho reduzido. A escala diz quantas vezes o real foi reduzido: em 1 : 50.000, cada centímetro do mapa vale 50.000 centímetros no terreno. As provas exigem converter unidades com cuidado e saber que áreas e volumes não seguem a mesma razão dos comprimentos.

> [!objetivos]
> - Interpretar a escala numérica como razão entre desenho e realidade.
> - Converter distâncias do desenho para o real e o inverso.
> - Aplicar o quadrado da escala a áreas e o cubo a volumes.
## Escala numérica e proporcionalidade geométrica

A escala numérica expressa a razão constante entre a medida linear representada no papel, mapa ou maquete (d) e a medida linear real no terreno (D). A fórmula canônica é E = d / D, registrada como fração unitária 1 : M, em que M é o fator de redução.

A escala numérica é uma razão adimensional. Por isso, a dimensão do desenho e a do terreno devem estar expressas na mesma unidade antes da simplificação. A notação 1 : 50.000 indica que cada 1 centímetro no mapa corresponde a 50.000 centímetros reais no terreno (500 metros ou 0,5 km). Em problemas práticos, compare comprimentos alinhando milímetros, centímetros ou metros de modo homogêneo.

```mermaid Estrutura da escala cartográfica
flowchart LR
    A["Escala E = d / D"] --> B["d: Comprimento no mapa ou maquete"]
    A --> C["D: Comprimento real no terreno"]
    A --> D["Unidades compatíveis: converter d e D para mesma unidade"]
    B & C --> E["Proporção direta: D = d · M"]
```

Analise as aplicações práticas de cálculo de escala:
1. *Maquete para terreno:* Uma maquete de helicóptero na escala 1 : 24 possui fuselagem de 20cm de extensão. O comprimento real do aparelho no solo é D = 20 · 24 = 480 centímetros, o que equivale a 4,8 metros.
2. *Planta cadastral:* Em planta na escala 1 : 2.500, a distância gráfica entre hidrantes na folha técnica é de 20cm. A distância real no terreno resulta em D = 20 · 2.500 = 50.000 cm = 500 metros.
3. *Terreno para o desenho:* Uma avenida reta com extensão de 600m deve ser lançada em carta de escala 1 : 4.000. Convertendo 600m em 60.000 cm, divide-se pelo fator 4.000: d = 60.000 / 4.000 = 15 centímetros no papel. Se o desenho mostrasse 20cm, a distância real equivaleria a 800 metros.

| Escala adotada | Dimensão gráfica (d) | Fator de redução (M) | Medida real apurada (D) | Contexto típico de uso |
| :--- | :--- | :--- | :--- | :--- |
| 1 : 24 | 20cm | 24 | 480 cm (4,8 m) | Maquetes arquitetônicas e periciais |
| 1 : 2.500 | 20cm | 2.500 | 50.000 cm (500 m) | Plantas cadastrais urbanas de hidrantes |
| 1 : 4.000 | 15 cm | 4.000 | 60.000 cm (600m) | Loteamentos e perímetros de contenção |
| 1 : 50.000 | 4 cm | 50.000 | 200.000 cm (2 km) | Cartas topográficas e áreas rurais |

> [!bizu]
> Para converter rapidamente escalas em mapas: cortar dois zeros transforma centímetros em metros (50.000 cm = 500 m), e cortar cinco zeros transforma centímetros diretamente em quilômetros (1.000.000 cm = 10 km).

## Escalas de área e de volume

Em virtude da semelhança geométrica entre figuras, quando duas figuras planas possuem razão linear de escala k = d / D, a razão entre a área do desenho (a) e a área real (A) é igual ao quadrado da escala linear: a / A = k² = (d / D)². Para sólidos semelhantes, a razão entre o volume da maquete (v) e o volume real (V) é igual ao cubo da escala linear: v / V = k³ = (d / D)³.

```mermaid Comportamento dimensional das escalas
flowchart TD
    A["Escala Linear: k = 1 / M"] --> B["Escala de Comprimento: d/D = k"]
    A --> C["Escala de Superfície: a/A = k² = 1 / M²"]
    A --> D["Escala de Volume: v/V = k³ = 1 / M³"]
```

Se uma sala de operações possui 6 cm de largura por 8 cm de comprimento em planta na escala 1 : 100:
1. Área no papel: a = 6 · 8 = 48 cm².
2. Escala de área: k² = (1/100)² = 1 / 10.000.
3. Área real: A = 48 · 10.000 = 480.000 cm² = 48 m².
A área real é 10.000 vezes maior que a área gráfica (100²), e não apenas 100 vezes. Se um reservatório em escala 1 : 50 possui capacidade maquetada de 2 litros, o volume real correspondente será 2 · 50³ = 2 · 125.000 = 250.000 litros.

> [!resolvido] Distância real e área real
> **Enunciado:** num mapa na escala 1 : 25.000, duas bases estão a 8 cm uma da outra, e um terreno aparece como um quadrado de 2 cm de lado. Qual é a distância real entre as bases e a área real do terreno?
>
> 1. Distância: 8 cm × 25.000 = 200.000 cm = 2 km.
> 2. Lado real do terreno: 2 cm × 25.000 = 50.000 cm = 500 m.
> 3. Área real: 500 m × 500 m = 250.000 m², ou 25 hectares.
>
> **Resposta:** 2 km e 250.000 m².

> [!atencao] Escala de área
> Se a escala dos comprimentos é 1 : 25.000, a das áreas é 1 : 625.000.000. Multiplicar a área do desenho só por 25.000 é o erro mais comum.

## Mapa da seção

A tabela resume o uso da escala 1 : k.

| Grandeza | Relação entre real e desenho | Exemplo com 1 : 100 |
| --- | --- | --- |
| Comprimento | real = desenho × k | 3 cm no papel = 300 cm = 3 m |
| Área | real = desenho × k² | 1 cm² no papel = 10.000 cm² = 1 m² |
| Volume | real = desenho × k³ | 1 cm³ na maquete = 1.000.000 cm³ = 1 m³ |

### Para fixar

- Escala é a razão entre a medida do desenho e a medida real, na mesma unidade.
- Em 1 : k, uma unidade no desenho corresponde a k unidades reais.
- Antes de aplicar a escala, coloque desenho e realidade na mesma unidade.
- Quanto maior o k, menor o desenho e menos detalhes ele mostra.
- Áreas são multiplicadas pelo quadrado da escala, e volumes, pelo cubo.