---
id: "matematica/medidas-de-tempo"
titulo: "Medidas de tempo"
objetivo: "Converter e operar medidas de tempo no sistema sexagesimal e passar horas decimais para horas e minutos."
materias: ["matematica"]
base: [{"aula": "matematica/a02", "paginas": "22-25"}]
edital: ["geral:2.2", "pcpe:2"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATC-79"
fontes: ["Inmetro. Sistema Internacional de Unidades (SI). Tradução da 9ª edição do BIPM (gov.br/inmetro).", "Iezzi, Gelson et al. Fundamentos de Matemática Elementar. São Paulo: Atual."]
notas: ""
costura: "feita"
origem: [{"trecho": "matematica/a02/s02", "partes": ["Unidades de tempo e aritmética sexagesimal", "Horas decimais e conversões fracionárias", "Resolução guiada de problema contextualizado"]}]
blocos: [{"titulo": "Unidades de tempo e aritmética sexagesimal", "trecho": "matematica/a02/s02"}, {"titulo": "Horas decimais e conversões fracionárias", "trecho": "matematica/a02/s02"}, {"titulo": "Resolução guiada de problema contextualizado", "trecho": "matematica/a02/s02"}]
---
As medidas de tempo não seguem a base 10: uma hora tem 60 minutos, e um minuto, 60 segundos. Por isso, somar, subtrair e converter tempos exige cuidado com o transporte de 60 em 60. As provas exploram a soma de durações, a diferença entre horários e a conversão de horas decimais, como 2,25 h.

> [!objetivos]
> - Converter horas, minutos e segundos entre si.
> - Somar e subtrair durações com transporte e empréstimo de 60.
> - Converter horas decimais em horas e minutos e o inverso.
## Unidades de tempo e aritmética sexagesimal

O tempo fundamenta-se no sistema sexagesimal (base 60) para suas divisões elementares: 1 minuto possui 60 segundos (1 min = 60 s) e 1 hora tem 60 minutos (1 h = 3.600 s). O dia civil possui 24 horas, a semana reúne 7 dias, o ano comum possui 365 dias e o ano bissexto compreende 366 dias.

Ao subtrair horários nos quais os minutos do subtraendo superam os do minuendo, empresta-se 1 hora da coluna horária, somando 60 minutos à coluna vizinha. Para calcular o intervalo de 6h40 a 8h25, reescreve-se 8h25 como 7h85 (pois 25 + 60 = 85). Subtraindo: 7h - 6h = 1h e 85min - 40min = 45min, obtendo-se 1h45min de duração.

Na divisão de uma duração global por um número de eventos, converte-se o tempo para a menor unidade. Se uma viatura cumpre 9 voltas em 33 minutos, converte-se 33 min em 1.980 segundos (33 · 60). Dividindo por 9, resultam 220 segundos por volta. Para converter 220 s em minutos e segundos, divide-se por 60: quociente 3 (minutos) e resto 40 (segundos), totalizando 3min40s por volta.

Para minutos acumulados acima de 60, divide-se por 60: 310 minutos equivalem a 5 horas e 10 minutos (quociente 5, resto 10). Em segundos, 520 segundos equivalem a 8 minutos e 40 segundos (quociente 8, resto 40).

## Horas decimais e conversões fracionárias

A parte decimal de uma medida horária não expressa minutos diretamente. Para convertê-la, multiplica-se a fração decimal por 60. Se restar nova fração, multiplica-se novamente por 60 para apurar os segundos.

Considere uma ocorrência cuja duração foi de 3,28 horas:
1. Parte inteira: 3 horas.
2. Parte decimal: 0,28 · 60 = 16,8 minutos (16 minutos inteiros).
3. Fração decimal residual: 0,8 · 60 = 48 segundos.
4. Duração apurada: 3 horas, 16 minutos e 48 segundos (3h16min48s).

> [!pegadinha]
> Valores decimais como 2,5 horas indicam 2 horas e meia (2h30min), e não 2 horas e 5 minutos nem 2 horas e 50 minutos. Da mesma forma, 4,15 horas equivalem a 4 horas mais 0,15 · 60 = 9 minutos (4h09min). As bancas exploram essa confusão frequente nas alternativas de resposta.

## Resolução guiada de problema contextualizado

A fixação integrada dos temas ocorre com a resolução de cenários práticos.

> [!resolvido]
> **Questão contextualizada:** Um caminhão auto bomba tanque da Defesa Civil possui reservatório com 4 metros de comprimento, 2,5 metros de largura e 1,2 metro de profundidade. Durante um combate a incêndio, a viatura opera com vazão de 150 litros por minuto durante 48 minutos ininterruptos. Qual é o volume de água restante no tanque, expresso em decímetros cúbicos?
>
> **Resolução passo a passo:**
> 1. *Volume total do tanque:*
>    Volume = 4 m · 2,5 m · 1,2 m = 12 m³.
> 2. *Capacidade em litros:*
>    Como 1 m³ = 1.000 L, o tanque armazena 12 · 1.000 = 12.000 litros de água.
> 3. *Consumo na operação:*
>    Volume consumido = 150 L/min · 48 min = 7.200 litros.
> 4. *Volume restante no reservatório:*
>    Água restante = 12.000 L - 7.200 L = 4.800 litros.
> 5. *Conversão para decímetros cúbicos (dm³):*
>    Como 1 L = 1 dm³, 4.800 litros equivalem a 4.800 dm³.
>
> Resposta: Restam exatamente 4.800 dm³ de água no interior do tanque.

## Mapa da seção

A tabela reúne as relações e conversões mais usadas.

| Relação | Valor |
| --- | --- |
| 1 hora | 60 minutos = 3.600 segundos |
| 1 minuto | 60 segundos |
| 1 dia | 24 horas = 1.440 minutos |
| 0,25 h | 15 minutos |
| 0,5 h | 30 minutos |
| 0,75 h | 45 minutos |
| 1,2 h | 1 hora e 12 minutos |

### Para fixar

- O tempo usa a base 60 para minutos e segundos.
- Para passar a parte decimal da hora a minutos, multiplique por 60.
- 2,5 h são 2 horas e 30 minutos, e não 2 horas e 50 minutos.
- Ao somar tempos, cada 60 segundos viram 1 minuto e cada 60 minutos, 1 hora.
- Ao subtrair, empreste 1 hora como 60 minutos quando faltar.
- Um dia tem 1.440 minutos e 86.400 segundos.