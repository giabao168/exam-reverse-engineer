<p align="center">
  <img src="docs/bia.svg" width="100%" alt="Đề ôn bám ma trận. Bút đỏ khoanh một ô trên tờ ma trận rồi nối sang câu hỏi tương ứng trong đề.">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-skill-1d3f36?style=flat-square" alt="Skill cho Claude Code">
  <img src="https://img.shields.io/badge/Python-3.12+-1d3f36?style=flat-square" alt="Python 3.12 trở lên">
  <img src="https://img.shields.io/badge/PDF-A4,_in_ngay-e03131?style=flat-square" alt="Xuất PDF A4">
</p>

Skill cho Claude Code và các agent đọc được `SKILL.md`. Đưa ma trận của trường cùng đề ôn thầy cô phát, agent sẽ soạn đề luyện giữa kì hoặc cuối kì khớp từng ô ma trận, kiểm lại đáp án rồi xuất PDF để in.

## Cài trong một câu

Gửi câu này cho agent của bạn:

```
Cài skill này giúp tôi: https://github.com/giabao168/de-on-bam-ma-tran
```

Agent sẽ tự làm theo [phần hướng dẫn cài](#hướng-dẫn-cài-cho-agent) bên dưới.

## Cách skill chọn câu

Với mỗi ô ma trận, skill đếm xem dạng nào xuất hiện nhiều nhất trong đề thầy cô phát và các bộ đề cùng kì thi. Dạng ra nhiều mà nằm ngoài ma trận hoặc lệch mức độ thì bị loại.

<p align="center">
  <img src="docs/cach-chon.svg" width="820" alt="Ví dụ ô Nhiệt dung riêng, thông hiểu: dạng có trong 9 đề vào Đề 01, dạng có trong 6 đề vào Đề 02, dạng có trong 7 đề nhưng ngoài ma trận bị loại. Số liệu minh hoạ.">
</p>

## Bạn đưa gì, nhận gì

| Bạn đưa | Bạn nhận |
|---|---|
| **Ma trận** của trường (bắt buộc) | `De-on-tap-<Môn>.pdf`: Đề 01 và Đề 02 |
| **Đề ôn** thầy cô phát: ảnh, PDF, Word hoặc video | `Dap-an-<Môn>.pdf`: đáp án kèm giải thích |
| **Bộ đề sưu tầm**, nếu có | Bảng đối chiếu trong chat: ô ma trận, dạng đã chọn, số đề có dạng đó |

Rồi nói với agent: *"Soạn đề ôn bám ma trận này."* Quy trình đầy đủ nằm trong [SKILL.md](SKILL.md).

## Hướng dẫn cài cho agent

Người dùng gửi link repo này và nhờ cài thì làm lần lượt các bước dưới đây.

### 1. Chọn thư mục cài

- Claude Code: `$HOME/.claude/skills/de-on-bam-ma-tran`
- Agent khác: thư mục skill của agent đó, thư mục con vẫn tên `de-on-bam-ma-tran`. Agent không có cơ chế skill thì clone về chỗ người dùng chọn, rồi đọc `SKILL.md` mỗi khi soạn đề.

Nếu thư mục đích đã tồn tại thì **không ghi đè**. Là bản clone của repo này thì cập nhật bằng `git -C <thư mục> pull --ff-only`; không phải thì hỏi người dùng.

### 2. Tải về

Lệnh chạy được trên cả PowerShell lẫn bash:

```
git clone https://github.com/giabao168/de-on-bam-ma-tran.git "$HOME/.claude/skills/de-on-bam-ma-tran"
```

### 3. Cài thư viện

Cần Python 3.12 trở lên (macOS/Linux có thể phải gõ `python3`).

```
python -m pip install pymupdf
```

Chỉ khi người dùng có đề quay bằng video mới cài thêm `opencv-python numpy`.

### 4. Kiểm tra

Đứng trong thư mục skill, in thử mẫu đề. Trên Windows, chạy bằng Git Bash (cần Chrome hoặc Edge):

```
bash scripts/print_pdf.sh assets/template.html thu.pdf
python -I -X utf8 scripts/pagefill.py thu.pdf
```

Lệnh thứ hai in ra độ đầy của từng trang là được. Xong thì xoá `thu.pdf`.

`print_pdf.sh` chỉ chạy trên Windows. Trên macOS/Linux, thay lệnh đầu bằng lệnh dưới và dùng cách này mỗi khi `SKILL.md` bảo in PDF:

```
"<đường dẫn Chrome>" --headless=new --no-pdf-header-footer --print-to-pdf="$PWD/thu.pdf" "file://$PWD/assets/template.html"
```

### 5. Báo lại cho người dùng

- Skill nằm ở đâu, bước kiểm tra có đạt không.
- Nếu chưa thấy skill thì mở phiên mới.
- Cách bắt đầu: đưa ma trận và đề ôn, rồi nói "soạn đề ôn bám ma trận này".

Chỉ cài, chưa soạn đề hay tải bộ đề nào khi người dùng chưa nhờ.

## Lưu ý

- Từ khoá phân loại trong `scripts/build_pool.py` và các ô ma trận trong `scripts/select_pool.py` đang viết cho Vật lí 12 Chương 1. Dùng cho môn khác thì agent phải đổi theo ma trận môn đó.
- Repo không kèm đề hay bank câu hỏi nào. Đề tải từ web thuộc về nguồn gốc của nó, hãy xem điều khoản của từng trang trước khi tải hoặc chia sẻ lại.
