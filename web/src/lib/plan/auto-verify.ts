import "server-only";
import { db } from "@/lib/db";
import { loadPlannerData } from "@/lib/data/planner-data";
import { sendEmail, sendPlanReadyEmail } from "@/lib/email";
import { regeneratePlanForUser } from "./regenerate";
import { checkRecord, findSavedPlans, importanceLoader, loadSummarySet, verifySavedPlan } from "./verify-saved";
import type { VerifyReport } from "@/lib/planner/verify";

// Aprovação automática (decisão do dono, 07/12/2026): o plano pedido pelo aluno é conferido na hora pelo mesmo verificador
// do relatório diário. LIBERAR → ativo. BLOQUEAR → refaz o plano uma vez e confere de novo; se ainda bloquear, libera assim
// mesmo (params.check.autoReleasedDespiteBlock) e avisa os administradores por e-mail. Erro na conferência também libera
// e avisa: o aluno nunca fica preso esperando revisão manual.

const siteUrl = () => (process.env.SITE_URL || process.env.APP_URL || "https://www.missaomentoria.com.br").replace(/\/$/, "");

async function check(planId: string) {
  const [plan] = await findSavedPlans(db, { id: planId });
  if (!plan) throw new Error(`plano ${planId} não encontrado`);
  const data = await loadPlannerData();
  const summaries = await loadSummarySet(db);
  const { report } = await verifySavedPlan(db, plan, { ...data, summaries }, importanceLoader(db));
  return { plan, report };
}

async function activate(planId: string, check: Record<string, unknown>) {
  const p = await db.plan.findUniqueOrThrow({ where: { id: planId }, select: { params: true } });
  await db.plan.update({ where: { id: planId }, data: { status: "ACTIVE", params: { ...((p.params as object) ?? {}), check } as object } });
}

async function notifyAdmins(subject: string, lines: string[]) {
  const admins = await db.user.findMany({ where: { role: "ADMIN" }, select: { email: true } });
  const text = lines.join("\n");
  const html = `<div style="font-family:sans-serif;font-size:14px;line-height:1.5">${lines.map((l) => `<p style="margin:0 0 6px">${l.replace(/[<>&]/g, (c) => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;" })[c]!)}</p>`).join("")}</div>`;
  for (const a of admins) await sendEmail({ to: a.email, subject, html, text }).catch((e) => console.error("[auto-verify] e-mail ao admin falhou", e));
}

const summarize = (r: VerifyReport) => {
  const byCode = new Map<string, number>();
  for (const e of r.errors) byCode.set(e.code, (byCode.get(e.code) ?? 0) + 1);
  return [...byCode].map(([code, n]) => `- ${code} ×${n}: ${r.errors.find((e) => e.code === code)!.message}`);
};

/**
 * Confere e libera o plano recém-gravado. Devolve o id do plano que ficou ativo (pode ser outro, se foi refeito).
 * Plano já ativo (administrador, parceiro) só ganha o registro da conferência.
 */
export async function verifyAndActivate(planId: string): Promise<string> {
  let current = planId;
  try {
    const first = await check(current);
    const wasPending = first.plan.status === "PENDING_ANALYSIS";
    let report = first.report;
    let regenerated = false;
    if (report.verdict !== "LIBERAR" && wasPending) {
      const regen = await regeneratePlanForUser(current, { activate: true });
      if (regen.success && regen.planId) {
        current = regen.planId;
        regenerated = true;
        report = (await check(current)).report;
      }
    }
    const released = report.verdict === "LIBERAR";
    await activate(current, checkRecord(report, { auto: true, ...(regenerated ? { regenerated: true } : {}), ...(released ? {} : { autoReleasedDespiteBlock: true }) }));
    if (!released) {
      await notifyAdmins(`Plano liberado com alerta — ${first.plan.user.email}`, [
        `O plano ${current} de ${first.plan.user.name ?? first.plan.user.email} <${first.plan.user.email}> foi liberado automaticamente, mas a conferência apontou erros${regenerated ? " mesmo depois de refeito" : ""}.`,
        ...summarize(report),
        `Detalhes: npx tsx scripts/verify-plans.ts --remoto --plan ${current}`,
      ]);
    }
    if (wasPending) await sendPlanReadyEmail({ to: first.plan.user.email, name: first.plan.user.name, loginUrl: `${siteUrl()}/login` }).catch((e) => console.error("[auto-verify] e-mail ao aluno falhou", e));
    return current;
  } catch (e) {
    console.error("[auto-verify] conferência falhou; plano liberado", e);
    await db.plan.updateMany({ where: { id: current, status: "PENDING_ANALYSIS" }, data: { status: "ACTIVE" } });
    await notifyAdmins(`Plano liberado sem conferência — ${current}`, [
      `A conferência automática do plano ${current} falhou e ele foi liberado sem conferência.`,
      `Erro: ${e instanceof Error ? e.message : String(e)}`,
      `Confira: npx tsx scripts/verify-plans.ts --remoto --plan ${current}`,
    ]).catch(() => {});
    return current;
  }
}
