# Relatório de escrita — Informática · Segurança da informação

Autor: AGENTE-ESCRITA-02 · Data: 2026-11-24 · Tema: `informatica/seguranca` (4 itens da fila: 1 FIXACAO e 3 CORRECAO)

## Seções entregues

| Seção | Status | Palavras / referência | Visuais | Quadros | Cobertura | Importância | Validador |
| --- | --- | --- | --- | --- | --- | --- | --- |
| informatica/antimalware | PRONTO_PARA_REVISAO | 5.161 / 7.250 (71%) | 11 | 13 | 0,75 | ALTA (85) | 0 erro, 0 aviso |
| informatica/firewall-proxy | PRONTO_PARA_REVISAO | 6.632 / 9.700 (68%) | 16 | 17 | 0,75 | ALTA | 0 erro, 0 aviso |
| informatica/backup | PRONTO_PARA_REVISAO | 4.804 / 6.490 (74%) | 13 | 13 | 0,69 | ALTA | 0 erro, 0 aviso |
| informatica/controle-acesso-classificacao | só a Fixação (RASCUNHO) | 1.463 / 1.820 (80%) | 4 | 3 | 0,78 | ALTA (78) | **8 erros, 1 aviso** |

`check_citations.py`: 0 artigos inexistentes nas quatro.

## Bloqueio: controle-acesso-classificacao

A fila trata a seção como FIXACAO (aprovada), então o `.md` não foi tocado. Erros sem solução dentro desse tipo de item:

- 7 erros do `.md`: marcas `[COSTURA: ...]` ainda no texto (abertura, objetivos, Mapa e Para fixar ausentes), `objetivo` vazio, nenhum `[!pegadinha]`.
- 1 erro da Fixação: o banco tem 9 candidatas, mas só 2 são do assunto (`tec_389246` e a inédita já existente 133). Com o mínimo de 3 questões, entrou 1 inédita nova (33%, acima dos 25%).

**Pedido ao revisor:** devolver a seção como CORRECAO. No texto, também convém revisar: o quadro `[!resolvido]` trata de hash e cadeia de custódia (fora do assunto); a frase média tem 34 palavras; a classificação em quatro níveis aparece como padrão universal, quando varia por organização (a Lei de Acesso à Informação, por exemplo, usa outros graus).

## Fixação

| Seção | Questões | Banco | Inéditas novas |
| --- | --- | --- | --- |
| antimalware | 8 | 5 AOCP + 3 Inéditas MentorIA do banco | 0 |
| firewall-proxy | 10 | AOCP + Inéditas MentorIA do banco (6 antigas, 4 novas AOCP) | 0 |
| backup | 7 | 6 AOCP + 1 Inédita MentorIA do banco | 0 |
| controle-acesso-classificacao | 3 | 1 AOCP + 1 Inédita MentorIA do banco | 1 |

- antimalware: saíram `tec_3535141`, `tec_2852445` e `tec_3447840` (três perguntas quase iguais sobre nomes de antivírus).
- controle de acesso: não usadas, por serem de outro assunto (hash, assinatura digital, VPN): `tec_1674227`, `tec_2191515` e as inéditas 130, 131, 132, 134 e 264. `tec_389246` tem figura que o comentário dispensa.
- Nenhum gabarito foi considerado errado; nenhuma entrada em `descartes`.
- Nas questões mantidas das Fixações antigas, os comentários só tiveram o prefixo padronizado ("Correta:"/"Errada:") e a frase final com a letra retirada.

## O que foi feito nas correções

- **antimalware:** abertura, objetivos, Mapa e Para fixar para a seção inteira; tipos de ferramenta, cuidados de uso e disco de emergência, pontuação heurística e integridade, modos do antispyware; suavizadas afirmações absolutas (100% e 0% de detecção).
- **firewall-proxy:** mesma costura; ataques internos, funções auxiliares, cuidados com o firewall pessoal, FTP no filtro com estado, proxy como firewall, limites do NGFW e a parte nova "Firewall do Windows: perfis e regras" (as páginas-base do Windows não tinham texto); retirada uma estatística sem fonte.
- **backup:** corrigidos a ligação com autenticidade, o atributo A em ext4, o "último backup de qualquer tipo" e promessas absolutas sobre a nuvem; acrescentados disponibilidade, RAID 1, referências em rotinas mistas e a parte "Backup e restauração no Windows".

As duas partes novas não têm entrada em `blocos`.

## Limites da autorrevisão

Nas seções migradas, revisei o que o parecer e a ficha apontavam e o que acrescentei. **Não fiz as três releituras integrais do texto antigo** nem reconferi cada afirmação dele em fonte oficial. Há nele vocabulário rebuscado ("disseca", "erradicar") e exemplos policiais repetitivos que não reescrevi.

## Fontes oficiais principais

CERT.br, Cartilha de Segurança para Internet 4.0 (seções 7.7 e 7.8, lidas por trechos de busca); Microsoft Learn (Windows Firewall e regras); Suporte Microsoft (recuperação no Windows e Ambiente de Recuperação). As fontes antigas sem consulta nesta rodada (Stallings) foram retiradas.

## Material-base: erros e desatualizações

- O caminho de backup do Windows 11 por "Atualização e Segurança" é o do Windows 10; no 11 é Configurações > Contas > Backup do Windows.
- A definição do backup diferencial oscila entre "desde o último completo" e "desde o último completo ou incremental"; a seção ensina as duas, com a condição de cada uma.
- A tabela de nomes do Defender é simplificada; o firewall hoje aparece como "Firewall do Windows" ou "Microsoft Defender Firewall".

## Dúvidas para o revisor (sobreposições)

- antimalware traz *keylogger*, *screenlogger*, *sniffer* e *sandbox*, que tocam as seções de malwares do tema.
- backup tem uma parte de nuvem que toca `informatica/armazenamento-nuvem`.
- firewall-proxy compara proxy e VPN, assunto de `informatica/extranet-vpn`.

## Tempo e uso

Cerca de 50 chamadas de ferramenta, 6 consultas na web, sem subagentes.

## Próximo tema da fila

Microsoft Excel (`informatica/excel`, 7 itens). Não reservado: interrompo por causa do erro sem solução acima.
