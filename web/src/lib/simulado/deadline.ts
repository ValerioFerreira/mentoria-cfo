// Prazo da correção: 72 horas úteis = horas corridas dentro de dias úteis (segunda a sexta, sem feriados), em Recife.
import { addDaysISO, APP_TIMEZONE, dayOfWeekIndex, todayISO } from "@/lib/plan-time";

export const CORRECTION_BUSINESS_HOURS = 72;
const HOUR = 3_600_000;

/** Nacionais, estadual de PE (6/3) e municipais do Recife (24/6, 16/7, 8/12). MM-DD. */
const FIXED_HOLIDAYS = new Set([
  "01-01", "03-06", "04-21", "05-01", "06-24", "07-16", "09-07", "10-12", "11-02", "11-15", "11-20", "12-08", "12-25",
]);

/** Domingo de Páscoa (calendário gregoriano). */
export function easterISO(year: number): string {
  const a = year % 19;
  const b = Math.floor(year / 100);
  const c = year % 100;
  const d = Math.floor(b / 4);
  const e = b % 4;
  const f = Math.floor((b + 8) / 25);
  const g = Math.floor((b - f + 1) / 3);
  const h = (19 * a + b - d - g + 15) % 30;
  const i = Math.floor(c / 4);
  const k = c % 4;
  const l = (32 + 2 * e + 2 * i - h - k) % 7;
  const m = Math.floor((a + 11 * h + 22 * l) / 451);
  const month = Math.floor((h + l - 7 * m + 114) / 31);
  const day = ((h + l - 7 * m + 114) % 31) + 1;
  return `${year}-${String(month).padStart(2, "0")}-${String(day).padStart(2, "0")}`;
}

export function isBusinessDay(iso: string): boolean {
  if (dayOfWeekIndex(iso) >= 5) return false;
  if (FIXED_HOLIDAYS.has(iso.slice(5))) return false;
  const easter = easterISO(Number(iso.slice(0, 4)));
  // Carnaval (segunda e terça), Sexta-feira Santa e Corpus Christi
  return ![-48, -47, -2, 60].some((d) => addDaysISO(easter, d) === iso);
}

/** Recife não tem horário de verão: UTC−3 o ano todo. */
const startOfDay = (iso: string) => new Date(`${iso}T00:00:00-03:00`).getTime();

export function addBusinessHours(from: Date, hours: number = CORRECTION_BUSINESS_HOURS): Date {
  let cursor = from.getTime();
  let left = hours * HOUR;
  while (left > 0) {
    const day = todayISO(new Date(cursor));
    const end = startOfDay(addDaysISO(day, 1));
    if (!isBusinessDay(day)) {
      cursor = end;
      continue;
    }
    const step = Math.min(left, end - cursor);
    cursor += step;
    left -= step;
  }
  return new Date(cursor);
}

/** "sex., 11/12, às 14h00". Prazo que cai à meia-noite aparece como 23h59 do dia anterior. */
export function fmtDeadline(due: Date): string {
  const p = new Intl.DateTimeFormat("pt-BR", {
    timeZone: APP_TIMEZONE, weekday: "short", day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23",
  });
  const midnight = p.formatToParts(due).filter((x) => x.type === "hour" || x.type === "minute").every((x) => Number(x.value) === 0);
  const parts = Object.fromEntries(p.formatToParts(midnight ? new Date(due.getTime() - 60_000) : due).map((x) => [x.type, x.value]));
  return `${parts.weekday} ${parts.day}/${parts.month}, às ${parts.hour}h${parts.minute}`;
}
