import { FileText } from "lucide-react";
import type { Metadata } from "next";
import Image from "next/image";
import { notFound } from "next/navigation";
import { LinkButton } from "@/components/ui";
import { requireUser } from "@/lib/auth/dal";
import { REVISAO_PDF, revisaoSemanalFor } from "@/lib/revisao-semanal";

export const metadata: Metadata = { title: "Revisão semanal" };

/** Página temporária: a arte de divulgação e o PDF (sem carimbo, gratuito e de livre reprodução). */
export default async function RevisaoSemanalPage() {
  const user = await requireUser();
  if (!(await revisaoSemanalFor(user))) notFound();
  return (
    <div className="mx-auto flex max-w-md flex-col gap-4">
      <a href={REVISAO_PDF.href} target="_blank" rel="noopener" className="block overflow-hidden rounded-2xl shadow-lg">
        <Image
          src="/divulgacao/revisao-semanal.jpg"
          alt="Revisão semanal do CFO BM: o edital inteiro em 7 dias, em mapas e resumos num só PDF."
          width={1080}
          height={1350}
          priority
          className="h-auto w-full"
        />
      </a>
      <LinkButton href={REVISAO_PDF.href} target="_blank" rel="noopener" size="lg" prefetch={false}>
        <FileText className="h-5 w-5" aria-hidden /> Abrir o PDF
      </LinkButton>
    </div>
  );
}
