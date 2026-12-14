import type { Metadata } from "next";
import Link from "next/link";
import { ChevronRight, Clock, FileText, Trophy } from "lucide-react";
import { FeatureLockedView } from "@/components/feature-locked-view";
import { SimuladoStart, type StartContest } from "@/components/simulado-start";
import { Badge, Card, EmptyState, LinkButton, PageHeader, SectionTitle } from "@/components/ui";
import { requireUser } from "@/lib/auth/dal";
import { getSimuladoHome, type SimuladoSummary } from "@/lib/data/simulados";
import { APP_TIMEZONE, shortDate } from "@/lib/plan-time";
import { CORRECTION_BUSINESS_HOURS, fmtDeadline } from "@/lib/simulado/deadline";
import { simuladosEnabled } from "@/lib/simulado/flags";
import { examConfig, hasForeignLanguage } from "@/lib/simulado/score";
import { canUserAccessCoreFeatures } from "@/lib/system-settings";

export const metadata: Metadata = {
  title: "Simulados",
  description: "Um simulado por semana no formato da prova do seu concurso, com redação corrigida.",
};

const fmtHour = new Intl.DateTimeFormat("pt-BR", { timeZone: APP_TIMEZONE, hour: "2-digit", minute: "2-digit" });
const fmtDay = new Intl.DateTimeFormat("pt-BR", { timeZone: APP_TIMEZONE, day: "2-digit", month: "2-digit", year: "numeric" });

export default async function SimuladosPage() {
  const user = await requireUser();

  if (!simuladosEnabled()) {
    return (
      <div className="space-y-8">
        <PageHeader eyebrow="Em breve" title="Simulados" />
        <Card className="mx-auto max-w-2xl space-y-3 p-8 text-center sm:p-10">
          <Badge tone="warn" className="mx-auto">Em breve</Badge>
          <h2 className="font-display text-2xl font-bold uppercase">Estamos preparando os simulados</h2>
          <p className="text-sm text-muted">As demais áreas da plataforma continuam disponíveis.</p>
        </Card>
      </div>
    );
  }

  if (!(await canUserAccessCoreFeatures(user.role, user.id))) {
    return <FeatureLockedView moduleName="Simulados" description="Os simulados são liberados junto com o seu plano de estudos." />;
  }

  const home = await getSimuladoHome(user);
  const contests: StartContest[] = home.options.contests.map((c) => {
    const config = examConfig(c);
    return {
      contest: c,
      title: config.title,
      questions: config.totalQuestions,
      durationMinutes: config.durationMinutes,
      essay: config.essay ? { minLines: config.essay.minLines, maxLines: config.essay.maxLines } : null,
      foreign: hasForeignLanguage(c),
    };
  });

  return (
    <div className="space-y-8">
      <PageHeader
        eyebrow="Condições de prova"
        title="Simulados"
        info={
          <>
            Um simulado por semana, no formato da prova do seu concurso, com a correção da redação incluída. A cota renova no sábado e
            não acumula; simulados extras são livres, mas a correção da redação deles é paga à parte. O gabarito só aparece
            depois da correção: com redação, em até {CORRECTION_BUSINESS_HOURS} horas úteis. O simulado não altera o seu planejamento.
          </>
        }
      />

      {home.running ? (
        <Card className="flex flex-wrap items-center justify-between gap-4">
          <div className="min-w-0">
            <p className="eyebrow">Em andamento</p>
            <p className="font-display text-2xl font-bold uppercase">{home.running.title}</p>
            <p className="mt-1 flex items-center gap-1.5 text-sm text-muted">
              <Clock className="h-4 w-4" aria-hidden /> O tempo termina em {fmtDay.format(home.running.endsAt)}, às{" "}
              {fmtHour.format(home.running.endsAt)}.
            </p>
          </div>
          <LinkButton href={`/simulados/${home.running.id}`} size="lg">
            Continuar a prova
          </LinkButton>
        </Card>
      ) : home.weekUsed ? (
        <>
          <Card className="space-y-1">
            <p className="eyebrow">Simulado da semana</p>
            <p className="font-display text-2xl font-bold uppercase">Já realizado</p>
            <p className="text-sm text-muted">
              O próximo, com a correção da redação incluída, fica disponível no sábado, {shortDate(home.nextSaturday)}.
            </p>
          </Card>
          <SimuladoStart contests={contests} defaultForeignLang={home.foreignLang} extra />
        </>
      ) : (
        <SimuladoStart contests={contests} defaultForeignLang={home.foreignLang} />
      )}

      <section aria-labelledby="meus-simulados">
        <SectionTitle id="meus-simulados">Meus simulados</SectionTitle>
        {home.list.length === 0 ? (
          <EmptyState icon={<Trophy className="h-6 w-6" aria-hidden />} title="Nenhum simulado ainda">
            O primeiro aparece aqui assim que você começar.
          </EmptyState>
        ) : (
          <ul className="space-y-2">
            {home.list.map((s) => (
              <li key={s.id}>
                <SimuladoRow s={s} />
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}

function SimuladoRow({ s }: { s: SimuladoSummary }) {
  const href = s.status === "EM_ANDAMENTO" ? `/simulados/${s.id}` : `/simulados/resultado/${s.id}`;
  return (
    <Link href={href} className="card-hover flex flex-wrap items-center gap-3 rounded-2xl border border-border bg-surface p-4 shadow-card">
      <FileText className="h-5 w-5 shrink-0 text-muted" aria-hidden />
      <div className="min-w-0 flex-1">
        <p className="truncate text-sm font-semibold">{s.title}</p>
        <p className="text-xs text-muted">
          {fmtDay.format(s.createdAt)}
          {s.status === "EM_CORRECAO" && s.dueAt && <> · correção até {fmtDeadline(s.dueAt)}</>}
        </p>
      </div>
      {s.result ? (
        <div className="text-right">
          <p className="font-display text-xl font-bold leading-none tabular">
            {s.result.correct}/{s.result.total}
          </p>
          <p className="text-xs text-muted">
            {s.result.percent}%{s.result.essay && <> · redação {s.result.essay.score.toLocaleString("pt-BR")}/{s.result.essay.max}</>}
          </p>
        </div>
      ) : null}
      <Badge tone={s.status === "CORRIGIDO" ? (s.unseen ? "primary" : "ok") : s.status === "EM_CORRECAO" ? "warn" : "gold"}>
        {s.status === "CORRIGIDO" ? (s.unseen ? "Resultado novo" : "Corrigido") : s.status === "EM_CORRECAO" ? "Em correção" : "Em andamento"}
      </Badge>
      <ChevronRight className="h-4 w-4 shrink-0 text-muted" aria-hidden />
    </Link>
  );
}
