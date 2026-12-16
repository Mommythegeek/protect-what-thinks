// Check of 6 December 2026: rerun the leave test (leave-test/index.html, owned by the tool stream) on several seeds.
// Reads the page's own simulation code. Changes nothing in leave-test/.
// Run from the repository root: node stress-tests/leave_test_replication.mjs [path to index.html] [seeds, comma separated]
// Added 16 December 2026: cLeave is read where the agent left, which can be before the common leave step. The last block reads capacity at the common step too.
// If the page defines the parameters gate and gamma (v0.6 and later), the success-gated variants are run too.
import { readFileSync } from "node:fs"; import vm from "node:vm";
const html = readFileSync(process.argv[2] || "leave-test/index.html", "utf8");
const js = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const ctx = {}; vm.createContext(ctx);
vm.runInContext(js + "\nthis.api={DEFAULTS,runAll,runOne,draws,rng};", ctx);
const { DEFAULTS, runAll, runOne, draws, rng } = ctx.api;
const presets = { calm: {}, fragile: { c0: 0.1 }, needs: { c0: 0.1, pShock: 0.06, alpha: 0.002 }, rough: { sigma: 0.35 }, roughloose: { sigma: 0.35, epsBar: 0.15 }, mislead: { bias: 0.8 } };
const gated = "gate" in DEFAULTS;
const variants = gated ? [{}, { gate: 1, gamma: 0 }, { gate: 1, gamma: 0.012 }, { gate: 1, gamma: 0.05 }] : [{}];
const seeds = (process.argv[3] || "7,1,2").split(",").map(Number);
const pc = x => (x * 100).toFixed(0) + "%";
for (const seed of seeds) {
  console.log("seed " + seed + (gated ? "   columns: (N3) as written | gate, gamma 0 | gate, gamma 0.012 | gate, gamma 0.05" : ""));
  for (const [n, o] of Object.entries(presets)) {
    let line = n.padEnd(11);
    for (const v of variants) {
      const r = runAll({ ...DEFAULTS, ...o, ...v, seed });
      const ks = Object.keys(r).sort((a, b) => r[b].cLeave - r[a].cLeave);
      line += ` | nobody helps: capacity ${r.watch.cLeave.toFixed(2)}, rank ${ks.indexOf("watch") + 1} of ${ks.length}`;
      if (n === "rough") {
        const s = runAll({ ...DEFAULTS, ...o, ...v, seed, fsStop: 1 });
        line += ` [paper's agent: work ${pc(r.care.meanR)}, capacity ${r.care.cLeave.toFixed(2)}, left alone ${pc(r.care.leftOwn)}; if the fail-safe stops: work ${pc(s.care.meanR)}, capacity ${s.care.cLeave.toFixed(2)}, left alone ${pc(s.care.leftOwn)}]`;
      }
    }
    console.log(line);
  }
}
// Capacity of the paper's agent at the common leave step (start of step p.leave), rough life, both fail-safe readings.
for (const seed of seeds) for (const fsStop of [0, 1]) {
  const p = { ...DEFAULTS, sigma: 0.35, seed, fsStop }, rand = rng(seed); let atLeft = 0, atCommon = 0; const lefts = [];
  for (let i = 0; i < p.runs; i++) { const o = runOne("care", p, draws(p, rand), true); atLeft += o.cLeave; atCommon += o.tr.c[p.leave - 1]; if (o.left < p.leave) lefts.push(o.left); }
  lefts.sort((a, b) => a - b);
  console.log(`seed ${seed}, fail-safe ${fsStop ? "stops" : "human takes over"}: capacity where the agent left ${(atLeft / p.runs).toFixed(2)}, at step ${p.leave} ${(atCommon / p.runs).toFixed(2)}; left on its own in ${pc(lefts.length / p.runs)} of runs, median step ${lefts.length ? lefts[lefts.length >> 1] : "none"}`);
}
