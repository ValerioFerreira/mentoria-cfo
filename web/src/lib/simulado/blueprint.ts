// Montagem da prova (funções puras): quantas questões por assunto do edital e por dificuldade, e quais.
import { rng } from "@/lib/quiz/logic";

export type Level = "FACIL" | "MEDIO" | "DIFICIL";
export const LEVELS: Level[] = ["FACIL", "MEDIO", "DIFICIL"];
export const LEVEL_NAMES: Record<Level, string> = { FACIL: "Fácil", MEDIO: "Médio", DIFICIL: "Difícil" };
/** % de questões fáceis, médias e difíceis de cada nível. */
export const LEVEL_MIX: Record<Level, [number, number, number]> = {
  FACIL: [50, 35, 15],
  MEDIO: [25, 50, 25],
  DIFICIL: [10, 35, 55],
};

export interface PoolQuestion {
  id: string;
  /** item do edital do concurso (ou "outros") */
  topicId: string;
  /** 1 fácil, 2 média, 3 difícil */
  difficulty: number;
  commented: boolean;
  /** o aluno já respondeu em algum caderno */
  seen: boolean;
  /** já caiu num simulado anterior do aluno: só entra se não houver outra */
  usedInSimulado: boolean;
  /** outra banca ou inédita, para quando a banca do concurso não basta */
  reinforcement: boolean;
}

/**
 * Divide `count` pelos pesos: cada um recebe a parte inteira da sua fração e as vagas que sobram são sorteadas na
 * proporção das frações (amostragem sistemática). A incidência do edital vale na média dos simulados, mesmo quando há
 * mais assuntos do que questões.
 */
export function allotByWeight(count: number, weights: number[], rand: () => number): number[] {
  const total = weights.reduce((a, b) => a + b, 0);
  if (count <= 0 || total <= 0) return weights.map(() => 0);
  const expected = weights.map((w) => (count * w) / total);
  const out = expected.map((e) => Math.floor(e + 1e-9));
  let left = count - out.reduce((a, b) => a + b, 0);
  const order = weights.map((_, i) => i);
  for (let i = order.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }
  let point = rand();
  let acc = 0;
  for (const i of order) {
    acc += Math.max(0, expected[i] - out[i]);
    if (left > 0 && acc > point) {
      out[i]++;
      left--;
      point += 1;
    }
  }
  // resíduo de arredondamento
  for (const i of order) {
    if (left <= 0) break;
    if (weights[i] > 0) {
      out[i]++;
      left--;
    }
  }
  return out;
}

/** Saldo de dificuldades ao longo das disciplinas, para a prova inteira fechar a mistura do nível. */
export interface MixLedger { expected: number[]; given: number[] }
export const newLedger = (): MixLedger => ({ expected: [0, 0, 0], given: [0, 0, 0] });

/** Dificuldades (1–3) das `count` vagas de uma disciplina. */
export function difficultySeats(count: number, level: Level, ledger: MixLedger): number[] {
  const mix = LEVEL_MIX[level];
  mix.forEach((pct, d) => (ledger.expected[d] += (count * pct) / 100));
  const seats: number[] = [];
  for (let i = 0; i < count; i++) {
    let best = 0;
    for (let d = 1; d < 3; d++) if (ledger.expected[d] - ledger.given[d] > ledger.expected[best] - ledger.given[best] + 1e-9) best = d;
    ledger.given[best]++;
    seats.push(best + 1);
  }
  return seats;
}

export interface Picked { id: string; topicId: string; difficulty: number }

export interface PickInput {
  count: number;
  level: Level;
  /** peso de cada assunto do edital (questões esperadas na prova) */
  topicWeights: Map<string, number>;
  pool: PoolQuestion[];
  ledger: MixLedger;
  seed: number;
}

/** Escolhe as questões de uma disciplina. Devolve menos que `count` só quando o acervo não basta. */
export function pickForSubject({ count, level, topicWeights, pool, ledger, seed }: PickInput): Picked[] {
  const rand = rng(seed);
  const available = new Map<string, number>();
  for (const q of pool) if (!q.reinforcement) available.set(q.topicId, (available.get(q.topicId) ?? 0) + 1);

  let topics = [...available.keys()].filter((t) => (topicWeights.get(t) ?? 0) > 0).sort();
  let weights = topics.map((t) => topicWeights.get(t)!);
  if (!topics.length) {
    topics = [...available.keys()].sort();
    weights = topics.map((t) => available.get(t)!);
  }
  const quota = allotByWeight(count, weights, rand);
  const topicSeats = topics.flatMap((t, i) => Array<string>(Math.min(quota[i], available.get(t) ?? 0)).fill(t));
  while (topicSeats.length < count) topicSeats.push(""); // sem assunto definido: qualquer um da disciplina

  const diffs = difficultySeats(count, level, ledger);
  for (let i = diffs.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [diffs[i], diffs[j]] = [diffs[j], diffs[i]];
  }

  const taken = new Set<string>();
  const jitter = new Map(pool.map((q) => [q.id, rand()]));
  const rank = (q: PoolQuestion) => (q.seen ? 2 : 0) + (q.commented ? 0 : 1) + jitter.get(q.id)!;
  const tier = (q: PoolQuestion) => (q.usedInSimulado ? 2 : q.reinforcement ? 1 : 0);
  const out: Picked[] = [];

  topicSeats.forEach((topic, seat) => {
    const diff = diffs[seat];
    const relax: ((q: PoolQuestion) => boolean)[] = [
      (q) => q.topicId === topic && q.difficulty === diff,
      (q) => q.topicId === topic && Math.abs(q.difficulty - diff) === 1,
      (q) => q.topicId === topic,
      (q) => q.difficulty === diff,
      () => true,
    ];
    for (let t = 0; t < 3; t++) {
      for (const match of relax) {
        let best: PoolQuestion | null = null;
        for (const q of pool) {
          if (taken.has(q.id) || tier(q) !== t || !match(q)) continue;
          if (!best || rank(q) < rank(best)) best = q;
        }
        if (best) {
          taken.add(best.id);
          out.push({ id: best.id, topicId: best.topicId, difficulty: best.difficulty });
          return;
        }
      }
    }
  });
  return out;
}

/** Mantém juntas as questões que usam o mesmo texto de apoio. */
export function groupBySupport<T>(items: T[], supportOf: (item: T) => string | null): T[] {
  const groups = new Map<string, T[]>();
  const keys: string[] = [];
  items.forEach((item, i) => {
    const key = supportOf(item)?.trim() || `#${i}`;
    if (!groups.has(key)) {
      groups.set(key, []);
      keys.push(key);
    }
    groups.get(key)!.push(item);
  });
  return keys.flatMap((k) => groups.get(k)!);
}
