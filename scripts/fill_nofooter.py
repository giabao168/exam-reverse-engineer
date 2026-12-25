# Đo độ đầy thật của từng trang: bỏ chân trang (@page margin box) và nhãn "GHI CHÚ".
# Dùng: python -I -X utf8 fill.py file.pdf
import sys
import fitz

doc = fitz.open(sys.argv[1])
for i, p in enumerate(doc, 1):
    H = p.rect.height
    foot = H - 40  # chân trang nằm trong lề dưới 15 mm (~42.5pt)
    ys = []
    for b in p.get_text("blocks"):
        x0, y0, x1, y1, txt = b[:5]
        if y0 >= foot or txt.strip().startswith("GHI CH"):
            continue
        ys.append(y1)
    top, bot = 36.85, H - 42.5
    used = (max(ys) - top) / (bot - top) if ys else 0
    print(f"{i}: nội dung tới {max(ys):.0f}pt = {used:.0%} vùng in, còn trống {bot - max(ys):.0f}pt")
