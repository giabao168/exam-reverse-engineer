"""Quét đề từ trang danh sách của một site: lưu chữ trang đề (.txt), tải tệp .docx/.pdf nếu có --tep.

Dùng: python -I -X utf8 crawl.py OUT_DIR LIST_URL [LIST_URL ...] --link REGEX [--max 20] [--tep]
vd:   crawl.py nguon-web https://khoahoc.vietjack.com/<trang danh sách> --link "chi-tiet-de-thi/\\d+"
--link : chỉ mở các link (đủ địa chỉ) khớp regex này trên trang danh sách.
--max  : số link tối đa (mặc định 20).
--tep  : tải thêm các tệp .docx/.pdf mà trang đề trỏ tới (rồi chạy extract.py để lấy chữ).
Tôn trọng robots.txt, nghỉ 2 giây giữa các lần tải, bỏ qua thứ đã tải.
"""
import sys, os, re, html, time, hashlib, urllib.request, urllib.error
from urllib.parse import urljoin, urlsplit, quote, unquote
from urllib.robotparser import RobotFileParser

UA = "Mozilla/5.0 (compatible; exam-reverse-engineer)"
NGHI = 2.0
TOI_DA = 40 * 1024 * 1024
robots = {}


def get(url):
    req = urllib.request.Request(quote(url, safe="%/:=&?~#+!$,;'@()*[]"), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read(TOI_DA + 1)
        if len(data) > TOI_DA:
            raise ValueError("tệp quá lớn")
        return data


def duoc_phep(url):
    goc = "{0.scheme}://{0.netloc}".format(urlsplit(url))
    if goc not in robots:
        rp = RobotFileParser()
        try:
            rp.parse(get(goc + "/robots.txt").decode("utf-8", "ignore").splitlines())
        except urllib.error.HTTPError as e:
            rp.allow_all = e.code in (404, 410)
            rp.disallow_all = not rp.allow_all
        except Exception:
            rp.disallow_all = True  # không đọc được luật của site thì không quét
        robots[goc] = rp
    return robots[goc].can_fetch(UA, url)


def links(page, base):
    seen = []
    for h in re.findall(r'(?i)href\s*=\s*["\']([^"\']+)["\']', page):
        u = urljoin(base, html.unescape(h).strip()).split("#")[0]
        if u.startswith(("http://", "https://")) and u not in seen:
            seen.append(u)
    return seen


def to_text(h):
    h = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d)>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    t = re.sub(r"[ \t\xa0]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t)


def ten(url, duoi):
    p = urlsplit(url)
    slug = os.path.splitext(unquote(p.path).rstrip("/").rsplit("/", 1)[-1])[0]
    slug = re.sub(r"[^\w-]+", "-", slug)[:50]
    return f"{p.netloc.removeprefix('www.').split('.')[0]}_{slug}_{hashlib.md5(url.encode()).hexdigest()[:6]}{duoi}"


def tai(url, path):
    """Tải url ra path; trả về dữ liệu, hoặc None nếu đã có / bị cấm / lỗi."""
    if os.path.exists(path):
        print("đã có ", os.path.basename(path))
        return None
    if not duoc_phep(url):
        print("BỎ (robots.txt không cho)", url)
        return None
    time.sleep(NGHI)
    try:
        return get(url)
    except Exception as e:
        print("LỖI", url, e)
        return None


def main():
    args = sys.argv[1:]

    def opt(name, default):
        if name not in args:
            return default
        i = args.index(name)
        v = args[i + 1]
        del args[i:i + 2]
        return v

    rx, mx = opt("--link", ""), int(opt("--max", "20"))
    lay_tep = "--tep" in args
    args = [a for a in args if a != "--tep"]
    if not rx or len(args) < 2:
        sys.exit(__doc__)
    out, urls = args[0], []
    os.makedirs(out, exist_ok=True)
    for lst in args[1:]:
        if not duoc_phep(lst):
            print("BỎ (robots.txt không cho)", lst)
            continue
        try:
            urls += [u for u in links(get(lst).decode("utf-8", "ignore"), lst) if re.search(rx, u) and u not in urls]
        except Exception as e:
            print("LỖI", lst, e)
    print(len(urls), "link khớp, lấy", min(len(urls), mx))

    def luu_tep(u):
        path = os.path.join(out, ten(u, os.path.splitext(urlsplit(u).path)[1].lower()))
        data = tai(u, path)
        if data and data[:4] in (b"PK\x03\x04", b"%PDF"):
            with open(path, "wb") as f:
                f.write(data)
            print("tệp   ", os.path.basename(path))
        elif data:
            print("BỎ (không phải docx/pdf, có thể site đòi đăng nhập)", u)

    la_tep = re.compile(r"\.(docx|pdf)$", re.I)
    for u in urls[:mx]:
        if la_tep.search(urlsplit(u).path):
            luu_tep(u)
            continue
        path = os.path.join(out, ten(u, ".txt"))
        data = tai(u, path)
        if not data:
            continue
        page = data.decode("utf-8", "ignore")
        if lay_tep:
            for v in links(page, u):
                if la_tep.search(urlsplit(v).path):
                    luu_tep(v)
        t = to_text(page)
        a = max(t.find("Câu 1"), 0) or max(t.find("Question 1"), 0)
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"# SOURCE: {u}\n" + t[a:])
        print("chữ   ", os.path.basename(path), len(t) - a, "" if a else "(không thấy Câu 1, mở xem lại)")


if __name__ == "__main__":
    main()
