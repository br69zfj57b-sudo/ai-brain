"""Graph JSON and clean desktop HTML bubble map generator (no crossed-line spaghetti)."""

from __future__ import annotations

import json
import math
from pathlib import Path

from brain.markdown_io import atomic_write_text
from brain.store import BrainStore
from brain.timeutil import now_berlin


def build_graph_data(store: BrainStore) -> dict[str, object]:
    traders = []
    for r in store.conn.execute("SELECT note_id, title, meta_json, rel_path FROM notes WHERE category = 'people' ORDER BY note_id"):
        meta = json.loads(r["meta_json"])
        traders.append(
            {
                "id": r["note_id"],
                "type": "trader",
                "label": meta.get("display_name") or r["note_id"],
                "seed_wallets": [s for s in meta.get("seed_wallets", "").split(",") if s],
                "proven_count": int(meta.get("proven_wallets") or 0),
                "unproven_count": int(meta.get("unproven_wallets") or 0),
                "path": r["rel_path"],
            }
        )

    wallets = []
    wallet_by_id: dict[str, dict] = {}
    for r in store.conn.execute("SELECT note_id, title, status, meta_json, rel_path FROM notes WHERE category = 'wallets' ORDER BY note_id"):
        meta = json.loads(r["meta_json"])
        trader_list = [t for t in meta.get("traders", "").split(",") if t]
        w = {
            "id": r["note_id"],
            "type": "wallet",
            "address": meta.get("address") or r["note_id"],
            "short_addr": f"{r['note_id'][:6]}...{r['note_id'][-4:]}" if len(r["note_id"]) > 12 else r["note_id"],
            "label": meta.get("label") or meta.get("role") or "Wallet",
            "role": meta.get("role") or "",
            "wallet_seq": meta.get("wallet_seq") or "",
            "status": r["status"],
            "traders": trader_list,
            "shared": len(trader_list) > 1,
            "vol_30d_usd": float(meta.get("vol_30d_usd") or 0.0),
            "proven_links": int(meta.get("proven_links") or 0),
            "path": r["rel_path"],
        }
        wallets.append(w)
        wallet_by_id[w["id"]] = w

    edges = []
    seen_edges: set[tuple[str, str, str]] = set()
    for w in wallets:
        for t in w["traders"]:
            key = (t, w["id"], "owns")
            if key not in seen_edges:
                seen_edges.add(key)
                edges.append({"source": t, "target": w["id"], "kind": "ownership", "status": w["status"]})

    for r in store.conn.execute("SELECT from_note_id, to_target FROM links"):
        src, dst = r["from_note_id"], r["to_target"]
        if src in wallet_by_id and dst in wallet_by_id and src != dst:
            a, b = (src, dst) if src < dst else (dst, src)
            key = (a, b, "wallet_link")
            if key not in seen_edges:
                seen_edges.add(key)
                edges.append({"source": a, "target": b, "kind": "wallet_link", "status": "proven"})

    return {
        "generated_at": now_berlin(),
        "counts": {
            "traders": len(traders),
            "wallets_total": len(wallets),
            "wallets_proven": sum(1 for w in wallets if w["status"] == "proven"),
            "wallets_unproven": sum(1 for w in wallets if w["status"] != "proven"),
            "edges": len(edges),
        },
        "traders": traders,
        "wallets": wallets,
        "edges": edges,
    }


def _compute_layout(graph: dict[str, object]) -> dict[str, object]:
    """Compute a clean 3-cluster non-overlapping desktop layout (1440x860 canvas)."""
    traders: list[dict] = graph["traders"]  # type: ignore[assignment]
    wallets: list[dict] = graph["wallets"]  # type: ignore[assignment]

    width, height = 1440, 860
    n_t = max(len(traders), 1)
    if n_t == 3:
        centers = [(285.0, 445.0), (720.0, 445.0), (1155.0, 445.0)]
    else:
        step = width / (n_t + 1)
        centers = [(step * (i + 1), 445.0) for i in range(n_t)]

    palette = ["#2563eb", "#0d9488", "#7c3aed", "#d97706", "#db2777"]
    hub_pos: dict[str, tuple[float, float]] = {}
    placed_nodes: list[dict] = []
    placed_edges: list[dict] = []

    seed_set: set[str] = set()
    for t in traders:
        seed_set.update(t["seed_wallets"])

    shared_wallets = [w for w in wallets if w["shared"]]
    shared_ids = {w["id"] for w in shared_wallets}

    for idx, t in enumerate(traders):
        cx, cy = centers[idx]
        color = palette[idx % len(palette)]
        hub_pos[t["id"]] = (cx, cy)
        placed_nodes.append(
            {
                "id": t["id"],
                "kind": "trader",
                "label": t["label"],
                "sublabel": f"{t['proven_count']} proven · {t['unproven_count']} unproven",
                "x": round(cx, 1),
                "y": round(cy, 1),
                "r": 44,
                "color": color,
                "path": t["path"],
                "vol_30d_usd": 0,
                "address": "",
                "status": "proven",
            }
        )

        t_proven = [
            w for w in wallets
            if t["id"] in w["traders"] and w["status"] == "proven" and w["id"] not in shared_ids
        ]
        t_proven.sort(
            key=lambda w: (
                0 if w["id"] in seed_set else 1,
                -w["vol_30d_usd"],
                -w["proven_links"],
                w["id"],
            )
        )

        ring1 = t_proven[:10]
        ring2 = t_proven[10:46]
        overflow = len(t_proven) - len(ring1) - len(ring2)

        for i, w in enumerate(ring1):
            angle = -math.pi / 2 + (2 * math.pi * i / max(len(ring1), 1))
            rad = 128
            wx = cx + rad * math.cos(angle)
            wy = cy + rad * math.sin(angle)
            is_seed = w["id"] in seed_set
            is_active = w["vol_30d_usd"] >= 5000
            r = 21 if is_seed else (18 if is_active else 13)
            short_lbl = "Main wallet" if is_seed else (f"#{w['wallet_seq']}" if w["wallet_seq"] else w["short_addr"][:6])
            vol_str = ("$" + f"{w['vol_30d_usd']:,.0f}" + " / 30d") if w["vol_30d_usd"] > 0 else f"{w['proven_links']} proven links"
            placed_nodes.append(
                {
                    "id": w["id"],
                    "kind": "main_wallet" if is_seed else ("active_wallet" if is_active else "proven_wallet"),
                    "label": short_lbl,
                    "full_label": w["label"],
                    "sublabel": vol_str,
                    "x": round(wx, 1),
                    "y": round(wy, 1),
                    "r": r,
                    "color": color,
                    "path": w["path"],
                    "vol_30d_usd": w["vol_30d_usd"],
                    "address": w["address"],
                    "status": w["status"],
                }
            )
            placed_edges.append(
                {
                    "x1": round(cx, 1),
                    "y1": round(cy, 1),
                    "x2": round(wx, 1),
                    "y2": round(wy, 1),
                    "color": color,
                    "dashed": False,
                    "weight": 2.2 if is_seed else (1.8 if is_active else 1.1),
                }
            )

        for i, w in enumerate(ring2):
            angle = -math.pi / 2 + (2 * math.pi * i / max(len(ring2), 1))
            rad = 192
            wx = cx + rad * math.cos(angle)
            wy = cy + rad * math.sin(angle)
            placed_nodes.append(
                {
                    "id": w["id"],
                    "kind": "proven_wallet",
                    "label": "",
                    "full_label": w["label"],
                    "sublabel": f"{w['proven_links']} proven links",
                    "x": round(wx, 1),
                    "y": round(wy, 1),
                    "r": 7.5,
                    "color": color,
                    "path": w["path"],
                    "vol_30d_usd": w["vol_30d_usd"],
                    "address": w["address"],
                    "status": w["status"],
                }
            )
            placed_edges.append(
                {
                    "x1": round(cx, 1),
                    "y1": round(cy, 1),
                    "x2": round(wx, 1),
                    "y2": round(wy, 1),
                    "color": color,
                    "dashed": False,
                    "weight": 0.65,
                }
            )

        pill_parts = []
        if overflow > 0:
            pill_parts.append(f"+{overflow} more proven")
        if t["unproven_count"] > 0:
            pill_parts.append(f"{t['unproven_count']} unproven (review)")
        if pill_parts:
            placed_nodes.append(
                {
                    "id": f"summary-{t['id']}",
                    "kind": "summary_pill",
                    "label": " · ".join(pill_parts),
                    "full_label": f"Additional wallets for {t['label']}",
                    "sublabel": "Run 'brain review' to inspect unproven wallets",
                    "x": round(cx, 1),
                    "y": round(cy + 245, 1),
                    "r": 12,
                    "color": "#64748b",
                    "path": t["path"],
                    "vol_30d_usd": 0,
                    "address": "",
                    "status": "unproven",
                }
            )

    for i, w in enumerate(shared_wallets):
        sx = 720.0 + (i - (len(shared_wallets) - 1) / 2.0) * 140.0
        sy = 140.0
        placed_nodes.append(
            {
                "id": w["id"],
                "kind": "shared_wallet",
                "label": f"Shared {w['short_addr'][:6]}",
                "full_label": f"Shared across {', '.join(w['traders'])} (not merged)",
                "sublabel": w["address"],
                "x": round(sx, 1),
                "y": round(sy, 1),
                "r": 17,
                "color": "#d97706",
                "path": w["path"],
                "vol_30d_usd": w["vol_30d_usd"],
                "address": w["address"],
                "status": "unproven",
            }
        )
        for tid in w["traders"]:
            if tid in hub_pos:
                hx, hy = hub_pos[tid]
                placed_edges.append(
                    {
                        "x1": round(sx, 1),
                        "y1": round(sy, 1),
                        "x2": round(hx, 1),
                        "y2": round(hy, 1),
                        "color": "#d97706",
                        "dashed": True,
                        "weight": 1.6,
                    }
                )

    return {
        "width": width,
        "height": height,
        "nodes": placed_nodes,
        "edges": placed_edges,
    }


def render_bubble_map_html(graph: dict[str, object]) -> str:
    layout = _compute_layout(graph)
    counts = graph["counts"]
    generated_at = graph["generated_at"]
    payload_json = json.dumps({"layout": layout, "counts": counts, "generated_at": generated_at})

    return (
        "<!doctype html>\n"
        "<html lang='en'>\n"
        "<head>\n"
        "<meta charset='utf-8'/>\n"
        "<title>AI Brain — Trader &amp; Wallet Bubble Map</title>\n"
        "<style>\n"
        "  * { box-sizing: border-box; }\n"
        "  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0f172a; color: #f8fafc; }\n"
        "  .topbar { display: flex; align-items: center; justify-content: space-between; padding: 14px 24px; background: #1e293b; border-bottom: 1px solid #334155; }\n"
        "  .title-block h1 { margin: 0; font-size: 18px; font-weight: 600; color: #f8fafc; }\n"
        "  .title-block p { margin: 3px 0 0; font-size: 12px; color: #94a3b8; }\n"
        "  .legend { display: flex; gap: 16px; align-items: center; font-size: 12px; color: #cbd5e1; background: #0f172a; padding: 8px 14px; border-radius: 8px; border: 1px solid #334155; }\n"
        "  .legend-item { display: flex; align-items: center; gap: 6px; }\n"
        "  .dot { width: 11px; height: 11px; border-radius: 50%; display: inline-block; }\n"
        "  .dot-ring { width: 11px; height: 11px; border-radius: 50%; display: inline-block; border: 2px solid #f8fafc; background: #2563eb; }\n"
        "  .stage { position: relative; width: 1440px; height: 780px; margin: 0 auto; }\n"
        "  svg { width: 1440px; height: 780px; display: block; }\n"
        "  .node-label { font-size: 11px; fill: #f8fafc; pointer-events: none; text-anchor: middle; font-weight: 500; }\n"
        "  .trader-label { font-size: 16px; fill: #ffffff; pointer-events: none; text-anchor: middle; font-weight: 700; }\n"
        "  .trader-sub { font-size: 11px; fill: #cbd5e1; pointer-events: none; text-anchor: middle; }\n"
        "  .pill-text { font-size: 11px; fill: #cbd5e1; pointer-events: none; text-anchor: middle; }\n"
        "  .inspector { position: fixed; left: 50%; transform: translateX(-50%); bottom: 14px; width: 680px; background: #1e293b; border: 1px solid #475569; border-radius: 10px; padding: 10px 16px; font-size: 12px; color: #e2e8f0; box-shadow: 0 10px 25px rgba(0,0,0,0.4); }\n"
        "  .inspector h3 { margin: 0 0 6px; font-size: 14px; color: #f8fafc; }\n"
        "  .inspector .mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11px; color: #93c5fd; word-break: break-all; }\n"
        "  .inspector .meta { margin-top: 6px; color: #94a3b8; line-height: 1.5; }\n"
        "</style>\n"
        "</head>\n"
        "<body>\n"
        "<div class='topbar'>\n"
        "  <div class='title-block'>\n"
        "    <h1>AI Brain — Traders &amp; Proven Wallets Map</h1>\n"
        "    <p id='subtitle'></p>\n"
        "  </div>\n"
        "  <div class='legend'>\n"
        "    <span class='legend-item'><span class='dot' style='background:#2563eb'></span>Trader hub</span>\n"
        "    <span class='legend-item'><span class='dot-ring'></span>Main wallet</span>\n"
        "    <span class='legend-item'><span class='dot' style='background:#22c55e'></span>Active ($5k+ / 30d)</span>\n"
        "    <span class='legend-item'><span class='dot' style='background:#60a5fa'></span>Proven wallet</span>\n"
        "    <span class='legend-item'><span class='dot' style='background:#d97706'></span>Shared (not merged)</span>\n"
        "  </div>\n"
        "</div>\n"
        "<div class='stage'>\n"
        "  <svg id='mapSvg' viewBox='0 0 1440 780' xmlns='http://www.w3.org/2000/svg'></svg>\n"
        "</div>\n"
        "<div class='inspector' id='inspector'>\n"
        "  <h3>Hover or click any bubble</h3>\n"
        "  <div class='meta'>Shows full Solana wallet address, 30-day trade volume, ownership status, and note path. Every fact stays tied to its source.</div>\n"
        "</div>\n"
        "<script>\n"
        f"const DATA = {payload_json};\n"
        "const svg = document.getElementById('mapSvg');\n"
        "const NS = 'http://www.w3.org/2000/svg';\n"
        "const c = DATA.counts;\n"
        "document.getElementById('subtitle').textContent = c.traders + ' traders · ' + c.wallets_proven + ' proven wallets · ' + c.wallets_unproven + ' unproven wallets · generated ' + DATA.generated_at;\n"
        "function el(tag, attrs) {\n"
        "  const n = document.createElementNS(NS, tag);\n"
        "  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, String(v));\n"
        "  return n;\n"
        "}\n"
        "const yOff = -52;\n"
        "for (const e of DATA.layout.edges) {\n"
        "  const line = el('line', {\n"
        "    x1: e.x1, y1: e.y1 + yOff, x2: e.x2, y2: e.y2 + yOff,\n"
        "    stroke: e.color, 'stroke-opacity': e.dashed ? 0.85 : 0.32,\n"
        "    'stroke-width': e.weight,\n"
        "    'stroke-dasharray': e.dashed ? '6 5' : 'none'\n"
        "  });\n"
        "  svg.appendChild(line);\n"
        "}\n"
        "const insp = document.getElementById('inspector');\n"
        "function showNode(n) {\n"
        "  const addrHtml = n.address ? '<div class=\"mono\">' + n.address + '</div>' : '';\n"
        "  insp.innerHTML = '<h3>' + (n.full_label || n.label) + '</h3>' + addrHtml + '<div class=\"meta\">Status: <b>' + n.status + '</b><br/>' + (n.sublabel || '') + '<br/>Note: <code>' + n.path + '</code></div>';\n"
        "}\n"
        "for (const n of DATA.layout.nodes) {\n"
        "  const ny = n.y + yOff;\n"
        "  const g = el('g', { style: 'cursor:pointer' });\n"
        "  g.addEventListener('mouseenter', function() { showNode(n); });\n"
        "  g.addEventListener('click', function() { showNode(n); });\n"
        "  if (n.kind === 'summary_pill') {\n"
        "    const rect = el('rect', { x: n.x - 135, y: ny - 13, width: 270, height: 26, rx: 13, fill: '#1e293b', stroke: '#475569', 'stroke-width': 1 });\n"
        "    g.appendChild(rect);\n"
        "    const txt = el('text', { x: n.x, y: ny + 4, class: 'pill-text' });\n"
        "    txt.textContent = n.label;\n"
        "    g.appendChild(txt);\n"
        "  } else {\n"
        "    let fill = n.color;\n"
        "    let stroke = '#0f172a';\n"
        "    let sw = 1.5;\n"
        "    if (n.kind === 'main_wallet') { stroke = '#f8fafc'; sw = 3; }\n"
        "    else if (n.kind === 'active_wallet') { fill = '#22c55e'; stroke = '#dcfce7'; sw = 2; }\n"
        "    else if (n.kind === 'trader') { stroke = '#e2e8f0'; sw = 2.5; }\n"
        "    const circle = el('circle', { cx: n.x, cy: ny, r: n.r, fill: fill, stroke: stroke, 'stroke-width': sw });\n"
        "    g.appendChild(circle);\n"
        "    if (n.kind === 'trader') {\n"
        "      const t1 = el('text', { x: n.x, y: ny + 5, class: 'trader-label' });\n"
        "      t1.textContent = n.label;\n"
        "      g.appendChild(t1);\n"
        "      const t2 = el('text', { x: n.x, y: ny + 60, class: 'trader-sub' });\n"
        "      t2.textContent = n.sublabel;\n"
        "      g.appendChild(t2);\n"
        "    } else if (n.label) {\n"
        "      const t = el('text', { x: n.x, y: ny - n.r - 5, class: 'node-label' });\n"
        "      t.textContent = n.label;\n"
        "      g.appendChild(t);\n"
        "    }\n"
        "  }\n"
        "  svg.appendChild(g);\n"
        "}\n"
        "</script>\n"
        "</body>\n"
        "</html>\n"
    )


def write_map_outputs(store: BrainStore, map_dir: Path) -> tuple[Path, Path, dict[str, object]]:
    map_dir.mkdir(parents=True, exist_ok=True)
    graph = build_graph_data(store)
    json_path = map_dir / "graph.json"
    html_path = map_dir / "bubble-map.html"
    atomic_write_text(json_path, json.dumps(graph, indent=2) + "\n")
    atomic_write_text(html_path, render_bubble_map_html(graph))
    return json_path, html_path, graph
