// Grava as correções de redação e libera os resultados. É o ÚNICO caminho que grava nota de redação.
//
//   npx tsx --conditions=react-server scripts/simulados-corrigir.ts [--remoto] [--aplicar] [--confirmo-producao] [--sem-email]
//
// Padrão: SIMULAÇÃO. Lê pipeline/.cache/redacoes/corrigidas/*.json, confere cada uma com o validador
// (pipeline/redacoes/validate_correcao.py) e com o texto do banco. Com --aplicar: encerra as provas vencidas, grava a
// nota e a correção, libera o resultado e avisa o aluno por e-mail. Produção exige --confirmo-producao.
import "dotenv/config";
import { execFileSync } from "node:child_process";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { sendSimuladoCorrectedEmail } from "../src/lib/email";
import { closeExpiredSimulados, essayHash } from "../src/lib/simulado/close";
import type { EssayCorrection } from "../src/lib/simulado/correction";
import { DONE_DIR, openDb, ROOT } from "./lib/redacoes";

const args = process.argv.slice(2);
const remote = args.includes("--remoto");
const apply = args.includes("--aplicar");
const noEmail = args.includes("--sem-email");
const CORRECTOR = "corretor-redacao v1";

if (remote && apply && !args.includes("--confirmo-producao")) {
  console.error("Gravar na produção exige --confirmo-producao.");
  process.exit(1);
}

const site = remote
  ? (process.env.SITE_URL || "https://www.missaomentoria.com.br").replace(/\/$/, "")
  : (process.env.APP_URL || "http://localhost:3000").replace(/\/$/, "");

function validate(file: string): string | null {
  const python = join(ROOT, "pipeline", ".venv", process.platform === "win32" ? "Scripts/python.exe" : "bin/python");
  try {
    execFileSync(python, [join(ROOT, "pipeline", "redacoes", "validate_correcao.py"), file], {
      stdio: "pipe",
      env: { ...process.env, PYTHONIOENCODING: "utf-8" },
    });
    return null;
  } catch (e) {
    const out = (e as { stdout?: Buffer }).stdout?.toString("utf8").trim();
    return out || String(e);
  }
}

const db = openDb(remote);

(async () => {
  const files = existsSync(DONE_DIR) ? readdirSync(DONE_DIR).filter((f) => f.endsWith(".json")) : [];
  if (apply) {
    const closed = await closeExpiredSimulados(db);
    if (closed) console.log(`${closed} prova(s) vencida(s) encerrada(s).`);
  }

  let written = 0;
  let ready = 0;
  for (const name of files) {
    const file = join(DONE_DIR, name);
    const id = name.replace(/\.json$/, "");
    const essay = await db.simuladoEssay.findUnique({
      where: { simuladoId: id },
      include: { simulado: { include: { user: { select: { email: true, name: true } } } } },
    });
    if (!essay) {
      console.log(`${id}: não existe neste banco`);
      continue;
    }
    if (essay.correctedAt) {
      console.log(`${id}: já corrigida (${essay.score}/${essay.maxScore})`);
      continue;
    }
    const problem = validate(file);
    if (problem) {
      console.log(`${id}: INVÁLIDA\n${problem}`);
      process.exitCode = 1;
      continue;
    }
    const { simuladoId, textHash, ...correction } = JSON.parse(readFileSync(file, "utf8")) as EssayCorrection & { simuladoId: string; textHash: string };
    if (simuladoId !== id || textHash !== essayHash(essay.text)) {
      console.log(`${id}: o texto do banco não é o que foi corrigido (rode simulados-pendentes.ts de novo)`);
      process.exitCode = 1;
      continue;
    }
    ready++;
    console.log(`${id}: nota ${correction.nota}/${essay.maxScore}${apply ? "" : " (simulação)"}`);
    if (!apply) continue;
    if (essay.simulado.status !== "EM_CORRECAO") {
      console.log(`${id}: a prova ainda não foi encerrada; nada gravado`);
      continue;
    }
    const now = new Date();
    await db.$transaction([
      db.simuladoEssay.update({
        where: { id: essay.id },
        data: { score: correction.nota ?? 0, correction: correction as object, correctedAt: now, correctorVersion: CORRECTOR },
      }),
      db.simulado.update({ where: { id }, data: { status: "CORRIGIDO", releasedAt: now } }),
    ]);
    written++;
    if (noEmail) continue;
    const { user } = essay.simulado;
    const sent = await sendSimuladoCorrectedEmail({ to: user.email, name: user.name, resultUrl: `${site}/simulados/resultado/${id}` });
    if (!sent.success) console.log(`${id}: resultado liberado, mas o e-mail NÃO foi enviado`);
  }
  console.log(
    `\n${files.length} arquivo(s) · ${ready} pronta(s) · ${written} gravada(s) em ${remote ? "PRODUÇÃO" : "banco local"}${apply ? "" : " · nada foi gravado (use --aplicar)"}`,
  );
})()
  .catch((e) => {
    console.error(e);
    process.exitCode = 1;
  })
  .finally(() => db.$disconnect());
