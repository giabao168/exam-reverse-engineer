"""In mọi câu (kèm lời giải) thuộc các đề nguồn thầy đã dùng, nhóm theo ô ma trận — để lọc đề và lí thuyết.

Dùng: python -I -X utf8 teacher_pool.py pool.jsonl out.txt FILE_PREFIX SO_DE[,SO_DE...]
vd:   teacher_pool.py pool.jsonl _work/teacher_pool.txt Bo-30 1,2,3
FILE_PREFIX: đầu tên file nguồn trong trường "where" của pool (vd "Bo-30"); SO_DE: số "ĐỀ n" trong file đó.
"""
import sys, json, re
from collections import defaultdict

pool, out, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
used = {int(x) for x in sys.argv[4].split(",")}
groups = defaultdict(list)
for l in open(pool, encoding="utf-8"):
    q = json.loads(l)
    hits = sorted({int(m.group(1)) for w in q["where"] if w.startswith(prefix)
                   for m in [re.search(r"#Đ(\d+)C", w)] if m and int(m.group(1)) in used})
    if hits:
        groups[q["slot"]].append((",".join(f"Đ{d}" for d in hits), q))

with open(out, "w", encoding="utf-8") as o:
    for slot in sorted(groups):
        o.write(f"\n######## {slot} ({len(groups[slot])})\n")
        for k, (tag, q) in enumerate(groups[slot]):
            t = re.sub(r"[ \t]+", " ", q["text"]).strip()
            s = re.sub(r"\s+", " ", q["sol"])[:220]
            o.write(f"[{slot[:6]}#{k}] {tag} x{q['n']}{' IMG' if q['img'] else ''} | {q['src'].split('|', 1)[-1].strip()}\n{t}\n  >> {s}\n")
n = sum(len(v) for v in groups.values())
assert n, f"không có câu nào của {prefix} đề {sorted(used)} trong {pool}"
print({s: len(v) for s, v in groups.items()}, n)
