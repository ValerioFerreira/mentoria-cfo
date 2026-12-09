// Refaz um plano gravado nas regras e no edital atuais (regeneratePlanForUser), com correção de disciplinas e da data
// da prova. Padrão: SIMULAÇÃO (monta o plano e mostra o resumo, sem gravar).
//   npx tsx --conditions=react-server scripts/planos-refazer.ts --plano <id> [--tirar a,b] [--incluir c,d] [--nivel 0]
//       [--prova AAAA-MM-DD] [--remoto] [--aplicar [--confirmo-producao]] [--com-progresso]
// --incluir: disciplinas novas, no nível de --nivel (padrão 0 = iniciante, o do assistente sem respostas) e sem anamnese.
// O plano anterior é arquivado (histórico de tempo e cadernos preservado) e o novo nasce ativo. Recusa plano com
// atividade concluída, salvo --com-progresso. Na produção exige --confirmo-producao.
// Depois: npx tsx scripts/verify-plans.ts [--remoto] --plan <novo id>
import "dotenv/config";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import type { Level } from "../src/lib/planner/types";

const args = process.argv.slice(2);
const flag = (n: string) => args.includes(n);
const opt = (n: string) => (args.includes(n) ? args[args.indexOf(n) + 1] : undefined);
const list = (n: string) => (opt(n) ?? "").split(",").map((s) => s.trim()).filter(Boolean);

function remoteUrl(): string {
  const f = resolve(__dirname, "..", ".env.remote");
  if (!existsSync(f)) throw new Error("web/.env.remote não existe");
  const m = readFileSync(f, "utf8").match(/^\s*REMOTE_DATABASE_URL\s*=\s*"?([^"\r\n]+)"?/m);
  if (!m) throw new Error("REMOTE_DATABASE_URL ausente em web/.env.remote");
  return m[1];
}

async function main() {
  const planId = opt("--plano");
  if (!planId) throw new Error("informe --plano <id>");
  const remoto = flag("--remoto");
  const aplicar = flag("--aplicar");
  if (remoto && aplicar && !flag("--confirmo-producao")) throw new Error("gravação na produção exige --confirmo-producao");
  const prova = opt("--prova");
  if (prova && !/^\d{4}-\d{2}-\d{2}$/.test(prova)) throw new Error("--prova no formato AAAA-MM-DD");
  const nivel = Number(opt("--nivel") ?? 0);
  if (![0, 1, 2, 3].includes(nivel)) throw new Error("--nivel entre 0 e 3");
  if (remoto) process.env.DATABASE_URL = remoteUrl(); // antes de carregar @/lib/db

  const { db } = await import("../src/lib/db");
  const { regeneratePlanForUser } = await import("../src/lib/plan/regenerate");

  const plan = await db.plan.findUnique({
    where: { id: planId },
    include: { subjects: true, user: { select: { email: true } } },
  });
  if (!plan) throw new Error(`plano ${planId} não existe`);
  const done = await db.activity.count({ where: { planId: plan.id, status: "DONE" } });
  const mail = plan.user.email.replace(/^(.).*(@.*)$/, "$1***$2");
  console.log(`${remoto ? "PRODUÇÃO" : "local"} · plano ${plan.id} · ${mail} · ${plan.contest} · ${plan.status} · v${plan.version} · prova ${plan.examDate.toISOString().slice(0, 10)} · concluídas ${done}`);
  console.log(`  disciplinas atuais: ${plan.subjects.map((s) => `${s.subjectId}(${s.level})`).join(", ")}`);
  if (!["ACTIVE", "PENDING_ANALYSIS"].includes(plan.status)) throw new Error("o plano não está ativo nem em análise");
  if (done > 0 && !flag("--com-progresso")) throw new Error("o plano tem atividade concluída: use --com-progresso para refazer mesmo assim");

  const editSubjects = { remove: list("--tirar"), add: list("--incluir").map((id) => ({ id, level: nivel as Level })) };
  const options = { editSubjects, ...(prova ? { examDate: prova } : {}) };

  const sim = await regeneratePlanForUser(plan.id, { ...options, dryRun: true });
  if (!sim.success || !sim.preview) throw new Error(sim.message);
  const { input, result } = sim.preview;
  const acts = result.weeks.flatMap((w) => w.activities);
  console.log(`  novo plano: ${input.subjects.map((s) => `${s.id}(${s.level})`).join(", ")}`);
  console.log(`  início ${result.params.firstStudyDate} · prova ${result.params.examDate} · ${result.params.hoursPerWeek} h/sem · Turbo ${result.params.turbo ? "sim" : "não"} · ${result.weeks.length} semanas · ${acts.length} atividades`);
  console.log(`  cobertura do edital ${(result.coverage.edital * 100).toFixed(0)}% · das escolhidas ${(result.coverage.selected * 100).toFixed(0)}%`);
  for (const c of result.coverage.contests ?? []) console.log(`    ${c.contest}: ${(c.edital * 100).toFixed(0)}% do edital`);
  for (const s of result.coverage.subjects) {
    const mine = acts.filter((a) => a.subjectId === s.subjectId);
    console.log(`    ${s.subjectId.padEnd(26)} ${String(mine.length).padStart(4)} ativ. ${String(mine.reduce((t, a) => t + a.minutes, 0)).padStart(6)} min  cobertura ${(s.coverage * 100).toFixed(0)}%`);
  }
  for (const w of result.warnings ?? []) console.log(`  aviso: ${w}`);

  if (!aplicar) {
    console.log("SIMULAÇÃO: nada gravado (use --aplicar).");
    return;
  }
  const r = await regeneratePlanForUser(plan.id, options);
  if (!r.success) throw new Error(r.message);
  console.log(`GRAVADO: plano novo ${r.planId} (v${r.version}); o anterior foi arquivado.`);
}

main()
  .then(() => process.exit(0))
  .catch((e) => {
    console.error("ERRO:", e instanceof Error ? e.message : e);
    process.exit(1);
  });
