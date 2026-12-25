"""Soi độ đầy từng trang PDF: in đáy chữ (pt) + khối đầu/cuối mỗi trang, và ghép ảnh tổng quan.

Dùng: python -I -X utf8 pagefill.py file.pdf [sheet.png] [cols]
Trang có đáy chữ thấp hơn nhiều so với các trang khác = còn trống; trang chỉ có 1–2 khối = trang thừa
(vd chỉ còn "— HẾT —"); khối cuối là tiêu đề "PHẦN …" = tiêu đề mồ côi.
"""
import sys, pymupdf

src = sys.argv[1]
doc = pymupdf.open(src)
H = doc[0].rect.height
for i, p in enumerate(doc):
    b = [x for x in p.get_text("blocks") if x[4].strip()]
    if not b:
        print(i + 1, "TRỐNG"); continue
    bottom = max(x[3] for x in b)
    first, last = (b[0][4][:45], b[-1][4][:55])
    print(f"{i+1:>2} đáy {bottom:4.0f}/{H:.0f} ({bottom/H:4.0%}) {len(b):>3} khối | {first!r} … {last!r}".replace("\\n", " "))

if len(sys.argv) > 2:
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    pix = [p.get_pixmap(dpi=28) for p in doc]
    w, h = pix[0].width, pix[0].height
    rows = (len(pix) + cols - 1) // cols
    sheet = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, cols * (w + 6), rows * (h + 6)), False)
    sheet.clear_with(120)
    for i, p in enumerate(pix):
        p.set_origin((i % cols) * (w + 6), (i // cols) * (h + 6))
        sheet.copy(p, p.irect)
    sheet.save(sys.argv[2])
