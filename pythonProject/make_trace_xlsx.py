# -*- coding: utf-8 -*-
"""最小实现：只读 data/road_network_adj.json，导出一张松弛四列表。"""
import json, math, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(__file__).resolve().parent
JSON_PATH = BASE.parent / "data" / "road_network_adj.json"
OUT_PATH = BASE.parent / "松弛四列表.xlsx"
START, TARGET = "S", "T"
ORDER = ["S"] + [f"J{i}" for i in range(1, 10)] + [f"N{i}" for i in range(1, 11)] + ["T"]


def fmt(x):
    if x == math.inf:
        return "∞"
    return f"{x:.2f}".rstrip("0").rstrip(".")


def run(g):
    dist = {n: math.inf for n in g}
    prev = {n: None for n in g}
    dist[START] = 0.0
    pq, settled, rounds = [(0.0, START)], set(), []
    while pq:
        pq.sort()
        d, u = pq.pop(0)
        if u in settled or abs(d - dist[u]) > 1e-9:
            continue
        settled.add(u)
        is_target = u == TARGET
        relax = []
        if not is_target:
            for v, w in g[u].items():
                nd = round(d + w, 2)
                if nd < dist[v] - 1e-9:
                    before = dist[v]
                    dist[v], prev[v] = nd, u
                    pq.append((nd, v))
                    relax.append((u, v, before, nd))
        rounds.append({
            "r": len(rounds) + 1, "u": u,
            "settled": [n for n in ORDER if n in settled],
            "dist": dict(dist), "prev": dict(prev), "pq": list(pq), "relax": relax,
        })
        if is_target:
            break
    return rounds, dist, prev


def main():
    g = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    rounds, dist, prev = run(g)

    wb = Workbook()
    ws = wb.active
    ws.title = "松弛四列表"
    ws.append(["轮次", "出队结点", "已确定集合",
               "距离标号", "前驱", "优先队列", "本轮松弛结果"])
    for c in ws[1]:
        c.font = Font(bold=True)

    for rd in rounds:
        ws.append([
            rd["r"],
            rd["u"],
            "{" + ",".join(rd["settled"]) + "}",
            " ".join("%s=%s" % (n, fmt(rd["dist"][n])) for n in ORDER if rd["dist"][n] != math.inf),
            " ".join("%s←%s" % (n, rd["prev"][n]) for n in ORDER if rd["prev"][n]),
            ", ".join("%s:%s" % (fmt(w), n) for w, n in sorted(rd["pq"])) or "—",
            "; ".join("%s→%s %s⇒%s" % (a, b, fmt(o), fmt(nw)) for a, b, o, nw in rd["relax"]) or "—",
        ])

    for col, w in zip("ABCDEFG", [6, 10, 38, 40, 36, 30, 36]):
        ws.column_dimensions[col].width = w

    wb.save(OUT_PATH)
    path, cur = [], TARGET
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    print("written:", OUT_PATH)
    print("rounds:", len(rounds), "| path:", "->".join(reversed(path)), "| total:", dist[TARGET])


if __name__ == "__main__":
    main()
