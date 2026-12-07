---
id: "fisica/trabalho-forca-teorema-energia-cinetica"
titulo: "Trabalho de uma força e teorema da energia cinética"
objetivo: "Aplicar o teorema da energia cinética."
materias: ["fisica"]
base: [{"aula": "fisica/a06", "paginas": "4-19"}]
edital: ["geral:3.1", "geral:3.4"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-38"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a06/s01: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s² e cos 60° = 0,5. Dados fictícios. A energia potencial e a conservação de energia ficam para o capítulo seguinte; aqui a energia aparece só como energia cinética."
costura: "nenhuma"
origem: [{"trecho": "fisica/a06/s01", "partes": "todas"}]
blocos: [{"titulo": "Energia e trabalho", "trecho": "fisica/a06/s01"}, {"titulo": "Trabalho de uma força constante", "trecho": "fisica/a06/s01"}, {"titulo": "Trabalho de forças especiais", "trecho": "fisica/a06/s01"}, {"titulo": "Teorema da energia cinética", "trecho": "fisica/a06/s01"}, {"titulo": "Trabalho em desníveis, freadas e áreas negativas", "trecho": "fisica/a06/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a06/s01"}]
---
Na linguagem comum, "trabalho" é qualquer esforço. Em Física, **trabalho** tem definição precisa: é a medida da energia que uma força transfere a um corpo quando o desloca. Esta seção mostra como calcular o trabalho de uma força constante, de uma força variável pela área de um gráfico e de forças especiais: o peso, a força elástica e o atrito. Termina com o **teorema da energia cinética**, que liga o trabalho total à variação da velocidade e resolve de modo rápido muitos problemas que seriam trabalhosos com as leis de Newton.

> [!objetivos]
> - Calcular o trabalho de uma força constante e interpretá-lo pelo sinal.
> - Obter o trabalho pela área de um gráfico de força por deslocamento.
> - Calcular o trabalho do peso, da força elástica e do atrito.
> - Aplicar o teorema da energia cinética.

## Energia e trabalho

**Energia** é a capacidade de realizar trabalho, e **trabalho** é a forma de transferir energia de um corpo a outro por meio de uma força. Ambos são medidos em **joule (J)**, que equivale a 1 N · m, isto é, 1 kg · m²/s². O trabalho é uma grandeza **escalar**, embora seja calculado a partir de vetores.

## Trabalho de uma força constante

Para uma força constante F que atua sobre um corpo ao longo de um deslocamento d, em linha reta, o trabalho é:

    W = F · d · cos θ

em que θ é o ângulo entre a força e o deslocamento. O que conta é a componente da força **na direção do movimento**, F · cos θ. O sinal depende do ângulo:

| Ângulo θ | cos θ | Trabalho | Significado |
| --- | --- | --- | --- |
| Menor que 90° | Positivo | Positivo (motor) | A força favorece o movimento e fornece energia |
| Igual a 90° | Zero | Nulo | A força é perpendicular ao deslocamento |
| Maior que 90° | Negativo | Negativo (resistente) | A força se opõe ao movimento e retira energia |

Se a força tem a mesma direção e sentido do deslocamento (θ = 0°), W = F · d. Se é oposta ao deslocamento (θ = 180°), W = −F · d. A força normal, que é perpendicular ao deslocamento em um plano, não realiza trabalho. A força centrípeta, perpendicular à velocidade, também não realiza trabalho em um movimento circular uniforme.

> [!resolvido] Trabalho de uma força inclinada
> **Enunciado.** Uma força de 50 N, que forma 60° com a horizontal, puxa um bloco por 4 m em uma superfície horizontal. Use cos 60° = 0,5. Calcule o trabalho da força.
>
> **Raciocínio.** Aplica-se W = F · d · cos θ com os dados.
>
> **Conta.** W = 50 · 4 · 0,5 = 100 J.
>
> **Resposta.** O trabalho é de 100 J (positivo, pois o ângulo é menor que 90°).

### Trabalho pela área do gráfico

Quando a força varia, mas atua sempre na direção do deslocamento, o trabalho é igual à **área sob a curva** no gráfico da força em função da posição. Para uma força constante de 20 N ao longo de 5 m, o gráfico é um retângulo de área 20 · 5 = 100 J. Se a força cresce de zero a 40 N de modo linear ao longo de 5 m, o gráfico é um triângulo e o trabalho é 40 · 5/2 = 100 J.

```grafico Força de 20 N ao longo de 5 m: área igual ao trabalho
{"tipo": "funcao", "titulo": "F = 20 N constante", "eixoX": "posição (m)", "eixoY": "F (N)", "dominio": [0, 5],
 "funcoes": [{"expr": "20", "rotulo": "F(x)"}], "pontos": [{"x": 5, "y": 20, "rotulo": "área = 100 J"}]}
```

## Trabalho de forças especiais

### Força peso

O trabalho da força peso depende só da **diferença de altura** entre o início e o fim, e **não do caminho**:

    W_peso = ± m · g · h

O sinal é positivo quando o corpo desce (o peso favorece o movimento) e negativo quando sobe. Um corpo de 2 kg que desce 3 m realiza W = 2 · 10 · 3 = +60 J, e o mesmo corpo, ao subir 3 m, tem W = −60 J. Em um percurso fechado, em que o corpo volta à altura inicial, o trabalho do peso é nulo. Essa independência do caminho é o que faz do peso uma força **conservativa**.

### Força elástica

Para uma mola de constante k deformada de x a partir do comprimento natural, o trabalho da força elástica, ao levar a mola de x até a posição natural, é igual à área do triângulo sob o gráfico F × x:

    W_el = k · x² / 2

Uma mola com k = 400 N/m comprimida 0,1 m armazena e pode devolver W = 400 · 0,01/2 = 2 J. Se a mola é deformada (afastada do natural), o trabalho da força elástica é negativo.

### Força de atrito

O atrito cinético é constante, igual a f = μ · N, e **sempre se opõe ao deslizamento** entre as superfícies. No caso típico, um corpo que desliza sobre um piso parado, isso significa oposição ao deslocamento. Logo, em um percurso de comprimento d:

    W_atrito = − μ · N · d

O trabalho é negativo, e depende do caminho: quanto mais longo o trajeto, maior o trabalho dissipado. Por isso o atrito é uma força **dissipativa**. Um bloco de 5 kg que desliza 10 m em superfície horizontal com μ = 0,2 e g = 10 m/s² tem N = 50 N, f = 10 N e W = −10 · 10 = −100 J.

Quando a superfície de apoio também se move, o atrito pode realizar trabalho **positivo** sobre o corpo: numa caixa sobre a carroceria de um caminhão que acelera, é o atrito (estático) que arrasta a caixa para a frente, no mesmo sentido do deslocamento dela em relação ao solo.

| Força | Trabalho | Depende do caminho? |
| --- | --- | --- |
| Peso | ± m·g·h | Não (conservativa) |
| Elástica | k·x²/2 | Não (conservativa) |
| Atrito cinético | −μ·N·d | Sim (dissipativa) |
| Normal e centrípeta | Zero em geral | Perpendiculares ao deslocamento |

> [!pegadinha]
> Dizer que o trabalho do peso depende da trajetória, ou que um corpo que sobe e desce de volta ao ponto inicial realizou trabalho resultante diferente de zero pelo peso. O trabalho do peso só depende da altura inicial e final. Outra troca frequente é dar sinal positivo ao trabalho do atrito num corpo que desliza sobre piso parado: ali ele é sempre negativo. O atrito só realiza trabalho positivo quando o apoio se move e arrasta o corpo (caixa na carroceria que acelera).

## Teorema da energia cinética

A **energia cinética** é a energia associada ao movimento, e vale:

    E_c = m · v² / 2

O **teorema da energia cinética** afirma que o **trabalho da força resultante** (ou a soma dos trabalhos de todas as forças) é igual à **variação da energia cinética**:

    W_total = E_c,final − E_c,inicial = m·v²/2 − m·v₀²/2

Se o trabalho total é positivo, o corpo ganha velocidade; se é negativo, perde.

> [!resolvido] Frenagem pelo teorema da energia cinética
> **Enunciado.** Um carro de 1.000 kg a 20 m/s freia até parar por uma força de frenagem constante ao longo de 50 m. Calcule o trabalho da força e o valor da força.
>
> **Raciocínio.** O trabalho total é a variação da energia cinética. A energia final é zero.
>
> **Conta.** E_c inicial = 1.000 · 400/2 = 200.000 J, e E_c final = 0. O trabalho é W = 0 − 200.000 = −200.000 J. Como W = −F · d, F = 200.000/50 = 4.000 N.
>
> **Resposta.** O trabalho da frenagem é −200.000 J e a força vale 4.000 N.

> [!bizu]
> Prefira o teorema da energia cinética quando o problema pede **velocidade em função da posição** ou **trabalho de forças**, sem pedir o tempo: ele dispensa calcular a aceleração. Lembre-se de que a energia cinética depende do **quadrado** da velocidade: dobrar a velocidade multiplica a energia por 4, e por isso a distância de frenagem também é quadruplicada.

## Trabalho em desníveis, freadas e áreas negativas

Em situações com rampa, o importante é usar o **desnível** vertical, e não o comprimento do trajeto, para o trabalho do peso. Um bloco de 5 kg que desce 10 m ao longo de uma rampa de 37° percorre um desnível de 10 · 0,6 = 6 m (sen 37° = 0,6). O trabalho do peso é então 5 · 10 · 6 = +300 J. A normal, perpendicular à rampa, não contribui: seu trabalho é nulo.

Na freada de um carro, a força de atrito com o solo tem sentido oposto ao deslocamento (θ = 180°, cos 180° = −1), de modo que W = −F · d. Anteriormente vimos que o sinal negativo significa que a força retira energia, aqui a energia cinética do carro.

No gráfico da força por posição, as áreas **acima** do eixo contam como trabalho positivo, e as áreas **abaixo** do eixo, onde a força é contrária ao deslocamento, contam como trabalho negativo. Se a força vale 10 N de 0 a 4 m e −5 N de 4 m a 8 m, o trabalho é 10 · 4 − 5 · 4 = 20 J. Resumindo, o trabalho total é a soma algébrica das áreas.

Para que a velocidade de um corpo diminua até ele parar, o trabalho total sobre ele precisa ser negativo. Quando o trabalho total é positivo, a energia cinética aumenta, e quando é nulo a velocidade se mantém. A situação pode aparecer em provas sob a forma de "o carro para após percorrer...", em que o trabalho da freada iguala a energia cinética inicial.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Sinal do trabalho:** identificar se uma força realiza trabalho positivo, negativo ou nulo.
- **Cálculo com ângulo:** W = F·d·cos θ com ângulos de 0°, 60° ou 90°.
- **Gráfico:** obter o trabalho pela área sob a curva F × d.
- **Peso e mola:** trabalho do peso em subida e descida; trabalho da mola em função de k e x.
- **Teorema da energia cinética:** velocidade final ou força média de frenagem.

## Mapa da seção

| Tema | Fórmula | Cuidado |
| --- | --- | --- |
| Trabalho | W = F·d·cos θ | Escalar; unidade J |
| Gráfico | Área sob F × d | Força na direção do movimento |
| Peso | ± m·g·h | Positivo na descida |
| Elástica | k·x²/2 | Não depende do caminho |
| Atrito | −μ·N·d | Negativo no deslizamento sobre piso parado |
| Energia cinética | m·v²/2 | Depende de v² |
| Teorema | W_total = ΔE_c | Soma de todos os trabalhos |

### Para fixar

- Trabalho é a energia transferida por uma força; sua unidade é o joule (1 J = 1 N·m).
- W = F·d·cos θ; é positivo se θ for menor que 90°, nulo em 90° e negativo se maior.
- Em um gráfico de força por posição, o trabalho é a área sob a curva.
- O trabalho do peso é ± m·g·h e não depende do caminho.
- O trabalho da força elástica é k·x²/2.
- O trabalho do atrito cinético num corpo que desliza sobre piso parado é −μ·N·d e depende do caminho; com o apoio em movimento, o atrito pode realizar trabalho positivo.
- A energia cinética é m·v²/2.
- O teorema da energia cinética diz que o trabalho total é igual à variação da energia cinética.
