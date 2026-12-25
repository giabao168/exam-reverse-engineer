# de-on-bam-ma-tran

Skill cho Claude Code: soạn đề ôn kiểm tra (giữa kì / cuối kì, môn bất kì) bám sát ma trận của trường, dựa trên các dạng hay gặp trong đề ôn và bộ đề sưu tầm, rồi xuất PDF đề và đáp án để in.

## Cài đặt

Chép cả thư mục này vào `~/.claude/skills/de-on-bam-ma-tran`, rồi mở phiên Claude Code mới.

Cần có:

- Python 3.12 trở lên và `pip install pymupdf` (thêm `opencv-python numpy` nếu dùng đề quay video)
- Windows với Git Bash và Chrome hoặc Edge để in PDF (`scripts/print_pdf.sh` dùng `cygpath`)

## Cách dùng

Đưa cho Claude ma trận đặc tả và đề ôn (ảnh, PDF hoặc Word), rồi nhờ soạn đề ôn. Quy trình đầy đủ nằm trong [SKILL.md](SKILL.md).

## Lưu ý

- Từ khoá phân loại trong `build_pool.py` và các ô ma trận trong `select_pool.py` đang viết cho Vật lí 12 Chương 1. Dùng cho môn khác thì phải đổi.
- Repo không kèm đề hay bank câu hỏi nào. Đề tải từ web thuộc về nguồn gốc của nó, hãy xem điều khoản của từng trang trước khi tải hoặc chia sẻ lại.
