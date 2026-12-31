import { DatabaseSync } from "node:sqlite";
import fs from "node:fs";
import path from "node:path";
import { isProvenTradingWallet, isContainerWallet, tradingVolumeUsd } from "../src/discovery/relayDetect.ts";
const DIR = path.dirname(new URL(import.meta.url).pathname); const OUT = path.join(DIR, "../../exports-2026-12-31");
const db = new DatabaseSync(path.join(DIR, "../data/tracker.db"), { readOnly: true });
const groups = db.prepare("select id, display_name from tracked_groups").all() as any[];
const all: any[] = []; const report: any = {};
for (const g of groups) {
  const t = String(g.display_name);
  const rows = db.prepare("select * from wallet_nodes where group_id=?").all(g.id) as any[];
  const node = (r: any) => ({ role: r.role, userStatus: r.user_status, ownershipVerdict: r.ownership_verdict, tradeBuys7d: r.trade_buys_7d, tradeSells7d: r.trade_sells_7d, tradeVolumeUsd30d: r.trade_volume_usd_30d, relayVolumeUsd30d: r.relay_volume_usd_30d, relayTrips7d: r.relay_trips_7d });
  const main = rows.find(r => r.role === "seed");
  const vol = (r: any) => tradingVolumeUsd(node(r));
  const proven = rows.filter(r => isProvenTradingWallet(node(r)));
  const sides = proven.filter(r => isContainerWallet(node(r))).sort((a, b) => vol(b) - vol(a));
  const trades = proven.filter(r => !isContainerWallet(node(r))).sort((a, b) => vol(b) - vol(a));
  const trading = [...sides, ...trades];
  const entry = (addr: string, name: string) => ({ trackedWalletAddress: addr, name, emoji: "🟢", alertsOnToast: true, alertsOnBubble: true, alertsOnFeed: true, groups: [t], sound: "none", highlightColor: null });
  const list = [entry(main.address, `${t} · Main`), ...sides.map((r, i) => entry(r.address, `${t} · Side ${i + 1}`)), ...trades.map((r, i) => entry(r.address, `${t} · Trade ${i + 1}`))];
  fs.writeFileSync(path.join(OUT, `axiom-import-${t}.json`), JSON.stringify(list, null, 2) + "\n");
  all.push(...list);
  report[t] = trading.map(r => ({ seq: r.wallet_seq, addr: r.address.slice(0, 8), vol: Math.round(tradingVolumeUsd(node(r))), side: isContainerWallet(node(r)) }));
}
fs.writeFileSync(path.join(OUT, "axiom-import-all-three.json"), JSON.stringify(all, null, 2) + "\n");
console.log(JSON.stringify(report));
