// Parity: browser engine (web/engine.mjs) vs Python eval (evidence/eval.json)
// Run: node tests/parity.mjs   (exit 1 on any verdict/score drift)
import { analyze, checkPermission } from "../web/engine.mjs";
import { readFileSync } from "node:fs";

const ev = JSON.parse(readFileSync(new URL("../evidence/eval.json", import.meta.url)));
let drift = 0;
for (const row of ev.rows) {
  const v = analyze(row.text);
  if (v.score !== row.score || v.label !== row.verdict) {
    drift++;
    console.log(`DRIFT ${row.id} py=${row.verdict}/${row.score} js=${v.label}/${v.score}`);
  }
}
const perm = checkPermission("TradeBot", "trade", "unlimited", 0, "");
console.log(`parity: ${ev.rows.length - drift}/${ev.rows.length} identical verdicts; permission demo=${perm.label}/${perm.score}`);
process.exit(drift ? 1 : 0);
