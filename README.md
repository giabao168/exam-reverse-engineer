<p align="center">
  <img src="docs/bia.svg" width="100%" alt="Đề ôn bám ma trận. Môn nào cũng chơi, miễn có ma trận. Bút đỏ khoanh một ô trên tờ ma trận rồi nối sang câu hỏi tương ứng trong đề.">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/M%C3%B4n-n%C3%A0o_c%C5%A9ng_ch%C6%A1i-e03131?style=flat-square" alt="Môn nào cũng chơi">
  <img src="https://img.shields.io/badge/Claude_Code-skill-1d3f36?style=flat-square" alt="Skill cho Claude Code">
  <img src="https://img.shields.io/badge/Python-3.12+-1d3f36?style=flat-square" alt="Python 3.12 trở lên">
</p>

<h1 align="center">CHẤN ĐỘNG: ném tờ ma trận vào, đề ôn tự chui ra</h1>

Cả lớp còn đang gào "thầy ơi thi vô cái gì", bạn đã in xong hai đề kèm đáp án, pha ly trà đá, ngồi gác chân nhìn đời.

Máy photocopy đầu ngõ xin nghỉ phép. Cuốn đề cương dày cộp tự thấy mình thừa thãi. Tờ ma trận, thứ xưa nay phát ra chỉ để kẹp vở, bỗng thành **tấm bản đồ kho báu**.

**Toán, Lí, Hoá, Sinh, Văn, Sử, Địa, Anh, Tin, Công nghệ, GDKTPL.** Trường bạn sáng nay vừa đẻ ra môn Triết học Trà sữa? Có ma trận là chiến.

## Cài trong một câu, nhanh hơn mở nắp bút

Gửi câu này cho agent của bạn:

```
Cài skill này giúp tôi: https://github.com/giabao168/de-on-bam-ma-tran
```

Hết. Agent tự đọc [phần hướng dẫn cài](#hướng-dẫn-cài-cho-agent) rồi tự làm, bạn chỉ việc ngồi đó toả ra khí chất.

## Nó đáng sợ tới mức nào?

**Thám tử lừng danh cũng phải xin học nghề.** Đưa đề thầy cô phát, nó lần theo từng cụm chữ, lục kho trên máy rồi lùng khắp web để tìm câu gốc: link nào, giữ nguyên hay đổi số, chắc chắn tới đâu.

**Quét đề như máy hút bụi công nghiệp.** Không có đề của thầy cô? Nó gom đề cùng kì thi từ các trang phổ biến về, xếp hàng, điểm danh từng dạng. Hung hãn nhưng có học: hỏi bạn trước khi quét, đọc `robots.txt`, trang nào không cho thì cúi chào đi ra.

**Lạnh lùng hơn giám thị hành lang.** Dạng ra nhiều mà ngoài ma trận? Loại. Lệch mức độ? Loại. Năn nỉ? Vẫn loại.

**Đa nghi hơn cả thầy chấm chéo.** Môn tính toán thì viết code tính lại từng đáp số. Môn lí thuyết thì đối chiếu với sách. Đề trên mạng sai, nó bắt lỗi luôn đề trên mạng.

**In đẹp tới mức không nỡ làm bài.** PDF khổ A4, đề và đáp án tách riêng, có bước soi từng trang để không câu nào bị chém đôi giữa hai tờ giấy.

| Thời tiền sử | Kỉ nguyên ma trận |
|---|---|
| Ôn cả cuốn sách, thi trúng đúng trang bỏ qua | Ôn đúng ô ma trận, đúng mức độ |
| "Chắc thầy không ra phần này đâu" | Đếm xem dạng đó có trong bao nhiêu đề |
| Tải ba chục đề về rồi để đó ngắm | Agent đọc hộ, chọn ra hai đề đáng làm |
| Dò đáp án trên mạng, ba trang ba đáp án | Đáp án được tính lại, kèm giải thích |

<sub>Chém gió có trách nhiệm: phần trên nói quá cho vui. Skill không biết trước đề thật và không hứa điểm số, bạn vẫn phải tự làm bài. Từ đây trở xuống là nói thật.</sub>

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

- **Môn nào cũng dùng được**: agent viết một file `o.json` từ ma trận môn đó để phân ô câu hỏi (mẫu ở đầu `scripts/build_pool.py`). Bộ từ khoá có sẵn là của Vật lí 12 Chương 1. Môn không chia câu đánh số như Ngữ văn thì agent đọc và chọn trực tiếp.
- Câu có công thức dạng ảnh trong file Word không lấy được chữ, agent phải xem hình hoặc bỏ câu đó.
- Tự kiểm tra các script, không cần mạng: `python -X utf8 scripts/test_kho.py`, hiện `đạt` là ổn.
- Repo không kèm đề hay bank câu hỏi nào. Đề tải từ web thuộc về nguồn gốc của nó: dùng để đối chiếu trên máy, đừng đăng lại, và xem điều khoản của từng trang.
