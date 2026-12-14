import { describe, expect, it } from "vitest";
import { EXAM_CONFIGS } from "../simulado-rules";

describe("Configurações dos Simulados Oficiais CBMPE 2026", () => {
  it("CBMPE Oficial (CFO) possui exatamente 70 questões e duração de 300 minutos (5h, com redação)", () => {
    const config = EXAM_CONFIGS.CBMPE_OFICIAL;
    expect(config.totalQuestions).toBe(70);
    expect(config.durationMinutes).toBe(300);
    expect(config.durationSeconds).toBe(300 * 60);

    // Soma das questões dos blocos
    const blockTotal =
      config.blocks.I.totalQuestions +
      config.blocks.II.totalQuestions +
      config.blocks.III!.totalQuestions;
    expect(blockTotal).toBe(70);

    // Mínimo por bloco (30%)
    expect(config.blocks.I.minQuestions).toBe(6);
    expect(config.blocks.II.minQuestions).toBe(6);
    expect(config.blocks.III!.minQuestions).toBe(9);

    // Soma das matérias
    const subjectTotal = config.subjects.reduce((sum, s) => sum + s.count, 0);
    expect(subjectTotal).toBe(70);
  });

  it("CBMPE Soldado (CFSd) possui exatamente 60 questões e duração de 300 minutos (5h, com redação)", () => {
    const config = EXAM_CONFIGS.CBMPE_SOLDADO;
    expect(config.totalQuestions).toBe(60);
    expect(config.durationMinutes).toBe(300);
    expect(config.durationSeconds).toBe(300 * 60);

    // Soma das questões dos blocos
    const blockTotal =
      config.blocks.I.totalQuestions +
      config.blocks.II.totalQuestions +
      config.blocks.III!.totalQuestions;
    expect(blockTotal).toBe(60);

    // Mínimo por bloco (30%): Bloco I 30, Bloco II 10, Bloco III 20 questões (Tabela 10.1 do edital)
    expect(config.blocks.I.minQuestions).toBe(9);
    expect(config.blocks.II.minQuestions).toBe(3);
    expect(config.blocks.III!.minQuestions).toBe(6);

    // Soma das matérias
    const subjectTotal = config.subjects.reduce((sum, s) => sum + s.count, 0);
    expect(subjectTotal).toBe(60);

    // Disciplinas e questões do edital de 29/09/2026 (sem Legislações de PE, que só o 2º Tenente cobra)
    expect(Object.fromEntries(config.subjects.map((s) => [s.subjectId, `${s.block}:${s.count}`]))).toEqual({
      "lingua-portuguesa": "I:10",
      informatica: "I:5",
      matematica: "I:10",
      "raciocinio-logico": "I:5",
      fisica: "II:5",
      biologia: "II:5",
      "direito-constitucional": "III:10",
      atualidades: "III:5",
      "historia-pe": "III:5",
    });
    for (const b of ["I", "II", "III"] as const) {
      expect(config.subjects.filter((s) => s.block === b).reduce((n, s) => n + s.count, 0)).toBe(config.blocks[b]!.totalQuestions);
    }
  });

  it("PCPE Agente de Polícia possui exatamente 60 questões em 2 blocos (P1=20, P2=40) e corte de 50%", () => {
    const config = EXAM_CONFIGS.PCPE_AGENTE;
    expect(config.totalQuestions).toBe(60);
    expect(config.durationMinutes).toBe(240);
    expect(config.durationSeconds).toBe(240 * 60);
    expect(config.minPercentPerBlock).toBe(0);
    expect(config.minPercentTotal).toBe(50);
    expect(config.noZeroInAnyArea).toBe(false);

    // Blocos P1 e P2
    expect(config.blocks.I.totalQuestions).toBe(20);
    expect(config.blocks.I.minQuestions).toBe(0);
    expect(config.blocks.II.totalQuestions).toBe(40);
    expect(config.blocks.II.minQuestions).toBe(0);
    expect(config.blocks.III).toBeUndefined();

    // Soma das matérias
    const subjectTotal = config.subjects.reduce((sum, s) => sum + s.count, 0);
    expect(subjectTotal).toBe(60);

    // Contagem por bloco
    const p1Count = config.subjects.filter((s) => s.block === "I").reduce((sum, s) => sum + s.count, 0);
    const p2Count = config.subjects.filter((s) => s.block === "II").reduce((sum, s) => sum + s.count, 0);
    expect(p1Count).toBe(20);
    expect(p2Count).toBe(40);
  });
});
