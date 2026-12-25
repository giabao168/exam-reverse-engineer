"""Đếm tần suất từng DẠNG câu theo ô ma trận, dùng cho mọi môn (SKILL.md mục 4c).

Dùng: python -I -X utf8 dem_dang.py dang.json DIR_TXT [DIR_TXT ...] [--bo tien_to1,tien_to2] [--xem "tên dạng"]
dang.json: danh sách {"o": "I.7", "dang": "đồ thị đẳng áp", "rx": "regex chữ thường", "thay": ["02-I17", "03-I10"]}
  thay = vị trí câu trong đề thầy phát, dạng <số đề>-<vị trí> (gõ tay sau khi đọc ảnh); rx = dò trong nguồn khác.
--bo  : bỏ tài liệu có tên bắt đầu bằng tiền tố (bản trùng, chương trình cũ, chương khác).
--xem : in các câu khớp của một dạng để soi regex có bắt nhầm không.
Mỗi file .txt được chia theo "ĐỀ n"; mỗi đề đếm một lần cho một dạng. File GV bị bỏ khi có bản HS cùng tên.
"""
import sys, os, re, glob, json, unicodedata
from collections import defaultdict


def arg(name):
    if name in sys.argv:
        i = sys.argv.index(name)
        v = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return v
    return ""


def nfc(s):
    return unicodedata.normalize("NFC", s)


def main():
    bo = tuple(x for x in arg("--bo").split(",") if x)
    xem = nfc(arg("--xem"))
    forms = json.load(open(sys.argv[1], encoding="utf-8"))
    files = [f for d in sys.argv[2:] for f in glob.glob(os.path.join(d, "**", "*.txt"), recursive=True)]
    names = {nfc(os.path.basename(f)) for f in files}
    pool = []
    for f in sorted(files):
        b = nfc(os.path.basename(f))
        if b.startswith(bo) if bo else False:
            continue
        if "GV" in b and b.replace("GV", "HS") in names:
            continue
        t = nfc(open(f, encoding="utf-8", errors="ignore").read())
        for i, part in enumerate(re.split(r"\n(?=\s*(?:ĐỀ|Đề)\s*(?:SỐ|số)?\s*\d+\b)", t)):
            seen = set()
            for q in re.split(r"\n(?=\s*(?:\d+\.\s*)?(?:C[âÂ][uU]|Question)\s*(?:hỏi\s*)?\d+)", "\n" + part)[1:]:
                q = re.sub(r"\s+", " ", q).strip()
                k = re.sub(r"\W+", "", re.sub(r"^\s*(?:C[âÂ][uU]|Question)\s*(?:hỏi )?\d+", "", q)).lower()[:55]
                if len(k) < 20 or k in seen:
                    continue
                seen.add(k)
                pool.append((f"{b[:-4]}#{i}", q[:700]))
    print(len(pool), "câu;", len({d for d, _ in pool}), "đề/tài liệu")
    rows = []
    for x in forms:
        r = re.compile(nfc(x["rx"]), re.I) if x.get("rx") else None
        hit = [(d, q) for d, q in pool if r and r.search(q)]
        if xem and nfc(x["dang"]) == xem:
            for d, q in hit[:40]:
                print("*", d, "|", q[:200])
            return
        thay = x.get("thay", [])
        rows.append((x["o"], len({a.split("-")[0] for a in thay}), len(thay), len({d for d, _ in hit}), len(hit), x["dang"], thay))
    by = defaultdict(list)
    for r in rows:
        by[r[0]].append(r)
    print("đề thầy có dạng | số câu trong đề thầy | số đề nguồn khác | số câu nguồn khác")
    for o in by:
        print("==", o)
        for r in sorted(by[o], key=lambda r: (-r[1], -r[2], -r[3], -r[4])):
            print(f"  {r[1]:>2} | {r[2]:>2} | {r[3]:>3} | {r[4]:>3} | {r[5]}  {r[6] or '(đề thầy không có)'}")


if __name__ == "__main__":
    main()
