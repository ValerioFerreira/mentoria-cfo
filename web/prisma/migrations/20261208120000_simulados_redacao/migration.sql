-- Simulados semanais com redação
CREATE TYPE "SimuladoLevel" AS ENUM ('FACIL', 'MEDIO', 'DIFICIL');
CREATE TYPE "SimuladoStatus" AS ENUM ('EM_ANDAMENTO', 'EM_CORRECAO', 'CORRIGIDO');
CREATE TYPE "EssayStyle" AS ENUM ('AOCP_DISSERTACAO', 'CEBRASPE_REDACAO');
CREATE TYPE "EssayPromptStatus" AS ENUM ('DRAFT', 'APPROVED', 'RETIRED');

CREATE TABLE "Simulado" (
    "id" TEXT NOT NULL,
    "userId" TEXT NOT NULL,
    "contest" "Contest" NOT NULL,
    "planContest" "Contest",
    "level" "SimuladoLevel" NOT NULL,
    "foreignLang" TEXT,
    "weekStart" DATE NOT NULL,
    "quotaKey" TEXT,
    "blueprint" JSONB NOT NULL,
    "status" "SimuladoStatus" NOT NULL DEFAULT 'EM_ANDAMENTO',
    "submittedAt" TIMESTAMP(3),
    "dueAt" TIMESTAMP(3),
    "releasedAt" TIMESTAMP(3),
    "resultSeenAt" TIMESTAMP(3),
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "Simulado_pkey" PRIMARY KEY ("id")
);

CREATE TABLE "EssayPrompt" (
    "id" TEXT NOT NULL,
    "style" "EssayStyle" NOT NULL,
    "title" TEXT NOT NULL,
    "axis" TEXT,
    "motivatingTexts" JSONB NOT NULL,
    "command" TEXT NOT NULL,
    "status" "EssayPromptStatus" NOT NULL DEFAULT 'DRAFT',
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "EssayPrompt_pkey" PRIMARY KEY ("id")
);

CREATE TABLE "SimuladoEssay" (
    "id" TEXT NOT NULL,
    "simuladoId" TEXT NOT NULL,
    "promptId" TEXT NOT NULL,
    "draft" TEXT NOT NULL DEFAULT '',
    "text" TEXT NOT NULL DEFAULT '',
    "lineCount" INTEGER NOT NULL DEFAULT 0,
    "textHash" TEXT,
    "maxScore" INTEGER NOT NULL,
    "score" DOUBLE PRECISION,
    "correction" JSONB,
    "correctedAt" TIMESTAMP(3),
    "correctorVersion" TEXT,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "SimuladoEssay_pkey" PRIMARY KEY ("id")
);

CREATE UNIQUE INDEX "Simulado_quotaKey_key" ON "Simulado"("quotaKey");
CREATE INDEX "Simulado_userId_weekStart_idx" ON "Simulado"("userId", "weekStart");
CREATE INDEX "Simulado_status_dueAt_idx" ON "Simulado"("status", "dueAt");
CREATE INDEX "EssayPrompt_style_status_idx" ON "EssayPrompt"("style", "status");
CREATE UNIQUE INDEX "SimuladoEssay_simuladoId_key" ON "SimuladoEssay"("simuladoId");

ALTER TABLE "Simulado" ADD CONSTRAINT "Simulado_userId_fkey" FOREIGN KEY ("userId") REFERENCES "User"("id") ON DELETE CASCADE ON UPDATE CASCADE;
ALTER TABLE "Simulado" ADD CONSTRAINT "Simulado_id_fkey" FOREIGN KEY ("id") REFERENCES "QuizSession"("id") ON DELETE CASCADE ON UPDATE CASCADE;
ALTER TABLE "SimuladoEssay" ADD CONSTRAINT "SimuladoEssay_simuladoId_fkey" FOREIGN KEY ("simuladoId") REFERENCES "Simulado"("id") ON DELETE CASCADE ON UPDATE CASCADE;
ALTER TABLE "SimuladoEssay" ADD CONSTRAINT "SimuladoEssay_promptId_fkey" FOREIGN KEY ("promptId") REFERENCES "EssayPrompt"("id") ON DELETE RESTRICT ON UPDATE CASCADE;
