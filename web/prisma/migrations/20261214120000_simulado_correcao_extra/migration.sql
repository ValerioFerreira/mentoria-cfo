-- Simulados extras: a correção da redação além da do simulado da semana é paga (Pix de R$ 10 pelo Mercado Pago).

-- AlterTable
ALTER TABLE "Simulado" ADD COLUMN     "correctionPaidAt" TIMESTAMP(3),
ADD COLUMN     "extra" BOOLEAN NOT NULL DEFAULT false;

-- CreateTable
CREATE TABLE "SimuladoCorrectionCharge" (
    "id" TEXT NOT NULL,
    "simuladoId" TEXT NOT NULL,
    "amountCents" INTEGER NOT NULL,
    "status" "OnlineChargeStatus" NOT NULL DEFAULT 'PENDING',
    "providerPaymentId" TEXT,
    "qrCode" TEXT,
    "qrCodeBase64" TEXT,
    "ticketUrl" TEXT,
    "expiresAt" TIMESTAMP(3),
    "paidAt" TIMESTAMP(3),
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "SimuladoCorrectionCharge_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE UNIQUE INDEX "SimuladoCorrectionCharge_providerPaymentId_key" ON "SimuladoCorrectionCharge"("providerPaymentId");

-- CreateIndex
CREATE INDEX "SimuladoCorrectionCharge_simuladoId_status_idx" ON "SimuladoCorrectionCharge"("simuladoId", "status");

-- AddForeignKey
ALTER TABLE "SimuladoCorrectionCharge" ADD CONSTRAINT "SimuladoCorrectionCharge_simuladoId_fkey" FOREIGN KEY ("simuladoId") REFERENCES "Simulado"("id") ON DELETE CASCADE ON UPDATE CASCADE;
