"""Tự kiểm tra: quét đề (máy chủ giả trên máy) → dựng kho theo ô của môn bất kì → chọn câu. Không cần mạng.

Dùng: python -X utf8 test_kho.py
"""
import sys, json, pathlib, subprocess, tempfile, threading
from http.server import BaseHTTPRequestHandler, HTTPServer

HERE = pathlib.Path(__file__).parent
PAGES = {
    "/robots.txt": "User-agent: *\nDisallow: /cam/",
    "/ds": '<a href="/de/1">1</a> <a href="/de/2">2</a> <a href="/cam/de/3">3</a> <a href="/tin-tuc">x</a>',
    "/de/1": '<p>PHẦN I</p><p>Câu 1. Sự kiện nào mở đầu Chiến tranh lạnh giữa hai siêu cường?</p><p>A. Học thuyết Truman</p>'
             '<a href="/tai/de.docx">tải</a><a href="/tai/dang-nhap.pdf">tải</a>',
    "/de/2": "<p>PART I</p><p>Question 1. The house was built by my father, choose the passive voice form.</p>"
             "<p>Question 2. Phóng xạ là hiện tượng gì trong vật lí hạt nhân nguyên tử?</p>",
    "/cam/de/3": "Câu 1. Trang bị cấm", "/tai/de.docx": "PK\x03\x04giả", "/tai/dang-nhap.pdf": "<html>Đăng nhập",
}
O = {"ngoai": ["phóng xạ"], "o": [{"ten": "I.1 Chiến tranh lạnh", "phan": [1], "rx": "chiến tranh lạnh"},
                                  {"ten": "I.2 Bị động", "rx": "passive|bị động"}]}


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGES.get(self.path)
        self.send_response(200 if body else 404)
        self.end_headers()
        self.wfile.write((body or "").encode())

    def log_message(self, *a):
        pass


def run(script, *args):
    p = subprocess.run([sys.executable, "-I", "-X", "utf8", str(HERE / script), *map(str, args)],
                       capture_output=True, encoding="utf-8")
    assert p.returncode == 0, p.stderr
    return p.stdout


srv = HTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    log = run("crawl.py", d / "web", f"http://127.0.0.1:{srv.server_port}/ds", "--link", r"/de/\d+", "--tep")
    assert "robots.txt không cho" in log and "đăng nhập" in log, log
    assert sorted(f.suffix for f in (d / "web").iterdir()) == [".docx", ".txt", ".txt"], log

    (d / "o.json").write_text(json.dumps(O, ensure_ascii=False), encoding="utf-8")
    (d / "q.json").write_text('{"C1": ["mở đầu Chiến tranh lạnh"]}', encoding="utf-8")
    run("build_pool.py", d / "pool", d / "q.json", d / "web", "--o", d / "o.json")
    rows = [json.loads(l) for l in open(d / "pool.jsonl", encoding="utf-8")]
    assert {r["slot"] for r in rows} == {"I.1 Chiến tranh lạnh", "I.2 Bị động", "NGOÀI"}, rows
    assert [r["slot"] for r in rows if r["teacher"]] == ["I.1 Chiến tranh lạnh"], rows
    run("select_pool.py", d / "pool.jsonl", d / "cand.txt")
    cand = (d / "cand.txt").read_text(encoding="utf-8")
    assert "passive voice" in cand and "Phóng xạ" not in cand, cand
print("đạt")
