// Aplicador da dificuldade: content/questoes/dificuldade/<disciplina>/<lote>.json → Question.difficulty.
// É o ÚNICO caminho que grava a nota dos agentes (a recalibragem pelo acerto real é questoes-dificuldade-recalibrar.ts).
//
//   npx tsx scripts/questoes-dificuldade.ts [--remoto] [--aplicar] [--confirmo-producao] [--so <disciplina|disciplina/lote.json>]
//
// Padrão: SIMULAÇÃO. Grava só quando o contentHash confere com a questão do banco. Questão de múltipla escolha com 30 ou
// mais respostas em sessões finalizadas fica como está ("calibrada": o acerto real vale mais que a nota do agente).
// Produção (--remoto): mais de 300 questões exigem backup íntegro de menos de 24 h e --confirmo-producao.
// Relatório: web/reports/dificuldade-<destino>-<data>.json.
import "dotenv/config";
import { checkDifficulty, contentKey, loadDifficulties, type DifficultyVerdict } from "./lib/dificuldade";
import { answerStats, openDb, writeDifficulty, writeReport } from "./lib/dificuldade-db";

const args = process.argv.slice(2);
const remote = args.includes("--remoto");
const apply = args.includes("--aplicar");
const confirmed = args.includes("--confirmo-producao");
const only = args.includes("--so") ? args[args.indexOf("--so") + 1] : null;
if (args.includes("--so") && !only) throw new Error("--so exige <disciplina> ou <disciplina/lote.json>");

const db = openDb(remote);

(async () => {
  const filter = only ? (arquivo: string) => arquivo === only || arquivo.startsWith(`${only.replace(/\/$/, "")}/`) : undefined;
  const { entries, problems } = loadDifficulties(filter);
  const ids = [...entries.keys()];
  const current = new Map<string, { key: string; difficulty: number; multipla: boolean }>();
  for (let i = 0; i < ids.length; i += 1000) {
    for (const q of await db.question.findMany({
      where: { id: { in: ids.slice(i, i + 1000) } },
      select: { id: true, difficulty: true, kind: true, contentHash: true, support: true, statement: true, options: { select: { label: true, text: true, isCorrect: true } } },
    })) current.set(q.id, { key: contentKey(q), difficulty: q.difficulty, multipla: q.kind === "MULTIPLA_ESCOLHA" });
  }
  const stats = await answerStats(db);
  const counts: Record<DifficultyVerdict, number> = { gravar: 0, igual: 0, ausente: 0, desatualizado: 0, calibrada: 0 };
  const toWrite: { id: string; nivel: number }[] = [];
  const issues: { id: string; status: DifficultyVerdict; arquivo: string }[] = [];
  const niveis = { 1: 0, 2: 0, 3: 0 };
  for (const e of entries.values()) {
    const v = checkDifficulty(e, current.get(e.id), stats.get(e.id)?.respostas ?? 0);
    counts[v]++;
    niveis[e.nivel]++;
    if (v === "gravar") toWrite.push({ id: e.id, nivel: e.nivel });
    else if (v !== "igual") issues.push({ id: e.id, status: v, arquivo: e.arquivo });
  }
  const report = {
    destino: remote ? "remoto" : "local",
    modo: apply ? "aplicar" : "simulação",
    geradoEm: new Date().toISOString(),
    arquivos: only ?? "todos",
    notas: entries.size,
    niveisDasNotas: niveis,
    ...counts,
    gravados: 0,
    problemasNosArquivos: problems,
    naoGravados: issues,
  };
  if (apply && toWrite.length) {
    const n = await writeDifficulty(db, toWrite, { remote, confirmed });
    if (n === null) process.exitCode = 2;
    else report.gravados = n;
  }
  const out = writeReport("dificuldade", remote, report);
  const { naoGravados, problemasNosArquivos, ...head } = report;
  console.log(JSON.stringify({ ...head, naoGravados: naoGravados.length, problemasNosArquivos: problemasNosArquivos.length, relatorio: out }));
  await db.$disconnect();
})().catch(async (e) => {
  console.error(e);
  await db.$disconnect();
  process.exitCode = 1;
});
