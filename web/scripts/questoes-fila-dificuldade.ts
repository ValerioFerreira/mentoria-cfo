// Fila da classificação de DIFICULDADE das questões (SÓ LEITURA no banco).
//
//   npx tsx scripts/questoes-fila-dificuldade.ts [--remoto] [--concurso K] [--por-lote 40] [--sem-reforco]
//
// Pool (espelha a montagem da prova, src/lib/simulado/build.ts): questões servíveis (servableStatuses), de múltipla escolha,
// nas disciplinas da prova (EXAM_CONFIGS), em trechos que o edital do concurso cobre. PRÓPRIAS = banca do concurso
// (contestBancas); REFORÇO = outras bancas e inéditas, só nos concursos de REFORCO_CONTESTS (`--sem-reforco` as tira).
// Cada questão entra uma vez: primeiro as próprias, na ordem CBMPE_OFICIAL → CBMPE_SOLDADO → PCPE_AGENTE → PMPE_OFICIAL →
// PMPE_SOLDADO → CBMPE_CFOA; depois o reforço, na mesma ordem. Lotes de reforço têm "-ref-" no nome e vêm depois dos
// próprios, das disciplinas com menos questões próprias por questão exigida para as com mais. Sai da fila quem já tem nota em
// content/questoes/dificuldade com o mesmo contentHash (texto mudou: volta).
//
// Grava:
//  - content/questoes/dificuldade/_fila.json: só agregados (por concurso, disciplina e lote);
//  - pipeline/.cache/questoes-dificuldade/<disciplina>__<lote>.json (fora do git): as questões do lote;
//  - pipeline/.cache/questoes-dificuldade/img/<sha>.png: figuras citadas nas questões.
// `--concurso K`: os pacotes trazem só o que falta do pool daquele concurso. Regerar a fila renomeia os lotes
// pendentes e apaga os pacotes antigos: rode só quando nenhum agente estiver com lote aberto.
import "dotenv/config";
import { existsSync, mkdirSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { REFORCO_CONTESTS, contestBancas } from "../src/lib/quiz/banca";
import { servableStatuses } from "../src/lib/quiz/servable";
import { EXAM_CONFIGS, type SupportedSimuladoContest } from "../src/lib/simulado-rules";
import { CONTEST_ORDER, DIFFICULTY_DIR, contentKey, loadDifficulties, subjectsOf } from "./lib/dificuldade";
import { openDb } from "./lib/dificuldade-db";

const args = process.argv.slice(2);
const remote = args.includes("--remoto");
const withRef = !args.includes("--sem-reforco");
const arg = (n: string) => (args.includes(n) ? args[args.indexOf(n) + 1] : undefined);
const PER_LOT = Number(arg("--por-lote") ?? 40);
if (!Number.isInteger(PER_LOT) || PER_LOT < 1) throw new Error("--por-lote deve ser um inteiro positivo");
const only = arg("--concurso") as SupportedSimuladoContest | undefined;
if (args.includes("--concurso") && !CONTEST_ORDER.includes(only!)) throw new Error(`--concurso deve ser um de: ${CONTEST_ORDER.join(", ")}`);

const ROOT = resolve(__dirname, "..", "..");
const CACHE_DIR = join(ROOT, "pipeline", ".cache", "questoes-dificuldade");
const IMG_RE = /\/q-img\/([0-9a-f]{64})/g;
const slug = (c: string) => c.toLowerCase().replace(/_/g, "-");

const db = openDb(remote);

interface Q {
  id: string;
  subjectId: string;
  segmentId: string;
  banca: string;
  key: string;
  topic: string | null;
  support: string | null;
  statement: string;
  options: { label: string; text: string; isCorrect: boolean }[];
}

/** Questões exigidas na prova do concurso para a disciplina (a língua estrangeira vale para inglês e espanhol). */
const required = (c: SupportedSimuladoContest, subjectId: string) =>
  EXAM_CONFIGS[c].subjects.find((s) => s.subjectId === subjectId || (s.subjectId === "FOREIGN_LANG" && subjectId.startsWith("lingua-") && ["lingua-inglesa", "lingua-espanhola"].includes(subjectId)))?.count ?? 1;

(async () => {
  // o .env local pode liberar rascunhos (SERVE_DRAFT_QUESTIONS); a produção serve só aprovadas
  if (remote) delete process.env.SERVE_DRAFT_QUESTIONS;
  const statuses = servableStatuses();
  const { entries, problems } = loadDifficulties();
  const subjects = [...new Set(CONTEST_ORDER.flatMap(subjectsOf))];

  await db.$transaction(
    async (tx) => {
      await tx.$executeRawUnsafe("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY");
      const bank: Q[] = [];
      for (const subjectId of subjects) {
        const rows = await tx.question.findMany({
          where: { subjectId, status: { in: statuses }, kind: "MULTIPLA_ESCOLHA" },
          select: {
            id: true, subjectId: true, segmentId: true, banca: true, contentHash: true, topic: true, support: true, statement: true,
            options: { select: { label: true, text: true, isCorrect: true }, orderBy: { label: "asc" } },
          },
        });
        for (const { contentHash, ...r } of rows) bank.push({ ...r, key: contentKey({ contentHash, ...r }) });
      }
      // intercala os trechos (1ª de cada trecho, depois a 2ª…): os primeiros lotes de uma disciplina já cobrem todos os assuntos
      bank.sort((a, b) => a.segmentId.localeCompare(b.segmentId) || a.id.localeCompare(b.id));
      const position = new Map<string, number>();
      const perSegment = new Map<string, number>();
      for (const q of bank) {
        const n = perSegment.get(q.segmentId) ?? 0;
        position.set(q.id, n);
        perSegment.set(q.segmentId, n + 1);
      }
      bank.sort((a, b) => position.get(a.id)! - position.get(b.id)! || a.segmentId.localeCompare(b.segmentId));

      // trechos que o edital de cada concurso cobre (disciplina sem nenhum trecho listado vale inteira, como na prova)
      const importance = await tx.segmentImportance.findMany({ where: { appears: true }, select: { contest: true, segmentId: true } });
      const inEdital = new Map<string, Set<string>>();
      for (const r of importance) inEdital.set(r.contest, (inEdital.get(r.contest) ?? new Set()).add(r.segmentId));
      const covered = (c: string, subjectId: string) => [...(inEdital.get(c) ?? [])].some((s) => s.startsWith(`${subjectId}/`));
      const coveredCache = new Map<string, boolean>();
      const allowed = (c: string, q: Q) => {
        const k = `${c}:${q.subjectId}`;
        if (!coveredCache.has(k)) coveredCache.set(k, covered(c, q.subjectId));
        return !coveredCache.get(k) || inEdital.get(c)!.has(q.segmentId);
      };

      const classified = (q: Q) => entries.get(q.id)?.contentHash === q.key;
      const stale = bank.filter((q) => entries.has(q.id) && !classified(q)).length;
      const hasRef = (c: SupportedSimuladoContest) => withRef && REFORCO_CONTESTS.includes(c);
      const poolOf = (c: SupportedSimuladoContest, kind: "own" | "ref") => {
        if (kind === "ref" && !hasRef(c)) return [];
        const bs = new Set(contestBancas(c));
        const subs = new Set(subjectsOf(c));
        return bank.filter((q) => subs.has(q.subjectId) && bs.has(q.banca) === (kind === "own") && allowed(c, q));
      };

      // ---------- agregados e fila (cada questão uma vez; próprias antes do reforço) ----------
      const taken = new Set<string>();
      const claim = (kind: "own" | "ref") =>
        Object.fromEntries(
          CONTEST_ORDER.map((c) => {
            const mine = poolOf(c, kind).filter((q) => !classified(q) && !taken.has(q.id));
            for (const q of mine) taken.add(q.id);
            return [c, mine];
          }),
        ) as Record<SupportedSimuladoContest, Q[]>;
      const ownClaims = claim("own");
      const refClaims = claim("ref");
      const concursos = CONTEST_ORDER.map((contest) => {
        const own = poolOf(contest, "own");
        const ref = poolOf(contest, "ref");
        const disciplinas = Object.fromEntries(
          subjectsOf(contest).map((s) => {
            const ofS = (list: Q[]) => list.filter((q) => q.subjectId === s);
            const done = [...ofS(own), ...ofS(ref)].filter(classified);
            const niveis = { 1: 0, 2: 0, 3: 0 };
            for (const q of done) niveis[entries.get(q.id)!.nivel]++;
            return [s, {
              exigidas: required(contest, s), pool: ofS(own).length, reforco: ofS(ref).length, classificadas: done.length, niveis,
              naFila: ofS(ownClaims[contest]).length, naFilaReforco: ofS(refClaims[contest]).length,
            }];
          }),
        );
        return {
          contest, pool: own.length, reforco: ref.length, classificadas: [...own, ...ref].filter(classified).length,
          naFila: ownClaims[contest].length, naFilaReforco: refClaims[contest].length, disciplinas,
        };
      });

      // ---------- lotes ----------
      type Lote = { id: string; concurso: SupportedSimuladoContest; disciplina: string; reforco: boolean; arquivo: string; questoes: Q[]; escassez: number };
      const lotes: Lote[] = [];
      const makeLotes = (contest: SupportedSimuladoContest, kind: "own" | "ref", list: Q[]) => {
        for (const disc of subjectsOf(contest)) {
          const ofDisc = list.filter((q) => q.subjectId === disc);
          if (!ofDisc.length) continue;
          const parts = Math.ceil(ofDisc.length / PER_LOT);
          const size = Math.ceil(ofDisc.length / parts);
          const escassez = poolOf(contest, "own").filter((q) => q.subjectId === disc).length / required(contest, disc);
          let n = 0;
          for (let k = 0; k < parts; k++) {
            let name: string;
            do name = `${slug(contest)}${kind === "ref" ? "-ref" : ""}-${String(++n).padStart(3, "0")}`;
            while (existsSync(join(DIFFICULTY_DIR, disc, `${name}.json`)));
            lotes.push({
              id: `${disc}/${name}`, concurso: contest, disciplina: disc, reforco: kind === "ref",
              arquivo: `content/questoes/dificuldade/${disc}/${name}.json`, questoes: ofDisc.slice(k * size, (k + 1) * size), escassez,
            });
          }
        }
      };
      const selected = only ? [only] : CONTEST_ORDER;
      for (const c of selected) makeLotes(c, "own", only ? poolOf(c, "own").filter((q) => !classified(q)) : ownClaims[c]);
      const refStart = lotes.length;
      for (const c of selected) makeLotes(c, "ref", only ? poolOf(c, "ref").filter((q) => !classified(q)) : refClaims[c]);
      // reforço: primeiro as disciplinas em que a banca do concurso tem menos questões por questão exigida na prova
      const refLotes = lotes.splice(refStart).sort((a, b) => a.escassez - b.escassez);
      lotes.push(...refLotes);

      // ---------- pacotes e figuras ----------
      mkdirSync(join(CACHE_DIR, "img"), { recursive: true });
      for (const f of readdirSync(CACHE_DIR).filter((x) => x.endsWith(".json"))) rmSync(join(CACHE_DIR, f));
      const figuresOf = (q: Q) => [...new Set([q.statement, q.support ?? "", ...q.options.map((o) => o.text)].flatMap((t) => [...t.matchAll(IMG_RE)].map((m) => m[1])))];
      const imgIds = [...new Set(lotes.flatMap((l) => l.questoes.flatMap(figuresOf)))];
      const missing = imgIds.filter((id) => !existsSync(join(CACHE_DIR, "img", `${id}.png`)));
      for (let i = 0; i < missing.length; i += 100) {
        for (const im of await tx.questionImage.findMany({ where: { id: { in: missing.slice(i, i + 100) } }, select: { id: true, data: true } })) {
          writeFileSync(join(CACHE_DIR, "img", `${im.id}.png`), Buffer.from(im.data));
        }
      }
      for (const l of lotes) {
        const pkg = {
          lote: l.id, concurso: l.concurso, disciplina: l.disciplina, reforco: l.reforco, arquivoDeSaida: l.arquivo,
          questoes: l.questoes.map((q) => ({
            id: q.id, contentHash: q.key, assunto: q.topic, textoBase: q.support, enunciado: q.statement,
            alternativas: q.options.map((o) => ({ letra: o.label, texto: o.text })),
            gabarito: q.options.find((o) => o.isCorrect)?.label ?? null,
            figuras: figuresOf(q).map((id) => `pipeline/.cache/questoes-dificuldade/img/${id}.png`),
          })),
        };
        writeFileSync(join(CACHE_DIR, `${l.id.replace("/", "__")}.json`), JSON.stringify(pkg, null, 1));
      }

      const sum = (f: (l: Lote) => boolean) => lotes.filter(f).reduce((n, l) => n + l.questoes.length, 0);
      const fila = {
        destino: remote ? "remoto" : "local",
        geradoEm: new Date().toISOString(),
        status: statuses,
        porLote: PER_LOT,
        reforco: withRef,
        totais: {
          noPool: new Set(CONTEST_ORDER.flatMap((c) => [...poolOf(c, "own"), ...poolOf(c, "ref")].map((q) => q.id))).size,
          classificadas: bank.filter(classified).length,
          naFila: taken.size,
          naFilaPropria: CONTEST_ORDER.reduce((n, c) => n + ownClaims[c].length, 0),
          naFilaReforco: CONTEST_ORDER.reduce((n, c) => n + refClaims[c].length, 0),
          desatualizadas: stale,
        },
        concursos,
        pacotes: { concurso: only ?? "todos", lotes: lotes.length, questoes: sum(() => true), proprias: sum((l) => !l.reforco), reforco: sum((l) => l.reforco), figuras: imgIds.length },
        lotes: lotes.map((l) => ({ id: l.id, concurso: l.concurso, reforco: l.reforco, questoes: l.questoes.length, figuras: l.questoes.filter((q) => figuresOf(q).length).length })),
        problemasNosArquivos: problems,
      };
      mkdirSync(DIFFICULTY_DIR, { recursive: true });
      writeFileSync(join(DIFFICULTY_DIR, "_fila.json"), JSON.stringify(fila, null, 1) + "\n");
      console.log(
        JSON.stringify(
          {
            ...fila,
            concursos: concursos.map((c) => ({ contest: c.contest, pool: c.pool, reforco: c.reforco, classificadas: c.classificadas, naFila: c.naFila, naFilaReforco: c.naFilaReforco })),
            lotes: fila.lotes.length,
            problemasNosArquivos: problems.length,
          },
          null,
          1,
        ),
      );
    },
    { timeout: 600_000, maxWait: 60_000 },
  );
  await db.$disconnect();
})().catch(async (e) => {
  console.error(e);
  await db.$disconnect();
  process.exitCode = 1;
});
