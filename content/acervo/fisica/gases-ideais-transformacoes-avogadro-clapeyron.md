---
id: "fisica/gases-ideais-transformacoes-avogadro-clapeyron"
titulo: "Gases ideais: transformações, Avogadro e Clapeyron"
objetivo: "Usar a lei de Avogadro e a equação de Clapeyron."
materias: ["fisica"]
base: [{"aula": "fisica/a11", "paginas": "34-42"}]
edital: ["geral:7.8"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-42"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a11/s03: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotaram-se R = 0,082 atm·L/mol·K, volume molar de 22,4 L nas CNTP e N_A = 6,0 · 10^23 mol⁻¹. Dados fictícios."
costura: "nenhuma"
origem: [{"trecho": "fisica/a11/s03", "partes": "todas"}]
blocos: [{"titulo": "Pressão, volume e temperatura de um gás", "trecho": "fisica/a11/s03"}, {"titulo": "Transformações particulares", "trecho": "fisica/a11/s03"}, {"titulo": "Equação geral dos gases", "trecho": "fisica/a11/s03"}, {"titulo": "Lei de Avogadro e equação de Clapeyron", "trecho": "fisica/a11/s03"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a11/s03"}]
---
O estado de um gás é descrito por três variáveis: **pressão (p)**, **volume (V)** e **temperatura absoluta (T)**. Nesta seção, o **gás ideal** é o modelo simplificado em que as moléculas têm volume desprezível e só interagem nas colisões (entre si e com as paredes), que são elásticas; fora delas, não há forças entre as moléculas. O modelo descreve bem os gases reais em pressões baixas e temperaturas altas.

> [!objetivos]
> - Descrever as transformações isotérmica, isobárica e isovolumétrica.
> - Aplicar a equação geral dos gases.
> - Usar a lei de Avogadro e a equação de Clapeyron.

## Pressão, volume e temperatura de um gás

A **pressão** de um gás vem dos choques das moléculas com as paredes do recipiente; o **volume** do gás é o do recipiente que o contém; e a **temperatura** deve ser sempre a **absoluta**, em kelvin (T = C + 273). Usar graus Celsius nas fórmulas dos gases é erro frequente e invalida o resultado. A pressão de um gás confinado pode ser medida por um manômetro de coluna de mercúrio, e por isso aparecem as unidades mmHg e cmHg: 1 atm equivale a 760 mmHg (76 cmHg), unidade também chamada de torr. Uma mesma substância gasosa pode ocupar volumes bem diferentes conforme a pressão e a temperatura, razão pela qual não existe volume de gás sem as condições em que foi obtido.

## Transformações particulares

Quando uma das três variáveis permanece constante, as outras duas se relacionam de modo simples:

| Transformação | Constante | Lei | Relação |
| --- | --- | --- | --- |
| Isotérmica | Temperatura | Boyle-Mariotte | p·V = constante |
| Isobárica | Pressão | Charles e Gay-Lussac | V/T = constante |
| Isovolumétrica (isocórica) | Volume | Charles | p/T = constante |

Os nomes das leis variam entre os livros: muitos textos usam "lei de Charles" para a isobárica e "lei de Gay-Lussac" para a isocórica, ao contrário da tabela. Guie-se pela grandeza constante e pela relação (V/T ou p/T constante), não pelo nome.

Na transformação **isotérmica**, pressão e volume são **inversamente** proporcionais: ao comprimir o gás à metade do volume, sua pressão dobra. Nas transformações **isobárica** e **isovolumétrica**, a grandeza e a temperatura absoluta são **diretamente** proporcionais.

> [!resolvido] Compressão isotérmica
> **Enunciado.** Um gás ocupa 2 L sob pressão de 1 atm. Ele é comprimido a temperatura constante até ocupar 0,5 L. Qual a pressão final?
>
> **Raciocínio.** Em transformação isotérmica, p₁V₁ = p₂V₂.
>
> **Conta.** 1 · 2 = p₂ · 0,5, logo p₂ = 4 atm.
>
> **Resposta.** A pressão final é de 4 atm.

```grafico Isoterma de um gás ideal: pressão × volume
{"tipo": "funcao", "titulo": "p·V = 4 atm·L", "eixoX": "volume (L)", "eixoY": "pressão (atm)", "dominio": [1, 8],
 "funcoes": [{"expr": "4/x", "rotulo": "p = 4/V"}], "pontos": [{"x": 2, "y": 2, "rotulo": "2 L, 2 atm"}]}
```

## Equação geral dos gases

Quando as três variáveis mudam juntas, para uma massa fixa de gás, vale:

    p₁·V₁ / T₁ = p₂·V₂ / T₂

As três leis anteriores são casos particulares dessa equação (cancela-se a grandeza constante).

> [!resolvido] Estado final de um gás
> **Enunciado.** Um gás a 1 atm, 10 L e 300 K sofre transformação até 2 atm e 6 L. Qual a temperatura final?
>
> **Raciocínio.** Aplica-se a equação geral, com as temperaturas em kelvin.
>
> **Conta.** (1 · 10)/300 = (2 · 6)/T₂, logo T₂ = 12 · 300/10 = 360 K, ou 87 °C.
>
> **Resposta.** A temperatura final é de 360 K.

## Lei de Avogadro e equação de Clapeyron

A **lei de Avogadro** diz que volumes iguais de gases quaisquer, na mesma pressão e temperatura, contêm o **mesmo número de moléculas**. Um **mol** é a quantidade de matéria que contém cerca de 6,0 · 10²³ partículas (número de Avogadro). Nas condições normais de temperatura e pressão (CNTP: 0 °C e 1 atm), **1 mol de qualquer gás ocupa 22,4 L**.

A **equação de Clapeyron** reúne tudo numa só fórmula:

    p · V = n · R · T

em que n é o número de mols e R é a constante universal dos gases: 0,082 atm·L/mol·K (ou 8,31 J/mol·K). Conferência: para 1 mol, 273 K e 1 atm, V = 0,082 · 273 = 22,4 L, que é o volume molar. Para n = 2 mol a 300 K em 10 L, a pressão é p = 2 · 0,082 · 300 / 10 = 4,92 atm.

> [!pegadinha]
> Usar a temperatura em graus Celsius, ou a pressão em unidades que não casam com o R escolhido. Com R = 0,082, a pressão deve estar em **atm** e o volume em **litros**. Com R = 8,31, em **pascal** e **metros cúbicos**. Se zerar a temperatura em Celsius, a fórmula entregaria volume nulo, o que é um absurdo físico.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Compressão ou expansão:** o que acontece com a pressão quando o volume muda a temperatura constante.
- **Equação geral:** estado final de um gás com as três variáveis mudando.
- **Clapeyron:** pressão, volume ou número de mols, com R dado.
- **Conceito:** qual transformação mantém constante a pressão, o volume ou a temperatura.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Isotérmica | p·V constante | Inversamente proporcionais |
| Isobárica | V/T constante | T em kelvin |
| Isovolumétrica | p/T constante | T em kelvin |
| Geral | p₁V₁/T₁ = p₂V₂/T₂ | Massa fixa de gás |
| Clapeyron | p·V = n·R·T | Unidades compatíveis com R |

### Para fixar

- Nas fórmulas dos gases, a temperatura é sempre absoluta (kelvin).
- Na transformação isotérmica, p·V é constante.
- Na isobárica, V/T é constante, e na isovolumétrica, p/T é constante.
- A equação geral é p₁V₁/T₁ = p₂V₂/T₂ para uma massa fixa de gás.
- Volumes iguais de gases, nas mesmas condições, têm o mesmo número de moléculas (Avogadro).
- Nas CNTP, 1 mol de gás ocupa 22,4 L.
- A equação de Clapeyron é p·V = n·R·T, com R = 0,082 atm·L/mol·K.
