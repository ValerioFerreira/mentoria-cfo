// Cota semanal dos simulados: um por semana, renovada no sábado (horário de Recife), sem acumular.
import { addDaysISO, dayOfWeekIndex, todayISO } from "@/lib/plan-time";

/** Sábado (AAAA-MM-DD) que abriu a semana de cota em que `now` está. */
export function simuladoWeekStart(now: Date = new Date()): string {
  const today = todayISO(now);
  // dayOfWeekIndex: 0 = segunda … 5 = sábado, 6 = domingo
  return addDaysISO(today, -((dayOfWeekIndex(today) + 2) % 7));
}

/** Próximo sábado em que a cota renova. */
export function nextSimuladoSaturday(now: Date = new Date()): string {
  return addDaysISO(simuladoWeekStart(now), 7);
}

/** Valor de `Simulado.quotaKey`: único no banco, então dois cliques simultâneos não criam dois simulados. */
export function quotaKey(userId: string, now: Date = new Date()): string {
  return `${userId}:${simuladoWeekStart(now)}`;
}
