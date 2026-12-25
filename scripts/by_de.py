"""Gom kết quả match_src theo từng đề của thầy: mỗi đề lấy từ những đề nguồn nào.

Dùng: python -I -X utf8 by_de.py match.tsv [ngưỡng=0.5]
"""
import sys, csv
from collections import Counter, defaultdict

thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
groups, total = defaultdict(Counter), Counter()
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter="\t"):
    de = r["muc"].split(" » ")[0]
    total[de] += 1
    if float(r["khop"]) >= thr:
        src = r["nguon"].split(" || ")[0].split(" ", 1)[1]
        f, d = [x.strip() for x in src.split("|")[:2]]
        f = f.replace("-De-on-tap-giua-HK1-Vat-li-12", "").replace(".txt", "")
        groups[de][f"{f} {d}"] += 1
for de in total:
    hit = sum(groups[de].values())
    print(f"\n{de}  — khớp {hit}/{total[de]}")
    for k, v in groups[de].most_common(8):
        print(f"   {v:>2} × {k}")
