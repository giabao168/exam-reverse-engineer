<p align="center">
  <img src="docs/bia.svg" width="100%" alt="Exam Reverse Engineer: dịch ngược đề kiểm tra, dành cho mọi môn học có ma trận. Bút đỏ khoanh một câu trong đề ôn rồi lần ngược về đúng ô trên tờ ma trận.">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/M%C3%B4n_h%E1%BB%8Dc-m%E1%BB%8Di_m%C3%B4n-e03131?style=flat-square" alt="Dùng cho mọi môn học">
  <img src="https://img.shields.io/badge/Claude_Code-skill-1d3f36?style=flat-square" alt="Skill cho Claude Code">
  <img src="https://img.shields.io/badge/Python-3.12+-1d3f36?style=flat-square" alt="Python 3.12 trở lên">
</p>

<h1 align="center">Đọc một đề ôn, thấy cả cách nó được làm ra</h1>

Đằng sau mỗi đề ôn là một chuỗi lựa chọn: ô ma trận nào, dạng nào, câu lấy từ đâu, con số nào đã đổi. `exam-reverse-engineer` lần ngược toàn bộ chuỗi lựa chọn ấy. Đưa vào đề ôn của thầy cô cùng ma trận của trường, skill bóc tách từng câu với sự tỉ mỉ của một nhà khảo chứng văn bản.

Từ kết quả đó, skill dựng lại hai đề luyện cùng cấu trúc và cùng dạng, bằng chính những câu hỏi đã truy ra, kèm đáp án và một tập lí thuyết viết theo đúng những gì đề hay hỏi. Quy trình áp dụng cho mọi môn có ma trận, từ Toán, Vật lí, Hoá học đến Lịch sử, Ngữ văn và Tiếng Anh.

## Cài đặt

Gửi câu này cho agent của bạn:

```
Cài skill này giúp tôi: https://github.com/giabao168/exam-reverse-engineer
```

Agent đọc [phần hướng dẫn cài](#hướng-dẫn-cài-cho-agent) và tự hoàn tất phần còn lại.

## Truy đến tận câu gốc

Skill rút từ mỗi câu những cụm chữ đặc trưng, dò trong kho đề trên máy rồi mở rộng ra các trang đề phổ biến. Khi nhiều câu cùng dẫn về một nơi, skill lần theo cả bộ đề đó để xác định đề nguồn.

Kết quả là một bảng đối chiếu cẩn trọng như phần chú thích của một công trình nghiên cứu, ghi đường dẫn, phần giữ nguyên, phần đổi số và mức độ chắc chắn của từng câu. Câu nào không tìm ra nguồn, bảng ghi đúng như vậy.

## Đọc ra quy luật chọn dạng

Mỗi câu được đặt về đúng ô ma trận và gọi đúng tên dạng. Skill đếm tần suất từng dạng trong đề thầy cô phát và các bộ đề cùng kì thi, từ đó chỉ ra dạng nào thường được chọn cho ô nào. Một dạng dù phổ biến đến đâu, hễ nằm ngoài ma trận hoặc lệch mức độ là bị loại.

Khi chưa có đề của giáo viên, skill thu thập 10–20 đề cùng kì thi để làm căn cứ. Việc quét chỉ bắt đầu sau khi bạn đồng ý, và tuân theo `robots.txt` của từng trang.

## Dựng lại đề từ những gì đã truy ra

Đề 01 lấy dạng đứng đầu ở mỗi ô, Đề 02 lấy dạng kế tiếp. Câu trong đề của thầy cô được giữ nguyên chữ và số; câu từ nguồn khác được đổi số hoặc ngữ cảnh. Skill không tự nghĩ ra dạng mới. Chỉ khi không nguồn nào có câu phù hợp với một ô, skill mới viết câu thay thế và báo rõ câu đó.

## Lí thuyết viết từ chính câu hỏi

Trước khi viết lí thuyết, skill rà câu trắc nghiệm và đúng/sai của từng bài để biết ý nào thường bị hỏi, phương án nhiễu nào hay xuất hiện. Những chi tiết ấy được đặt thẳng vào bài học, bên cạnh công thức, ví dụ có lời giải và các lỗi hay mắc. Người học nhận được phần kiến thức cô đọng, giới hạn đúng trong ma trận và sát với cách đề đặt câu hỏi.

## Kiểm đáp án đến từng con số

Đáp số của môn tính toán được tính lại bằng mã, từng câu một. Đáp án của môn lí thuyết được đối chiếu với sách giáo khoa hoặc nguồn gốc. Đề trên mạng cũng chịu cùng một tiêu chuẩn: skill chỉ ra lỗi của đề nguồn và không chép lỗi đó vào đề của bạn.

Đề, đáp án và lí thuyết được xuất thành ba tệp PDF khổ A4 riêng biệt. Skill soi từng trang trước khi bàn giao để câu hỏi không bị cắt đôi và tiêu đề không nằm trơ trọi cuối trang.

## Đầu vào và kết quả

| Bạn cung cấp | Bạn nhận được |
|---|---|
| **Ma trận** của trường (bắt buộc) | Bảng truy nguồn từng câu và bảng dạng theo ô ma trận, ngay trong chat |
| **Đề ôn** thầy cô phát: ảnh, PDF, Word hoặc video | `De-on-tap-<Môn>.pdf`: Đề 01 và Đề 02 |
| **Bộ đề sưu tầm**, nếu có | `Dap-an-<Môn>.pdf`: đáp án kèm giải thích |
| | `Li-thuyet-<Môn>-<Chương>.pdf`: lí thuyết, công thức, câu hay gặp |

Sau đó nói với agent: *"Dịch ngược đề này theo ma trận."* Quy trình đầy đủ nằm trong [SKILL.md](SKILL.md).

## Hướng dẫn cài cho agent

Người dùng gửi link repo này và nhờ cài thì làm lần lượt các bước dưới đây.

### 1. Chọn thư mục cài

- Claude Code: `$HOME/.claude/skills/exam-reverse-engineer`
- Agent khác: thư mục skill của agent đó, thư mục con vẫn tên `exam-reverse-engineer`. Agent không có cơ chế skill thì clone về chỗ người dùng chọn, rồi đọc `SKILL.md` mỗi khi dịch ngược đề.

Nếu thư mục đích đã tồn tại thì **không ghi đè**. Là bản clone của repo này thì cập nhật bằng `git -C <thư mục> pull --ff-only`; không phải thì hỏi người dùng.

### 2. Tải về

Lệnh chạy được trên cả PowerShell lẫn bash:

```
git clone https://github.com/giabao168/exam-reverse-engineer.git "$HOME/.claude/skills/exam-reverse-engineer"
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
- Cách bắt đầu: đưa ma trận và đề ôn, rồi nói "dịch ngược đề này theo ma trận".

Chỉ cài, chưa dịch ngược đề hay tải bộ đề nào khi người dùng chưa nhờ.

## Lưu ý

- Skill không biết trước đề thật và không bảo đảm điểm số.
- Với mỗi môn, agent viết một file `o.json` từ ma trận môn đó để phân ô câu hỏi (mẫu ở đầu `scripts/build_pool.py`). Bộ từ khoá có sẵn là của Vật lí 12 Chương 1. Môn không chia câu đánh số như Ngữ văn thì agent đọc và chọn trực tiếp.
- Câu có công thức dạng ảnh trong file Word không lấy được chữ, agent phải xem hình hoặc bỏ câu đó.
- Tự kiểm tra các script, không cần mạng: `python -X utf8 scripts/test_kho.py`, hiện `đạt` là ổn.
- Repo không kèm đề hay bank câu hỏi nào. Đề tải từ web thuộc về nguồn gốc của nó: dùng để đối chiếu trên máy, đừng đăng lại, và xem điều khoản của từng trang.

## Giấy phép

[MIT](LICENSE). Bạn được tự do dùng, sửa và chia sẻ lại, miễn là giữ dòng bản quyền.
