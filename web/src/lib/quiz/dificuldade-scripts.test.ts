// Funções puras dos scripts de dificuldade (scripts/lib/dificuldade): faixas da recalibragem, conferência da nota contra
// a questão do banco e o hash das questões sem contentHash (inéditas).
import { describe, expect, it } from "vitest";
import { calibratedLevel, checkDifficulty, contentKey, subjectsOf, type HashSource } from "../../../scripts/lib/dificuldade";

describe("calibratedLevel", () => {
  it("usa as faixas de acerto: 75% ou mais fácil, 45% a menos de 75% média, abaixo difícil", () => {
    expect(calibratedLevel(30, 30)).toBe(1);
    expect(calibratedLevel(75, 100)).toBe(1);
    expect(calibratedLevel(74, 100)).toBe(2);
    expect(calibratedLevel(45, 100)).toBe(2);
    expect(calibratedLevel(44, 100)).toBe(3);
    expect(calibratedLevel(0, 30)).toBe(3);
  });
});

describe("checkDifficulty", () => {
  const entry = { contentHash: "h1", nivel: 3 as const };
  const q = { key: "h1", difficulty: 2, multipla: true };
  it("grava só quando o hash confere e o nível muda", () => {
    expect(checkDifficulty(entry, q)).toBe("gravar");
    expect(checkDifficulty(entry, { ...q, difficulty: 3 })).toBe("igual");
    expect(checkDifficulty(entry, { ...q, key: "h2" })).toBe("desatualizado");
    expect(checkDifficulty(entry, undefined)).toBe("ausente");
  });
  it("não sobrescreve a questão já calibrada pelo acerto real (múltipla escolha)", () => {
    expect(checkDifficulty(entry, q, 30)).toBe("calibrada");
    expect(checkDifficulty(entry, q, 29)).toBe("gravar");
    expect(checkDifficulty(entry, { ...q, multipla: false }, 100)).toBe("gravar");
  });
});

describe("contentKey", () => {
  const base: HashSource = {
    contentHash: null, support: null, statement: "Quanto é 2 + 2?",
    options: [{ label: "A", text: "3", isCorrect: false }, { label: "B", text: "4", isCorrect: true }],
  };
  it("mantém o hash do importador quando existe", () => {
    expect(contentKey({ ...base, contentHash: "abc" })).toBe("abc");
  });
  it("calcula um hash estável para as inéditas, sensível ao texto e ao gabarito", () => {
    const key = contentKey(base);
    expect(key).toMatch(/^calc:[0-9a-f]{64}$/);
    expect(contentKey({ ...base, options: [...base.options].reverse() })).toBe(key);
    expect(contentKey({ ...base, statement: "Quanto é 2 + 3?" })).not.toBe(key);
    expect(contentKey({ ...base, options: base.options.map((o) => ({ ...o, isCorrect: !o.isCorrect })) })).not.toBe(key);
  });
});

describe("subjectsOf", () => {
  it("troca a língua estrangeira por inglês e espanhol", () => {
    const s = subjectsOf("CBMPE_OFICIAL");
    expect(s).toContain("lingua-inglesa");
    expect(s).toContain("lingua-espanhola");
    expect(s).not.toContain("FOREIGN_LANG");
  });
});
