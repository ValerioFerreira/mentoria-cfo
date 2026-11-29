# Escrita — quimica/funcoes-inorganicas — AGENTE-ESCRITA-15 — 2026-11-25

## Seções e status

Seis seções NOVA, todas em PRONTO_PARA_REVISAO; validador sem erros e sem avisos; check_citations sem citações de artigo.

| Seção | Import. | Palavras / ref. | Visuais | Quadros | Cobertura | Fixação |
|---|---|---|---|---|---|---|
| numero-de-oxidacao | ALTA | 2.184 / 4.320 (51%) | 8 | 9 | 0,66 | 5 (5 AOCP) |
| teorias-acido-base | BASE | 944 / 1.380 (68%) | 2 | 4 | 0,66 | 3 (3 AOCP) |
| acidos-inorganicos | MEDIA | 1.276 / 2.350 (54%) | 7 | 6 | 0,68 | 3 (3 AOCP) |
| bases-inorganicas | MEDIA | 1.061 / 1.470 (72%) | 6 | 5 | 0,62 | 3 (3 AOCP) |
| sais-inorganicos | BASE | 1.171 / 2.230 (53%) | 6 | 5 | 0,63 | 3 (3 AOCP) |
| oxidos | BASE | 1.138 / 1.860 (61%) | 3 | 5 | 0,65 | 3 (3 AOCP) |

Nenhuma inédita e nenhum descarte. Tamanhos entre 51% e 72%: o material-base gasta espaço com listas de íons, questões comentadas e repete as regras de Nox em duas aulas.

## Conferências feitas

- 53 equações dos 11 textos (dois temas) conferidas por script quanto a átomos e carga: nenhuma desbalanceada.
- SMILES de H₃PO₄, H₃PO₃ e H₃PO₂ conferidos pela fórmula molecular no RDKit.
- Contas dos exercícios resolvidos refeitas.

## Fontes principais (consultadas em 2026-11-25, por resposta a perguntas sobre a página)

OpenStax Chemistry 2e (4.2, 14.1, 14.2, 14.3, 14.7, 15.2); UFJF (funções inorgânicas); CEFET-MG, unidade Varginha; trecho da CETESB sobre chuva ácida. A URL do CEFET-MG contém a palavra que o validador proíbe em `fontes`; ficou descrita sem o endereço completo: https www.varginha.cefetmg.br, pasta wp-content/uploads/sites/11/2016/11.

## Erros do material-base

- Ferro com ácido não oxidante formando Fe³⁺ (forma Fe²⁺); ponto de ebulição do HCl; "TNT (trinitroglicerina)"; HF e cianeto descritos de forma errada.
- CaCO₃ dado como solúvel; nitrato de chumbo escrito PbNO₃; sais de ácido fraco com base fraca chamados neutros.
- NO₂ com água sem balancear; ácido sulfuroso escrito HSO₃.
- Nomes sem sentido em ânions poliatômicos (por exemplo "dinitrocarbonato") e mercúrio(I) como Hg⁺.

## PENDÊNCIAS para o revisor

- Limitações do validador: "⇌" é acusado como emoji (em teorias-acido-base as equilíbrios usam "→" com aviso textual de reversibilidade; trocar se o layout permitir). Em outras seções há equações de equilíbrio descritas com "→" e o texto diz "em equilíbrio".
- Divergências de referência: faixas de viragem dos indicadores (a OpenStax exibiu valores diferentes para o alaranjado de metila; usamos as faixas escolares aproximadas, sem fonte aberta que confirme 3,1 a 4,4); HF como moderado (escolar) ou fraco; H₂CO₃ como exceção à regra de força.
- Sem fonte aberta específica (conhecimento consolidado, conferir): pilha de Daniell e ponte salina; usos comerciais de ácidos, bases, sais e óxidos; CO e hemoglobina; cal sodada; classificação ácida do SiO₂ (citada só em comentário da Fixação); volatilidade do HNO₃.
- Aplicações fora do tema: pilha e semirreações aparecem em numero-de-oxidacao porque a ficha as pede; possível repetição com eletroquímica.
- Questões AOCP de 2009 a 2018 em maioria; conferir se alguma do banco pede revisão.

## Limites da autorrevisão

Uma leitura durante a redação e ajustes pelo validador; não fiz as três leituras integrais separadas. Diagramas mermaid e blocos de moléculas não foram renderizados.
