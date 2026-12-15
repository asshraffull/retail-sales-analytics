#!/usr/bin/env python3
"""Analysis for Retail Sales Analytics. Standard library only.

Reads ../data/retail_sales.csv, prints headline insights and writes insights.md
next to this script. The dashboard (../index.html) shows the same numbers.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "retail_sales.csv"

def load():
    with open(DATA, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def money(v):
    return f"€{v:,.2f}"


def main():
    rows = load()
    for r in rows:
        r["revenue_eur"] = float(r["revenue_eur"]); r["quantity"] = int(r["quantity"])
    total = sum(r["revenue_eur"] for r in rows)
    monthly = defaultdict(float); cats = Counter(); prods = Counter(); chan = Counter()
    for r in rows:
        monthly[r["date"][:7]] += r["revenue_eur"]; cats[r["category"]] += r["revenue_eur"]
        prods[r["product"]] += r["revenue_eur"]; chan[r["channel"]] += r["revenue_eur"]
    lines = [f"Orders: {len(rows):,}  Units: {sum(r['quantity'] for r in rows):,}",
             f"Total revenue: {money(total)}  AOV: {money(total/len(rows))}", "", "Revenue by month:"]
    lines += [f"  {m}: {money(monthly[m])}" for m in sorted(monthly)]
    lines += ["", "Revenue by category:"]
    lines += [f"  {c}: {money(v)} ({v/total*100:.1f}%)" for c, v in cats.most_common()]
    lines += ["", "Top products:"] + [f"  {p}: {money(v)}" for p, v in prods.most_common(6)]
    lines += ["", f"Online share of revenue: {chan['Online']/total*100:.1f}%"]
    out = "\n".join(lines); print(out)
    (HERE / "insights.md").write_text("# Retail sales insights\n\n```\n" + out + "\n```\n", encoding="utf-8")


if __name__ == "__main__":
    main()
