"""Chấm điểm ưu tiên các cụm câu trong kho và in ứng viên theo từng ô ma trận.

Dùng: python -I -X utf8 select_pool.py pool.jsonl OUT.txt
Điểm = trọng số nguồn (bộ thầy hay dùng cao nhất) + số file lặp lại + bonus câu đủ chữ có lời giải.
"""
import sys, json, re

SLOTS = {  # Vật lí 12 Chương 1: ô ma trận -> (nhãn trong kho, số ứng viên in ra); môn khác tự lấy ô có trong kho
    "I.1-2 Cấu trúc chất": (["I-cấu trúc"], 10),
    "I.3-4 Nội năng, ĐL1": (["I-nội năng/ĐL1"], 10),
    "I.5-6 Chiều truyền nhiệt": (["I-truyền nhiệt"], 10),
    "I.7-8 Thang 1/100, 1/273,16": (["I-thang(định nghĩa)"], 10),
    "I.9-10 Độ không tuyệt đối": (["I-0K"], 10),
    "I.11-12 Định nghĩa c, λ, L": (["I-c,λ,L"], 10),
    "II.1 Đ/S chuyển thể + c,λ,L": (["II.1-chuyển thể/c,λ,L"], 8),
    "II.2 Đ/S nội năng, ĐL1": (["II.2-ĐL1"], 8),
    "III đổi °C/K": (["III-đổi nhiệt độ"], 6),
    "III ĐL1": (["III-ĐL1"], 8),
    "III đo c, λ, L / nhiệt lượng": (["III-đo/nhiệt lượng"], 8),
    "IV.1 + IV.2a đo / nhiệt lượng": (["IV-nhiệt lượng/đo"], 8),
    "IV.2b ĐL1": (["IV-ĐL1"], 6),
}


def src_weight(path_list):
    w = 0
    for p in path_list:
        if p.startswith(("Bo-30", "Bo-20")):
            w = max(w, 3.0)
        elif "26-27" in p or "NamTienHai" in p:
            w = max(w, 2.8)
        elif p.startswith(("Bo-de", "De-cuong", "De-kiem-tra")):
            w = max(w, 2.2)
        elif p.startswith("ĐỀ"):
            w = max(w, 2.0)
        elif p.startswith("khoahoc_"):
            w = max(w, 1.5)
        else:
            w = max(w, 1.2)
    return w


def main():
    rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
    out = open(sys.argv[2], "w", encoding="utf-8")
    names = {r["slot"] for r in rows}
    slots = SLOTS if any(n in ls for ls, _ in SLOTS.values() for n in names) else {
        n: ([n], 10) for n in sorted(names - {"NGOÀI"})}
    for slot, (labels, k) in slots.items():
        cand = [r for r in rows if r["slot"] in labels and not r["teacher"] and not r["img"] and len(r["text"]) > 40]
        for r in cand:
            r["score"] = src_weight(r["where"]) + 0.8 * (r["files"] - 1) + (0.5 if r["sol"] else 0)
        cand.sort(key=lambda r: -r["score"])
        used = [r for r in rows if r["slot"] in labels and r["teacher"]]
        out.write(f"\n######## {slot} — {len(cand)} ứng viên đủ chữ (đã có {len(used)} cụm thầy dùng)\n")
        for i, r in enumerate(cand[:k]):
            txt = re.sub(r"\s+", " ", r["text"])[:420]
            sol = re.sub(r"\s+", " ", r["sol"])[:160]
            out.write(f"[{slot.split()[0]}#{i+1}] điểm {r['score']:.1f} | lặp {r['files']} file | {r['src']}\n   {txt}\n   ↳ {sol}\n")
    print("ok")


if __name__ == "__main__":
    main()
