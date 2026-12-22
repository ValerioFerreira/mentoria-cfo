import Link from "next/link";
import { hasUnseenSimuladoResult } from "@/lib/data/simulados";
import { simuladosEnabled } from "@/lib/simulado/flags";
import { LogOut, User as UserIcon } from "lucide-react";
import { AppearanceMenu } from "@/components/appearance-menu";
import { AppNav, type NavItem } from "@/components/app-nav";
import { PdfNewsModal } from "@/components/pdf-news-modal";
import { TimerWidget } from "@/components/timer-widget";
import { CFO_BM_PDF_NOTICE, PDF_NOTICE, REVISAO_SEMANAL_NOTICE, SIMULADOS_NOTICE, cfoBmPdfNoticePending, pdfNoticePending, revisaoSemanalNoticePending, simuladosNoticePending } from "@/lib/notices";
import { SimuladosModal } from "@/components/simulados-modal";
import { RevisaoSemanalModal } from "@/components/revisao-semanal-modal";
import { revisaoSemanalFor } from "@/lib/revisao-semanal";
import { CfoBmPdfModal } from "@/components/cfo-bm-pdf-modal";
import { db } from "@/lib/db";
import { requireUser } from "@/lib/auth/dal";
import { getTheme } from "@/lib/theme";
import { getUserContestSubtitle } from "@/lib/user-contest";
import { canUserAccessCoreFeatures } from "@/lib/system-settings";
import { logout } from "../(auth)/actions";
import { isTestUser } from "@/lib/test-user";
import { resetTestUser } from "@/lib/test-user-actions";

const LAUNCH_TIME = new Date("2026-10-10T20:00:00-03:00").getTime();
/** fora do componente: Date.now() direto no render viola a regra de pureza */
function hasLaunched() {
  return Date.now() >= LAUNCH_TIME;
}

const NAV: NavItem[] = [
  { href: "/", label: "Missão de hoje", short: "Hoje", icon: "today" },
  { href: "/semana", label: "Meta semanal", short: "Semana", icon: "week" },
  { href: "/plano", label: "Planejamento", short: "Plano", icon: "plan" },
  // página temporária do PDF de revisão semanal do CFO BM (só para quem estuda para ele; filtrada abaixo)
  { href: "/revisao-semanal", label: "Revisão semanal", short: "Revisão", icon: "weekly", dot: true },
  { href: "/questoes", label: "Questões", icon: "quiz" },
  { href: "/simulados", label: "Simulados", icon: "simulado" },
  { href: "/meus-resumos", label: "Meus resumos", short: "Resumos", icon: "notes" },
  { href: "/desempenho", label: "Desempenho", icon: "perf" },
  { href: "/pagamentos", label: "Pagamentos", icon: "billing" },
];

export default async function AppLayout({ children }: LayoutProps<"/">) {
  const user = await requireUser();
  const theme = await getTheme();
  const contestSubtitle = await getUserContestSubtitle(user.email);
  const canAccessCore = await canUserAccessCoreFeatures(user.role, user.id);

  const isLaunched = hasLaunched();
  if (user.role !== "ADMIN" && process.env.APP_ENABLED !== "true" && !isLaunched && !canAccessCore) {
    return (
      <main className="mx-auto flex min-h-screen max-w-xl flex-1 flex-col items-center justify-center gap-4 px-6 text-center">
        <h1 className="font-display text-3xl font-bold">Cadastro confirmado!</h1>
        <p className="text-on-surface-muted">
          Sua conta está criada. Avisaremos assim que o plano de estudos for liberado.
        </p>
        <form action={logout}>
          <button type="submit" className="cursor-pointer text-sm underline">
            Sair
          </button>
        </form>
      </main>
    );
  }

  // Se o aluno comum ainda não tiver acesso liberado, remove Planejamento, Questões e Simulados do menu
  const showRevisao = await revisaoSemanalFor(user);
  const baseNav = showRevisao ? NAV : NAV.filter((item) => item.href !== "/revisao-semanal");
  const userNav = canAccessCore
    ? baseNav
    : baseNav.filter(
        (item) =>
          item.href !== "/plano" &&
          item.href !== "/semana" &&
          item.href !== "/questoes" &&
          item.href !== "/simulados"
      );

  const newResult = canAccessCore && simuladosEnabled() && (await hasUnseenSimuladoResult(user.id));
  const nav: NavItem[] = (
    user.role === "ADMIN"
      ? [...baseNav.filter((item) => item.href !== "/pagamentos"), { href: "/admin", label: "Administração", icon: "admin" }]
      : user.isPartner
        // parceiro não contrata nem paga: sem "Pagamentos" no menu
        ? [...userNav.filter((item) => item.href !== "/pagamentos"), { href: "/parceria", label: "Minha parceria", icon: "partnership" }]
        : userNav
  ).map((item) => (item.href === "/simulados" && newResult ? { ...item, dot: true } : item));
  const name = user.name ?? user.email;
  // aviso dos PDFs próprios: uma vez, no primeiro acesso depois da atualização, para quem tem plano do CFOA
  const showPdfNotice = canAccessCore && user.role === "USER" && !user.isPartner && (await pdfNoticePending(user.id));
  // lançamento dos PDFs do CFO BM (acervo): uma vez, para quem estuda para o CFO BM; não disputa a tela com o aviso acima
  const showCfoBmNotice =
    !showPdfNotice && canAccessCore && user.role === "USER" && !user.isPartner && (await cfoBmPdfNoticePending(user.id, user.email));
  // revisão semanal do CFO BM (peça A): uma vez, no primeiro acesso; não disputa a tela com os avisos acima
  const showRevisaoNotice =
    !showPdfNotice && !showCfoBmNotice && showRevisao && canAccessCore && user.role === "USER" && !user.isPartner &&
    (await revisaoSemanalNoticePending(user));
  // lançamento dos simulados (peça A): uma vez, no primeiro acesso; um aviso por vez, depois dos anteriores
  const showSimuladosNotice =
    !showPdfNotice && !showCfoBmNotice && !showRevisaoNotice && simuladosEnabled() && canAccessCore && user.role === "USER" &&
    !user.isPartner && (await simuladosNoticePending(user.id));
  const needsCpf = showCfoBmNotice && !(await db.user.findUnique({ where: { id: user.id }, select: { cpf: true } }))?.cpf;

  const who = (
    <div className="space-y-2">
    <div className="flex items-center gap-2">
      <Link
        href="/perfil"
        className="group flex min-w-0 flex-1 items-center gap-2.5 rounded-lg p-1.5 transition hover:bg-white/10"
        title="Ver meu perfil e segurança"
      >
        <span
          className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-primary to-gold font-display text-base font-bold uppercase text-on-primary shadow-sm"
          aria-hidden
        >
          {name.trim().charAt(0)}
        </span>
        <span className="min-w-0 flex-1 text-left">
          <span className="block truncate text-xs font-semibold leading-tight text-on-ink group-hover:text-gold transition">
            {user.name ?? "Aluno"}
          </span>
          <span className="block truncate text-[11px] text-on-ink-muted">
            {user.email}
          </span>
        </span>
      </Link>
      <form action={logout} className="shrink-0">
        <button
          type="submit"
          title="Sair da conta"
          className="flex h-8 w-8 cursor-pointer items-center justify-center rounded-lg text-on-ink-muted transition hover:bg-white/10 hover:text-red-400"
        >
          <LogOut className="h-4 w-4" aria-hidden />
          <span className="sr-only">Sair</span>
        </button>
      </form>
    </div>
    {isTestUser(user.email) && (
      <form action={resetTestUser}>
        <button type="submit" className="w-full cursor-pointer rounded-lg border border-white/20 px-3 py-1.5 text-xs font-semibold text-on-ink transition hover:bg-white/10">
          Reiniciar usuário
        </button>
      </form>
    )}
    </div>
  );

  return (
    <>
      <AppNav items={nav} user={who} appearance={<AppearanceMenu initial={theme} inverse />} subtitle={contestSubtitle} />
      <div className="flex flex-1 flex-col lg:pl-64">
        <div className="sticky top-0 z-20 pointer-events-none hidden justify-end px-10 pt-4 lg:flex">
          <div className="pointer-events-auto">
            <AppearanceMenu initial={theme} />
          </div>
        </div>
        <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-6 pb-32 lg:px-10 lg:pb-24 lg:pt-4">{children}</main>
      </div>
      <TimerWidget />
      {showPdfNotice && <PdfNewsModal noticeId={PDF_NOTICE} />}
      {showCfoBmNotice && <CfoBmPdfModal noticeId={CFO_BM_PDF_NOTICE} needsCpf={needsCpf} />}
      {showRevisaoNotice && <RevisaoSemanalModal noticeId={REVISAO_SEMANAL_NOTICE} />}
      {showSimuladosNotice && <SimuladosModal noticeId={SIMULADOS_NOTICE} />}
    </>
  );
}
