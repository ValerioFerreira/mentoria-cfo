---
id: "fisica/peso-normal-tracao-forca-elastica"
titulo: "Peso, normal, tração e força elástica"
objetivo: "Desenhar o diagrama de forças e usar a segunda lei em sistemas simples."
materias: ["fisica"]
base: [{"aula": "fisica/a05", "paginas": "14-21"}]
edital: ["geral:2.15", "geral:2.16", "geral:4.1"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-38"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a05/s02: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Adotou-se g = 10 m/s². Dados fictícios. O atrito é tratado no capítulo seguinte."
costura: "nenhuma"
origem: [{"trecho": "fisica/a05/s02", "partes": "todas"}]
blocos: [{"titulo": "Força peso", "trecho": "fisica/a05/s02"}, {"titulo": "Força normal", "trecho": "fisica/a05/s02"}, {"titulo": "Tração em fios ideais", "trecho": "fisica/a05/s02"}, {"titulo": "Força elástica", "trecho": "fisica/a05/s02"}, {"titulo": "Diagrama de forças", "trecho": "fisica/a05/s02"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a05/s02"}]
---
As leis de Newton ganham utilidade quando se sabe identificar as forças que atuam em cada situação. Quatro delas aparecem em quase todos os problemas: o **peso**, a **normal**, a **tração** em fios e a **força elástica** de molas. Esta seção mostra como cada uma se comporta, como desenhar o **diagrama de forças** de um corpo e como combinar as forças com a segunda lei para achar a aceleração e a tração em sistemas de blocos.

> [!objetivos]
> - Calcular a força peso e relacioná-la com a massa e a aceleração da gravidade.
> - Identificar a normal e a tração em fios ideais.
> - Aplicar a lei de Hooke à força elástica de uma mola.
> - Desenhar o diagrama de forças e usar a segunda lei em sistemas simples.

## Força peso

O **peso** é a força de atração gravitacional que a Terra exerce sobre um corpo. É sempre **vertical, para baixo**, e seu módulo é:

    P = m · g

A massa m é uma propriedade do corpo e não muda de lugar para lugar; o peso muda, porque depende de g. Na superfície da Terra, g vale cerca de 9,8 m/s², e nas provas se adota g = 10 m/s². Um corpo de 3 kg pesa 30 N e, em kgf, cerca de 3 kgf. Na Lua, onde g é de cerca de 1,6 m/s², o mesmo corpo continua com 3 kg, mas pesa 4,8 N.

## Força normal

A **normal** (N) é a força de **contato** que uma superfície aplica ao corpo apoiado nela. Ela é sempre **perpendicular** à superfície de contato, e comprime o corpo contra ela no sentido oposto. Seu valor depende da situação; a normal **não é** sempre igual ao peso. Um bloco em repouso sobre um plano horizontal tem N = P. Mas, se alguém puxa o bloco para cima com uma força, a normal diminui; se empurra para baixo, aumenta. Em um elevador que sobe acelerado, a normal sobre uma pessoa é maior que seu peso, e a pessoa se sente mais pesada.

## Tração em fios ideais

A **tração** (T) é a força que um fio, corda ou cabo transmite. Um **fio ideal** é inextensível e de massa desprezível, e por isso a tração tem **a mesma intensidade em todos os pontos** do fio, e o fio só transmite a força, sem alterar o módulo. A tração sempre **puxa**: um fio nunca empurra.

### Dois blocos ligados por um fio

> [!resolvido] Bloco na mesa puxado por outro pendurado
> **Enunciado.** Um bloco A de 3 kg está sobre uma mesa horizontal sem atrito. Um fio ideal o liga a um bloco B de 2 kg, que está pendurado e passa por uma roldana ideal na borda da mesa. Use g = 10 m/s². Calcule a aceleração do sistema e a tração no fio.
>
> **Raciocínio.** Escreve-se a segunda lei para cada bloco. No bloco A, a única força horizontal é a tração. No bloco B, agem o peso (para baixo) e a tração (para cima).
>
> **Conta.** Bloco A: T = 3·a. Bloco B: P_B − T = 2·a, com P_B = 20 N. Somando as duas equações: 20 = 5·a, logo a = 4 m/s². A tração é T = 3 · 4 = 12 N.
>
> **Resposta.** A aceleração é de 4 m/s² e a tração é de 12 N. A tração é menor que o peso de B (20 N), o que mostra que B acelera para baixo.

## Força elástica

Uma mola deformada exerce uma **força elástica** que tende a levá-la de volta ao comprimento natural. Pela **lei de Hooke**, essa força é proporcional à deformação x:

    F_el = k · x

O sinal indica que a força é **restauradora**, isto é, contrária à deformação. A constante k é a **constante elástica** da mola, em N/m: quanto maior k, mais rígida a mola. Se k = 200 N/m e a mola é esticada 0,05 m, a força é 200 · 0,05 = 10 N. Para dobrar a deformação, é preciso dobrar a força.

## Diagrama de forças

O diagrama de forças desenha o corpo isolado e todas as forças que atuam **sobre ele**. Os passos são:

1. Isole o corpo de interesse.
2. Desenhe o peso, sempre vertical para baixo.
3. Desenhe a normal perpendicular a cada superfície de contato.
4. Desenhe a tração em cada fio e a força elástica em cada mola.
5. Escolha o sentido positivo e escreva F_R = m·a.

| Força | Direção e sentido | Fórmula |
| --- | --- | --- |
| Peso | Vertical, para baixo | P = m·g |
| Normal | Perpendicular à superfície | Depende da situação |
| Tração | Ao longo do fio, puxando o corpo | T (igual em todo o fio ideal) |
| Elástica | Ao longo da mola, restauradora | F = k·x |

> [!pegadinha]
> Dizer que a normal é sempre igual ao peso, ou que ela é a reação do peso. A normal só é igual ao peso quando o corpo está em repouso em superfície horizontal e sem outras forças verticais. E peso e normal **não** são ação e reação: a reação do peso está na Terra, e a da normal, na superfície.

> [!bizu]
> Peso e massa não são a mesma coisa: **massa** é medida em kg e é a mesma em qualquer lugar; **peso** é uma força, medida em N, e muda com g. Na dúvida, desenhe o diagrama de forças antes de calcular qualquer coisa.

## Como a banca cobra este assunto

Os padrões mais frequentes são:

- **Peso e massa:** calcular o peso em outro corpo celeste ou converter entre N e kgf.
- **Normal:** quando ela é maior, menor ou igual ao peso (plano horizontal, elevador).
- **Tração em sistemas:** achar a aceleração e a tração em blocos ligados por fio.
- **Hooke:** calcular a força, a deformação ou a constante elástica.
- **Diagrama de forças:** escolher a figura correta para um corpo em equilíbrio ou acelerado.

## Mapa da seção

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Peso | P = m·g, vertical para baixo | Massa não muda; peso muda |
| Normal | Perpendicular à superfície | Nem sempre igual ao peso |
| Tração | Mesma em todo fio ideal | Fio só puxa |
| Elástica | F = k·x, restauradora | k em N/m |
| Sistemas | Segunda lei em cada corpo | Escolher o sentido positivo |

### Para fixar

- O peso é P = m·g, vertical para baixo, e muda com a gravidade local.
- A massa é a mesma em qualquer lugar; o peso não.
- A normal é perpendicular à superfície de contato e nem sempre iguala o peso.
- Em um fio ideal, a tração tem o mesmo valor em todos os pontos.
- Um fio só puxa e nunca empurra.
- A força elástica é F = k·x e é restauradora.
- O diagrama de forças mostra apenas as forças que atuam sobre o corpo isolado.
- Em sistemas, aplica-se a segunda lei a cada corpo e resolvem-se as equações juntas.
