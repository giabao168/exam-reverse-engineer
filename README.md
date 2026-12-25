# de-on-bam-ma-tran

Skill cho Claude Code và các agent đọc được `SKILL.md`: soạn đề ôn kiểm tra (giữa kì / cuối kì, môn bất kì) bám sát ma trận của trường, dựa trên các dạng hay gặp trong đề ôn và bộ đề sưu tầm, rồi xuất PDF đề và đáp án để in.

**Cách cài nhanh nhất:** gửi câu này cho agent của bạn.

> Cài skill này giúp tôi: https://github.com/giabao168/de-on-bam-ma-tran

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
- Cách bắt đầu: đưa ma trận đặc tả và đề ôn (ảnh, PDF hoặc Word), rồi nói "soạn đề ôn bám ma trận này".

Chỉ cài, chưa soạn đề hay tải bộ đề nào khi người dùng chưa nhờ.

## Cách dùng

Đưa cho agent:

- **Ma trận** của trường (bắt buộc)
- **Đề ôn** thầy cô phát: ảnh, PDF, Word hoặc video
- Bộ đề sưu tầm, nếu có

Mặc định skill soạn 2 đề, xuất hai file PDF riêng cho đề và đáp án. Quy trình đầy đủ nằm trong [SKILL.md](SKILL.md).

## Lưu ý

- Từ khoá phân loại trong `scripts/build_pool.py` và các ô ma trận trong `scripts/select_pool.py` đang viết cho Vật lí 12 Chương 1. Dùng cho môn khác thì agent phải đổi theo ma trận môn đó.
- Repo không kèm đề hay bank câu hỏi nào. Đề tải từ web thuộc về nguồn gốc của nó, hãy xem điều khoản của từng trang trước khi tải hoặc chia sẻ lại.
