// Sigilo: respostas de um simulado só aparecem (Desempenho, Questões, comunidade) depois de liberado o resultado.
import type { Prisma } from "@/generated/prisma/client";

/** Sessões cujo acerto já pode ser mostrado: tudo que não é simulado e os simulados liberados. */
export const releasedSessionWhere = {
  OR: [{ simulado: { is: null } }, { simulado: { is: { releasedAt: { not: null } } } }],
} satisfies Prisma.QuizSessionWhereInput;
