// Auditoria (somente leitura) dos planos gravados contra a divisão de disciplinas do edital.
//   npx tsx scripts/planos-edital-auditoria.ts            # banco local (web/.env)
//   npx tsx scripts/planos-edital-auditoria.ts --remoto   # produção (web/.env.remote: REMOTE_DATABASE_URL)
// Mostra, por concurso e status, quantos planos há e, nos concursos indicados em --concursos (padrão: Soldado CBMPE e
// combo CBMPE), as disciplinas de cada plano, o que ele tem de disciplina fora do edital e o que falta do edital.
import "dotenv/config";
import { readFileSync, existsSync } from "node:fs";
import { resolve } from "node:path";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient } from "../src/generated/prisma/client";

function url(): string {
  if (!process.argv.includes("--remoto")) return process.env.DATABASE_URL || "";
  const f = resolve(__dirname, "..", ".env.remote");
  if (!existsSync(f)) throw new Error("web/.env.remote não existe");
  const m = readFileSync(f, "utf8").match(/^\s*REMOTE_DATABASE_URL\s*=\s*"?([^"\r\n]+)"?/m);
  if (!m) throw new Error("REMOTE_DATABASE_URL ausente em web/.env.remote");
  return m[1];
}

const db = new PrismaClient({
  adapter: new PrismaPg({ connectionString: url().replace(/([?&])pgbouncer=true(&|$)/, (_, a, b) => (b ? a : "")) }),
});

// Disciplinas da prova objetiva pelos editais de 29/09/2026 (DOE-PE, tabelas 10.1 e 10.2), com o nº de questões.
const EDITAL: Record<string, Record<string, number>> = {
  CBMPE_SOLDADO: {
    "lingua-portuguesa": 10, informatica: 5, matematica: 10, "raciocinio-logico": 5,
    fisica: 5, biologia: 5,
    "direito-constitucional": 10, atualidades: 5, "historia-pe": 5,
  },
  CBMPE_OFICIAL: {
    "lingua-portuguesa": 5, "lingua-estrangeira": 5, informatica: 5, estatistica: 5,
    matematica: 5, fisica: 5, quimica: 5, biologia: 5,
    "direito-constitucional": 8, "direito-administrativo": 7, "legislacoes-pe": 10, "direito-penal-militar": 5,
  },
};
const lang = (s: string) => (s === "lingua-inglesa" || s === "lingua-espanhola" ? "lingua-estrangeira" : s);

async function main() {
  const wanted = (process.argv.find((a) => a.startsWith("--concursos="))?.split("=")[1] ?? "CBMPE_SOLDADO,CBMPE_COMBO").split(",");
  const counts = await db.$queryRawUnsafe<{ contest: string | null; status: string; n: bigint }[]>(
    `SELECT contest::text AS contest, status::text AS status, count(*) AS n FROM "Plan" GROUP BY 1, 2 ORDER BY 1, 2`,
  );
  console.log("Planos por concurso e status:");
  for (const r of counts) console.log(`  ${(r.contest ?? "(nulo = CBMPE_OFICIAL)").padEnd(24)} ${r.status.padEnd(18)} ${r.n}`);

  const plans = await db.plan.findMany({
    where: { contest: { in: wanted as never[] }, status: { in: ["ACTIVE", "PENDING_ANALYSIS"] } },
    select: {
      id: true, status: true, contest: true, createdAt: true, startDate: true, examDate: true, params: true,
      user: { select: { email: true } },
      subjects: { select: { subjectId: true } },
    },
    orderBy: { createdAt: "asc" },
  });
  for (const p of plans) {
    const subj = p.subjects.map((s) => s.subjectId).sort();
    const acts = await db.$queryRawUnsafe<{ subject: string; type: string; n: bigint; done: bigint; minutes: bigint }[]>(
      `SELECT "subjectId" AS subject, type::text AS type, count(*) AS n, count(*) FILTER (WHERE status = 'DONE') AS done, sum("plannedMinutes") AS minutes
         FROM "Activity" WHERE "planId" = $1 GROUP BY 1, 2 ORDER BY 1, 2`,
      p.id,
    );
    const bySubject = new Map<string, { n: number; done: number; min: number }>();
    for (const a of acts) {
      const cur = bySubject.get(a.subject) ?? { n: 0, done: 0, min: 0 };
      cur.n += Number(a.n); cur.done += Number(a.done); cur.min += Number(a.minutes);
      bySubject.set(a.subject, cur);
    }
    const params = (p.params ?? {}) as { request?: { combo?: { priority?: string } }; hoursPerWeek?: number; H?: number };
    const members = p.contest === "CBMPE_COMBO" ? ["CBMPE_OFICIAL", "CBMPE_SOLDADO"] : [p.contest!];
    const editalSubjects = new Set(members.flatMap((m) => Object.keys(EDITAL[m] ?? {})));
    const soldado = EDITAL.CBMPE_SOLDADO;
    const foraDoSoldado = subj.filter((s) => p.contest === "CBMPE_SOLDADO" && !(lang(s) in soldado));
    const faltamSoldado = Object.keys(soldado).filter((s) => !subj.some((x) => lang(x) === s));
    console.log(`\n${p.contest} · ${p.status} · plano ${p.id} · aluno ${p.user.email.replace(/^(.).*(@.*)$/, "$1***$2")} · criado ${p.createdAt.toISOString().slice(0, 10)} · início ${p.startDate.toISOString().slice(0, 10)} · prova ${p.examDate.toISOString().slice(0, 10)}${params.request?.combo?.priority ? ` · prioridade ${params.request.combo.priority}` : ""}`);
    console.log(`  disciplinas do plano: ${subj.join(", ")}`);
    if (p.contest === "CBMPE_SOLDADO") {
      console.log(`  fora do edital do Soldado: ${foraDoSoldado.join(", ") || "—"}`);
      console.log(`  do edital do Soldado e ausentes no plano: ${faltamSoldado.join(", ") || "—"}`);
    } else {
      console.log(`  do edital do Soldado e ausentes no plano: ${faltamSoldado.join(", ") || "—"} (no combo, Matemática/Física só entram se escolhidas)`);
      console.log(`  disciplinas fora do edital dos dois concursos: ${subj.filter((s) => !editalSubjects.has(lang(s))).join(", ") || "—"}`);
    }
    console.log("  atividades por disciplina (feitas/total, minutos planejados):");
    for (const [s, v] of [...bySubject].sort()) console.log(`    ${s.padEnd(26)} ${String(v.done).padStart(3)}/${String(v.n).padEnd(4)} ${v.min} min`);
  }
}

main().finally(() => db.$disconnect());
