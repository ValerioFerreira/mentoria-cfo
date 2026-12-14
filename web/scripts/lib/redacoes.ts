// Comum aos scripts do corretor de redações (simulados-pendentes.ts e simulados-corrigir.ts).
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient } from "../../src/generated/prisma/client";

export const ROOT = resolve(__dirname, "..", "..", "..");
export const CACHE = resolve(ROOT, "pipeline", ".cache", "redacoes");
export const PENDING_DIR = resolve(CACHE, "pendentes");
export const DONE_DIR = resolve(CACHE, "corrigidas");

function remoteUrl(): string {
  const f = resolve(__dirname, "..", "..", ".env.remote");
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
