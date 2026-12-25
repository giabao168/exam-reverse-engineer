"""Kho câu: tách câu từ mọi file .txt nguồn, phân ô ma trận, gộp trùng, đếm lặp.

Dùng: python -I -X utf8 build_pool.py OUT_PREFIX queries.json DIR [DIR ...] [--o o.json]
o.json (mọi môn): {"ngoai": ["cụm ngoài phạm vi"], "o": [{"ten": "I.1 Chiến tranh lạnh", "phan": [1], "rx": "regex chữ thường"}]}
  Xét lần lượt, ô đầu tiên khớp thì lấy; bỏ "phan" nếu ô nằm ở mọi phần. Không có --o thì dùng bộ từ khoá Vật lí 12 Chương 1.
Ra: OUT_PREFIX.jsonl (mỗi cụm 1 dòng) và OUT_PREFIX_summary.txt
"""
import sys, os, re, glob, json, unicodedata
from collections import defaultdict

SEC_RE = re.compile(r"^\s*(?:PHẦN|Phần|PART)\s*(IV|III|II|I|[1-4])\b", re.I)
TL_RE = re.compile(r"TỰ LUẬN|Tự luận", re.I)
DE_RE = re.compile(r"^\s*(?:ĐỀ|Đề)\s*(?:SỐ|số)?\s*(\d+)\b")
Q_RE = re.compile(r"^\s*(?:Câu|CÂU|Question|QUESTION)\s*(\d+)\s*[\.:]?\s*(?:\((?:[^)]{0,20})\))?\s*(?:\[[A-Za-zĐđ]{1,3}\])?\s*(.*)$")
SOL_RE = re.compile(r"^\s*(Hướng dẫn giải|HƯỚNG DẪN GIẢI|Lời giải|LỜI GIẢI|Giải:|Đáp án\s*[:\-]?|ĐÁP ÁN)", re.I)
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "1": 1, "2": 2, "3": 3, "4": 4}

OUT_KW = ["khí lí tưởng", "khí lý tưởng", "boyle", "charles", "đẳng nhiệt", "đẳng áp", "đẳng tích", "avogadro",
          "số mol", "mol khí", "phương trình trạng thái", "clapeyron", "áp suất của chất khí", "động năng tịnh tiến",
          "từ trường", "cảm ứng từ", "hạt nhân", "phóng xạ", "dòng điện xoay chiều", "từ thông", "sóng điện từ",
          "brown", "lốp xe", "khí cầu", "bóng bay", "pv =", "p.v", "p1v1", "mmhg", "nhiệt độ tuyệt đối của khí"]


def norm(s):
    return unicodedata.normalize("NFC", s).lower()


def masked(s):
    s = norm(s)
    s = re.sub(r"\[img[^\]]*\]", " ", s)
    s = re.sub(r"\d+([.,]\d+)?", "#", s)
    s = re.sub(r"[^\wà-ỹđ#]+", "", s)
    return s


def flat(s):
    return re.sub(r"\s+", "", norm(s))


def stem_of(part, text):
    # Phần I: chỉ xét thân câu (trước phương án A) để phương án nhiễu không kéo sai ô
    return re.split(r"\n\s*A[\.\)]|\sA\.\s", text)[0] if part in (0, 1) else text


O_CFG = None  # nội dung o.json khi có --o


def classify(part, text):
    t = norm(stem_of(part, text))
    if O_CFG:
        if any(norm(k) in t for k in O_CFG.get("ngoai", [])):
            return "NGOÀI"
        for o in O_CFG["o"]:
            if (part or 1) in o.get("phan", [1, 2, 3, 4]) and re.search(unicodedata.normalize("NFC", o["rx"]), t, re.I):
                return o["ten"]
        return f"KHÁC-P{part or 1}"
    if any(k in t for k in OUT_KW):
        return "NGOÀI"
    has_num = bool(re.search(r"\d+[.,]?\d*\s*(°|℃|k\b|j\b|kj|w\b|kg|g\b|lít|cm|m3|pa)", t))
    if part == 4:
        if any(k in t for k in ["nội năng", "xilanh", "xi lanh", "pít", "pit", "piston", "δu", "∆u", "công của khí"]):
            return "IV-ĐL1"
        if any(k in t for k in ["°x", "°y", "thang đo x", "thang nhiệt độ", "nhiệt kế"]):
            return "IV-thang"
        return "IV-nhiệt lượng/đo"
    if part == 2:
        if any(k in t for k in ["nội năng", "xilanh", "xi lanh", "pít", "pit-", "piston", "δu", "∆u", "thực hiện công", "động cơ"]):
            return "II.2-ĐL1"
        if any(k in t for k in ["kelvin", "celsius", "thang", "nhiệt kế"]):
            return "II-thang"
        return "II.1-chuyển thể/c,λ,L"
    if part == 3:
        if any(k in t for k in ["nội năng", "xilanh", "xi lanh", "pít", "pit-", "piston", "δu", "∆u", "công mà", "thực hiện công", "nhận công"]):
            return "III-ĐL1"
        if any(k in t for k in ["kelvin", "thang nhiệt", "°f", "fahrenheit", "nhiệt kế", " k?", "bao nhiêu k", "cột thủy ngân", "cột thuỷ ngân"]) and not any(k in t for k in ["nhiệt lượng", "nhiệt dung"]):
            return "III-đổi nhiệt độ"
        return "III-đo/nhiệt lượng"
    # Phần I (hoặc không rõ phần): xét theo nội dung
    if "không tuyệt đối" in t or re.search(r"\b0\s*k\b", t):
        return "I-0K"
    if any(k in t for k in ["1/100", "273,16", "273.16", "điểm ba", "độ chia", "hai mốc", "mốc nhiệt", "thang nhiệt độ celsius", "thang celsius", "thang kelvin", "thang nhiệt độ kelvin"]) and not has_num:
        return "I-thang(định nghĩa)"
    if any(k in t for k in ["kelvin", "celsius", "°f", "nhiệt kế", "thang đo", "thang nhiệt"]):
        return "I-thang(đổi/nhiệt kế)"
    if any(k in t for k in ["nhiệt dung riêng", "nhiệt nóng chảy riêng", "nhiệt hóa hơi riêng", "nhiệt hoá hơi riêng", "nhiệt nóng chảy", "nhiệt hóa hơi", "nhiệt hoá hơi"]):
        return "I-c,λ,L" + ("(tính)" if has_num else "")
    if any(k in t for k in ["nội năng", "nhiệt động lực học", "δu", "∆u", "thực hiện công", "nhận công"]):
        return "I-nội năng/ĐL1"
    if any(k in t for k in ["truyền nhiệt", "tiếp xúc", "cân bằng nhiệt", "chiều truyền", "tự truyền"]):
        return "I-truyền nhiệt" + ("(tính)" if has_num else "")
    if any(k in t for k in ["phân tử", "chất rắn", "chất lỏng", "chất khí", "kết tinh", "vô định hình", "thể rắn", "thể lỏng", "thể khí"]):
        return "I-cấu trúc"
    if any(k in t for k in ["nóng chảy", "đông đặc", "hóa hơi", "hoá hơi", "bay hơi", "sôi", "ngưng tụ", "ngưng kết", "thăng hoa"]):
        return "I-chuyển thể(hiện tượng)"
    return "I-khác"


def split_file(path):
    raw = unicodedata.normalize("NFC", open(path, encoding="utf-8", errors="ignore").read())
    src = os.path.basename(path)
    qs, cur, part, de, in_sol = [], None, 0, 0, False
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith("=====") or s.startswith("# SOURCE"):
            continue
        m = DE_RE.match(s)
        if m and len(s) < 60:
            de, part = int(m.group(1)), 0
            continue
        m = SEC_RE.match(s)
        if m and len(s) < 200:
            part = ROMAN.get(m.group(1).upper(), part)
            if TL_RE.search(s):
                part = 4
            in_sol = False
            continue
        if TL_RE.search(s) and len(s) < 60 and ("PHẦN" in s.upper() or s.upper().startswith("B.")):
            part, in_sol = 4, False
            continue
        m = Q_RE.match(s)
        if m:
            cur = {"src": src, "de": de, "part": part, "no": int(m.group(1)), "text": m.group(2), "sol": ""}
            qs.append(cur)
            in_sol = False
            continue
        if cur is None:
            continue
        if SOL_RE.match(s):
            in_sol = True
        if in_sol:
            cur["sol"] += " " + s
        else:
            cur["text"] += "\n" + s
    return [q for q in qs if len(q["text"]) > 25]


def main():
    global O_CFG
    if "--o" in sys.argv:
        i = sys.argv.index("--o")
        O_CFG = json.load(open(sys.argv[i + 1], encoding="utf-8"))
        del sys.argv[i:i + 2]
    out, qfile, dirs = sys.argv[1], sys.argv[2], sys.argv[3:]
    # Dò câu thầy bằng chữ gốc (không che số), chỉ dùng cụm đủ dài để tránh khớp bừa
    teacher = {k: [flat(x) for x in v if len(flat(x)) >= 9] for k, v in json.load(open(qfile, encoding="utf-8")).items()}
    files = sorted({f for d in dirs for f in glob.glob(os.path.join(d, "**", "*.txt"), recursive=True)})
    allq = []
    for f in files:
        allq += split_file(f)
    clusters = {}
    for q in allq:
        mk = masked(q["text"])
        key = mk[:70]
        c = clusters.setdefault(key, {"items": [], "slot_votes": defaultdict(int)})
        c["items"].append(q)
        c["slot_votes"][classify(q["part"], q["text"])] += 1
    rows = []
    for key, c in clusters.items():
        best = max(c["items"], key=lambda q: (len(q["sol"]) > 0, "[IMG" not in q["text"], len(q["text"])))
        slot = max(c["slot_votes"].items(), key=lambda kv: kv[1])[0]
        ft = flat(best["text"])
        used = [name for name, keys in teacher.items() if any(k in ft for k in keys)]
        rows.append({
            "slot": slot, "n": len(c["items"]), "files": len({q["src"] for q in c["items"]}),
            "teacher": used, "img": "[IMG" in best["text"],
            "src": f'{best["src"]} | Đề {best["de"]} | Phần {best["part"]} | Câu {best["no"]}',
            "text": best["text"].strip(), "sol": best["sol"].strip()[:1500],
            "where": sorted({f'{q["src"][:40]}#Đ{q["de"]}C{q["no"]}' for q in c["items"]})[:12],
        })
    rows.sort(key=lambda r: (r["slot"], -r["files"], -r["n"]))
    with open(out + ".jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    by = defaultdict(list)
    for r in rows:
        by[r["slot"]].append(r)
    with open(out + "_summary.txt", "w", encoding="utf-8") as f:
        f.write(f"Tổng câu thô: {len(allq)} | cụm sau gộp: {len(rows)} | file: {len(files)}\n")
        for slot in sorted(by):
            rs = by[slot]
            f.write(f"\n## {slot}: {len(rs)} cụm, {sum(r['n'] for r in rs)} câu thô\n")
            for r in rs[:12]:
                tag = (" ★THẦY:" + ",".join(x.split()[0] for x in r["teacher"])) if r["teacher"] else ""
                img = " [ảnh]" if r["img"] else ""
                f.write(f"  x{r['n']:>2} ({r['files']} file){tag}{img} {re.sub(r'\s+', ' ', r['text'])[:150]}\n")
    print(f"Tổng câu thô {len(allq)}, cụm {len(rows)}, file {len(files)}")


if __name__ == "__main__":
    main()
