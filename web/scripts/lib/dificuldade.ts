// Dificuldade das questões (Question.difficulty: 1 fácil · 2 média · 3 difícil): leitura das notas versionadas dos agentes,
// conferência contra o banco e recalibragem pelo acerto real. Briefing: pipeline/briefs/questoes-dificuldade.md.
//
// Formato de content/questoes/dificuldade/<disciplina>/<lote>.json:
//   { "lote": "<disciplina>/<nome>", "autor": "...", "data": "AAAA-MM-DD",
//     "itens": [{ "id": "tec_123", "contentHash": "...", "nivel": 2, "motivo": "até 15 palavras" }],
//     "suspeitas"?: [{ "id": "tec_456", "motivo": "..." }] }
// A nota do agente (e o motivo) fica só no JSON; o banco guarda apenas `difficulty`.
import { createHash } from "node:crypto";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { EXAM_CONFIGS, type SupportedSimuladoContest } from "../../src/lib/simulado-rules";

export const DIFFICULTY_DIR = resolve(__dirname, "..", "..", "..", "content", "questoes", "dificuldade");

/** Ordem de produção (decisão do dono, 08/12/2026): o acervo dos simulados, concurso a concurso. */
export const CONTEST_ORDER: SupportedSimuladoContest[] = [
  "CBMPE_OFICIAL", "CBMPE_SOLDADO", "PCPE_AGENTE", "PMPE_OFICIAL", "PMPE_SOLDADO", "CBMPE_CFOA",
];

/** Respostas (em sessões finalizadas) a partir das quais o acerto real vale mais que a nota do agente. */
export const MIN_RESPOSTAS = 30;

/** Disciplinas da prova do concurso (a língua estrangeira vira inglês e espanhol). */
export function subjectsOf(contest: SupportedSimuladoContest): string[] {
  return EXAM_CONFIGS[contest].subjects.flatMap((s) => (s.subjectId === "FOREIGN_LANG" ? ["lingua-inglesa", "lingua-espanhola"] : [s.subjectId]));
}

export interface HashSource {
  contentHash: string | null;
  support: string | null;
  statement: string;
  options: { label: string; text: string; isCorrect: boolean }[];
}

/**
 * contentHash do importador (texto + gabarito). As inéditas MentorIA não têm um: calcula-se aqui, com o prefixo "calc:",
 * sobre os mesmos dados, para que uma edição do texto ou do gabarito invalide a nota antiga.
 */
export function contentKey(q: HashSource): string {
  if (q.contentHash) return q.contentHash;
  const options = [...q.options].sort((a, b) => a.label.localeCompare(b.label)).map((o) => [o.label, o.text, o.isCorrect]);
  return `calc:${createHash("sha256").update(JSON.stringify([q.support ?? "", q.statement, options])).digest("hex")}`;
}

export type Nivel = 1 | 2 | 3;

export interface DifficultyEntry {
  id: string;
  contentHash: string;
  nivel: Nivel;
  motivo: string;
  autor: string;
  data: string;
  /** arquivo de origem (relativo a content/questoes/dificuldade) */
  arquivo: string;
}

interface DifficultyFile {
  autor?: string;
  data?: string;
  itens?: Partial<DifficultyEntry>[];
}

export const isNivel = (n: unknown): n is Nivel => n === 1 || n === 2 || n === 3;

/** Lê todas as notas. O mesmo id em dois arquivos: vale o último na ordem do nome (reclassificação). */
export function loadDifficulties(filter?: (arquivo: string) => boolean, dir = DIFFICULTY_DIR): { entries: Map<string, DifficultyEntry>; problems: string[] } {
  const entries = new Map<string, DifficultyEntry>();
  const problems: string[] = [];
  if (!existsSync(dir)) return { entries, problems };
  const discs = readdirSync(dir, { withFileTypes: true }).filter((d) => d.isDirectory() && !d.name.startsWith("_"));
  for (const d of discs.sort((a, b) => a.name.localeCompare(b.name))) {
    for (const f of readdirSync(join(dir, d.name)).filter((x) => x.endsWith(".json")).sort()) {
      const arquivo = `${d.name}/${f}`;
      if (filter && !filter(arquivo)) continue;
      let j: DifficultyFile;
      try {
        j = JSON.parse(readFileSync(join(dir, d.name, f), "utf8")) as DifficultyFile;
      } catch (e) {
        problems.push(`${arquivo}: JSON inválido (${(e as Error).message})`);
        continue;
      }
      for (const it of j.itens ?? []) {
        if (!it.id || !it.contentHash || !isNivel(it.nivel)) {
          problems.push(`${arquivo}: entrada incompleta ou nível fora de 1–3 (${it.id ?? "sem id"})`);
          continue;
        }
        entries.set(it.id, {
          id: it.id, contentHash: it.contentHash, nivel: it.nivel, motivo: it.motivo ?? "",
          autor: j.autor ?? "?", data: j.data ?? "?", arquivo,
        });
      }
    }
  }
  return { entries, problems };
}

export type DifficultyVerdict = "gravar" | "igual" | "ausente" | "desatualizado" | "calibrada";

/** Decide o que fazer com a nota do agente. `respostas` ≥ mínimo: o acerto real manda e o agente não sobrescreve. */
export function checkDifficulty(
  entry: Pick<DifficultyEntry, "contentHash" | "nivel">,
  q: { key: string; difficulty: number; multipla: boolean } | undefined,
  respostas = 0,
  minimo = MIN_RESPOSTAS,
): DifficultyVerdict {
  if (!q) return "ausente";
  if (q.key !== entry.contentHash) return "desatualizado";
  if (q.difficulty === entry.nivel) return "igual";
  return q.multipla && respostas >= minimo ? "calibrada" : "gravar";
}

/** Acerto ≥ 75% → fácil; de 45% a menos de 75% → média; abaixo de 45% → difícil. */
export function calibratedLevel(acertos: number, respostas: number): Nivel {
  const pct = (acertos * 100) / respostas;
  return pct >= 75 ? 1 : pct >= 45 ? 2 : 3;
}
