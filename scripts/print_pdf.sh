#!/usr/bin/env bash
# In HTML ra PDF bằng Chrome/Edge headless (không header/footer).
# Dùng: bash print_pdf.sh file.html out.pdf
# Chrome trước: Edge (bản 11/2026) có lúc thoát ngay mà không in. Trình nào không ra file thì thử trình sau.
set -uo pipefail
html="$1"; out="$2"
abs_html=$(cygpath -w "$(cd "$(dirname "$html")" && pwd)/$(basename "$html")")
abs_out=$(cygpath -w "$(cd "$(dirname "$out")" && pwd)")\\$(basename "$out")
rm -f "$out"
for b in "/c/Program Files/Google/Chrome/Application/chrome.exe" \
         "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" \
         "/c/Program Files/Microsoft/Edge/Application/msedge.exe"; do
  [ -x "$b" ] || continue
  # Profile riêng: trình duyệt của người dùng đang mở thì headless dùng chung profile sẽ thoát mà không in
  profile=$(mktemp -d)
  timeout 300 "$b" --headless=new --disable-gpu --no-pdf-header-footer --no-first-run \
    --user-data-dir="$(cygpath -w "$profile")" \
    --print-to-pdf="$abs_out" "file:///${abs_html//\\//}" >/dev/null 2>&1
  rm -rf "$profile" 2>/dev/null
  [ -s "$out" ] && { echo "đã in bằng $(basename "$b"): $out"; exit 0; }
done
echo "LỖI: không trình duyệt nào in được $out" >&2
exit 1
