---
id: "fisica/cinematica-vetorial-movimento-relativo-referenciais"
titulo: "Cinemática vetorial, movimento relativo e referenciais"
objetivo: "Reconhecer referenciais inerciais e não inerciais."
materias: ["fisica"]
base: [{"aula": "fisica/a04", "paginas": "4-18"}]
edital: ["geral:2.4", "geral:2.6"]
prerequisitos: []
status: "APROVADO"
autor: "AGENTE-MATB-34"
fontes: ["HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física. 10. ed. Rio de Janeiro: LTC, 2016."]
notas: "fisica/a04/s01: Conteúdo escrito a partir do conhecimento didático padrão de Física; todos os cálculos foram refeitos em Python. Dados fictícios. O texto trata de referenciais inerciais e não inerciais de modo conceitual, sem as forças de inércia em fórmulas."
costura: "nenhuma"
origem: [{"trecho": "fisica/a04/s01", "partes": "todas"}]
blocos: [{"titulo": "Grandezas vetoriais na cinemática", "trecho": "fisica/a04/s01"}, {"titulo": "Soma de vetores", "trecho": "fisica/a04/s01"}, {"titulo": "Movimento relativo", "trecho": "fisica/a04/s01"}, {"titulo": "Referenciais inerciais e não inerciais", "trecho": "fisica/a04/s01"}, {"titulo": "Como a banca cobra este assunto", "trecho": "fisica/a04/s01"}]
---
A velocidade de um objeto depende de quem a mede. Um passageiro sentado em um ônibus está parado para o motorista e em movimento para quem está na calçada. Para tratar situações assim, e também movimentos em que a direção muda, a Física usa vetores. Esta seção mostra como os vetores descrevem posição, deslocamento e velocidade, ensina a somá-los e aplica o que foi aprendido ao movimento relativo, como o de um barco atravessando um rio, a chuva vista de um carro e um veículo em relação a outro. Termina com os referenciais inerciais e não inerciais.

> [!objetivos]
> - Distinguir grandezas escalares e vetoriais e calcular o módulo de um vetor soma.
> - Diferenciar distância percorrida e deslocamento, velocidade escalar e vetorial.
> - Calcular velocidades relativas em mesma direção, em direções opostas e perpendiculares.
> - Reconhecer referenciais inerciais e não inerciais.

## Grandezas vetoriais na cinemática

Uma **grandeza escalar** fica determinada por um número e uma unidade, como o tempo e a massa. Uma **grandeza vetorial** precisa também de **direção** e **sentido**. Na cinemática, as principais grandezas vetoriais são o **deslocamento**, a **velocidade** e a **aceleração**.

| Grandeza | Tipo | Exemplo |
| --- | --- | --- |
| Tempo, massa, distância percorrida | Escalar | 20 s, 70 kg, 7 km |
| Deslocamento | Vetorial | 5 km para nordeste |
| Velocidade vetorial | Vetorial | 36 km/h para o norte |
| Aceleração vetorial | Vetorial | 2 m/s² para baixo |

### Distância percorrida e deslocamento

A **distância percorrida** é o comprimento do caminho. O **deslocamento** é o vetor que liga a posição inicial à posição final, sem importar o caminho. Uma pessoa sai do apartamento, caminha 3 km para o leste até uma praça e depois 4 km para o norte até uma oficina, em 1 hora. A distância percorrida é 3 + 4 = **7 km**. O deslocamento é a hipotenusa do triângulo retângulo de catetos 3 e 4: √(9 + 16) = **5 km**.

Daí duas velocidades médias diferentes: a **velocidade escalar média** é a distância percorrida dividida pelo tempo, 7 km/h. A **velocidade vetorial média** é o deslocamento dividido pelo tempo, 5 km/h, na direção do deslocamento. A velocidade vetorial média só tem o mesmo módulo da escalar quando o movimento é retilíneo e sem inversão de sentido. Atenção à convenção: aqui a velocidade escalar média é a distância percorrida dividida pelo tempo (alguns livros a chamam de rapidez média); na cinemática escalar, muitos autores a definem como Δs/Δt, com o deslocamento escalar medido sobre a trajetória. Os dois valores coincidem quando o móvel não inverte o sentido; leia no enunciado qual é pedida.

### Velocidade e aceleração vetoriais

Em uma trajetória curvilínea, a **velocidade instantânea** é um vetor tangente à trajetória em cada ponto. Ela muda se mudar o **módulo**, a **direção** ou o **sentido**. Quando só a direção muda, como numa curva percorrida com velocidade escalar constante, ainda assim há aceleração: a **aceleração centrípeta**, dirigida para o centro da curva.

> [!pegadinha]
> A banca afirma que, se a velocidade escalar é constante, a aceleração é nula. Isso vale apenas em movimento retilíneo. Em trajetória curva, a direção da velocidade muda, e há aceleração mesmo com módulo constante.

## Soma de vetores

Os vetores se somam com a regra do **paralelogramo** ou do **polígono**. O módulo da soma depende do ângulo entre os vetores. A tabela mostra os casos principais para dois vetores de módulos a e b.

| Situação | Ângulo | Módulo da resultante |
| --- | --- | --- |
| Mesma direção e sentido | 0° | a + b (máximo) |
| Mesma direção, sentidos opostos | 180° | Diferença dos módulos (mínimo) |
| Perpendiculares | 90° | √(a² + b²) |
| Ângulo qualquer θ | θ | √(a² + b² + 2·a·b·cos θ) |

Por exemplo, dois vetores de 3 e 4 unidades dão 7, se tiverem o mesmo sentido; 1, se forem opostos; e 5, se forem perpendiculares. Dois vetores de 8 unidades formando 60° dão √(64 + 64 + 2 · 64 · 0,5) = √192 ≈ 13,9. Qualquer resultante fica entre o mínimo e o máximo.

```svg Soma de dois vetores perpendiculares
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
  <line x1="120" y1="200" x2="380" y2="200" stroke="#2563eb" stroke-width="4" fill="none"/>
  <polygon points="380,194 392,200 380,206" fill="#2563eb"/>
  <line x1="380" y1="200" x2="380" y2="60" stroke="#059669" stroke-width="4" fill="none"/>
  <polygon points="374,60 380,48 386,60" fill="#059669"/>
  <line x1="120" y1="200" x2="380" y2="60" stroke="#d4301f" stroke-width="4" fill="none"/>
  <polygon points="366,56 382,56 374,70" fill="#d4301f"/>
  <text x="240" y="225" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#2563eb">3 km</text>
  <text x="394" y="135" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#059669">4 km</text>
  <text x="200" y="115" font-family="Public Sans, Arial, sans-serif" font-size="14" fill="#d4301f">deslocamento: 5 km</text>
</svg>
```

> [!resolvido] Deslocamento e velocidade média
> **Enunciado.** Uma equipe percorre 6 km para o leste e depois 8 km para o norte, em 2 horas. Calcule a distância percorrida, o módulo do deslocamento e as velocidades média escalar e vetorial.
>
> **Raciocínio.** A distância soma os trechos. O deslocamento é a hipotenusa. As velocidades médias dividem cada um pelo tempo.
>
> **Conta.** Distância: 6 + 8 = 14 km. Deslocamento: √(6² + 8²) = √100 = 10 km. Velocidade escalar média: 14/2 = 7 km/h. Velocidade vetorial média: 10/2 = 5 km/h.
>
> **Resposta.** 14 km, 10 km, 7 km/h e 5 km/h.

## Movimento relativo

Dizer que um corpo se move exige indicar em relação a quê. O **referencial** é o corpo ou o sistema em relação ao qual se mede o movimento. A **velocidade relativa** de A em relação a B é a velocidade que um observador em B mede para A:

    v(A em relação a B) = v(A) − v(B)

com as velocidades medidas em relação a um mesmo referencial, em geral o solo. Os casos mais comuns são os da tabela.

| Situação | Velocidade relativa | Exemplo |
| --- | --- | --- |
| Mesma direção e sentido | Diferença dos módulos | 20 m/s e 15 m/s: 5 m/s |
| Sentidos opostos | Soma dos módulos | 20 m/s e 15 m/s: 35 m/s |
| Perpendiculares | √(v₁² + v₂²) | 4 m/s e 3 m/s: 5 m/s |

Um carro a 72 km/h (20 m/s) ultrapassa um caminhão a 54 km/h (15 m/s). Para o motorista do carro, o caminhão se afasta, para trás, com 5 m/s, e a ultrapassagem de um comprimento total de 50 m leva 10 s. Se os dois se cruzam em sentidos opostos, a velocidade relativa sobe para 35 m/s, e o cruzamento é muito mais rápido.

> [!resolvido] Perseguição em rodovia
> **Enunciado.** Um suspeito trafega em uma rodovia a 90 km/h e, em dado momento, está 3 km à frente de uma viatura que o persegue a 120 km/h, no mesmo sentido. Em quanto tempo a viatura o alcança, se ambos mantiverem as velocidades?
>
> **Raciocínio.** No referencial do suspeito, a viatura se aproxima com a velocidade relativa. Como as velocidades têm mesma direção e sentido, subtraem-se.
>
> **Conta.** Velocidade relativa: 120 − 90 = 30 km/h. Tempo: 3/30 = 0,1 h = 6 minutos.
>
> **Resposta.** 6 minutos. Se a viatura viesse em sentido contrário, em uma busca frontal, a velocidade relativa seria 120 + 90 = 210 km/h, e a aproximação seria muito mais rápida.

> [!bizu]
> Para a mesma direção, **subtraia**; para sentidos opostos, **some**; para direções perpendiculares, use **Pitágoras**. É o mesmo que fazer a soma de vetores com a velocidade de B invertida.

### Direções perpendiculares em um cruzamento

Dois veículos se aproximam de um cruzamento: um viaja para o leste a 6 m/s, e o outro, para o norte a 8 m/s. Para o motorista do primeiro, o segundo se move com a velocidade relativa v₂ − v₁, que tem componentes de 6 m/s para o oeste e de 8 m/s para o norte: √(6² + 8²) = √100 = **10 m/s**, na direção noroeste. A conta é a mesma se um deles seguisse para o oeste e o outro para o sul: o sentido muda, mas o módulo da relativa para direções perpendiculares é sempre √(v₁² + v₂²). Esses números formam o triângulo 6-8-10, múltiplo do 3-4-5, que aparece muito em provas.

### Perpendiculares: o barco que atravessa o rio

O exemplo clássico é o barco que atravessa um rio com correnteza. O barco aponta **perpendicularmente** às margens, com velocidade própria de 4 m/s em relação à água. A correnteza leva a água a 3 m/s ao longo do rio. O rio tem 80 m de largura.

- **Tempo de travessia:** depende só do movimento perpendicular às margens: t = 80/4 = **20 s**. A correnteza não altera esse tempo.
- **Arrasto:** durante os 20 s, a correnteza o desloca 3 · 20 = **60 m** rio abaixo.
- **Velocidade em relação às margens:** √(4² + 3²) = **5 m/s**.
- **Distância percorrida na diagonal:** 5 · 20 = 100 m, conferindo com o triângulo de catetos 80 e 60.

> [!resolvido] Travessia de um rio
> **Enunciado.** Um barco, com velocidade de 4 m/s em relação à água e apontado perpendicularmente às margens, atravessa um rio de 80 m de largura cuja correnteza é de 3 m/s. Calcule o tempo de travessia e o ponto de chegada em relação ao ponto oposto.
>
> **Raciocínio.** Os movimentos perpendicular e paralelo às margens são independentes.
>
> **Conta.** Tempo: 80/4 = 20 s. Deslocamento rio abaixo: 3 · 20 = 60 m.
>
> **Resposta.** 20 s, chegando 60 m rio abaixo do ponto diretamente oposto.

> [!atencao] Menor tempo de travessia
> O menor tempo de travessia ocorre com o barco **apontado perpendicularmente** às margens, pois toda a velocidade própria é usada para cruzar. Inclinar o barco contra a correnteza diminui a velocidade perpendicular e aumenta o tempo, embora reduza o arrasto.

### A chuva vista de um carro

As gotas caem na vertical a 10 m/s para quem está parado. Para o motorista de um carro a 10 m/s, a chuva parece vir de frente, inclinada. A velocidade relativa da chuva, vista do carro, é a composição de 10 m/s vertical com 10 m/s horizontal: √(10² + 10²) ≈ **14,1 m/s**, formando 45° com a vertical. Por isso o para-brisa molha mais quando o carro corre.

## Referenciais inerciais e não inerciais

Um **referencial inercial** é aquele em que vale a lei da inércia: um corpo livre de forças permanece em repouso ou em movimento retilíneo uniforme. Todo referencial que está em repouso ou em MRU em relação a um inercial também é inercial. O solo, para movimentos de curta duração, é tratado como referencial inercial.

Um **referencial não inercial** é aquele que tem **aceleração** em relação a um inercial. Nele, a lei da inércia não vale do modo usual, e surgem forças aparentes, as **forças de inércia**. O passageiro de um ônibus que freia é jogado para a frente: para quem está na calçada, ele apenas continua em movimento; para o passageiro, parece haver uma força que o empurra.

| Aspecto | Inercial | Não inercial |
| --- | --- | --- |
| Aceleração em relação a um inercial | Zero | Diferente de zero |
| Lei da inércia | Vale | Não vale sem forças de inércia |
| Exemplos | Solo, trem em MRU | Ônibus freando, carro em curva, elevador acelerando |

> [!pegadinha]
> Afirmar que um referencial em movimento é sempre não inercial. Se o movimento é retilíneo e uniforme, o referencial é inercial. O que torna um referencial não inercial é a **aceleração**.

## Como a banca cobra este assunto

Os padrões mais frequentes:

- **Soma de vetores:** módulo máximo, mínimo e dos perpendiculares.
- **Deslocamento e distância,** com a velocidade média escalar e vetorial.
- **Velocidade relativa** em mesma direção, em sentidos opostos e perpendicular.
- **Barco e rio:** tempo de travessia, arrasto e velocidade resultante.
- **Referenciais:** pergunta se um sistema é inercial ou não.

## Mapa da seção

A tabela reúne os pontos centrais.

| Tema | Regra | Cuidado |
| --- | --- | --- |
| Vetor soma | Máximo a + b; mínimo, a diferença dos módulos; perpendiculares com Pitágoras | O ângulo define o módulo |
| Deslocamento | Segmento entre início e fim | Pode ser menor que a distância |
| Velocidade relativa | v(A) − v(B) | Mesma direção: subtrai; opostos: soma |
| Travessia | t = largura / v_perpendicular | A correnteza só desloca o barco |
| Referencial inercial | Aceleração nula | Solo e MRU |
| Não inercial | Acelerado | Há forças de inércia |

### Para fixar

- Grandezas vetoriais exigem módulo, direção e sentido.
- A distância percorrida é maior ou igual ao módulo do deslocamento.
- A velocidade vetorial média é o deslocamento dividido pelo tempo.
- O módulo da soma de dois vetores fica entre a diferença e a soma dos módulos.
- Vetores perpendiculares somam por Pitágoras.
- A velocidade relativa é a diferença vetorial das velocidades.
- No barco que atravessa o rio, o tempo depende só da velocidade perpendicular às margens.
- Referenciais inerciais têm aceleração nula; os não inerciais são acelerados.
