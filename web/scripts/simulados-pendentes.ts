// Redações de simulado à espera de correção → pacotes para o corretor. SÓ LEITURA.
//
//   npx tsx scripts/simulados-pendentes.ts [--remoto]
//
// Grava um pacote por redação em pipeline/.cache/redacoes/pendentes/<id>.json (fora do git), sem nome, e-mail ou CPF:
// tema, textos motivadores, comando, critérios do edital e o texto em linhas numeradas. Inclui as provas cujo tempo
// acabou sem entrega (o simulados-corrigir.ts as encerra antes de gravar a nota).
import "dotenv/config";
import { mkdirSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { essayHash, simuladoEndsAt, SUBMIT_GRACE_SECONDS } from "../src/lib/simulado/close";
import { addBusinessHours, fmtDeadline } from "../src/lib/simulado/deadline";
import { wrapEssay } from "../src/lib/simulado/essay-lines";
import { examConfig } from "../src/lib/simulado/score";
import { DONE_DIR, openDb, PENDING_DIR } from "./lib/redacoes";

const remote = process.argv.includes("--remoto");
const db = openDb(remote);

(async () => {
  const essays = await db.simuladoEssay.findMany({
    where: { correctedAt: null, simulado: { status: { in: ["EM_CORRECAO", "EM_ANDAMENTO"] } } },
    include: { prompt: true, simulado: { include: { session: { select: { startedAt: true, limitSeconds: true, finishedAt: true } } } } },
  });
  const now = new Date();
  const pending = essays.flatMap((e) => {
    const { simulado } = e;
    const ends = simuladoEndsAt(simulado.session);
    const open = simulado.status === "EM_ANDAMENTO";
    if (open && now.getTime() < ends.getTime() + SUBMIT_GRACE_SECONDS * 1000) return []; // ainda fazendo a prova
    const lines = wrapEssay(e.text);
    if (!lines.length) return []; // folha em branco: o encerramento já dá zero
    return [{ essay: e, lines, due: simulado.dueAt ?? addBusinessHours(ends) }];
  });
  pending.sort((a, b) => a.due.getTime() - b.due.getTime());

  mkdirSync(PENDING_DIR, { recursive: true });
  mkdirSync(DONE_DIR, { recursive: true });
  for (const f of readdirSync(PENDING_DIR)) if (f.endsWith(".json")) rmSync(join(PENDING_DIR, f));

  for (const { essay, lines, due } of pending) {
    const config = examConfig(essay.simulado.contest);
    const rule = config.essay!;
    writeFileSync(
      join(PENDING_DIR, `${essay.simuladoId}.json`),
      JSON.stringify(
        {
          simuladoId: essay.simuladoId,
          textHash: essayHash(essay.text),
          estilo: rule.style,
          prova: config.title,
          prazo: due.toISOString(),
          tema: { titulo: essay.prompt.title, textosMotivadores: essay.prompt.motivatingTexts, comando: essay.prompt.command },
          criterios: rule.criteria,
          notaMaxima: rule.maxScore,
          notaMinima: rule.minScore,
          minLinhas: rule.minLines,
          maxLinhas: rule.maxLines,
          linhas: lines.map((texto, i) => ({ n: i + 1, texto })),
          arquivoDeSaida: join(DONE_DIR, `${essay.simuladoId}.json`),
        },
        null,
        2,
      ),
      "utf8",
    );
    console.log(`${essay.simuladoId}  ${config.title}  ${lines.length} linhas  prazo ${fmtDeadline(due)}${due < now ? "  ATRASADA" : ""}`);
  }
  console.log(`\n${pending.length} redação(ões) pendente(s) em ${remote ? "PRODUÇÃO" : "banco local"}. Pacotes em ${PENDING_DIR}`);
})()
  .catch((e) => {
    console.error(e);
    process.exitCode = 1;
  })
  .finally(() => db.$disconnect());
