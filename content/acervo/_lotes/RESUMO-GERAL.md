# Acervo — resumo geral da escrita (fila de 213 itens)

Fechado em 2026-11-25. **Ponto de partida do revisor.** Nada commitado, nada gravado no banco, nenhum PDF. As reservas
continuam em `../_fila-escrita.json`; liberar ou regerar a fila é com o revisor.

## Situação

| Lote | Disciplina | Itens | Prontos (texto e Fixação) | Em rascunho | Índice |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | Informática | 41 | 37 | 4 | `LOTE-01-informatica.md` |
| 2 | Língua Espanhola | 24 | 19 | 5 | `LOTE-02-lingua-espanhola.md` |
| 3 | Língua Inglesa | 29 | 24 | 5 | `LOTE-03-lingua-inglesa.md` |
| 4 | Matemática | 53 | 48 | 5 | `LOTE-04-matematica.md` |
| 5 | Química | 66 | 65 | 1 | `LOTE-05-quimica.md` |
| **Total** | | **213** | **193** | **20** | |

"Pronto" significa sem erro no `acervo_validar.py`. Não significa conteúdo conferido.

## Decisões do dono

1. **OpenStax: decidido (25/11/2026), uso liberado** como fonte de conferência. O acesso esteve suspenso naquele dia por
   causa de uma restrição ao uso por IA vista no rodapé de uma página. As citações em **96 seções** (49 de Matemática, 47
   de Química) ficam. Algumas seções escritas durante a suspensão podem ter dados sem fonte que ela cobriria.
2. **Gabaritos e questões duvidosas:** listados no item próprio de cada índice de lote.

## Pendências que se repetem (resolver de uma vez)

- **15 itens FIXACAO** cujo `.md` consta APROVADO mas está incompleto (marcas `[COSTURA]`, sem Mapa nem Para fixar):
  devolver como CORRECAO. Os autores não podiam tocar no texto.
- **5 outros rascunhos:** `calc-formulas-referencias` (regra de LaTeX lê `$A$1`; `excel-formulas-referencias`, fora da
  fila, acusa o mesmo), `artigos-usos-especiais` e `oracoes-relativas` (cobertura baixa por não reaproveitar textos da
  fonte), `simetrias` e `geometria-analitica-circunferencia` (inéditas acima de 25% por falta de questões do assunto).
- **Validador:** regra de LaTeX, dupla seta tratada como emoji, contagem de candidatas de outros assuntos no limite de
  inéditas.
- **Classificação do banco:** trechos com muitas candidatas de outro assunto (ex.: `matematica/c02/s01`,
  `informatica/c01/s01`).

## Qualidade: o que a revisão precisa assumir

- Nenhuma frente fez de forma completa as três leituras integrais pedidas.
- A conferência em fonte oficial foi parcial, muitas vezes por trecho de busca ou resumo automático.
- Para atingir tamanho e cobertura mínimos, várias frentes acrescentaram texto e exemplos: procurar enchimento.
- Muitas seções ficaram perto do piso da faixa de tamanho, e 10 de Windows ficaram abaixo dela.
- Diagramas e figuras não foram renderizados.

Sugestão de ordem de leitura: seções de importância ALTA; Windows e Hardware; dados numéricos de Química; seções que
atingiram a cobertura no limite.
