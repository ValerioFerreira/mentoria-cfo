---
name: corrigir-redacoes
description: Corrige as redações pendentes dos simulados do MentorIA e libera os resultados. Use quando o dono pedir "/corrigir-redacoes", "corrija as redações pendentes" ou "veja se há redação para corrigir".
---

# Corrigir as redações dos simulados

Prazo prometido ao aluno: 72 horas úteis. O destino padrão é a **produção** (é onde os alunos escrevem); use o banco local só se o dono falar em teste.

1. **Listar** (só leitura), em `web/`:
   ```bash
   npx tsx scripts/simulados-pendentes.ts --remoto
   ```
   Sem pendências, diga isso e pare.

2. **Corrigir**: um subagente `corretor-redacao` por redação, no máximo 5 ao mesmo tempo, começando pelo prazo mais próximo. No pedido, passe só o caminho do pacote (`pipeline/.cache/redacoes/pendentes/<id>.json`). Chamar esta skill já é o pedido de usar os subagentes.

3. **Conferir** (na raiz):
   ```bash
   pipeline/.venv/Scripts/python pipeline/redacoes/validate_correcao.py --todas
   ```
   Leia você mesmo as notas zero, as notas abaixo do mínimo e uma outra correção qualquer contra o texto. Discordando, peça revisão ao mesmo agente.

4. **Simular a gravação** (em `web/`):
   ```bash
   npx tsx --conditions=react-server scripts/simulados-corrigir.ts --remoto
   ```
   Mostre ao dono quantas serão liberadas, as notas e as dúvidas, e **espere o OK**.

5. **Gravar e liberar** (só depois do OK):
   ```bash
   npx tsx --conditions=react-server scripts/simulados-corrigir.ts --remoto --aplicar --confirmo-producao
   ```

6. **Relatar**: corrigidas, atrasadas, e-mails que não saíram.

Pacotes e correções ficam em `pipeline/.cache/redacoes/` (fora do git) e não têm nome, e-mail ou CPF. Não copie textos de alunos para arquivos versionados.
