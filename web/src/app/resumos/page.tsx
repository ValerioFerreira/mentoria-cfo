import type { CSSProperties } from "react";
import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { RESUMOS_EM_BREVE, RESUMOS_GRATIS, resumoHref } from "@/lib/resumos-gratis";
import { RevealOnScroll } from "./reveal";
import "./resumos-gratis.css";

// Página pública dos PDFs de revisão semanal (modelo 1B escolhido pelo dono; desenho em design/divulgacao/pagina-resumos/).
export const metadata: Metadata = {
  title: "Resumos grátis: o edital inteiro em 7 dias",
  description: "Mapas e resumos do edital inteiro em PDF, grátis e sem cadastro, para ler em 7 dias e reler toda semana.",
};

const IMG = "/divulgacao/resumos";

function DownloadIcon() {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d="M12 4v11m0 0 4.5-4.5M12 15l-4.5-4.5M5 19.5h14" />
    </svg>
  );
}

function ClockIcon() {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <circle cx="12" cy="12" r="9" />
      <path d="M12 7v5l3 2" />
    </svg>
  );
}

const delay = (i: number) => ({ "--i": i }) as CSSProperties;

export default function ResumosGratisPage() {
  const primeiros = RESUMOS_GRATIS.slice(0, 3);
  const demais = RESUMOS_GRATIS.slice(3);
  const card = (r: (typeof RESUMOS_GRATIS)[number], i: number) => (
    <article key={r.arquivo} className={`rg-card rg-reveal`} style={delay(i)} data-reveal>
      <h2 className="rg-title">{r.titulo}</h2>
      <div className="rg-cover">
        <Image src={r.capa} alt={`Capa do PDF do ${r.titulo}`} width={496} height={702} sizes="158px" />
      </div>
      <div className="rg-body">
        <a className={`rg-btn rg-primary`} href={resumoHref(r)} target="_blank" rel="noopener">
          <DownloadIcon />
          <span className="rg-lbl">
            Baixar grátis<small>PDF · {r.tamanho}</small>
          </span>
        </a>
      </div>
    </article>
  );
  return (
    <div className="rg-page">
      <header className="rg-hero">
        <div className="rg-wrap">
          <div className="rg-top">
            <Link className="rg-brand" href="/" aria-label="MentorIA — início">
              <span className="rg-tile">
                <Image src={`${IMG}/logo-mascote.png`} alt="" width={547} height={800} sizes="32px" priority />
              </span>
              <b>
                Missão Mentor<span className="rg-ia">IA</span>
              </b>
            </Link>
            <nav>
              <Link className={`rg-btn rg-ghost`} href="/login">
                Entrar
              </Link>
            </nav>
          </div>
          <div className="rg-inHero">
            <div className="rg-kick">PDF grátis · sem cadastro</div>
            <h1 className="rg-disp">
              O edital
              <br /> inteiro <em>em 7 dias</em>
            </h1>
            <p className="rg-lead">Mapas e resumos para reler toda semana.</p>
            <a className="rg-scrollHint" href="#pdfs">
              <i /> Escolha o seu concurso
            </a>
          </div>
        </div>
        <Image className="rg-mascot2" src={`${IMG}/foco-missao-cumprida.png`} alt="" width={747} height={900} sizes="400px" priority />
        <Image className="rg-mascot" src={`${IMG}/chama-revisao.png`} alt="" width={600} height={600} sizes="300px" priority />
        <div className="rg-tape" />
      </header>
      <main className="rg-wrap" id="pdfs">
        <section className="rg-cards" aria-label="PDFs para baixar e convite">
          {primeiros.map(card)}
          <article className={`rg-invite rg-reveal`} style={delay(3)} data-reveal>
            <div className="rg-inCard">
              <Image src={`${IMG}/chama-missao.png`} alt="" width={600} height={600} sizes="220px" />
              <h2 className="rg-disp">
                Quer ir <em>além?</em>
              </h2>
              <p>Plano diário e questões comentadas.</p>
              <Link className={`rg-btn rg-gold`} href="/concursos">
                Criar conta
              </Link>
            </div>
          </article>
          {demais.map(card)}
          {RESUMOS_EM_BREVE.map((t, i) => (
            <article key={t} className={`rg-card rg-soon rg-reveal`} style={delay(demais.length + i)} data-reveal>
              <h2 className="rg-title">{t}</h2>
              <div className="rg-cover">
                <div className="rg-ph" aria-hidden="true">
                  <span className="rg-phB">{t}</span>
                  <span className="rg-phT">Mapas e resumos do edital</span>
                  <i />
                </div>
              </div>
              <div className="rg-body">
                <span className={`rg-btn rg-soonBtn`} aria-disabled="true">
                  <ClockIcon />
                  Em breve
                </span>
              </div>
            </article>
          ))}
        </section>
        <footer className="rg-legal">
          <span>© MentorIA · missaomentoria.com.br</span>
          <nav>
            <Link href="/termos">Termos de Uso</Link>
            <Link href="/privacidade">Privacidade</Link>
          </nav>
        </footer>
      </main>
      <RevealOnScroll selector="[data-reveal]" />
    </div>
  );
}
