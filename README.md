# Bộ Tài Liệu Tự Học Lập Trình Python Nâng Cao (Từ 3 Đề Ôn Tập)

Chào bạn! Đây là bộ tài liệu tự học được biên soạn **bám sát 100% nội dung 3 đề ôn tập Python Nâng Cao** (Học kỳ 1, Năm học 2026–2027, thời gian 75 phút/đề, mỗi đề 2 câu × 5,0 điểm).

Mục tiêu duy nhất của bộ tài liệu này là giúp bạn **hiểu bản chất để tự viết code trong phòng thi** — không học thuộc lòng, không bị "đứng hình" khi đề đổi tên bài toán hay đổi cách nhập liệu.

---

## 1. Cấu trúc bộ tài liệu

Vì nội dung rất chi tiết và có đầy đủ code chạy được kèm giải thích từng dòng, tài liệu được cung cấp ở **cả 2 dạng**:

1. **Dạng chia nhỏ theo từng file** (dễ học từng buổi, dễ tra cứu):

| STT | File | Nội dung chính | Thời lượng gợi ý |
| --- | --- | --- | --- |
| 0 | [README.md](./README.md) | Hướng dẫn sử dụng, kiểm tra môi trường và thứ tự đọc | 5 phút |
| 1 | [00_OVERVIEW.md](./00_OVERVIEW.md) | **Chương 1.** Tổng quan 3 đề, bản đồ kiến thức, sơ đồ phụ thuộc & lộ trình học | 20 phút |
| 2 | [01_PYTHON_DATA.md](./01_PYTHON_DATA.md) | **Chương 2.** Python xử lý dữ liệu và hàm (mỗi phần đủ 7 mục chuẩn) | 1,5 giờ |
| 3 | [02_TKINTER.md](./02_TKINTER.md) | **Chương 3.** Tkinter từ cơ bản đến hoàn chỉnh (widget, layout, callback, validate) | 2 giờ |
| 4 | [03_MATPLOTLIB.md](./03_MATPLOTLIB.md) | **Chương 4.** Matplotlib (Bar, Line, Pie) & nhúng vào Tkinter | 1,5 giờ |
| 5 | [04_SOCKET_TCP.md](./04_SOCKET_TCP.md) | **Chương 5.** Socket TCP từ nền tảng (Client-Server, UTF-8, byte stream) | 1,5 giờ |
| 6 | [05_THREADING.md](./05_THREADING.md) | **Chương 6.** Threading trong lập trình mạng (Chat 1-1 & Multi-client) | 1,5 giờ |
| 7 | [06_FILE_TRANSFER.md](./06_FILE_TRANSFER.md) | **Chương 7.** Truyền file nhị phân qua TCP (header, chunk 4096, tiến độ, bảo mật đường dẫn) | 1,5 giờ |
| 8 | [07_SIX_EXERCISES_SOLUTIONS.md](./07_SIX_EXERCISES_SOLUTIONS.md) | **Chương 8.** Giải đầy đủ 6 dạng bài trong 3 đề (5 phần/bài, giải thích từng dòng) | 3 giờ |
| 9 | [08_EXAM_PRACTICE.md](./08_EXAM_PRACTICE.md) | **Chương 9.** So sánh & nhận diện dạng bài + **Chương 10.** Bài tập, đề thi thử 75 phút & đáp án | 2,5 giờ |

2. **Dạng gộp 1 file duy nhất**: [PYTHON_NANG_CAO_COMPLETE_GUIDE.md](./PYTHON_NANG_CAO_COMPLETE_GUIDE.md) — chứa đầy đủ toàn bộ 10 chương kèm mục lục ở đầu file để bạn mở đọc/tìm kiếm `Ctrl+F` nhanh hoặc in ra PDF.

---

## 2. Thứ tự đọc tối ưu cho người mới

Nếu bạn chỉ biết Python cơ bản và chưa từng dùng Tkinter, Matplotlib, Socket hay Threading, **hãy đọc đúng thứ tự từ 00 đến 08**:

1. **Ngày 1 (Nền tảng + GUI)**: Đọc `00_OVERVIEW.md` → `01_PYTHON_DATA.md` → `02_TKINTER.md`. Tự gõ lại các ví dụ widget nhỏ.
2. **Ngày 2 (Biểu đồ + Làm Câu 1 của cả 3 đề)**: Đọc `03_MATPLOTLIB.md` → Làm phần Câu 1 (bài 1, 3, 5) trong `07_SIX_EXERCISES_SOLUTIONS.md`.
3. **Ngày 3 (Mạng TCP + Threading)**: Đọc `04_SOCKET_TCP.md` → `05_THREADING.md`. Tự chạy thử server/client trên 2 cửa sổ terminal.
4. **Ngày 4 (Truyền file + Làm Câu 2 của cả 3 đề)**: Đọc `06_FILE_TRANSFER.md` → Làm phần Câu 2 (bài 2, 4, 6) trong `07_SIX_EXERCISES_SOLUTIONS.md`.
5. **Ngày 5 (Hệ thống hóa & Thi thử)**: Đọc Chương 9 trong `08_EXAM_PRACTICE.md` → Tự làm đề thi thử 75 phút (không nhìn đáp án) → Tự chấm điểm bằng phần Đáp án cuối tài liệu.

> **Mẹo học hiệu quả:** Đừng chỉ đọc bằng mắt! Với mỗi đoạn code, hãy tự gõ vào trình soạn thảo, chạy thử, rồi thử **cố tình sửa sai 1 chỗ** (ví dụ thêm `()` sau tên hàm `command`, bỏ `daemon=True`, hoặc gửi chuỗi có dấu tiếng Việt quên `utf-8`) để tận mắt thấy lỗi và nhớ lâu.

---

## 3. Kiểm tra môi trường trước khi học

Mở terminal (trên Windows là Command Prompt/PowerShell; trên Linux/macOS là Terminal) và chạy:

```bash
python3 --version
python3 -c "import tkinter, matplotlib, socket, threading; print('Moi truong OK!')"
```

*(Trên Windows, thay `python3` bằng `python` nếu lệnh `python3` không tồn tại.)*

Nếu báo thiếu `matplotlib`, cài đặt bằng:

```bash
pip install matplotlib
```

Nếu trên Linux báo thiếu `tkinter`, cài đặt bằng (ví dụ Ubuntu/Debian):

```bash
sudo apt install python3-tk
```

> **Lưu ý về ký hiệu trong tài liệu:**
> - `[TỐI THIỂU ĐI THI]` = Code gọn nhất, chuẩn nhất để đạt điểm tối đa trong phòng thi 75 phút.
> - `[MỞ RỘNG / GIẢI THÍCH THÊM]` = Kiến thức bổ trợ giúp bạn hiểu sâu bản chất hoặc phòng lỗi nâng cao (không bắt buộc gõ hết khi thi nếu thiếu giờ).
> - Mọi thuật ngữ tiếng Anh (như *widget*, *callback*, *blocking*, *daemon thread*, *byte stream*...) đều được giải thích tiếng Việt ngay lần xuất hiện đầu tiên.

Chúc bạn học tốt và tự tin chinh phục kỳ thi!
# Pync_learning
# Pync_learning
# Pync_learning
