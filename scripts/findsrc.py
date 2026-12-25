"""Dò nguồn từng câu: tìm cụm từ đặc trưng trong mọi .txt của các thư mục.

Dùng: python -I -X utf8 findsrc.py queries.json DIR [DIR ...]
queries.json: {"I.1 mô hình động học": ["luôn đứng yên tại một vị trí cố định"], ...}
So khớp sau khi chuẩn hoá: NFC, chữ thường, bỏ mọi khoảng trắng (khớp qua xuống dòng).
"""
import sys, os, glob, json, re, unicodedata


def norm(s):
    s = unicodedata.normalize("NFC", s).lower().replace("℃", "°c")
    return re.sub(r"\s+", "", s)


def main():
    queries = json.load(open(sys.argv[1], encoding="utf-8"))
    texts = {}
    for d in sys.argv[2:]:
        for f in glob.glob(os.path.join(d, "**", "*.txt"), recursive=True):
            texts[f] = norm(open(f, encoding="utf-8", errors="ignore").read())
    unmatched = []
    for q, keys in queries.items():
        hits = []
        for f, t in texts.items():
            for k in keys:
                i = t.find(norm(k))
                if i >= 0:
                    hits.append(f"{os.path.basename(f)} [{k}]: …{t[max(0, i-50):i+90]}…")
                    break
        print(f"\n### {q}: {len(hits)} file")
        for h in hits[:5]:
            print("   ", h)
        if not hits:
            unmatched.append(q)
    print("\nCHƯA KHỚP (giao web search):", "; ".join(unmatched) or "không")


if __name__ == "__main__":
    main()
