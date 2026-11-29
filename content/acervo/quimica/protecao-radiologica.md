---
id: "quimica/protecao-radiologica"
titulo: "Radiações ionizantes e proteção radiológica"
objetivo: "Avaliar os riscos das radiações ionizantes e aplicar os princípios, grandezas e limites de proteção radiológica."
materias: ["quimica"]
base: [{"aula": "quimica/a15", "paginas": "8-16"}, {"complemento": "quim-aplicada-complementos.md", "parte": "Parte 6 — Proteção radiológica (complemento do item 1.9 do edital)"}]
edital: ["geral:1.9b"]
prerequisitos: ["quimica/emissoes-radioativas"]
status: "APROVADO"
autor: "AGENTE-ESCRITA-18"
fontes: ["Norma ANSN 3.01, Requisitos básicos de radioproteção e segurança radiológica de fontes de radiação (Resoluções CNEN 323/2024 e 344/2025) — https://www.gov.br/cnen/pt-br/acesso-rapido/normas/grupo-3/ansn-3-01-requisitos-basicos-de-radioprotecao-e-seguranca-radiologica-de-fontes-de-radiacao.pdf — consultado em 2026-11-25", "OpenStax, Chemistry 2e, 21.6 Biological Effects of Radiation — https://openstax.org/books/chemistry-2e/pages/21-6-biological-effects-of-radiation — consultado em 2026-11-25", "Secretaria de Saúde de Goiás, História do Césio 137 em Goiânia — https://goias.gov.br/saude/historia-do-cesio-137-em-goiania/ — consultado em 2026-11-25"]
notas: "Aviso de cobertura (0,58): as páginas-base são as mesmas das emissões alfa, beta e gama; a seção prioriza o item 1.9b (riscos e proteção) e não repete as leis da radioatividade, que ficam em quimica/emissoes-radioativas."
---

A radiação ionizante não tem cheiro, cor nem sabor, mas pode quebrar moléculas dentro do corpo. Quem atende ocorrências, trabalha em hospitais ou na indústria precisa saber de onde vem o risco e como reduzi-lo. As provas cobram a blindagem adequada para cada radiação, os princípios de proteção, as grandezas de dose e a diferença entre irradiar e contaminar.

Convém relembrar: alfa (α) é um núcleo de hélio, beta (β) é um elétron emitido pelo núcleo, e gama (γ) e raios X são ondas eletromagnéticas de alta energia. Em um núcleo, a emissão alfa reduz o número de massa em 4 e o número atômico em 2; a beta negativa mantém a massa e aumenta o número atômico em 1.

> [!objetivos]
> - Distinguir radiação ionizante de não ionizante e irradiação de contaminação.
> - Escolher a blindagem e as medidas de tempo e distância contra cada radiação.
> - Diferenciar efeitos determinísticos de efeitos estocásticos.
> - Usar becquerel, gray e sievert e conhecer os limites anuais de dose.
> - Reconhecer os três princípios da proteção radiológica.

## Radiações ionizantes e danos ao organismo

Radiação é energia em propagação. É **ionizante** quando tem energia suficiente para arrancar elétrons de átomos ou moléculas: alfa, beta, gama, raios X, nêutrons e o ultravioleta de alta energia. Rádio, micro-ondas, infravermelho e luz visível são **não ionizantes**: podem aquecer, mas não ionizam.

No organismo, o dano ocorre de duas formas:

- **ação direta**: a radiação atinge a própria molécula importante, como o DNA;
- **ação indireta**: ioniza a água das células e produz radicais livres, que atacam o DNA e as proteínas.

A célula pode reparar a lesão, morrer ou sobreviver com o DNA alterado. A alteração que persiste pode, anos depois, originar câncer ou ser transmitida aos descendentes. Tecidos com células que se dividem muito, como medula óssea e mucosa intestinal, são mais sensíveis.

### Propriedades que definem o risco

A tabela retoma as três emissões e mostra por que cada uma exige cuidado diferente.

| Emissão | Carga e massa | Ionização | Alcance |
| --- | --- | --- | --- |
| Alfa | +2 e 4 u | muito alta | poucos centímetros de ar; detida por papel |
| Beta | −1 e massa desprezível | intermediária | atravessa papel; detida por alumínio |
| Gama | sem carga e sem massa | baixa | longa distância; exige chumbo ou concreto |

Todas surgem quando um núcleo instável sofre decaimento. A radiação alfa e a beta são partículas, ao passo que a gama é onda eletromagnética semelhante aos raios X. A gama costuma acompanhar outra emissão, quando o núcleo filho ainda tem excesso de energia. Quanto maior o poder de ionização, mais depressa a radiação gasta energia e menos penetra.

Apesar dos riscos, a radiação bem controlada tem usos importantes: o tratamento de tumores, os exames de imagem, a esterilização de materiais hospitalares e a inspeção industrial de soldas. Já uma exposição sem controle pode causar mutações genéticas e danos irreparáveis.

### Exposição externa e interna

O perigo de cada radiação depende de **onde está a fonte**. Fora do corpo, a alfa quase não ameaça, porque não passa da camada superficial da pele. Dentro do corpo, inalada ou ingerida, ela é a mais agressiva, porque deposita toda a energia em um volume minúsculo de tecido. Beta pode queimar a pele e os olhos. Gama e raios X atravessam o corpo e são os principais riscos externos; os nêutrons também penetram muito.

> [!pegadinha] A mais perigosa depende do lugar
> Dizer que a alfa é inofensiva é falso. Externamente, o maior risco é da gama; internamente, a alfa é a mais danosa, por ionizar intensamente.

### Irradiação e contaminação

Na **irradiação** (exposição externa), a pessoa recebe a radiação de uma fonte, mas não carrega o material. Afastada a fonte, a exposição acaba, e ela **não se torna radioativa** nem contamina os outros. Na **contaminação**, há material radioativo sobre a pele, a roupa ou dentro do organismo: a pessoa segue sendo irradiada e pode espalhar o material até a descontaminação.

O acidente de Goiânia, iniciado em setembro de 1987, mostra a contaminação. Um equipamento de radioterapia abandonado foi desmontado, a fonte de **césio-137** foi rompida, e o pó se espalhou por pessoas, casas e objetos antes de o risco ser reconhecido.

Uma pessoa que fez radiografia foi irradiada e pode abraçar a família. Já um operário com poeira radioativa na roupa precisa retirar as vestes e se lavar antes de circular.

## Blindagem, tempo e distância

Três medidas reduzem a dose recebida de fonte externa. São simples e se somam.

| Medida | Como agir | Efeito |
| --- | --- | --- |
| Tempo | ficar o menor período possível | a dose é proporcional ao tempo |
| Distância | afastar-se ao máximo | a intensidade cai muito |
| Blindagem | pôr material entre a fonte e o corpo | a radiação é absorvida |

### Blindagem

Cada radiação pede um material, conforme o poder de penetração. O desenho abaixo compara as barreiras.

```svg Materiais que detêm cada tipo de radiação
<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" font-family="Public Sans, Arial, sans-serif" font-size="13">
<rect x="0" y="0" width="600" height="240" fill="#ffffff"/>
<rect x="170" y="25" width="10" height="190" fill="#f3f5f8" stroke="#0e1b2e"/>
<rect x="290" y="25" width="16" height="190" fill="#5b6778"/>
<rect x="420" y="25" width="60" height="190" fill="#0e1b2e"/>
<text x="175" y="232" text-anchor="middle" fill="#0e1b2e">papel</text>
<text x="298" y="232" text-anchor="middle" fill="#0e1b2e">alumínio</text>
<text x="450" y="232" text-anchor="middle" fill="#0e1b2e">chumbo</text>
<path d="M40 60 L170 60" fill="none" stroke="#d9640f" stroke-width="4"/>
<text x="20" y="52" fill="#d9640f">alfa</text>
<path d="M40 120 L290 120" fill="none" stroke="#059669" stroke-width="4"/>
<text x="20" y="112" fill="#059669">beta</text>
<path d="M40 180 L470 180" fill="none" stroke="#7c3aed" stroke-width="4"/>
<path d="M470 180 L570 180" fill="none" stroke="#7c3aed" stroke-width="1" stroke-dasharray="6 4"/>
<text x="20" y="172" fill="#7c3aed">gama</text>
<text x="530" y="170" text-anchor="middle" fill="#7c3aed">atenuada</text>
</svg>
```

A gama não é totalmente barrada: a blindagem a **atenua**. Chumbo, aço e concreto espesso são usados. Para beta, preferem-se plástico, acrílico ou alumínio; materiais pesados podem gerar raios X quando as betas freiam bruscamente neles. **Nêutrons** são freados por materiais ricos em hidrogênio, como água, parafina e concreto.

A espessura que reduz a intensidade à metade chama-se **camada semirredutora**. Cada nova camada igual corta outra metade.

> [!resolvido] Camadas semirredutoras
> Uma fonte gama produz 160 unidades de intensidade. Se a camada semirredutora do material é 2 cm, qual é a intensidade atrás de 6 cm?
>
> 6 / 2 = 3 camadas, logo
>
>     I = 160 / 2³ = 20 unidades

### Distância

Para uma fonte pequena, a intensidade segue a lei do **inverso do quadrado da distância**:

    I₁ · d₁² = I₂ · d₂²

Dobrar a distância reduz a intensidade a um quarto; triplicar, a um nono.

> [!resolvido] Recuar da fonte
> A 1 metro de uma fonte, a taxa de dose é de 90 µSv/h. Qual é a taxa a 3 metros?
>
>     I = 90 · (1/3)² = 90 / 9 = 10 µSv/h

> [!resolvido] Tempo e dose
> Uma equipe fica 15 minutos a uma taxa de 40 µSv/h. Que dose cada membro recebe?
>
> 15 minutos são 0,25 h: dose = 40 · 0,25 = 10 µSv. Se o trabalho durar o dobro, a dose dobra.

## Efeitos biológicos

A norma brasileira classifica os efeitos em dois grupos.

| Característica | Determinísticos (reações teciduais) | Estocásticos |
| --- | --- | --- |
| Limiar de dose | existe | não se admite limiar |
| Com mais dose | cresce a gravidade | cresce a probabilidade |
| Quando surgem | horas a semanas, em geral | anos depois |
| Exemplos | queimaduras, queda de cabelo, síndrome aguda | câncer, efeitos hereditários |

Nos efeitos **determinísticos**, abaixo do limiar o dano não aparece; acima dele, quanto maior a dose, pior o quadro. Doses altas em pouco tempo provocam náuseas, vômitos, queda das células do sangue e podem matar. Nos **estocásticos**, não se garante dose segura: a probabilidade aumenta com a dose, mas a gravidade do câncer, quando surge, não depende dela.

> [!bizu] Estocástico é sorteio
> No efeito **estocástico**, a dose compra "bilhetes" para um sorteio: aumenta a chance, não o tamanho do prêmio. No determinístico, a dose decide o tamanho do estrago.

## Grandezas, unidades e limites

### O que se mede

As três grandezas cobradas respondem a perguntas diferentes.

| Grandeza | Pergunta | Unidade (SI) |
| --- | --- | --- |
| Atividade | quantas desintegrações por segundo? | becquerel (Bq) |
| Dose absorvida | quanta energia por quilograma? | gray (Gy = J/kg) |
| Dose equivalente e efetiva | qual o risco biológico? | sievert (Sv) |

A **dose equivalente** multiplica a dose absorvida por um **fator de peso da radiação**: 1 para fótons e elétrons, 2 para prótons, 20 para partículas alfa; para nêutrons, o valor depende da energia. A **dose efetiva** soma as doses equivalentes dos órgãos ponderadas pela sensibilidade de cada um. Unidades antigas ainda aparecem: 1 Gy = 100 rad e 1 Sv = 100 rem; 1 Ci = 3,7 × 10¹⁰ Bq.

> [!resolvido] Dose equivalente
> Um tecido absorve 2 mGy de partículas alfa e 10 mGy de radiação gama. Qual é a dose equivalente?
>
>     alfa: 2 · 20 = 40 mSv
>     gama: 10 · 1 = 10 mSv
>     total: 50 mSv

Instrumentos como o contador **Geiger-Müller**, o **cintilador** e o **dosímetro** individual, que acumula a dose de quem o usa, permitem monitorar o ambiente e as pessoas.

### Os três princípios

A norma de radioproteção apoia-se em três ideias.

1. **Justificação**: só se admite uma prática com radiação se o benefício compensar o possível dano.
2. **Otimização** (ALARA): as doses, o número de pessoas expostas e a chance de exposição ficam tão baixos quanto razoavelmente exequível, levando em conta fatores econômicos e sociais.
3. **Limitação de dose**: nas exposições planejadas, ninguém deve ultrapassar os limites fixados.

Os limites anuais para exposição planejada, na norma brasileira, estão na tabela.

| Grandeza | Trabalhador exposto | Público |
| --- | --- | --- |
| Dose efetiva (corpo) | 20 mSv | 1 mSv |
| Cristalino | 20 mSv | 15 mSv |
| Pele | 500 mSv | 50 mSv |
| Mãos e pés | 500 mSv | não fixado |

Para o trabalhador, os 20 mSv podem ser uma **média de cinco anos**, desde que nenhum ano passe de **50 mSv**. Os limites não se aplicam à dose médica do paciente, controlada pela justificação e pela otimização. A trabalhadora grávida deve ter o ambiente adaptado para que o feto receba proteção igual à do público. Menores de 18 anos não podem ser trabalhadores ocupacionalmente expostos.

> [!pegadinha] Limite não é meta
> Estar abaixo do limite **não basta**: a otimização exige reduzir a dose sempre que for razoável. Também não confunda 1 mSv (público) com 20 mSv (trabalhador).

## Atuação em emergências

Em uma ocorrência com suspeita de material radioativo, a conduta segue os mesmos princípios.

1. Reconhecer o risco, pelo símbolo do trifólio e pelos rótulos de transporte de **classe 7**.
2. Isolar a área e afastar o público.
3. Permanecer o menor tempo e à maior distância possíveis, com dosímetro.
4. Não tocar nem recolher a fonte; avisar a autoridade competente.
5. Descontaminar: retirar as roupas, ensacar e lavar a pele, evitando comer, beber ou fumar no local.

Roupas e máscaras protegem contra contaminação e inalação, mas **não barram a radiação gama**. Salvar vidas pode justificar doses maiores que as de rotina; para trabalhadores de emergência, a norma estabelece 50 mSv como referência que só se supera em situações específicas, com valores de orientação de até 500 mSv para salvar vidas e abaixo de 100 mSv para evitar grande dose coletiva, mantidas as demais condições.

O atendimento a lesões graves não espera a descontaminação completa: a equipe protege-se contra a contaminação e presta o socorro.

## Mapa da seção

O fluxo resume a decisão de proteção.

```mermaid Decisões de proteção diante de uma fonte
flowchart TD
  A[Fonte suspeita] --> B{Há material espalhado?}
  B -->|sim| C[Risco de contaminação]
  B -->|não| D[Exposição externa]
  C --> E[Isolar, EPI, descontaminar]
  D --> F[Tempo, distância, blindagem]
  E --> G[Monitorar a dose]
  F --> G
```

### Para fixar

- Radiação ionizante arranca elétrons e pode lesar o DNA, direta ou indiretamente.
- Alfa é pouco perigosa por fora e muito perigosa se inalada ou ingerida.
- Irradiação não torna a pessoa radioativa; contaminação, enquanto há material, espalha o risco.
- Reduz-se a dose externa com menos tempo, mais distância e blindagem.
- Intensidade de fonte pequena varia com o inverso do quadrado da distância.
- Efeitos determinísticos têm limiar; estocásticos têm probabilidade ligada à dose.
- Gray mede dose absorvida; sievert mede dose equivalente ou efetiva; becquerel, atividade.
- Justificação, otimização e limitação de dose são os princípios da proteção.
- Limite de dose efetiva: 20 mSv por ano para trabalhadores (média) e 1 mSv para o público.
