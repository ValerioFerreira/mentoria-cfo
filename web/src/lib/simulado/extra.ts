// Regras dos simulados extras (puras, servem ao navegador e ao servidor).

/** Valor da correção de redação de um simulado além do da semana, em centavos (decisão do dono, 14/12/2026). */
export const EXTRA_CORRECTION_CENTS = 1000;

export const extraCorrectionPrice = () => (EXTRA_CORRECTION_CENTS / 100).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });

/** A entrega só é aceita depois do pagamento quando o simulado é extra e a redação tem texto. */
export function needsCorrectionPayment(s: { extra: boolean; correctionPaidAt: Date | null }, essayLines: number): boolean {
  return s.extra && !s.correctionPaidAt && essayLines > 0;
}

/** Texto gravado na redação de um simulado extra entregue sem a correção paga. */
export const UNPAID_CORRECTION_NOTE = "Redação não corrigida: a correção deste simulado extra não foi paga antes da entrega.";
