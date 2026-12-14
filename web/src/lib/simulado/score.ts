// Nota do simulado pelas regras do edital do concurso simulado (blocos do edital, nunca o bloco global da disciplina).
import { EXAM_CONFIGS, type SupportedSimuladoContest } from "@/lib/simulado-rules";

export type ForeignLang = "lingua-inglesa" | "lingua-espanhola";
export type Block = "I" | "II" | "III";

export const FOREIGN_NAMES: Record<ForeignLang, string> = { "lingua-inglesa": "Língua Inglesa", "lingua-espanhola": "Língua Espanhola" };
const isForeign = (id: string): id is ForeignLang => id in FOREIGN_NAMES;

export function examConfig(contest: string | null | undefined) {
  return EXAM_CONFIGS[contest as SupportedSimuladoContest] ?? EXAM_CONFIGS.CBMPE_OFICIAL;
}

/** Disciplinas da prova na ordem do edital, com a língua estrangeira escolhida no lugar do marcador. */
export function examSubjects(contest: string, foreignLang: ForeignLang) {
  return examConfig(contest).subjects.map((s) =>
    s.subjectId === "FOREIGN_LANG" ? { ...s, subjectId: foreignLang as string, name: FOREIGN_NAMES[foreignLang] } : s,
  );
}

export function hasForeignLanguage(contest: string): boolean {
  return examConfig(contest).subjects.some((s) => s.subjectId === "FOREIGN_LANG");
}

export function examSubject(contest: string, subjectId: string): { name: string; block: Block } | null {
  const rule = examConfig(contest).subjects.find((s) => s.subjectId === subjectId || (s.subjectId === "FOREIGN_LANG" && isForeign(subjectId)));
  if (!rule) return null;
  return { name: rule.subjectId === "FOREIGN_LANG" && isForeign(subjectId) ? FOREIGN_NAMES[subjectId] : rule.name, block: rule.block };
}

/** Cebraspe (edital PCPE, item 9.8.5): NPD = NC − 6 × NE ÷ TL, nunca negativa. */
export function cebraspeEssayScore(nc: number, errors: number, linesWritten: number): number {
  if (linesWritten <= 0) return 0;
  return Math.max(0, Math.round((nc - (6 * errors) / linesWritten) * 100) / 100);
}

export interface ScoreRow {
  subjectId: string;
  correct: boolean;
}

export interface SubjectScore { subjectId: string; name: string; block: Block; correct: number; total: number }
export interface BlockScore { block: Block; name: string; correct: number; total: number; min: number; passed: boolean }

export interface SimuladoScore {
  correct: number;
  total: number;
  percent: number;
  minCorrect: number;
  totalPassed: boolean;
  blocks: BlockScore[];
  subjects: SubjectScore[];
  /** disciplinas zeradas (só reprova quando o edital exige não zerar) */
  zeroed: string[];
  noZeroRequired: boolean;
  objectivePassed: boolean;
  essay: { score: number | null; max: number; min: number; passed: boolean | null } | null;
  /** objetiva + redação; null enquanto a redação não foi corrigida */
  finalScore: number | null;
  finalMax: number;
  passed: boolean | null;
}

export function scoreSimulado(contest: string, rows: ScoreRow[], essayScore?: number | null): SimuladoScore {
  const config = examConfig(contest);
  const subjects = new Map<string, SubjectScore>();
  for (const r of rows) {
    const meta = examSubject(contest, r.subjectId) ?? { name: r.subjectId, block: "I" as Block };
    const s = subjects.get(r.subjectId) ?? { subjectId: r.subjectId, name: meta.name, block: meta.block, correct: 0, total: 0 };
    s.total++;
    if (r.correct) s.correct++;
    subjects.set(r.subjectId, s);
  }
  const list = [...subjects.values()];
  const blocks: BlockScore[] = (["I", "II", "III"] as const).flatMap((block) => {
    const rule = config.blocks[block];
    if (!rule) return [];
    const mine = list.filter((s) => s.block === block);
    const correct = mine.reduce((n, s) => n + s.correct, 0);
    return [{ block, name: rule.name, correct, total: mine.reduce((n, s) => n + s.total, 0), min: rule.minQuestions, passed: correct >= rule.minQuestions }];
  });
  const correct = rows.filter((r) => r.correct).length;
  const total = rows.length;
  const minCorrect = Math.ceil((config.minPercentTotal / 100) * total);
  const zeroed = list.filter((s) => s.correct === 0).map((s) => s.name);
  const totalPassed = correct >= minCorrect;
  const objectivePassed = totalPassed && blocks.every((b) => b.passed) && (!config.noZeroInAnyArea || zeroed.length === 0);

  const rule = config.essay;
  const essay = rule
    ? { score: essayScore ?? null, max: rule.maxScore, min: rule.minScore, passed: essayScore == null ? null : essayScore >= rule.minScore }
    : null;
  const pending = !!essay && essay.score === null;
  return {
    correct,
    total,
    percent: total ? Math.round((correct / total) * 100) : 0,
    minCorrect,
    totalPassed,
    blocks,
    subjects: list,
    zeroed,
    noZeroRequired: config.noZeroInAnyArea,
    objectivePassed,
    essay,
    finalScore: pending ? null : Math.round((correct + (essay?.score ?? 0)) * 100) / 100,
    finalMax: total + (rule?.maxScore ?? 0),
    passed: pending ? null : objectivePassed && (essay?.passed ?? true),
  };
}
