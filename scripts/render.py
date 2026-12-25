"""Render từng trang PDF ra PNG để soi bố cục: python -I render.py file.pdf OUT_DIR [dpi]"""
import sys, os, glob
import pymupdf

src, out = sys.argv[1], sys.argv[2]
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 80
os.makedirs(out, exist_ok=True)
for old in glob.glob(os.path.join(out, "p*.png")):
    os.remove(old)
doc = pymupdf.open(src)
for i, p in enumerate(doc):
    p.get_pixmap(dpi=dpi).save(os.path.join(out, f"p{i+1:02d}.png"))
print(len(doc), "trang")
