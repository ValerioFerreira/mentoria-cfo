import { beforeEach, describe, expect, it, vi } from "vitest";

// Aprovação automática: LIBERAR → ativo + e-mail ao aluno; BLOQUEAR → refaz uma vez, libera com alerta e avisa o admin;
// erro na conferência → libera e avisa.
const h = vi.hoisted(() => ({
  verdicts: [] as string[],
  status: "PENDING_ANALYSIS",
  updates: [] as { id: string; data: Record<string, unknown> }[],
  regen: vi.fn(),
  planReady: vi.fn(),
  email: vi.fn(),
  fail: false,
}));

vi.mock("server-only", () => ({}));
vi.mock("@/lib/data/planner-data", () => ({ loadPlannerData: async () => ({ catalog: { subjects: [], gaps: [] }, segments: {} }) }));
vi.mock("@/lib/email", () => ({ sendEmail: h.email, sendPlanReadyEmail: h.planReady }));
vi.mock("./regenerate", () => ({ regeneratePlanForUser: h.regen }));
vi.mock("./verify-saved", () => ({
  findSavedPlans: async (_db: unknown, where: { id: string }) => [{ id: where.id, status: h.status, user: { email: "aluno@x.com", name: "Aluno" } }],
  loadSummarySet: async () => new Set(),
  importanceLoader: () => async () => undefined,
  verifySavedPlan: async () => {
    if (h.fail) throw new Error("falhou");
    const verdict = h.verdicts.shift() ?? "LIBERAR";
    return { report: { verdict, errors: verdict === "LIBERAR" ? [] : [{ code: "X", message: "erro" }], warnings: [], stats: {} } };
  },
  checkRecord: (report: { verdict: string }, extra: object) => ({ verdict: report.verdict, ...extra }),
}));
vi.mock("@/lib/db", () => ({
  db: {
    plan: {
      findUniqueOrThrow: async () => ({ params: {} }),
      update: async (a: { where: { id: string }; data: Record<string, unknown> }) => h.updates.push({ id: a.where.id, data: a.data }),
      updateMany: async (a: { where: { id: string }; data: Record<string, unknown> }) => h.updates.push({ id: a.where.id, data: a.data }),
    },
    user: { findMany: async () => [{ email: "admin@x.com" }] },
  },
}));

const { verifyAndActivate } = await import("./auto-verify");

beforeEach(() => {
  h.verdicts = [];
  h.status = "PENDING_ANALYSIS";
  h.updates = [];
  h.fail = false;
  h.regen.mockReset().mockResolvedValue({ success: true, planId: "p2" });
  h.planReady.mockReset().mockResolvedValue({ success: true });
  h.email.mockReset().mockResolvedValue({ success: true });
});

describe("verifyAndActivate", () => {
  it("LIBERAR: ativa, grava a conferência e avisa o aluno", async () => {
    h.verdicts = ["LIBERAR"];
    expect(await verifyAndActivate("p1")).toBe("p1");
    expect(h.updates).toEqual([{ id: "p1", data: { status: "ACTIVE", params: { check: { verdict: "LIBERAR", auto: true } } } }]);
    expect(h.regen).not.toHaveBeenCalled();
    expect(h.planReady).toHaveBeenCalledOnce();
    expect(h.email).not.toHaveBeenCalled();
  });

  it("BLOQUEAR e refeito passa: libera o novo plano sem alerta", async () => {
    h.verdicts = ["BLOQUEAR", "LIBERAR"];
    expect(await verifyAndActivate("p1")).toBe("p2");
    expect(h.regen).toHaveBeenCalledWith("p1", { activate: true });
    expect(h.updates[0]).toEqual({ id: "p2", data: { status: "ACTIVE", params: { check: { verdict: "LIBERAR", auto: true, regenerated: true } } } });
    expect(h.email).not.toHaveBeenCalled();
  });

  it("BLOQUEAR mesmo refeito: libera com alerta e avisa o administrador", async () => {
    h.verdicts = ["BLOQUEAR", "BLOQUEAR"];
    expect(await verifyAndActivate("p1")).toBe("p2");
    expect(h.updates[0].data.params).toEqual({ check: { verdict: "BLOQUEAR", auto: true, regenerated: true, autoReleasedDespiteBlock: true } });
    expect(h.email).toHaveBeenCalledWith(expect.objectContaining({ to: "admin@x.com" }));
    expect(h.planReady).toHaveBeenCalledOnce();
  });

  it("plano já ativo (admin/parceiro) só ganha o registro, sem refazer nem e-mail ao aluno", async () => {
    h.status = "ACTIVE";
    h.verdicts = ["BLOQUEAR"];
    await verifyAndActivate("p1");
    expect(h.regen).not.toHaveBeenCalled();
    expect(h.planReady).not.toHaveBeenCalled();
  });

  it("erro na conferência: libera e avisa o administrador", async () => {
    h.fail = true;
    expect(await verifyAndActivate("p1")).toBe("p1");
    expect(h.updates).toEqual([{ id: "p1", data: { status: "ACTIVE" } }]);
    expect(h.email).toHaveBeenCalledOnce();
  });
});
