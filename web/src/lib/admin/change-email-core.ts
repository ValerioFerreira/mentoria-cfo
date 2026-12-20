import "server-only";
import { z } from "zod";
import { audit } from "@/lib/commerce/audit";
import { CommerceError } from "@/lib/commerce/errors";
import { db } from "@/lib/db";

const EmailSchema = z.email().max(200);

/**
 * Troca o e-mail de um cadastro em todos os lugares que o guardam (conta, inscrições, contratações e indicação de
 * parceiro), numa transação só: a tela de Cadastros, o reenvio de senha e o Financeiro ligam esses registros pelo e-mail,
 * então mudar apenas um deles desfaz o vínculo. Também conserta cadastro já divergente (conta alterada direto no banco).
 */
export async function changeCustomerEmail(input: { entryId: string; newEmail: string; actorId: string }) {
  const parsed = EmailSchema.safeParse(input.newEmail.trim().toLowerCase());
  if (!parsed.success) throw new CommerceError("Informe um e-mail válido.", "INVALID_EMAIL");
  const to = parsed.data;

  return db.$transaction(async (tx) => {
    const entry = await tx.waitlistEntry.findUnique({
      where: { id: input.entryId },
      include: { contracts: { where: { userId: { not: null } }, select: { userId: true }, take: 1 } },
    });
    if (!entry) throw new CommerceError("Registro não encontrado.", "NOT_FOUND");

    const select = { id: true, email: true, role: true, partner: { select: { id: true } } } as const;
    const linkedId = entry.contracts[0]?.userId;
    const user =
      (linkedId ? await tx.user.findUnique({ where: { id: linkedId }, select }) : null) ??
      (await tx.user.findUnique({ where: { email: entry.email }, select })) ??
      (await tx.user.findUnique({ where: { username: entry.username }, select }));
    if (user && (user.role === "ADMIN" || user.partner)) {
      throw new CommerceError("Esta conta é de administrador ou de parceiro: o e-mail não é alterado por aqui.", "PROTECTED_ACCOUNT");
    }

    const from = [...new Set([entry.email, ...(user ? [user.email] : [])])].filter((e) => e !== to);
    if (from.length === 0) throw new CommerceError("O cadastro já usa este e-mail.", "SAME_EMAIL");

    // o e-mail novo não pode pertencer a outra pessoa: juntaria dois cadastros num só
    const mine = from.length === 1 && (user?.email === to || entry.email === to);
    const [otherUser, otherEntry, otherContract, otherReferral] = await Promise.all([
      tx.user.findFirst({ where: { email: to, ...(user ? { id: { not: user.id } } : {}) }, select: { id: true } }),
      mine ? null : tx.waitlistEntry.findFirst({ where: { email: to, id: { not: entry.id } }, select: { id: true } }),
      mine ? null : tx.contract.findFirst({ where: { customerEmail: to }, select: { id: true } }),
      tx.partnerReferral.findFirst({ where: { customerEmail: to, ...(user ? { OR: [{ userId: null }, { userId: { not: user.id } }] } : {}) }, select: { id: true } }),
    ]);
    if (otherUser || otherEntry || otherContract || otherReferral) {
      throw new CommerceError("Este e-mail já está em uso em outro cadastro.", "EMAIL_IN_USE");
    }

    if (user && user.email !== to) await tx.user.update({ where: { id: user.id }, data: { email: to } });
    await tx.waitlistEntry.updateMany({ where: { email: { in: from } }, data: { email: to } });
    await tx.contract.updateMany({ where: { customerEmail: { in: from } }, data: { customerEmail: to } });
    await tx.partnerReferral.updateMany({ where: { customerEmail: { in: from } }, data: { customerEmail: to } });
    await audit(tx, {
      actorId: input.actorId,
      action: "CUSTOMER_EMAIL_CHANGED",
      entityType: "WaitlistEntry",
      entityId: entry.id,
      data: { from, to, userId: user?.id ?? null },
    });
    return { name: entry.name, email: to, hasUser: Boolean(user) };
  });
}
