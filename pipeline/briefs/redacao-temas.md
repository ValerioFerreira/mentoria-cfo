# Temas de redação dos simulados — briefing para quem escreve

Os temas alimentam os **simulados semanais** dos concursos que têm redação. Cada simulado sorteia um tema que o aluno ainda não fez, e um agente corretor devolve a correção em até 72 h úteis.

**Decisão do dono (08/12/2026): os temas são inéditos, escritos por agente e revisados por ele antes de entrar.** Todo tema novo nasce `DRAFT`. Só o dono passa um tema para `APPROVED`.

## Arquivos

| Arquivo | Estilo | Concursos |
|---|---|---|
| `content/redacao/temas/aocp-dissertacao.json` | `AOCP_DISSERTACAO` | CBMPE Oficial e Soldado, PMPE Oficial e Soldado |
| `content/redacao/temas/cebraspe-redacao.json` | `CEBRASPE_REDACAO` | PCPE Agente |

O CFOA não tem redação. `content/redacao/temas/REVISAO.md` é a lista de conferência do dono: todo tema novo entra nela.

## Esquema

```json
{
  "estilo": "AOCP_DISSERTACAO",
  "temas": [
    {
      "id": "aocp-slug-do-tema",
      "titulo": "O tema, em uma frase",
      "eixo": "Meio ambiente",
      "textosMotivadores": [
        { "texto": "…", "fonte": "Texto autoral MentorIA" }
      ],
      "comando": "…",
      "status": "DRAFT"
    }
  ]
}
```

- `id`: minúsculas, números e hífen, com o prefixo do estilo (`aocp-` ou `cebraspe-`). É único nos dois arquivos e **não muda depois de publicado** (o sistema usa o id para saber o que o aluno já fez).
- `eixo`: um destes dez, escrito exatamente assim: `Segurança pública`, `Defesa civil e desastres`, `Meio ambiente`, `Saúde`, `Cidadania`, `Tecnologia`, `Educação`, `Mobilidade`, `Violência contra a mulher`, `Juventude`.
- `textosMotivadores`: de 1 a 3, cada um com **até 120 palavras** e `fonte` preenchida.
- `comando`: uma linha de texto, sem Markdown.
- `status`: `DRAFT`, `APPROVED` ou `RETIRED`. Tema que não serve mais vira `RETIRED`; não apague.
- Texto puro em todos os campos (sem negrito, listas ou links).

## Formato de cada banca

### AOCP (item 12 do edital)

O edital pede uma **dissertação** a partir de um tema proposto, baseado em um ou mais textos ou fragmentos, com **no mínimo 15 e no máximo 20 linhas**. A correção olha o tema, a estrutura dissertativo-argumentativa e a modalidade gramatical. Fugir do tema ou do tipo textual zera a prova.

- 1 a 3 textos motivadores curtos.
- Um tema que se defende em 15 a 20 linhas: uma tese e dois argumentos. Evite temas que peçam três ou quatro assuntos.
- Comando-padrão:

> Com base nos textos motivadores e em seus conhecimentos, redija um texto dissertativo-argumentativo, em norma-padrão da língua portuguesa, com no mínimo 15 e no máximo 20 linhas, sobre o tema: “TÍTULO”.

### Cebraspe — PCPE Agente (item 9.1 do edital)

O edital pede **redação sobre tema relevante e atual na área de segurança pública, em até 30 linhas**. A correção separa conteúdo (domínio do tema) e modalidade escrita.

- **Todo tema é de segurança pública.** O `eixo` indica o recorte (tecnologia, juventude, meio ambiente…).
- 1 a 3 textos de apoio.
- Comando-padrão, com **três aspectos obrigatórios** numerados na mesma linha:

> Considerando que os textos anteriores têm caráter unicamente motivador, redija um texto dissertativo, com até 30 linhas, acerca do seguinte tema: “TÍTULO”. Ao elaborar seu texto, aborde, necessariamente, os seguintes aspectos: (1) …; (2) …; (3) ….

Os aspectos devem ser corrigíveis (causa, efeito, medida, papel de uma instituição) e não podem exigir que o candidato decore número.

## Originalidade

- Os textos motivadores são **autorais**. Nada copiado ou parafraseado de perto de reportagem, livro, prova anterior ou material de cursinho.
- Não leia nada de `docs/` além dos editais (`edital-cfo.pdf`, `pmpe.pdf`, `edital-pcpe.pdf`).
- Não repita tema de prova já aplicada nem de lista de "temas prováveis".
- `fonte` de texto autoral: exatamente `Texto autoral MentorIA`.

## Dados e citações

- Número, percentual, ranking ou citação **só com fonte oficial verificável**: IBGE, Anuário Brasileiro de Segurança Pública, Atlas da Violência (Ipea/FBSP), ministérios e demais órgãos oficiais, legislação no Planalto.
- **Abra a fonte e confirme o número nela.** Memória, rede social, blog e resumo de busca não valem. Se não conseguir confirmar, escreva o texto sem o número.
- `fonte` traz a referência completa com ano: autor ou órgão, título, ano (e artigo, no caso de lei). O validador exige o ano.
- Texto autoral **não leva número** (percentual, "milhões", "mil"). O validador avisa.
- Diga o que o número mede. "Registros" não são "pessoas"; "estelionato" não é só "golpe pela internet".
- Lei: confira a redação vigente no texto compilado. Transcrição entre aspas é literal.
- Anote em `REVISAO.md` o endereço consultado, o trecho que confirma o dado e a ressalva, se houver.

## Neutralidade

Valem as regras de `pipeline/briefs/neutralidade.md`:

- Nada de concurso, cargo, carreira ou nome de banca no título, nos textos ou no comando ("como futuro soldado", "para a PMPE", "no padrão AOCP").
- Não coloque o candidato no lugar de um profissional ("você, bombeiro…"). Sem exemplos de quartel e patentes.
- **Sem posição partidária** e sem pedir defesa de um lado de disputa eleitoral ou religiosa. O tema permite mais de uma linha de argumentação.
- Sem nomes de pessoas, vítimas ou casos reais. Sem descrição gráfica de violência.
- Evite tema que dependa de fato recente ainda em andamento: o banco precisa valer por meses.

## Variedade

- No AOCP, distribua os temas pelos dez eixos; nenhum eixo deve passar de um quinto do arquivo.
- No Cebraspe, varie o recorte da segurança pública.
- Antes de escrever, leia os títulos dos dois arquivos. Dois temas que aceitam a mesma redação são um tema só.

## Conferência

```powershell
pipeline/.venv/Scripts/python pipeline/redacoes/validate_temas.py
```

Zero erros para entregar. Leia os avisos. Depois, acrescente os temas ao `REVISAO.md`.
