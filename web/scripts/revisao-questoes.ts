// Exporta (somente leitura) as questões aprovadas das disciplinas pedidas para a revisão semanal de concurso cujo edital não
// está no acervo de seções (CFO PM, 19/12/2026): pipeline/revisao_semanal.py usa para a incidência e para o leitor-teste dos
// temas escritos a partir de resumos e leis.  npx tsx scripts/revisao-questoes.ts <disciplina> [...]
// Saída: pipeline/.cache/revisao/questoes/<disciplina>.json
import "dotenv/config";
import { mkdirSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient } from "../src/generated/prisma/client";

const OUT = resolve(__dirname, "..", "..", "pipeline", ".cache", "revisao", "questoes");
const db = new PrismaClient({ adapter: new PrismaPg({ connectionString: process.env.DATABASE_URL || "" }) });

async function main() {
  const subjects = process.argv.slice(2).filter((a) => !a.startsWith("--"));
  if (!subjects.length) throw new Error("informe as disciplinas");
  mkdirSync(OUT, { recursive: true });
  for (const s of subjects) {
    const qs = await db.question.findMany({
      where: { segmentId: { startsWith: `${s}/` }, status: "APPROVED" },
      include: { options: { orderBy: { label: "asc" } } },
      orderBy: { id: "asc" },
    });
    const rows = qs.map((q) => ({
      id: q.id, trecho: q.segmentId, status: q.status, tipo: q.kind, banca: q.banca, ano: q.ano, assunto: q.tecAssunto ?? q.topic,
      temFigura: /\/q-img\//.test(q.statement + (q.support ?? "") + q.options.map((o) => o.text).join(" ")),
      textoBase: q.support, enunciado: q.statement,
      alternativas: q.options.map((o) => ({ letra: o.label, texto: o.text })),
      gabarito: q.kind === "CERTO_ERRADO" ? (q.options.find((o) => o.isCorrect)?.text.trim().toUpperCase().startsWith("C") ? "C" : "E") : q.options.find((o) => o.isCorrect)?.label,
    }));
    writeFileSync(resolve(OUT, `${s}.json`), JSON.stringify(rows, null, 1));
    console.log(`${s}: ${rows.length}`);
  }
}
main().finally(() => db.$disconnect());
