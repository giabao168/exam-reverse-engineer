"""Trích chữ từ PDF/DOCX (và ảnh trong DOCX) ra .txt để dò nguồn.

Dùng: python -I -X utf8 extract.py OUT_DIR file_or_glob [file_or_glob ...]
Tên file dài được rút gọn để tránh giới hạn 260 ký tự của Windows.
"""
import sys, os, glob, hashlib, zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def short_name(path):
    base = os.path.splitext(os.path.basename(path))[0]
    if len(base) <= 60:
        return base
    return base[:50] + "_" + hashlib.md5(base.encode()).hexdigest()[:6]


def pdf_text(path):
    import pymupdf
    doc = pymupdf.open(path)
    return "".join(f"\n===== PAGE {i+1} =====\n" + p.get_text() for i, p in enumerate(doc))


def numbering(z):
    """numId → {ilvl: (numFmt, lvlText)} từ word/numbering.xml (đánh số tự động của Word)."""
    if "word/numbering.xml" not in z.namelist():
        return {}
    root = ET.fromstring(z.read("word/numbering.xml"))
    absn = {}
    for a in root.iter(W + "abstractNum"):
        lv = {}
        for l in a.iter(W + "lvl"):
            fmt, txt = l.find(W + "numFmt"), l.find(W + "lvlText")
            lv[l.get(W + "ilvl")] = (fmt.get(W + "val") if fmt is not None else "",
                                     txt.get(W + "val") if txt is not None else "")
        absn[a.get(W + "abstractNumId")] = lv
    return {n.get(W + "numId"): absn.get(n.find(W + "abstractNumId").get(W + "val"), {})
            for n in root.iter(W + "num") if n.find(W + "abstractNumId") is not None}


def num_label(fmt, text, n):
    # Hiện lại số Word tự đánh ("Câu %1." → "Câu 5.", "%1." → "5.", chữ cái → "B.")
    v = {"decimal": str(n), "upperLetter": chr(64 + n) if n <= 26 else "",
         "lowerLetter": chr(96 + n) if n <= 26 else ""}.get(fmt)
    return text.replace("%1", v) if v and "%1" in text else ""


def docx_text(path, media_dir):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
        rels = ET.fromstring(z.read("word/_rels/document.xml.rels"))
        rid2file = {r.get("Id"): r.get("Target") for r in rels}
        nums, count = numbering(z), {}
        lines = []
        for p in root.iter(W + "p"):
            parts = []
            npr = p.find(f"{W}pPr/{W}numPr")
            if npr is not None and npr.find(W + "numId") is not None:
                nid = npr.find(W + "numId").get(W + "val")
                il = npr.find(W + "ilvl").get(W + "val") if npr.find(W + "ilvl") is not None else "0"
                if il in nums.get(nid, {}):
                    k = count[(nid, il)] = count.get((nid, il), 0) + 1
                    for deeper in [x for x in count if x[0] == nid and x[1] > il]:
                        count[deeper] = 0
                    lab = num_label(*nums[nid][il], k)
                    if lab:
                        parts.append(lab + " ")
            for el in p.iter():
                tag = el.tag.split("}")[-1]
                if tag == "t" and el.text:
                    parts.append(el.text)
                elif tag == "tab":
                    parts.append("\t")
                elif tag in ("blip", "imagedata"):
                    rid = el.get(R + "embed") or el.get(R + "id")
                    if rid in rid2file:
                        parts.append(f"[IMG {os.path.basename(rid2file[rid])}]")
            s = "".join(parts).strip()
            if s:
                lines.append(s)
        # Ảnh chỉ để tham khảo: lỗi ghi (đường dẫn dài trên Windows) không được làm mất phần chữ
        media = [f for f in z.namelist() if f.startswith("word/media/")]
        try:
            if media:
                os.makedirs(media_dir, exist_ok=True)
            for f in media:
                with open(os.path.join(media_dir, os.path.basename(f)), "wb") as o:
                    o.write(z.read(f))
        except OSError as e:
            print(f"  (bỏ qua ảnh: {e.__class__.__name__})")
    return "\n".join(lines)


def main():
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for pat in sys.argv[2:]:
        paths += sorted(glob.glob(pat)) or [pat]
    seen = set()
    for path in paths:
        ext = os.path.splitext(path)[1].lower()
        if ext not in (".pdf", ".docx") or not os.path.isfile(path):
            continue
        digest = hashlib.md5(open(path, "rb").read()).hexdigest()
        if digest in seen:  # bản trùng như "(1).pdf"
            continue
        seen.add(digest)
        name = short_name(path)
        try:
            media_dir = os.path.join(out_dir, "m_" + hashlib.md5(name.encode()).hexdigest()[:8])
            text = pdf_text(path) if ext == ".pdf" else docx_text(path, media_dir)
        except Exception as e:
            print(f"LỖI {path}: {e}")
            continue
        with open(os.path.join(out_dir, name + ".txt"), "w", encoding="utf-8") as f:
            f.write(f"# SOURCE: {path}\n" + text)
        print(f"{name}: {len(text)} ký tự")


if __name__ == "__main__":
    main()
