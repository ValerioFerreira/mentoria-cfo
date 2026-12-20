// Troca do e-mail de um cadastro: todos os registros ligados pelo e-mail mudam juntos e nunca se juntam duas pessoas.
import { afterAll, beforeEach, describe, expect, it, vi } from "vitest";
import { hasTestDb, makeTestClient, resetTestData } from "@/lib/commerce/test-support";

vi.mock("server-only", () => ({}));
vi.mock("@/lib/db", async () => {
  const { hasTestDb: ok, makeTestClient: make } = await import("@/lib/commerce/test-support");
  return { db: ok ? make("vitest_actions") : {} };
});

import { changeCustomerEmail } from "./change-email-core";

const SCHEMA = "vitest_actions";

describe.skipIf(!hasTestDb)("changeCustomerEmail", () => {
  const db = hasTestDb ? makeTestClient(SCHEMA) : (null as never);
  beforeEach(() => resetTestData(db, SCHEMA));
  afterAll(() => db.$disconnect());

  async function cadastro(username: string, email: string, opts: { userEmail?: string; role?: "USER" | "ADMIN"; noUser?: boolean } = {}) {
    const entry = await db.waitlistEntry.create({ data: { contest: "CBMPE_CFOA", name: "Aluno", email, username, status: "APPROVED" } });
    const user = opts.noUser
      ? null
      : await db.user.create({ data: { email: opts.userEmail ?? email, username, passwordHash: "x", role: opts.role ?? "USER" } });
    const contract = await db.contract.create({
      data: {
        customerEmail: email, waitlistEntryId: entry.id, userId: user?.id, contest: "CBMPE_CFOA", category: "OFICIAL", pricingRule: "T",
        originalAmount: 120, launchDiscountPoints: 25, discountAmount: 30, finalAmount: 90,
      },
    });
    return { entry, user, contract };
  }
  async function emails(c: Awaited<ReturnType<typeof cadastro>>) {
    return [
      c.user && (await db.user.findUniqueOrThrow({ where: { id: c.user.id } })).email,
      (await db.waitlistEntry.findUniqueOrThrow({ where: { id: c.entry.id } })).email,
      (await db.contract.findUniqueOrThrow({ where: { id: c.contract.id } })).customerEmail,
    ];
  }

  it("muda conta, inscrição e contratação, em minúsculas, e registra a auditoria", async () => {
    const c = await cadastro("ana", "errado@x.com");
    await changeCustomerEmail({ entryId: c.entry.id, newEmail: "  Certo@X.com ", actorId: "adm" });
    expect(await emails(c)).toEqual(["certo@x.com", "certo@x.com", "certo@x.com"]);
    expect(await db.auditLog.findFirst()).toMatchObject({ action: "CUSTOMER_EMAIL_CHANGED", actorId: "adm", data: { from: ["errado@x.com"], to: "certo@x.com" } });
  });

  it("conserta o cadastro cuja conta já foi alterada direto no banco", async () => {
    const c = await cadastro("ana", "errado@x.com", { userEmail: "certo@x.com" });
    await changeCustomerEmail({ entryId: c.entry.id, newEmail: "certo@x.com", actorId: "adm" });
    expect(await emails(c)).toEqual(["certo@x.com", "certo@x.com", "certo@x.com"]);
  });

  it("funciona para inscrição ainda sem conta", async () => {
    const c = await cadastro("ana", "errado@x.com", { noUser: true });
    const r = await changeCustomerEmail({ entryId: c.entry.id, newEmail: "certo@x.com", actorId: "adm" });
    expect(r.hasUser).toBe(false);
    expect(await emails(c)).toEqual([null, "certo@x.com", "certo@x.com"]);
  });

  it("recusa e-mail de outra pessoa, com ou sem conta, sem mudar nada", async () => {
    const a = await cadastro("ana", "ana@x.com");
    await cadastro("bia", "bia@x.com");
    await cadastro("caio", "caio@x.com", { noUser: true });
    for (const newEmail of ["bia@x.com", "caio@x.com"]) {
      await expect(changeCustomerEmail({ entryId: a.entry.id, newEmail, actorId: "adm" })).rejects.toMatchObject({ code: "EMAIL_IN_USE" });
    }
    expect(await emails(a)).toEqual(["ana@x.com", "ana@x.com", "ana@x.com"]);
  });

  it("recusa e-mail inválido, igual ao atual e conta de administrador", async () => {
    const a = await cadastro("ana", "ana@x.com");
    const adm = await cadastro("adm", "adm@x.com", { role: "ADMIN" });
    const run = (entryId: string, newEmail: string) => changeCustomerEmail({ entryId, newEmail, actorId: "adm" });
    await expect(run(a.entry.id, "sem-arroba")).rejects.toMatchObject({ code: "INVALID_EMAIL" });
    await expect(run(a.entry.id, "ana@x.com")).rejects.toMatchObject({ code: "SAME_EMAIL" });
    await expect(run(adm.entry.id, "novo@x.com")).rejects.toMatchObject({ code: "PROTECTED_ACCOUNT" });
  });
});
