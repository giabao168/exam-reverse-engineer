"""Lọc kho câu (pool.jsonl của build_pool.py) theo ô + từ khoá, để tìm câu gốc thay cho ý lệch mức độ.

Dùng: python -I -X utf8 find_level.py pool.jsonl SLOT "regex1" ["regex2" ...] [--max N]
SLOT là tiền tố tên ô (vd "II.1", "I-nội"); mọi regex (không phân biệt hoa thường) phải khớp thân câu.
Bỏ qua câu dính ảnh. In: ô, số lần lặp, nguồn, cờ "thầy đã dùng", chữ câu, lời giải (nếu có).
"""
import sys, json, re

args = sys.argv[1:]
mx = 15
if "--max" in args:
    i = args.index("--max"); mx = int(args[i + 1]); del args[i:i + 2]
pool, slot, pats = args[0], args[1], [re.compile(p, re.I) for p in args[2:]]
out = 0
for line in open(pool, encoding="utf-8"):
    q = json.loads(line)
    if not q["slot"].startswith(slot) or q["img"]:
        continue
    if all(p.search(q["text"]) for p in pats):
        print(f"=== [{q['slot']}] x{q['n']} {q['src']} teacher={q['teacher']}\n{q['text']}\n--- {q['sol'][:400]}\n")
        out += 1
        if out >= mx:
            break
print("tổng in:", out)
