// Recalibra Question.difficulty pelo acerto real dos alunos.
//
//   npx tsx scripts/questoes-dificuldade-recalibrar.ts [--remoto] [--aplicar] [--confirmo-producao] [--minimo 30]
//
// Entram as questões de múltipla escolha com ao menos N respostas marcadas em sessões finalizadas (em branco não conta):
// acerto ≥ 75% → 1 (fácil), de 45% a menos de 75% → 2 (média), abaixo de 45% → 3 (difícil). Certo/Errado fica de fora
// (o chute vale 50% e distorce as faixas). Lista as divergências com a nota do agente (content/questoes/dificuldade).
// Padrão: SIMULAÇÃO. Produção: mais de 300 questões exigem backup íntegro de menos de 24 h e --confirmo-producao.
// Relatório: web/reports/dificuldade-recalibragem-<destino>-<data>.json.
import "dotenv/config";
import { MIN_RESPOSTAS, calibratedLevel, loadDifficulties } from "./lib/dificuldade";
import { answerStats, openDb, writeDifficulty, writeReport } from "./lib/dificuldade-db";

const args = process.argv.slice(2);
const remote = args.includes("--remoto");
const apply = args.includes("--aplicar");
const confirmed = args.includes("--confirmo-producao");
const minimo = args.includes("--minimo") ? Number(args[args.indexOf("--minimo") + 1]) : MIN_RESPOSTAS;
if (!Number.isInteger(minimo) || minimo < 1) throw new Error("--minimo deve ser um inteiro positivo");

const db = openDb(remote);

(async () => {
  const stats = await answerStats(db);
  const ids = [...stats].filter(([, s]) => s.respostas >= minimo).map(([id]) => id);
  const { entries } = loadDifficulties();
  const questions: { id: string; difficulty: number; subjectId: string }[] = [];
  for (let i = 0; i < ids.length; i += 1000) {
    questions.push(...(await db.question.findMany({ where: { id: { in: ids.slice(i, i + 1000) }, kind: "MULTIPLA_ESCOLHA" }, select: { id: true, difficulty: true, subjectId: true } })));
  }
  const rows = questions.map((q) => {
    const s = stats.get(q.id)!;
    return {
      id: q.id, disciplina: q.subjectId, respostas: s.respostas, acerto: Math.round((s.acertos * 1000) / s.respostas) / 10,
      banco: q.difficulty, agente: entries.get(q.id)?.nivel ?? null, calibrada: calibratedLevel(s.acertos, s.respostas),
    };
  });
  const toWrite = rows.filter((r) => r.calibrada !== r.banco).map((r) => ({ id: r.id, nivel: r.calibrada }));
  const divergencias = rows.filter((r) => r.agente !== null && r.agente !== r.calibrada).sort((a, b) => b.respostas - a.respostas);
  const report = {
    destino: remote ? "remoto" : "local",
    modo: apply ? "aplicar" : "simulação",
    geradoEm: new Date().toISOString(),
    minimo,
    comRespostasBastantes: rows.length,
    mudariam: toWrite.length,
    divergemDoAgente: divergencias.length,
    gravados: 0,
    divergencias,
    questoes: rows,
  };
  if (apply && toWrite.length) {
    const n = await writeDifficulty(db, toWrite, { remote, confirmed });
    if (n === null) process.exitCode = 2;
    else report.gravados = n;
  }
  const out = writeReport("dificuldade-recalibragem", remote, report);
  for (const d of divergencias.slice(0, 20)) console.log(`${d.id} (${d.disciplina}): agente ${d.agente} → acerto ${d.acerto}% em ${d.respostas} respostas = ${d.calibrada}`);
  console.log(JSON.stringify({ ...report, divergencias: undefined, questoes: undefined, relatorio: out }));
  await db.$disconnect();
})().catch(async (e) => {
  console.error(e);
  await db.$disconnect();
  process.exitCode = 1;
});
