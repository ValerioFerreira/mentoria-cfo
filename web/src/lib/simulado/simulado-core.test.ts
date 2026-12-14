import { describe, expect, it } from "vitest";
import { addBusinessHours, easterISO, fmtDeadline, isBusinessDay } from "./deadline";
import { wrapEssay } from "./essay-lines";
import { nextSimuladoSaturday, quotaKey, simuladoWeekStart } from "./week";
import { cebraspeEssayScore, examSubjects, hasForeignLanguage, scoreSimulado } from "./score";
import { allotByWeight, difficultySeats, groupBySupport, LEVEL_MIX, LEVELS, newLedger, pickForSubject, type PoolQuestion } from "./blueprint";

// Recife = UTC−3 o ano todo.
const recife = (iso: string) => new Date(`${iso}-03:00`);

describe("semana da cota", () => {
  it("a cota renova no sábado, no horário de Recife", () => {
    expect(simuladoWeekStart(recife("2026-12-09T12:00:00"))).toBe("2026-12-05"); // quarta
    expect(simuladoWeekStart(recife("2026-12-12T00:00:00"))).toBe("2026-12-12"); // sábado
    expect(simuladoWeekStart(recife("2026-12-11T23:59:00"))).toBe("2026-12-05"); // sexta, tarde da noite
    expect(simuladoWeekStart(recife("2026-12-13T10:00:00"))).toBe("2026-12-12"); // domingo
  });

  it("às 22h de sexta em Recife já é sábado em UTC, mas a cota ainda é da semana anterior", () => {
    expect(simuladoWeekStart(new Date("2026-12-12T01:30:00Z"))).toBe("2026-12-05");
  });

  it("próxima renovação e chave única por aluno e semana", () => {
    expect(nextSimuladoSaturday(recife("2026-12-09T12:00:00"))).toBe("2026-12-12");
    expect(quotaKey("u1", recife("2026-12-09T12:00:00"))).toBe("u1:2026-12-05");
    expect(quotaKey("u1", recife("2026-12-10T12:00:00"))).toBe(quotaKey("u1", recife("2026-12-07T08:00:00")));
    expect(quotaKey("u1", recife("2026-12-12T08:00:00"))).not.toBe(quotaKey("u1", recife("2026-12-11T08:00:00")));
  });
});

describe("prazo de 72 horas úteis", () => {
  it("calcula a Páscoa", () => {
    expect(easterISO(2026)).toBe("2026-04-05");
    expect(easterISO(2027)).toBe("2027-03-28");
  });

  it("não conta fim de semana nem feriados", () => {
    expect(isBusinessDay("2026-12-11")).toBe(true); // sexta
    expect(isBusinessDay("2026-12-12")).toBe(false); // sábado
    expect(isBusinessDay("2026-12-13")).toBe(false); // domingo
    expect(isBusinessDay("2026-12-08")).toBe(false); // Nossa Senhora da Conceição (Recife)
    expect(isBusinessDay("2026-12-25")).toBe(false);
    expect(isBusinessDay("2027-02-08")).toBe(false); // carnaval
    expect(isBusinessDay("2027-02-09")).toBe(false);
    expect(isBusinessDay("2026-04-03")).toBe(false); // sexta-feira santa
    expect(isBusinessDay("2026-06-04")).toBe(false); // corpus christi
    expect(isBusinessDay("2026-12-09")).toBe(true);
  });

  it("entrega na sexta à tarde vence na quarta seguinte à mesma hora", () => {
    expect(addBusinessHours(recife("2026-12-11T14:00:00")).toISOString()).toBe(recife("2026-12-16T14:00:00").toISOString());
  });

  it("entrega no sábado conta a partir da segunda", () => {
    expect(addBusinessHours(recife("2026-12-12T15:00:00")).toISOString()).toBe(recife("2026-12-17T00:00:00").toISOString());
  });

  it("pula o feriado de 8/12", () => {
    // segunda 7/12 às 0h: seg (24h) + [terça feriado] + qua (24h) + qui (24h)
    expect(addBusinessHours(recife("2026-12-07T00:00:00")).toISOString()).toBe(recife("2026-12-11T00:00:00").toISOString());
  });

  it("mostra prazo que cai à meia-noite como 23h59 do dia anterior", () => {
    expect(fmtDeadline(recife("2026-12-11T00:00:00"))).toMatch(/10\/12, às 23h59/);
    expect(fmtDeadline(recife("2026-12-16T14:00:00"))).toMatch(/16\/12, às 14h00/);
  });
});

describe("linhas da redação", () => {
  it("texto vazio ou só espaços não gasta linha", () => {
    expect(wrapEssay("")).toEqual([]);
    expect(wrapEssay("  \n\n \t ")).toEqual([]);
  });

  it("cada parágrafo começa linha nova e linha em branco não conta", () => {
    expect(wrapEssay("Primeiro.\n\n\nSegundo.")).toEqual(["Primeiro.", "Segundo."]);
    expect(wrapEssay("a\r\nb\rc")).toEqual(["a", "b", "c"]);
  });

  it("quebra nas palavras sem passar da largura", () => {
    const lines = wrapEssay("um dois três quatro cinco seis", 12);
    expect(lines.every((l) => l.length <= 12)).toBe(true);
    expect(lines.join(" ")).toBe("um dois três quatro cinco seis");
  });

  it("parte só a palavra maior que a linha", () => {
    expect(wrapEssay("abcdefghij", 4)).toEqual(["abcd", "efgh", "ij"]);
  });

  it("aceita quebra depois do hífen", () => {
    const lines = wrapEssay("guarda-municipal integrada", 14);
    expect(lines[0]).toBe("guarda-");
  });
});

describe("nota do simulado", () => {
  const rows = (subjectId: string, hits: number, total: number) =>
    Array.from({ length: total }, (_, i) => ({ subjectId, correct: i < hits }));

  it("redação Cebraspe: NPD = NC − 6 × erros ÷ linhas, nunca negativa", () => {
    expect(cebraspeEssayScore(24, 5, 30)).toBe(23);
    expect(cebraspeEssayScore(3, 20, 10)).toBe(0);
    expect(cebraspeEssayScore(20, 0, 0)).toBe(0);
  });

  it("língua estrangeira escolhida entra no lugar do marcador", () => {
    expect(hasForeignLanguage("CBMPE_OFICIAL")).toBe(true);
    const names = examSubjects("CBMPE_OFICIAL", "lingua-espanhola").map((s) => s.name);
    expect(names).toContain("Língua Espanhola");
    expect(names).not.toContain("Língua Inglesa");
  });

  it("sem redação corrigida a nota final e o resultado ficam pendentes", () => {
    const s = scoreSimulado("CBMPE_OFICIAL", rows("direito-constitucional", 5, 10));
    expect(s.correct).toBe(5);
    expect(s.total).toBe(10);
    expect(s.percent).toBe(50);
    expect(s.essay?.score).toBeNull();
    expect(s.finalScore).toBeNull();
    expect(s.passed).toBeNull();
  });

  it("com a redação corrigida soma objetiva e redação", () => {
    const s = scoreSimulado("CBMPE_OFICIAL", rows("direito-constitucional", 5, 10), 20);
    expect(s.finalScore).toBe(25);
    expect(s.finalMax).toBe(10 + (s.essay?.max ?? 0));
    expect(s.essay?.passed).toBe(20 >= (s.essay?.min ?? 0));
  });

  it("disciplina zerada reprova quando o edital exige não zerar", () => {
    const base = [...rows("direito-constitucional", 10, 10), ...rows("lingua-portuguesa", 0, 10)];
    const s = scoreSimulado("CBMPE_OFICIAL", base, 20);
    expect(s.noZeroRequired).toBe(true);
    expect(s.zeroed).toContain("Língua Portuguesa");
    expect(s.objectivePassed).toBe(false);
    expect(s.passed).toBe(false);
  });

  it("concurso desconhecido cai no edital do CBMPE Oficial", () => {
    const a = scoreSimulado("QUALQUER", rows("direito-constitucional", 3, 10));
    const b = scoreSimulado("CBMPE_OFICIAL", rows("direito-constitucional", 3, 10));
    expect(a.minCorrect).toBe(b.minCorrect);
  });
});

describe("montagem da prova", () => {
  const seededRand = (seed: number) => () => {
    seed = (seed * 1664525 + 1013904223) % 4294967296;
    return seed / 4294967296;
  };

  it("a divisão por pesos fecha sempre no total pedido", () => {
    for (const count of [1, 5, 10, 17, 40]) {
      const out = allotByWeight(count, [5, 3, 1, 1, 0.5, 0], seededRand(count));
      expect(out.reduce((a, b) => a + b, 0)).toBe(count);
      expect(out[5]).toBe(0); // peso zero nunca recebe vaga
    }
    expect(allotByWeight(0, [1, 2], seededRand(1))).toEqual([0, 0]);
    expect(allotByWeight(5, [0, 0], seededRand(1))).toEqual([0, 0]);
  });

  it("a mistura de dificuldade do nível fecha na prova inteira", () => {
    for (const level of LEVELS) {
      const ledger = newLedger();
      const seats = [10, 10, 5, 8, 7].flatMap((n) => difficultySeats(n, level, ledger));
      const total = seats.length;
      LEVEL_MIX[level].forEach((pct, d) => {
        const got = seats.filter((x) => x === d + 1).length;
        expect(Math.abs(got - (total * pct) / 100)).toBeLessThanOrEqual(2);
      });
    }
  });

  const q = (id: string, topicId: string, difficulty: number, extra: Partial<PoolQuestion> = {}): PoolQuestion => ({
    id, topicId, difficulty, commented: true, seen: false, usedInSimulado: false, reinforcement: false, ...extra,
  });

  it("não repete questão e prefere as inéditas para o aluno e as comentadas", () => {
    const pool = [
      q("a", "t1", 2), q("b", "t1", 2, { seen: true }), q("c", "t1", 2, { commented: false }), q("d", "t1", 2),
      q("e", "t1", 2, { usedInSimulado: true }),
    ];
    const picked = pickForSubject({ count: 2, level: "MEDIO", topicWeights: new Map([["t1", 1]]), pool, ledger: newLedger(), seed: 7 });
    expect(picked.map((p) => p.id).sort()).toEqual(["a", "d"]);
  });

  it("só usa questão de simulado anterior ou de reforço quando falta outra", () => {
    const pool = [q("a", "t1", 2), q("x", "t1", 2, { usedInSimulado: true }), q("r", "t1", 2, { reinforcement: true })];
    const picked = pickForSubject({ count: 3, level: "MEDIO", topicWeights: new Map([["t1", 1]]), pool, ledger: newLedger(), seed: 1 });
    expect(picked.map((p) => p.id)).toEqual(["a", "r", "x"]);
  });

  it("devolve menos que o pedido quando o acervo não basta", () => {
    const pool = [q("a", "t1", 1), q("b", "t2", 3)];
    const picked = pickForSubject({ count: 5, level: "FACIL", topicWeights: new Map([["t1", 1], ["t2", 1]]), pool, ledger: newLedger(), seed: 3 });
    expect(picked).toHaveLength(2);
  });

  it("o mesmo sorteio (semente) devolve a mesma prova", () => {
    const pool = Array.from({ length: 30 }, (_, i) => q(`q${i}`, `t${i % 3}`, (i % 3) + 1));
    const weights = new Map([["t0", 3], ["t1", 2], ["t2", 1]]);
    const run = (seed: number) => pickForSubject({ count: 10, level: "MEDIO", topicWeights: weights, pool, ledger: newLedger(), seed }).map((p) => p.id);
    expect(run(42)).toEqual(run(42));
  });

  it("mantém juntas as questões que dividem o mesmo texto", () => {
    const items = [{ id: 1, s: "T1" }, { id: 2, s: null }, { id: 3, s: "T1" }, { id: 4, s: "T2" }];
    expect(groupBySupport(items, (i) => i.s).map((i) => i.id)).toEqual([1, 3, 2, 4]);
  });
});

describe("correção extra paga", () => {
  it("só cobra no simulado extra, com redação escrita e sem pagamento", async () => {
    const { needsCorrectionPayment } = await import("./extra");
    expect(needsCorrectionPayment({ extra: true, correctionPaidAt: null }, 15)).toBe(true);
    expect(needsCorrectionPayment({ extra: true, correctionPaidAt: null }, 0)).toBe(false);
    expect(needsCorrectionPayment({ extra: true, correctionPaidAt: new Date() }, 15)).toBe(false);
    expect(needsCorrectionPayment({ extra: false, correctionPaidAt: null }, 15)).toBe(false);
  });
});
