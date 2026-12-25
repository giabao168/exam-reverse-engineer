"""Dò nguồn tự động cho đề đã chép (markdown "**Câu n.**") so với kho câu pool.jsonl.

Dùng: python -I -X utf8 match_src.py pool.jsonl de_on.html out.tsv chep1.md [chep2.md ...]
Mỗi câu chép → chuẩn hoá (NFC, chữ thường, chỉ giữ chữ/số, bỏ ghi chú HS và [?]/[HÌNH…]),
cắt cụm 16 ký tự (bước 4), tính tỉ lệ cụm có mặt trong từng câu của kho; in 2 nguồn khớp nhất
và tỉ lệ khớp với đề dự đoán (de_on.html) để biết câu đó đã có trong ĐỀ 01/02 chưa.
"""
import sys, json, re, unicodedata

pool_path, de_path, out_path, chep = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]


def norm(s):
    s = unicodedata.normalize("NFC", s).lower()
    s = re.sub(r"\((hs|học sinh)[^)]*\)", " ", s)
    s = re.sub(r"\[[^\]]*\]", " ", s)
    s = re.sub(r"\(f\d+[^)]*\)", " ", s)
    return "".join(ch for ch in s if ch.isalnum())


def shingles(t, k=16, step=4):
    return [t[i:i + k] for i in range(0, max(1, len(t) - k + 1), step)]


pool = [json.loads(l) for l in open(pool_path, encoding="utf-8")]
ptext = [norm(q["text"]) for q in pool]
de = norm(re.sub(r"<[^>]+>", " ", open(de_path, encoding="utf-8").read()))

qs = []  # (file, header, heading, text)
for path in chep:
    heading, cur = "", None
    for line in open(path, encoding="utf-8"):
        if line.startswith("#"):
            # giữ cả tên đề (# / ##) lẫn tên phần (###) để gom theo đề
            lvl = len(line) - len(line.lstrip("#"))
            h = line.strip("# \n")
            heading = h if lvl <= 2 else heading.split(" » ")[0] + " » " + h
            if cur: qs.append(cur); cur = None
            continue
        m = re.match(r"\s*\**\s*(Câu\s*\d+)", line)
        if m:
            if cur: qs.append(cur)
            cur = [path.split("\\")[-1].split("/")[-1], m.group(1), heading, line]
        elif cur:
            cur[3] += line
    if cur: qs.append(cur)

rows = []
for f, label, heading, text in qs:
    t = norm(text)
    sh = shingles(t)
    if len(t) < 40:
        continue
    best = sorted(((sum(s in p for s in sh) / len(sh), i) for i, p in enumerate(ptext)), reverse=True)[:2]
    in_de = sum(s in de for s in sh) / len(sh)
    first = re.sub(r"\s+", " ", re.sub(r"\*", "", text))[:80]
    srcs = " || ".join(f"{sc:.2f} {pool[i]['src']}" + (" ★" if pool[i]["teacher"] else "") for sc, i in best)
    rows.append((f, heading[:70], label, f"{best[0][0]:.2f}", f"{in_de:.2f}", srcs, first))

with open(out_path, "w", encoding="utf-8") as o:
    o.write("file\tmuc\tcau\tkhop\ttrong_de\tnguon\tdau_cau\n")
    for r in rows:
        o.write("\t".join(r) + "\n")
hit = sum(float(r[3]) >= 0.5 for r in rows)
print(f"{len(rows)} câu; khớp kho ≥0.5: {hit}; đã có trong ĐỀ 01/02 (≥0.5): {sum(float(r[4]) >= 0.5 for r in rows)}")
