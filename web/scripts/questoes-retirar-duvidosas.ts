// Axioma de 26/11/2026 (dono): questão com dúvida sobre o gabarito ou o enunciado sai do sistema.
//   npx tsx scripts/questoes-retirar-duvidosas.ts [--remoto] [--aplicar] [--confirmo-producao] [--sem-sinalizadas]
// Lê content/questoes/retiradas-duvida.json (gerado por pipeline/questoes/duvidosas.py) e põe status RETIRED com
// classifiedBy MANUAL (o importador preserva). Também retira as questões FLAGGED (denunciadas, em análise), salvo
// com --sem-sinalizadas. Categoria "figura": só sai se a questão não tiver imagem no banco (figura de fato ausente).
// Padrão = simulação. Nunca apaga questão nem resposta: o histórico dos alunos fica; cadernos já sorteados seguem com ela.
// Produção (--remoto --aplicar) exige backup íntegro de menos de 24 h (npx tsx scripts/questoes-backup.ts --remoto)
// e --confirmo-producao. Reversão: npx tsx scripts/questoes-restore.ts <backup> --remoto --aplicar --confirmo-producao.
import "dotenv/config";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient } from "../src/generated/prisma/client";

const args = process.argv.slice(2);
const remote = args.includes("--remoto");
const apply = args.includes("--aplicar");
const confirmed = args.includes("--confirmo-producao");
const withFlagged = !args.includes("--sem-sinalizadas");
const BACKUP_MAX_H = 24;

function remoteUrl(): string {
  const f = resolve(__dirname, "..", ".env.remote");
  if (!existsSync(f)) throw new Error("web/.env.remote não existe");
  const m = readFileSync(f, "utf8").match(/^\s*REMOTE_DATABASE_URL\s*=\s*"?([^"\r\n]+)"?/m);
  if (!m) throw new Error("REMOTE_DATABASE_URL ausente em web/.env.remote");
  return m[1];
}
const url = (remote ? remoteUrl() : process.env.DATABASE_URL || "").replace(/([?&])pgbouncer=true(&|$)/, (_, a, b) => (b ? a : ""));
if (!url) throw new Error("DATABASE_URL vazio");
const db = new PrismaClient({ adapter: new PrismaPg({ connectionString: url }) });

function recentRemoteBackup(): string | null {
  const dir = resolve(__dirname, "..", "..", "backups");
  if (!existsSync(dir)) return null;
  const last = readdirSync(dir).filter((d) => d.startsWith("questoes-remoto-")).sort().pop();
  if (!last) return null;
  const man = join(dir, last, "manifest.json");
  if (!existsSync(man) || (Date.now() - statSync(man).mtimeMs) / 3_600_000 > BACKUP_MAX_H) return null;
  try {
    execFileSync("npx", ["tsx", "scripts/questoes-backup.ts", "--verificar", join(dir, last)], { cwd: resolve(__dirname, ".."), stdio: "pipe", shell: process.platform === "win32" });
  } catch {
    return null;
  }
  return join(dir, last);
}

interface Item {
  id: string;
  categoria: "conteudo" | "figura";
  motivos: { origem: string; motivo: string }[];
}

async function main() {
  const listFile = resolve(__dirname, "..", "..", "content", "questoes", "retiradas-duvida.json");
  const items: Item[] = JSON.parse(readFileSync(listFile, "utf8")).questoes;
  const ids = items.map((x) => x.id);
  const rows = await db.question.findMany({
    where: { id: { in: ids } },
    select: { id: true, status: true, statement: true, support: true, options: { select: { text: true } } },
  });
  const byId = new Map(rows.map((r) => [r.id, r]));
  const hasImage = (r: (typeof rows)[number]) => [r.statement, r.support ?? "", ...r.options.map((o) => o.text)].some((t) => t.includes("/q-img/"));

  const toRetire: { id: string; motivo: string; antes: string }[] = [];
  const keptFigure: string[] = [];
  const absent: string[] = [];
  let already = 0;
  for (const it of items) {
    const r = byId.get(it.id);
    if (!r) {
      absent.push(it.id);
      continue;
    }
    if (it.categoria === "figura" && hasImage(r)) {
      keptFigure.push(it.id);
      continue;
    }
    if (r.status === "RETIRED") {
      already++;
      continue;
    }
    toRetire.push({ id: it.id, motivo: it.motivos[0]?.motivo ?? "", antes: r.status });
  }
  if (withFlagged) {
    const flagged = await db.question.findMany({ where: { status: "FLAGGED", id: { notIn: toRetire.map((x) => x.id) } }, select: { id: true } });
    for (const f of flagged) toRetire.push({ id: f.id, motivo: "Sinalizada (denúncia em análise)", antes: "FLAGGED" });
  }

  // impacto nos alunos (só informativo)
  const retireIds = toRetire.map((x) => x.id);
  const answers = retireIds.length ? await db.quizAnswer.count({ where: { questionId: { in: retireIds } } }) : 0;
  const open = retireIds.length ? await db.quizAnswer.count({ where: { questionId: { in: retireIds }, session: { finishedAt: null } } }) : 0;
  const byStatus: Record<string, number> = {};
  for (const x of toRetire) byStatus[x.antes] = (byStatus[x.antes] ?? 0) + 1;

  console.log(`destino: ${remote ? "PRODUÇÃO" : "local"} · ${apply ? "APLICAR" : "simulação"}`);
  console.log(`lista: ${items.length} · ausentes do banco: ${absent.length} · já retiradas: ${already} · figura presente (ficam): ${keptFigure.length}`);
  console.log(`a retirar: ${toRetire.length} (antes: ${JSON.stringify(byStatus)}) · respostas de alunos nelas: ${answers} (em caderno aberto: ${open})`);

  if (apply && toRetire.length) {
    if (remote) {
      const backup = recentRemoteBackup();
      if (!backup || !confirmed) {
        throw new Error(`Produção: exige backup íntegro de menos de ${BACKUP_MAX_H} h (npx tsx scripts/questoes-backup.ts --remoto) e --confirmo-producao. Backup: ${backup ?? "nenhum válido"}.`);
      }
      console.log(`backup válido: ${backup}`);
    }
    for (let i = 0; i < retireIds.length; i += 500) {
      await db.question.updateMany({ where: { id: { in: retireIds.slice(i, i + 500) } }, data: { status: "RETIRED", classifiedBy: "MANUAL" } });
    }
    console.log(`retiradas: ${retireIds.length}`);
  }
  const outDir = resolve(__dirname, "..", "reports");
  mkdirSync(outDir, { recursive: true });
  const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 15);
  const out = join(outDir, `retirar-duvidosas-${remote ? "remoto" : "local"}-${stamp}.json`);
  writeFileSync(out, JSON.stringify({ aplicado: apply, remoto: remote, toRetire, keptFigure, absent, already, answers, open }, null, 1));
  console.log(`relatório: ${out}`);
}

main()
  .catch((e) => {
    console.error(e instanceof Error ? e.message : e);
    process.exitCode = 1;
  })
  .finally(() => db.$disconnect());
