"""Xuất kho câu (đã phân ô, gộp trùng) ra CSV mở bằng Excel: pool2csv.py pool.jsonl out.csv"""
import sys, json, csv, re

rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
rows = [r for r in rows if r["slot"] != "NGOÀI"]
rows.sort(key=lambda r: (r["slot"], -r["files"], -r["n"]))
with open(sys.argv[2], "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Ô ma trận", "Số file chứa câu", "Số lần xuất hiện", "Thầy đã dùng (đề ôn)", "Dính ảnh công thức",
                "Nguồn tiêu biểu", "Câu hỏi", "Lời giải/đáp án trong nguồn", "Các nơi xuất hiện"])
    for r in rows:
        w.writerow([r["slot"], r["files"], r["n"], ", ".join(x.split()[0] for x in r["teacher"]),
                    "có" if r["img"] else "", r["src"], re.sub(r"[ \t]+", " ", r["text"])[:3000],
                    re.sub(r"\s+", " ", r["sol"])[:1500], "; ".join(r["where"])])
print(len(rows), "cụm câu")
