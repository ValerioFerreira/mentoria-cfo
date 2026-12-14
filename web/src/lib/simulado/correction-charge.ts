import "server-only";
import type { OnlineChargeStatus, SimuladoCorrectionCharge } from "@/generated/prisma/client";
import { mercadoPagoConfigured, mpRequest, MercadoPagoError, notificationUrl } from "@/lib/billing/mercado-pago";
import { audit } from "@/lib/commerce/audit";
import { assertCompanyAccount, type MpPayment } from "@/lib/commerce/online";
import { db } from "@/lib/db";
import { EXTRA_CORRECTION_CENTS } from "./extra";

/**
 * Correção de redação de um simulado EXTRA (além do da semana): Pix dinâmico de R$ 10 pela conta Mercado Pago da empresa.
 * O valor é fixo no servidor; a entrega da prova com redação escrita só é aceita depois de o pagamento ser CONSULTADO na API
 * autenticada (webhook ou conferência do próprio aluno). A cobrança fica em SimuladoCorrectionCharge, fora do livro-caixa
 * das contratações (não gera comissão de parceiro nem mexe no acesso).
 */

const PIX_TTL_MS = 60 * 60_000;
/** referência externa no Mercado Pago: separa estas cobranças das contratações */
export const CORRECTION_REF_PREFIX = "simulado-correcao:";

export class CorrectionChargeError extends Error {}

export type CorrectionPixView = { status: OnlineChargeStatus; qrCode: string | null; qrCodeBase64: string | null; expiresAt: Date | null; amountCents: number };

const view = (c: SimuladoCorrectionCharge): CorrectionPixView => ({
  status: c.status,
  qrCode: c.qrCode,
  qrCodeBase64: c.qrCodeBase64,
  expiresAt: c.expiresAt,
  amountCents: c.amountCents,
});

function recifeIso(d: Date): string {
  return `${new Date(d.getTime() - 3 * 3_600_000).toISOString().slice(0, 23)}-03:00`;
}

const centsOf = (v: number | string | null | undefined) => Math.round(Number(v ?? 0) * 100);

function statusOf(p: MpPayment): OnlineChargeStatus {
  const s = p.status.toLowerCase();
  if (s === "approved") return centsOf(p.transaction_amount_refunded) > 0 ? "REFUNDED" : "APPROVED";
  if (s === "refunded") return "REFUNDED";
  if (s === "charged_back" || s === "in_mediation") return "CHARGED_BACK";
  if (s === "rejected") return "REJECTED";
  if (s === "cancelled") return (p.status_detail ?? "").toLowerCase().includes("expired") ? "EXPIRED" : "CANCELLED";
  return "PENDING";
}

/** Simulado do aluno, em andamento, extra, ainda sem a correção paga. */
async function payableSimulado(userId: string, simuladoId: string) {
  const s = await db.simulado.findFirst({
    where: { id: simuladoId, userId },
    select: { id: true, extra: true, status: true, correctionPaidAt: true, essay: { select: { id: true } }, user: { select: { email: true } } },
  });
  if (!s) throw new CorrectionChargeError("Simulado não encontrado.");
  if (!s.extra || !s.essay) throw new CorrectionChargeError("Este simulado não tem correção a pagar.");
  if (s.correctionPaidAt) throw new CorrectionChargeError("A correção deste simulado já está paga.");
  if (s.status !== "EM_ANDAMENTO") throw new CorrectionChargeError("Este simulado já foi entregue.");
  return s;
}

/** Gera (ou reaproveita) o Pix da correção. */
export async function startCorrectionPix(userId: string, simuladoId: string): Promise<CorrectionPixView> {
  if (!mercadoPagoConfigured()) throw new CorrectionChargeError("O pagamento online está indisponível no momento. Tente novamente em instantes.");
  const s = await payableSimulado(userId, simuladoId);
  await assertCompanyAccount();
  await db.simuladoCorrectionCharge.updateMany({
    where: { simuladoId, status: "PENDING", OR: [{ expiresAt: { lt: new Date() } }, { providerPaymentId: null, createdAt: { lt: new Date(Date.now() - 5 * 60_000) } }] },
    data: { status: "EXPIRED" },
  });
  const reusable = await db.simuladoCorrectionCharge.findFirst({
    where: { simuladoId, status: "PENDING", providerPaymentId: { not: null }, expiresAt: { gt: new Date(Date.now() + 60_000) } },
    orderBy: { createdAt: "desc" },
  });
  if (reusable) return view(reusable);

  const charge = await db.simuladoCorrectionCharge.create({ data: { simuladoId, amountCents: EXTRA_CORRECTION_CENTS } });
  try {
    const expires = new Date(Date.now() + PIX_TTL_MS);
    const p = await mpRequest<MpPayment>("/v1/payments", {
      method: "POST",
      headers: { "X-Idempotency-Key": charge.id },
      body: JSON.stringify({
        transaction_amount: EXTRA_CORRECTION_CENTS / 100,
        description: "Correção de redação · simulado extra",
        payment_method_id: "pix",
        payer: { email: s.user.email },
        external_reference: `${CORRECTION_REF_PREFIX}${charge.id}`,
        metadata: { simulado_charge_id: charge.id },
        notification_url: notificationUrl(),
        date_of_expiration: recifeIso(expires),
        statement_descriptor: "MISSAOMENTORIA",
      }),
    });
    const t = p.point_of_interaction?.transaction_data;
    if (!p.id || !t?.qr_code || !t.qr_code_base64) throw new Error("Mercado Pago did not return the Pix instructions");
    if (centsOf(p.transaction_amount) !== EXTRA_CORRECTION_CENTS || p.currency_id !== "BRL") throw new Error("Mercado Pago returned a different amount");
    return view(
      await db.simuladoCorrectionCharge.update({
        where: { id: charge.id },
        data: {
          providerPaymentId: String(p.id),
          qrCode: t.qr_code,
          qrCodeBase64: t.qr_code_base64,
          ticketUrl: t.ticket_url ?? null,
          expiresAt: p.date_of_expiration ? new Date(p.date_of_expiration) : expires,
        },
      }),
    );
  } catch (err) {
    await db.simuladoCorrectionCharge.update({ where: { id: charge.id }, data: { status: "CANCELLED" } });
    console.error("[simulado-correcao] criação do Pix falhou", {
      status: err instanceof MercadoPagoError ? err.status : undefined,
      error: err instanceof Error ? err.message : "erro desconhecido",
    });
    throw new CorrectionChargeError("Não foi possível gerar o Pix agora. Tente novamente em instantes.");
  }
}

/** Marca a correção como paga (pagamento conferido ou teste local). Idempotente. */
export async function markCorrectionPaid(simuladoId: string, chargeId: string | null, data: Record<string, string | number | null>) {
  await db.$transaction(async (tx) => {
    const done = await tx.simulado.updateMany({ where: { id: simuladoId, correctionPaidAt: null }, data: { correctionPaidAt: new Date() } });
    if (chargeId) await tx.simuladoCorrectionCharge.updateMany({ where: { id: chargeId, paidAt: null }, data: { paidAt: new Date() } });
    if (done.count) await audit(tx, { actorId: null, action: "SIMULADO_CORRECTION_PAID", entityType: "Simulado", entityId: simuladoId, data });
  });
}

/**
 * Concilia um pagamento do Mercado Pago (já consultado na API autenticada) com a cobrança da correção. Devolve null quando
 * o pagamento não é de correção de simulado (o webhook segue para as contratações).
 */
export async function syncCorrectionPayment(p: MpPayment & { metadata?: { simulado_charge_id?: string } | null }): Promise<{ status: string; detail: string | null } | null> {
  const ref = p.external_reference ?? "";
  const chargeId = p.metadata?.simulado_charge_id ?? (ref.startsWith(CORRECTION_REF_PREFIX) ? ref.slice(CORRECTION_REF_PREFIX.length) : null);
  if (!chargeId) return null;
  const charge = await db.simuladoCorrectionCharge.findUnique({ where: { id: chargeId } });
  if (!charge || charge.providerPaymentId !== String(p.id)) return null;
  const status = statusOf(p);
  await db.simuladoCorrectionCharge.update({ where: { id: charge.id }, data: { status } });
  if (status === "APPROVED") {
    if (centsOf(p.transaction_amount) !== charge.amountCents || p.currency_id !== "BRL") {
      console.error("[simulado-correcao] valor pago diferente do cobrado: não liberado", { chargeId: charge.id });
    } else {
      await markCorrectionPaid(charge.simuladoId, charge.id, { providerPaymentId: String(p.id), amountCents: charge.amountCents });
    }
  }
  return { status: p.status, detail: p.status_detail ?? null };
}

/** Reconsulta os Pix pendentes do simulado (o aluno clicou em "Já paguei" ou a tela conferiu sozinha). */
export async function checkCorrectionPaid(userId: string, simuladoId: string): Promise<boolean> {
  const s = await db.simulado.findFirst({ where: { id: simuladoId, userId }, select: { correctionPaidAt: true } });
  if (!s) return false;
  if (s.correctionPaidAt) return true;
  if (!mercadoPagoConfigured()) return false;
  const pending = await db.simuladoCorrectionCharge.findMany({
    where: { simuladoId, status: "PENDING", providerPaymentId: { not: null } },
    select: { providerPaymentId: true },
    take: 3,
    orderBy: { createdAt: "desc" },
  });
  for (const c of pending) {
    try {
      await syncCorrectionPayment(await mpRequest<MpPayment>(`/v1/payments/${encodeURIComponent(c.providerPaymentId!)}`));
    } catch (err) {
      console.error("[simulado-correcao] conferência falhou", err instanceof Error ? err.message : "erro desconhecido");
    }
  }
  return !!(await db.simulado.findUnique({ where: { id: simuladoId }, select: { correctionPaidAt: true } }))?.correctionPaidAt;
}
