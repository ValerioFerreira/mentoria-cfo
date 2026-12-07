// Verificação diária dos planejamentos: lê as solicitações de plano (por padrão, as em análise = PENDING_ANALYSIS), confere cada uma,
// uma a uma, contra o que o aluno pediu e contra as regras do ciclo Teoria → Revisão → Fixação → Questões, e gera um relatório com o
// veredito LIBERAR / BLOQUEAR e os motivos. SOMENTE LEITURA, a menos que --apply seja informado.
//
//   npx tsx scripts/verify-plans.ts                       # banco local (web/.env), planos em análise
//   npx tsx scripts/verify-plans.ts --remoto              # produção (web/.env.remote: REMOTE_DATABASE_URL), somente leitura
//   npx tsx scripts/verify-plans.ts --remoto --apply      # ativa só os aprovados e grava o relatório de cada plano em params.check
//   opções: --status PENDING_ANALYSIS|ACTIVE|ALL   --plan <id>   --out <pasta> (padrão: web/reports)
//   --apply --liberar-todos: ativa também os bloqueados (aprovação automática, 07/12/2026), marcando params.check.autoReleasedDespiteBlock
//
// Plano com erro NÃO é ativado (continua em análise, bloqueado), salvo com --liberar-todos; o motivo vai no relatório (e em params.check com --apply).
// A conferência é a mesma da aprovação automática do site (src/lib/plan/verify-saved.ts).
import "dotenv/config";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient } from "../src/generated/prisma/client";
import { dayIndexOf, diffDays } from "../src/lib/planner/dates";
import { loadCatalog, loadSegments } from "../src/lib/planner/fixtures";
import { checkRecord, findSavedPlans, importanceLoader, loadSummarySet, verifySavedPlan } from "../src/lib/plan/verify-saved";

const args = process.argv.slice(2);
const flag = (n: string) => args.includes(n);
const opt = (n: string, d?: string) => (args.includes(n) ? args[args.indexOf(n) + 1] : d);

function dbUrl(): string {
  if (!flag("--remoto")) return process.env.DATABASE_URL || "";
  const f = resolve(__dirname, "..", ".env.remote");
  if (!existsSync(f)) throw new Error("web/.env.remote não existe");
  const m = readFileSync(f, "utf8").match(/^\s*REMOTE_DATABASE_URL\s*=\s*"?([^"\r\n]+)"?/m);
  if (!m) throw new Error("REMOTE_DATABASE_URL ausente em web/.env.remote");
  return m[1];
}
const db = new PrismaClient({ adapter: new PrismaPg({ connectionString: dbUrl().replace(/([?&])pgbouncer=true(&|$)/, (_, a, b) => (b ? a : "")) }) });

const ymd = (d: Date) => d.toISOString().slice(0, 10);

async function main() {
  const status = opt("--status", "PENDING_ANALYSIS")!;
  const planId = opt("--plan");
  const where = planId ? { id: planId } : status === "ALL" ? { status: { in: ["PENDING_ANALYSIS", "ACTIVE"] as ("PENDING_ANALYSIS" | "ACTIVE")[] } } : { status: status as "PENDING_ANALYSIS" | "ACTIVE" };
  const plans = await findSavedPlans(db, where);
  const ctx = { catalog: loadCatalog(), segments: loadSegments(), summaries: await loadSummarySet(db) };
  const importanceOf = importanceLoader(db);

  const lines: string[] = [];
  const results: { id: string; email: string; verdict: string; errors: number; warnings: number }[] = [];
  let released = 0;
  for (const p of plans) {
    const contest = p.contest ?? "CBMPE_OFICIAL";
    const params = (p.params as Record<string, unknown>) ?? {};
    const startDate = ymd(p.startDate);
    const { report, request } = await verifySavedPlan(db, p, ctx, importanceOf);

    results.push({ id: p.id, email: p.user.email, verdict: report.verdict, errors: report.errors.length, warnings: report.warnings.length });
    lines.push(`## ${report.verdict === "LIBERAR" ? "✅ LIBERAR" : "⛔ BLOQUEAR"} — ${p.user.name ?? p.user.email} <${p.user.email}>`);
    lines.push(`Plano \`${p.id}\` · v${p.version} · ${p.status} · ${contest} · criado em ${ymd(p.createdAt)} · prova ${ymd(p.examDate)} (${diffDays(startDate, ymd(p.examDate)) } dias após o início; dia da semana ${dayIndexOf(ymd(p.examDate))})`);
    lines.push(`Pedido: ${request.hoursPerWeek} h/semana · ${request.subjects.length} disciplinas · Turbo ${request.turbo ? "sim" : "não"} · aulas marcadas ${Object.keys(request.known ?? {}).length} · aulas excluídas ${(request.excludedAulas ?? []).length}`);
    lines.push(`Números: ${Object.entries(report.stats).map(([k, v]) => `${k}=${v}`).join(" · ")}`);
    if (report.errors.length) {
      lines.push("", "**Erros (bloqueiam o plano):**");
      const grouped = new Map<string, string[]>();
      for (const e of report.errors) grouped.set(e.code, [...(grouped.get(e.code) ?? []), `${e.message}${e.where ? ` [${e.where}]` : ""}`]);
      for (const [code, msgs] of grouped) lines.push(`- \`${code}\` ×${msgs.length}: ${msgs[0]}${msgs.length > 1 ? ` (+${msgs.length - 1} ocorrências)` : ""}`);
    }
    if (report.warnings.length) {
      lines.push("", "Avisos:");
      for (const w of report.warnings) lines.push(`- \`${w.code}\`: ${w.message}`);
    }
    lines.push("");

    if (flag("--apply")) {
      const ok = report.verdict === "LIBERAR";
      const activate = p.status === "PENDING_ANALYSIS" && (ok || flag("--liberar-todos"));
      const check = checkRecord(report, activate && !ok ? { autoReleasedDespiteBlock: true } : {});
      await db.plan.update({ where: { id: p.id }, data: { params: { ...params, check } as object, ...(activate ? { status: "ACTIVE" as const } : {}) } });
      if (activate) released++;
    }
  }

  const total = results.length;
  const ok = results.filter((r) => r.verdict === "LIBERAR").length;
  const head = [
    `# Verificação de planejamentos — ${new Date().toLocaleString("pt-BR", { timeZone: "America/Recife" })}`,
    `Banco: ${flag("--remoto") ? "PRODUÇÃO (remoto)" : "local"} · filtro: ${planId ?? status} · modo: ${flag("--apply") ? "APLICAR (ativa os aprovados)" : "somente leitura"}`,
    `**${total} plano(s): ${ok} para liberar, ${total - ok} bloqueado(s).**${flag("--apply") ? ` Ativados agora: ${released}.` : ""}`,
    "",
    "| Plano | Aluno | Veredito | Erros | Avisos |",
    "| --- | --- | --- | --- | --- |",
    ...results.map((r) => `| \`${r.id}\` | ${r.email} | ${r.verdict} | ${r.errors} | ${r.warnings} |`),
    "",
  ];
  const out = [...head, ...lines].join("\n");
  const dir = resolve(opt("--out", resolve(__dirname, "..", "reports"))!);
  mkdirSync(dir, { recursive: true });
  const file = resolve(dir, `verificacao-${new Date().toISOString().slice(0, 10)}${flag("--remoto") ? "-remoto" : ""}.md`);
  writeFileSync(file, out, "utf8");
  console.log(out);
  console.log(`\nRelatório salvo em ${file}`);
  process.exitCode = total - ok > 0 ? 2 : 0; // código 2 = há plano bloqueado (útil para automação)
}

main().finally(() => db.$disconnect());
