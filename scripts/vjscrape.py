"""Tải các đề vietjack (chi-tiet-de-thi) từ trang danh sách, lưu dạng chữ.

Dùng: python -I -X utf8 vjscrape.py OUT_DIR LIST_URL [LIST_URL ...]
"""
import sys, os, re, html, time, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="ignore")


def to_text(h):
    h = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d)>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    t = re.sub(r"[ \t\xa0]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    links = {}
    for lst in sys.argv[2:]:
        for m in re.finditer(r'href="(https://khoahoc\.vietjack\.com/chi-tiet-de-thi/(\d+)/[^"]+)"', get(lst)):
            links[m.group(2)] = m.group(1)
    print(len(links), "đề")
    for i, (eid, url) in enumerate(sorted(links.items())):
        path = os.path.join(out, f"vj_{eid}.txt")
        if os.path.exists(path):
            continue
        try:
            t = to_text(get(url))
            a = t.find("Câu 1")
            with open(path, "w", encoding="utf-8") as f:
                f.write(f"# SOURCE: {url}\n" + (t[a:] if a > 0 else t))
            print(eid, len(t), url.rsplit("/", 1)[-1][:70])
        except Exception as e:
            print("LỖI", url, e)
        time.sleep(1)  # nhẹ tay với máy chủ


if __name__ == "__main__":
    main()
