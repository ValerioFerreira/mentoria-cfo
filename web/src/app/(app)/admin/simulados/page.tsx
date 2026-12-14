import type { Metadata } from "next";
import Link from "next/link";
import { Badge, Card, EmptyState, PageHeader, SectionTitle, Stat } from "@/components/ui";
import { requireAdmin } from "@/lib/auth/dal";
import { db } from "@/lib/db";
import { APP_TIMEZONE } from "@/lib/plan-time";
import { fmtDeadline } from "@/lib/simulado/deadline";
import { simuladosEnabled } from "@/lib/simulado/flags";
import { examConfig } from "@/lib/simulado/score";

export const metadata: Metadata = { title: "Simulados" };

const fmtDay = new Intl.DateTimeFormat("pt-BR", { timeZone: APP_TIMEZONE, day: "2-digit", month: "2-digit" });
const STYLE_NAMES = { AOCP_DISSERTACAO: "AOCP (dissertação)", CEBRASPE_REDACAO: "Cebraspe (redação)" } as const;
const isLate = (due: Date | null) => !!due && due.getTime() < Date.now();

export default async function AdminSimuladosPage() {
  await requireAdmin();
  const include = {
    user: { select: { name: true, email: true } },
    essay: { select: { lineCount: true, score: true, maxScore: true } },
    session: { select: { score: true, total: true } },
  } as const;
  const pending = await db.simulado.findMany({ where: { status: "EM_CORRECAO" }, orderBy: { dueAt: "asc" }, include });
  const corrected = await db.simulado.findMany({ where: { status: "CORRIGIDO" }, orderBy: { releasedAt: "desc" }, take: 20, include });
  const running = await db.simulado.count({ where: { status: "EM_ANDAMENTO" } });
  const prompts = await db.essayPrompt.findMany({ select: { style: true, status: true, _count: { select: { essays: true } } } });
  const late = pending.filter((s) => isLate(s.dueAt)).length;

  return (
    <div className="space-y-6">
      <Link href="/admin" className="text-sm font-semibold text-primary">← Administração</Link>
      <PageHeader
        eyebrow="Painel"
        title="Simulados"
        info="Para corrigir, peça ao Claude: “corrija as redações pendentes”. Ele prepara as correções, mostra o resumo e só libera depois do seu OK."
      />
      {!simuladosEnabled() && (
        <Card tone="soft">
          <p className="text-sm">A página de Simulados está fechada para os alunos (variável SIMULADOS diferente de “on”).</p>
        </Card>
      )}
      <div className="grid gap-4 sm:grid-cols-3">
        <Stat label="Redações pendentes" value={pending.length} />
        <Stat label="Atrasadas" value={late} />
        <Stat label="Provas em andamento" value={running} />
      </div>

      <section aria-labelledby="fila">
        <SectionTitle id="fila">Fila de correção</SectionTitle>
        {pending.length === 0 ? (
          <EmptyState title="Nada a corrigir">As redações entregues aparecem aqui, pela ordem do prazo.</EmptyState>
        ) : (
          <ul className="space-y-2">
            {pending.map((s) => (
              <li key={s.id} className="flex flex-wrap items-center gap-3 rounded-2xl border border-border bg-surface p-4 shadow-card">
                <div className="min-w-0 flex-1">
                  <p className="text-sm font-semibold">{s.user.name ?? s.user.email}</p>
                  <p className="text-xs text-muted">
                    {examConfig(s.contest).title} · {s.essay?.lineCount ?? 0} linhas
                  </p>
                </div>
                <Badge tone={isLate(s.dueAt) ? "primary" : "warn"}>
                  {isLate(s.dueAt) ? "Atrasada: " : "Até "}
                  {s.dueAt ? fmtDeadline(s.dueAt) : "sem prazo"}
                </Badge>
              </li>
            ))}
          </ul>
        )}
      </section>

      {corrected.length > 0 && (
        <section aria-labelledby="corrigidos">
          <SectionTitle id="corrigidos">Últimos resultados</SectionTitle>
          <Card className="space-y-2">
            {corrected.map((s) => (
              <p key={s.id} className="flex flex-wrap justify-between gap-2 text-sm">
                <span>
                  {s.releasedAt ? fmtDay.format(s.releasedAt) : ""} · {s.user.name ?? s.user.email} · {examConfig(s.contest).title}
                </span>
                <span className="font-semibold tabular">
                  {s.session.score ?? 0}/{s.session.total}
                  {s.essay && ` · redação ${(s.essay.score ?? 0).toLocaleString("pt-BR")}/${s.essay.maxScore}`}
                </span>
              </p>
            ))}
          </Card>
        </section>
      )}

      <section aria-labelledby="temas">
        <SectionTitle id="temas" info="Os temas são aprovados no arquivo content/redacao/temas e chegam ao banco na publicação.">
          Temas de redação
        </SectionTitle>
        <div className="grid gap-4 sm:grid-cols-2">
          {(Object.keys(STYLE_NAMES) as (keyof typeof STYLE_NAMES)[]).map((style) => {
            const mine = prompts.filter((p) => p.style === style);
            return (
              <Card key={style} className="space-y-1">
                <p className="eyebrow">{STYLE_NAMES[style]}</p>
                <p className="text-sm">
                  {mine.filter((p) => p.status === "APPROVED").length} aprovados · {mine.filter((p) => p.status === "DRAFT").length} aguardando
                </p>
                <p className="text-xs text-muted">{mine.reduce((n, p) => n + p._count.essays, 0)} uso(s) em simulados</p>
              </Card>
            );
          })}
        </div>
      </section>
    </div>
  );
}
