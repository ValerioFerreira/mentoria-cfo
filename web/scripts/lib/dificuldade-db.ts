// Parte comum dos scripts de dificuldade que fala com o banco: URL (local ou remoto), backup recente para gravação em
// massa na produção, contagem de respostas e a gravação de Question.difficulty (e de nada mais).
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient, type Prisma } from "../../src/generated/prisma/client";

const WEB = resolve(__dirname, "..", "..");
export const MASS = 300;
export const BACKUP_MAX_H = 24;

function remoteUrl(): string {
  const f = join(WEB, ".env.remote");
  if (!existsSync(f)) throw new Error("web/.env.remote não existe");
  const m = readFileSync(f, "utf8").match(/^\s*REMOTE_DATABASE_URL\s*=\s*"?([^"\r\n]+)"?/m);
  if (!m) throw new Error("REMOTE_DATABASE_URL ausente em web/.env.remote");
  return m[1];
}

export function openDb(remote: boolean): PrismaClient {
  const url = (remote ? remoteUrl() : process.env.DATABASE_URL || "").replace(/([?&])pgbouncer=true(&|$)/, (_, a, b) => (b ? a : ""));
  if (!url) throw new Error("DATABASE_URL vazio");
  return new PrismaClient({ adapter: new PrismaPg({ connectionString: url }) });
}

/** Backup remoto mais recente: íntegro (questoes-backup.ts --verificar) e com menos de 24 h. */
function recentRemoteBackup(): string | null {
  const dir = resolve(WEB, "..", "backups");
  if (!existsSync(dir)) return null;
  const last = readdirSync(dir).filter((d) => d.startsWith("questoes-remoto-")).sort().pop();
  if (!last) return null;
  const man = join(dir, last, "manifest.json");
  if (!existsSync(man) || (Date.now() - statSync(man).mtimeMs) / 3_600_000 > BACKUP_MAX_H) return null;
  try {
    execFileSync("npx", ["tsx", "scripts/questoes-backup.ts", "--verificar", join(dir, last)], { cwd: WEB, stdio: "pipe", shell: process.platform === "win32" });
  } catch {
    return null;
  }
  return join(dir, last);
}

/** Respostas marcadas (não em branco) de cada questão em sessões finalizadas. */
export async function answerStats(db: PrismaClient | Prisma.TransactionClient): Promise<Map<string, { respostas: number; acertos: number }>> {
  const rows = await db.$queryRawUnsafe<{ id: string; respostas: number; acertos: number }[]>(
    `SELECT a."questionId" AS id, count(*)::int AS respostas, (count(*) FILTER (WHERE a."isCorrect"))::int AS acertos
       FROM "QuizAnswer" a JOIN "QuizSession" s ON s."id" = a."sessionId"
      WHERE s."finishedAt" IS NOT NULL AND a."chosenLabel" IS NOT NULL
      GROUP BY a."questionId"`,
  );
  return new Map(rows.map((r) => [r.id, { respostas: r.respostas, acertos: r.acertos }]));
}

/**
 * Grava Question.difficulty. Na produção, mais de 300 linhas exigem backup íntegro de menos de 24 h e --confirmo-producao.
 * Devolve o número de linhas gravadas, ou null se a gravação foi recusada.
 */
export async function writeDifficulty(
  db: PrismaClient,
  rows: { id: string; nivel: number }[],
  { remote, confirmed }: { remote: boolean; confirmed: boolean },
): Promise<number | null> {
  if (remote && rows.length > MASS) {
    const backup = recentRemoteBackup();
    if (!backup || !confirmed) {
      console.error(
        `Gravação em massa na produção (${rows.length} questões > ${MASS}): exige backup íntegro de menos de ${BACKUP_MAX_H} h ` +
          `(npx tsx scripts/questoes-backup.ts --remoto) e --confirmo-producao. Backup encontrado: ${backup ?? "nenhum válido"}.`,
      );
      return null;
    }
    console.log(`backup remoto válido: ${backup} (reversão: npx tsx scripts/questoes-restore.ts ${backup} --remoto --aplicar --confirmo-producao)`);
  }
  let done = 0;
  for (let i = 0; i < rows.length; i += 500) {
    const block = rows.slice(i, i + 500);
    done += await db.$executeRawUnsafe(
      `UPDATE "Question" q SET "difficulty" = d.n FROM unnest($1::text[], $2::int[]) AS d(id, n) WHERE q."id" = d.id`,
      block.map((r) => r.id),
      block.map((r) => r.nivel),
    );
  }
  return done;
}

/** Grava o relatório em web/reports/<prefixo>-<destino>-<data>.json e devolve o caminho. */
export function writeReport(prefix: string, remote: boolean, report: unknown): string {
  const dir = join(WEB, "reports");
  mkdirSync(dir, { recursive: true });
  const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 15);
  const out = join(dir, `${prefix}-${remote ? "remoto" : "local"}-${stamp}.json`);
  writeFileSync(out, JSON.stringify(report, null, 1));
  return out;
}
