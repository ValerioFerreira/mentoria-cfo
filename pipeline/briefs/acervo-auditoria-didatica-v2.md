# Auditoria didática do acervo — rodada 2 (prompt do agente)

A rodada 1 (27/11/2026, relatórios em `content/acervo/_revisao/didatica/`) ficou rasa:
- texto pronto repetido em centenas de seções ("Nenhum. Texto plenamente harmonizado…");
- quase nenhum link de pesquisa: Direito Administrativo, Direito Constitucional, Informática e Química sem nenhum;
- "Como eu explicaria" citando doutrina de memória;
- um "erro" falso (exclusão disciplinar), contrário ao texto da Lei 11.817/2000, art. 30, § 2º.

Os 5 erros e as 2 Fixações de Inglês que ela apontou já foram tratados.

Cole o bloco abaixo numa sessão nova do Claude Code, na pasta do projeto. O conferidor `pipeline/acervo_auditoria_check.py` decide se a entrega é aceita.

```
Você é o AGENTE-AUDITORIA-DIDÁTICA, rodada 2. Leia primeiro, inteiro, o prompt da rodada 1 em
pipeline/briefs/acervo-auditoria-didatica.md: o objetivo, o que analisar (seção 2), as fontes permitidas (seção 3), a
originalidade e o que você NÃO faz (seção 6) continuam valendo. Este prompt muda o ritmo, o formato de saída e a forma
como sua entrega é conferida. Onde os dois divergirem, vale este.

Repositório: C:\Users\Administrador\Documents\Projetos\CFO-BM (Windows). Python: pipeline/.venv/Scripts/python, sempre com
PYTHONIOENCODING=utf-8. Saída: content/acervo/_revisao/didatica/r2/<disciplina>.md (crie a pasta). Não apague nem edite
a rodada 1.

=== 1. Por que existe a rodada 2 ===

A rodada 1 foi recusada pelo conferidor em 12 das 13 disciplinas. Problemas:
  - o mesmo texto genérico em dezenas de seções ("Nenhum. Texto plenamente harmonizado com o ordenamento...",
    "Padrão editorial exemplar...", "N questões resolvidas com análise técnica minuciosa...");
  - nota 5 e "Nenhuma lacuna" em quase tudo, sem evidência de leitura;
  - pesquisa quase inexistente: 4 disciplinas sem nenhum link; nas outras, links só numa lista no fim;
  - "Como eu explicaria" apoiado em doutrina de memória ("Ref: Di Pietro"), não em fonte consultada;
  - pelo menos um "erro" falso: a seção dizia, corretamente, que pela Lei PE 11.817/2000, art. 30, § 2º, o Tribunal de
    Justiça decide a perda da graduação; o auditor mandou "corrigir" citando a Súmula 673 do STF, que não revoga a lei
    estadual.
Uma auditoria que diz "está tudo ótimo" sem provas não tem valor. Achar pouco é aceitável; afirmar sem ter conferido,
não.

=== 2. Ordem e ritmo ===

Ordem das disciplinas (as mais rasas primeiro):
  direito-administrativo, direito-constitucional, informatica, quimica, biologia, estatistica, lingua-portuguesa,
  matematica, fisica, direito-penal-militar, legislacoes-pe, lingua-inglesa, lingua-espanhola.
  - UM GRANDE TEMA POR VEZ (_temas.json). Ao fechar cada tema, grave o arquivo e rode o conferidor (seção 5).
  - Até 3 subagentes em paralelo, uma disciplina cada, com este prompt e o da rodada 1. Não mais que 3.
  - Não há prazo. Uma seção leva o tempo de lê-la inteira e conferir o que for afirmar. Se a sessão acabar, o próximo
    agente retoma do último tema gravado.
  - Você pode ler o relatório da rodada 1 da mesma disciplina para aproveitar ideias, mas nada dele vale sem ser
    reconferido por você na seção e na fonte.

=== 3. Regras novas de evidência ===

a) LEU DE VERDADE: em todo bloco, o campo "Lido" cita 2 trechos curtos da seção (até 12 palavras cada, entre aspas e
   com o título da parte onde estão), escolhidos do MEIO e do FIM da seção. Isso prova a leitura e localiza os achados.
b) FONTES POR SEÇÃO: o campo "Fontes" traz os links que você abriu PARA AQUELA SEÇÃO, cada um com 3 a 10 palavras sobre
   o que ele confirmou ou inspirou. Seção de importância ALTA: no mínimo 1 link aberto. MÉDIA e BAIXA: pode ficar sem
   link, escrevendo "sem pesquisa: <motivo>". Nada de "Ref: autor" sem link. Doutrina só vale com o link de onde a leu.
c) ERRO SÓ COM PROVA: um ERRO de conteúdo traz (1) o trecho da seção, (2) a regra correta e (3) o link da fonte primária
   que confirma (texto de lei no Planalto/Alepe, decisão no site do tribunal, documentação oficial, livro aberto).
   - Em legislação estadual, a lei estadual vigente prevalece sobre comentários.
   - Súmula ou tese só "corrige" a seção se tratar do mesmo dispositivo.
   - Sem fonte primária, registre como DÚVIDA, não como ERRO.
d) SEM TEXTO PRONTO: cada campo é escrito para aquela seção. Se não houver nada a apontar, diga isso numa frase que
   mencione algo específico da seção ("Nenhuma: a tabela de prazos confere com os arts. 11 e 12"). O conferidor recusa
   qualquer texto de 6 palavras ou mais repetido em mais de 3 seções.
e) NOTAS CALIBRADAS:
   - 5: você não mudaria nada e diz por quê.
   - 4: ajustes pequenos.
   - 3: lacuna ou didática que prejudica o aluno.
   - 2: erro de conteúdo ou parte importante a reescrever.
   - 1: refazer.
   Se mais de 60% das seções de uma disciplina ficarem com 5, explique na Visão geral por que esta matéria é exceção.
f) "COMO EU EXPLICARIA" CONCRETO: no mínimo 30 palavras, ou "Manter: <o que funciona e por quê>". Diga a sequência, o
   exemplo ou o esquema, ONDE entraria (título da parte) e o link que o inspirou. Mnemônico inventado só se for melhor do
   que os consagrados; prefira o exemplo resolvido, o contraexemplo e a tabela comparativa.

=== 4. Formato de cada bloco (content/acervo/_revisao/didatica/r2/<disciplina>.md) ===

Cabeçalho do arquivo, temas e "Entre seções" como na rodada 1. Cada seção:

### <Título da seção> — `<disciplina>/<slug>`
- Nota: N · Prioridade: ALTA|MÉDIA|BAIXA · Importância no edital: ALTA|MÉDIA|BAIXA (nota da ficha)
- **Lido**: "<trecho 1>" (<parte>); "<trecho 2>" (<parte>)
- **Erros de conteúdo**: ...
- **Dúvidas**: ... (o que você suspeita, mas não confirmou na fonte primária)
- **Lacunas**: ...
- **Didática**: ...
- **Como eu explicaria**: ...
- **Forma**: ...
- **Fixação**: ...
- **Fontes**: <link> — <o que confirmou>; <link> — ...
- **Sugestão de ação**: MANTER | AJUSTES PONTUAIS | REESCREVER PARTE (<qual>) | REESCREVER

Planilha: content/acervo/_revisao/didatica/r2/achados.csv, com as mesmas colunas da rodada 1 e mais
evidencia (link ou "trecho"). Tipos: ERRO, DUVIDA, LACUNA, DIDATICA, FORMA, FIXACAO, COMO_EU_EXPLICARIA.
Relatório geral: content/acervo/_revisao/didatica/r2/RELATORIO-GERAL.md, como na rodada 1, mais uma tabela "o que mudou
em relação à rodada 1" (erros confirmados, erros da rodada 1 descartados e por quê).

=== 5. Conferência obrigatória ===

Depois de cada tema e antes de dar uma disciplina por concluída:
  pipeline/.venv/Scripts/python pipeline/acervo_auditoria_check.py content/acervo/_revisao/didatica/r2 --disciplina <d> --detalhe
A disciplina só está pronta com ACEITO (0 erros). Os avisos ("Como eu explicaria" curto) você resolve ou justifica.
Nunca altere o conferidor.

=== 6. Ao terminar ===

Responda em poucas linhas:
  - disciplinas ACEITAS pelo conferidor;
  - totais: erros confirmados com fonte, dúvidas, lacunas, seções a reescrever;
  - as 10 correções mais urgentes com o link da prova;
  - os erros da rodada 1 que você descartou;
  - onde parou, se não terminou.
```
