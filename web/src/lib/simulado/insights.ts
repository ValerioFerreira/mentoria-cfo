// O que reforçar depois de um simulado (funções puras). É só um retorno ao aluno: não altera o planejamento.

export interface InsightRow {
  subjectId: string;
  /** chave do assunto em `Blueprint.topics` */
  topicKey: string;
  /** 1 fácil, 2 média, 3 difícil */
  difficulty: number;
  correct: boolean;
  blank: boolean;
  flagged: boolean;
}

export interface TopicInfo {
  subjectId: string;
  title: string;
  /** questões esperadas do assunto na prova */
  weight: number;
}

export interface TopicInsight {
  key: string;
  subjectId: string;
  title: string;
  wrong: number;
  total: number;
  /** valor do filtro de assunto do treino (id do item do edital ou "outros") */
  practiceTopic: string;
}

/** peso mínimo, para um assunto sem incidência medida ainda aparecer quando foi errado */
const MIN_WEIGHT = 0.1;

/** Assuntos a reforçar: erros × quanto o assunto pesa na prova. */
export function topicsToReinforce(rows: InsightRow[], topics: Record<string, TopicInfo>, limit = 8): TopicInsight[] {
  const tally = new Map<string, { wrong: number; total: number }>();
  for (const r of rows) {
    const t = tally.get(r.topicKey) ?? { wrong: 0, total: 0 };
    t.total++;
    if (!r.correct) t.wrong++;
    tally.set(r.topicKey, t);
  }
  return [...tally]
    .flatMap(([key, t]) => {
      const info = topics[key];
      if (!info || t.wrong === 0) return [];
      const priority = t.wrong * Math.max(info.weight, MIN_WEIGHT);
      const practiceTopic = key.endsWith(":outros") ? "outros" : key;
      return [{ priority, rate: t.wrong / t.total, insight: { key, subjectId: info.subjectId, title: info.title, ...t, practiceTopic } }];
    })
    .sort((a, b) => b.priority - a.priority || b.rate - a.rate || a.insight.key.localeCompare(b.insight.key))
    .slice(0, limit)
    .map((x) => x.insight);
}

export interface DifficultyInsight {
  levels: { level: 1 | 2 | 3; name: string; correct: number; total: number }[];
  message: string | null;
}

/** Acerto por dificuldade. null quando a prova não teve níveis diferentes (questões ainda sem classificação). */
export function byDifficulty(rows: InsightRow[]): DifficultyInsight | null {
  const names = { 1: "Fáceis", 2: "Médias", 3: "Difíceis" } as const;
  const levels = ([1, 2, 3] as const).map((level) => {
    const mine = rows.filter((r) => r.difficulty === level);
    return { level, name: names[level], correct: mine.filter((r) => r.correct).length, total: mine.length };
  });
  if (levels.filter((l) => l.total > 0).length < 2) return null;
  const rate = (l: { correct: number; total: number }) => (l.total ? l.correct / l.total : null);
  const [easy, , hard] = levels;
  const easyRate = easy.total >= 5 ? rate(easy) : null;
  const hardRate = hard.total >= 5 ? rate(hard) : null;
  const message =
    easyRate !== null && easyRate < 0.7
      ? "Muitos erros nas fáceis: firme a base antes de avançar."
      : easyRate !== null && hardRate !== null && hardRate < 0.5
        ? "A base está firme. O ganho agora está nas difíceis."
        : null;
  return { levels: levels.filter((l) => l.total > 0), message };
}

export interface BlankInsight {
  blank: number;
  /** marcadas para revisar e entregues sem resposta */
  flaggedBlank: number;
}

export function blanks(rows: InsightRow[]): BlankInsight {
  return { blank: rows.filter((r) => r.blank).length, flaggedBlank: rows.filter((r) => r.blank && r.flagged).length };
}

/** Critérios da redação em que mais se perdeu, do maior prejuízo para o menor. */
export function essayLosses(criteria: { id: string; nota: number; max: number }[]): { id: string; lost: number; max: number }[] {
  return criteria
    .map((c) => ({ id: c.id, lost: Math.round((c.max - c.nota) * 100) / 100, max: c.max }))
    .filter((c) => c.lost > 0)
    .sort((a, b) => b.lost / b.max - a.lost / a.max);
}
