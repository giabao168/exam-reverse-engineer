<p align="center">
  <img src="docs/bia.svg" width="100%" alt="Đề ôn bám ma trận, dành cho mọi môn học có ma trận. Bút đỏ khoanh một ô trên tờ ma trận rồi nối sang câu hỏi tương ứng trong đề.">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/M%C3%B4n_h%E1%BB%8Dc-m%E1%BB%8Di_m%C3%B4n-e03131?style=flat-square" alt="Dùng cho mọi môn học">
  <img src="https://img.shields.io/badge/Claude_Code-skill-1d3f36?style=flat-square" alt="Skill cho Claude Code">
  <img src="https://img.shields.io/badge/Python-3.12+-1d3f36?style=flat-square" alt="Python 3.12 trở lên">
</p>

<h1 align="center">Chuẩn mực mới cho việc soạn đề ôn</h1>

Một đề ôn xuất sắc đòi hỏi tay nghề của người ra đề lâu năm: thuộc ma trận, nhớ dạng, biết câu hỏi từ đâu mà ra và đủ kiên nhẫn để tính lại từng đáp số. `de-on-bam-ma-tran` gói trọn tay nghề ấy vào một skill, rồi giữ nguyên độ khắt khe từ câu đầu tiên đến câu cuối cùng.

Skill dùng được cho mọi môn có ma trận, từ Toán, Vật lí, Hoá học đến Lịch sử, Ngữ văn và Tiếng Anh. Mỗi câu trong đề đều phải chứng minh được lí do có mặt: thuộc ô nào, ở mức độ nào, dạng đó đã xuất hiện trong bao nhiêu đề.

## Cài đặt

Gửi câu này cho agent của bạn:

```
Cài skill này giúp tôi: https://github.com/giabao168/de-on-bam-ma-tran
```

Agent đọc [phần hướng dẫn cài](#hướng-dẫn-cài-cho-agent) và tự hoàn tất phần còn lại.

## Chọn câu bằng số liệu

Cảm tính không có chỗ trong quy trình này. Với mỗi ô ma trận, skill đếm tần suất từng dạng trong đề thầy cô phát và các bộ đề cùng kì thi, lấy dạng đứng đầu cho Đề 01 và dạng kế tiếp cho Đề 02. Một dạng dù phổ biến đến đâu, hễ nằm ngoài ma trận hoặc lệch mức độ là bị loại.

<p align="center">
  <img src="docs/cach-chon.svg" width="820" alt="Ví dụ ô Nhiệt dung riêng, thông hiểu: dạng có trong 9 đề vào Đề 01, dạng có trong 6 đề vào Đề 02, dạng có trong 7 đề nhưng ngoài ma trận bị loại. Số liệu minh hoạ.">
</p>

## Truy đến tận câu gốc

Từ một đề ôn của giáo viên, skill tách mỗi câu thành những cụm chữ đặc trưng, dò trong kho đề trên máy rồi mở rộng ra các trang đề phổ biến. Kết quả là một bảng đối chiếu cẩn trọng như phần chú thích của một công trình nghiên cứu, ghi đường dẫn, phần giữ nguyên, phần đổi số và mức độ chắc chắn của từng câu. Câu nào không tìm ra nguồn, bảng ghi đúng như vậy.

Khi chưa có đề của giáo viên, skill thu thập 10–20 đề cùng kì thi để xác định những dạng hay gặp nhất. Việc quét chỉ bắt đầu sau khi bạn đồng ý, và tuân theo `robots.txt` của từng trang.

## Kiểm đáp án đến từng con số

Đáp số của môn tính toán được tính lại bằng mã, từng câu một. Đáp án của môn lí thuyết được đối chiếu với sách giáo khoa hoặc nguồn gốc. Đề trên mạng cũng chịu cùng một tiêu chuẩn: skill chỉ ra lỗi của đề nguồn và không chép lỗi đó vào đề của bạn.

## Bản in chỉn chu đến từng trang

Đề và đáp án là hai tệp PDF khổ A4 riêng biệt. Trước khi bàn giao, skill soi từng trang để câu hỏi không bị cắt đôi, tiêu đề không nằm trơ trọi cuối trang và giấy không bị bỏ phí. Phần việc còn lại của bạn là in ra và làm bài.

## Đầu vào và kết quả

| Bạn cung cấp | Bạn nhận được |
|---|---|
| **Ma trận** của trường (bắt buộc) | `De-on-tap-<Môn>.pdf`: Đề 01 và Đề 02 |
| **Đề ôn** thầy cô phát: ảnh, PDF, Word hoặc video | `Dap-an-<Môn>.pdf`: đáp án kèm giải thích |
| **Bộ đề sưu tầm**, nếu có | Bảng đối chiếu trong chat: ô ma trận, dạng đã chọn, số đề có dạng đó |

Sau đó nói với agent: *"Soạn đề ôn bám ma trận này."* Quy trình đầy đủ nằm trong [SKILL.md](SKILL.md).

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

- Skill không biết trước đề thật và không bảo đảm điểm số.
- Với mỗi môn, agent viết một file `o.json` từ ma trận môn đó để phân ô câu hỏi (mẫu ở đầu `scripts/build_pool.py`). Bộ từ khoá có sẵn là của Vật lí 12 Chương 1. Môn không chia câu đánh số như Ngữ văn thì agent đọc và chọn trực tiếp.
- Câu có công thức dạng ảnh trong file Word không lấy được chữ, agent phải xem hình hoặc bỏ câu đó.
- Tự kiểm tra các script, không cần mạng: `python -X utf8 scripts/test_kho.py`, hiện `đạt` là ổn.
- Repo không kèm đề hay bank câu hỏi nào. Đề tải từ web thuộc về nguồn gốc của nó: dùng để đối chiếu trên máy, đừng đăng lại, và xem điều khoản của từng trang.
